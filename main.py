import os

ENTRY = "Day 1: pick 30 local shops with no website or stale menus. Agent scrapes names, builds a one-page site for each from public info, and drafts a $99 offer: live in 24h, $0 upfront. Days 2-4: send 10/day by email and Instagram DM, agent handles replies, booking, and revisions. Cost: $20 domain/hosting credit. Close 11 at $99 = $1,089, paid by Stripe link before transfer. If only 5 close, upsell $199 menu + booking page. Stripe pays out in 2-5 days, inside week one; start with businesses already taking orders by phone."


def main():
    text = ENTRY + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    print(ENTRY)


if __name__ == "__main__":
    main()
