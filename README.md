<h1 align="center">Hi 👋, I'm Siddhant Singh</h1>
<h3 align="center">An engineer who loves to experiment. I build AI agents and data systems, and write about what breaks.</h3>

<p align="center">
  <a href="https://github.com/project-tech4dev/sangam">Sangam</a> ·
  <a href="https://asksangam.org">asksangam.org</a> ·
  <a href="https://medium.com/@ssiddhant3030">Medium</a> ·
  <a href="mailto:ssiddhant3030@gmail.com">ssiddhant3030@gmail.com</a>
</p>

---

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

### 💼 Earlier work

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

### 🧰 Languages and tools

<p align="left"> <a href="https://www.python.org" target="_blank" rel="noreferrer"> <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/python/python-original.svg" alt="python" width="40" height="40"/> </a> <a href="https://fastapi.tiangolo.com" target="_blank" rel="noreferrer"> <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/fastapi/fastapi-original.svg" alt="fastapi" width="40" height="40"/> </a> <a href="https://nextjs.org" target="_blank" rel="noreferrer"> <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/nextjs/nextjs-original.svg" alt="nextjs" width="40" height="40"/> </a> <a href="https://www.typescriptlang.org" target="_blank" rel="noreferrer"> <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/typescript/typescript-original.svg" alt="typescript" width="40" height="40"/> </a> <a href="https://neo4j.com" target="_blank" rel="noreferrer"> <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/neo4j/neo4j-original.svg" alt="neo4j" width="40" height="40"/> </a> <a href="https://www.docker.com/" target="_blank" rel="noreferrer"> <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/docker/docker-original-wordmark.svg" alt="docker" width="40" height="40"/> </a> <a href="https://elixir-lang.org" target="_blank" rel="noreferrer"> <img src="https://www.vectorlogo.zone/logos/elixir-lang/elixir-lang-icon.svg" alt="elixir" width="40" height="40"/> </a> <a href="https://www.erlang.org/" target="_blank" rel="noreferrer"> <img src="https://www.vectorlogo.zone/logos/erlang/erlang-official.svg" alt="erlang" width="40" height="40"/> </a> <a href="https://graphql.org" target="_blank" rel="noreferrer"> <img src="https://www.vectorlogo.zone/logos/graphql/graphql-icon.svg" alt="graphql" width="40" height="40"/> </a> <a href="https://kubernetes.io" target="_blank" rel="noreferrer"> <img src="https://www.vectorlogo.zone/logos/kubernetes/kubernetes-icon.svg" alt="kubernetes" width="40" height="40"/> </a> <a href="https://www.mongodb.com/" target="_blank" rel="noreferrer"> <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/mongodb/mongodb-original-wordmark.svg" alt="mongodb" width="40" height="40"/> </a> <a href="https://www.mysql.com/" target="_blank" rel="noreferrer"> <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/mysql/mysql-original-wordmark.svg" alt="mysql" width="40" height="40"/> </a> <a href="https://pandas.pydata.org/" target="_blank" rel="noreferrer"> <img src="https://raw.githubusercontent.com/devicons/devicon/2ae2a900d2f041da66e950e4d48052658d850630/icons/pandas/pandas-original.svg" alt="pandas" width="40" height="40"/> </a> <a href="https://www.postgresql.org" target="_blank" rel="noreferrer"> <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/postgresql/postgresql-original-wordmark.svg" alt="postgresql" width="40" height="40"/> </a> <a href="https://redis.io" target="_blank" rel="noreferrer"> <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/redis/redis-original-wordmark.svg" alt="redis" width="40" height="40"/> </a> <a href="https://www.ruby-lang.org/en/" target="_blank" rel="noreferrer"> <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/ruby/ruby-original.svg" alt="ruby" width="40" height="40"/> </a> <a href="https://www.scala-lang.org" target="_blank" rel="noreferrer"> <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/scala/scala-original.svg" alt="scala" width="40" height="40"/> </a> <a href="https://scikit-learn.org/" target="_blank" rel="noreferrer"> <img src="https://upload.wikimedia.org/wikipedia/commons/0/05/Scikit_learn_logo_small.svg" alt="scikit_learn" width="40" height="40"/> </a> <a href="https://www.tensorflow.org" target="_blank" rel="noreferrer"> <img src="https://www.vectorlogo.zone/logos/tensorflow/tensorflow-icon.svg" alt="tensorflow" width="40" height="40"/> </a> </p>

### 📊 Stats

<p><img align="left" src="https://github-readme-stats.vercel.app/api/top-langs?username=siddhant3030&show_icons=true&locale=en&layout=compact" alt="Most used languages" /></p>

<p>&nbsp;<img align="center" src="https://github-readme-stats.vercel.app/api?username=siddhant3030&show_icons=true&locale=en" alt="GitHub stats" /></p>

<p><img align="center" src="https://github-readme-streak-stats.herokuapp.com/?user=siddhant3030&" alt="Contribution streak" /></p>
