# Reddit Public Post Monitor

A personal, non-commercial, read-only script for monitoring public subreddit posts.

## Purpose

This repository is a minimal reviewable version of a personal script that reads public Reddit posts for personal analysis and monitoring.

## What it does

- Reads public posts from a small set of subreddits
- Uses Reddit OAuth
- Uses a clear User-Agent
- Supports low-volume personal use

## What it does not do

- No posting
- No commenting
- No voting
- No messaging
- No moderation actions
- No private data access
- No AI or machine learning training
- No redistribution of raw Reddit data

## Requested API scope

`read`

## Intended subreddits

- `r/python`
- `r/programming`
- `r/MachineLearning`

Replace these with the actual subreddits you want to monitor before sharing this repository.

## Rate limits

This script is intended for low-volume personal use and should remain below Reddit's standard API limits.

## Setup

1. Copy `.env.example` to `.env`
2. Fill in your Reddit API credentials
3. Install dependencies
4. Run the script

```bash
pip install -r requirements.txt
python fetch_posts.py
```

## Environment variables

- `REDDIT_CLIENT_ID`
- `REDDIT_CLIENT_SECRET`
- `REDDIT_USER_AGENT`
- `REDDIT_SUBREDDITS`

## Compliance notes

This script is intended for personal, non-commercial use only. It is designed to:

- use OAuth for API access
- identify itself with a clear User-Agent
- read only public subreddit content
- avoid collecting private user data
- avoid using Reddit data for AI or ML training
- avoid redistributing raw Reddit data
- delete stored content if required by Reddit policy

## Repository note for Reddit review

This repository is meant to provide Reddit with a simple, reviewable example of the code that will access the API.
