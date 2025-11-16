import streamlit as st
import plotly.graph_objects as go
from PIL import Image
import io

# Page Configuration
st.set_page_config(
    page_title="Learn Loop | AI Exam Evaluator | Buildathon 2024",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS - Minimal Tech Theme (White + Blue)
st.markdown("""
<style>
    /* Main theme colors */
    :root {
        --primary-blue: #0066FF;
        --light-blue: #E6F2FF;
        --dark-blue: #0052CC;
        --text-dark: #1A1A1A;
        --text-gray: #666666;
        --bg-white: #FFFFFF;
        --border-gray: #E0E0E0;
    }

    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    /* Hero Banner */
    .hero-banner {
        background: linear-gradient(135deg, #0066FF 0%, #0052CC 100%);
        padding: 3rem 2rem;
        border-radius: 16px;
        text-align: center;
        color: white;
        margin-bottom: 2rem;
        box-shadow: 0 8px 24px rgba(0, 102, 255, 0.15);
    }

    .hero-title {
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        letter-spacing: -0.5px;
    }

    .hero-subtitle {
        font-size: 1.1rem;
        opacity: 0.95;
        font-weight: 400;
    }

    /* Section Headers */
    .section-header {
        font-size: 1.5rem;
        font-weight: 600;
        color: var(--text-light);
        margin: 2rem 0 1rem 0;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid var(--primary-blue);
    }

    /* Info Cards */
    .info-card {
        background: white;
        border: 1px solid var(--border-gray);
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
        transition: all 0.3s ease;
    }

    .info-card:hover {
        box-shadow: 0 4px 16px rgba(0, 102, 255, 0.1);
        transform: translateY(-2px);
    }

    /* Metric Cards */
    .metric-card {
        background: linear-gradient(135deg, #0066FF 0%, #0052CC 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 4px 12px rgba(0, 102, 255, 0.2);
    }

    .metric-value {
        font-size: 2.5rem;
        font-weight: 700;
        margin: 0.5rem 0;
    }

    .metric-label {
        font-size: 0.9rem;
        opacity: 0.9;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    /* Buttons */
    .stButton>button {
        background: linear-gradient(135deg, #0066FF 0%, #0052CC 100%);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        font-size: 1.05rem;
        font-weight: 600;
        border-radius: 8px;
        transition: all 0.3s ease;
        box-shadow: 0 4px 12px rgba(0, 102, 255, 0.2);
    }

    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0, 102, 255, 0.3);
    }

    /* File Uploader */
    .uploadedFile {
        border: 2px dashed var(--primary-blue) !important;
        border-radius: 8px;
        background: var(--light-blue);
    }

    /* Text Areas */
    textarea {
        border: 1px solid var(--border-gray) !important;
        border-radius: 8px !important;
        font-family: 'Courier New', monospace !important;
    }

    /* Expanders */
    .streamlit-expanderHeader {
        background: var(--light-blue);
        border-radius: 8px;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)


def create_score_gauge(score: float, total: int) -> go.Figure:
    """Create an animated gauge chart for score visualization."""
    percentage = (score / total) * 100

    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=percentage,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': f"Score: {score}/{total}", 'font': {'size': 24, 'color': '#1A1A1A'}},
        number={'suffix': "%", 'font': {'size': 48, 'color': '#0066FF'}},
        gauge={
            'axis': {'range': [0, 100], 'tickwidth': 2, 'tickcolor': "#0066FF"},
            'bar': {'color': "#0066FF", 'thickness': 0.75},
            'bgcolor': "white",
            'borderwidth': 3,
            'bordercolor': "#E0E0E0",
            'steps': [
                {'range': [0, 40], 'color': '#FFE6E6'},
                {'range': [40, 70], 'color': '#FFF4E6'},
                {'range': [70, 100], 'color': '#E6F2FF'}
            ],
            'threshold': {
                'line': {'color': "#FF0000", 'width': 4},
                'thickness': 0.85,
                'value': 90
            }
        }
    ))

    fig.update_layout(
        height=350,
        margin=dict(l=30, r=30, t=80, b=30),
        paper_bgcolor="rgba(0,0,0,0)",
        font={'family': "Arial", 'size': 14}
    )

    return fig


def main():
    """Main Streamlit application."""

    # Hero Banner
    st.markdown("""
    <div class="hero-banner">
        <div class="hero-title">🎓 Learn Loop | AI Exam Evaluator</div>
        <div class="hero-subtitle">
            Automated Evaluation with LLM vs Traditional Comparison
        </div>
        <div style="margin-top: 1rem; font-size: 0.9rem; opacity: 0.85;">
            OpenAI Academy and Nxtwave Buildathon 2024 | Leela Nandha Kishore K S
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Sidebar
    with st.sidebar:
        st.markdown("### 🚀 Project Features")
        st.markdown("""
        - ✅ AWS Textract OCR
        - 🤖 OpenAI GPT-4 Evaluation
        - 📊 Semantic Similarity Analysis
        - 🔄 Traditional Rule-Based Method
        - 📈 Side-by-side Comparison
        - 💡 Detailed Feedback
        """)

        st.markdown("---")

        st.markdown("### 📋 How It Works")
        st.markdown("""
        **Step 1:** Upload student answer PDF  
        **Step 2:** Upload answer key PDF  
        **Step 3:** (Optional) Add keywords  
        **Step 4:** Set total marks  
        **Step 5:** Click Evaluate  
        **Step 6:** Compare LLM vs Traditional
        """)

        st.markdown("---")

        st.markdown("### 👨‍💻 About")
        st.markdown("""
        **Developer:** Leela Nandha Kishore K S  
        **Event:** OpenAI Academy and Nxtwave Academy Buildathon 2025  
        **Category:** AI/ML Track  
        **Tech Stack:** Python, Streamlit, OpenAI, AWS
        """)

    # Main Content Area
    st.markdown('<div class="section-header">📤 Upload Documents</div>',
                unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 📄 Student Answer")
        student_file = st.file_uploader(
            "Upload Student Answer PDF/Image",
            type=['png', 'jpg', 'jpeg', 'pdf'],
            help="Upload the student's answer sheet",
            key="student"
        )

        if student_file:
            file_type_student = 'pdf' if student_file.name.endswith('.pdf') else 'image'
            st.success(f"✅ {student_file.name}")

            # Show preview for images
            if file_type_student == 'image':
                try:
                    image = Image.open(student_file)
                    st.image(image, caption="Student Answer Preview", use_column_width=True)
                    student_file.seek(0)
                except:
                    pass

    with col2:
        st.markdown("### 📋 Answer Key")
        key_file = st.file_uploader(
            "Upload Answer Key PDF/Image",
            type=['png', 'jpg', 'jpeg', 'pdf'],
            help="Upload the correct answer key",
            key="key"
        )

        if key_file:
            file_type_key = 'pdf' if key_file.name.endswith('.pdf') else 'image'
            st.success(f"✅ {key_file.name}")

            # Show preview for images
            if file_type_key == 'image':
                try:
                    image = Image.open(key_file)
                    st.image(image, caption="Answer Key Preview", use_column_width=True)
                    key_file.seek(0)
                except:
                    pass

    st.markdown("---")

    st.markdown('<div class="section-header">⚙️ Evaluation Configuration</div>',
                unsafe_allow_html=True)

    col1, col2 = st.columns([3, 1])

    with col1:
        use_keywords = st.checkbox(
            "🔑 Use Custom Keywords for Traditional Evaluation (Optional)",
            value=False,
            help="Enable this to add specific keywords for non-LLM evaluation"
        )

        keywords = ""
        if use_keywords:
            keywords = st.text_area(
                "Enter Keywords (comma-separated)",
                placeholder="photosynthesis, chlorophyll, light energy, glucose, carbon dioxide, oxygen\n\nThese keywords will be used in traditional rule-based evaluation to check keyword coverage.",
                height=120,
                help="Keywords help improve traditional evaluation accuracy"
            )

            if keywords:
                keyword_list = [k.strip() for k in keywords.split(',') if k.strip()]
                st.info(f"📊 {len(keyword_list)} keywords will be checked")

    with col2:
        total_marks = st.slider(
            "Total Marks",
            min_value=1,
            max_value=100,
            value=10,
            help="Maximum marks for this question"
        )

        st.markdown(f"""
        <div class="metric-card" style="margin-top: 1rem;">
            <div class="metric-label">Max Marks</div>
            <div class="metric-value">{total_marks}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Evaluate Button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        evaluate_btn = st.button("🚀 Evaluate & Compare", type="primary", use_container_width=True)

    # Evaluation Logic
    if evaluate_btn:
        if not student_file:
            st.error("❌ Please upload student answer file")
        elif not key_file:
            st.error("❌ Please upload answer key file")
        else:
            with st.spinner("🔄 Processing both documents... This may take 30-90 seconds"):
                try:
                    # Read files
                    student_bytes = student_file.read()
                    key_bytes = key_file.read()

                    file_type_student = 'pdf' if student_file.name.endswith('.pdf') else 'image'
                    file_type_key = 'pdf' if key_file.name.endswith('.pdf') else 'image'

                    # Extract text from both files
                    from backend.aws_textract_client import extract_text_from_pdf, extract_text_from_image

                    st.info("📄 Extracting text from student answer...")
                    if file_type_student == 'pdf':
                        student_text = extract_text_from_pdf(student_bytes)
                    else:
                        student_text = extract_text_from_image(student_bytes)

                    st.info("📄 Extracting text from answer key...")
                    if file_type_key == 'pdf':
                        answer_key_text = extract_text_from_pdf(key_bytes)
                    else:
                        answer_key_text = extract_text_from_image(key_bytes)

                    if not student_text or len(student_text.strip()) < 10:
                        st.error("❌ Student answer appears empty or unreadable")
                        st.stop()

                    if not answer_key_text or len(answer_key_text.strip()) < 10:
                        st.error("❌ Answer key appears empty or unreadable")
                        st.stop()

                    # Preprocess texts
                    from backend.text_processing import preprocess_text, clean_text

                    preprocessed_student = preprocess_text(student_text)
                    preprocessed_key = preprocess_text(answer_key_text)
                    cleaned_student = clean_text(student_text)
                    cleaned_key = clean_text(answer_key_text)

                    # Parse keywords
                    keyword_list = None
                    if use_keywords and keywords:
                        keyword_list = [k.strip() for k in keywords.split(',') if k.strip()]

                    # Run BOTH evaluations
                    st.info("🤖 Running LLM Evaluation (OpenAI GPT-4)...")
                    from backend.evaluation_engine import evaluate_answer

                    llm_result = None
                    try:
                        llm_result = evaluate_answer(
                            preprocessed_student,
                            preprocessed_key,
                            total_marks
                        )
                    except Exception as e:
                        st.warning(f"⚠️ LLM Evaluation failed: {str(e)}")

                    st.info("📊 Running Traditional Evaluation (Rule-based)...")
                    from backend.llm_local_evaluator import evaluate_locally

                    traditional_result = evaluate_locally(
                        cleaned_student,
                        cleaned_key,
                        total_marks,
                        keyword_list
                    )

                    # Store results
                    st.session_state['results'] = {
                        'student_text': student_text,
                        'answer_key_text': answer_key_text,
                        'preprocessed_student': preprocessed_student,
                        'cleaned_student': cleaned_student,
                        'llm_result': llm_result,
                        'traditional_result': traditional_result,
                        'total_marks': total_marks,
                        'keywords_used': keyword_list
                    }

                    st.success("✅ Evaluation completed successfully!")
                    st.balloons()

                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
                    st.info("💡 Make sure your AWS credentials and OpenAI API key are configured in the .env file")

    # Display Results with Comparison
    if 'results' in st.session_state:
        results = st.session_state['results']
        llm_result = results['llm_result']
        traditional_result = results['traditional_result']
        total_marks = results['total_marks']

        st.markdown("---")
        st.markdown('<div class="section-header">📊 Evaluation Results - Side by Side Comparison</div>',
                    unsafe_allow_html=True)

        # Comparison Overview
        st.markdown("### 🔍 Evaluation Methods Comparison")

        comp_col1, comp_col2 = st.columns(2)

        with comp_col1:
            st.markdown("""
            <div class="info-card" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white;">
                <h3 style="color: white; margin-bottom: 0.5rem;">🤖 LLM Evaluation</h3>
                <p style="margin: 0; opacity: 0.9;">Uses OpenAI GPT-4 with semantic understanding, context analysis, and intelligent reasoning</p>
            </div>
            """, unsafe_allow_html=True)

        with comp_col2:
            st.markdown("""
            <div class="info-card" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); color: white;">
                <h3 style="color: white; margin-bottom: 0.5rem;">📊 Traditional Evaluation</h3>
                <p style="margin: 0; opacity: 0.9;">Uses rule-based scoring with word overlap, keyword matching, and length analysis</p>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("---")

        # Score Gauges - Side by Side
        st.markdown("### 🎯 Final Scores Comparison")

        gauge_col1, gauge_col2 = st.columns(2)

        with gauge_col1:
            st.markdown("#### 🤖 LLM Evaluation Score")
            if llm_result:
                fig_llm = create_score_gauge(llm_result['final_score'], total_marks)
                st.plotly_chart(fig_llm, use_container_width=True)
            else:
                st.error("LLM evaluation not available")

        with gauge_col2:
            st.markdown("#### 📊 Traditional Evaluation Score")
            fig_trad = create_score_gauge(traditional_result['final_score'], total_marks)
            st.plotly_chart(fig_trad, use_container_width=True)

        # Metrics Comparison
        st.markdown("---")
        st.markdown("### 📈 Detailed Metrics Comparison")

        metric_col1, metric_col2 = st.columns(2)

        with metric_col1:
            st.markdown("#### 🤖 LLM Method Metrics")
            if llm_result:
                m1, m2 = st.columns(2)
                with m1:
                    st.metric("Final Score", f"{llm_result['final_score']}/{total_marks}")
                    st.metric("Semantic Similarity", f"{llm_result['similarity'] * 100:.1f}%")
                with m2:
                    st.metric("Percentage", f"{llm_result.get('percentage', 0):.1f}%")
                    st.metric("Relevance Score", f"{llm_result.get('relevance_score', 'N/A')}/10")

        with metric_col2:
            st.markdown("#### 📊 Traditional Method Metrics")
            m1, m2 = st.columns(2)
            with m1:
                st.metric("Final Score", f"{traditional_result['final_score']}/{total_marks}")
                st.metric("Word Similarity", f"{traditional_result['similarity'] * 100:.1f}%")
            with m2:
                st.metric("Percentage", f"{traditional_result.get('percentage', 0):.1f}%")
                if results['keywords_used']:
                    st.metric("Keywords Used", len(results['keywords_used']))
                else:
                    st.metric("Keywords Used", "None")

        # Score Difference Analysis
        if llm_result:
            score_diff = llm_result['final_score'] - traditional_result['final_score']
            st.markdown("---")
            st.markdown("### 📊 Score Difference Analysis")

            diff_col1, diff_col2, diff_col3 = st.columns(3)

            with diff_col1:
                st.metric(
                    "LLM Score",
                    f"{llm_result['final_score']}/{total_marks}",
                    delta=None
                )

            with diff_col2:
                st.metric(
                    "Traditional Score",
                    f"{traditional_result['final_score']}/{total_marks}",
                    delta=None
                )

            with diff_col3:
                st.metric(
                    "Difference",
                    f"{abs(score_diff):.2f} marks",
                    delta=f"{score_diff:.2f}",
                    delta_color="normal"
                )

            if score_diff > 0:
                st.info(
                    f"ℹ️ **LLM scored {score_diff:.2f} marks higher** - LLM understands context and semantic meaning better")
            elif score_diff < 0:
                st.info(
                    f"ℹ️ **Traditional scored {abs(score_diff):.2f} marks higher** - Answer may have good keyword coverage")
            else:
                st.success("✅ **Both methods agree!** - Scores are identical")

        st.markdown("---")

        # Feedback Comparison
        st.markdown("### 💬 Feedback Comparison")

        feedback_col1, feedback_col2 = st.columns(2)

        with feedback_col1:
            st.markdown("#### 🤖 LLM Feedback")
            if llm_result:
                st.info(f"**{llm_result['llm_feedback']}**")

                st.markdown("**✅ Points Covered:**")
                st.success(llm_result.get('covered_points', 'N/A'))

                st.markdown("**❌ Points Missed:**")
                st.warning(llm_result.get('missed_points', 'N/A'))
            else:
                st.error("LLM feedback not available")

        with feedback_col2:
            st.markdown("#### 📊 Traditional Feedback")
            st.info(f"**{traditional_result['llm_feedback']}**")

            if results['keywords_used']:
                st.markdown("**🔑 Keyword Analysis:**")
                st.success(f"✓ Checked {len(results['keywords_used'])} keywords")
                st.info(f"Keywords: {', '.join(results['keywords_used'][:5])}")
            else:
                st.markdown("**📝 Note:**")
                st.info("No custom keywords provided. Using automatic keyword extraction.")

        st.markdown("---")

        # Method Comparison Table
        st.markdown("### 📋 Method Comparison Table")

        comparison_data = {
            "Aspect": [
                "Evaluation Type",
                "Technology Used",
                "Semantic Understanding",
                "Context Awareness",
                "Reasoning Ability",
                "Speed",
                "Cost",
                "Accuracy",
                "Keyword Dependency"
            ],
            "🤖 LLM Method": [
                "AI-powered",
                "OpenAI GPT-4 + Embeddings",
                "✅ High",
                "✅ Yes",
                "✅ Advanced",
                "Medium (30-60s)",
                "Paid API",
                "Very High (90-95%)",
                "No"
            ],
            "📊 Traditional Method": [
                "Rule-based",
                "Sentence Transformers",
                "⚠️ Medium",
                "❌ Limited",
                "❌ Basic",
                "Fast (5-10s)",
                "Free",
                "Medium (70-80%)",
                "Yes (Optional)"
            ]
        }

        st.table(comparison_data)

        st.markdown("---")

        # Text Analysis Section
        st.markdown("### 📄 Extracted Text Analysis")

        tab1, tab2, tab3 = st.tabs(["Student Answer", "Answer Key", "Preprocessed Texts"])

        with tab1:
            st.markdown("#### Original Extracted Text")
            st.text_area(
                "Student's Answer (OCR)",
                value=results['student_text'],
                height=200,
                disabled=True,
                key="student_original"
            )

        with tab2:
            st.markdown("#### Original Extracted Text")
            st.text_area(
                "Answer Key (OCR)",
                value=results['answer_key_text'],
                height=200,
                disabled=True,
                key="key_original"
            )

        with tab3:
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("**Preprocessed Student Text**")
                st.text_area(
                    "",
                    value=results['preprocessed_student'],
                    height=150,
                    disabled=True,
                    key="student_prep"
                )
            with col2:
                st.markdown("**Cleaned Student Text**")
                st.text_area(
                    "",
                    value=results['cleaned_student'],
                    height=150,
                    disabled=True,
                    key="student_clean"
                )

        # Technical Details
        with st.expander("🔍 Technical Details & Metadata"):
            details = {
                "Student Text Length": f"{len(results['student_text'])} characters",
                "Answer Key Length": f"{len(results['answer_key_text'])} characters",
                "Keywords Used": len(results['keywords_used']) if results['keywords_used'] else "None",
                "LLM Available": "Yes" if llm_result else "No"
            }

            if llm_result:
                details["LLM Score"] = f"{llm_result['final_score']}/{total_marks}"
                details["LLM Similarity"] = f"{llm_result['similarity'] * 100:.2f}%"

            details["Traditional Score"] = f"{traditional_result['final_score']}/{total_marks}"
            details["Traditional Similarity"] = f"{traditional_result['similarity'] * 100:.2f}%"

            st.json(details)

        # Download Report
        st.markdown("---")

        report = f"""
COMPARATIVE EVALUATION REPORT
=============================
AI Exam Evaluator - Buildathon 2024

EVALUATION SUMMARY
==================
Total Marks: {total_marks}

LLM EVALUATION (OpenAI GPT-4)
------------------------------
Final Score: {llm_result['final_score'] if llm_result else 'N/A'}/{total_marks}
Percentage: {llm_result.get('percentage', 0) if llm_result else 0:.2f}%
Semantic Similarity: {llm_result['similarity'] * 100 if llm_result else 0:.2f}%

Feedback: {llm_result['llm_feedback'] if llm_result else 'N/A'}

Points Covered:
{llm_result.get('covered_points', 'N/A') if llm_result else 'N/A'}

Points Missed:
{llm_result.get('missed_points', 'N/A') if llm_result else 'N/A'}

TRADITIONAL EVALUATION (Rule-based)
------------------------------------
Final Score: {traditional_result['final_score']}/{total_marks}
Percentage: {traditional_result.get('percentage', 0):.2f}%
Word Similarity: {traditional_result['similarity'] * 100:.2f}%

Feedback: {traditional_result['llm_feedback']}

Keywords Used: {', '.join(results['keywords_used']) if results['keywords_used'] else 'None'}

SCORE DIFFERENCE
----------------
{"LLM scored higher by: " + str(llm_result['final_score'] - traditional_result['final_score']) + " marks" if llm_result else "LLM evaluation not available"}

EXTRACTED TEXTS
===============

Student Answer:
{results['student_text']}

Answer Key:
{results['answer_key_text']}

---
Report generated by AI Exam Evaluator
National Buildathon 2024
"""

        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.download_button(
                label="📥 Download Comparative Report",
                data=report,
                file_name="comparative_evaluation_report.txt",
                mime="text/plain",
                use_container_width=True
            )

if __name__ == "__main__":
    main()