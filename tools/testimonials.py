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
    # Supplied by AX-Channels: 5-star Google reviews, quoted word for word.
    {
        "company": "SkyPro Connect",
        "quote": "The website, our business cards, and our company portfolio were designed and executed as per our vision. I am really impressed and 100% satisfied.",
        "name": "Paballo",
        "detail": "Director, SkyPro Connect",
        "services": [],
    },
    {
        "company": "MP Sikhosana Inc",
        "quote": "I used the services to create a website for my law firm, and I was very impressed with the efficiency of service I received. I did not have to follow up on anything. I was kept up to date regarding progress. Overall, the service was 10/10. I would highly recommend them.",
        "name": "Mbali",
        "detail": "Director, MP Sikhosana Inc",
        "services": [],
    },
    {
        "company": "Sinethemba",
        "quote": "Best web design service I reserved for my business website. I highly recommend AX-Channels.",
        "name": "Sinethemba",
        "services": [],
    },
    # Supplied by AX-Channels (13 Dec 2026): 5-star Google reviews, quoted word for word.
    {
        "quote": "I had the best website design experience. Sphamandla updated me in every step when creating our brand kit and website. If you are a business owner, try axchannels their services are the best.",
        "name": "Tosmic",
        "services": [],
    },
    {
        "quote": "I was nice working with Sphamandla, he was respectful and easy to work with. My website and company profile looks great 😊. I really recommend axchannels",
        "name": "Queen Mbali",
        "services": [],
    },
    {
        "quote": "I had a great experience working with axchannels (Sphamandla). He respected my feedback and designed the website in a way that I like. Thank you",
        "name": "Amahle",
        "services": [],
    },
    {
        "quote": "Great service. I was always updated on the website and my feedback was taken into consideration all the time. I enjoyed working with Sphamandla. I love the website. Ngyabonga",
        "name": "Sbongile Mayisa",
        "services": [],
    },
    {
        "quote": "Great services, they helped me with my website and company profile. Sphamandla informed me from the start of the project to the end. I really recommend them🥰🥰",
        "name": "Bubu Vilakazi",
        "services": [],
    },
]
