"""Client testimonials shown on the home page and the service pages.

Only add real reviews, copied word for word from the Google Business Profile
(or another source the client agreed to), with the reviewer's name as it
appears there. Never write or edit a testimonial yourself: invented or
reworded reviews mislead visitors and break advertising rules.

While this list is empty, the testimonial section is not rendered anywhere.

Each entry:
    {
        "quote": "The review text, exactly as written.",
        "name": "Reviewer name as shown on Google",
        "detail": "Company or role (optional, only if the reviewer gave it)",
        "date": "2026-10",            # month of the review (optional)
        "services": ["website-design-development"],  # service page slugs it relates to;
                                                     # [] shows it as a general review
        "source": "Google",
    }

Service slugs: website-design-development, ui-ux-design, saas-dashboard-design,
mobile-app-design, branding-graphic-design.
"""

TESTIMONIALS = [
    # Supplied by AX-Channels as published client reviews; quoted word for word.
    # "home_only": shown on the home page, not on the service pages.
    {
        "company": "SkyPro Connect",
        "quote": "The website, our business cards, and our company portfolio were designed and executed as per our vision. I am really impressed and 100% satisfied.",
        "name": "Paballo",
        "detail": "Director, SkyPro Connect",
        "services": [],
        "home_only": True,
    },
    {
        "company": "MP Sikhosana Inc",
        "quote": "I used the services to create a website for my law firm, and I was very impressed with the efficiency of service I received. I did not have to follow up on anything. I was kept up to date regarding progress. Overall, the service was 10/10. I would highly recommend them.",
        "name": "Mbali",
        "detail": "Director, MP Sikhosana Inc",
        "services": [],
        "home_only": True,
    },
    {
        "company": "Sinethemba",
        "quote": "Best web design service I reserved for my business website. I highly recommend AX-Channels.",
        "name": "Sinethemba",
        "services": [],
        "home_only": True,
    },
]
