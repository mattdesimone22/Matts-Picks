# AI Sports Picks Dashboard

This repo hosts an automated daily MLB picks dashboard.

## How it works
- **fetcher.py** generates `picks_today.json` with the latest picks.
- **edge_model.py** is where advanced stats logic will live.
- **dashboard.html** shows the picks in a browser.
- A GitHub Action runs every day at **9:00 AM EST** to update picks.

## Setup Instructions
1. Create a new GitHub repo (empty).
2. Upload these files into it.
3. Connect the repo to [Vercel](https://vercel.com/) (one-click free deploy).
4. Your site will be live at `https://yourproject.vercel.app`.
5. Picks refresh daily via GitHub Actions.

Enjoy your one-click AI sports picks website!
