import streamlit as st
import random

st.set_page_config(
    page_title="RPG",
    layout="wide"
)

st.title("RPG Game")

if "hero" not in st.session_state:
    st.session_state.hero = {
        "name": "",
        "hp": 100,
        "max_hp": 100,
        "exp": 0,
        "level": 1,
        "gold": 100,
        "attack": 5,
        "defense": 2,
        "inventory": []
    }
hero = st.session_state.hero
if hero["name"] == "":
    name = st.text_input("Hero name")
    if st.button("Create"):
        if name.strip():
            hero["name"] = name.strip()
            st.rerun()
    st.stop()

left, right = st.columns([1, 2])

with right:
    st.subheader("Actions")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("Fight"):
            monsters = [
                {
                    "name": "Goblin",
                    "attack": 5,
                    "exp": 20,
                    "gold": 20
                },
                {
                    "name": "Skeleton",
                    "attack": 15,
                    "exp": 80,
                    "gold": 70
                }
            ]
            monster = random.choice(monsters)
            damage = random.randint(
                int(monster["attack"] / 2),
                monster["attack"] * hero["level"]
            )
            damage -= hero["defense"]
            damage = max(damage, 1)
            hero["hp"] -= damage
            if hero["hp"] >= 0:
                hero["gold"] += random.randint(
                    monster["gold"],
                    monster["gold"] * hero["level"]
                )
                hero["exp"] += monster["exp"]
                if hero["exp"] >= hero["level"] * 100:
                    remaining = hero["exp"] - hero["level"] * 100
                    hero["exp"] = remaining
                    hero["level"] += 1
                    hero["max_hp"] += 10
                    hero["attack"] += 2
                    hero["defense"] += 1
                    hero["hp"] = hero["max_hp"]
                    st.success(f"Level up: {hero['level']}")
                st.success(f"You win: {monster['name']}")
                st.warning(f"You lost: {damage}hp")
                st.info(f"You got: {monster['gold']}gold, {monster['exp']}exp")
            else:
                hero["hp"] = 1
                hero["exp"] -= monster["exp"]
                st.error(f"You lose: {monster['name']}")
                st.warning(f"You lost: {monster['exp']}exp")

    with c2:
        if st.button("Heal"):
            if hero["gold"] >= hero["max_hp"] // 2:
                if hero["hp"] < hero["max_hp"]:
                    hero["gold"] -= hero["max_hp"] // 2
                    hero["hp"] = hero["max_hp"]
                    st.success("You healed")
                else:
                    st.info("You have full hp")
            else:
                st.warning("Not enough gold")

    st.divider()
    st.subheader("Shop")
    shop = {
        "Wood sword (+1 attack)": {
            "price": 50,
            "attack": 1
        },
        "Iron sword (+3 attack)": {
            "price": 130,
            "attack": 3
        },
        "Wood shield (+1 defense)": {
            "price": 50,
            "defense": 1
        },
        "Iron shield (+3 defense)": {
            "price": 130,
            "defense": 3
        }
    }
    item = st.selectbox("Choose item", list(shop.keys()))
    if st.button("Buy"):
        product = shop[item]
        if hero["gold"] >= product["price"]:
            hero["gold"] -= product["price"]
            hero["inventory"].append(item)
            if "attack" in product:
                hero["attack"] += product["attack"]
            if "defense" in product:
                hero["defense"] += product["defense"]
            st.success(f"You bought: {item}")
        else:
            st.warning("Not enough gold")

    st.divider()
    st.subheader("Inventory")
    if len(hero["inventory"]) == 0:
        st.write("Empty")
    else:
        for p in hero["inventory"]:
            st.write("- ", p)

st.markdown("""
    <style>
        div[data-testid="stProgress"]:nth-of-type(1) div > div > div {
            background-color: red !important;
        }
        div[data-testid="stProgress"]:nth-of-type(2) div > div > div {
            background-color: green !important;
        }
    </style>
""", unsafe_allow_html=True)

with left:
    st.subheader("Hero")
    st.write(f"Hero name: {hero['name']}")
    st.write(f"HP: {hero['hp']}")
    st.progress(hero["hp"] / hero["max_hp"])
    st.write(f"Max HP: {hero['max_hp']}")
    st.write(f"Attack: {hero['attack']}")
    st.write(f"Defense: {hero['defense']}")
    st.write(f"Gold: {hero['gold']}")
    st.write(f"Exp: {hero['exp']}")
    st.write(f"Level: {hero['level']}")
    st.progress(hero["exp"] / (hero["level"] * 100))
    st.write(f"To next level: {hero['level'] * 100 - hero['exp']}")