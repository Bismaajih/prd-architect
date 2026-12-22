# PRD Architect

**[Bismaajih](https://github.com/Bismaajih)** · Agent Skills · Markdown · [MIT](LICENSE)

Turn a feature idea into a product requirements document (PRD) that defines the user problem, the release scope, and how to test each requirement. You can also review a draft, reconcile conflicting versions, or break an approved plan into tasks and dependencies.

PRD Architect uses English by default. Ask for another language in your request if you prefer.

[See a sample PRD](skills/prd-architect/references/example.md) · [Read the skill](skills/prd-architect/SKILL.md) · [View the tests](docs/testing.md)

## Choose a format

| Where you work | What to use | How to start |
| --- | --- | --- |
| ChatGPT, Claude, Gemini, DeepSeek, Grok, or a local chat model | [Short prompt](portable/prompt.txt) | Paste the prompt and add your brief in the same message. |
| Chat with file attachments | [Standalone guide](portable/PRD-Architect.md) | Attach the guide and ask the assistant to apply it to your brief. The file includes the template and example. |
| Custom GPT or Gem | [Short prompt](portable/prompt.txt) | Paste it into the instructions field. Where supported, add the full guide as reference material and try a sample request in preview. |
| Claude with skill uploads enabled | [Skill ZIP](portable/prd-architect.zip) | Download this ZIP, upload it as a skill, and enable it. The archive contains the skill folder. |
| Codex, Claude Code, OpenCode, Gemini CLI, Copilot, or another Agent Skills client | [Skill folder](skills/prd-architect) | Follow the [local installation instructions](#local-installation). |

## Try it

After adding the prompt or installing the skill, send this request.

> Use PRD Architect to draft a short PRD for booking six meeting rooms in 30-minute slots. Prevent double bookings. Leave calendar integration for a later release. State assumptions, break the work into tasks, and check that each task maps to an acceptance criterion.

If you're still exploring the idea, add “Ask me about the most important decision first.” If you want a draft immediately, add “Proceed without questions and flag unresolved decisions.”

| Goal | Example request |
| --- | --- |
| Review | Review this PRD. Rank issues by impact, cite the relevant IDs, and suggest tests. Leave the document unchanged. |
| Merge | Reconcile drafts A and B. Preserve approved decisions and map the original IDs for QA. |
| Plan | Break this PRD into small tasks. Identify blocked work and check for circular dependencies. |

## Local installation

Clone the repository and run the installer with Python 3.10 or newer. It uses only the Python standard library.

```sh
git clone https://github.com/Bismaajih/prd-architect.git
cd prd-architect
python tools/install.py shared claude --dry-run
python tools/install.py shared claude
```

This installs the skill for your user account in two locations. Use just `shared` or `claude` if you only need one. Start a new session after installation.

The installer checks all destinations before writing. It skips identical copies and stops if it finds a different version. Updating the repository leaves installed copies unchanged.

| Target | User directory | Project directory |
| --- | --- | --- |
| `shared` | `~/.agents/skills` | `.agents/skills` |
| `claude` | `~/.claude/skills` | `.claude/skills` |
| `gemini` | `~/.gemini/skills` | `.gemini/skills` |
| `copilot` | `~/.copilot/skills` | `.github/skills` |
| `opencode` | `~/.config/opencode/skills` | `.opencode/skills` |

Prefer `shared` when your client supports the shared directory. For a single project or a custom skills directory, replace the sample paths below with your own.

```sh
python tools/install.py shared --project "/path/to/project"
python tools/install.py --dest "/path/to/other/skills"
```

Without Python, copy the entire `skills/prd-architect` folder into the client's skills directory. Check that the resulting path ends in `skills/prd-architect/SKILL.md`. Compare existing copies before replacing them.

### Optional installation with the skills CLI

With a compatible Node.js installation, run these commands from the repository root. The first lists available skills. The second installs PRD Architect for the named clients. Choose your targets from the [CLI agent list](https://github.com/vercel-labs/skills/blob/v1.12.2/docs/agents.md). Use one installation method per client to avoid duplicate copies.

```sh
npx skills@1.12.2 add . --list
npx skills@1.12.2 add . --skill prd-architect --global --agent cursor gemini-cli --copy
```

Review the third-party CLI's [telemetry settings](https://github.com/vercel-labs/skills/blob/v1.12.2/docs/troubleshooting.md) before installing. The Python installer works offline from a local checkout.

## Invoke the skill

- **Codex** — `$prd-architect Draft a PRD for saved books.`
- **Claude Code** — `/prd-architect Review this PRD and identify missing acceptance checks.`
- **OpenCode, Gemini CLI, and Copilot** — Ask the agent to use `prd-architect` for the task. Automatic selection and command menus vary by client.
- **General chat** — Paste the prompt or attach the guide in the same conversation. A chat assistant needs the actual instructions to use a local skill.

## Check a plan and rebuild the package

You can use the guide without a terminal. If the assistant cannot access your project, provide relevant excerpts. The optional Python checker validates links in the [compact record format](skills/prd-architect/references/trace.md). A passing result leaves product testing and stakeholder approval outstanding.

```sh
python skills/prd-architect/scripts/check_trace.py skills/prd-architect/references/example.md --handoff --json
python tools/build.py --check
python -B -m unittest discover -s tests -v
```

After editing `skills/prd-architect`, run `python tools/build.py` to regenerate the standalone guide and ZIP. Edit the short prompt separately to keep it concise.

## License

Copyright © 2026 Bismaajih. Released under the [MIT License](LICENSE).

You may use, modify, and distribute the project, including commercially. Include the copyright and permission notices in all copies or substantial portions. When distributing the short prompt separately, include the [portable license](portable/LICENSE).

## Platform documentation

[Agent Skills](https://agentskills.io/specification) · [Codex](https://developers.openai.com/codex/skills/) · [Claude Code](https://code.claude.com/docs/en/skills) · [Claude Skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) · [Gemini CLI](https://geminicli.com/docs/cli/skills/) · [OpenCode](https://opencode.ai/docs/skills/) · [GitHub Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) · [GPT](https://help.openai.com/en/articles/8554397-creating-a-gpt) · [Gem](https://support.google.com/gemini/answer/15235603?hl=en)
