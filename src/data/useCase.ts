// Casos de uso reales del CV, anonimizados: sin cliente ni sector, con lo que se hizo y las cifras que se pueden dar.
// `metric` es opcional: el antes y el después en una línea. Los pasos son siempre problema, qué construí y resultado.

export interface UseCase {
  tag: string;
  title: string;
  metric?: { before: string; after: string };
  steps: { title: string; text: string }[];
  stack: string[];
}

// Cifras de la plataforma de agentes (CV: AI Engineer en NTT Data, desde mayo de 2024).
export const USE_CASE_FACTS = [
  { value: "+5", label: "casos de uso para clientes corporativos" },
  { value: "+20", label: "agentes sobre la misma plataforma" },
  { value: "+20", label: "MCP servers propios" },
  { value: "Equipo de 6", label: "referente técnico de la plataforma" },
];

export const USE_CASES: UseCase[] = [
  {
    tag: "Preventa · cliente anonimizado",
    title: "Agente que estima y presupuesta proyectos",
    metric: { before: "Leer 1-3 documentos de 40-60 páginas", after: "15-30 min de conversación" },
    steps: [
      {
        title: "El problema",
        text: "Para estimar un proyecto había que leer entre uno y tres documentos de 40 a 60 páginas antes de poder dar una cifra.",
      },
      {
        title: "Qué construí",
        text: "Un agente que extrae la documentación con Document Intelligence, cataloga el trabajo y lo presupuesta, con Rundeck como canal de entrada.",
      },
      {
        title: "Resultado",
        text: "La estimación pasa a ser una conversación de entre 15 y 30 minutos con el agente.",
      },
    ],
    stack: ["Agentes", "MCP", "Document Intelligence", "Rundeck"],
  },
  {
    tag: "Infraestructura cloud · cliente anonimizado",
    title: "Agente que revisa el drift de Terraform",
    metric: { before: "100-200 drifts en semanas", after: "Horas" },
    steps: [
      {
        title: "El problema",
        text: "Entre 100 y 200 diferencias (drifts) entre la infraestructura real en Azure y su código de Terraform. Revisarlas llevaba semanas.",
      },
      {
        title: "Qué construí",
        text: "Un agente que exporta el estado real de Azure con aztfexport, lo compara con el código y abre pull requests por lotes de 20 drifts, cada uno anotado.",
      },
      {
        title: "Resultado",
        text: "La revisión pasa de semanas a horas, y cada corrección llega como pull request para que el equipo la valide.",
      },
    ],
    stack: ["Terraform", "aztfexport", "Azure", "MCP"],
  },
  {
    tag: "Desarrollo de software · cliente anonimizado",
    title: "Agente de desarrollo integrado en Jira y Bitbucket",
    metric: { before: "Tarea en Jira", after: "Pull request lista para revisar" },
    steps: [
      {
        title: "El problema",
        text: "Llevar tareas de desarrollo de Jira al código sin sacar al equipo de las herramientas que ya usa.",
      },
      {
        title: "Qué construí",
        text: "Una regla de Jira Automation lanza el agente, que programa la tarea con Claude Code y deja una pull request en Bitbucket.",
      },
      {
        title: "Resultado",
        text: "El equipo recibe una pull request lista para revisar, y nada se integra sin revisión humana.",
      },
    ],
    stack: ["Jira Automation", "Claude Code", "Bitbucket", "MCP"],
  },
  {
    tag: "Coste y operación · plataforma de agentes",
    title: "IA solo donde aporta, y menos tokens",
    steps: [
      {
        title: "El problema",
        text: "El coste en tokens de un agente crecía con cada llamada a herramienta, y la telemetría con OpenLIT (ClickHouse) tenía un sobreconsumo de recursos.",
      },
      {
        title: "Qué construí",
        text: "Apliqué el patrón code mode: el agente escribe código que encadena las herramientas y solo vuelve al modelo con el resultado. Para la telemetría, propuse migrar a MLflow sobre OpenTelemetry.",
      },
      {
        title: "Resultado",
        text: "Menos coste en tokens en ese agente y una telemetría más ligera. El mismo criterio en cada caso: lo determinista se resuelve con código y el modelo se reserva para lo que de verdad lo necesita.",
      },
    ],
    stack: ["Code mode", "OpenTelemetry", "MLflow", "LangChain"],
  },
];
