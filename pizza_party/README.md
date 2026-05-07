# 🍕 NYC Pizza OrderBot

AI-powered ordering chatbot for Manhattan's top 10 pizzerias, built with Streamlit and OpenAI.

## Restaurants
1. Claudio Pizzeria — Hell's Kitchen
2. Joe's Pizza — Greenwich Village
3. Prince Street Pizza — SoHo
4. NY Pizza Suprema — Midtown (near MSG)
5. Patsy's Pizzeria — East Harlem (since 1933)
6. Rubirosa — Nolita
7. Upside Pizza — Times Square area
8. Angelo's Coal Oven Pizzeria — Midtown
9. Kesté Pizza e Vino — FiDi
10. Famous Ben's Pizza — SoHo

## Features
- Real menus scraped from restaurant websites
- Clickable option buttons for easy ordering
- Full name, phone number, and payment method collection
- Pickup vs Delivery flow with ETA
- NYC tax (8.875%) calculated at checkout
- Order summary with itemized prices

## Setup
1. Clone this repo
2. `pip install -r requirements.txt`
3. Create `.streamlit/secrets.toml`:
   ```
   OPENAI_API_KEY = "sk-your-key-here"
   ```
4. `streamlit run app.py`

## Deploy on Streamlit Cloud
1. Push to GitHub
2. Go to share.streamlit.io → New app
3. Add `OPENAI_API_KEY` in Secrets
4. Deploy!
