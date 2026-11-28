import json
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent
WEBSITE = "https://dataengineeringcopilot.com/"
GITHUB = "https://github.com/amising6"
LABS = GITHUB + "/databricks-ai-engineering-labs"

st.set_page_config(
    page_title="Data Engineering Copilot | Engineering Hub",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
.block-container {
    max-width: 1350px;
    padding-top: 2rem;
}
[data-testid="stMetric"] {
    background: #F1F5F9;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 18px;
}
[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 12px;
}
.hero {
    background: linear-gradient(120deg, #0F172A, #1E40AF);
    padding: 36px;
    border-radius: 16px;
    color: white;
    margin-bottom: 24px;
}
.hero h1 {
    color: white;
    margin: 0;
    font-size: 36px;
}
.hero p {
    color: #DBEAFE;
    font-size: 17px;
    margin-top: 12px;
}
</style>
""", unsafe_allow_html=True)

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

st.sidebar.title("Data Engineering Copilot")
st.sidebar.caption("AI & Data Engineering Hub")

page = st.sidebar.radio(
    "Explore the ecosystem",
    pages,
    key="navigation"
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
    with st.container(border=True):
        st.markdown(
            f"### {app['icon']} {app['name']}"
        )

        st.caption(
            f"{app['category']} · {app['status']}"
        )

        st.write(app["description"])

        st.markdown(
            " · ".join(
                f"`{feature}`"
                for feature in app["features"]
            )
        )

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
        <h1>Data Engineering Copilot</h1>
        <p>Explore AI engineering, intelligent data platforms,
        open-source frameworks and reproducible engineering labs.</p>
        <p>Build. Experiment. Learn. Share.</p>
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

st.caption(
    "Data Engineering Copilot © 2026 | "
    "Independent engineering and educational initiative. "
    "External applications maintain their own sessions "
    "and execution environments."
)
