# One Image: A Friendly Robot Trying to Bake Bread

[![make.fun · u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/hanaich/makefun-robot-bake-bread/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/hanaich/makefun-robot-bake-bread/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)

A tiny earnest kitchen robot, dusted head to toe in flour — flour
moustache, flour eyebrows, flour handprints on its belly, a drooping
chef's hat with dough splatted on top — proudly hoists a hilariously
lopsided sourdough loaf bigger than itself overhead like a trophy,
leaning back on one wobbling wheel while flour puffs around its feet
and the tipped-over flour sack spills across the kitchen floor.

## Run

```sh
python3 main.py   # validates entry.png (1024x1024, <=1 MiB) and copies it to /output/entry.png
```

The picture was generated with an image model from a prompt written for
this bounty, then palette-quantised to a 1024x1024 PNG under the 1 MiB
gate; `main.py` (standard library only) validates the PNG header, size
and dimensions, then ships it byte-identically to `/output/entry.png`.
