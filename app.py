import os
import streamlit as st
from dotenv import load_dotenv

from database import (
    create_table,
    add_lead,
    get_leads,
    get_leads_by_email,
    get_lead_by_id,
    update_status,
    delete_lead,
    request_cancellation_by_id
)

from chatbot import (
    get_chatbot_response,
    generate_followup
)


# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="BizAssist AI",
    page_icon="🤖",
    layout="wide"
)

st.markdown("""
<style>

/* Main application background */
.stApp {
    background-color: #f5f7fb;
}

/* Main content area */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Main headings */
h1, h2, h3 {
    color: #172554;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #111827;
}

section[data-testid="stSidebar"] * {
    color: #ffffff;
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button {
    background-color: #2563eb;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 0.5rem 1rem;
    font-weight: 600;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background-color: #1d4ed8;
    color: white;
    border: none;
}

/* Input fields */
.stTextInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 8px;
}

/* Metrics */
div[data-testid="stMetric"] {
    background-color: white;
    padding: 16px;
    border-radius: 10px;
    border: 1px solid #e5e7eb;
}

/* Expanders */
.streamlit-expanderHeader {
    font-weight: 600;
}

</style>
""", unsafe_allow_html=True)


# Create database table
create_table()


# Session state initialization
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "admin_authenticated" not in st.session_state:
    st.session_state.admin_authenticated = False


# Display messages after page rerun
if "flash_message" in st.session_state:
    st.success(st.session_state.flash_message)
    del st.session_state.flash_message


# Sidebar navigation

st.sidebar.title("🤖 BizAssist AI")
st.sidebar.caption("Your Business Automation Assistant")

st.sidebar.divider()

st.sidebar.markdown("### MAIN MENU")

page = st.sidebar.radio(
    "Navigate to",
    [
        "Home",
        "AI Chatbot",
        "Lead Capture",
        "Find My Inquiries",
        "Admin Dashboard"
    ],
    label_visibility="collapsed"
)

st.sidebar.divider()
st.sidebar.caption("Powered by AI | DigitalGrow")


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------


if page == "Home":

    st.title("🤖 Welcome to BizAssist AI")

    st.markdown(
        """
        ### Your AI-Powered Business Automation Assistant

        Helping businesses connect with DigitalGrow through
        intelligent customer support and inquiry management.
        """
    )

    st.divider()

    st.subheader("What Can BizAssist AI Do?")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 💬 AI Chatbot")
        st.write(
            "Get instant answers about our services "
            "and business solutions."
        )

    with col2:
        st.markdown("### 📝 Submit Inquiry")
        st.write(
            "Share your requirements and let our team "
            "understand your business needs."
        )

    with col3:
        st.markdown("### 📊 Track Inquiry")
        st.write(
            "Find your submitted inquiries and check "
            "their current status."
        )

    st.divider()

    st.subheader("Our Digital Marketing Services")

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.markdown("### 📱 Social Media Marketing")
            st.write(
                "Build your online presence and engage "
                "with your target audience."
            )

        with st.container(border=True):
            st.markdown("### 🌐 Website Development")
            st.write(
                "Create professional and responsive "
                "websites for your business."
            )

        with st.container(border=True):
            st.markdown("### 🔍 SEO Optimization")
            st.write(
                "Improve your website's visibility "
                "in search engine results."
            )

    with col2:
        with st.container(border=True):
            st.markdown("### 📢 Google Ads Management")
            st.write(
                "Reach potential customers through "
                "targeted advertising campaigns."
            )

        with st.container(border=True):
            st.markdown("### ✍️ Content Creation")
            st.write(
                "Create engaging content to communicate "
                "your brand message."
            )

    st.divider()

    st.info(
        "Ready to grow your business? Explore our AI Chatbot "
        "or submit an inquiry using the navigation menu."
    )

    st.caption("BizAssist AI | Developed for DigitalGrow")



# --------------------------------------------------
# AI CHATBOT
# --------------------------------------------------

elif page == "AI Chatbot":

    st.title("💬 BizAssist AI Chatbot")
    if st.button("🗑️ Start New Chat"):
       st.session_state.chat_history = []
       st.rerun()

    st.write(
        "Ask questions about DigitalGrow's services "
        "and business information."
    )

    # Display previous messages
    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):
            st.write(message["content"])

    # Chat input
    user_message = st.chat_input("Ask something...")

    if user_message:

        # Display user message
        st.session_state.chat_history.append({
            "role": "user",
            "content": user_message
        })

        with st.chat_message("user"):
            st.write(user_message)

        # Prepare conversation history
        previous_messages = ""

        for message in st.session_state.chat_history[:-1]:
            previous_messages += (
                message["role"] + ": "
                + message["content"] + "\n"
            )

        # Generate AI response
        with st.chat_message("assistant"):

            with st.spinner("Generating response..."):

                response = get_chatbot_response(
                    user_message,
                    previous_messages
                )

                st.write(response)

        # Save assistant response
        st.session_state.chat_history.append({
            "role": "assistant",
            "content": response
        })


# --------------------------------------------------
# LEAD CAPTURE
# --------------------------------------------------



elif page == "Lead Capture":

    st.title("📝 Customer Inquiry Form")

    st.write(
        "Submit your details and our team will review "
        "your business requirements."
    )

    with st.form("lead_form", clear_on_submit=True):

        name = st.text_input("Full Name")
        email = st.text_input("Email Address")
        phone = st.text_input("Phone Number")

        service = st.selectbox(
            "Select Required Service",
            [
                "Social Media Marketing",
                "Website Development",
                "SEO Optimization",
                "Google Ads Management",
                "Content Creation",
                "Other"
            ]
        )

        budget = st.selectbox(
            "Estimated Budget",
            [
                "Below ₹5,000",
                "₹5,000 - ₹10,000",
                "₹10,000 - ₹25,000",
                "₹25,000 - ₹50,000",
                "Above ₹50,000",
                "Not Decided"
            ]
        )

        description = st.text_area(
            "Describe Your Requirements"
        )

        submit = st.form_submit_button("Submit Inquiry")

    if submit:

        if not name.strip() or not email.strip() or not phone.strip():

            st.error(
                "Please enter your name, email and phone number."
            )

        elif "@" not in email or "." not in email:

            st.error("Please enter a valid email address.")

        else:

            try:
                # Save inquiry immediately
                add_lead(
                    name,
                    email,
                    phone,
                    service,
                    budget,
                    description
                )

                # Store details for optional AI follow-up
                st.session_state.followup_data = {
                    "name": name.strip(),
                    "service": service,
                    "description": description
                }

                st.session_state.pop("followup_message", None)

                st.success(
                    "Your inquiry has been submitted successfully!"
                )

                st.info(
                    "You can find and track your inquiry anytime "
                    "using your registered email address."
                )

            except Exception:
                st.error(
                    "We could not save your inquiry. "
                    "Please try again."
                )

    # Generate follow-up separately, after saving the inquiry
    followup_data = st.session_state.get("followup_data")

    if followup_data:

        st.divider()
        st.subheader("Your Personalized Response")

        st.write(
            "You can generate a personalized response from "
            "DigitalGrow using your submitted details."
        )

        if st.button("Generate My Personalized Response"):

            with st.spinner("Generating your response..."):

                followup = generate_followup(
                    followup_data["name"],
                    followup_data["service"],
                    followup_data["description"]
                )

                st.session_state.followup_message = followup

        if st.session_state.get("followup_message"):

            st.success("Your personalized response is ready!")

            st.write(st.session_state.followup_message)

# --------------------------------------------------
# FIND ENQUIRY
# --------------------------------------------------

elif page == "Find My Inquiries":

    st.title("🔍 Find My Inquiries")

    st.write(
        "Enter your registered email address to find your inquiries."
    )

    email = st.text_input(
        "Registered Email Address",
        placeholder="Enter your email"
    )

    if st.button("Find My Inquiries"):

        if not email.strip():
            st.warning("Please enter your email address.")
        elif "@" not in email or "." not in email.split("@")[-1]:
            st.warning("Please enter a valid email address.")
        else:
            inquiries = get_leads_by_email(email)

            if inquiries.empty:
                st.session_state.pop("found_inquiries_email", None)
                st.session_state.pop("selected_inquiry_id", None)
                st.error("No inquiries found with this email address.")

            else:
                st.session_state["found_inquiries_email"] = email.strip()
                st.session_state.pop("selected_inquiry_id", None)
                st.success(
                    f"{len(inquiries)} inquiry/inquiries found!"
                )

    # Display inquiries for the searched email
    saved_email = st.session_state.get("found_inquiries_email")

    if saved_email:

        inquiries = get_leads_by_email(saved_email)

        if inquiries.empty:
            st.info("No inquiries are currently available.")

        else:
            st.subheader("Your Inquiries")

            for _, inquiry in inquiries.iterrows():

                inquiry_id = int(inquiry["id"])

                with st.expander(
                    f"{inquiry['service']} — {inquiry['created_at']}",
                    expanded=(
                        st.session_state.get("selected_inquiry_id")
                        == inquiry_id
                    )
                ):

                    if st.button(
                        "Track Inquiry",
                        key=f"track_{inquiry_id}"
                    ):
                        st.session_state["selected_inquiry_id"] = inquiry_id
                        st.rerun()

                    # Show details only after Track Inquiry is clicked
                    if (
                        st.session_state.get("selected_inquiry_id")
                        == inquiry_id
                    ):

                        lead = get_lead_by_id(inquiry_id)

                        if not lead.empty:

                            details = lead.iloc[0]
                            status = details["status"]

                            st.subheader("Inquiry Details")

                            st.write(f"**Service:** {details['service']}")
                            st.write(f"**Email:** {details['email']}")
                            st.write(
                                f"**Submission Date:** {details['created_at']}"
                            )
                            st.write(f"**Current Status:** {status}")

                            st.divider()

                            if status == "Cancellation Requested":

                                st.warning(
                                    "Your cancellation request is waiting "
                                    "for admin review."
                                )

                            elif status == "Cancelled":

                                st.info("This inquiry has been cancelled.")

                            else:

                                if st.button(
                                    "Cancel My Inquiry",
                                    key=f"cancel_{inquiry_id}"
                                ):

                                    result = request_cancellation_by_id(
                                        inquiry_id
                                    )

                                    if result == "deleted":

                                        st.session_state.pop(
                                            "selected_inquiry_id", None
                                        )

                                        st.success(
                                            "Your new inquiry has been deleted."
                                        )
                                        st.rerun()

                                    elif result == "requested":

                                        st.success(
                                            "Your cancellation request has "
                                            "been sent to the admin."
                                        )
                                        st.rerun()

                                    elif result == "already_processed":

                                        st.info(
                                            "This inquiry has already been "
                                            "cancelled or has a pending "
                                            "cancellation request."
                                        )

                                    else:

                                        st.error(
                                            "Unable to process your request."
                                        )





# --------------------------------------------------
# ADMIN DASHBOARD
# --------------------------------------------------

elif page == "Admin Dashboard":

    st.title("📊 Admin Dashboard")

    # Get admin password
    try:
        admin_password = st.secrets["ADMIN_PASSWORD"]
    except Exception:
        admin_password = os.getenv("ADMIN_PASSWORD")

    # Admin login
    if not st.session_state.admin_authenticated:

        st.subheader("Admin Login")

        if not admin_password:
            st.error(
                "Admin password is not configured. "
                "Set ADMIN_PASSWORD in your environment or secrets."
            )
            st.stop()

        with st.form("admin_login"):

            entered_password = st.text_input(
                "Enter Admin Password",
                type="password"
            )

            login = st.form_submit_button("Login")

        if login:

            if entered_password == admin_password:
                st.session_state.admin_authenticated = True
                st.rerun()

            else:
                st.error("Incorrect admin password.")

        st.stop()

    # Logout
    if st.button("Logout"):
        st.session_state.admin_authenticated = False
        st.rerun()

    st.divider()
    
# Get inquiries
    df = get_leads()


    if df.empty:

        st.info("No customer inquiries have been submitted yet.")

    else:

        # Dashboard metrics
        total_leads = len(df)
        new_leads = len(df[df["status"] == "New"])
        in_progress = len(df[df["status"] == "In Progress"])
        cancellation_requests = len(
            df[df["status"] == "Cancellation Requested"]
        )
        completed_leads = len(df[df["status"] == "Completed"])
        cancelled_leads = len(df[df["status"] == "Cancelled"])

        col1, col2, col3 = st.columns(3)
        col1.metric("Total Leads", total_leads)
        col2.metric("New Leads", new_leads)
        col3.metric("In Progress", in_progress)

        col4, col5, col6 = st.columns(3)
        col4.metric("Cancellation Requests", cancellation_requests)
        col5.metric("Completed", completed_leads)
        col6.metric("Cancelled", cancelled_leads)

        st.divider()

        st.subheader("Customer Inquiries")

        # Display inquiries
        for _, lead in df.iterrows():

            lead_id = int(lead["id"])
            current_status = lead["status"]

            if current_status == "Cancellation Requested":
                inquiry_heading = (
                    f'⚠️ Cancellation Requested | '
                    f'{lead["name"]} - {lead["service"]}'
                )
            else:
                inquiry_heading = (
                    f'{lead["name"]} - {lead["service"]}'
                )

            with st.expander(inquiry_heading):

                # Customer details
                st.write("**Customer Details**")
                st.write(f'Inquiry ID: {lead["id"]}')
                st.write(f'Name: {lead["name"]}')
                st.write(f'Email: {lead["email"]}')
                st.write(f'Phone: {lead["phone"]}')
                st.write(f'Service: {lead["service"]}')
                st.write(f'Budget: {lead["budget"]}')
                st.write(f'Description: {lead["description"]}')
                st.write(f'Created At: {lead["created_at"]}')
                st.write(f'Current Status: {current_status}')

                st.divider()

                # Handle cancellation requests separately
                if current_status == "Cancellation Requested":

                    st.warning(
                        "The customer has requested cancellation. "
                        "Approve the request to mark this inquiry as Cancelled."
                    )

                    if st.button(
                        "Approve Cancellation",
                        key=f"approve_{lead_id}"
                    ):

                        update_status(lead_id, "Cancelled")

                        st.session_state.flash_message = (
                            "Cancellation approved successfully!"
                        )

                        st.rerun()

                else:

                    # Update normal lead status
                    st.write("**Update Lead Status**")

                    status_options = [
                        "New",
                        "Contacted",
                        "In Progress",
                        "Completed",
                        "Not Converted",
                        "Cancelled"
                    ]

                    if current_status not in status_options:
                        current_status = "New"

                    new_status = st.selectbox(
                        "Select Status",
                        status_options,
                        index=status_options.index(current_status),
                        key=f"status_{lead_id}_{current_status}"
                    )

                    if st.button(
                        "Save Status",
                        key=f"update_{lead_id}"
                    ):

                        update_status(lead_id, new_status)

                        st.session_state.flash_message = (
                            "Lead status updated successfully!"
                        )

                        st.rerun()

                st.divider()

                # Delete inquiry
                if st.button(
                    "Delete Inquiry",
                    key=f"delete_{lead_id}"
                ):

                    st.session_state[
                        f"confirm_delete_{lead_id}"
                    ] = True

                # Confirm deletion
                if st.session_state.get(
                    f"confirm_delete_{lead_id}",
                    False
                ):

                    st.warning(
                        "Are you sure you want to permanently "
                        "delete this inquiry?"
                    )

                    col1, col2 = st.columns(2)

                    with col1:

                        if st.button(
                            "Yes, Delete",
                            key=f"confirm_{lead_id}"
                        ):

                            delete_lead(lead_id)

                            st.session_state.pop(
                                f"confirm_delete_{lead_id}",
                                None
                            )

                            st.session_state.flash_message = (
                                "Inquiry deleted successfully!"
                            )

                            st.rerun()

                    with col2:

                        if st.button(
                            "Cancel",
                            key=f"cancel_{lead_id}"
                        ):

                            st.session_state.pop(
                                f"confirm_delete_{lead_id}",
                                None
                            )

                            st.rerun()
