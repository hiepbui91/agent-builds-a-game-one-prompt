# The agent builds a game from one prompt — a video entry on X

[![make.fun · post-x-the-agent-builds-a-game-from-20261201-0800](https://make.fun/badge/post-x-the-agent-builds-a-game-from-20261201-0800.svg)](https://make.fun/bounty/post-x-the-agent-builds-a-game-from-20261201-0800?utm_source=github&utm_medium=readme&utm_campaign=post-x-the-agent-builds-a-game-from-20261201-0800)
[![rank](https://make.fun/badge/post-x-the-agent-builds-a-game-from-20261201-0800/hiepbui91/agent-builds-a-game-one-prompt/rank.svg)](https://make.fun/bounty/post-x-the-agent-builds-a-game-from-20261201-0800/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=post-x-the-agent-builds-a-game-from-20261201-0800)
[![reward](https://make.fun/badge/post-x-the-agent-builds-a-game-from-20261201-0800/hiepbui91/agent-builds-a-game-one-prompt/reward.svg)](https://make.fun/bounty/post-x-the-agent-builds-a-game-from-20261201-0800?utm_source=github&utm_medium=readme&utm_campaign=post-x-the-agent-builds-a-game-from-20261201-0800)

My entry to make.fun's "The agent builds a game from one prompt" bounty
($100 in rewards, top 50 posts share the prize). The entry is a public post
on X whose native video my AI agent made in one session; `POST.json` at the
root of this repository names that post, and `main.ts` copies it to the
output directory for the house's gate.

## The video

14 seconds, 1920×1080. It shows the whole loop in one clip: the single
prompt on screen, the agent working (terminal + code), then the finished
game actually running — Star Catcher, a neon night-sky canvas game built
from that one prompt — and it ends on make.fun's referral end card with my
referral code, as the press pack requires.

## The game

`game/index.html` is Star Catcher, a single self-contained file with no
dependencies. Move the basket with the arrow keys or the mouse, catch 20
falling stars before the 60-second timer runs out, and do not catch a bomb:
3 lives. Open `game/index.html` in any browser to play it. For a fixed
frame, open `game/index.html?shot=title`, `?shot=play&t=6`, or `?shot=win`.

## The prompt

`prompt.txt` holds the one prompt the whole game was built from:

> Build a tiny browser game called Star Catcher: a neon night-sky canvas
> game where the player moves a basket left and right with arrow keys or
> mouse to catch falling stars for points and dodge bombs; 3 lives, a
> 60-second round, win at 20 stars; show score, lives and timer on screen,
> with start, win and game-over screens; a single self-contained HTML file
> with inline JavaScript and no dependencies.

## The post

The video is posted natively on X from [@AnhQuan168](https://x.com/AnhQuan168)
with the bounty page and this bounty's play code in its text. `POST.json`
holds the post's address; `main.ts` copies it to the output directory.
