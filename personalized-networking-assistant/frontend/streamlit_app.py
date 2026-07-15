import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000"


# -----------------------------------
# API Health Check
# -----------------------------------
def check_api():
    try:
        response = requests.get(
            f"{API_URL}/",
            timeout=3
        )
        return response.status_code == 200
    except:
        return False


# -----------------------------------
# Page Config
# -----------------------------------
st.set_page_config(
    page_title="Personalized Networking Assistant",
    page_icon="🤝",
    layout="wide"
)

st.title("🤝 Personalized Networking Assistant")
st.caption(
    "Generate AI-powered conversation starters tailored to your interests and networking events."
)


# -----------------------------------
# Session State Defaults
# -----------------------------------
defaults = {
    "show_history": False,
    "show_feedback": False,
    "result": None,
    "event": "",
    "bio": "",
    "interests": "",
    "event_description": "",
    "feedback_success": False,
    "feedback_open": False,
    "load_example_requested": False,
    "clear_requested": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# -----------------------------------
# Load Example
# -----------------------------------
if st.sidebar.button(
    "🧪 Load Example",
    use_container_width=True
):
    st.session_state.load_example_requested = True
    st.rerun()


# -----------------------------------
# Sidebar
# -----------------------------------
if st.session_state.load_example_requested:
    st.session_state["bio"] = (
        "Computer Science student interested in Artificial Intelligence, "
        "Cloud Computing and Generative AI."
    )

    st.session_state["interests"] = (
        "Artificial Intelligence, Cloud Computing, Generative AI"
    )

    st.session_state["event_description"] = (
        "Google Cloud AI Summit discussing Generative AI, "
        "Large Language Models, Multi-Agent Systems and Cloud Infrastructure."
    )

    st.session_state.load_example_requested = False
    st.rerun()


if st.session_state.clear_requested:

    for key in [
        "bio",
        "interests",
        "event_description",
        "result",
        "event"
    ]:
        if key in st.session_state:
            del st.session_state[key]

    st.session_state.feedback_success = False
    st.session_state.feedback_open = False
    st.session_state.clear_requested = False

    st.rerun()

st.sidebar.title("👤 Your Profile")

st.sidebar.caption(
    "Provide your details to generate more personalized networking questions."
)

bio = st.sidebar.text_area(
    "Professional Bio (Optional)",
    key="bio",
    height=120,
    placeholder=(
        "Describe your background, studies, role or professional interests."
    )
)

interests = st.sidebar.text_input(
    "Interests (Optional)",
    key="interests",
    placeholder=(
        "Enter your interests separated by commas."
    )
)

st.sidebar.info(
    "💡 Adding your profile information helps generate more relevant networking questions."
)

st.sidebar.divider()

st.sidebar.subheader("💡 Suggested Interests")

suggestions = [
    "Artificial Intelligence",
    "Cloud Computing",
    "Machine Learning",
    "Cyber Security",
    "Data Science",
    "Blockchain",
    "Software Engineering",
    "Generative AI",
    "IoT",
    "Embedded Systems",
    "Robotics",
    "Web Development"
]

for item in suggestions:
    st.sidebar.write(f"• {item}")

st.sidebar.divider()

st.sidebar.subheader("📂 Data")

st.session_state.show_history = st.sidebar.checkbox(
    "Show Conversation History",
    value=st.session_state.show_history
)

st.session_state.show_feedback = st.sidebar.checkbox(
    "Show Feedback History",
    value=st.session_state.show_feedback
)


# -----------------------------------
# API Status
# -----------------------------------
if check_api():
    st.success("✅ FastAPI Server Connected")
else:
    st.error(
        "❌ FastAPI server is not running.\n\n"
        "Run:\n"
        "uvicorn app.main:app --reload"
    )
    st.stop()


# -----------------------------------
# Generator Section
# -----------------------------------
with st.container(border=True):

    st.header("🎯 Generate Conversation Starters")

    event_description = st.text_area(
        "Event Description",
        key="event_description",
        height=180,
        placeholder=(
            "Describe the networking event, conference, seminar or meetup."
        )
    )

    col1, col2 = st.columns(2)

    with col1:
        generate = st.button(
            "🚀 Generate",
            use_container_width=True
        )

    with col2:
        clear = st.button(
            "🗑 Clear",
            use_container_width=True
        )


# -----------------------------------
# Clear
# -----------------------------------
if clear:
    st.session_state.clear_requested = True
    st.rerun()


# -----------------------------------
# Generate
# -----------------------------------
if generate:

    if not event_description.strip():

        st.warning(
            "Please enter an event description."
        )

    else:

        payload = {
            "bio": bio,
            "event_description": event_description,
            "interests": [
                i.strip()
                for i in interests.split(",")
                if i.strip()
            ]
        }

        try:

            with st.spinner(
                "Generating personalized questions..."
            ):

                response = requests.post(
                    f"{API_URL}/generate-conversation",
                    json=payload,
                    timeout=30
                )

            if response.status_code == 200:

                st.session_state.result = response.json()
                st.session_state.event = event_description
                st.session_state.feedback_success = False
                st.session_state.feedback_open = False

                st.success(
                    "Conversation starters generated!"
                )

            else:
                st.error(response.text)

        except Exception as e:
            st.error(str(e))


# -----------------------------------
# Results
# -----------------------------------
if st.session_state.result:

    result = st.session_state.result

    with st.container(border=True):

        st.subheader(
            "💬 Personalized Networking Suggestions"
        )

        themes = result.get(
            "themes",
            []
        )

        st.write("### 📌 Professional Themes")

        if themes:

            badges = (
                '<div style="display:flex;flex-wrap:wrap;gap:8px;">'
            )

            for theme in themes:

                badges += (
                    f'<span style="'
                    f'background:#1F2937;'
                    f'color:white;'
                    f'padding:8px 16px;'
                    f'border-radius:20px;'
                    f'font-weight:600;'
                    f'white-space:nowrap;'
                    f'">{theme}</span>'
                )

            badges += "</div>"

            st.markdown(
                badges,
                unsafe_allow_html=True
            )

        st.write("")
        st.write("### 💬 Conversation Starters")

        starters = result.get(
            "starters",
            []
        )

        for i, starter in enumerate(
            starters,
            start=1
        ):
            with st.container(border=True):
                st.write(
                    f"**{i}.** {starter}"
                )

        st.download_button(
            "⬇ Download Questions",
            "\n".join(starters),
            file_name="conversation_starters.txt"
        )

        feedback_container = st.container()

        with feedback_container:
            with st.expander(
                "⭐ Rate these suggestions",
                expanded=st.session_state.feedback_open
            ):

                if st.session_state.feedback_success:
                    st.success(
                        "Thank you for your feedback!"
                    )

                with st.form(
                    "feedback_form",
                    clear_on_submit=True
                ):

                    rating_label = st.radio(
                        "How helpful were these suggestions?",
                        [
                            "⭐ Excellent",
                            "👍 Good",
                            "😐 Average",
                            "👎 Poor"
                        ],
                        horizontal=True
                    )

                    comments = st.text_area(
                        "Additional Comments (Optional)"
                    )

                    submit_feedback = st.form_submit_button(
                        "Submit Feedback"
                    )

                    if submit_feedback:

                        rating_map = {
                            "⭐ Excellent": 5,
                            "👍 Good": 4,
                            "😐 Average": 3,
                            "👎 Poor": 2
                        }

                        try:

                            response = requests.post(
                                f"{API_URL}/feedback",
                                json={
                                    "event":
                                    st.session_state.event,
                                    "rating":
                                    rating_map[rating_label],
                                    "comments":
                                    comments
                                },
                                timeout=10
                                
                            )

                            if response.status_code == 200:

                                st.session_state.feedback_success = True
                                st.session_state.feedback_open = True
                                st.rerun()

                            else:
                                st.error(
                                    "Unable to save feedback."
                                )

                        except Exception as e:
                            st.error(str(e))


# -----------------------------------
# Wikipedia Fact Checker
# -----------------------------------
with st.container(border=True):

    st.header("📖 Topic Explorer")

    st.caption(
        "Your quick research companion for learning about people, companies, "
        "and technologies before starting a conversation."
    )

    query = st.text_input(
        "Topic",
        placeholder="Enter a topic to verify using Wikipedia."
    )

    if st.button("Verify"):

        if query:

            try:
                with st.spinner(
                    "Searching Wikipedia..."
                ):

                    response = requests.post(
                        f"{API_URL}/fact-check",
                        json={
                            "query": query
                        },
                        timeout=15
                    )

                if response.status_code == 200:

                    data = response.json()

                    st.write(
                        f"### {data['status']}"
                    )

                    if data.get("summary"):
                        st.info(
                            data["summary"]
                        )

                    if data.get("url"):
                        st.markdown(
                            f"[Read More]({data['url']})"
                        )

                else:
                    st.error(
                        "Unable to verify the topic."
                    )

            except requests.exceptions.Timeout:
                st.error(
                    "Wikipedia took too long to respond. Please try another topic."
                )

            except Exception as e:
                st.error(str(e))

# -----------------------------------
# Conversation History
# -----------------------------------
if st.session_state.show_history:

    with st.container(border=True):

        st.header(
            "📜 Conversation History"
        )

        try:

            response = requests.get(
                f"{API_URL}/history",
                timeout=10
            )

            if response.status_code == 200:

                history = response.json()

                if not history:

                    st.info(
                        "No history available."
                    )

                else:

                    history_df = pd.DataFrame(
                        history
                    )

                    st.download_button(
                        "⬇ Download History CSV",
                        history_df.to_csv(
                            index=False
                        ),
                        file_name="history.csv"
                    )

                    for item in reversed(history):

                        timestamp = item.get(
                            "timestamp",
                            ""
                        )

                        event = item.get(
                            "event",
                            "Networking Event"
                        )

                        short_event = (
                            event[:40] + "..."
                            if len(event) > 40
                            else event
                        )

                        title = (
                            f"{timestamp} • {short_event}"
                        )

                        with st.expander(
                            title
                        ):

                            if item.get("bio"):
                                st.write(
                                    f"**👤 Bio:** {item.get('bio')}"
                                )

                            if item.get("interests"):
                                st.write(
                                    f"**💡 Interests:** {', '.join(item.get('interests', []))}"
                                )

                            st.write(
                                f"**📅 Event:** {item.get('event', '')}"
                            )

                            st.write(
                                f"**🎯 Themes:** {', '.join(item.get('themes', []))}"
                            )

                            st.write(
                                "**💬 Conversation Starters:**"
                            )

                            for starter in item.get(
                                "starters",
                                []
                            ):
                                st.success(
                                    starter
                                )


        except Exception as e:
            st.error(
                f"History error: {e}"
            )


# -----------------------------------
# Feedback History
# -----------------------------------
if st.session_state.show_feedback:

    with st.container(border=True):

        st.header(
            "📝 Feedback History"
        )

        try:

            response = requests.get(
                f"{API_URL}/feedback-history",
                timeout=10
            )

            if response.status_code == 200:

                feedback = response.json()

                if feedback:

                    df = pd.DataFrame(
                        feedback
                    )

                    st.dataframe(
                        df,
                        use_container_width=True
                    )

                else:
                    st.info(
                        "No feedback yet."
                    )

        except Exception as e:
            st.error(
                f"Feedback error: {e}"
            )