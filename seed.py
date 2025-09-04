from wellness import create_app, db
from wellness.models import WellnessProgram, Challenge
from datetime import datetime, timezone

app = create_app()

with app.app_context():
    # Dummy wellness programs
    programs = [
        WellnessProgram(
            pname="Hackathon 2025",
            pstart=datetime(2025, 9, 10, 10, 0, tzinfo=timezone.utc),
            pend=datetime(2025, 9, 10, 18, 0, tzinfo=timezone.utc),
            pvenue="Auditorium Hall",
            porganizer="Tech Club",
            pdesc="A fun coding hackathon for students.",
            pcontact="9876543210",
            pcategory="Coding"
        ),
        WellnessProgram(
            pname="Cultural Fest",
            pstart=datetime(2025, 9, 20, 9, 0, tzinfo=timezone.utc),
            pend=datetime(2025, 9, 20, 20, 0, tzinfo=timezone.utc),
            pvenue="Open Ground",
            porganizer="Cultural Committee",
            pdesc="Annual cultural festival with dance, drama, and music.",
            pcontact="9123456780",
            pcategory="Cultural"
        )
    ]

    # Dummy challenges
    challenges = [
        Challenge(
            chname="30-Day Coding Challenge",
            chstart=datetime(2025, 9, 1, 0, 0, tzinfo=timezone.utc),
            chend=datetime(2025, 9, 30, 23, 59, tzinfo=timezone.utc),
            chvenue="Online Platform",
            chorganizer="Coding Club",
            chdesc="Solve one coding problem every day for 30 days.",
            chcontact="1234567890",
            chcategory="Coding",
            chpoints=100
        ),
        Challenge(
            chname="Fitness Challenge",
            chstart=datetime(2025, 9, 5, 6, 0, tzinfo=timezone.utc),
            chend=datetime(2025, 9, 25, 22, 0, tzinfo=timezone.utc),
            chvenue="Campus Gym",
            chorganizer="Sports Committee",
            chdesc="Complete daily fitness tasks to build healthy habits.",
            chcontact="9876543210",
            chcategory="Wellness",
            chpoints=50
        )
    ]

    db.session.add_all(programs + challenges)
    db.session.commit()

    print("✅ Dummy programs and challenges inserted successfully!")
