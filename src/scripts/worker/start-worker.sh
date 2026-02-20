#!/usr/bin/env bash
cd src
exec celery -A app.celery:app worker --loglevel=info