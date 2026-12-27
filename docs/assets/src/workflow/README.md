# README workflow

The [Archify workflow source](agent-youtube.workflow.json) follows the routing
and approval rules in the
[agent definition](../../../../agents/agent-youtube.md). It shows the drafting
path and the optional channel change, not every tool. Drafting does not require
OAuth; a channel change needs the operator install, OAuth and the owner's
confirmation.

Export [dark](../../workflow-dark.svg) and [light](../../workflow-light.svg)
from the checkout root with
[Archify d6b0f71][archify],
the [Post-GitHub](https://github.com/CalvoDevs/post-github) exporter and the
[Creative Stack styling pass](style-workflow.py). `skill_dir` is the Post-GitHub
checkout or installed skill; `archify_dir` is the pinned Archify skill root.

```bash
free -m # At least 2500 MiB available before starting Chrome.
scratch=$(mktemp -d -p /var/tmp)
TMPDIR="$scratch" python3 -B "$skill_dir/scripts/diagram.py" \
  docs/assets/src/workflow/agent-youtube.workflow.json "$scratch/workflow" \
  --archify-dir "$archify_dir"
description="In Pi, delegate a brief. The agent reads the creator"
description="$description voice profile and skill, prepares and checks a"
description="$description draft, and uses TubeMaster for a channel change"
description="$description only after explicit confirmation."
python3 -B docs/assets/src/workflow/style-workflow.py \
  "$scratch/workflow" docs/assets/workflow --description "$description" \
  --footer 'Draft only unless you approve a change.'
```

[archify]: https://github.com/tt-a1i/archify/tree/d6b0f71f25a3337ed2fcd09c973cacf67be7baba
