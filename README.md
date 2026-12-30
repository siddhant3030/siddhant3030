<h1 align="center">Hi 👋, I'm Siddhant Singh</h1>
<h3 align="center">An engineer who loves to experiment. I build AI agents and data systems, and write about what breaks.</h3>

<p align="center">
  <a href="https://siddhant3030.github.io"><b>My website</b></a> ·
  <a href="https://github.com/project-tech4dev/sangam">Sangam</a> ·
  <a href="https://asksangam.org">asksangam.org</a> ·
  <a href="https://medium.com/@ssiddhant3030">Medium</a> ·
  <a href="mailto:ssiddhant3030@gmail.com">ssiddhant3030@gmail.com</a>
</p>

<p align="center">
  <picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/siddhant3030/siddhant3030/main/assets/banner-mobile-dark.svg" />
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/siddhant3030/siddhant3030/main/assets/banner-mobile-light.svg" />
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/siddhant3030/siddhant3030/main/assets/banner-wide-dark.svg" />
    <img width="100%" src="https://raw.githubusercontent.com/siddhant3030/siddhant3030/main/assets/banner-wide-light.svg" alt="Animation: a question goes to a supervisor agent, fans out to three researchers, and returns as a cited answer" />
  </picture>
</p>

### 🔨 Now building: [Sangam](https://github.com/project-tech4dev/sangam)

**The problem:** LLM agents are slow, expensive and confidently wrong. I'm working out how to make them reliable enough
to trust with real research: agents that read the open web, cite every claim, stay cheap, and get better from their
own traces.

What that has meant in practice:

- **Multi-agent research.** A supervisor fans work out to parallel researcher agents (LangGraph deep agents) that read
  pages, record cited findings as they go, and save into Postgres. One run researched ~4k organisations in a week.
- **The model writes SQL, code keeps it safe.** The chat agent writes its own SELECTs; they are parsed and regenerated
  with sqlglot, run read-only with a timeout, and as the caller under Postgres row-level security.
- **Decisions in code, not the model.** Scoring and matching run as a deterministic rubric, so the same inputs always
  give the same answer and every point can be explained.
- **Tracing → evals → self-improvement.** Every run is traced in Langfuse; failures become golden questions, and a
  gated loop proposes one fix at a time and must beat the baseline before it merges.
- **Cost.** Prompt caching, model tiers (Opus / Sonnet / Haiku by how hard the work is), and head-to-head model trials
  such as Claude vs DeepSeek.

`Python` `FastAPI` `LangGraph` `Claude` `Postgres + pgvector` `Neo4j` `Next.js` `Langfuse` `Docker` `AWS`

[Repo](https://github.com/project-tech4dev/sangam) · [Live app](https://asksangam.org) · [Generated wiki](https://wiki.asksangam.org)

### 🧠 My AI skills

- **Building agents:** multi-agent systems, autonomous research agents, human-in-the-loop workflows, secure text-to-SQL,
  and [Chat with Data in Dalgo](https://projecttech4dev.org/building-dalgos-ai-copilot-from-user-questions-to-a-stateful-multi-agent-architecture/)
- **Context and memory:** context engineering, long-running workflows, agent skills and
  [persistent memory](https://ssiddhant3030.substack.com/p/write-down-the-why-nine-weeks-of)
- **Evals and observability:** AI evaluations and
  [trace-based analysis](https://projecttech4dev.org/how-tracing-every-run-became-our-path-to-self-improving-ai-agents/)
- **Cost and speed:** model experiments, latency, context use and
  [lower inference cost](https://projecttech4dev.org/how-we-cut-token-usage-in-our-agents/)
- **Security and privacy:** prompt injection prevention, agent permissions, AI architecture reviews across Glific and
  Kaapi, and [protecting personal data](https://github.com/siddhant3030/virelia)
- **Helping teams build with AI:** an
  [AI-assisted development harness](https://projecttech4dev.org/how-the-dalgo-team-uses-ai-assisted-development-workflows/), and help for other
  teams adopting it

**Researching now:** [Graph RAG, agent memory](https://github.com/siddhant3030/ai-learnings/tree/HEAD/research), agent
harness design and self-improving agents.

More about my work and all my posts: [siddhant3030.github.io](https://siddhant3030.github.io)

### 🧪 Experiments

- [**virelia**](https://github.com/siddhant3030/virelia): privacy middleware for AI agents. Masks personal data and
  secrets in prompts, tool calls and MCP traffic before they reach a third-party model, then restores them. Fully local.
- [**ai-learnings**](https://github.com/siddhant3030/ai-learnings): my notebook on agents, engineering harnesses, MCP,
  evals and research.
- [**mcp-erpnext**](https://github.com/siddhant3030/mcp-erpnext): a fork I use to experiment with large MCP tool
  surfaces (120 tools) over an ERP.

### ✍️ Writing

**AI agents (2026)**

- [The engineering architecture behind Sangam](https://projecttech4dev.org/sangams-agents-explained/): four agents, eight helpers, and what each one does
- [Designing Sangam: balancing AI intelligence with code reliability](https://projecttech4dev.org/designing-sangam-balancing-ai-intelligence-with-code-reliability/): what goes to the model and what stays in code
- [How tracing every run became our path to self-improving AI agents](https://projecttech4dev.org/how-tracing-every-run-became-our-path-to-self-improving-ai-agents/)
- [How we cut token usage in our agents](https://projecttech4dev.org/how-we-cut-token-usage-in-our-agents/): an agent re-sends its whole conversation on every call
- [Claude vs DeepSeek: a model trial with Langfuse traces](https://projecttech4dev.org/sangam-scout-%c2%b7-model-trial-case-study-%c2%b7-langfuse-traces/)
- [We asked an AI to research 4k funders in a week. Here is what happened.](https://projecttech4dev.org/we-asked-an-ai-to-research-4k-funders-in-a-week-here-is-what-happened/)
- [Can AI help nonprofits find the right funders? Lessons from building AI agents](https://projecttech4dev.org/can-ai-help-nonprofits-find-the-right-funders-lessons-from-building-ai-agents/)
- [Sangam: one place to find who funds what](https://projecttech4dev.org/sangam-one-place-to-find-who-funds-what-in-indias-social-sector/)
- [Understanding the fundraising challenge for grassroots CSOs](https://projecttech4dev.org/understanding-the-fundraising-challenge-for-grassroots-csos/)

<details>
<summary><b>More writing: data engineering, backend, maps and speech</b></summary>
<br/>

**Data engineering**

- [Exploring data integration with PyAirbyte and Airbyte connectors](https://medium.com/@ssiddhant3030/exploring-data-integration-with-pyairbyte-and-airbyte-connectors-965673b7042e)
- [My journey through building a data pipeline + thoughts on the Jaipur sprint](https://projecttech4dev.org/2022/12/20/my-journey-through-building-a-data-pipeline/)
- [DDP: learning from NGOs](https://projecttech4dev.org/2023/04/04/ddp-learning-from-ngos/)
- [Dev Data Platform: January recap](https://projecttech4dev.org/2023/02/11/dev-data-platform-january-recap/)
- [Jal Jeevan Mission: Arghyam](https://medium.com/@ssiddhant3030/jal-jeevan-mission-arghyam-4bc379c0ff47)
- [A.T.E. Chandra Foundation](https://medium.com/swlh/a-t-e-chandra-foundation-623e27b51a2a)
- [DCP sprint in Mumbai followed by multiple meetings](https://medium.com/@ssiddhant3030/dcp-sprint-in-mumbai-followed-by-multiple-meetings-54b3fa2f2d45)

**Backend and infrastructure**

- [Push notifications with Elixir and iOS](https://blog.devgenius.io/push-notification-with-elixir-and-ios-6c2f80b0c946)
- [WebSockets and channels](https://medium.com/@ssiddhant3030/websockets-and-channels-1cc5f7606272)
- [Log Postgres running queries in Docker](https://medium.com/swlh/log-postgres-running-queries-docker-c5d1d9037833)
- [AWS: SSL/TLS certificates](https://medium.com/@ssiddhant3030/aws-ssl-tls-certificates-53d259ad42de)
- [AWS: what is load balancing?](https://medium.com/swlh/aws-what-is-load-balancing-cc087f7b26d8)
- [Database systems: an introduction](https://medium.com/swlh/database-systems-an-introduction-a7edc2673275)

**Maps and speech**

- [R mapping and Leaflet](https://glific.org/r-mapping-and-leaflet/)
- [Google ASR](https://glific.org/google-asr/)

</details>

### 💼 Earlier work

<details>
<summary><b>Glific, Dalgo, Airbyte, and dbt projects for NGOs</b></summary>
<br/>

- [Glific](https://glific.org): a two-way WhatsApp messaging platform, built in Elixir/Phoenix
- [Dev Data Platform / Dalgo](https://github.com/DevDataPlatform/DDP_backend): an ELT platform on Airbyte, dbt and Superset
- [Airbyte](https://github.com/airbytehq/airbyte): building source connectors
- [R mapping](https://github.com/glific/Rmapping): a mapping proof of concept in R and Leaflet
- dbt transformation projects:
  [SHRI](https://github.com/DevDataPlatform/dbt_shri) ·
  Sneha ·
  [STIR](https://github.com/DevDataPlatform/dbt_stir) ·
  [ATECF](https://github.com/DalgoT4D/dbt_atcef) ·
  [Arghyam](https://github.com/DalgoT4D/dbt_arghyam) ·
  [SHOFCO](https://github.com/DalgoT4D/dbt_shofco) ·
  [Ummeed](https://github.com/DalgoT4D/dbt_ummeed)

</details>

### 🧰 Toolbox

**AI and agents**<br/>
<img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=for-the-badge&logo=langgraph&logoColor=white" alt="LangGraph" /> <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" alt="LangChain" /> <img src="https://img.shields.io/badge/Claude-D97757?style=for-the-badge&logo=claude&logoColor=white" alt="Claude" /> <img src="https://img.shields.io/badge/Langfuse-0A0A0A?style=for-the-badge" alt="Langfuse" /> <img src="https://img.shields.io/badge/MCP-0A0A0A?style=for-the-badge" alt="MCP" />

**Languages and backend**<br/>
<img src="https://skillicons.dev/icons?i=python,fastapi,ts,nextjs,react,elixir,ruby,scala,graphql,r" alt="python, fastapi, ts, nextjs, react, elixir, ruby, scala, graphql, r" /> <img src="https://img.shields.io/badge/Erlang-A90533?style=for-the-badge&logo=erlang&logoColor=white" alt="Erlang" />

**Data**<br/>
<img src="https://skillicons.dev/icons?i=postgres,mysql,mongodb,redis,sklearn,tensorflow" alt="postgres, mysql, mongodb, redis, sklearn, tensorflow" /><br/>
<img src="https://img.shields.io/badge/Neo4j-4581C3?style=for-the-badge&logo=neo4j&logoColor=white" alt="Neo4j" /> <img src="https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="pandas" /> <img src="https://img.shields.io/badge/Airbyte-615EFF?style=for-the-badge&logo=airbyte&logoColor=white" alt="Airbyte" /> <img src="https://img.shields.io/badge/dbt-FF694B?style=for-the-badge" alt="dbt" /> <img src="https://img.shields.io/badge/Superset-20A6C9?style=for-the-badge&logo=apachesuperset&logoColor=white" alt="Superset" />

**Infrastructure**<br/>
<img src="https://skillicons.dev/icons?i=docker,kubernetes,aws,vercel,supabase,githubactions,linux" alt="docker, kubernetes, aws, vercel, supabase, githubactions, linux" />

### 📊 Stats

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/siddhant3030/siddhant3030/main/profile/stats-dark.svg" /><img height="165" src="https://raw.githubusercontent.com/siddhant3030/siddhant3030/main/profile/stats-light.svg" alt="GitHub stats" /></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/siddhant3030/siddhant3030/main/profile/top-langs-dark.svg" /><img height="165" src="https://raw.githubusercontent.com/siddhant3030/siddhant3030/main/profile/top-langs-light.svg" alt="Most used languages" /></picture>
</p>
<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://github-readme-streak-stats.herokuapp.com/?user=siddhant3030&hide_border=true&theme=github-dark-blue" /><img height="165" src="https://github-readme-streak-stats.herokuapp.com/?user=siddhant3030&hide_border=true" alt="Contribution streak" /></picture>
</p>
