# Claude Code

Claude Code reads this file; other agents read AGENTS.md. Both give the same guidance:

@AGENTS.md

To use the skills in another project with Claude Code, install them where Claude
Code discovers skills, then start Claude in that project:

```
python scripts/install_skills.py --dest <project>/.claude/skills
```

Use `--dest ~/.claude/skills` for every project. Claude loads a skill when a request
matches its description, or when you type `/<skill-name>`.
