import streamlit as st

from utils.chatbot import ask_ai


def show_chatbot():

    st.title("🤖 AI Health Assistant")

    st.markdown(
        """
        Ask questions about:

        - 🩺 Diabetes
        - 🍎 Healthy Diet
        - 🏃 Exercise
        - ⚖️ BMI
        - 🩸 Blood Sugar
        - ❤️ Healthy Lifestyle
        """
    )

    st.markdown("---")

    # ====================================
    # Session State
    # ====================================

    if "messages" not in st.session_state:

        st.session_state.messages = []

    # ====================================
    # Sidebar
    # ====================================

    with st.sidebar:

        st.subheader("💡 Suggested Questions")

        suggestions = [

            "What is Diabetes?",

            "What is a healthy BMI?",

            "How can I reduce blood sugar?",

            "Which foods should I avoid?",

            "How much exercise should I do?",

            "Can diabetes be prevented?",

            "What are diabetes symptoms?"

        ]

        for question in suggestions:

            if st.button(question):

                st.session_state.messages.append(
                    {
                        "role": "user",
                        "content": question
                    }
                )

                answer = ask_ai(question)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer
                    }
                )

                st.rerun()

        st.markdown("---")

        if st.button("🗑 Clear Chat"):

            st.session_state.messages = []

            st.rerun()

        st.markdown("---")

        # Export Chat

        chat_history = ""

        for msg in st.session_state.messages:

            chat_history += (
                f"{msg['role'].capitalize()}:\n"
                f"{msg['content']}\n\n"
            )

        st.download_button(

            label="📥 Download Chat",

            data=chat_history,

            file_name="health_chat.txt",

            mime="text/plain"

        )

    # ====================================
    # Display Chat
    # ====================================

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

    # ====================================
    # Chat Input
    # ====================================

    question = st.chat_input(
        "Ask your health question..."
    )

    if question:

        st.session_state.messages.append(
            {
                "role": "user",
                "content": question
            }
        )

        with st.chat_message("user"):

            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                answer = ask_ai(question)

                st.markdown(answer)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

    st.markdown("---")

    st.caption(
        "⚠️ This assistant provides educational information only and is not a substitute for professional medical advice."
    )