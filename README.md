# evolution-skills

Personal Codex skills for repeatable content and workflow production.

## Skills

- `crafting-xhs-industry-posts`: turn industry-chain investment or business topics into sourced, publish-safe Xiaohongshu packages with cover images, carousel cards, vertical video, editable voiceover narration, captions, hashtags, and watchlists.

## Install

Install directly from GitHub with Codex's skill installer:

```bash
python3 ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo evlt-perft/evolution-skills \
  --path skills/crafting-xhs-industry-posts
```

Then restart Codex to pick up the new skill.

Manual install is also possible:

```bash
git clone git@github.com:evlt-perft/evolution-skills.git
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -R evolution-skills/skills/crafting-xhs-industry-posts "${CODEX_HOME:-$HOME/.codex}/skills/"
```

## Maintain

Validate a skill before committing:

```bash
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py \
  skills/crafting-xhs-industry-posts
python3 -m py_compile skills/crafting-xhs-industry-posts/scripts/make_xhs_video.py
```

Keep repo-level docs here. Inside each skill folder, keep only `SKILL.md` and resources that directly support the skill.
