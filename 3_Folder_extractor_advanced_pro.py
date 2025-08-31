#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ADVANCED FOLDER EXTRACTOR PRO v2.1
- Salvează raportul în directorul SCANAT (nu unde rulezi scriptul)
- Default path: directorul curent (cwd) dacă nu dai argument
- Optional config JSON/YAML, progress bar automată dacă există tqdm
"""
from __future__ import annotations
import os
import sys
import json
import time
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional
from concurrent.futures import ThreadPoolExecutor, as_completed

try:
    from tqdm import tqdm  # progres opțional
    HAS_TQDM = True
except Exception:
    HAS_TQDM = False

# încapsulăm importul YAML ca opțional
def _safe_load_yaml_or_json(path: Path) -> dict:
    try:
        if path.suffix.lower() in {'.yaml', '.yml'}:
            try:
                import yaml  # type: ignore
            except Exception as e:
                raise RuntimeError("PyYAML nu este instalat. Instalează 'pyyaml' sau folosește JSON.")
            return yaml.safe_load(path.read_text(encoding='utf-8')) or {}
        else:
            return json.loads(path.read_text(encoding='utf-8') or '{}')
    except Exception as e:
        print(f"⚠️ Config load error: {e} – folosesc valorile implicite.")
        return {}

TEXT_EXTS: Dict[str, int] = {
    # High priority
    '.py':10,'.js':10,'.ts':10,'.jsx':10,'.tsx':10,
    '.json':9,'.yaml':9,'.yml':9,'.xml':9,'.env':9,
    '.ini':8,'.cfg':8,'.config':9,
    # Medium
    '.md':8,'.txt':7,'.rst':7,'.html':7,'.css':7,
    '.sql':7,'.sh':7,'.bat':7,'.ps1':7,
    # Misc
    '.gitignore':6,'.dockerignore':6,'.editorconfig':6,'.csv':5,'.tsv':5,'.properties':5
}

SKIP_DIRS = {
    'node_modules','venv','.venv','env','__pycache__','.git','.pytest_cache','dist','build',
    'target','bin','obj','logs','log','tmp','temp','.cache','.idea','.vscode','coverage',
    'vendor','.next','.nuxt'
}

DEFAULT_CONF = {
    'max_file_size_mb': 10,
    'max_content_length': 50_000,
    'parallel_workers': 4,
    'progress_bar': True
}

class FileAnalysis:
    __slots__ = ("path","size","ext","importance","content")
    def __init__(self, path: str, size: int, ext: str, importance: int, content: Optional[str]):
        self.path, self.size, self.ext, self.importance, self.content = path, size, ext, importance, content

class AdvancedExtractor:
    def __init__(self, target: Path, config: dict, no_progress: bool = False):
        self.root = target.resolve()
        self.conf = {**DEFAULT_CONF, **config}
        if no_progress:
            self.conf['progress_bar'] = False
        if not HAS_TQDM:
            self.conf['progress_bar'] = False
        self.stats = {"processed":0,"skipped":0,"total_bytes":0}

    def _should_skip(self, p: Path) -> bool:
        try:
            if any(part in SKIP_DIRS for part in p.parts):
                return True
            return False
        except Exception:
            return False

    def _importance(self, p: Path) -> int:
        base = TEXT_EXTS.get(p.suffix.lower(), 3)
        # boost pentru fișiere critice
        if p.name.lower() in {"requirements.txt","package.json","config.py","settings.py","dockerfile","docker-compose.yml"}:
            base = max(base, 9)
        return min(base, 10)

    def _read_text(self, p: Path) -> Optional[str]:
        limit = int(self.conf['max_content_length'])
        max_bytes = int(self.conf['max_file_size_mb']) * 1024 * 1024
        try:
            if p.stat().st_size > max_bytes:
                return f"[FILE TOO LARGE: {p.stat().st_size} bytes > {max_bytes} bytes]"
        except Exception:
            return None
        for enc in ("utf-8","utf-16","cp1252","latin-1"):
            try:
                data = p.read_text(encoding=enc)
                return data[:limit] + ("\n\n[...TRUNCATED]" if len(data) > limit else "")
            except Exception:
                continue
        try:
            raw = p.read_bytes()[:1024]
            return f"[BINARY or unreadable – first {len(raw)} bytes held]"
        except Exception:
            return None

    def _gather_files(self) -> List[Path]:
        files: List[Path] = []
        for root, dirnames, filenames in os.walk(self.root):
            # filtrează directoarele de evitat in-place
            dirnames[:] = [d for d in dirnames if (Path(root)/d).name not in SKIP_DIRS]
            for fn in filenames:
                p = Path(root)/fn
                if not self._should_skip(p):
                    files.append(p)
        return files

    def scan(self) -> List[FileAnalysis]:
        items = [p for p in self._gather_files() if p.is_file()]
        results: List[FileAnalysis] = []
        bar = tqdm(total=len(items), desc="Processing") if (self.conf['progress_bar'] and len(items)>0) else None
        with ThreadPoolExecutor(max_workers=int(self.conf['parallel_workers'])) as ex:
            fut = {ex.submit(self._process, p): p for p in items}
            for f in as_completed(fut):
                r = f.result()
                if r: results.append(r)
                if bar: bar.update(1)
        if bar: bar.close()
        results.sort(key=lambda a: a.importance, reverse=True)
        return results

    def _process(self, p: Path) -> Optional[FileAnalysis]:
        if p.suffix.lower() not in TEXT_EXTS:
            self.stats['skipped'] += 1
            return None
        try:
            st = p.stat()
            txt = self._read_text(p)
            if txt is None:
                self.stats['skipped'] += 1
                return None
            self.stats['processed'] += 1
            self.stats['total_bytes'] += st.st_size
            return FileAnalysis(str(p.relative_to(self.root)), st.st_size, p.suffix.lower(), self._importance(p), txt)
        except Exception:
            self.stats['skipped'] += 1
            return None

    def _human(self, n: int) -> str:
        units = ['B','KB','MB','GB']; i=0; x=float(n)
        while x>=1024 and i<len(units)-1:
            x/=1024; i+=1
        return f"{x:.1f} {units[i]}"

    def make_report(self, rows: List[FileAnalysis]) -> Path:
        ts = datetime.now().strftime('%Y%m%d_%H%M%S')
        out = self.root / f"advanced_extraction_{ts}.md"  # în directorul SCANAT
        head = [
            "# 🚀 ADVANCED PROJECT ANALYSIS REPORT\n",
            f"**📂 Location:** `{self.root}`  \n",
            f"**🕒 Date:** {datetime.now():%Y-%m-%d %H:%M:%S}  \n",
            f"**📁 Files processed:** {self.stats['processed']}  \n",
            f"**⏭️ Skipped:** {self.stats['skipped']}  \n",
            f"**💾 Size:** {self._human(self.stats['total_bytes'])}  \n\n",
            "## 🌟 High‑priority files\n\n"
        ]
        body = []
        for r in rows[:10]:
            body.append(f"### ⭐ {r.path} (prio {r.importance}/10) — {self._human(r.size)}\n\n```\n{r.content[:2000]}\n```\n\n")
        body.append("---\n\n## 📄 All files\n\n")
        for r in rows:
            body.append(f"### {r.path} — {self._human(r.size)} [prio {r.importance}/10]\n\n```\n{r.content}\n```\n\n")
        (out).write_text("".join(head+body), encoding='utf-8')
        return out


def main() -> int:
    import argparse
    ap = argparse.ArgumentParser(description='Advanced Folder Extractor PRO v2.1')
    ap.add_argument('path', nargs='?', default=os.getcwd(), help='Director de scanat (implicit: CWD)')
    ap.add_argument('--config', help='config .json/.yaml cu limite/filtre')
    ap.add_argument('--workers', type=int, help='număr thread-uri (default=4)')
    ap.add_argument('--max-size', type=int, help='max MB/fișier (default=10)')
    ap.add_argument('--no-progress', action='store_true', help='dezactivează progress bar')
    args = ap.parse_args()

    cfg = {}
    if args.config:
        p = Path(args.config)
        if p.exists():
            cfg.update(_safe_load_yaml_or_json(p))
    if args.workers: cfg['parallel_workers'] = args.workers
    if args.max_size: cfg['max_file_size_mb'] = args.max_size

    target = Path(args.path)
    if not target.exists() or not target.is_dir():
        print(f"❌ Calea nu există sau nu e director: {target}")
        return 2

    ex = AdvancedExtractor(target, cfg, no_progress=args.no_progress)
    rows = ex.scan()
    out = ex.make_report(rows)
    print(f"\n✅ Raport salvat: {out}")
    return 0

if __name__ == '__main__':
    raise SystemExit(main())