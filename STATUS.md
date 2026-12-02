# unity3d-mcp — Status

**Version:** 0.1.0
**Updated:** 2026-12-02 (re-verified; previous audit 2026-07-25 was stale)

## Fleet Standards Compliance

| Standard | Status | Notes |
|----------|--------|-------|
| Port registration (10830/10831) | ✅ | In WEBAPP_PORTS.md |
| `glama.json` | ✅ | Root |
| `llms.txt` + `llms-full.txt` | ✅ | Root |
| `justfile` with recipes | ✅ | |
| `start.ps1` + `start.bat` | ✅ | |
| Tauri NSIS build pipeline | ✅ | |
| NSIS hooks | ✅ | |
| CUA smoke test | ✅ | |
| Session context injection | ✅ | 5 files |
| `.env.example` | ✅ | New |
| `color-scheme: dark` CSS | ✅ | New |
| Vite `/api` + `/mcp` proxy | ✅ | New |
| `.pre-commit-config.yaml` | ✅ | New |
| `mcpb/manifest.json` | ✅ | New |
| `STATUS.md` / `TODO.md` | ✅ | New |
| Dashboard API fetch | ✅ | Uses `/api/v1/health` + `/api/v1/status` |
| REST API endpoints | ✅ | 10 endpoints (health, status, llm/providers, scene, avatar/status, packages, editor/scripts, apps, fleet/launch, workflows) |
| Frontend pages wired to backend | ✅ | Dashboard, Status, Script Console, Hierarchy, Avatar Pipeline, Plugin Manager, Apps, Settings |
| Hierarchy interactive tree | ✅ | Clickable objects, inspector with transforms/components |
| Scene /api/v1/scene | ✅ | Returns full hierarchy with transforms and components |
| `zustand` / `framer-motion` | ✅ | Verified 2026-12-02 in `web_sota/package.json` (zustand ^5, framer-motion ^12) — 2026-07-25 row was stale |
| Chat personality selector | ✅ | Verified 2026-12-02 in `web_sota/src/pages/chat.tsx` (personality-select + Custom prompt, streaming, export/clear) — 2026-07-25 row was stale |
| GitHub CI workflow | ✅ | Verified 2026-12-02: `.github/workflows/ci.yml` (ruff check + format, pytest, biome) — 2026-07-25 row was stale |
