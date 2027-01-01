#!/bin/bash
# Vercel build step: install deps and collect static files so WhiteNoise
# can serve them from staticfiles/ in the serverless function.
# NOTE: migrations/seed are NOT run here. Run them once against Supabase
# from your own machine (see README "Deployment" section).
set -e
pip install -r requirements.txt
python manage.py collectstatic --noinput
