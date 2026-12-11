# Good Earth Enterprise - All Accounts
# Owner: Ellinar Olegna (ALR) / Angelo Llanera Ranille / Atom
# Motto: "If it's not yours, it's not yours."
# NOTE: Public usernames ONLY. Never put emails or passwords here.

ACCOUNTS = {
    "main_identity": {
        "real_name": "Angelo Llanera Ranille",
        "reverse_name": "Ellinar Olegna",
        "nickname": "Atom",
        "org": "Good Earth Enterprise",
        "motto": "If it's not yours, it's not yours.",
    },

    # --- IETF / Datatracker ---
    "ietf_datatracker": {
        "display_name": "Angelo L Ranille",
        "username": "ellinarolegna",  # palitan mo kung iba
        "role": "Good Earth Enterprise",
    },

    # --- GitHub ---
    "github": {
        "main_username": "YOUR-GITHUB-USERNAME-DITO",
        "org": "YOUR-GITHUB-ORG-DITO",
    },

    # --- Slack ---
    "slack": {
        "main_account": "Ellinar Olegna (ALR)",
        "other_accounts": [
            "YOUR-OTHER-SLACK-1",
            "YOUR-OTHER-SLACK-2",
            "YOUR-OTHER-SLACK-3",
        ],
        "note": "All accounts are me. Main is Ellinar.",
    },

    # --- Wiki ---
    "wiki": {
        "username": "Ellinar Olegna",
        "page": "YOUR-WIKI-LINK-DITO",
    },

    # --- Other Characters ---
    "other_aliases": [
        "Atom",
        "Ellinar Olegna",
        "Angelo Llanera Ranille",
    ],
}

def who_is_atom():
    main = ACCOUNTS["main_identity"]
    return f"{main['nickname']} = {main['real_name']} reversed = {main['reverse_name']} | {main['org']}"

def list_all_accounts():
    for key, value in ACCOUNTS.items():
        print(f"\n[{key}]")
        print(value)

if __name__ == "__main__":
    print(who_is_atom())
    print("\n--- All Accounts (Public Only) ---")
    list_all_accounts()
