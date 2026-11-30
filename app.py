import json
import base64
import html

# BRAND_REFRESH_V11
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent
WEBSITE = "https://dataengineeringcopilot.com/"
GITHUB = "https://github.com/amising6"
LABS = GITHUB + "/databricks-ai-engineering-labs"

st.set_page_config(
    page_title="Data Engineering Copilot | Engineering Hub",
    page_icon=str(ROOT / "assets" / "logo.png"),
    layout="wide",
    initial_sidebar_state="expanded"
)

brand_css = (
    ROOT / "assets" / "brand.css"
).read_text(encoding="utf-8")

st.markdown(
    f"<style>{brand_css}</style>",
    unsafe_allow_html=True
)

logo_base64 = base64.b64encode(
    (ROOT / "assets" / "logo.png").read_bytes()
).decode("ascii")


apps = json.loads(
    (ROOT / "apps.json").read_text(encoding="utf-8")
)

pages = [
    "Home",
    "All Applications",
    "Data Engineering",
    "AI Engineering",
    "Engineering Labs",
    "Learning Academy",
    "Publications",
    "Open Source",
    "About"
]

st.sidebar.markdown(
    f"""
    <div class="dec-brand">
        <img src="data:image/png;base64,{logo_base64}">
        <div>
            <div class="dec-brand-name">
                Data Engineering<br>Copilot
            </div>
            <div class="dec-brand-subtitle">
                AI &amp; Data Engineering Studio
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

navigation_icons = {
    "Home": "⌂",
    "All Applications": "▦",
    "Data Engineering": "▤",
    "AI Engineering": "✦",
    "Engineering Labs": "⚗",
    "Learning Academy": "▣",
    "Publications": "▧",
    "Open Source": "⌘",
    "About": "ⓘ"
}

page = st.sidebar.radio(
    "Explore the ecosystem",
    pages,
    key="navigation",
    format_func=lambda item: (
        f"{navigation_icons[item]}   {item}"
    )
)

st.sidebar.divider()

st.sidebar.link_button(
    "🌐 Official Website",
    WEBSITE,
    use_container_width=True
)

st.sidebar.link_button(
    "💻 GitHub Portfolio",
    GITHUB,
    use_container_width=True
)

st.sidebar.caption(
    "Independent engineering projects and educational resources."
)


def navigate(target):
    st.session_state.navigation = target


def render_card(app):

    palette = {
        "Supply Chain Intelligence Copilot":
            ("#0369A1", "#E0F2FE"),

        "Governed AI Data Quality Studio":
            ("#2563EB", "#DBEAFE"),
        "Metadata Intelligence Platform":
            ("#0D9488", "#CCFBF1"),
        "Agentic Opportunity Intelligence":
            ("#7C3AED", "#EDE9FE"),
        "Live Opportunity Discovery":
            ("#EA580C", "#FFEDD5"),
        "Agentic SDLC Framework":
            ("#4F46E5", "#E0E7FF"),
        "AI Engineering Academy":
            ("#0891B2", "#CFFAFE"),
    }

    color, tint = palette.get(
        app["name"],
        ("#2563EB", "#DBEAFE")
    )

    name = html.escape(app["name"])
    category = html.escape(app["category"])
    status = html.escape(app["status"])
    icon = html.escape(app["icon"])

    with st.container(border=True):

        st.markdown(
            f"""
            <div class="dec-card-line"
                 style="background:{color}"></div>

            <div class="dec-card-header">
                <div class="dec-card-icon"
                     style="background:{tint};color:{color}">
                    {icon}
                </div>
                <div>
                    <div class="dec-card-title">{name}</div>
                    <div class="dec-card-category">
                        {category} · {status}
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write(app["description"])

        tags = "".join(
            f'<span class="dec-tag">{html.escape(feature)}</span>'
            for feature in app["features"]
        )

        st.markdown(tags, unsafe_allow_html=True)

        if app.get("url"):
            st.link_button(
                "Launch Application ↗",
                app["url"],
                type="primary",
                use_container_width=True
            )

        if app.get("github"):
            st.link_button(
                "Explore Source Code",
                app["github"],
                use_container_width=True
            )

        if app["status"] == "Planned":
            st.info("Planned learning initiative")


def render_grid(items):
    if not items:
        st.info("No applications match your search.")
        return

    for index in range(0, len(items), 2):
        columns = st.columns(2)

        for column, app in zip(
            columns, items[index:index + 2]
        ):
            with column:
                render_card(app)


if page == "Home":

    st.markdown("""
    <div class="hero">
        <div class="hero-kicker">
            OPEN ENGINEERING ECOSYSTEM
        </div>
        <h1>Data Engineering Copilot</h1>
        <h2>AI &amp; Data Engineering Studio</h2>
        <p>
            Interactive applications, intelligent data platforms, agentic AI and reproducible engineering labs.
        </p>
        <p>
            Build. Experiment. Learn. Share.
        </p>
        <div class="hero-rule"></div>
    </div>
    """, unsafe_allow_html=True)

    live = sum(bool(app.get("url")) for app in apps)
    repos = len({
        app["github"]
        for app in apps
        if app.get("github")
    })

    a, b, c, d = st.columns(4)

    a.metric("Interactive applications", live)
    b.metric("Registered projects", len(apps))
    c.metric("Linked repositories", repos)
    d.metric("DQ benchmark records", "185K")

    st.subheader("Start exploring")

    st.write(
        "Launch an interactive application or explore "
        "its implementation. Each application opens "
        "independently in a new browser tab."
    )

    render_grid([
        app for app in apps
        if app.get("url")
    ])

    st.divider()

    st.subheader("Beyond the applications")

    left, right = st.columns(2)

    with left:
        with st.container(border=True):
            st.markdown("### 🧪 Engineering Labs")
            st.write(
                "Reproduce hands-on Databricks experiments "
                "using executable notebooks and synthetic data."
            )
            st.button(
                "Explore Engineering Labs",
                on_click=navigate,
                args=("Engineering Labs",),
                use_container_width=True
            )

    with right:
        with st.container(border=True):
            st.markdown("### 🎓 Learning Academy")
            st.write(
                "A planned code-first learning experience "
                "for Python and AI engineering."
            )
            st.button(
                "Explore Learning Roadmap",
                on_click=navigate,
                args=("Learning Academy",),
                use_container_width=True
            )

elif page == "All Applications":

    st.title("Application Marketplace")

    query = st.text_input(
        "Search applications",
        placeholder="Search DQX, metadata, agents, Python..."
    ).strip().lower()

    categories = ["All"] + sorted({
        app["category"] for app in apps
    })

    category = st.selectbox(
        "Engineering category",
        categories
    )

    filtered = [
        app for app in apps
        if (
            category == "All"
            or app["category"] == category
        )
        and query in json.dumps(app).lower()
    ]

    st.caption(f"{len(filtered)} matching projects")

    render_grid(filtered)

elif page in ["Data Engineering", "AI Engineering"]:

    st.title(page)

    descriptions = {
        "Data Engineering":
            "Metadata automation, data quality and governed execution.",
        "AI Engineering":
            "Agent orchestration, intelligent workflows and decision systems."
    }

    st.write(descriptions[page])

    render_grid([
        app for app in apps
        if app["category"] == page
    ])

elif page == "Engineering Labs":

    st.title("Databricks AI Engineering Labs")

    with st.container(border=True):

        st.subheader(
            "Lab 01 — Governed AI Data Quality Studio"
        )

        st.write(
            "A reproducible insurance data quality implementation "
            "using structured AI planning, approved rule selection, "
            "human approval and native Databricks DQX."
        )

        st.caption(
            "Historical controlled synthetic benchmark"
        )

        a, b, c, d = st.columns(4)

        a.metric("Records", "185,000")
        b.metric("Valid", "183,300")
        c.metric("Quarantined", "1,700")
        d.metric("Quality score", "99.08%")

        st.markdown("""
        **Learning workflow**

        1. Generate synthetic insurance data.
        2. Build a structured quality plan.
        3. Review and approve validation rules.
        4. Execute deterministic checks.
        5. Analyze quarantine records and quality metrics.
        6. Reproduce native DQX execution in Databricks.
        """)

        st.link_button(
            "Launch Guided Lab",
            "https://de-copilot-ai-quality-studio.streamlit.app/",
            type="primary",
            use_container_width=True
        )

        st.link_button(
            "Databricks Notebooks",
            LABS + "/tree/main/01-structured-outputs/notebooks",
            use_container_width=True
        )

        st.link_button(
            "Complete Source Code",
            LABS,
            use_container_width=True
        )

        st.info(
            "The public demo uses predefined planning scenarios "
            "and lightweight Python execution. Native DQX and live "
            "AI require the documented engineering environment."
        )

    st.subheader("Planned engineering labs")

    st.markdown("""
    - Governed tool calling and MCP
    - Retrieval-augmented generation
    - Agent orchestration
    - AI observability and evaluation
    - Agentic root cause analysis
    - Production deployment patterns
    """)

    st.caption("Roadmap topics, not released implementations.")

elif page == "Learning Academy":

    st.title("AI Engineering Academy")

    st.info(
        "Planned initiative — learning content is not yet published."
    )

    st.write(
        "A code-first learning experience designed to help "
        "engineers progress from Python fundamentals to "
        "building practical AI applications."
    )

    roadmap = [
        ("01", "Python Engineering",
         "Functions, classes, testing, debugging and APIs"),
        ("02", "AI Foundations",
         "LLMs, structured outputs, embeddings and Ollama"),
        ("03", "Agentic AI",
         "Tools, orchestration, memory and human approval"),
        ("04", "Production AI Engineering",
         "Evaluation, observability, governance and deployment"),
        ("05", "Hands-on Projects",
         "End-to-end applications and practical assessments")
    ]

    for number, title, description in roadmap:
        with st.container(border=True):
            st.markdown(f"### {number} — {title}")
            st.write(description)

elif page == "Publications":

    st.title("Engineering Publications")

    st.write(
        "Explore technical articles, implementation walkthroughs "
        "and engineering insights."
    )

    st.link_button(
        "Read Engineering Insights",
        WEBSITE + "blog",
        type="primary"
    )

    st.link_button(
        "Explore Agentic AI Resources",
        WEBSITE + "agentic-ai"
    )


    with st.container(border=True):
        st.subheader(
            "Building a Governed Enterprise AI Copilot"
        )
        st.caption(
            "Forward Deployed Engineering | "
            "MCP | LangGraph | Ollama | MLflow"
        )
        st.write(
            "A hands-on engineering experiment exploring "
            "enterprise integration, model evaluation, "
            "deterministic governance and human approval."
        )
        st.link_button(
            "Read LinkedIn Article",
            "https://www.linkedin.com/pulse/building-governed-enterprise-ai-copilot-hands-on-fde-experiment-amit-3sd7c/",
            type="primary",
            use_container_width=True
        )
        st.link_button(
            "Launch Supply Chain Copilot",
            "https://de-copilot-supply-chain.streamlit.app/",
            use_container_width=True
        )

    st.subheader("Technical resources")

    st.link_button(
        "Databricks AI Engineering Labs",
        LABS
    )

    st.link_button(
        "Agentic SDLC Framework",
        GITHUB + "/agentic-sdlc-framework"
    )

elif page == "Open Source":

    st.title("Open Source Engineering")

    repositories = [
        (
            "Supply Chain Intelligence Copilot",
            "Governed supply chain decision intelligence "
            "with MCP, LangGraph, Ollama and MLflow.",
            "https://github.com/amising6/fde-supply-chain-intelligence"
        ),

        (
            "Databricks AI Engineering Labs",
            "Reproducible AI and data quality engineering labs.",
            LABS
        ),
        (
            "Agentic SDLC Framework",
            "Structured agentic software development workflows.",
            GITHUB + "/agentic-sdlc-framework"
        ),
        (
            "Agentic Opportunity Intelligence",
            "Governed agentic opportunity discovery and analysis.",
            GITHUB + "/agentic-opportunity-intelligence"
        ),
        (
            "Databricks Labs DQX",
            "Upstream open-source data quality framework.",
            "https://github.com/databrickslabs/dqx"
        )
    ]

    for title, description, url in repositories:
        with st.container(border=True):
            st.subheader(title)
            st.write(description)
            st.link_button("Explore Repository", url)

elif page == "About":

    st.title("About Data Engineering Copilot")

    st.markdown("""
    Data Engineering Copilot is an independent engineering
    initiative focused on practical AI engineering,
    data platforms and open-source experimentation.

    ### Engineering philosophy

    **Use AI to understand and plan.**

    **Use governance to control.**

    **Use deterministic engineering to execute.**

    The objective is to create reproducible implementations
    that engineers can explore, evaluate and extend.

    ### Areas of focus

    - Data engineering automation
    - Agentic AI systems
    - Data quality and governance
    - Metadata intelligence
    - Engineering observability
    - Open-source contributions
    - Practical technical education
    """)

    st.link_button("Visit Official Website", WEBSITE)
    st.link_button("Explore GitHub Portfolio", GITHUB)

st.divider()

st.markdown(
    """
    <div class="dec-footer"
         style="text-align:center;padding:16px;">
        <strong>Data Engineering Copilot © 2026</strong>
        <br>
        Build. Experiment. Learn. Share.
        <br>
        Independent engineering and educational initiative.
    </div>
    """,
    unsafe_allow_html=True
)
