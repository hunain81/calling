# ZEHN Intelligence

**Self-hosted voice AI agents for phone and web.** Build a conversational agent
in a visual workflow editor, connect it to a phone number, and run it on
infrastructure you control — with the LLM, speech-to-text and text-to-speech
providers you choose.

---

> **About this repository**
>
> ZEHN Intelligence is built on Dograh, an open-source voice AI platform
> released by Zansat Technologies Private Limited under the BSD 2-Clause
> licence. Attribution and the upstream licence text are
> in [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md); retaining that file is a
> condition of use, not a courtesy.
>
> Awards, community links, funding claims and press coverage that belong to the
> upstream project have been removed from this README. They are Dograh's record,
> not ZEHN Intelligence's, and repeating them here would be a
> misrepresentation. See [docs/brand-checklist.md](docs/brand-checklist.md) for
> the remaining places upstream branding still leaks through, and what still
> needs deciding.

---

## What it does

- **Visual workflow builder** — start nodes, agent nodes, global instructions,
  transitions, tool calls and end-call outcomes, edited on a canvas
- **Test before you ship** — talk to the agent in the browser (Test Audio) or
  iterate on prompts in text (Test Chat), replaying and editing turns
- **Phone and web** — inbound and outbound calls over Twilio, Vonage, Telnyx,
  Plivo, Vobiz, Cloudonix or Asterisk ARI; or an embeddable web widget
- **Bring your own models** — any LLM / TTS / STT provider, swapped per workflow
- **Post-call integrations** — webhooks with durable retry, LLM quality review
  (QA nodes), knowledge bases, and scheduling via
  [Cal.com](docs/integrations/calcom.mdx)
- **Built for agents** — an MCP server so Claude Code, Codex or Cursor can
  inspect and edit workflows directly
- **Self-hosted** — one Docker Compose stack; your infrastructure, your data

## Requirements

- Docker and Docker Compose
- ~4 GB RAM free for the running stack (more to build images from source)
- A public hostname or a tunnel if you want inbound phone calls to reach it

## Running it

```bash
docker compose up -d
```

Then open <http://localhost:3010>.

First start pulls several images and can take a few minutes. See
[docs/getting-started/troubleshooting.mdx](docs/getting-started/troubleshooting.mdx)
when something does not come up.

For a deployment that has to receive inbound calls from a carrier, the stack
needs a stable public hostname. A Cloudflare **quick** tunnel gets a new
hostname on every restart and will silently break inbound calls — see the named
tunnel runbook in `growth/research/platform-gaps.md` before putting a client on
it.

### Your first agent

1. Open <http://localhost:3010>.
2. Pick **Inbound** or **Outbound**, name the agent, and describe the use case
   in a line or two (e.g. *screen insurance form submissions for purchase
   intent*).
3. Click **Test Agent**.
4. Use **Test Audio** to talk to it, or **Test Chat** to iterate faster in text.

## Repository layout

| Path | What it is |
| --- | --- |
| `api/` | FastAPI backend, workflow engine, telephony, integrations |
| `api/services/integrations/` | The integration plugin seam — see [the guide](docs/developer/adding-an-integration.md) |
| `ui/` | Next.js frontend |
| `pipecat/` | Vendored voice pipeline |
| `docs/` | Mintlify documentation source |
| `sdk/` | Python and Node client SDKs |
| `docker-compose.yaml` | The full stack: api, ui, postgres, redis, minio, cloudflared |

## Rebranding a deployment

Product name, tagline, description and the copyright line are centralised in
[`ui/src/constants/branding.ts`](ui/src/constants/branding.ts) and driven by
`NEXT_PUBLIC_BRAND_*` environment variables. These are inlined at build time, so
changing them requires rebuilding the UI image — it is not a runtime switch, and
it is not yet per-tenant. See [docs/white-label.md](docs/white-label.md) for what
per-organization branding would take.

Logo geometry, colour tokens and the `/public` assets are not yet
environment-driven; the same document lists them.

## Documentation

The documentation source is in [`docs/`](docs/). It is not currently published
to a public host — every in-product "Docs" link points at a domain that does not
resolve until `NEXT_PUBLIC_DOCS_URL` is set to one you own.

## Licence

BSD 2-Clause — see [LICENSE](LICENSE) and
[THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).
