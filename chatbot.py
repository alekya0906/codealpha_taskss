import streamlit as st

st.title("🤖 AI FAQ Chatbot")

st.write(
    "An AI-inspired FAQ chatbot that answers common questions and maintains conversation history."
)

if "messages" not in st.session_state:
    st.session_state.messages = []
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
user_question = st.text_input("Ask a question:")

if st.button("Send"):

    question = user_question.lower()

    if "hours" in question:
        response = "Our working hours are 9 AM to 6 PM."

    elif "location" in question or "address" in question:
        response = "Our office is located in Hyderabad."

    elif "contact" in question or "email" in question or "phone" in question:
        response = "You can contact us at support@example.com."

    elif "fees" in question or "fee" in question:
        response = "The course fee is ₹25,000."

    elif "admission" in question or "admissions" in question:
        response = "Admissions are open throughout the year."

    elif "course" in question or "courses" in question:
        response = "We offer Python, Java, AI, ML and Web Development courses."

    elif "placement" in question or "placements" in question or "job" in question:
        response = "Placement assistance is available for eligible students."

    elif "hello" in question or "hi" in question or "hey" in question:
        response = "Hello! How can I help you today?"

    elif "thank" in question:
        response = "You're welcome!"

    else:
        response = "I don't have an answer for that question yet."

    st.session_state.messages.append(("You", user_question))
    st.session_state.messages.append(("Bot", response))

for sender, message in st.session_state.messages:
    st.write(f"**{sender}:** {message}")