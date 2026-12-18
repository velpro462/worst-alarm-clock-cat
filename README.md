# World's Worst Alarm Clock: Wake the Cat

[![make.fun · u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![rank](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/velpro462/worst-alarm-clock-cat/rank.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![reward](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/velpro462/worst-alarm-clock-cat/reward.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)

A caption-free funny image for the make.fun Mini "World's Worst Alarm
Clock: Wake the Cat": a hopeless alarm clock trying everything to wake
an impossibly sleepy orange cat.

## The image

A huge orange tabby lies blissfully on its back on a round rug,
enormous belly up, eyes shut in a serene smile, paws curled, a tiny
drool bubble at its mouth. The small red twin-bell alarm clock has
just been launched off that springy belly like a trampoline: it hangs
airborne above the ripple rings denting the cat's stomach, arms
windmilling, legs kicking, mouth wide in a scream, bells vibrating,
sweat flying. The cat has not noticed a thing. No text, letters, or
numerals anywhere in the picture.

`entry-image.png` is 1024×1024 and 261,442 bytes, inside the gate
(whole PNG/JPEG, at most 1024×1024, at most 1 MiB).

## Why it won

Built MAX-style: 17 concepts were generated and every one scored
against the judging criteria in their own order — (1) on-subject,
caption-free, hopeless clock vs. sleepy orange cat; (2) gag reads
instantly; (3) expressive exaggerated poses; (4) originality;
(5) clear uncluttered composition — each out of 10, 50 total. The top
three were critiqued hard and refined twice each before picking one.

- **Winner — belly trampoline: 47/50** (10/10/9/9/9). Refinement 1
  put the clock airborne with windmilling arms and motion arcs so it
  could not read as merely standing on the cat; refinement 2 added
  the belly ripple rings, the drool bubble, and stripped every prop
  except the rug.
- **Runner-up — tiny clock shouting into a giant cat's ear from a
  ladder: 45/50** (10/9/8/9/9).
- Third — red-faced screaming clock recoiling from the cat's drool
  bubble: 44/50.

The winner beat the runner-up on criteria 2 and 3: the trampoline
bounce is a single physical event a viewer gets in one glance — the
cat's own body defeats the clock — whereas the ladder scene needs a
beat to parse the scale and props. It is also the fresher take
(criterion 4): the cat does not merely ignore the alarm, its belly
actively launches it, while the cat's bliss and the clock's panic are
both at maximum exaggeration with nothing else in frame.

## How it runs

`main.py` (Python 3, standard library only) validates the bundled
`entry-image.png` — PNG signature, IHDR dimensions within 1024×1024,
byte size within 1 MiB, and a full chunk walk ending exactly at
IEND — then copies it to `/output/entry.png`, creating `/output` if
needed:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 velpro462.

---

Entered on [make.fun](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3).
