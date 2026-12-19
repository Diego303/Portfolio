// Reparto del Stack por dominio, con los nombres exactos de `skills` en cv.json.
// El icono y el tooltip (keywords) salen del JSON. Si añades una skill al JSON, ponla en un grupo:
// el build falla si alguna queda sin grupo.
export const STACK_GROUPS = [
  {
    title: "Agentic AI",
    skills: [
      "MCP (Model Context Protocol)",
      "RAG",
      "A2A (Agent-to-Agent)",
      "Sistemas multi-agente",
      "LLM Gateway",
      "LiteLLM",
      "Agentic AI",
      "Memoria de agentes",
      "Agent Skills",
      "Prompt & Context Engineering",
      "LangChain",
      "Open WebUI",
      "Ollama",
    ],
  },
  { title: "Desarrollo con IA", skills: ["Claude Code", "OpenAI Codex", "Harness Engineering", "SDD (Spec-Driven Development)"] },
  {
    title: "Seguridad y evaluación de IA",
    skills: ["AI Guardrails", "OWASP Top 10 para LLM y agentes", "EU AI Act", "Evals", "LLM-as-a-judge", "MCP Inspector"],
  },
  {
    title: "Plataforma y DevOps",
    skills: ["Kubernetes", "OpenShift", "Docker", "Terraform", "Ansible", "CI/CD", "Azure", "Azure AI Foundry", "Vault", "Linux", "Bash", "Nginx"],
  },
  { title: "Observabilidad", skills: ["OpenTelemetry", "MLflow", "New Relic"] },
  {
    title: "Backend, datos y ML",
    skills: ["Python", "FastAPI", "API REST", "PostgreSQL", "pgvector", "Rundeck", "Apache Airflow", "TensorFlow", "Keras", "Java"],
  },
  { title: "Herramientas y metodología", skills: ["Git", "GitHub", "Bitbucket", "Jira", "Azure DevOps", "Scrum"] },
  { title: "Frontend", skills: ["JavaScript", "React", "Astro", "Vite", "HTML", "CSS"] },
];
