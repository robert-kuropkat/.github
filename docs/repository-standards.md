# Repository setup materials

The studio wiki contains the editable repository setup guide, naming proposal, Git workflow, attributes/asset policy, Pro/Pages delivery notes, and adoption backlog. Start at [Repository setup](https://github.com/robert-kuropkat/Doers-of-Stuff/wiki/Repository-Setup).

## Reusable starters

- `templates/repository/README.md` contains the required entry-point sections without choosing a license.
- `templates/repository/gitattributes-base.txt` is a small text/binary profile; copy to `.gitattributes` only after comparing vendor settings.
- `templates/repository/gitattributes-unity-optional.txt` contains reviewed-format Unity additions and assumes no custom merge driver or LFS installation.
- `.github/PULL_REQUEST_TEMPLATE.md` ties review and evidence to the actual Task.

The `.github` and studio wiki documentation repositories receive the small attributes pilot. No existing game repository is renormalized or migrated. Existing project names, branches, remotes, websites, billing settings, and licenses remain separate decisions.

## Prepare guide and Task issue bodies locally

```powershell
python tools/prepare_onboarding_issues.py --wiki ../Doers-of-Stuff.wiki --config config/repository-setup.json --output .local-output/repository-setup-issues
python tools/prepare_onboarding_issues.py --wiki ../Doers-of-Stuff.wiki --config config/repository-setup.json --output .local-output/repository-setup-issues --check
python tools/prepare_repository_setup_tasks.py --wiki ../Doers-of-Stuff.wiki
python tools/prepare_repository_setup_tasks.py --wiki ../Doers-of-Stuff.wiki --check
```

The first two commands prepare one hub plus six guide bodies. The second pair prepares nine bounded Task proposals from the wiki backlog. All generated content is ignored local output. Real parent, Mission, Vision, assignee, reviewer, and accepted scope must be recorded in GitHub before a Task becomes Ready. Nothing here creates issues or configures live GitHub settings.

Existing onboarding commands/config remain valid. After canonical issue adoption, move to the accepted-issue export pipeline rather than maintaining two independent editable sources.

## Published review drafts

The initial issue drafts are now published with actual parent links. See the [publication register](published-issue-drafts.md) for URLs, source authority, and remaining acceptance gates. The commands above still only prepare/check local files; they do not publish issues.

## Repository labels are a separate setup step

Copy reviewed label definitions after GitHub repository creation and before seeding issues. Git clone and shared templates do not transfer them. The [setup guide](https://github.com/robert-kuropkat/Doers-of-Stuff/wiki/Repository-Setup#step-1a-copy-and-review-repository-labels) includes the demo-to-VN1 command, source selection, conflict checks, and the no-force default. Shared labels and product labels need normalization before either repository is treated as a complete studio baseline.

## Project template defaults

Do not adopt Priority, Size, Effort, or numeric work-estimate fields from a GitHub Project template. Remove these defaults when setting up a studio Project and do not recreate their scores as labels. Use the [work selection and target date policy](work-selection-and-dates.md). Personal repositories and their independent workflows remain outside studio normalization.
