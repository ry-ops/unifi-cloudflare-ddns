"""unifi-cloudflare-ddns's words and art for site/build.py."""

import re

from kit import c, g, p, r, read, section, svg, t, tick

SLUG = "ry-ops/unifi-cloudflare-ddns"
NAME = "unifi-cloudflare-ddns"
TITLE = "UniFi dynamic DNS with Cloudflare: a small Worker that keeps it current"
TAGLINE = "Dynamic DNS for UniFi, on Cloudflare."
SOURCES = ["README.md", "docs/faq.md"]
README, _FAQ = read("README.md"), read("docs/faq.md")
VERSION, TOOLS, TOOLS_LEDE = "", [], ""

DESC = (
    "UniFi has no built-in Cloudflare option for dynamic DNS. This free, open-source Cloudflare Worker adds one: when your "
    "home IP address changes, your gateway tells it, and your DNS record follows."
)
H1 = "Your home IP changes. <em>Your domain keeps up.</em>"
LEDE = (
    "A Cloudflare Worker that lets UniFi devices keep a Cloudflare DNS record pointed at your changing home IP. UniFi OS "
    "has no native Cloudflare option, so this Worker is the bridge."
)
FACTS = [
    ("3", "steps to set up"),
    ("1", "zone the token may reach"),
    ("2", "record types: IPv4 and IPv6"),
    ("0", "tokens stored in the Worker"),
]
NAV_ASK, NAV_SAFETY = "What it's for", "Safety"
ASK_RUN, ASK_H = "What it's for", "Why would I need this?"
ASK_INTRO = (
    "Most home internet connections get a new address now and then. If you reach your home by name, for a VPN, a camera or "
    "a server, that name has to follow. This does it without a program running on a computer at home."
)
CHAT_LABEL = "Three situations and what the Worker does"
CHAT = [
    (
        "My provider gave me a new address overnight.",
        ["A record"],
        "Your gateway reports it and the record is updated. You don't have to notice.",
    ),
    (
        "I have IPv6.",
        ["AAAA record"],
        "The Worker sees which kind of address it got and updates the matching record.",
    ),
    (
        "My record is proxied through Cloudflare.",
        ["proxied"],
        "It stays that way. The proxy setting and the record's comment are kept.",
    ),
]
ASKS = []
PIPE_H = "What happens when my IP changes?"
PIPE_INTRO = "Your gateway makes one request, and the Worker does the rest. If anything doesn't match, it stops and says why."
PIPE = [
    ("Your gateway calls", "UniFi sends the new address, the hostname and your token.", False),
    ("Token check", "The Worker asks Cloudflare whether the token is active.", True),
    ("One zone only", "If the token can reach more than one zone, or none, it stops.", True),
    ("Find the record", "It looks for the one record with that name. It never creates one.", True),
    ("Update it", "The record gets the new address, and nothing else about it changes.", False),
]
CARDS_H = "Why do it this way?"
CARDS_INTRO = (
    "Because the parts are already there: a gateway that knows its address, and a DNS provider with an API."
)
CARDS = [
    (
        "Nothing to keep running",
        "No script on a server at home, and no container to look after. The Worker only runs when it's called.",
    ),
    (
        "Your own copy",
        "You deploy it to your own Cloudflare account. Your updates don't pass through anyone else's service.",
    ),
    ("IPv4 and IPv6", "An IPv4 address updates the A record, and an IPv6 address updates the AAAA record."),
    ("Works out the address", "Use `ip=auto` and the Worker takes the address the request came from."),
    ("Clear errors", "Wrong token, too many zones or no record: the reply says which, and so do the logs."),
    ("Short enough to read", "One TypeScript file. You can check what it does with your token."),
]
GROUPS = re.search(r"^\| Field \| Value \|.*?(?=\n\n)", README, re.M | re.S).group(0)
GROUPS_RUN, GROUPS_H = "Settings", "What do I enter in UniFi?"
GROUPS_INTRO = "Under **Settings → Internet → WAN → Dynamic DNS**, add one entry with these values. Leave `https://` off the server, and keep `%i` and `%h` as they are."
SAFETY_H = "Where does my Cloudflare token go?"
SAFETY_INTRO = "It's the one secret here, so it's worth knowing exactly where it sits."
SAFETY = [
    (
        "In your UniFi settings",
        "You enter it as the password for the dynamic DNS entry, and your gateway sends it with each update.",
    ),
    (
        "Through your Worker",
        "The Worker uses it for that one request, to talk to Cloudflare. It doesn't store it.",
    ),
    (
        "Limited to one zone",
        "The Worker refuses a token that reaches more than one zone, so you end up with one that can't touch your other domains.",
    ),
]
WARN = "**Make a token just for this.** Use the Edit zone DNS template, scoped to one zone, and you can revoke it later without breaking anything else."
SETUP_H = "How do I set it up?"
SETUP_INTRO = "Three steps. Create the DNS record in Cloudflare first: the Worker updates records, it doesn't make them."
_S = section(README, "Three-step setup")
_UNI = section(README, "3 · Configure UniFi OS")
STEPS = [
    (
        "Deploy the Worker",
        [
            re.search(r"^```sh\ngit clone.*?^```$", README, re.M | re.S).group(0),
            "Note the resulting `*.workers.dev` route.",
        ],
    ),
    ("Create a Cloudflare API token", [section(README, "2 · Create a Cloudflare API token").strip()]),
    (
        "Configure UniFi",
        [
            _UNI.split("\n\n")[0].strip()
            if _UNI.strip().startswith("In [")
            else _UNI.strip().split("\n\n")[0],
            GROUPS,
        ],
    ),
]
_OLD = _FAQ.split("**Older Gateways")[1].split("\n\n")[0].splitlines()[1:]
_USG = "\n".join(x.strip() for x in _OLD)
FAQ = [
    ("Do I need to create the DNS record first?", section(_FAQ, "6. Do I need to pre-create").strip()),
    ("What's different on an older USG?", _USG),
    ("Where does my token live?", re.search(r"The Worker stores no token:.+?one zone\.", README).group(0)),
    ("How do I check that it's working?", re.search(r"^- (Check the DDNS status.+)$", README, re.M).group(1)),
    (
        "What usually goes wrong?",
        re.search(r"^Common issues: .+?more than one zone\.", README, re.M).group(0),
    ),
    ("Can I use a wildcard?", section(_FAQ, "7. How do I configure DDNS for wildcard").strip()),
]
ABOUT = (
    "Home internet addresses change from time to time, which breaks anything that needs to find its way back to your house. "
    "This small helper keeps your web address pointing home, for people with UniFi network gear. William Walker wrote the "
    "original, and this is my version of it. Neither of us makes UniFi or Cloudflare."
)
LEGAL = (
    "Based on [willswire/unifi-ddns](https://github.com/willswire/unifi-ddns) by William Walker. UniFi is a trademark of "
    "Ubiquiti Inc. and Cloudflare of Cloudflare, Inc.; this project is independent of both."
)
DOC_LINKS = [
    ("Full FAQ", "docs/faq.md"),
    ("Contributing", "CONTRIBUTING.md"),
    ("Security policy", "SECURITY.md"),
]
PROJECT_LINKS = [("The original project", "https://github.com/willswire/unifi-ddns")]
KEYWORDS = "UniFi DDNS, Cloudflare DDNS, dynamic DNS, UDM Pro, Cloudflare Workers, home network"
OS, REQUIRES, LANGUAGE = (
    "Cloudflare Workers",
    "A Cloudflare account with your domain, and a UniFi gateway",
    "TypeScript",
)
BASED_ON = "https://github.com/willswire/unifi-ddns"
LOST = "That name <em>doesn't resolve.</em>"

ALT = (
    "A home's address changes from 198.51.100.7 to 203.0.113.42. The UniFi gateway tells the Cloudflare Worker, which checks "
    "the token, the zone and the record, and the DNS record for home.example.com changes to the new address."
)
_CHECKS = ["token is active", "one zone", "record exists"]


def hero_wide():
    b = (
        t(48, 52, "HOME", "mono dim", 12)
        + t(384, 52, "YOUR WORKER", "mono dim", 12)
        + t(684, 52, "CLOUDFLARE DNS", "mono dim", 12)
    )
    b += (
        p("M48 176L160 88L272 176V340H48Z", "card")
        + r(84, 254, 152, 38, "inkf", 10)
        + c(102, 273, 4, "okf led")
        + t(116, 278, "UniFi gateway", "inv", 14)
    )
    b += t(160, 190, "198.51.100.7", "mono dim", 13, "middle") + p("M108 186h104", "hair")
    b += g(
        "s1",
        t(160, 216, "203.0.113.42", "mono acc b", 15, "middle"),
        t(160, 238, "new address", "dim", 12, "middle"),
    )
    b += g("s2", p("M238 273h144", "awire"), t(310, 258, "/update", "mono acc", 12, "middle"))
    b += (
        r(384, 72, 212, 268, "card", 18)
        + t(404, 106, "Cloudflare Worker", "b", 16)
        + p("M384 124h212", "hair")
    )
    for i, s in enumerate(_CHECKS):
        b += (
            r(404, 142 + i * 58, 172, 44, "slab", 8)
            + t(444, 169 + i * 58, s, "", 14)
            + g(f"s{i + 3}", tick(424, 164 + i * 58))
        )
    b += p("M598 206h84", "wire")
    b += (
        r(684, 72, 240, 268, "card", 18)
        + t(704, 106, "example.com", "mono b", 15)
        + p("M684 124h240", "hair")
    )
    b += (
        r(700, 142, 208, 84, "slab", 8)
        + t(716, 168, "A  home", "mono", 13)
        + t(716, 200, "198.51.100.7", "mono dim", 15)
    )
    b += g(
        "s6",
        r(700, 142, 208, 84, "good", 8),
        t(716, 168, "A  home", "mono", 13),
        t(716, 200, "203.0.113.42", "mono b", 16),
        tick(888, 164),
    )
    b += (
        r(700, 238, 208, 34, "slab", 8)
        + t(716, 260, "MX  mail", "mono dim", 13)
        + r(700, 282, 208, 34, "slab", 8)
        + t(716, 304, "CNAME  www", "mono dim", 13)
    )
    b += g(
        "s7",
        p("M804 342v34q0 12-12 12H172q-12 0-12-12v-34", "wire"),
        r(326, 374, 308, 28, "soft", 14),
        t(480, 393, "home.example.com reaches home again", "", 13.5, "middle"),
    )
    return svg(960, 440, "wide", "A new home IP address reaches Cloudflare DNS", ALT, b)


def hero_narrow():
    b = (
        p("M56 78L170 16L284 78V176H56Z", "card")
        + t(170, 80, "198.51.100.7", "mono dim", 13, "middle")
        + p("M118 76h104", "hair")
    )
    b += (
        g("s1", t(170, 104, "203.0.113.42", "mono acc b", 15, "middle"))
        + r(94, 122, 152, 36, "inkf", 10)
        + t(170, 145, "UniFi gateway", "inv", 14, "middle")
    )
    b += g("s2", p("M170 178v28", "awire"), t(184, 197, "/update", "mono acc", 12))
    b += r(16, 208, 308, 172, "card", 18) + t(34, 238, "Cloudflare Worker", "b", 16)
    for i, s in enumerate(_CHECKS):
        b += (
            r(32, 252 + i * 41, 276, 34, "slab", 8)
            + t(68, 274 + i * 41, s, "", 14)
            + g(f"s{i + 3}", tick(50, 269 + i * 41))
        )
    b += p("M170 382v26", "wire") + r(16, 410, 308, 104, "card", 18) + t(34, 440, "example.com", "mono b", 15)
    b += r(32, 454, 276, 46, "slab", 8) + g(
        "s6",
        r(32, 454, 276, 46, "good", 8),
        t(46, 482, "A  home  203.0.113.42", "mono b", 14),
        tick(290, 477),
    )
    return svg(340, 530, "narrow", "A new home IP address reaches Cloudflare DNS", ALT, b)
