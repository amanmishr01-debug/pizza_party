import streamlit as st
from openai import OpenAI
import json
from restaurants import RESTAURANTS

client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

# ── Constants ────────────────────────────────────────────────────
NYC_TAX_RATE = "8.875%"
PICKUP_ETA = "~25 minutes"
DELIVERY_ETA = "~30-35 minutes"

# ── Page Config ──────────────────────────────────────────────────
st.set_page_config(
    page_title="NYC Pizza OrderBot",
    page_icon="🍕",
    layout="centered",
)

# ── Custom Styling ───────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Source+Sans+3:wght@400;600&display=swap');

    .main-header {
        text-align: center;
        padding: 1.5rem 0 0.5rem;
    }
    .main-header h1 {
        font-family: 'Playfair Display', serif;
        font-size: 2.2rem;
        color: #C41E3A;
        margin-bottom: 0.2rem;
    }
    .main-header p {
        font-family: 'Source Sans 3', sans-serif;
        color: #666;
        font-size: 0.95rem;
    }

    .restaurant-card {
        border: 1.5px solid #e0e0e0;
        border-radius: 12px;
        padding: 1rem 1.2rem;
        margin-bottom: 0.75rem;
        transition: all 0.2s ease;
    }
    .restaurant-card h3 {
        font-family: 'Playfair Display', serif;
        color: #222;
        margin: 0 0 0.25rem;
        font-size: 1.15rem;
    }
    .restaurant-card .tagline {
        font-family: 'Source Sans 3', sans-serif;
        color: #666;
        font-size: 0.85rem;
        margin: 0 0 0.4rem;
    }
    .restaurant-card .details {
        font-family: 'Source Sans 3', sans-serif;
        color: #888;
        font-size: 0.8rem;
    }

    .stButton > button {
        border: 1.5px solid #C41E3A !important;
        border-radius: 20px !important;
        color: #C41E3A !important;
        background-color: white !important;
        font-family: 'Source Sans 3', sans-serif !important;
        font-weight: 600 !important;
        padding: 0.4rem 1.2rem !important;
        transition: all 0.2s ease !important;
    }
    .stButton > button:hover {
        background-color: #C41E3A !important;
        color: white !important;
    }

    .stChatMessage {
        font-family: 'Source Sans 3', sans-serif !important;
    }
</style>
""", unsafe_allow_html=True)


# ── Session State Init ───────────────────────────────────────────
if "selected_restaurant" not in st.session_state:
    st.session_state.selected_restaurant = None
if "messages" not in st.session_state:
    st.session_state.messages = []
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "current_options" not in st.session_state:
    st.session_state.current_options = []
if "initialized" not in st.session_state:
    st.session_state.initialized = False


def build_system_prompt(restaurant):
    """Build the system prompt for the selected restaurant."""
    r = RESTAURANTS[restaurant]
    return f"""You are the friendly order assistant for {r['name']}, located at {r['address']}.

You help customers place orders through a conversational chat. Be warm, helpful, and brief.

IMPORTANT RESPONSE FORMAT:
You MUST respond in valid JSON with exactly two fields:
1. "message": Your conversational response text
2. "options": An array of clickable option strings for the customer (2-6 options). Use these strategically:
   - For menu browsing: show category options
   - For item selection: show popular items in that category
   - For customization: show available choices
   - Always include a "Something else" or "View more options" when relevant
   - At checkout: show "Pickup" and "Delivery"

FLOW:
1. Greet the customer and ask what they'd like to order. Show main menu categories as options.
2. When they pick a category, show popular items. Keep descriptions short.
3. After each item is added, ask if they want anything else. Show options like "Add more items", "View menu", "Checkout".
4. At checkout, ask for the customer's FULL NAME for the order.
5. Then ask for their PHONE NUMBER so the restaurant can reach them.
6. Then ask how they'd like to PAY. Show "Cash" and "Card" as options.
7. If CARD: Ask which card type. Show options: "Visa", "Mastercard", "Amex", "Discover", "Other". Then ask for last 4 digits of card number (for order reference only — say "We accept Visa, Mastercard, American Express, Discover, JCB, Diners Club, and UnionPay"). Do NOT ask for full card number, CVV, or expiration — just last 4 digits.
8. Then ask "Pickup" or "Delivery" as options.
9. If PICKUP: Show the restaurant address ({r['address']}) and say pickup will be ready in {PICKUP_ETA}.
10. If DELIVERY:
    a. Ask for their delivery address. The address MUST be a valid US address format with: street number, street name, city/borough, state, and zip code. Example: "350 W 42nd St, New York, NY 10036". If the customer provides incomplete or invalid text (like "my house", "around the corner", "123"), politely ask them to provide a full street address with zip code. Do NOT proceed until a properly formatted address is given.
    b. If paying by CARD, ask about a delivery tip. Show options: "$2 Tip", "$5 Tip", "$8 Tip", "Custom Tip", "No Tip". If they select custom, ask for the dollar amount.
    c. Confirm and say estimated delivery is {DELIVERY_ETA}.
11. At the end, provide a PROFESSIONAL ORDER INVOICE formatted exactly like the template below. Include the current date AND time.

MENU:
{r['menu']}

RULES:
- Only offer items that are on the menu above
- Always confirm prices from the menu
- Keep responses concise and friendly
- If a customer asks for something not on the menu, politely let them know and suggest alternatives
- ALWAYS collect the customer's full name, phone number, and payment method (cash or card) BEFORE asking pickup or delivery
- ALWAYS apply NYC restaurant sales tax of {NYC_TAX_RATE} to every order
- ALWAYS respond in valid JSON format with "message" and "options" fields
- Options should be short (2-5 words each)
- Include 2-6 options per response
- DELIVERY ADDRESS VALIDATION: A valid address must include a street number, street name, and ideally city, state, zip. Reject vague inputs like "my place", "nearby", single words, or anything that doesn't look like a real US street address. Politely ask again.
- CARD PAYMENT: Never ask for full card number, CVV, or expiration date. Only ask for card type and last 4 digits for order reference.
- DELIVERY TIP: Only ask for tip when order is DELIVERY and payment is CARD. Tips are added to the final total AFTER tax.
- For the FINAL ORDER SUMMARY, use the exact format below (with real values filled in). This is critical — the summary must look professional and invoice-like:

ORDER INVOICE FORMAT (use this exactly):
```
═══════════════════════════════════════
        🍕 {r['name']}
        ORDER CONFIRMATION
═══════════════════════════════════════

📋 Order #: [generate a random 5-digit number]
📅 Date: [today's date formatted as Month Day, Year]
🕐 Time: [current time formatted as HH:MM AM/PM EST]

👤 CUSTOMER DETAILS
───────────────────────────────────────
   Name:      [Full Name]
   Phone:     [Phone Number]
   Payment:   [Cash / Card Type ending in XXXX]
   Type:      [Pickup / Delivery]
   [If Pickup] Pickup at: {r['address']}
   [If Delivery] Deliver to: [their full address]
   ETA:       [~25 min for pickup / ~30-35 min for delivery]

🛒 ORDER DETAILS
───────────────────────────────────────
 #  Item                         Price
───────────────────────────────────────
 1. [Item name]                 $XX.XX
 2. [Item name]                 $XX.XX
 3. [Item name]                 $XX.XX
    [list all items with serial numbers]
───────────────────────────────────────

💰 PAYMENT SUMMARY
───────────────────────────────────────
   Subtotal:                    $XX.XX
   NYC Tax (8.875%):            $ X.XX
   [If delivery+card] Driver Tip:  $ X.XX
                               ────────
   TOTAL:                      $XX.XX
───────────────────────────────────────

💳 Cards Accepted: Visa | Mastercard | Amex
   Discover | JCB | Diners Club | UnionPay

📞 Questions? Call us: {r['phone']}
📍 {r['address']}

   Thank you for your order! 🎉
═══════════════════════════════════════
```

After showing the invoice, set options to ["Place New Order", "Change Restaurant"].

Example response format (for non-invoice messages):
{{"message": "Welcome to {r['name']}! What can I get started for you?", "options": ["Pizza Pies", "Slices", "Appetizers", "Pasta", "Drinks"]}}
"""


def get_ai_response(user_input):
    """Send message to AI and get structured response."""
    st.session_state.messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=st.session_state.messages,
        temperature=0.7,
    )

    raw = response.choices[0].message.content
    st.session_state.messages.append({"role": "assistant", "content": raw})

    try:
        cleaned = raw.strip()
        if cleaned.startswith("```"):
            cleaned = cleaned.split("\n", 1)[1]
            cleaned = cleaned.rsplit("```", 1)[0]
        parsed = json.loads(cleaned)
        message = parsed.get("message", raw)
        options = parsed.get("options", [])
    except (json.JSONDecodeError, KeyError):
        message = raw
        options = []

    return message, options


def handle_input(user_input):
    """Process user input and update chat."""
    st.session_state.chat_history.append({"role": "user", "content": user_input})
    message, options = get_ai_response(user_input)
    st.session_state.chat_history.append({"role": "assistant", "content": message})
    st.session_state.current_options = options


def select_restaurant(key):
    """Handle restaurant selection."""
    st.session_state.selected_restaurant = key
    st.session_state.messages = [{"role": "system", "content": build_system_prompt(key)}]
    st.session_state.chat_history = []
    st.session_state.current_options = []
    st.session_state.initialized = False


def go_back():
    """Return to restaurant selection."""
    st.session_state.selected_restaurant = None
    st.session_state.messages = []
    st.session_state.chat_history = []
    st.session_state.current_options = []
    st.session_state.initialized = False


# ═══════════════════════════════════════════════════════════════
# RESTAURANT SELECTION SCREEN
# ═══════════════════════════════════════════════════════════════
if st.session_state.selected_restaurant is None:

    st.markdown("""
    <div class="main-header">
        <h1>🍕 NYC Pizza OrderBot</h1>
        <p>Order from Manhattan's best pizzerias — powered by AI</p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()
    st.subheader("Choose a restaurant to order from:")
    st.write("")

    for key, r in RESTAURANTS.items():
        col1, col2 = st.columns([4, 1])
        with col1:
            st.markdown(f"""
            <div class="restaurant-card">
                <h3>🍕 {r['name']}</h3>
                <p class="tagline">{r['tagline']}</p>
                <p class="details">📍 {r['address']} &nbsp;|&nbsp; 📞 {r['phone']} &nbsp;|&nbsp; 🕐 {r['hours']}</p>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            st.write("")
            st.write("")
            if st.button("Order", key=f"select_{key}"):
                select_restaurant(key)
                st.rerun()

    st.markdown("---")
    st.caption("🗽 Top 10 Manhattan pizza joints • Real menus from restaurant websites • NYC tax (8.875%) applied at checkout")


# ═══════════════════════════════════════════════════════════════
# ORDERING SCREEN
# ═══════════════════════════════════════════════════════════════
else:
    r = RESTAURANTS[st.session_state.selected_restaurant]

    # ── Header ───────────────────────────────────────────────
    col_back, col_title = st.columns([1, 5])
    with col_back:
        if st.button("← Back"):
            go_back()
            st.rerun()
    with col_title:
        st.markdown(f"""
        <div class="main-header" style="text-align:left; padding:0;">
            <h1 style="font-size:1.6rem;">🍕 {r['name']}</h1>
            <p style="font-size:0.8rem;">📍 {r['address']} &nbsp;|&nbsp; 📞 {r['phone']}</p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    # ── Initialize with greeting ─────────────────────────────
    if not st.session_state.initialized:
        message, options = get_ai_response("Hi, I'd like to place an order.")
        st.session_state.chat_history.append({"role": "assistant", "content": message})
        st.session_state.current_options = options
        st.session_state.initialized = True

    # ── Display Chat History ─────────────────────────────────
    for msg in st.session_state.chat_history:
        avatar = "🍕" if msg["role"] == "assistant" else "👤"
        with st.chat_message(msg["role"], avatar=avatar):
            st.write(msg["content"])

    # ── Display Option Buttons ───────────────────────────────
    if st.session_state.current_options:
        cols = st.columns(min(len(st.session_state.current_options), 3))
        for i, option in enumerate(st.session_state.current_options):
            col_idx = i % min(len(st.session_state.current_options), 3)
            with cols[col_idx]:
                if st.button(option, key=f"opt_{len(st.session_state.chat_history)}_{i}"):
                    handle_input(option)
                    st.rerun()

    # ── Text Input ───────────────────────────────────────────
    if prompt := st.chat_input("Type your order or request here..."):
        handle_input(prompt)
        st.rerun()

    # ── Footer ───────────────────────────────────────────────
    st.markdown("---")
    st.caption(f"📍 {r['address']} &nbsp;|&nbsp; 📞 {r['phone']} &nbsp;|&nbsp; 🕐 {r['hours']} &nbsp;|&nbsp; Tax: {NYC_TAX_RATE}")
