import streamlit as st

# Page Configuration
st.set_page_config(page_title="Matthew's Portfolio", page_icon="🚀", layout="wide")

# Sidebar for Contact & Resume
with st.sidebar:
    st.image("image/hatala2026-04-26 191840.png", width=150)
    st.title("Contact Info")
    st.write("📧 matt07intha@gmail.com")
    st.markdown("[**LinkedIn Profile**](https://www.linkedin.com/in/matthew-inthavong-169958229/)")
    st.markdown("[**GitHub Repository**](https://github.com/Matt-10z)")
    st.divider()
    st.write("### Technical Skills")
    st.write("**Data Science & AI:** Python, R, Generative AI, Predictive Modeling, Machine Learning")
    st.write("**Business Intelligence:** Power BI, Tableau, Excel, Data Storytelling")
    st.write("**Data Engineering:** SQL, ETL Processes, Data Validation, Database Management")
    st.write("**Development & Tools:** Agile/Scrum, Git, VS Code, ASP.NET, JavaScript, Java")
    st.write("**IT Support:** Hardware/Software Troubleshooting, OS Deployment, Asset Management")

# Main Hero Section
st.title("Data-Driven Professional & Full-Stack Developer")
st.write("""
I am a data-driven professional currently finishing my Master’s in Business Analytics at the University of Arkansas. 
I am dedicated to building smart tools, like AI-powered apps and automated data systems, that help companies make better decisions. 
With a proven track record of managing important retail data and technical assets, I am looking to bring my leadership and 
problem-solving skills to a high-level professional team.
""")
st.divider()

# Experience Section
st.header("Professional Experience")

st.subheader("Graduate Technical Assistant | Walton College of Business")
st.write("*March 2026 – Present*")
st.write("Developed a custom Python-based interactive calendar and web-scraping prototype to modernize Food Chemistry lab curriculum. Engineered simplified code structures and pedagogical guides to assist non-CS students in mastering data management and automated price-tracking logic.")

st.subheader("Technical Analyst | The Bluebird Group")
st.write("*June 2024 – August 2025*")
st.write("Directly managed and validated data for major retail clients including Walmart, Target, and Amazon. Saved the firm thousands of dollars by identifying and correcting critical reporting errors to ensure 100% data integrity.")

st.subheader("Tech Assistant | Walton College of Business")
st.write("*September 2025 – Present*")
st.write("Managed and tracked high-value computer assets to ensure zero downtime for faculty and students. Resolved complex technical issues in a high-pressure environment while maintaining an organized inventory system.")

st.divider()

# Featured Projects Section
st.header("Featured Projects & Startups")

col1, col2 = st.columns(2)

with col1:
    st.subheader("🧊 IceBreaker")
    st.write("**Co-Founder & Lead Developer** | *August 2025 – Present*")
    st.write("Managed the end-to-end launch of a full-stack AI company. Engineered a mobile application using GPT integration and secure payment systems, proving the ability to lead a team and own a product from idea to execution.")
    
    st.subheader("🚢 Cruise Planning Web Application")
    st.write("**Head Developer & Project Lead** | *January 2025 – May 2025*")
    st.write("Managed the end-to-end development and marketing of a full-stack web application. Led the engineering of data pipelines and presented a live product demo to stakeholders, successfully translating complex backend data into a clear, functional story for executive decision-making.")
    
    st.subheader("⚡ SnapAPI & OutreachAI")
    st.write("**Full-Stack SaaS Tools**")
    st.write("Developed live developer tools converting JSON to REST APIs, and automated cold-email workflows integrating the Anthropic API with Stripe monetization.")

with col2:
    st.subheader("📈 Automotive Market Analytics")
    st.write("**Data Capstone Project**")
    st.write("Executed a comprehensive data analysis pipeline analyzing complex automotive market trends and metrics using Python and SQL.")
    
    st.subheader("🔫 CS2SkinWatcher")
    st.write("**Digital Asset Tracker**")
    st.write("Developed a specialized tracking application to monitor and visualize real-time price trends within the Counter-Strike 2 digital asset market.")

st.divider()

# Education & Background
st.header("Academic Background")
st.subheader("Master of Applied Business Analytics")
st.write("**University of Arkansas, Fayetteville** | *Expected May 2026* | GPA: 3.5")

st.subheader("B.S.B.A., Information Systems, Business Analytics Concentration")
st.write("**University of Arkansas, Fayetteville** | *May 2025* | GPA: 3.0")
