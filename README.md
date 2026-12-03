# 🧇 Waffle Booth Cost System

> An adjustable-bar cost calculator for a waffle booth. Drag the bars, see your profit change live. Easy to adapt to any other food or product business.

![Streamlit](https://img.shields.io/badge/Built%20for-Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Status](https://img.shields.io/badge/status-ready%20to%20use-brightgreen)
![License](https://img.shields.io/badge/use-free%20for%20your%20business-blue)

**👉 Live app:** `https://waffle-cost-system.streamlit.app` *(replace with your own link after deploying)*

---

## ✨ What it does

| You adjust | The system works out |
|---|---|
| Number of waffles to sell | How many batter tubs to make |
| Batter per waffle and weight of one tub | Waffles per tub |
| Ready-made premix **or** your own recipe | Which one is cheaper per waffle |
| Price and sales mix per flavour | Profit by flavour and by category |
| Packaging, event costs and equipment | Net profit, break-even and starting cash |

**Flavours are grouped in 3 categories:**

1. 🥇 **Classic high-demand** – your core sellers (biggest share of sales)
2. 🍓 **Exclusive / seasonal** – limited runs that create buzz
3. 🍨 **Premium with ice cream** – highest price and margin per waffle

---

## 🚀 Quick start (2 minutes)

- [ ] Open the live app link above
- [ ] Drag **"Total waffles to sell"** to your event size
- [ ] Check the **Net profit** card at the top
- [ ] Replace the example prices with your real supplier prices (Section 6)

That is all. Everything recalculates as you drag.

---

## 📖 How to use the tool, step by step

<details open>
<summary><b>Step 1 – Scale and size</b></summary>

- **Total waffles to sell this event:** drag the bar or type a number.
- **Batter weight per waffle:** how many grams of batter go into one waffle.
- **Wastage buffer:** extra stock for drips, burnt waffles and spills (5% is a safe start).
</details>

<details>
<summary><b>Step 2 – Batter paste (one tub)</b></summary>

1. Choose **Ready-made premix** or **Own recipe flour** with the two buttons.
2. Set the ingredient amounts for **ONE tub** of batter.
3. Weigh one finished tub and enter it in **"Batter weight of one finished tub"**.
4. Read the blue note: it compares the cost per waffle of both options and tells you how much you save.
</details>

<details>
<summary><b>Step 3 – Flavour menu by category</b></summary>

- Each flavour card has its own **name, price, sales mix and toppings per waffle**.
- Use the small dropdown on a card to move a flavour to another category.
- Press **+ Add flavour** under a category to add a new one.
- **Sales mix** bars are weights. The tool turns them into percentages automatically.
</details>

<details>
<summary><b>Step 4 – Paper packaging and sticker</b></summary>

Set how many paper sleeves and stickers each waffle uses. Their cost is added to every waffle.
</details>

<details>
<summary><b>Step 5 – Event costs and equipment</b></summary>

- **Operating costs:** helper, petrol, booth fee and other costs for one event.
- **Equipment:** enter the cost and how many events it will last. This feeds **Starting cash needed** and **Profit after equipment wear**.
</details>

<details>
<summary><b>Step 6 – Supplier price list</b></summary>

For each item enter the **name, unit, pack size and price per pack**. Example: Butter, g, 500, 18. The shopping list then rounds up to whole packs.
</details>

### 📊 Reading your results

| Card or table | What it means |
|---|---|
| **Net profit** | Sales minus ingredient bill minus event costs |
| **Profit after equipment wear** | Net profit minus equipment cost spread over its life |
| **Break-even waffles** | Waffles you must sell to cover event costs and equipment wear |
| **Starting cash needed** | Equipment plus ingredient bill plus event costs |
| **Flavour profitability** | Margin and profit per flavour, grouped by category |
| **Shopping list** | Whole packs to buy, cost and leftover stock |

---

## 🌐 Publish it online (GitHub + Streamlit)

### Files you need

```
your-repo/
├── app.py
├── requirements.txt
└── booth_cost_system.html
```

> ⚠️ All 3 files must be in the **main folder** of the repo, not inside a subfolder.

<details open>
<summary><b>A. Put the files on GitHub</b></summary>

1. Sign in at [github.com](https://github.com).
2. Click **New repository**, name it (for example `waffle-cost-system`), set it to **Public**, then **Create repository**.
3. Click **Add file → Upload files**.
4. Drag in `app.py`, `requirements.txt` and `booth_cost_system.html`.
5. Click **Commit changes**.
</details>

<details open>
<summary><b>B. Deploy on Streamlit</b></summary>

1. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
2. Click **Create app** (or **New app**).
3. Pick your repository.
4. Branch: `main`. Main file path: `app.py`.
5. Click **Deploy** and wait a minute or two.
6. Copy your app link and paste it at the top of this README.
</details>

<details>
<summary><b>C. Update the app later</b></summary>

1. Open the file on GitHub, click the pencil icon (or upload a new version with the same name).
2. Click **Commit changes**.
3. Streamlit redeploys by itself.
</details>

### 📋 Copy-paste: `requirements.txt`

```
streamlit>=1.30
```

### 📋 Copy-paste: `app.py`

```python
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Booth Cost System", page_icon="🧇", layout="wide")

st.markdown(
    "<style>.block-container{padding:0.5rem 0.5rem 0 0.5rem;max-width:100%}"
    "header{visibility:hidden}</style>",
    unsafe_allow_html=True,
)

here = Path(__file__).parent
target = here / "booth_cost_system.html"
if not target.exists():
    found = sorted(here.glob("*.html"))
    target = found[0] if found else None

if target is None:
    st.error("No .html file found next to app.py. Upload booth_cost_system.html to the SAME folder as app.py in your GitHub repo.")
    st.write("Files Streamlit can see here:", sorted(p.name for p in here.iterdir()))
else:
    components.html(target.read_text(encoding="utf-8"), height=2600, scrolling=True)
```

---

## 🔁 Use it for another business

1. Click **Start blank (other business)** in Section 1.
2. Rename the product, set your currency symbol and add your ingredients in the price list.
3. Build your base recipe, your variants (flavours, sizes or products) and your packaging.
4. Add your event costs and equipment.

Click **Reset to waffle example** any time to go back to the starting setup.

---

## 🛠️ Troubleshooting

<details>
<summary><b>FileNotFoundError on Streamlit</b></summary>

The HTML file is missing from the repo, has a different name, or is in a subfolder. Make sure `booth_cost_system.html` sits in the main folder next to `app.py`, then use **Manage app → Reboot app**.
</details>

<details>
<summary><b>My changes disappeared when I reopened the app</b></summary>

Settings are saved in your browser, and inside Streamlit this may not persist between visits. Write down your key numbers, or keep a copy of your own version of the HTML file with your prices already entered.
</details>

<details>
<summary><b>The bottom of the page is cut off</b></summary>

In `app.py`, raise `height=2600` to a bigger number such as `3200`.
</details>

<details>
<summary><b>My numbers look wrong</b></summary>

Check the unit and pack size in Section 6. Example: a 500 g butter block priced at RM 18 must be entered as pack size `500` and price `18`.
</details>

---

## ⚠️ Good to know

- All starting prices and recipe amounts are **estimates**. Replace them with your real supplier quotes and your own tested recipe.
- The tool is a planning aid, not accounting or financial advice.

---

## 📁 Files in this project

| File | Purpose |
|---|---|
| `booth_cost_system.html` | The calculator with adjustable bars |
| `app.py` | Shows the calculator inside Streamlit |
| `requirements.txt` | Tells Streamlit what to install |
| `README.md` | This guide |
