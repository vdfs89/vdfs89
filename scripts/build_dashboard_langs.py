import os

# Repository root: the parent of scripts/
REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import re


DETECT_SCRIPT = """    <script>
    /* Root page serves English. Send pt-* / es-* browsers to their variant once
       per session; picking a language from the toggle sticks for the session. */
    (function () {
        try {
            if (sessionStorage.getItem('langChosen')) return;
            var lang = (navigator.language || navigator.userLanguage || '').toLowerCase();
            var target = lang.indexOf('pt') === 0 ? '__PT__'
                       : lang.indexOf('es') === 0 ? '__ES__'
                       : null;
            if (target) {
                sessionStorage.setItem('langChosen', '1');
                location.replace(target);
            }
        } catch (e) { /* storage blocked: stay on English */ }
    })();
    </script>
"""


def join_string_literals(html):
    """Collapse JS string concatenations ("a " + "b") into one literal.

    The translation table is keyed on whole sentences, so a sentence split
    across several literals never matched and shipped untranslated.
    """
    return re.sub(r'"[ \t]*\+\s*\n\s*"', '', html)


def with_lang_detect(en_html, pt_file, es_file):
    """Root page is English plus a one-shot browser-language redirect."""
    script = DETECT_SCRIPT.replace('__PT__', pt_file).replace('__ES__', es_file)
    charset = '<meta charset="UTF-8">'
    return en_html.replace(charset, charset + '\n' + script, 1)

def main():
    base_dir = REPO_DIR
    with open(os.path.join(base_dir, 'dashboard.en.html'), 'r', encoding='utf-8') as f:
        content = f.read()

    replacements = {
        # Nav sidebar
        '>\n      Overview\n    </button>': ('>\n      Visão Geral\n    </button>', '>\n      Visión General\n    </button>'),
        '>\n      Profile\n    </button>': ('>\n      Perfil\n    </button>', '>\n      Perfil\n    </button>'),
        '>\n      Experience\n    </button>': ('>\n      Experiência\n    </button>', '>\n      Experiencia\n    </button>'),
        '>\n      Education\n    </button>': ('>\n      Formação\n    </button>', '>\n      Educación\n    </button>'),
        '>\n      Projects &amp; Stack\n    </button>': ('>\n      Projetos &amp; Stack\n    </button>', '>\n      Proyectos &amp; Stack\n    </button>'),
        '>\n      Certifications\n    </button>': ('>\n      Certificações\n    </button>', '>\n      Certificaciones\n    </button>'),
        '>\n      Achievements\n    </button>': ('>\n      Conquistas\n    </button>', '>\n      Logros\n    </button>'),
        '>\n      AI Assistant\n    </button>': ('>\n      Assistente de IA\n    </button>', '>\n      Asistente de IA\n    </button>'),

        # Section 1
        '<h3>Connect</h3>': ('<h3>Conectar</h3>', '<h3>Conectar</h3>'),
        'Official channels and portfolio.': ('Canais oficiais e portfólio.', 'Canales oficiales y portafolio.'),
        
        # Section 2
        '<h2 class="secao-titulo">Profile</h2>': ('<h2 class="secao-titulo">Perfil</h2>', '<h2 class="secao-titulo">Perfil</h2>'),
        'executive summary · data · guidelines · pillars': ('resumo executivo · dados · diretrizes · pilares', 'resumen ejecutivo · datos · directrices · pilares'),
        '<h3>Executive Summary</h3>': ('<h3>Resumo Executivo</h3>', '<h3>Resumen Ejecutivo</h3>'),
        '<h3>Data</h3>': ('<h3>Dados</h3>', '<h3>Datos</h3>'),
        '<h3>Professional Guidelines</h3>': ('<h3>Diretrizes Profissionais</h3>', '<h3>Directrices Profesionales</h3>'),
        '<h3>Expertise Pillars</h3>': ('<h3>Pilares de Especialidade</h3>', '<h3>Pilares de Especialidad</h3>'),

        # Section 3
        '<h2 class="secao-titulo">Experience</h2>': ('<h2 class="secao-titulo">Experiência</h2>', '<h2 class="secao-titulo">Experiencia</h2>'),

        # Section 4
        '<h2 class="secao-titulo">Education</h2>': ('<h2 class="secao-titulo">Formação</h2>', '<h2 class="secao-titulo">Educación</h2>'),
        'ongoing academic education': ('formação acadêmica em andamento', 'educación académica en curso'),

        # Section 5
        '<h2 class="secao-titulo">Projects &amp; Tech Stack</h2>': ('<h2 class="secao-titulo">Projetos &amp; Tech Stack</h2>', '<h2 class="secao-titulo">Proyectos &amp; Tech Stack</h2>'),
        'real systems, in production or active evolution': ('sistemas reais, em produção ou evolução ativa', 'sistemas reales, en producción o evolución activa'),
        '<h3>Full Tech Stack</h3>': ('<h3>Tech Stack Completa</h3>', '<h3>Tech Stack Completa</h3>'),

        # Section 6
        '<h2 class="secao-titulo">Certifications</h2>': ('<h2 class="secao-titulo">Certificações</h2>', '<h2 class="secao-titulo">Certificaciones</h2>'),
        'certification in progress + continuous education': ('certificação em andamento + educação contínua', 'certificación en curso + educación continua'),
        'Hours distribution by area': ('Distribuição de horas por área', 'Distribución de horas por área'),
        'Top skills by XP (DIO)': ('Principais habilidades por XP (DIO)', 'Principales habilidades por XP (DIO)'),

        # Section 7
        '<h2 class="secao-titulo">Achievements</h2>': ('<h2 class="secao-titulo">Conquistas</h2>', '<h2 class="secao-titulo">Logros</h2>'),

        # Section 8
        '<h2 class="secao-titulo">AI Assistant</h2>': ('<h2 class="secao-titulo">Assistente de IA</h2>', '<h2 class="secao-titulo">Asistente de IA</h2>'),
        'ask about projects, tech stack, experience or contact': ('pergunte sobre projetos, stack, experiência ou contato', 'pregunta sobre proyectos, stack, experiencia o contacto'),
        'placeholder="type your question..."': ('placeholder="digite sua pergunta..."', 'placeholder="escribe tu pregunta..."'),
        '>SEND<': ('>ENVIAR<', '>ENVIAR<'),

        # DATA replacements
        'Curitiba, PR, Brazil': ('Curitiba, PR, Brasil', 'Curitiba, PR, Brasil'),
        'Open to remote opportunities (Brazil & global)': ('Aberto a oportunidades remotas (Brasil e global)', 'Abierto a oportunidades remotas (Brasil y global)'),
        'AVAILABLE FOR OPPORTUNITIES': ('DISPONÍVEL PARA OPORTUNIDADES', 'DISPONIBLE PARA OPORTUNIDADES'),
        'Years of mission-critical operations': ('Anos de operações de missão crítica', 'Años de operaciones de misión crítica'),
        'Languages (PT · EN · ES)': ('Idiomas (PT · EN · ES)', 'Idiomas (PT · EN · ES)'),
        'Continuous education certificates': ('Certificados de educação contínua', 'Certificados de educación continua'),

        
        'Multi-agent financial advisor — LangGraph orchestration + multi-LLM judge in production.': (
            'Consultor financeiro multiagente — Orquestração LangGraph + juiz multi-LLM em produção.',
            'Asesor financiero multiagente — Orquestación LangGraph + juez multi-LLM en producción.'
        ),

        'AI Engineer working end-to-end across architecture, backend and ML systems. I build scalable, reliable multi-agent systems and APIs, bringing a mission-critical mindset to AI engineering.': (
            'Engenheiro de IA atuando de ponta a ponta em arquitetura, backend e sistemas de ML. Construo sistemas multiagentes e APIs escaláveis e confiáveis, trazendo uma mentalidade de missão crítica para a engenharia de IA.',
            'Ingeniero de IA trabajando de extremo a extremo en arquitectura, backend y sistemas de ML. Construyo sistemas multiagente y APIs escalables y confiables, aportando una mentalidad de misión crítica a la ingeniería de IA.'
        ),
        
        'Remote · Full-time/Contract · International': ('Remoto · Tempo Integral/Contrato · Internacional', 'Remoto · Tiempo Completo/Contrato · Internacional'),
        'Native PT-BR · Fluent EN · Intermediate ES': ('PT-BR Nativo · EN Fluente · ES Intermediário', 'PT-BR Nativo · EN Fluido · ES Intermedio'),
        'Remote Contract/Full-time': ('Remoto Contrato/Tempo Integral', 'Remoto Contrato/Tiempo Completo'),
        'To be discussed': ('A combinar', 'A convenir'),
        
        # Pillars
        'Multi-agent systems governance': ('Governança de sistemas multiagentes', 'Gobernanza de sistemas multiagente'),
        'Production-ready RAG': ('RAG pronto para produção', 'RAG listo para producción'),
        'Multi-LLM guardrails': ('Guardrails Multi-LLM', 'Guardrails Multi-LLM'),
        'Scalable FastAPI APIs': ('APIs FastAPI escaláveis', 'APIs FastAPI escalables'),
        'LLM pipelines observability': ('Observabilidade de pipelines LLM', 'Observabilidad de pipelines LLM'),

        # Experience
        '2024 — PRESENT': ('2024 — PRESENTE', '2024 — PRESENTE'),
        'Independent': ('Independente', 'Independiente'),
        'Building production-grade agentic AI systems': ('Construindo sistemas de IA agênticos em nível de produção', 'Construyendo sistemas de IA agénticos a nivel de producción'),
        'Multi-agent orchestration architecture with guardrails and auditing': ('Arquitetura de orquestração multiagente com guardrails e auditoria', 'Arquitectura de orquestación multiagente con guardrails y auditoría'),
        'Deployment and operation of LLM APIs with end-to-end observability': ('Implantação e operação de APIs LLM com observabilidade de ponta a ponta', 'Despliegue y operación de APIs LLM con observabilidad de extremo a extremo'),
        
        'Operations Analyst — SLA Governance & Data Auditing': ('Analista de Operações — Governança de SLA & Auditoria de Dados', 'Analista de Operaciones — Gobernanza de SLA & Auditoría de Datos'),
        'SLA governance over large-scale corporate contracts': ('Governança de SLA sobre contratos corporativos de grande escala', 'Gobernanza de SLA sobre contratos corporativos a gran escala'),
        'Operational data auditing with high financial impact': ('Auditoria de dados operacionais com alto impacto financeiro', 'Auditoría de datos operativos con alto impacto financiero'),
        'Technical focal point for corporate system implementations': ('Ponto focal técnico para implementações de sistemas corporativos', 'Punto focal técnico para implementaciones de sistemas corporativos'),
        
        'Operations Analyst — Fleet & Logistics Management': ('Analista de Operações — Gestão de Frota & Logística', 'Analista de Operaciones — Gestión de Flota & Logística'),
        'Fleet and logistics management covering nationwide routes': ('Gestão de frota e logística cobrindo rotas nacionais', 'Gestión de flota y logística cubriendo rutas nacionales'),
        'Consolidation of operational data for decision-making': ('Consolidação de dados operacionais para tomada de decisão', 'Consolidación de datos operativos para la toma de decisiones'),
        
        'Operations Technician': ('Técnico de Operações', 'Técnico de Operaciones'),
        'Base operations in mission-critical environments': ('Operações de base em ambientes de missão crítica', 'Operaciones base en entornos de misión crítica'),
        'Ensured SLA guarantee and large-scale operational continuity': ('Garantia de SLA e continuidade operacional em larga escala', 'Garantía de SLA y continuidad operativa a gran escala'),

        # Education
        'Postgraduate in Machine Learning Engineering': ('Pós-Graduação em Machine Learning Engineering', 'Postgrado en Machine Learning Engineering'),
        'IN PROGRESS': ('EM ANDAMENTO', 'EN CURSO'),
        'Popularity-based recommendation systems fail in personalization.': (
            'Sistemas de recomendação baseados em popularidade falham na personalização.',
            'Los sistemas de recomendación basados en popularidad fallan en la personalización.'
        ),
        'Predictive Churn Engine. High churn rates in SaaS platforms due to reactive support.': (
            'Motor Preditivo de Churn. Altas taxas de churn em plataformas SaaS devido ao suporte reativo.',
            'Motor Predictivo de Churn. Altas tasas de churn en plataformas SaaS debido al soporte reactivo.'
        ),
        'MLOps, model deployment and ML pipelines in production.': ('MLOps, implantação de modelos e pipelines de ML em produção.', 'MLOps, despliegue de modelos y pipelines de ML en producción.'),
        'BSc in Computer Science': ('Bacharelado em Ciência da Computação', 'Licenciatura en Ciencias de la Computación'),
        'Formal foundations in algorithms, systems and distributed computing.': ('Fundamentos formais em algoritmos, sistemas e computação distribuída.', 'Fundamentos formales en algoritmos, sistemas y computación distribuida.'),
        
        # Projects
        'Multi-agent financial advisor — financial consulting with specialized agents and audited responses.': (
            'Consultor financeiro multiagente — consultoria financeira com agentes especializados e respostas auditadas.',
            'Asesor financiero multiagente — consultoría financiera con agentes especializados y respuestas auditadas.'
        ),
        '<strong>LangGraph</strong> orchestration coordinating specialized agents; <strong>multi-LLM judge</strong> system for quality and security guardrails; <strong>RAG</strong> with embeddings for knowledge base grounding; <strong>governance and auditing</strong> layer logging and validating every response before delivery.': (
            'Orquestração <strong>LangGraph</strong> coordenando agentes especializados; sistema <strong>juiz multi-LLM</strong> para guardrails de qualidade e segurança; <strong>RAG</strong> com embeddings para fundamentação na base de conhecimento; camada de <strong>governança e auditoria</strong> registrando e validando cada resposta antes da entrega.',
            'Orquestación <strong>LangGraph</strong> coordinando agentes especializados; sistema <strong>juez multi-LLM</strong> para guardrails de calidad y seguridad; <strong>RAG</strong> con embeddings para fundamentación en la base de conocimiento; capa de <strong>gobernanza y auditoría</strong> registrando y validando cada respuesta antes de la entrega.'
        ),
        
        'Edtech language learning platform with conversational agents, correction, and adaptive progression.': (
            'Plataforma edtech de aprendizado de idiomas com agentes conversacionais, correção e progressão adaptativa.',
            'Plataforma edtech de aprendizaje de idiomas con agentes conversacionales, corrección y progresión adaptativa.'
        ),
        'Multi-agent system with tutor, evaluator, and curriculum planner roles; structured feedback pipeline by student level.': (
            'Sistema multiagente com papéis de tutor, avaliador e planejador de currículo; pipeline de feedback estruturado por nível do aluno.',
            'Sistema multiagente con roles de tutor, evaluador y planificador de currículo; pipeline de feedback estructurado por nivel del estudiante.'
        ),
        'In Development': ('Em Desenvolvimento', 'En Desarrollo'),
        
        'Full-stack oncology support platform — patient tracking, clinical data, and mobile.': (
            'Plataforma full-stack de suporte oncológico — acompanhamento de pacientes, dados clínicos e mobile.',
            'Plataforma full-stack de soporte oncológico — seguimiento de pacientes, datos clínicos y mobile.'
        ),
        'React web frontend, Flutter mobile app, Node.js API, and Python auxiliary services.': (
            'Frontend web React, app mobile Flutter, API Node.js e serviços auxiliares em Python.',
            'Frontend web React, app móvil Flutter, API Node.js y servicios auxiliares en Python.'
        ),
        
        'LLM pipeline for data harmonization and enrichment with automated staged validation.': (
            'Pipeline LLM para harmonização e enriquecimento de dados com validação automatizada em estágios.',
            'Pipeline LLM para armonización y enriquecimiento de datos con validación automatizada en etapas.'
        ),
        'Staged pipeline with extraction, LLM normalization, rule-based validation, and auditable persistence.': (
            'Pipeline em estágios com extração, normalização LLM, validação baseada em regras e persistência auditável.',
            'Pipeline en etapas con extracción, normalización LLM, validación basada en reglas y persistencia auditable.'
        ),

        # Filters
        'ALL': ('TODOS', 'TODOS'),
        'AI/AGENTS': ('IA/AGENTES', 'IA/AGENTES'),
        'FULL-STACK': ('FULL-STACK', 'FULL-STACK'),
        'PIPELINE': ('PIPELINE', 'PIPELINE'),
        'AI/ML': ('IA/ML', 'IA/ML'),
        'BACKEND': ('BACKEND', 'BACKEND'),
        'DATA': ('DADOS', 'DATOS'),
        'SOFT SKILLS': ('SOFT SKILLS', 'SOFT SKILLS'),
        'DEV': ('DEV', 'DEV'),
        'OTHER': ('OUTROS', 'OTROS'),
        'PROJECTS': ('PROJETOS', 'PROYECTOS'),
        'EDUCATION': ('FORMAÇÃO', 'EDUCACIÓN'),
        'CERTIFICATIONS': ('CERTIFICAÇÕES', 'CERTIFICACIONES'),
        'COMMUNITY': ('COMUNIDADE', 'COMUNIDAD'),

        # Assistant
        "Hi! I'm vitor_ai, the portfolio assistant. I can talk about projects, tech stack, experience, education, or contact. What do you want to know?": (
            'Olá! Eu sou vitor_ai, o assistente do portfólio. Posso falar sobre projetos, stack, experiência, formação ou contato. O que você deseja saber?',
            '¡Hola! Soy vitor_ai, el asistente del portafolio. Puedo hablar sobre proyectos, stack, experiencia, educación o contacto. ¿Qué deseas saber?'
        ),
        'What is the flagship project?': ('Qual é o projeto principal?', '¿Cuál es el proyecto principal?'),
        'What is your main tech stack?': ('Qual é sua stack principal?', '¿Cuál es tu stack principal?'),
        'Experience summary': ('Resumo da experiência', 'Resumen de experiencia'),
        'How to get in touch?': ('Como entrar em contato?', '¿Cómo ponerse en contacto?'),
        "Hmm, I don't have an answer for that yet. Try asking about: projects, tech stack, experience, education, certifications, or contact — or use the suggestions above. :)": (
            'Hmm, ainda não tenho uma resposta para isso. Tente perguntar sobre: projetos, stack, experiência, formação, certificações ou contato — ou use as sugestões acima. :)',
            'Hmm, todavía no tengo una respuesta para eso. Intenta preguntar sobre: proyectos, stack, experiencia, educación, certificaciones o contacto — o usa las sugerencias anteriores. :)'
        ),

        # aria-labels (matched with the attribute so the words are not
        # replaced anywhere else on the page)
        'aria-label="Overview"': ('aria-label="Visão Geral"', 'aria-label="Visión General"'),
        'aria-label="Profile"': ('aria-label="Perfil"', 'aria-label="Perfil"'),
        'aria-label="Experience"': ('aria-label="Experiência"', 'aria-label="Experiencia"'),
        'aria-label="Education"': ('aria-label="Formação"', 'aria-label="Educación"'),
        'aria-label="Projects & Tech Stack"': ('aria-label="Projetos e Tech Stack"', 'aria-label="Proyectos y Tech Stack"'),
        'aria-label="Projects and Tech Stack"': ('aria-label="Projetos e Tech Stack"', 'aria-label="Proyectos y Tech Stack"'),
        'aria-label="Certifications"': ('aria-label="Certificações"', 'aria-label="Certificaciones"'),
        'aria-label="Achievements"': ('aria-label="Conquistas"', 'aria-label="Logros"'),
        'aria-label="Filter projects"': ('aria-label="Filtrar projetos"', 'aria-label="Filtrar proyectos"'),
        'aria-label="Filter courses by category"': ('aria-label="Filtrar cursos por categoria"', 'aria-label="Filtrar cursos por categoría"'),
        'aria-label="Filter achievements"': ('aria-label="Filtrar conquistas"', 'aria-label="Filtrar logros"'),
        'aria-label="Question for assistant"': ('aria-label="Pergunta para o assistente"', 'aria-label="Pregunta para el asistente"'),
        'aria-label="AI Assistant"': ('aria-label="Assistente de IA"', 'aria-label="Asistente de IA"'),
        'aria-label="Back to Portfolio"': ('aria-label="Voltar ao Portfólio"', 'aria-label="Volver al Portafolio"'),
        'aria-label="Open navigation menu"': ('aria-label="Abrir menu de navegação"', 'aria-label="Abrir menú de navegación"'),
        'aria-label="Main navigation"': ('aria-label="Navegação principal"', 'aria-label="Navegación principal"'),

        # project architecture notes and assistant header
        'LangGraph orchestration coordinating specialized agents; multi-LLM judge system for quality and security guardrails; RAG with embeddings for knowledge base grounding; governance and auditing layer logging and validating every response before delivery.': (
            'Orquestração LangGraph coordenando agentes especializados; sistema de júri multi-LLM para guardrails de qualidade e segurança; RAG com embeddings para ancoragem na base de conhecimento; camada de governança e auditoria registrando e validando cada resposta antes da entrega.',
            'Orquestación LangGraph coordinando agentes especializados; sistema de jurado multi-LLM para guardrails de calidad y seguridad; RAG con embeddings para anclaje en la base de conocimiento; capa de gobernanza y auditoría que registra y valida cada respuesta antes de la entrega.'
        ),
        'Two-Tower Neural Network built on PyTorch for collaborative filtering.': (
            'Rede neural Two-Tower construída em PyTorch para filtragem colaborativa.',
            'Red neuronal Two-Tower construida en PyTorch para filtrado colaborativo.'
        ),
        'Predictive churn modeling using Machine Learning, XGBoost, and FastAPI.': (
            'Modelagem preditiva de churn usando Machine Learning, XGBoost e FastAPI.',
            'Modelado predictivo de churn usando Machine Learning, XGBoost y FastAPI.'
        ),
        'vitor_ai — portfolio assistant v1.0': (
            'vitor_ai — assistente do portfólio v1.0',
            'vitor_ai — asistente del portafolio v1.0'
        ),
    # Projects added to the portfolio
    'Projects built': (
        'Projetos construídos',
        'Proyectos construidos'
    ),
    '14 years of mission-critical ops → production AI systems': (
        '14 anos de operações críticas → sistemas de IA em produção',
        '14 años de operaciones críticas → sistemas de IA en producción'
    ),
    '14 years of mission-critical operations (SLA governance, data auditing, logistics management) applied to reliable, governed, and production-ready agentic AI systems.': (
        '14 anos de operações de missão crítica (governança de SLA, auditoria de dados, gestão logística) aplicados a sistemas de IA agênticos confiáveis, governados e prontos para produção.',
        '14 años de operaciones de misión crítica (gobernanza de SLA, auditoría de datos, gestión logística) aplicados a sistemas de IA agénticos confiables, gobernados y listos para producción.'
    ),
    'Multi-tenant B2B platform in production: leads, marketplace contracts, Stripe escrow and real-time chat.': (
        'Plataforma B2B multi-tenant em produção: leads, contratos de marketplace, custódia via Stripe e chat em tempo real.',
        'Plataforma B2B multi-tenant en producción: leads, contratos de marketplace, custodia vía Stripe y chat en tiempo real.'
    ),
    'FastAPI backend and Next.js 15 frontend over PostgreSQL, with RBAC, transactional outbox, audit trail and Redis rate limiting.': (
        'Backend FastAPI e frontend Next.js 15 sobre PostgreSQL, com RBAC, transactional outbox, trilha de auditoria e rate limiting em Redis.',
        'Backend FastAPI y frontend Next.js 15 sobre PostgreSQL, con RBAC, transactional outbox, pista de auditoría y rate limiting en Redis.'
    ),
    'Medical text triage classifier served by API, with retraining orchestrated in Airflow and monitoring in Grafana.': (
        'Classificador de triagem de textos médicos servido por API, com retreino orquestrado no Airflow e monitoramento no Grafana.',
        'Clasificador de triaje de textos médicos servido por API, con reentrenamiento orquestado en Airflow y monitoreo en Grafana.'
    ),
    'TF-IDF and logistic regression baseline exported to ONNX Runtime; FastAPI service in Docker with Prometheus metrics; CI runs lint, tests and image build.': (
        'Baseline TF-IDF com regressão logística exportado para ONNX Runtime; serviço FastAPI em Docker com métricas Prometheus; o CI roda lint, testes e build da imagem.',
        'Baseline TF-IDF con regresión logística exportado a ONNX Runtime; servicio FastAPI en Docker con métricas Prometheus; el CI ejecuta lint, pruebas y build de la imagen.'
    ),
    'Workout app with personalized plans, timer-driven sessions and progress charts.': (
        'App de treino com planos personalizados, sessões com cronômetro e gráficos de evolução.',
        'App de entrenamiento con planes personalizados, sesiones con cronómetro y gráficos de evolución.'
    ),
    'Flutter app with local Hive storage, exercise search through ExerciseDB and AI suggestions with an offline fallback.': (
        'App Flutter com armazenamento local em Hive, busca de exercícios via ExerciseDB e sugestões de IA com fallback offline.',
        'App Flutter con almacenamiento local en Hive, búsqueda de ejercicios vía ExerciseDB y sugerencias de IA con fallback offline.'
    ),
    'AI tools for careers and freelancing send sensitive data to third-party clouds.': (
        'Ferramentas de IA para carreira e freelas enviam dados sensíveis para nuvens de terceiros.',
        'Las herramientas de IA para carrera y freelance envían datos sensibles a nubes de terceros.'
    ),
    'Two isolated modes: a local career pipeline on Ollama and a cloud freelance pipeline, both orchestrated in LangGraph behind FastAPI.': (
        'Dois modos isolados: um pipeline de carreira local em Ollama e um pipeline de freelas na nuvem, ambos orquestrados em LangGraph atrás do FastAPI.',
        'Dos modos aislados: un pipeline de carrera local en Ollama y un pipeline de freelance en la nube, ambos orquestados en LangGraph detrás de FastAPI.'
    ),
    # AIClinicOS
    'Clinic operating system connecting scheduling, records and AI-assisted workflows in one flow.': (
        'Sistema operacional para clínicas que conecta agenda, prontuário e fluxos assistidos por IA em um único fluxo.',
        'Sistema operativo para clínicas que conecta agenda, historia clínica y flujos asistidos por IA en un solo flujo.'
    ),
    'Next.js and TypeScript app with Tailwind, using Supabase for authentication and persistence, deployed on Vercel.': (
        'App em Next.js e TypeScript com Tailwind, usando Supabase para autenticação e persistência, publicado na Vercel.',
        'App en Next.js y TypeScript con Tailwind, usando Supabase para autenticación y persistencia, publicada en Vercel.'
    ),
    # Project entries rewritten from repository evidence
    'Personal-finance AI assistant with multi-provider LLM fallback, reports and an audit log.': (
        'Assistente de IA para finanças pessoais com fallback entre provedores de LLM, relatórios e log de auditoria.',
        'Asistente de IA para finanzas personales con fallback entre proveedores de LLM, informes y log de auditoría.'
    ),
    'Personal-finance assistant: chat with voice, dashboard, income-statement and cash-flow reports, and a product simulator.': (
        'Assistente de finanças pessoais: chat com voz, dashboard, relatórios de DRE e fluxo de caixa e simulador de produtos.',
        'Asistente de finanzas personales: chat con voz, dashboard, informes de estado de resultados y flujo de caja y simulador de productos.'
    ),
    'Streamlit app with an LLM client that retries and falls back across Groq, Gemini and OpenAI; Neon Postgres and MongoDB repositories with a CSV/JSON fallback; audit log and LGPD-oriented data security; Docker and three CI workflows.': (
        'App Streamlit com um cliente de LLM que faz retry e fallback entre Groq, Gemini e OpenAI; repositórios em Neon Postgres e MongoDB com fallback para CSV/JSON; log de auditoria e segurança de dados voltada à LGPD; Docker e três workflows de CI.',
        'App Streamlit con un cliente de LLM que reintenta y hace fallback entre Groq, Gemini y OpenAI; repositorios en Neon Postgres y MongoDB con fallback a CSV/JSON; log de auditoría y seguridad de datos orientada a la LGPD; Docker y tres workflows de CI.'
    ),
    'AI English tutor: conversation practice, instant grammar correction, speech and gamification.': (
        'Tutor de inglês com IA: prática de conversação, correção gramatical instantânea, fala e gamificação.',
        'Tutor de inglés con IA: práctica de conversación, corrección gramatical instantánea, habla y gamificación.'
    ),
    'Streamlit interface over a FastAPI backend (llm, study, tasks and transcription endpoints); a LangChain chain over Groq with fallback to other providers; Supabase persistence; Whisper transcription and voice synthesis; 400+ tests and 13 CI workflows.': (
        'Interface Streamlit sobre um backend FastAPI (endpoints de llm, estudo, tarefas e transcrição); cadeia LangChain sobre Groq com fallback para outros provedores; persistência no Supabase; transcrição Whisper e síntese de voz; mais de 400 testes e 13 workflows de CI.',
        'Interfaz Streamlit sobre un backend FastAPI (endpoints de llm, estudio, tareas y transcripción); cadena LangChain sobre Groq con fallback a otros proveedores; persistencia en Supabase; transcripción Whisper y síntesis de voz; más de 400 pruebas y 13 workflows de CI.'
    ),
    'Clinical AI platform with traceability: model cards, data lineage and a hash-chained audit trail.': (
        'Plataforma de IA clínica com rastreabilidade: model cards, linhagem de dados e trilha de auditoria encadeada por hash.',
        'Plataforma de IA clínica con trazabilidad: model cards, linaje de datos y pista de auditoría encadenada por hash.'
    ),
    'FastAPI backend with PyTorch and scikit-learn models tracked in MLflow, MongoDB storage, a Next.js 15 and TypeScript frontend, and 240+ tests.': (
        'Backend FastAPI com modelos PyTorch e scikit-learn rastreados no MLflow, armazenamento em MongoDB, frontend em Next.js 15 e TypeScript e mais de 240 testes.',
        'Backend FastAPI con modelos PyTorch y scikit-learn registrados en MLflow, almacenamiento en MongoDB, frontend en Next.js 15 y TypeScript y más de 240 pruebas.'
    ),
    'FastAPI backend with LangGraph agent graphs, local models on Ollama, ChromaDB retrieval (RAG), an MCP client, Whisper voice input, JWT auth and a Flutter app; 140+ tests.': (
        'Backend FastAPI com grafos de agentes em LangGraph, modelos locais no Ollama, recuperação com ChromaDB (RAG), cliente MCP, entrada de voz com Whisper, autenticação JWT e app Flutter; mais de 140 testes.',
        'Backend FastAPI con grafos de agentes en LangGraph, modelos locales en Ollama, recuperación con ChromaDB (RAG), cliente MCP, entrada de voz con Whisper, autenticación JWT y app Flutter; más de 140 pruebas.'
    ),
    'Digital sommelier: RAG over a 570-wine catalog, with chat, agent and multi-LLM judge modes.': (
        'Sommelier digital: RAG sobre um catálogo de 570 vinhos, com modos de chat, agente e juiz multi-LLM.',
        'Sumiller digital: RAG sobre un catálogo de 570 vinos, con modos de chat, agente y juez multi-LLM.'
    ),
    'ChromaDB vector store queried through LangChain; an agent with four tools; a judge mode comparing GPT-4o-mini, Groq Llama and Gemini (partially working); Streamlit UI over a FastAPI service.': (
        'Base vetorial ChromaDB consultada via LangChain; agente com quatro ferramentas; modo juiz comparando GPT-4o-mini, Llama no Groq e Gemini (parcialmente funcional); interface Streamlit sobre um serviço FastAPI.',
        'Base vectorial ChromaDB consultada con LangChain; agente con cuatro herramientas; modo juez que compara GPT-4o-mini, Llama en Groq y Gemini (parcialmente funcional); interfaz Streamlit sobre un servicio FastAPI.'
    ),
    'Next.js 16 and TypeScript frontend on Vercel; FastAPI backend; Supabase Postgres with per-clinic row-level security; n8n workflows (WhatsApp reminders); a RAG copilot that validates its citations; ICD-10/11 support; immutable hash-chained audit log; 600+ tests.': (
        'Frontend em Next.js 16 e TypeScript na Vercel; backend FastAPI; Supabase Postgres com row-level security por clínica; workflows n8n (lembretes por WhatsApp); copiloto RAG que valida as próprias citações; suporte a CID-10/11; log de auditoria imutável encadeado por hash; mais de 600 testes.',
        'Frontend en Next.js 16 y TypeScript en Vercel; backend FastAPI; Supabase Postgres con row-level security por clínica; workflows n8n (recordatorios por WhatsApp); copiloto RAG que valida sus propias citas; soporte de CIE-10/11; log de auditoría inmutable encadenado por hash; más de 600 pruebas.'
    ),
    'MestreGrana live demo [ LIVE ]': (
        'MestreGrana com demo no ar [ LIVE ]',
        'MestreGrana con demo en línea [ LIVE ]'
    ),
    'The flagship project is MESTREGRANA [ LIVE DEMO ] — a personal-finance assistant with chat and voice, reports and a product simulator. Its LLM client retries and falls back across Groq, Gemini and OpenAI, and the app keeps an audit log with LGPD-oriented data security. Other projects: Harmoniz.AI (RAG sommelier over ChromaDB), FluencyForge (AI English tutor, private repository), AIClinicOS (clinic platform with a RAG copilot), Rankium Systems (multi-tenant B2B platform), VektorWork (privacy-first multi-agent platform), Aether Oncology (clinical AI with audit trail), VITORIUM (MLOps for medical text) and Corpo em Ação (Flutter app). Check the Projects & Tech Stack section for details.': (
        'O projeto principal é o MESTREGRANA [ DEMO NO AR ] — um assistente de finanças pessoais com chat e voz, relatórios e simulador de produtos. O cliente de LLM faz retry e fallback entre Groq, Gemini e OpenAI, e o app mantém um log de auditoria com segurança de dados voltada à LGPD. Outros projetos: Harmoniz.AI (sommelier RAG com ChromaDB), FluencyForge (tutor de inglês com IA, repositório privado), AIClinicOS (plataforma para clínicas com copiloto RAG), Rankium Systems (plataforma B2B multi-tenant), VektorWork (plataforma multiagente com privacidade em primeiro lugar), Aether Oncology (IA clínica com trilha de auditoria), VITORIUM (MLOps para texto médico) e Corpo em Ação (app Flutter). Veja a seção Projetos e Tech Stack para detalhes.',
        'El proyecto principal es MESTREGRANA [ DEMO EN LÍNEA ] — un asistente de finanzas personales con chat y voz, informes y simulador de productos. Su cliente de LLM reintenta y hace fallback entre Groq, Gemini y OpenAI, y la app mantiene un log de auditoría con seguridad de datos orientada a la LGPD. Otros proyectos: Harmoniz.AI (sumiller RAG con ChromaDB), FluencyForge (tutor de inglés con IA, repositorio privado), AIClinicOS (plataforma para clínicas con copiloto RAG), Rankium Systems (plataforma B2B multi-tenant), VektorWork (plataforma multiagente con privacidad primero), Aether Oncology (IA clínica con pista de auditoría), VITORIUM (MLOps para texto médico) y Corpo em Ação (app Flutter). Consulta la sección Proyectos y Tech Stack para más detalles.'
    ),
    }

    content = join_string_literals(content)

    # The source page ships a rendered toggle; restore the placeholders so each
    # variant can mark its own link active.
    content = re.sub(r'<a href="dashboard\.en\.html" class="[^"]*">',
                     '<a href="dashboard.en.html" class="__EN_ACTIVE__">', content)
    content = re.sub(r'<a href="dashboard\.pt\.html" class="[^"]*">',
                     '<a href="dashboard.pt.html" class="__PT_ACTIVE__">', content)
    content = re.sub(r'<a href="dashboard\.es\.html" class="[^"]*">',
                     '<a href="dashboard.es.html" class="__ES_ACTIVE__">', content)

    pt_content = content
    es_content = content
    en_content = content

    # Apply toggle classes properly
    en_content = en_content.replace('__EN_ACTIVE__', 'active-lang').replace('__PT_ACTIVE__', '').replace('__ES_ACTIVE__', '')
    pt_content = pt_content.replace('__EN_ACTIVE__', '').replace('__PT_ACTIVE__', 'active-lang').replace('__ES_ACTIVE__', '')
    es_content = es_content.replace('__EN_ACTIVE__', '').replace('__PT_ACTIVE__', '').replace('__ES_ACTIVE__', 'active-lang')

    for eng, (pt, es) in replacements.items():
        pt_content = pt_content.replace(eng, pt)
        es_content = es_content.replace(eng, es)
        
    # Also change HTML lang attribute
    pt_content = pt_content.replace('<html lang="en"', '<html lang="pt-BR"')
    es_content = es_content.replace('<html lang="en"', '<html lang="es"')

    with open(os.path.join(base_dir, 'dashboard.en.html'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(en_content)
    with open(os.path.join(base_dir, 'dashboard.pt.html'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(pt_content)
    with open(os.path.join(base_dir, 'dashboard.es.html'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(es_content)
        
    # Default dashboard is EN + browser-language detection (see with_lang_detect)
    with open(os.path.join(base_dir, 'dashboard.html'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(with_lang_detect(en_content, 'dashboard.pt.html', 'dashboard.es.html'))

if __name__ == '__main__':
    main()
