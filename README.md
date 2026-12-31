# n8n-nodes-skip-the-rest

An [n8n](https://n8n.io/) community node for [Skip The Rest](https://skiptherest.com/api). It looks up what online software costs for your number of people, and finds or compares tools for a small team. Behind each price stand the page of the maker and the day it was read there.

It needs no account and no key.

## Install

In n8n: **Settings**, **Community nodes**, **Install**, then `n8n-nodes-skip-the-rest`. See n8n's own [installation guide](https://docs.n8n.io/integrations/community-nodes/installation/).

## Operations

**Tool**

- **Get Cost**: what a tool costs for your number of people, which plan that is, how it was counted, and what a year at once saves
- **Get**: the plans, limits and terms of one tool, and what it can't do
- **Find**: tools that fit the work, the team and the budget, from your own words
- **Compare**: two to four tools beside each other

**Price Change**

- **Get Many**: the price changes we saw since a day, of every tool or of one. No change in that time gives no items, so the rest of the workflow doesn't run.

## Two workflows to begin with

**What do our tools cost us?** A sheet with a tool and its number of people per row, then **Get Cost** with `{{ $json.tool }}` and `{{ $json.people }}`. `costs.a_year` is the sum for a year, `costs.currency` its currency and `costs.seen_at` where the price stands.

**Tell me when a price changes.** A schedule, every Monday. Then **Price Change: Get Many** with Since at `{{ $now.minus({ days: 7 }).toISO() }}`, then a message to your team.

A tool that isn't there gives an error (status 404). Set **On Error** to **Continue** when your list may hold one.

## What it sends

Only what you fill in: the tool, the number of people and your words. It goes to skiptherest.com and nowhere else. The [privacy page](https://skiptherest.com/privacy) says what is kept.

## Tried with

n8n 2, self-hosted. The workflow in `.github/workflows/test.yml` installs the packed node in a fresh n8n and runs every operation against the real API.

## Links

- [The API](https://skiptherest.com/api)
- [n8n's documentation on community nodes](https://docs.n8n.io/integrations/community-nodes/)

MIT licence.
