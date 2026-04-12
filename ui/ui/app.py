import streamlit as st

# ---------------- UI ----------------
st.set_page_config(page_title="Kairoseed", layout="centered")

st.markdown("## 🌱 Kairoseed — Mind Reset")
st.markdown("*From chaos → clarity*")

user_input = st.text_area("What just hit you?", height=150)

# ---------------- CORE LOGIC ----------------

def classify_state(text):
    text = text.lower()
    if any(word in text for word in ["overwhelmed", "too much", "stress", "panic"]):
        return "Overwhelm"
    elif any(word in text for word in ["failure", "worthless", "not good enough", "ashamed"]):
        return "Identity Attack"
    elif any(word in text for word in ["lost", "confused", "don't know", "stuck"]):
        return "Direction Loss"
    else:
        return "General"

def detect_intensity(text):
    text = text.lower()
    if any(word in text for word in ["can't handle", "failing", "everything is wrong", "done"]):
        return "High"
    elif any(word in text for word in ["stressed", "tired", "confused"]):
        return "Medium"
    else:
        return "Low"

def generate_response(state, intensity):

    if state == "Overwhelm":
        truth = "You’re not breaking down—you’re overloaded."
        reframe = "Not everything is urgent, even if it feels that way."
        action = "Pick ONE task. Work on it for 10 minutes."

        if intensity == "High":
            action = "Pause. Breathe slowly for 30 seconds. Then choose ONE small task."

    elif state == "Identity Attack":
        truth = "This is attacking your identity, not defining it."
        reframe = "A hard moment does not equal failure."
        action = "Write one thing you’ve done right recently."

        if intensity == "High":
            action = "Stop. Breathe. Then write ONE proof that you are not failing."

    elif state == "Direction Loss":
        truth = "You’re not lost—you’re facing too many options."
        reframe = "Clarity comes from action, not thinking."
        action = "Pick the simplest next step and take it."

    else:
        truth = "You’re reacting to pressure, not failing."
        reframe = "Slow down and focus on what matters now."
        action = "Take one small step forward."

    return truth, reframe, action

# ---------------- RUN ----------------

if st.button("Reset"):
    if user_input.strip() == "":
        st.warning("Please enter something first.")
    else:
        state = classify_state(user_input)
        intensity = detect_intensity(user_input)

        truth, reframe, action = generate_response(state, intensity)

        st.subheader("State Detected:")
        st.write(f"{state} ({intensity})")

        st.subheader("Grounding Truth:")
        st.write(truth)

        st.subheader("Reframe:")
        st.write(reframe)

        st.subheader("Action:")
        st.write(action)
