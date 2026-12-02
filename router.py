import streamlit as st

import overview, library, artists, songs, reports, weekly


def render_top_menu(active_page):
    st.markdown("""
        <style>
        .st-key-top_navigation div[data-testid="stButton"] > button {
            background: transparent !important;
            border: 0 !important;
            color: white !important;
            font-size: 22px;
            font-weight: 600;
            padding: 12px 0;
            box-shadow: none !important;
        }
        .st-key-top_navigation div[data-testid="stButton"] > button[kind="secondary"]:hover {
            background: transparent !important;
            border: 0 !important;
            border-bottom: 3px solid #1DB954 !important;
            color: #1DB954 !important;
            box-shadow: none !important;
        }
        .st-key-top_navigation div[data-testid="stButton"] > button[kind="primary"] {
            background: transparent !important;
            border: 0 !important;
            border-bottom: 3px solid #1DB954 !important;
            border-radius: 0;
            color: #1DB954 !important;
            box-shadow: none !important;
        }
        .st-key-top_navigation div[data-testid="stButton"] > button[kind="primary"]:hover {
            background: transparent !important;
            border: 0 !important;
            border-bottom: 3px solid #1DB954 !important;
            color: #1DB954 !important;
            box-shadow: none !important;
        }
        </style>
    """, unsafe_allow_html=True)

    tabs = {
        "overview": "Overview",
        "library": "Library",
        "reports": "Reports",
        "weekly": "Weekly"
    }

    with st.container(key="top_navigation"):
        columns = st.columns(len(tabs))
        for column, (key, label) in zip(columns, tabs.items()):
            with column:
                if st.button(
                    label,
                    key=f"nav_{key}",
                    type="primary" if key == active_page else "secondary",
                    use_container_width=True
                ):
                    st.query_params.clear()
                    st.query_params["page"] = key
                    st.rerun()


def run_app():
    page = st.query_params.get("page", "overview")
    render_top_menu(page)

    if page == "overview":
        overview.render()
    elif page == "library":
        library.render()
    elif page == "artist":
        artists.render()
    elif page == "song":
        songs.render()
    elif page == "reports":
        reports.render()
    elif page == "weekly":
        weekly.render()
    else:
        st.write("Page not found")


if __name__ == "__main__":
    run_app()

# streamlit run router.py