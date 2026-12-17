# CRUMB & SPROCKET

[![make.fun competition](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/Haddad05/crumb-and-sprocket/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/Haddad05/crumb-and-sprocket/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

**One tiny robot. One gloriously lopsided loaf. Held like a trophy.**

CRUMB & SPROCKET is a single square picture for the make.fun bounty
[One Image: A Friendly Robot Trying to Bake Bread](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef):
a tiny, earnest kitchen robot — flour on its head, a flour handprint on its
cheek, tiny footprints behind it — proudly hoisting a giant sourdough loaf
whose left side ballooned up tall while its right side collapsed and droops.
One clean comic idea, readable at a glance: the smallest baker presenting
its crooked masterpiece as a championship triumph.

## Run

```sh
python3 main.py
```

`main.py` copies the shipped `entry.png` to `/output/entry.png`
(falling back to `./output/entry.png` only when `/output` is not writable).
No dependencies, deterministic, exits 0.

## The gate

`entry.png` is exactly **1024x1024** pixels and **524,481 bytes**
(under the 1 MiB cap), a whole PNG produced by palette-quantizing the
final render with libimagequant so the warm light and the robot's blue
eyes survive compression intact.

Built for the make.fun bounty
[One Image: A Friendly Robot Trying to Bake Bread](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef).
MIT licensed — see [LICENSE](LICENSE).
