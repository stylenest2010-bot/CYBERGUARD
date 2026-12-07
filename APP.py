import streamlit as st

st.set_page_config(
    page_title="CYBERGUARD",
    page_icon="🛡️",
    layout="wide"
)
import hmac

def check_password():
    if "authenticated" not in st.session_state:
        st.session_state.authenticated = False

    if st.session_state.authenticated:
        return True

    st.title("🔐 CYBERGUARD Login")
    st.write("Enter your secret password to continue.")

    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login"):
        if hmac.compare_digest(
            password,
            st.secrets["CYBERGUARD_PASSWORD"]
        ):
            st.session_state.authenticated = True
            st.rerun()
        else:
            st.error("Incorrect password!")

    return False


if not check_password():
    st.stop()
st.markdown("""
<style>
.stApp {
    background-color: #07111f;
    color: white;
}
h1 {
    color: #00ff99;
    text-align: center;
}
h2, h3 {
    color: #00bfff;
}
div.stButton > button {
    background-color: #00bfff;
    color: black;
    border-radius: 10px;
    width: 100%;
    height: 50px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

st.title("🛡️ CYBERGUARD")

st.markdown(
    "<h3 style='text-align:center'>"
    "PERSONAL CYBERSECURITY INVESTIGATION SUITE"
    "</h3>",
    unsafe_allow_html=True
)

st.divider()

st.subheader("SECURITY OPERATIONS DASHBOARD")

module = st.selectbox(
    "SELECT INVESTIGATION MODULE",
    [
        "Home",
        "Digital Footprint Detector",
        "🎣 Phishing Awareness Simulator"
    ]
)

if module == "Home":

    st.subheader("YOUR CYBERSECURITY INVESTIGATION TOOLS")

    col1, col2 = st.columns(2)

    with col1:
        st.info("01 | DIGITAL FOOTPRINT")
        st.write("Explore how publicly shared information can create privacy risks.")

    with col2:
        st.info("02 | PHISHING LINK LAB")
        st.write("Experience a fictional phishing-awareness demonstration.")

    st.success("CYBERGUARD SYSTEM READY")

elif module == "Digital Footprint Detector":

    st.title("🔍 DIGITAL FOOTPRINT DETECTOR")

    st.write(
        "Discover how information shared online "
        "can potentially be misused."
    )

    st.warning(
        "Use fictional information for this demonstration. "
        "Never enter actual personal details."
    )

    st.header("📚 LEARN: YOUR DIGITAL FOOTPRINT")
    fp_tab1, fp_tab2, fp_tab3 = st.tabs(["What it is", "Possible dangers", "How to protect yourself"])
    with fp_tab1:
        st.subheader("What is a digital footprint?")
        st.write("A digital footprint is the trail of information created when you use websites, apps and online services. It can include posts, comments, likes, usernames, photos, location tags and information you submit.")
        st.info("Active footprint: information you deliberately share. Passive footprint: information collected as you browse or use services, such as activity and device data.")
    with fp_tab2:
        st.subheader("Why should you care?")
        st.write("When separate details are combined, they may reveal more than you intended.")
        st.markdown("- **Impersonation:** public details may help someone create a convincing fake profile.\n- **Targeted scams:** details about school, interests or friends may make scam messages more believable.\n- **Location exposure:** repeated location posts can reveal places or routines.\n- **Account risks:** reused usernames and overshared personal details can make accounts easier to target.")
    with fp_tab3:
        st.subheader("Reduce your digital footprint risks")
        st.markdown("- Set social accounts to private where appropriate.\n- Avoid posting live location, daily routines or identifying documents.\n- Review app permissions and privacy settings.\n- Use unique passwords and enable multi-factor authentication.\n- Think before accepting requests or clicking links.\n- Remove old public posts and unused accounts when possible.")

    st.divider()

    # INFORMATION SELECTION

    st.subheader("01 | INFORMATION EXPOSURE ANALYSIS")

    st.write("Select information publicly shared online:")

    name = st.checkbox("Full name")
    dob = st.checkbox("Date of birth")
    phone = st.checkbox("Phone number or email")
    location = st.checkbox("Current or frequently visited location")
    school = st.checkbox("School or workplace")
    routine = st.checkbox("Daily routine")
    username = st.checkbox("Same username across platforms")

    if st.button("🔎 INVESTIGATE MY DIGITAL FOOTPRINT"):

        score = 0
        risks = []

        if name:
            score += 10
            risks.append("Full name")

        if dob:
            score += 20
            risks.append("Date of birth")

        if phone:
            score += 25
            risks.append("Contact information")

        if location:
            score += 15
            risks.append("Location")

        if school:
            score += 10
            risks.append("School or workplace")

        if routine:
            score += 15
            risks.append("Daily routine")

        if username:
            score += 10
            risks.append("Repeated username")

        score = min(score, 100)

        st.session_state["privacy_score"] = score
        st.session_state["privacy_risks"] = risks

    # RESULTS

    if "privacy_score" in st.session_state:

        score = st.session_state["privacy_score"]
        risks = st.session_state["privacy_risks"]

        st.divider()

        st.subheader("02 | PRIVACY EXPOSURE REPORT")

        st.metric("EXPOSURE SCORE", f"{score}/100")

        st.progress(score / 100)

        if score < 25:
            st.success("LOW EXPOSURE")

        elif score < 50:
            st.info("MODERATE EXPOSURE")

        elif score < 75:
            st.warning("HIGH EXPOSURE")

        else:
            st.error("VERY HIGH EXPOSURE")

        # MISUSE EXPLANATION

        st.divider()

        st.subheader("03 | HOW COULD THIS INFORMATION BE MISUSED?")

        misuse = {

            "Full name":
                "Someone could impersonate you or create "
                "a convincing fake profile.",

            "Date of birth":
                "Someone could combine this information "
                "with other details to attempt identity fraud.",

            "Contact information":
                "Scammers could send fraudulent messages, "
                "phishing links or impersonation calls.",

            "Location":
                "Repeated location posts could reveal "
                "places you frequently visit.",

            "School or workplace":
                "Someone could impersonate a student, "
                "teacher or colleague.",

            "Daily routine":
                "Someone could predict when you are away "
                "from home or where you are likely to be.",

            "Repeated username":
                "Someone could connect your accounts "
                "across different social media platforms."
        }

        for item in risks:

            with st.expander("⚠️ " + item):

                st.write(misuse[item])

        # PRIVACY ATTACK SIMULATOR

        st.divider()

        st.header("🎯 04 | PRIVACY ATTACK SIMULATOR")

        st.write(
            "Discover how cybercriminals could combine "
            "different pieces of publicly available information."
        )

        if st.button("🚨 RUN PRIVACY ATTACK SIMULATION"):

            st.session_state["simulation_started"] = True

        if st.session_state.get("simulation_started", False):

            st.error("SIMULATED CYBERCRIME SCENARIO")

            st.write(
                "Imagine a scammer has collected some "
                "of the information you selected."
            )

            if "School or workplace" in risks:

                st.write(
                    "🏫 SCENARIO: SCHOOL IMPERSONATION\n\n"
                    "A scammer could pretend to be a school "
                    "representative and send a fraudulent "
                    "message requesting personal information."
                )

            elif "Location" in risks or "Daily routine" in risks:

                st.write(
                    "📍 SCENARIO: LOCATION-BASED SCAM\n\n"
                    "A scammer could use publicly shared "
                    "location information to create a "
                    "convincing location-related scam."
                )

            elif "Contact information" in risks:

                st.write(
                    "📱 SCENARIO: PHISHING ATTEMPT\n\n"
                    "A scammer could send a fraudulent "
                    "message pretending to represent a "
                    "trusted organisation."
                )

            elif "Full name" in risks or "Repeated username" in risks:

                st.write(
                    "👤 SCENARIO: IDENTITY IMPERSONATION\n\n"
                    "A scammer could use public profile "
                    "information to create a fake identity "
                    "or impersonate someone."
                )

            else:

                st.write(
                    "A scammer might attempt to collect "
                    "additional information through "
                    "deceptive messages or social engineering."
                )

            st.subheader("📩 EXAMPLE OF A FRAUDULENT MESSAGE")

            st.code(
                "URGENT: Your account requires verification.\n"
                "Please use the official organisation's "
                "website to check your account status.\n"
                "Do not trust unexpected verification requests."
            )

            st.warning(
                "This is a fictional educational example. "
                "No real message is sent and no personal "
                "information is collected."
            )

            st.subheader("🔎 WARNING SIGNS")

            st.write("❌ Unexpected urgent requests")

            st.write("❌ Requests for OTPs or passwords")

            st.write("❌ Suspicious links or attachments")

            st.write("❌ Messages pretending to be trusted organisations")

            st.write("❌ Requests for unnecessary personal information")

            st.subheader("🛡️ HOW TO PREVENT THIS ATTACK")

            st.write("✔ Verify unexpected requests independently.")

            st.write("✔ Never share OTPs or passwords.")

            st.write("✔ Avoid publishing personal information.")

            st.write("✔ Enable two-factor authentication.")

            st.write("✔ Report suspicious messages.")
        # LIVE URL SECURITY ANALYSER
        import re
        import ipaddress
        from urllib.parse import urlsplit

        st.markdown("---")
        st.header("🔗 LIVE URL SECURITY ANALYSER")
        st.write("Inspect a suspicious link without opening it.")

        url_input = st.text_input(
            "Paste a URL to analyse:",
            placeholder="https://example.com/login",
            key="url_security_input"
        )

        if st.button("🔍 ANALYSE URL", key="analyse_url_button"):

            if not url_input.strip():
                st.warning("Please enter a URL first.")

            else:
                candidate = url_input.strip()

                # Add a default scheme if missing
                if "://" not in candidate:
                    candidate = "https://" + candidate

                try:
                    parsed = urlsplit(candidate)
                    domain = parsed.hostname

                    if not domain:
                        st.error("Could not identify a valid domain.")
                    else:
                        risks = []
                        score = 0

                        # Check HTTPS
                        if parsed.scheme != "https":
                            risks.append("The link does not use HTTPS.")
                            score += 20

                        # Check suspicious @ symbol
                        if "@" in parsed.netloc:
                            risks.append("The URL contains an @ symbol.")
                            score += 25

                        # Check IP address
                        try:
                            ipaddress.ip_address(domain)
                            risks.append("The website uses an IP address instead of a normal domain name.")
                            score += 25
                        except ValueError:
                            pass

                        # Check URL shorteners
                        shorteners = [
                            "bit.ly", "tinyurl.com", "t.co",
                            "is.gd", "cutt.ly", "shorturl.at"
                        ]

                        if domain.lower() in shorteners:
                            risks.append("This is a URL-shortening service. The final destination is hidden.")
                            score += 20

                        # Check unusually long URLs
                        if len(candidate) > 100:
                            risks.append("The URL is unusually long.")
                            score += 10

                        # Check excessive subdomains
                        if len(domain.split(".")) > 4:
                            risks.append("The domain contains many subdomains.")
                            score += 15

                        # Check suspicious words
                        suspicious_words = [
                            "login", "verify", "account",
                            "password", "banking", "urgent",
                            "free-gift", "claim-prize"
                        ]

                        found_words = [
                            word for word in suspicious_words
                            if word in candidate.lower()
                        ]

                        if found_words:
                            risks.append(
                                "The URL contains words commonly used in deceptive messages: "
                                + ", ".join(found_words)
                            )
                            score += 10

                        # Check punycode
                        if "xn--" in domain.lower():
                            risks.append("The domain uses internationalised characters (punycode), which can sometimes disguise lookalike names.")
                            score += 20

                        score = min(score, 100)

                        st.subheader("Analysis Results")
                        st.write("**Domain detected:**", domain)
                        st.write("**URL length:**", len(candidate), "characters")

                        st.metric("URL Risk Indicator", str(score) + "/100")

                        if score >= 50:
                            st.error("HIGHER RISK INDICATORS FOUND")
                        elif score >= 20:
                            st.warning("SOME WARNING SIGNS FOUND")
                        else:
                            st.success("FEW STRUCTURAL WARNING SIGNS FOUND")

                        if risks:
                            st.markdown("### ⚠️ Warning Signs")
                            for risk in risks:
                                st.write("•", risk)
                        else:
                            st.write("No warning signs from these basic checks were detected.")

                        st.info(
                            "This is an educational heuristic, not a malware scanner. "
                            "A low score does NOT prove that a website is safe. "
                            "A dangerous website can also use HTTPS."
                        )

                except Exception:
                    st.error("Unable to analyse this URL. Check the format and try again.")
    # PHISHING LINK LAB
    st.divider()
    st.header("🎣 PHISHING LINK LAB")

    with st.expander("How does a phishing link work?"):
        st.write("""
        1. A scammer sends a deceptive message.
        2. The message contains a suspicious link.
        3. The link leads to a fake website.
        4. The website tries to trick someone into sharing personal information.
        5. That information could be misused.
        """)

        st.subheader("Example of a fictional phishing message")

        st.warning("""
        Your bank account needs verification!
        Click here:
        https://bank-login.example.test/verify
        """)

        st.write("Warning signs:")
        st.write("- Unexpected urgent message.")
        st.write("- Unfamiliar website address.")
        st.write("- Request for passwords or OTPs.")

        st.info("Never enter your password or OTP through an unexpected link.")

    # CYBERCRIME CASE FILE
    st.divider()
    st.header("🕵️ CYBERCRIME CASE FILE")

    st.subheader("CASE #001: THE STOLEN ACCOUNT")

    st.write("""
    A student receives a message claiming their social media
    account will be suspended unless they verify it immediately.

    The student clicks an unfamiliar link and enters their password.
    Later, someone else accesses the account.
    """)

    st.write("Question 1: What type of attack happened?")

    answer1 = st.radio(
        "Choose your answer:",
        ["Phishing", "DDoS attack", "Computer overheating"],
        key="case_answer1"
    )

    st.write("Question 2: What was the warning sign?")

    answer2 = st.radio(
        "Choose your answer:",
        [
            "An unexpected urgent verification message",
            "A normal school timetable",
            "A computer update"
        ],
        key="case_answer2"
    )

    st.write("Question 3: What should the student have done?")

    answer3 = st.radio(
        "Choose your answer:",
        [
            "Enter the password quickly",
            "Forward the message",
            "Visit the official website independently"
        ],
        key="case_answer3"
    )

    if st.button("SUBMIT CASE ANSWERS", key="case_submit"):
        score = 0

        if answer1 == "Phishing":
            score += 1

        if answer2 == "An unexpected urgent verification message":
            score += 1

        if answer3 == "Visit the official website independently":
            score += 1

        st.success(f"Your score: {score}/3")

        if score == 3:
            st.balloons()
            st.success("Excellent investigation!")
        else:
            st.info("Review the phishing warning signs and try again.")

    # RECOMMENDATIONS

    st.divider()

    st.subheader("05 | SECURITY RECOMMENDATIONS")

    recommendations = [

        "Keep personal information private.",
        "Avoid publishing your date of birth.",
        "Never share OTPs or banking credentials.",
        "Avoid publishing your live location.",
        "Do not reveal your daily routine.",
        "Use unique passwords.",
        "Enable two-factor authentication.",
        "Review social media privacy settings."

    ]

    for recommendation in recommendations:

        st.write("🛡️ " + recommendation)

    st.divider()

    st.info(
        "YOUR DIGITAL FOOTPRINT MATTERS. "
        "Think before you share."
    )

    st.caption(
        "Educational simulation only. "
        "Exposure scores are illustrative, "
        "not scientifically validated probabilities."
    )

elif module == "🎣 Phishing Awareness Simulator":

    st.title("🎣 CYBERGUARD | INTERACTIVE PHISHING LAB")
    st.write(
        "A controlled, fictional demonstration of how phishing can put an account at risk — "
        "including why two-factor authentication (2FA) is important but not foolproof."
    )
    st.warning(
        "TRAINING ONLY: Use fictional details. This lab does not collect passwords or OTPs, "
        "send messages, contact real services, or capture browser sessions."
    )

    st.header("📚 PHISHING, 2FA: DANGERS & PREVENTION")
    ph_tab1, ph_tab2, ph_tab3, ph_tab4, ph_tab5 = st.tabs([
        "How phishing works", "The dangers", "What is 2FA?", "How 2FA works", "2FA & phishing safety"
    ])
    with ph_tab1:
        st.subheader("What is a phishing link?")
        st.write("A phishing link leads to a deceptive page or service designed to trick someone into revealing information, downloading something harmful or approving an action.")
        st.markdown("1. A person receives an unexpected message.\n2. The message creates urgency, curiosity or fear.\n3. The link opens a page that imitates a trusted service.\n4. The person may be tricked into sharing information or approving a sign-in.")
    with ph_tab2:
        st.subheader("What can go wrong?")
        st.markdown("- **Account takeover:** stolen credentials or approved sign-ins may let someone access an account.\n- **Identity misuse:** personal details can be combined to impersonate someone.\n- **Financial loss:** fake payment or banking pages may lead to fraud.\n- **Privacy loss:** private messages, photos or contacts may be exposed if an account is compromised.\n- **Malware:** some deceptive links may lead to harmful downloads.")
    with ph_tab3:
        st.subheader("What is two-factor authentication (2FA)?")
        st.write("Two-factor authentication adds a second proof of identity after your password. It is a type of multi-factor authentication (MFA).")
        st.markdown("**The two factors should come from different categories:**\n- **Something you know:** a password or PIN.\n- **Something you have:** an authenticator app, security key or registered phone.\n- **Something you are:** a fingerprint or face recognition.")
        st.info("Example: signing in with a password and then approving a request in an authenticator app uses two different factors.")
    with ph_tab4:
        st.subheader("How does 2FA work?")
        st.markdown("1. You open the genuine service and enter your username and password.\n2. The service checks the password.\n3. It asks for a second factor, such as a code from an authenticator app, a security-key tap or a passkey confirmation.\n4. The service verifies that second factor.\n5. If both checks succeed, it creates a signed-in session.")
        st.write("A one-time code is temporary and should never be shared with another person. Push approvals should only be accepted when you personally started that sign-in.")
        st.caption("SMS codes are better than password-only protection, but authenticator apps, passkeys and hardware security keys can offer stronger protection depending on how they are implemented.")
    with ph_tab5:
        st.subheader("How can phishing target 2FA?")
        st.markdown("- **Password phishing:** a fake page may trick someone into giving away a password. A correctly enforced second factor can still stop the attacker.\n- **Code or approval tricking:** a scammer may persuade someone to reveal a one-time code or approve a sign-in they did not start.\n- **Session theft:** some advanced attacks try to steal an already-authenticated browser session. This is different from simply guessing or knowing a password.")
        st.warning("2FA is valuable, but it is not a magic shield. Never type a code into a page opened from an unexpected message, never share recovery codes, and deny unexpected sign-in prompts.")
        st.subheader("Best protection")
        st.markdown("- Use passkeys or phishing-resistant security keys where available.\n- Open the official app or type its known address yourself.\n- Check the complete website domain.\n- Never share OTPs or recovery codes.\n- Deny sign-in prompts you did not initiate.\n- Review active sessions and sign out of unfamiliar devices.")

    st.divider()

    if "cg_demo_stage" not in st.session_state:
        st.session_state.cg_demo_stage = 0
    if "cg_demo_user" not in st.session_state:
        st.session_state.cg_demo_user = "demo_student"

    visitor, investigator = st.columns([1.15, 0.85], gap="large")

    with visitor:
        st.subheader("📱 VISITOR VIEW — FICTIONAL PICSHARE")
        st.caption("This is a mock social-media experience, not a real login service.")

        if st.session_state.cg_demo_stage == 0:
            st.markdown("### 📸 PicShare")
            st.write("Share moments with your friends.")
            st.code("https://picshare-training.example.test/login", language="text")
            st.info("The .test address is reserved for examples; it is not a real login website.")
            st.text_input(
                "Fictional username", key="cg_demo_username",
                value=st.session_state.cg_demo_user
            )
            st.write("Password field (simulation only)")
            st.text_input("Dummy password", value="", type="password", disabled=True,
                          help="Password entry is represented as an event; no password is accepted or stored.")
            if st.button("Continue to simulated sign-in", key="cg_stage1"):
                st.session_state.cg_demo_user = st.session_state.get("cg_demo_username", "demo_student")
                st.session_state.cg_demo_stage = 1
                st.rerun()

        elif st.session_state.cg_demo_stage == 1:
            st.markdown("### 🔐 Additional verification")
            st.write("PicShare Training Lab is showing a fictional second-factor step.")
            st.info("Training code: 246810 — this is a fixed example, not a real OTP.")
            choice = st.radio(
                "What would you do if an unexpected page asked for this code?",
                ["I would enter it", "I would stop and verify through the official app"],
                key="cg_otp_choice"
            )
            if st.button("Submit simulated choice", key="cg_stage2"):
                st.session_state.cg_demo_choice = choice
                st.session_state.cg_demo_stage = 2
                st.rerun()

        else:
            st.markdown("### 🎞️ Welcome to PicShare (fictional feed)")
            st.caption("The demonstration has reached the mock social feed.")
            feed_items = [
                ("🌅 Sunset by the sea", "A peaceful evening by the coast."),
                ("🐶 Meet Milo", "A funny clip from our fictional pet account."),
                ("🏀 Weekend practice", "A short sports highlight from the demo feed."),
            ]
            for i, (title, caption) in enumerate(feed_items):
                with st.container(border=True):
                    st.subheader(title)
                    st.write(caption)
                    if st.button("▶ Open this reel", key=f"cg_reel_{i}"):
                        st.session_state.cg_demo_last_action = f"Opened: {title}"
                        st.rerun()
                    if st.button("♡ Like this post", key=f"cg_like_{i}"):
                        st.session_state.cg_demo_last_action = f"Liked: {title}"
                        st.rerun()
            st.caption("All posts, profiles and activity are fictional and stay inside this demo.")

    with investigator:
        st.subheader("🛡️ INVESTIGATOR VIEW")
        st.metric("Demo progress", f"{st.session_state.cg_demo_stage}/2")
        st.write("**Demo username:**", st.session_state.cg_demo_user or "Not entered")
        st.write("**Password:** Not collected")
        st.write("**OTP:** Fixed training example only; no OTP collected")
        st.write("**Current stage:**", ["Login page opened", "2FA training step", "Fictional feed"][st.session_state.cg_demo_stage])
        st.write("**Latest feed action:**", st.session_state.get("cg_demo_last_action", "No feed action yet"))
        if st.session_state.cg_demo_stage >= 1:
            st.success("Simulated sign-in event recorded (no credential values stored).")
        if st.session_state.cg_demo_stage >= 2:
            st.warning("The visitor selected: " + st.session_state.get("cg_demo_choice", "No choice recorded"))

        st.divider()
        st.markdown("### 🧠 What this demonstrates about 2FA")
        st.write(
            "2FA adds another barrier, but it cannot make a user safe if they approve an "
            "unexpected sign-in or disclose a one-time code to a convincing impostor. "
            "Some sophisticated phishing campaigns also attempt to relay a victim's "
            "authentication interaction and abuse the resulting authenticated session."
        )
        st.error(
            "This lab does NOT perform OTP interception, real-time credential relay, "
            "session-cookie theft, or account access. It illustrates the risk without "
            "providing a working credential-harvesting or MFA-bypass tool."
        )

    st.divider()
    st.header("🔬 ATTACK CONCEPT: WHY 2FA IS NOT A MAGIC SHIELD")
    st.markdown("""
    **Simplified educational sequence:**

    1. A deceptive message persuades someone to open an unfamiliar link.
    2. A lookalike page tries to make the person believe it is a trusted service.
    3. The person may disclose a password or approve an unexpected authentication request.
    4. If a one-time code is also disclosed or an authentication prompt is approved, the second factor may be defeated.
    5. Some advanced attacks target the authenticated session itself. This lab explains that risk conceptually; it does not capture or replay session tokens.

    **Important distinction:** ordinary phishing pages may steal a password but still be stopped by 2FA. More advanced attacks try to trick the person during the 2FA step or abuse an already-authenticated session. A password alone does not automatically bypass properly implemented 2FA.
    """)

    st.subheader("🛡️ How to defend yourself")
    st.write(
        "• Use passkeys or phishing-resistant security keys where available.\n"
        "• Never enter an OTP after opening an unexpected message link.\n"
        "• Deny sign-in prompts you did not initiate.\n"
        "• Check the full domain and open the official app independently.\n"
        "• Sign out of unfamiliar sessions and revoke suspicious sessions from account settings.\n"
        "• Use unique passwords and report suspicious messages."
    )

    if st.button("🔄 Reset the entire demonstration", key="cg_reset_demo"):
        for key in ["cg_demo_stage", "cg_demo_user", "cg_demo_username", "cg_demo_choice", "cg_demo_last_action"]:
            st.session_state.pop(key, None)
        st.rerun()
