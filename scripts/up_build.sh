#!/bin/sh
exec docker compose up --build -d --wait --wait-timeout 180
