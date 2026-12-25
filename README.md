# MedFuzz

Finds the smallest realistic CT change that makes a stroke segmentation model split or lose a lesion.

**Target:** MICCAI 2027. Abstract 11 February 2027, paper 25 February 2027.

## Team

| Who | GitHub | Model | Method |
|---|---|---|---|
| Ikram | | DeepLab or Mamba | MedFuzz |
| Razane | [MarRazane](https://github.com/MarRazane) | nnU-Net ResEnc M | B1, B3 |
| Amani | [OthmaneAmani](https://github.com/OthmaneAmani) | PocketNet | B2 |

Each model is tested with B1, B2, B3 and MedFuzz. Tasks and deadlines: [docs/TODO.md](docs/TODO.md)

## Folders

```
data/                     dataset notes and Kaggle link (no scans here)
preprocessing/            the same preprocessing for all models
methods/
    shared/               CT changes, validity check, failure rule, call counter
    b1_one_at_a_time/
    b2_random/
    b3_genetic_dice/
    medfuzz/
models/
    nnunet_resenc/
    pocketnet/
    deeplab_or_mamba/
notebooks/                Kaggle notebooks
results/                  small tables and figures
docs/                     to-do list
requirements.txt          environment
```

Every folder has a README with the owner, the deadline and what goes inside.

## How we work

1. One branch per task, for example `amani/b2-random`.
2. Open a pull request when it is ready. One teammate looks at it before the merge.
3. Update your status in `docs/TODO.md`.
4. Never commit scans, masks, weights or passwords.
