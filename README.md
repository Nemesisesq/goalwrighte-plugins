# Goalwrighte plugins

Connect Claude Code, Codex or Antigravity to [Goalwrighte](https://app.goalwrighte.com): QA for teams that
don't have QA. Describe a user journey in plain language, and Goalwrighte's agent walks it in a
real browser on your Site and reports what it saw.

Each plugin adds the Goalwrighte MCP server (`https://app.goalwrighte.com/mcp`) and a skill
that tells the agent when and how to run Goals.

## Claude Code

```
/plugin marketplace add Nemesisesq/goalwrighte-plugins
/plugin install goalwrighte@goalwrighte
```

Then run `/mcp`, choose `goalwrighte`, and Authenticate. Your browser opens Goalwrighte; sign in
(a free account works) and pick the Workspace the agent acts in.

## Codex

```
codex plugin marketplace add Nemesisesq/goalwrighte-plugins
codex plugin add goalwrighte@goalwrighte
codex mcp login goalwrighte
```

## Antigravity

```
agy plugin install https://github.com/Nemesisesq/goalwrighte-plugins/tree/main/plugins/goalwrighte
```

Your browser opens Goalwrighte to sign in when the plugin first connects.

## Try it

Ask your agent: "Check the sign-up flow on my Site with Goalwrighte." No Site yet? Ask it to try
Goalwrighte's sample Site.

## Headless and CI

Skip the plugin and pass a Full access Workspace API token from the Workspace page:

```
claude mcp add --transport http goalwrighte https://app.goalwrighte.com/mcp \
  --header "Authorization: Bearer gwc_..."
```

## License

[MIT](LICENSE)
