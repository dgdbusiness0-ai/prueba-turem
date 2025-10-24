# ClosetBot MVP

This repository contains a FastAPI backend and an Expo React Native mobile app that satisfy the MVP outlined in the PRD:

- Digital wardrobe with uploads, background removal fallback, manual tagging
- Curated catalog seed
- Rule-based outfit generator with style/occasion filters
- Save outfits and basic calendar planning
- Freemium limits enforced (uploads, saved outfits)
- Stubs for subscriptions/payments

## Backend (FastAPI)

Requirements: Python 3.13

Install dependencies:

```bash
pip3 install -r backend/requirements.txt
```

Run the API:

```bash
~/.local/bin/uvicorn backend.app.main:app --host 0.0.0.0 --port 8000
```

Seed catalog:

```bash
PYTHONPATH=/workspace python3 backend/scripts/seed_catalog.py
```

API base URL: http://localhost:8000

## Mobile (Expo React Native)

Install dependencies and start dev server:

```bash
cd mobile
npm install
npm run web
```

Set the API URL (optional): set `EXPO_PUBLIC_API_URL` to your backend URL.

## Notes

- Background removal uses `rembg` if available; otherwise, the original image is used.
- SQLite is used by default for local development. Configure via `backend/app/core/config.py`.
- Payment routes are stubbed; integrate Stripe later.
