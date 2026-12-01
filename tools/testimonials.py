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

TESTIMONIALS = []
