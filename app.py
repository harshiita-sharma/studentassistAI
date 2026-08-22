import streamlit as st
from datetime import datetime, date
from pypdf import PdfReader
from dotenv import load_dotenv
from google import genai
import os
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY)
# ============================================================
# STUDENTASSIST AI
# Intelligent Student Support System
# ============================================================

st.set_page_config(
    page_title="StudentAssist AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown("""
<style>

    .main-title {
        font-size: 42px;
        font-weight: 800;
        margin-bottom: 0px;
        color: #58a6ff;
    }

    .subtitle {
        font-size: 18px;
        color: #8b949e;
        margin-top: 0px;
        margin-bottom: 25px;
    }

    .feature-card {
        background: #161b22;
        border: 1px solid #30363d;
        border-radius: 14px;
        padding: 20px;
        margin-bottom: 15px;
    }

    .feature-card h3 {
        margin-top: 0px;
    }

    .stat-card {
        background: #161b22;
        border: 1px solid #30363d;
        border-radius: 12px;
        padding: 18px;
        text-align: center;
    }

    .stat-number {
        font-size: 28px;
        font-weight: 700;
        color: #58a6ff;
    }

    .stat-label {
        color: #8b949e;
        font-size: 14px;
    }

    .success-box {
        padding: 15px;
        border-radius: 10px;
        background-color: #0f2d1d;
        border: 1px solid #238636;
    }

    .warning-box {
        padding: 15px;
        border-radius: 10px;
        background-color: #2d230b;
        border: 1px solid #d29922;
    }

</style>
""", unsafe_allow_html=True)


# ============================================================
# HEADER
# ============================================================

st.markdown(
    '<p class="main-title">🎓 StudentAssist AI</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Your intelligent student support assistant</p>',
    unsafe_allow_html=True
)


# ============================================================
# KNOWLEDGE BASE
# ============================================================

knowledge_base = {

    "attendance": {
        "keywords": [
            "attendance",
            "present",
            "absent",
            "percentage",
            "attendance percentage",
            "short attendance",
            "low attendance",
            "75%"
        ],
        "answer": """
### 📊 Attendance Support

Most colleges require around **75% attendance**, although the exact requirement depends on your institution.

If your attendance is low:

1. Check your current attendance percentage.
2. Find out how many classes are remaining.
3. Attend upcoming classes regularly.
4. Contact your department if you have a genuine reason for absence.

> StudentAssist provides general guidance. Always verify important attendance rules with your college.
"""
    },

    "exams": {
        "keywords": [
            "exam",
            "exams",
            "examination",
            "semester exam",
            "internal",
            "test",
            "mid semester",
            "date sheet",
            "exam date"
        ],
        "answer": """
### 📝 Examination Support

For official examination dates, check your college/university examination portal or latest department notice.

I can also help you create:

- 📚 Exam preparation plans
- 🗓️ Revision schedules
- 📝 Important-topic checklists
- ⏱️ Daily study routines
"""
    },

    "timetable": {
        "keywords": [
            "timetable",
            "time table",
            "schedule",
            "class timing",
            "lecture",
            "classes",
            "class schedule"
        ],
        "answer": """
### 🕐 Timetable Support

Your latest timetable should normally be available through your student portal, department notice board, or class coordinator.

If you have a timetable image or PDF, you can upload it and use StudentAssist to help organize the information.
"""
    },

    "fees": {
        "keywords": [
            "fees",
            "fee",
            "payment",
            "tuition",
            "money",
            "fee submission",
            "fees submission",
            "fee deadline"
        ],
        "answer": """
### 💰 Fee Support

For exact fee amounts and payment deadlines, always use your official student portal or contact the accounts department.

Remember to keep your payment receipt after completing a transaction.
"""
    },

    "library": {
        "keywords": [
            "library",
            "book",
            "books",
            "reading",
            "borrow",
            "issue book",
            "return book"
        ],
        "answer": """
### 📚 Library Support

The college library can provide textbooks, reference books, journals and other academic resources.

For exact borrowing limits, return dates and penalties, check your library's official rules.
"""
    },

    "subjects": {
        "keywords": [
            "subject",
            "subjects",
            "syllabus",
            "course",
            "courses",
            "semester",
            "study",
            "curriculum"
        ],
        "answer": """
### 📖 Subjects & Study Support

StudentAssist can help you understand academic subjects, explain difficult concepts and create study plans.

For the official syllabus, always refer to your university or college curriculum.
"""
    },

    "assignments": {
        "keywords": [
            "assignment",
            "assignments",
            "project",
            "submission",
            "practical",
            "lab work",
            "project report",
            "presentation"
        ],
        "answer": """
### 📋 Assignments & Projects

I can help you with:

- Understanding assignment questions
- Planning projects
- Creating project outlines
- Explaining programming concepts
- Preparing presentations
- Organizing project documentation

Always follow your teacher's submission requirements.
"""
    },

    "college": {
        "keywords": [
            "college",
            "campus",
            "department",
            "faculty",
            "teacher",
            "professor",
            "coordinator",
            "academic office"
        ],
        "answer": """
### 🏫 College Support

For college-specific information such as policies, faculty details, deadlines or administrative procedures, check official college communication.

StudentAssist provides general academic guidance and does not replace official college communication.
"""
    },

    "study": {
        "keywords": [
            "study plan",
            "how to study",
            "study",
            "prepare",
            "preparation",
            "revision",
            "concentrate",
            "exam preparation"
        ],
        "answer": """
### 🧠 Study Support

A simple study strategy:

**1. Understand → 2. Practice → 3. Revise → 4. Test yourself**

Try studying in focused sessions of 25–50 minutes followed by short breaks.

You can also tell me your subjects and available study time, and I can help create a study schedule.
"""
    },

    "greeting": {
        "keywords": [
            "hello",
            "hi",
            "hey",
            "hii",
            "good morning",
            "good afternoon",
            "good evening"
        ],
        "answer": """
### 👋 Hello!

Welcome to **StudentAssist AI**.

I can help with:

📊 Attendance  
📝 Exams  
🕐 Timetable  
💰 Fees  
📚 Library  
📖 Subjects  
📋 Assignments  
🧠 Study Planning  
🏫 College Support

What would you like to know?
"""
    }
}


# ============================================================
# INTELLIGENT RESPONSE ENGINE
# ============================================================

def get_response(question):

    if not question.strip():
        return "Please enter a question so I can help you."

    try:
        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=f"""
You are StudentAssist AI, a helpful student support assistant.

Your job is to help college students with:
- academics
- attendance
- examinations
- timetable
- subjects
- assignments
- study planning
- college-related general guidance

Give clear, friendly and concise answers.

Important:
- Do not invent college-specific information.
- If the user asks for an official college rule, deadline,
  fee amount, timetable or examination date and you don't
  have the official information, tell them to verify it
  through their college/university.
- For study questions, provide practical and organized help.

Student's question:
{question}
"""
        )

        return response.text

    except Exception as e:

        return f"""
### ⚠️ Unable to connect to Gemini

Please check that your Gemini API key is configured correctly.

Error:
`{str(e)}`
"""
# ============================================================
# AI PDF ASSISTANT
# ============================================================

def pdf_assistant():

    st.subheader("📄 AI PDF Assistant")

    uploaded_file = st.file_uploader(
        "Upload your study notes, syllabus, or PDF",
        type=["pdf"]
    )

    if uploaded_file is None:
        st.info("📌 Upload a PDF to start asking questions.")
        return

    try:
        reader = PdfReader(uploaded_file)

        extracted_text = ""

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                extracted_text += page_text + "\n"

        if not extracted_text.strip():
            st.warning(
                "⚠️ I couldn't extract readable text from this PDF."
            )
            return

        st.success(
            f"✅ PDF uploaded successfully — "
            f"{len(reader.pages)} page(s)"
        )

        question = st.text_input(
            "💬 Ask a question about your PDF",
            placeholder="Example: Explain the main concepts in this chapter."
        )

        if st.button(
            "🤖 Ask Gemini",
            use_container_width=True
        ):

            if not question.strip():
                st.warning("Please enter a question first.")
                return

            with st.spinner("Gemini is analyzing your document..."):

                prompt = f"""
You are StudentAssist AI, an academic assistant.

Answer the student's question using the uploaded study
material below.

Rules:
- Use the document as the main source.
- Explain concepts in simple student-friendly language.
- If the answer cannot be found in the document, clearly say so.
- Do not invent information.
- Use bullet points when useful.

Student question:
{question}

Uploaded study material:
{extracted_text[:30000]}
"""

                try:

                    response = client.models.generate_content(
                        model="gemini-3.6-flash",
                        contents=prompt
                    )

                    st.markdown("### 🤖 StudentAssist AI")

                    st.markdown(response.text)

                except Exception as e:

                    st.error(
                        f"Unable to generate the answer: {e}"
                    )

    except Exception as e:

        st.error(
            f"Unable to read this PDF: {e}"
        )

# ============================================================
# ATTENDANCE CALCULATOR
# ============================================================

def calculate_attendance():

    st.subheader("📊 Attendance Calculator")

    col1, col2 = st.columns(2)

    with col1:
        attended = st.number_input(
            "Classes attended",
            min_value=0,
            value=0,
            step=1
        )

    with col2:
        total = st.number_input(
            "Total classes",
            min_value=0,
            value=0,
            step=1
        )

    if total > 0:

        percentage = (attended / total) * 100

        st.metric(
            "Current Attendance",
            f"{percentage:.2f}%"
        )

        if percentage >= 75:

            st.success(
                "✅ Your attendance is currently at or above 75%."
            )

        else:

            st.warning(
                "⚠️ Your attendance is below 75%. "
                "Try attending upcoming classes regularly."
            )


# ============================================================
# STUDY PLANNER
# ============================================================

def study_planner():

    st.subheader("🧠 Study Plan Generator")

    subjects = st.text_area(
        "Enter your subjects",
        placeholder="Example: Python, Database Management, Mathematics, Computer Networks"
    )

    hours = st.slider(
        "Available study hours per day",
        min_value=1,
        max_value=12,
        value=3
    )

    if st.button("Generate Study Plan", use_container_width=True):

        if not subjects.strip():

            st.warning("Please enter at least one subject.")

        else:

            subject_list = [
                s.strip()
                for s in subjects.split(",")
                if s.strip()
            ]

            st.success("Your study plan is ready!")

            for i, subject in enumerate(subject_list):

                st.write(
                    f"**Day {i + 1}: {subject} — "
                    f"{hours} hour(s)**"
                )

            st.info(
                "Tip: Spend the first part of each session "
                "learning concepts and the final part practicing questions."
            )


# ============================================================
# SESSION STATE
# ============================================================

if "messages" not in st.session_state:
    st.session_state.messages = []


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.header("🎓 StudentAssist AI")

    st.write("### ⚡ Quick Questions")

    quick_questions = [
        "What is the attendance requirement?",
        "When are the exams?",
        "Tell me about the library",
        "How can I check my timetable?",
        "What about fees?",
        "Help me prepare for exams?"
    ]

    for question in quick_questions:

        if st.button(
            question,
            use_container_width=True
        ):

            response = get_response(question)

            st.session_state.messages.append(
                {
                    "role": "user",
                    "content": question
                }
            )

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": response
                }
            )

            st.rerun()

    st.divider()

    st.write("### 🛠️ Student Tools")

    tool = st.radio(
        "Choose a tool",
        [
            "Chat Assistant",
            "Attendance Calculator",
            "Study Plan Generator",
            "AI PDF Assistant"

        ]
    )

    st.divider()

    st.write("### 💡 About")

    st.write(
        """
        **StudentAssist AI** is an academic project designed
        to provide intelligent support for common student
        questions and academic planning.
        """
    )

    if st.button(
        "🗑️ Clear Chat",
        use_container_width=True
    ):

        st.session_state.messages = []
        st.rerun()

# ============================================================
# PDF AI SUMMARIZER
# ============================================================

def pdf_summarizer():

    st.subheader("📄 AI PDF Summarizer")

    uploaded_file = st.file_uploader(
        "Upload your study notes or PDF",
        type=["pdf"]
    )

    if uploaded_file is not None:

        reader = PdfReader(uploaded_file)

        text = ""

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        st.success(
            f"✅ PDF uploaded successfully — {len(reader.pages)} page(s)"
        )

        if text.strip():

            st.text_area(
                "📖 Extracted Text",
                text,
                height=250
            )

            if st.button(
                "🤖 Generate AI Summary",
                use_container_width=True
            ):

                with st.spinner("Gemini is reading your PDF..."):

                    try:

                        prompt = f"""
You are StudentAssist AI, an intelligent academic
assistant.

Analyze the following study material and create a
clear student-friendly summary.

Include:

1. Main concepts
2. Important definitions
3. Important points
4. Key formulas or facts if present
5. A short revision summary

Study material:

{text[:30000]}
"""

                        response = model.generate_content(prompt)

                        st.markdown("## 🧠 AI Summary")

                        st.markdown(response.text)

                    except Exception as e:

                        st.error(
                            f"Unable to generate summary: {e}"
                        )

        else:

            st.warning(
                "⚠️ I couldn't extract readable text from this PDF."
            )
# ============================================================
# MAIN APPLICATION
# ============================================================

if tool == "Attendance Calculator":

    calculate_attendance()

elif tool == "Study Plan Generator":

    study_planner()
elif tool == "AI PDF Assistant":

    pdf_assistant()

else:

    # ---------------- CHAT WELCOME ----------------

    if not st.session_state.messages:

        st.markdown(
            """
            ## 👋 Welcome to StudentAssist AI

            Your intelligent student support assistant.

            Ask me about **attendance, exams, timetable,
            fees, library, subjects, assignments or study planning.**
            """
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            st.markdown(
                """
                <div class="feature-card">

                ### 📊 Attendance

                Check attendance requirements and get
                general guidance.

                </div>
                """,
                unsafe_allow_html=True
            )

        with col2:

            st.markdown(
                """
                <div class="feature-card">

                ### 📝 Exams

                Get exam preparation guidance and
                revision strategies.

                </div>
                """,
                unsafe_allow_html=True
            )

        with col3:

            st.markdown(
                """
                <div class="feature-card">

                ### 🧠 Study Planning

                Create structured study plans for
                your subjects.

                </div>
                """,
                unsafe_allow_html=True
            )

    # ---------------- CHAT HISTORY ----------------

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

    # ---------------- CHAT INPUT ----------------

    question = st.chat_input(
        "💬 Ask StudentAssist anything..."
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

        response = get_response(question)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response
            }
        )

        with st.chat_message("assistant"):

            st.markdown(response)


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "StudentAssist AI • Intelligent Student Support Services • Academic Project"
)