SteP-met Challenge – Erweiterte ZIP (FULL)
=========================================

Quelle: bestehende Demo-ZIP + Erweiterung gemäss Challenge Core API Dokument.

Neu:
  - /api/challenge/health
  - /api/challenge/meta/sports|rulesets|seasons  (config: config/challenge_meta.json; override: CHALLENGE_META_PATH)
  - /api/challenge/leagues|teams|players (in-memory)
  - /api/challenge/matches (create, list, get, patch)
  - /api/challenge/matches/{matchId}/events (get, post)
  - /api/challenge/matches/{matchId}/score/finalize
  - /api/challenge/leaderboards (stub)

Legacy bleibt:
  - POST /score
  - GET  /leaderboard

Hinweis:
  Auth/Rollen (athlete/coach/referee/admin) ist in dieser FULL-ZIP als nächste Ausbaustufe vorgesehen.
  Die Endpoints sind bereits so strukturiert, dass man später Authorization sauber nachziehen kann.
