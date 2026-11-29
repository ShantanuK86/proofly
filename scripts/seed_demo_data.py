"""Seed script for generating realistic demo data for Proofly."""

import asyncio
import uuid
from datetime import datetime, timezone, timedelta, date

from app.core.database import AsyncSessionLocal, init_db
from app.models.entities import (
    User,
    Organization,
    OrganizationMember,
    CollectionPage,
    Testimonial,
    Widget,
    AuditLog,
    DailyStat,
)


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


async def seed():
    print("🌱 Initializing database schema...")
    await init_db()

    async with AsyncSessionLocal() as db:
        print("👤 Creating demo business owner...")
        user_id = uuid.uuid4()
        user = User(
            id=user_id,
            auth_subject="auth_demo_brightstudio",
            email="demo@brightstudio.design",
            name="Alex Rivera",
        )
        db.add(user)

        print("🏢 Creating Bright Studio organization...")
        org_id = uuid.uuid4()
        org = Organization(
            id=org_id,
            name="Bright Studio",
            slug="bright-studio",
            website_url="https://brightstudio.design",
            branding={
                "primary_color": "#2563EB",
                "accent_color": "#3B82F6",
                "logo_url": None,
                "badge_text": "Verified by Proofly",
            },
        )
        db.add(org)

        member = OrganizationMember(
            organization_id=org_id,
            user_id=user_id,
            role="OWNER",
        )
        db.add(member)

        print("📄 Creating review collection page...")
        col_page_id = uuid.uuid4()
        page = CollectionPage(
            id=col_page_id,
            organization_id=org_id,
            slug="bright-studio",
            title="Review Bright Studio",
            description="We appreciate your honest feedback. Your review helps us improve and helps others make informed choices.",
            is_active=True,
            settings={
                "questions": [
                    "What problem did Bright Studio solve for your business?",
                    "What specific measurable results did you achieve?",
                    "Would you recommend our team to other founders?",
                ],
                "thank_you_message": "Thank you! Your testimonial has been submitted for review.",
                "submit_button_text": "Submit Review",
            },
        )
        db.add(page)

        print("💬 Seeding authentic testimonials...")
        testimonials_data = [
            (
                "Aarav Mehta",
                "aarav@novapay.io",
                "Founder & CEO, NovaPay",
                5,
                "Bright Studio delivered our entire web application redesign two weeks ahead of schedule. Their attention to UX craftsmanship and performance is second to none.",
                "APPROVED",
                12,
            ),
            (
                "Neha Sharma",
                "neha@studioapex.co",
                "Lead Designer, Studio Apex",
                5,
                "Working with Alex and the team was an absolute pleasure. Communication was prompt, design iterations were sharp, and our customer retention increased 35%.",
                "APPROVED",
                10,
            ),
            (
                "Priya Kapoor",
                "priya@elevateconsulting.in",
                "Managing Director, Elevate Consulting",
                5,
                "The embeddable Wall of Love widget on our homepage has become our highest converting social proof asset. Highly recommend their services!",
                "APPROVED",
                8,
            ),
            (
                "Marcus Vance",
                "marcus@fintechpulse.com",
                "VP of Product, FinTech Pulse",
                4,
                "Extremely solid engineering and modern architecture. They took complex requirements and turned them into an intuitive product experience.",
                "APPROVED",
                6,
            ),
            (
                "Elena Rostova",
                "elena@cloudscale.io",
                "Head of Growth, CloudScale",
                5,
                "Conversion rates improved within the first week of deploying the new design. Clean, responsive, and beautifully executed.",
                "APPROVED",
                4,
            ),
            (
                "David Chen",
                "david@byteworks.org",
                "Co-Founder, ByteWorks",
                5,
                "From our first discovery call to deployment, Bright Studio was a true partner. We couldn't be happier with our product launch.",
                "APPROVED",
                3,
            ),
            (
                "Sarah Jenkins",
                "sarah@jenkinslegal.com",
                "Managing Partner",
                4,
                "Very professional team. They translated our traditional services into a modern, accessible digital brand that our clients love.",
                "APPROVED",
                2,
            ),
            (
                "Liam O'Connor",
                "liam@peakcommerce.ie",
                "E-commerce Director",
                5,
                "Our checkout drop-off decreased significantly following their UI optimization. Worth every penny.",
                "APPROVED",
                1,
            ),
            # Pending reviews for testing moderation
            (
                "Rohan Joshi",
                "rohan@alphatech.in",
                "CTO, AlphaTech",
                5,
                "Just completed our quarterly review. The team exceeded all performance benchmarks. Excited for the next phase!",
                "PENDING",
                0,
            ),
            (
                "Kavita Iyer",
                "kavita@solardrive.com",
                "Operations Lead",
                5,
                "Prompt, reliable, and thoughtful work. The team went above and beyond during our launch week.",
                "PENDING",
                0,
            ),
            (
                "Vikram Malhotra",
                "vikram@strideventures.com",
                "Principal",
                4,
                "Great strategic vision and execution across the board.",
                "PENDING",
                0,
            ),
            # Rejected review for testing moderation
            (
                "Spam Advertiser",
                "spam@promo-links.net",
                "Affiliate",
                1,
                "Check out cheap promotional deals at discount-links.example.com",
                "REJECTED",
                5,
            ),
        ]

        now = utc_now()
        for name, email, role, rating, content, status, days_ago in testimonials_data:
            submitted_time = now - timedelta(days=days_ago, hours=days_ago % 5)
            reviewed_time = submitted_time + timedelta(hours=2) if status != "PENDING" else None
            t = Testimonial(
                id=uuid.uuid4(),
                organization_id=org_id,
                collection_page_id=col_page_id,
                customer_name=name,
                customer_email=email,
                customer_role=role,
                rating=rating,
                content=content,
                status=status,
                publish_consent=True,
                consent_version="v1",
                consent_at=submitted_time,
                submitted_at=submitted_time,
                reviewed_at=reviewed_time,
                reviewed_by=user_id if status != "PENDING" else None,
            )
            db.add(t)

        print("🎨 Creating Wall of Love and Carousel widgets...")
        wall_widget = Widget(
            id=uuid.uuid4(),
            organization_id=org_id,
            public_id="wdg_demo_wall",
            name="Homepage Wall of Love",
            type="WALL",
            settings={
                "theme": "light",
                "accent_color": "#2563EB",
                "show_rating": True,
                "show_role": True,
                "show_date": True,
                "card_shadow": True,
                "border_radius": "md",
                "columns": 3,
            },
            is_active=True,
        )
        db.add(wall_widget)

        carousel_widget = Widget(
            id=uuid.uuid4(),
            organization_id=org_id,
            public_id="wdg_demo_carousel",
            name="Feature Page Carousel",
            type="CAROUSEL",
            settings={
                "theme": "light",
                "accent_color": "#2563EB",
                "show_rating": True,
                "show_role": True,
                "show_date": True,
            },
            is_active=True,
        )
        db.add(carousel_widget)

        print("📊 Generating 14-day analytics activity...")
        today = date.today()
        daily_metrics = [
            (13, 1, 24),
            (12, 1, 38),
            (11, 0, 19),
            (10, 1, 45),
            (9, 0, 29),
            (8, 1, 52),
            (7, 0, 31),
            (6, 1, 60),
            (5, 1, 44),
            (4, 1, 72),
            (3, 1, 85),
            (2, 1, 94),
            (1, 1, 110),
            (0, 3, 128),
        ]
        for days_ago, submissions, views in daily_metrics:
            stat_day = today - timedelta(days=days_ago)
            s = DailyStat(
                id=uuid.uuid4(),
                organization_id=org_id,
                day=stat_day,
                submissions_count=submissions,
                widget_views_count=views,
            )
            db.add(s)

        await db.commit()
        print("\n✅ Seed completed successfully!")
        print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        print("🔗 Demo Credentials & URLs:")
        print("   Email: demo@brightstudio.design (Log in via /login)")
        print("   Public Collection Link: http://localhost:3000/r/bright-studio")
        print("   Public Wall Widget: http://localhost:3000/embed/wdg_demo_wall")
        print("   Public Carousel Widget: http://localhost:3000/embed/wdg_demo_carousel")
        print("   Client Simulation Site: http://localhost:3000/demo")
        print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n")


if __name__ == "__main__":
    asyncio.run(seed())
