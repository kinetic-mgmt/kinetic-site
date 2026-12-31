#!/usr/bin/env python3
"""Builds the Kinetic Management static site. Run: python3 build.py

Contact routes through Calendly, not a mail link.
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://kinetic-mgmt.com"
CAL = "https://calendly.com/craig-kinetic-mgmt/30min"
CAL_MM = "https://calendly.com/craig-kinetic-mgmt/momentum-mondays"
CAL_AUDIT = "https://calendly.com/craig-kinetic-mgmt/free-social-media-audit"
CAL_CLOSER = "https://calendly.com/craig-kinetic-mgmt/sales-closer-interview"

NAV = [("social-media-for-loan-officers", "Loan officers"),
       ("social-media-for-benefits-firms", "Benefits firms"),
       ("social-media-for-roofers", "Roofers"),
       ("momentum-mondays", "Momentum Mondays"),
       ("careers", "Careers")]


# Profiles that belong to the company and to Craig. Checked live Dec 27, 2026.
BIZ_PROFILES = [
    "https://www.instagram.com/kinetic.management/",
    "https://www.tiktok.com/@kinetic.management",
    "https://www.linkedin.com/company/kinetic-mgmt/",
    "https://www.youtube.com/@kineticmgmt",
    "https://www.facebook.com/profile.php?id=61588948241060",
]
CRAIG_PROFILES = [
    "https://www.instagram.com/the_one_mr.rogers",
    "https://www.tiktok.com/@the_mr.rogers",
    "https://app.qwoted.com/sources/craig-rogers",
]


def page_url(path):
    """Public address of a page. Google indexed the addresses without .html, and GitHub Pages serves both."""
    return SITE + ("/" if path == "index.html" else "/" + path.removesuffix(".html"))


def head(title, desc, path, extra_ld=None):
    url = page_url(path)
    ld = {
        "@context": "https://schema.org", "@type": "ProfessionalService",
        "name": "Kinetic Management", "legalName": "Kinetic Management, LLC",
        "url": SITE + "/", "logo": SITE + "/assets/icon-512.png",
        "areaServed": "US",
        "description": "Done for you social media, branding, websites, podcasts, webinars and brand "
                       "partnerships for founder led businesses nationwide.",
        "founder": {"@type": "Person", "name": "Craig Rogers",
                    "alternateName": "Mr. Rogers", "jobTitle": "Founder",
                    "sameAs": CRAIG_PROFILES},
        "sameAs": BIZ_PROFILES,
        "serviceType": ["Social Media Management", "Branding", "Web Design",
                        "Podcast Production", "Webinars", "Brand Partnerships"],
    }
    blocks = '<script type="application/ld+json">%s</script>' % json.dumps(ld)
    if extra_ld:
        blocks += '\n<script type="application/ld+json">%s</script>' % json.dumps(extra_ld)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<link rel="icon" href="assets/favicon.ico" sizes="any">
<link rel="icon" href="assets/favicon-32.png" type="image/png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="stylesheet" href="assets/site.css">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/icon-512.png">
<meta name="twitter:card" content="summary_large_image">
{blocks}
</head>
<body>
<div class="rule"><i></i><i></i><i></i><i></i></div>
<header>
  <div class="wrap nav">
    <a class="mark" href="./">KINETIC</a>
    <nav id="nav">{"".join(f'<a href="{h}">{t}</a>' for h, t in NAV)}</nav>
    <div style="display:flex;gap:10px;align-items:center">
      <a class="btn nav-cta" href="{CAL}" target="_blank" rel="noopener">Book a free call</a>
      <button class="menu-btn" aria-label="Menu" onclick="document.getElementById('nav').classList.toggle('open')">&#9776;</button>
    </div>
  </div>
</header>
"""


FOOT = f"""
<footer>
  <div class="wrap">
    <div class="fgrid">
      <div style="max-width:300px">
        <a class="mark" href="./">KINETIC</a>
        <p style="color:var(--mute);font-size:15px;margin:16px 0 0">Done for you social, brand and web for founder led businesses. Nationwide.</p>
      </div>
      <div>
        <p class="fhead">Who we help</p>
        <a href="social-media-for-loan-officers">Loan officers</a>
        <a href="social-media-for-benefits-firms">Benefits firms</a>
        <a href="social-media-for-roofers">Roofers</a>
        <a href="social-media-for-podcast-hosts">Podcast hosts</a>
      </div>
      <div>
        <p class="fhead">Guides</p>
        <a href="what-should-a-loan-officer-post">What loan officers should post</a>
        <a href="agency-vs-freelancer-vs-diy">Agency, freelancer or DIY</a>
        <a href="loan-officer-case-study">Loan officer case study</a>
      </div>
      <div>
        <p class="fhead">Company</p>
        <a href="free-social-media-audit">Free social media audit</a>
        <a href="momentum-mondays">Momentum Mondays</a>
        <a href="careers">Careers</a>
        <a href="{CAL}" target="_blank" rel="noopener">Book a free call</a>
      </div>
      <div>
        <p class="fhead">Follow</p>
        <a href="https://www.instagram.com/the_one_mr.rogers/" target="_blank" rel="noopener">Instagram</a>
        <a href="https://www.tiktok.com/@the_mr.rogers" target="_blank" rel="noopener">TikTok</a>
        <a href="https://www.linkedin.com/company/kinetic-mgmt/" target="_blank" rel="noopener">LinkedIn</a>
      </div>
    </div>
    <div class="legal">
      <span>&copy; 2027 Kinetic Management, LLC. Nationwide.</span>
      <span>Social &middot; Brand &middot; Web</span>
    </div>
  </div>
</footer>
</body>
</html>
"""


def cards(items, cls="g3"):
    out = f'<div class="grid {cls}">'
    for num, h3, p in items:
        out += f'<div class="card"><div class="num">{num}</div><h3>{h3}</h3><p>{p}</p></div>'
    return out + "</div>"


def faq(qs):
    out = ""
    for q, a in qs:
        out += (f'<div class="card" style="margin-bottom:14px"><h3>{q}</h3>'
                f'<p style="margin-top:10px">{a}</p></div>')
    ld = {"@context": "https://schema.org", "@type": "FAQPage",
          "mainEntity": [{"@type": "Question", "name": q,
                          "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qs]}
    return out, ld


def band(h2, p, href=CAL, label="Book a free call"):
    return f"""<section class="alt band">
  <div class="wrap">
    <p class="kicker" style="color:var(--amber)">Let's talk</p>
    <h2>{h2}</h2><p>{p}</p>
    <a class="btn" href="{href}" target="_blank" rel="noopener">{label}</a>
  </div>
</section>"""


def industry(path, title, desc, eyebrow, h1, lede, why_k, why_h, why_p,
             stat, handle, qs, also):
    body, ld = faq(qs)
    statblock = ""
    if stat:
        statblock = (f'<div class="card" style="margin-top:40px"><div class="num">By the numbers</div>'
                     f'<h3 style="font-size:40px;letter-spacing:-.04em;color:var(--cyan)">{stat[0]}</h3>'
                     f'<p style="margin-top:6px;font-weight:700;color:var(--ink)">{stat[1]}</p>'
                     f'<p style="margin-top:12px">{stat[2]}</p></div>')
    return head(title, desc, path, ld) + f"""
<div class="wrap hero">
  <p class="eyebrow">{eyebrow}</p>
  <h1>{h1}</h1>
  <p class="lede">{lede}</p>
  <div class="cta-row"><a class="btn" href="{CAL}" target="_blank" rel="noopener">Book a free call</a>
  <a class="btn ghost" href="./">About Kinetic</a></div>
</div>
<section class="alt">
  <div class="wrap">
    <p class="kicker">{why_k}</p><h2>{why_h}</h2>
    <p class="sub" style="margin-bottom:0">{why_p}</p>
    {statblock}
  </div>
</section>
<section>
  <div class="wrap">
    <p class="kicker">What we handle</p><h2>Fully done for you.</h2>
    {cards(handle)}
  </div>
</section>
<section class="alt">
  <div class="wrap">
    <p class="kicker">Questions</p><h2>Common questions.</h2>
    <div style="max-width:860px">{body}</div>
    <p class="sub" style="margin:40px 0 0">We also work with {also}, plus <a href="social-media-for-podcast-hosts">podcast hosts, creators</a> and TV personalities. Not sure you need an agency? <a href="agency-vs-freelancer-vs-diy">Compare your options</a>.</p>
  </div>
</section>
{band("Let's build your momentum.", "We're taking on a few new clients. Tell us where you're headed, we'll show you how to get there.")}
""" + FOOT


PAGES = {}

PAGES["social-media-for-loan-officers.html"] = industry(
    "social-media-for-loan-officers.html",
    "Social Media for Loan Officers | Kinetic Management",
    "Done for you social media for loan officers and mortgage lenders. Personal brand, short phone video and steady posting, built around your compliance rules. Nationwide.",
    "For loan officers and mortgage lenders",
    "Social media for loan officers.",
    "People pick a loan officer they feel like they already know. We build your personal brand on Instagram, TikTok, Facebook and LinkedIn, fully done for you, so the people who look you up see a real person they want to call.",
    "Why it matters", "Your clients look you up first.",
    "Before a buyer or a realtor calls you, they check your socials. A feed of rate graphics tells them nothing. A few short videos of you explaining one thing in plain language tells them everything. <a href=\"what-should-a-loan-officer-post\" style=\"color:var(--cyan);font-weight:700\">Twelve posts you can use</a>.",
    ("94,046", "views in one month for a loan officer we work with",
     "Up from 16,194 in May 2026, almost six times the reach in five months. Her best post was a playful, personal one, not a rate graphic. Numbers come from her monthly Kinetic reports. Client name withheld. <a href=\"loan-officer-case-study\" style=\"color:var(--cyan);font-weight:700\">Read the full story</a>"),
    [("01", "Your personal brand", "A name, a look and a line people remember, built around you and not your company's logo."),
     ("02", "Short phone video", "You film a few minutes on your phone. We script it, cut it, caption it and post it."),
     ("03", "Steady posting", "Posts go out every week on every platform, even the weeks nothing is happening."),
     ("04", "Built around compliance", "Your company's marketing rules come first. Anything that needs approval goes through your compliance team."),
     ("05", "Events and community", "Charity nights, open houses and community events, promoted before and recapped after."),
     ("06", "A plain monthly report", "What worked, what didn't and the next step, in plain language.")],
    [("What does a social media agency do for a loan officer?",
      "Kinetic Management plans, films, edits and posts your content on Instagram, TikTok, Facebook and LinkedIn. We build your personal brand, write the captions, schedule everything and send a plain monthly report. You spend a few minutes a week on camera, and we handle the rest."),
     ("Do I have to be on camera?",
      "Yes, a little. People hire a person, not a rate sheet, so the posts that work best show you. We keep it short: you film a few minutes on your phone and we turn it into posts. You don't need any equipment or editing skills."),
     ("Is it compliant with mortgage advertising rules?",
      "We build every post around your company's marketing rules. We avoid rate and payment claims unless your compliance team approves the exact wording, and anything that needs review goes to them before it posts."),
     ("How long does it take to see results?",
      "Most of the growth shows up over months, not weeks. For one loan officer we work with, monthly views grew from 16,194 in May 2026 to 94,046 in October, almost six times in five months. Every business is different, and we never promise a number of clients or loans."),
     ("Do you work with loan officers outside your area?",
      "Yes. Kinetic Management works with business owners nationwide, and everything runs remotely.")],
    '<a href="social-media-for-benefits-firms">benefits and insurance firms</a> and <a href="social-media-for-roofers">roofing and home services</a>')

PAGES["social-media-for-benefits-firms.html"] = industry(
    "social-media-for-benefits-firms.html",
    "Social Media for Benefits Firms | Kinetic Management",
    "Done for you social media for benefits, workers comp and insurance firms. Campaigns with a hook, LinkedIn done right, and weekly content that makes a dry topic land. Nationwide.",
    "For benefits, workers comp and insurance firms",
    "Social media for benefits firms.",
    "Benefits, workers comp and insurance are hard to make interesting. That's the job. We build campaigns and weekly content that make business owners stop scrolling and think about what doing nothing is costing them.",
    "Why it matters", "Make a dry topic impossible to scroll past.",
    "Business owners don't wake up wanting to talk about premiums. They do care about the bill that shows up when nobody planned for it. We build content around that moment, so your firm is the one they think of when it happens.",
    None,
    [("01", "Campaigns with a hook", "One big idea carried across a month of posts, so your message sticks instead of scrolling past."),
     ("02", "LinkedIn, done right", "Posts for the owners and HR leaders who actually buy, on the platform where they spend their work day."),
     ("03", "Instagram, Facebook and TikTok", "Short video and graphics that put a face on your firm for the people who look you up."),
     ("04", "Careers and hiring", "Job postings, careers page updates and recruiting posts when you're growing the team."),
     ("05", "Your website", "Updates and pages that turn attention into booked calls."),
     ("06", "A plain report", "What worked, what didn't and the next step, on a schedule you can count on.")],
    [("Can a benefits or insurance firm really do well on social media?",
      "Yes, if the content is about the business owner's problem instead of the product. Posts about the bill nobody planned for, the claim that went sideways or the cost of doing nothing get attention that a list of plan features never will."),
     ("Which platforms matter most for a benefits firm?",
      "LinkedIn reaches the owners and HR leaders who make the decision. Instagram, Facebook and TikTok build familiarity with everyone who looks your firm up. Kinetic Management runs all of them so the message stays consistent."),
     ("How do you handle compliance and accuracy?",
      "We build content around figures and claims your team has verified. Anything illustrative is clearly made up for the joke, and your team approves posts before they go out."),
     ("Do our advisors have to be on camera?",
      "It helps, but it isn't required. Campaigns built on documents, invoices and real scenarios work without anyone on camera, and short advisor videos add a human face when you're ready."),
     ("Do you work with firms outside your area?",
      "Yes. Kinetic Management works with business owners nationwide, and everything runs remotely.")],
    '<a href="social-media-for-loan-officers">loan officers</a> and <a href="social-media-for-roofers">roofing and home services</a>')

PAGES["social-media-for-roofers.html"] = industry(
    "social-media-for-roofers.html",
    "Social Media for Roofers | Kinetic Management",
    "Done for you social media for roofing and home service companies. Real job site content, owner videos, storm season posting and recruiting. Nationwide.",
    "For roofing and home service companies",
    "Social media for roofers.",
    "Homeowners check your socials before they let you on their roof. We turn the work you already do, the crews, the jobs and the before and afters, into steady posts that show them you're the real deal.",
    "Why it matters", "Your work is the content.",
    "You don't need a studio. A crew finishing a roof, a storm cleanup, an owner explaining what to look for after hail, all of it shot on a phone, is exactly what homeowners want to see before they call.",
    None,
    [("01", "Jobs and before and afters", "Your crews send phone clips and photos. We turn them into posts every week."),
     ("02", "The owner's face", "Short videos of the owner explaining one thing homeowners should know. Trust starts there."),
     ("03", "Storm season ready", "Timely posts after storms and in the busy months, so you're top of mind when it counts."),
     ("04", "Reviews and referrals", "Happy customers turned into posts that the next homeowner believes."),
     ("05", "Recruiting crews", "Hiring posts that show what it's like to work for you."),
     ("06", "A plain report", "What worked, what didn't and the next step, in plain language.")],
    [("What should a roofing company post on social media?",
      "Real jobs: before and after shots, crews at work, quick owner videos explaining what to check after a storm, and happy customers. Homeowners want proof you show up and do good work, and phone footage from your own jobs is the most believable proof there is."),
     ("Do I need to film anything myself?",
      "A little. Your crews grab phone clips and photos on the job, and the owner records a short video now and then. Kinetic Management does the editing, captions, posting and reporting."),
     ("Does social media actually bring in roofing jobs?",
      "It builds the trust that makes a homeowner call you instead of the next name on the list, and it keeps you top of mind before and after storms. Every business is different, and we never promise a number of jobs or sales."),
     ("Can you help us hire crews too?",
      "Yes. Recruiting posts that show your team and your culture are part of what we do."),
     ("Do you work with roofers outside your area?",
      "Yes. Kinetic Management works with business owners nationwide, and everything runs remotely.")],
    '<a href="social-media-for-loan-officers">loan officers</a> and <a href="social-media-for-benefits-firms">benefits and insurance firms</a>')

SCHEDULE = [("1:00", "Learn one thing &middot; 10 min.", "Craig teaches one quick thing about your socials or your website that you can use that day."),
            ("1:10", "Check in.", 'Drop one goal in the chat: "today I\'m doing ___." No talking required.'),
            ("1:15", "Sprint 1 &middot; 45 min.", "Mics off, heads down. Do the hard thing first."),
            ("2:00", "Break &middot; 10 min.", "Stretch, grab coffee, share a quick win."),
            ("2:10", "Sprint 2 &middot; 40 min.", "Second focus block. Keep the momentum going."),
            ("2:50", "Wins.", "Share what you finished and your #1 goal for the week. Done by 3:00.")]
_mm_ld = {"@context": "https://schema.org", "@type": "Event", "name": "Momentum Mondays",
          "eventAttendanceMode": "https://schema.org/OnlineEventAttendanceMode",
          "eventStatus": "https://schema.org/EventScheduled",
          "startDate": "2027-01-04T13:00:00-05:00", "endDate": "2027-01-04T15:00:00-05:00",
          "description": "A free weekly coworking room for business owners, freelancers and creators. "
                         "Mondays, 1:00 to 3:00 PM ET on Google Meet, starting January 4, 2027. The first 10 minutes is a quick lesson on social media or websites.",
          "organizer": {"@type": "Organization", "name": "Kinetic Management", "url": SITE + "/"},
          "location": {"@type": "VirtualLocation", "url": CAL_MM},
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD", "url": CAL_MM}}
PAGES["momentum-mondays.html"] = head(
    "Momentum Mondays | Free Weekly Coworking for Business Owners | Kinetic Management",
    "A free weekly coworking and accountability room for business owners, freelancers and creators. Mondays, 1 to 3 PM ET on Google Meet.",
    "momentum-mondays.html", _mm_ld) + f"""
<div class="wrap hero">
  <p class="eyebrow">Free &middot; Mondays, 1 to 3 PM ET &middot; Starts January 4 &middot; Only 25 seats</p>
  <h1>Momentum Mondays.</h1>
  <p class="lede">A free weekly coworking room for anybody who runs their own business: loan officers, contractors, shop owners, freelancers, creators. If nobody's checking whether you did it, it's for you. Cameras optional, mics muted, no pressure to talk. Learn one quick thing about your socials or your website, name your goal, and get the hard stuff done alongside people who get it.</p>
  <div class="cta-row"><a class="btn" href="{CAL_MM}" target="_blank" rel="noopener">Save your spot</a></div>
  <div class="stats">
    <div class="stat"><b>100% free</b><span>No cost, no pitch, no catch.</span></div>
    <div class="stat"><b>Camera optional</b><span>Mics muted. No talking required.</span></div>
    <div class="stat"><b>On Google Meet</b><span>Link and reminder sent automatically.</span></div>
  </div>
</div>
<section class="alt">
  <div class="wrap">
    <p class="kicker">The two hours</p>
    <h2>Show up. Lock in. Get it done.</h2>
    <p class="sub">Same rhythm every week, so you never have to think about it. We do the scary thing first (the sales calls, the follow ups, the pitches) because those are the ones we all avoid when we're working alone.</p>
    {cards([(t, h, p) for t, h, p in SCHEDULE], "g3")}
  </div>
</section>
{band("Grab one of the 25 seats.", "There are only 25 each week. Pick a Monday and you'll get the Google Meet link, a calendar invite, and a reminder automatically, so all you have to do is show up.", CAL_MM, "Save your spot")}
""" + FOOT

PAGES["careers.html"] = head(
    "Careers | Remote Sales Closer | Kinetic Management",
    "Kinetic Management is hiring one remote sales closer. Commission only, uncapped, fully remote, 1099 independent contractor.",
    "careers.html",
    {"@context": "https://schema.org", "@type": "JobPosting", "title": "Remote Sales Closer",
     "employmentType": "CONTRACTOR", "jobLocationType": "TELECOMMUTE",
     "applicantLocationRequirements": {"@type": "Country", "name": "US"},
     "hiringOrganization": {"@type": "Organization", "name": "Kinetic Management", "url": SITE + "/"},
     "description": "You own the full sales cycle: finding prospects, running the calls, and closing new "
                    "clients on monthly retainers. Once a client signs, our team handles delivery. "
                    "Commission only and uncapped, paid twice a month on collected revenue."}
    ) + f"""
<div class="wrap hero">
  <p class="eyebrow">Careers &middot; Now hiring &middot; Fully remote</p>
  <h1>Come build momentum with us.</h1>
  <p class="lede">We are a social and brand studio for founder led businesses, and we are growing. We are looking for one closer to help more of them find us.</p>
  <div class="cta-row"><a class="btn" href="{CAL_CLOSER}" target="_blank" rel="noopener">Apply now</a></div>
  <div class="stats">
    <div class="stat"><b>Commission only</b><span>Uncapped, paid twice a month on collected revenue.</span></div>
    <div class="stat"><b>Fully remote</b><span>Work from anywhere in the US.</span></div>
    <div class="stat"><b>1099 contractor</b><span>Independent contractor, not an employee.</span></div>
  </div>
</div>
<section class="alt">
  <div class="wrap">
    <p class="kicker">Open role</p>
    <h2>Remote Sales Closer.</h2>
    <p class="sub">You own the full sales cycle: finding prospects, running the calls, and closing new clients on monthly retainers. Once a client signs, our team handles delivery. You keep the pipeline full and bring in good fit clients who stick.</p>
    {cards([("01", "What you will do", "Build your own pipeline of founder led businesses. Run discovery and sales calls, present our services, and close monthly retainer deals. Keep new clients happy through their first few months, then hand them cleanly to our delivery team."),
            ("02", "What we look for", "A track record closing B2B or services deals, with agency or marketing sales a big plus. A self starter who can build a pipeline without much direction. Confident on calls and closing, coachable, organized, and honest."),
            ("03", "What you earn", "Commission only and uncapped. A sign on bonus on every client you close, plus recurring monthly residual income that compounds as your book grows. A tiered structure pays you more as you bring in more clients. Paid twice a month on collected revenue.")])}
  </div>
</section>
{band("Think you are our closer?", "Book a 15 minute first interview and come ready to talk through your sales background and a couple of deals you are proud of closing.", CAL_CLOSER, "Apply now")}
""" + FOOT


# Loan officer case study. Client name withheld on purpose.
CASE_PATH = "loan-officer-case-study.html"
CASE_TITLE = "Loan Officer Social Media Case Study | Kinetic Management"
CASE_DESC = ("How a loan officer went from 16,194 views in May 2026 to 94,046 in October, "
        "what brought them in, what flopped, and where things settled after.")
CASE_VIEWS = [("May", 15749), ("Jun", 18550), ("Jul", 33355), ("Aug", 10179),
         ("Sep", 18366), ("Oct", 88865), ("Nov", 45577)]
top = max(v for _, v in CASE_VIEWS)
bars = "".join(
    f'<div class="col" title="{m} 2026: {v:,} Instagram views"><span class="v">{v:,}</span>'
    f'<i style="height:{v/top*230:.0f}px"></i><span class="m">{m}</span></div>' for m, v in CASE_VIEWS)
alt = "Instagram views by month in 2026. " + ", ".join(f"{m} {v:,}" for m, v in CASE_VIEWS) + "."
case_ld = {"@context": "https://schema.org", "@type": "Article",
      "headline": "A loan officer with a personal brand", "description": CASE_DESC,
      "author": {"@type": "Person", "name": "Craig Rogers"},
      "publisher": {"@type": "Organization", "name": "Kinetic Management", "url": SITE + "/"},
      "mainEntityOfPage": SITE + "/" + CASE_PATH.removesuffix(".html")}
CASE_CSS = """<style>
.bars{display:flex;align-items:flex-end;gap:14px;border-bottom:1px solid var(--line);margin-top:30px}
.col{flex:1;display:flex;flex-direction:column;align-items:center;position:relative;padding-bottom:0}
.col i{display:block;width:100%;max-width:64px;background:var(--cyan);border-radius:4px 4px 0 0}
.col .v{font-size:14px;font-weight:700;margin-bottom:8px}
.col .m{position:absolute;top:100%;margin-top:10px;color:var(--mute);font-size:14px}
.note{color:var(--mute);font-size:14.5px;margin:52px 0 0;max-width:760px}
.prose{max-width:760px}.prose p{color:var(--mute);font-size:17px;margin:0 0 18px}.prose b{color:var(--ink)}
@media(max-width:860px){.bars{gap:5px}.col .v{font-size:10.5px}.col .m{font-size:12px}}
</style>"""

case_body = f"""
<div class="wrap hero">
  <p class="eyebrow">Case study: a loan officer</p>
  <h1>People hire a person, not a rate sheet.</h1>
  <p class="lede">A loan officer came to us good at her job and too busy to post. From May to October 2026, her monthly views grew almost six times over. Here is what worked, what flopped, and what happened next.</p>
  <div class="stats">
    <div class="stat"><b>94,046</b><span>views in October 2026 on Instagram and TikTok, up from 16,194 in May</span></div>
    <div class="stat"><b>116</b><span>comments and replies in October, up from 54 in June</span></div>
    <div class="stat"><b>2,302</b><span>Instagram followers on December 26, up from 1,618 in May</span></div>
  </div>
</div>
<section class="alt"><div class="wrap">
  <p class="kicker">Where she started</p><h2>She knew she should be posting.</h2>
  <div class="prose"><p>Between closings and clients, it just wasn't happening every week. And when she did post, mostly the people who already followed her saw it.</p>
  <p>That's a real problem in lending. Before a buyer or a realtor calls, they look you up. She needed them to find a person they already liked.</p></div>
</div></section>
<section><div class="wrap">
  <p class="kicker">What we did</p><h2>We put her in front, not the rates.</h2>
  {cards([
    ("01", "A brand that is hers", "A name, a look and a tagline people remember, built around her and not a company logo."),
    ("02", "Short videos, plain words", "One money or home buying topic at a time, explained the way she would say it across a table."),
    ("03", "Her actual life", "Her pets, her friends, her team, a football dance. The stuff that makes someone feel like they know her."),
    ("04", "Her charity events", "We promoted the community events she hosts. In July, one event video on TikTok was shared 125 times."),
    ("05", "The everyday work", "We plan, edit, write the captions and schedule it all, so it still goes out in a busy closing week."),
    ("06", "A report in plain English", "Every month she hears what worked, what didn't, and what we're changing next."),
  ])}
</div></section>
<section class="alt"><div class="wrap">
  <p class="kicker">The numbers</p><h2>It was not a straight line.</h2>
  <p class="sub" style="margin-bottom:0">Instagram views by month, 2026.</p>
  <div class="bars" role="img" aria-label="{alt}">{bars}</div>
  <p class="note">August dropped. October was the breakout. November came back down to about half of that, and it was still almost three times May. It was also her best month for new followers, with 243.</p>
</div></section>
<section><div class="wrap">
  <p class="kicker">What we learned</p><h2>The fun posts did the heavy lifting.</h2>
  <div class="grid g2">
    <div class="card"><div class="num">What worked</div><h3>Playful and personal</h3><p>Her top Instagram post in October was an edited photo, and the caption let everyone in on the joke. It got 11,072 views, about one in eight of her Instagram views that month. The other seven came from everything else she posted.</p></div>
    <div class="card"><div class="num">What didn't</div><h3>Straight education</h3><p>Many of the teaching posts got fewer than 10 likes, comments, saves or shares. The advice was good. It needed her in it. So now a tip gets a personal hook and a question people want to answer.</p></div>
  </div>
</div></section>
<section class="alt"><div class="wrap">
  <p class="kicker">What we won't claim</p><h2>Views are not closings.</h2>
  <div class="prose"><p>These numbers show that more people saw her, talked to her and followed her. They don't show how many loans came from it, so we're not going to guess.</p>
  <p>In December we started asking new callers what brought them her way. When we have a real answer, we'll add it here.</p>
  <p style="font-size:14.5px;margin-top:34px">Numbers come from her monthly Kinetic reports and her Instagram and TikTok analytics. May 2026 is the first month we reported on. Client name withheld. Every business is different, and we never promise a number of clients, loans or sales.</p>
  <p style="margin-top:26px"><a href="social-media-for-loan-officers" style="color:var(--cyan);font-weight:700">See how we work with loan officers</a></p></div>
</div></section>
{band("Want people to know you before they call?", "Book a free 30 minute call. We'll look at your socials together and tell you what we'd change first.")}
"""
PAGES[CASE_PATH] = (head(CASE_TITLE, CASE_DESC, CASE_PATH, case_ld) + case_body + FOOT).replace("</head>", CASE_CSS + "\n</head>")


# Answer pages, approved by Craig Dec 27, 2026.
CYAN = 'style="color:var(--cyan);font-weight:700"'
GUIDE_CSS = """<style>
.answer{max-width:760px}
.answer p{margin:0;font-size:clamp(19px,2.2vw,23px);line-height:1.5;color:var(--ink)}
.by{color:var(--dim);font-size:14.5px;margin:22px 0 0}
.prose{max-width:760px}.prose p,.prose li{color:var(--mute);font-size:17px;margin:0 0 16px}.prose b{color:var(--ink)}
.prose ul{padding-left:20px;margin:0}
.ideas{max-width:860px;margin:0;padding:0;list-style:none}
.ideas li{border-top:1px solid var(--line);padding:20px 0}
.ideas b{display:block;font-size:18px;margin-bottom:4px}.ideas span{color:var(--mute);font-size:16px}
.scroll{overflow-x:auto;border:1px solid var(--line);border-radius:18px}
table{border-collapse:collapse;width:100%;min-width:720px;background:var(--card)}
th,td{text-align:left;vertical-align:top;padding:18px 20px;border-bottom:1px solid var(--line);font-size:15.5px}
tr:last-child td{border-bottom:0}thead th{color:var(--cyan);font-size:16px}td{color:var(--mute)}td:first-child{color:var(--ink);font-weight:700}
@media(max-width:860px){.scroll{overflow:visible;border:0}table{min-width:0;background:none}thead{display:none}
tr{display:block;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px;margin-bottom:14px}
td{display:block;border:0;padding:0 0 12px}td:first-child{font-size:18px}td:last-child{padding-bottom:0}
td[data-l]:before{content:attr(data-l);display:block;color:var(--cyan);font-weight:700;font-size:13.5px}}
</style>"""


def guide(path, title, desc, eyebrow, h1, answer, sections, qs, close):
    body, ld = faq(qs)
    art = {"@type": "Article", "headline": h1, "description": desc,
           "author": {"@type": "Person", "name": "Craig Rogers", "url": SITE + "/"},
           "publisher": {"@type": "Organization", "name": "Kinetic Management", "url": SITE + "/"},
           "mainEntityOfPage": page_url(path)}
    ld.pop("@context")
    graph = {"@context": "https://schema.org", "@graph": [art, ld]}
    out = head(title, desc, path, graph).replace("</head>", GUIDE_CSS + "\n</head>") + f"""
<div class="wrap hero">
  <p class="eyebrow">{eyebrow}</p>
  <h1>{h1}</h1>
  <div class="answer"><p>{answer}</p></div>
  <p class="by">By Craig Rogers, founder of Kinetic Management</p>
</div>"""
    for i, (k, h2, inner) in enumerate(sections):
        out += f'\n<section{" class=\"alt\"" if i % 2 == 0 else ""}><div class="wrap"><p class="kicker">{k}</p><h2>{h2}</h2>{inner}</div></section>'
    alt = ' class="alt"' if len(sections) % 2 == 0 else ""
    out += f'\n<section{alt}><div class="wrap"><p class="kicker">Questions</p><h2>Common questions.</h2><div style="max-width:860px">{body}</div></div></section>'
    return out + band(*close) + FOOT


def ideas(items):
    return '<ul class="ideas">' + "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in items) + "</ul>"



# 1 ------------------------------------------------------------------
PAGES["what-should-a-loan-officer-post.html"] = guide(
    "what-should-a-loan-officer-post.html",
    "What Should a Loan Officer Post on Social Media? | Kinetic Management",
    "Twelve post ideas for loan officers, a simple week to follow, what to skip, and the ad rules that catch people out.",
    "For loan officers and mortgage lenders",
    "What should a loan officer post on social media?",
    "Post yourself, not your rates. Mix three things: short videos that answer one real client question, moments from your actual life, and proof that you show up in your community. Keep rates and payments out unless your compliance team has approved the exact wording.",
    [("Post ideas", "Twelve posts you can use.",
      ideas([
        ("The question you got this week", "\"Somebody asked me this yesterday.\" Then answer it in 30 seconds, the way you'd say it on the phone."),
        ("A word nobody explains", "Escrow. Points. Underwriting. Pick one per video and skip the textbook version."),
        ("The mistake you keep seeing", "Buying a truck the week before closing is a classic. Say what happened and what to do instead, with no client details."),
        ("What happens after you apply", "Walk through the steps in order. Most people are nervous because nobody told them what comes next."),
        ("A myth you're tired of", "\"No, you don't need perfect credit to have a conversation.\""),
        ("The day of a closing", "The coffee, the drive, the waiting, the keys. Ask before you show anyone's face, house or paperwork."),
        ("Your real life", "The dog, the kids' game if you're comfortable with it, the terrible golf swing. This is what makes you a person and not an ad."),
        ("A joke only your industry gets", "Agents and other lenders will share it, and they're the ones who send you people."),
        ("A local business you love", "Go in, film ten seconds, tag them. They'll usually share it with their followers."),
        ("An agent you like working with", "Say one specific thing they did well. Don't trade the shout out for referrals."),
        ("Something you got wrong", "And what you do differently now. People trust that more than another award."),
        ("An event you're hosting or helping", "Post before it, during it and after it. One event can easily be three posts."),
      ])),
     ("A simple week", "Four posts is plenty.",
      cards([
        ("Monday", "Answer one question", "A 30 second video of you talking. One topic."),
        ("Wednesday", "Show your life", "A photo or a quick clip that has nothing to do with loans."),
        ("Thursday", "Show your community", "A local spot, an agent, an event."),
        ("Saturday", "Have some fun", "The joke, the trend, the bad golf swing."),
      ], "g2") +
      '<p class="sub" style="margin:34px 0 0">If four is too many, do two. Two every week beats ten in January and nothing in March. Film the talking ones back to back in one sitting and you\'re set for the month.</p>'),
     ("What to skip", "The posts that don't do much.",
      f"""<div class="prose"><ul>
      <li><b>Daily rate graphics.</b> They're out of date by lunch, they look like everyone else's, and they bring in the ad rules below.</li>
      <li><b>Company templates with your headshot dropped in.</b> People can tell.</li>
      <li><b>Long lessons with no you in them.</b> We've watched good advice get fewer than 10 likes, comments, saves or shares. Put a story in front of the same tip.</li>
      <li><b>\"Call me for all your mortgage needs.\"</b> Ask a question they'd want to answer instead.</li></ul>
      <p style="margin-top:26px">For one loan officer we work with, the top Instagram post in October 2026 was a playful edited photo, not a rate. <a href="loan-officer-case-study" {CYAN}>See her numbers, including the month that flopped</a>.</p></div>"""),
     ("The rules", "What gets loan officers in trouble.",
      """<div class="prose"><p>A post that promotes your loans can count as an ad, even on your personal page. These are the ones to know:</p><ul>
      <li><b>Rates.</b> If an ad states a rate, <a href="https://www.ecfr.gov/current/title-12/section-1026.24" target="_blank" rel="noopener">federal rules (Regulation Z)</a> say it has to be shown as an annual percentage rate, in those words.</li>
      <li><b>Payments and terms.</b> Naming a payment amount, the number of payments, the length of the loan or a finance charge means you also have to include more, like the APR and the full repayment terms. A down payment can trigger it too in some cases.</li>
      <li><b>Promises.</b> <a href="https://www.ecfr.gov/current/title-12/section-1014.3" target="_blank" rel="noopener">Regulation N</a> bars misleading people about whether they're preapproved or guaranteed, or implying you're tied to a government agency.</li>
      <li><b>Your NMLS number.</b> States and companies have their own rules on where it goes. Ask yours, then put it in your bio at the very least.</li></ul>
      <p style="margin-top:22px">This isn't legal advice. Your compliance team has the final word, and it's worth asking them once, up front, what they need to see before you post.</p></div>""")],
    [("How often should a loan officer post on social media?",
      "Two to four times a week is a good target. What matters most is that you can keep it up during a busy closing week, so pick a number you'll actually hit."),
     ("Which platform is best for a loan officer?",
      "Start with Instagram, because buyers and agents both look you up there, and share the same videos to Facebook and TikTok. Use LinkedIn if you want more agents, builders and business owners to know you."),
     ("Can a loan officer post interest rates on social media?",
      "You can, but a stated rate has to be shown as an annual percentage rate, and payment details bring in more required disclosures. Most loan officers are better off leaving rates out and getting compliance approval for the exact wording when they do include one."),
     ("Do I have to be on camera?",
      "It helps more than anything else you can do. Thirty seconds on your phone is enough. If you're not ready, start with photos and your own voice over a clip."),
     ("Can someone do this for me?",
      "Yes. Kinetic Management scripts, edits, captions and posts for loan officers nationwide. You film a few minutes on your phone and we handle the rest.")],
    ("Want somebody else to handle this?", "Book a free 30 minute call. We'll look at your socials together and tell you what we'd post first."))

# 2 ------------------------------------------------------------------
TABLE = """<div class="scroll"><table>
<thead><tr><th></th><th>Do it yourself</th><th>Freelancer</th><th>Agency</th></tr></thead><tbody>
<tr><td>Best when</td><td>You're new, money is tight, or you honestly like doing it</td><td>You need one thing done well, like editing or captions</td><td>You want the whole thing planned, made and posted for you</td></tr>
<tr><td>What it costs you</td><td>Your time, every week</td><td>Usually less than an agency, plus your time to direct it</td><td>Usually the most money and the least of your time</td></tr>
<tr><td>Who comes up with the ideas</td><td>You</td><td>Often still you</td><td>They should. Ask to see some</td></tr>
<tr><td>What you get</td><td>Whatever you can finish</td><td>One person's skills</td><td>Strategy, video, design and posting in one place</td></tr>
<tr><td>What goes wrong</td><td>You get busy and it stops</td><td>They get sick, get busy or move on</td><td>You get handed to someone you never met and the posts turn generic</td></tr>
<tr><td>What you still have to do</td><td>All of it</td><td>Direct, review, fill the gaps</td><td>Be on camera a little and approve posts</td></tr>
</tbody></table></div>"""
TABLE = re.sub(r"<tr><td>(.*?)</td><td>(.*?)</td><td>(.*?)</td><td>(.*?)</td></tr>",
    r'<tr><td>\1</td><td data-l="Do it yourself">\2</td><td data-l="Freelancer">\3</td><td data-l="Agency">\4</td></tr>', TABLE)
PAGES["agency-vs-freelancer-vs-diy.html"] = guide(
    "agency-vs-freelancer-vs-diy.html",
    "Social Media Agency vs Freelancer vs Doing It Yourself | Kinetic Management",
    "An honest comparison for business owners: when to do your own social media, when to hire a freelancer, when an agency makes sense, and what to ask first.",
    "For business owners",
    "Agency, freelancer or do it yourself?",
    "Do it yourself if you're just starting and you'll really post every week. Hire a freelancer if you know what you want and need one skill. Hire an agency if you want the ideas, the videos and the posting off your plate. If you're not sure, start with the smallest one you'll stick with.",
    [("Side by side", "The honest comparison.",
      '<p class="sub">We\'re an agency, so read this knowing that. We still don\'t think everybody needs one.</p>' + TABLE),
     ("Which one is you", "Pick the one that sounds familiar.",
      cards([
        ("Do it yourself", "\"I just need to start.\"", "You're still figuring out who you sell to. Post for three months on your phone. What you learn makes any future hire better."),
        ("Freelancer", "\"I have the ideas, I'm just slow.\"", "You know what to say and you like saying it. You need someone to edit, design or schedule."),
        ("Agency", "\"I know it matters and it never happens.\"", "You've got steady clients, no spare hours, and a page that went quiet months ago."),
      ])),
     ("Before you sign", "Eight questions to ask anyone.",
      ideas([
        ("Who will actually do my work?", "Get a name. Then ask to meet them."),
        ("Can I see a month of real posts for one client?", "One great post tells you very little. A normal month tells you a lot."),
        ("Where do the ideas come from?", "If the answer is \"you send them to us,\" you're hiring a scheduler. That's fine if it's what you want."),
        ("Do I approve posts before they go out?", "You should be able to."),
        ("Who owns the accounts, the videos and the files?", "It should be you, in writing."),
        ("What happened when something flopped?", "Everybody has a bad month. You want someone who'll tell you about it."),
        ("What do I get every month that shows it's working?", "Ask for a report you can read without a dictionary."),
        ("How do I leave?", "Know the notice period and what gets handed back to you."),
      ])),
     ("Walk away if", "Four red flags.",
      """<div class="prose"><ul>
      <li><b>They guarantee followers, leads or sales.</b> Nobody controls that.</li>
      <li><b>They want to buy followers or likes.</b> Fake followers don't call you.</li>
      <li><b>They need to own your accounts.</b> They need access. That's different.</li>
      <li><b>Every client's page looks the same.</b> Yours will too.</li></ul></div>""")],
    [("Is it better to hire a social media agency or a freelancer?",
      "Hire a freelancer when you have the plan and need one skill, like editing. Hire an agency when you want the plan, the content and the posting handled together. The deciding question is how much directing you want to do yourself."),
     ("When is it worth hiring a social media agency?",
      "When you have steady clients, you know who you want more of, and posting keeps losing to everything else on your list. If you're still working out what you sell, do it yourself a little longer."),
     ("Can a small business do its own social media?",
      "Yes. A phone and two good posts a week is enough to start. It works for as long as you keep doing it, and stopping is the usual problem."),
     ("How long before social media works?",
      "Plan on months, not weeks, whoever does it. Look for more people seeing you and talking to you first. Anyone promising a number of sales is guessing."),
     ("What does Kinetic Management do?",
      "Kinetic Management is a done for you agency for founder led businesses nationwide. We plan, script, edit, design and post, and you stay the face of it. We'll also tell you if you're not ready for us yet.")],
    ("Not sure which one you need?", "Book a free 30 minute call and we'll tell you straight, even if the answer is to keep doing it yourself for now."))

# 3 ------------------------------------------------------------------
p3 = industry(
    "social-media-for-podcast-hosts.html",
    "Social Media for Podcast Hosts and Creators | Kinetic Management",
    "Done for you social media for podcast hosts, creators and personalities. Clips, video, covers, guest posts and steady posting on every platform. Nationwide.",
    "For podcast hosts, creators and personalities",
    "Social media for podcast hosts and creators.",
    "You already made the good part. We turn each episode into clips, posts and guest shares on Instagram, TikTok, YouTube, Facebook and LinkedIn, so people who have never heard of your show find it.",
    "Why it matters", "\"New episode, link in bio\" isn't a plan.",
    "Someone who's never heard of you won't give you an hour. They might give you 30 seconds. If those 30 seconds are funny, honest or useful by themselves, they'll go looking for the rest.",
    ("78%", "of Americans age 12 and up use YouTube every week",
     "And 80% have listened to or watched a podcast at least once. If your show isn't on video, a lot of those people won't run into it. Source: <a href=\"https://podnews.net/press-release/infinite-dial-us-2026\" target=\"_blank\" rel=\"noopener\" style=\"color:var(--cyan);font-weight:700\">The Infinite Dial 2026, Edison Research</a>."),
    [("01", "Clips worth stopping for", "We find the moments that make sense without the rest of the episode, then cut and caption them."),
     ("02", "Launch and episode days", "Trailers, covers and a plan for the week, so an episode doesn't come and go in one post."),
     ("03", "Guest posts, ready to share", "Your guest gets a clip and a caption they can post in a minute, in front of their own people."),
     ("04", "You, between episodes", "Behind the scenes, bad takes, opinions. People follow hosts, not feeds."),
     ("05", "Brand partnerships", "We help you package the show for sponsors and make the content they're paying for."),
     ("06", "A plain monthly report", "Which clips people watched, which ones they skipped, and what we're changing.")],
    [("How do you promote a podcast on social media?",
      "Pull three to five short clips from each episode, each one making sense by itself, and spread them across the week instead of posting them all on release day. Give your guest a clip to share, reply to the comments, and post about yourself between episodes."),
     ("How long should a podcast clip be?",
      "Start with 20 to 60 seconds. Open on the most interesting line, not the introduction, and end once the point lands. Then check where people stop watching and cut the next one tighter."),
     ("Does my podcast need video?",
      "You can do it without video, but it's harder. In 2026, 78% of Americans age 12 and up used YouTube every week, and TikTok and Instagram run on video. Two phones and decent light is enough to start."),
     ("What if I'm a creator and don't have a podcast?",
      "Same idea. We take what you already make, whether that's lives, long videos or events, and turn it into steady posts. We can also help you plan a show if you want one."),
     ("Can you promise more downloads?",
      "No, and be careful with anyone who does. We can make the show easier to find and tell you honestly what's working. Kinetic Management works with hosts and creators nationwide.")],
    "x")
old = p3[p3.index('<p class="sub" style="margin:40px 0 0">We also work with'):]
old = old[:old.index("</p>") + 4]
PAGES["social-media-for-podcast-hosts.html"] = p3.replace(old,
    '<p class="sub" style="margin:40px 0 0">We also work with <a href="social-media-for-loan-officers">loan officers</a>, <a href="social-media-for-benefits-firms">benefits and insurance firms</a> and <a href="social-media-for-roofers">roofing and home services</a>. Still deciding who should run your socials? <a href="agency-vs-freelancer-vs-diy">Compare your options</a>.</p>')


# Free social media audit. Approved by Craig Dec 31, 2026.
_q, _ld = faq([("Is the audit really free?","Yes. You keep it, and there's no obligation to work with Kinetic Management. If you'd like help after the call, we can talk about it."),("What do I need to bring?","Nothing. Put your Instagram handle or website in the notes when you book, and Craig will look at it before the call."),("Who is it for?","Business owners and professionals whose name is part of the business: loan officers, advisors, realtors, roofers, creators, podcast hosts and other owner led companies, anywhere in the country."),("What happens after the call?","You leave with three things to fix first. You can do them yourself, hand them to someone on your team, or ask us to do them.")])
_btn = f'<a class="btn" href="{CAL_AUDIT}" target="_blank" rel="noopener">Pick a time</a>'
_s = head("Free Social Media Audit for Business Owners | Kinetic Management","Craig Rogers looks at your social media and shows you three things to fix first. A free 30 minute call for business owners, nationwide.","free-social-media-audit.html",_ld)
_s += f'''<div class="wrap hero"><p class="eyebrow">Free for business owners</p><h1>I'll look at your social media and tell you what to fix.</h1><p class="lede">Pick a time and send me your Instagram handle. I'll go through your page before we talk, then show you the three things I'd change first. It takes 30 minutes, and you keep the list.</p><div class="cta-row">{_btn}</div></div>
<section class="alt"><div class="wrap"><p class="kicker">How it works</p><h2>Three steps.</h2>{cards([("01","Pick a time","Choose a time and tell me where to find you online. That's the whole form."),("02","I look first","I read your page the way a new customer would, before we get on the call."),("03","You get three fixes","We go through what's working and what I'd change first, in plain English.")])}</div></section>
<section><div class="wrap"><p class="kicker">Questions</p><h2>Before you book.</h2><div style="max-width:860px">{_q}</div></div></section>'''
_s += band("Let's look at it together.","Bring your page the way it is. You don't need to clean it up first.", CAL_AUDIT, "Pick a time")+FOOT
PAGES["free-social-media-audit.html"] = _s


def main():
    idx = os.path.join(HERE, "index.html")
    s = open(idx).read()
    s = re.sub(r'<a href="mailto:[^"]*">[^<]*</a>',
               f'<a href="{CAL}" target="_blank" rel="noopener">Book a free call</a>', s)
    s = re.sub(r'<a class="btn" href="mailto:[^"]*">Book a free call</a>',
               f'<a class="btn" href="{CAL}" target="_blank" rel="noopener">Book a free call</a>', s)
    s = re.sub(r'<a class="btn( nav-cta)?" href="#book">Book a free call</a>',
               lambda m: f'<a class="btn{m.group(1) or ""}" href="{CAL}" target="_blank" rel="noopener">Book a free call</a>',
               s)
    open(idx, "w").write(s)

    for name, html in PAGES.items():
        open(os.path.join(HERE, name), "w").write(html)
        print("wrote", name)

    urls = [page_url("index.html")] + [page_url(n) for n in PAGES]
    sm = ('<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    open(os.path.join(HERE, "sitemap.xml"), "w").write(sm)
    open(os.path.join(HERE, "robots.txt"), "w").write(
        f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    print("wrote sitemap.xml, robots.txt")


if __name__ == "__main__":
    main()
