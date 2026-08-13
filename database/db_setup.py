# database/db_setup.py

import os
import random
from datetime import datetime, timedelta
from faker import Faker
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, ForeignKey, Enum
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

# 1. DATABASE CONNECTION
# Replace with your actual MySQL credentials: "mysql+pymysql://user:password@localhost/dbname"
DB_URL = os.getenv("DATABASE_URL", "mysql+pymysql://root:password@localhost/b2b_analytics")
engine = create_engine(DB_URL, echo=False)
Base = declarative_base()
Session = sessionmaker(bind=engine)


# 2. ORM SCHEMA DEFINITIONS
class Campaign(Base):
    __tablename__ = 'campaigns'
    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    type = Column(String(50), nullable=False)  # e.g., Cold Outreach, Follow-up, Nurture
    start_date = Column(DateTime, nullable=False)

    logs = relationship("EmailLog", back_populates="campaign")
    conversions = relationship("Conversion", back_populates="campaign")


class Lead(Base):
    __tablename__ = 'leads'
    id = Column(Integer, primary_key=True)
    first_name = Column(String(100))
    last_name = Column(String(100))
    email = Column(String(255), unique=True, nullable=False)
    company = Column(String(255))
    industry = Column(String(100))

    logs = relationship("EmailLog", back_populates="lead")
    conversions = relationship("Conversion", back_populates="lead")


class EmailLog(Base):
    __tablename__ = 'email_logs'
    id = Column(Integer, primary_key=True)
    campaign_id = Column(Integer, ForeignKey('campaigns.id'), nullable=False)
    lead_id = Column(Integer, ForeignKey('leads.id'), nullable=False)
    action = Column(Enum('sent', 'opened', 'clicked', 'replied', 'bounced', name='action_types'), nullable=False)
    timestamp = Column(DateTime, nullable=False)

    campaign = relationship("Campaign", back_populates="logs")
    lead = relationship("Lead", back_populates="logs")


class Conversion(Base):
    __tablename__ = 'conversions'
    id = Column(Integer, primary_key=True)
    lead_id = Column(Integer, ForeignKey('leads.id'), nullable=False)
    campaign_id = Column(Integer, ForeignKey('campaigns.id'), nullable=False)
    amount = Column(Float, nullable=False)
    conversion_date = Column(DateTime, nullable=False)

    lead = relationship("Lead", back_populates="conversions")
    campaign = relationship("Campaign", back_populates="conversions")


# 3. MOCK DATA GENERATION PIPELINE
def generate_mock_data():
    session = Session()
    fake = Faker()
    Faker.seed(42)
    random.seed(42)

    print("[+] Dropping existing tables and recreating schema...")
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    # Config parameters for dataset volume
    NUM_CAMPAIGNS = 5
    NUM_LEADS = 3000
    START_DATE = datetime.now() - timedelta(days=180)  # Last 6 months

    print(f"[+] Generating {NUM_CAMPAIGNS} Campaigns...")
    campaign_types = ['Cold Outreach', 'Warm Follow-up', 'Product Launch', 'Webinar Invite', 'Enterprise Nurture']
    campaigns = []
    for i in range(NUM_CAMPAIGNS):
        camp = Campaign(
            name=f"{fake.bs().title()} Campaign",
            type=campaign_types[i],
            start_date=START_DATE + timedelta(days=random.randint(0, 30))
        )
        session.add(camp)
        campaigns.append(camp)
    session.commit()

    print(f"[+] Generating {NUM_LEADS} B2B Leads...")
    industries = ['SaaS', 'Healthcare', 'Fintech', 'E-commerce', 'Manufacturing', 'Marketing']
    leads = []
    for _ in range(NUM_LEADS):
        lead = Lead(
            first_name=fake.first_name(),
            last_name=fake.last_name(),
            email=fake.unique.company_email(),
            company=fake.company(),
            industry=random.choice(industries)
        )
        session.add(lead)
        leads.append(lead)
    session.commit()

    print("[+] Generating logical Email Logs and Conversions (This may take a moment)...")
    # Funnel logic parameters
    BOUNCE_RATE = 0.05
    OPEN_RATE = 0.45
    CLICK_RATE = 0.30  # of opened
    REPLY_RATE = 0.20  # of clicked
    CONVERSION_RATE = 0.50  # of replied

    log_count = 0
    conversion_count = 0

    # Simulate sending emails to leads
    for lead in leads:
        # Assign lead to 1-3 random campaigns
        assigned_campaigns = random.sample(campaigns, random.randint(1, 3))

        for camp in assigned_campaigns:
            # 1. Sent
            sent_time = camp.start_date + timedelta(days=random.randint(1, 150), hours=random.randint(8, 16))
            session.add(EmailLog(campaign_id=camp.id, lead_id=lead.id, action='sent', timestamp=sent_time))
            log_count += 1

            # 2. Bounced?
            if random.random() < BOUNCE_RATE:
                bounce_time = sent_time + timedelta(minutes=random.randint(1, 10))
                session.add(EmailLog(campaign_id=camp.id, lead_id=lead.id, action='bounced', timestamp=bounce_time))
                log_count += 1
                continue  # Funnel ends here for bounced emails

            # 3. Opened?
            if random.random() < OPEN_RATE:
                open_time = sent_time + timedelta(hours=random.randint(1, 48), minutes=random.randint(1, 59))
                session.add(EmailLog(campaign_id=camp.id, lead_id=lead.id, action='opened', timestamp=open_time))
                log_count += 1

                # 4. Clicked?
                if random.random() < CLICK_RATE:
                    click_time = open_time + timedelta(minutes=random.randint(1, 15))
                    session.add(EmailLog(campaign_id=camp.id, lead_id=lead.id, action='clicked', timestamp=click_time))
                    log_count += 1

                    # 5. Replied?
                    if random.random() < REPLY_RATE:
                        reply_time = click_time + timedelta(hours=random.randint(1, 72))
                        session.add(
                            EmailLog(campaign_id=camp.id, lead_id=lead.id, action='replied', timestamp=reply_time))
                        log_count += 1

                        # 6. Converted?
                        if random.random() < CONVERSION_RATE:
                            conv_time = reply_time + timedelta(days=random.randint(1, 14))
                            amount = round(random.uniform(500.0, 5000.0), 2)
                            session.add(Conversion(lead_id=lead.id, campaign_id=camp.id, amount=amount,
                                                   conversion_date=conv_time))
                            conversion_count += 1

    session.commit()
    print("=" * 50)
    print("DATABASE GENERATION COMPLETE")
    print(f"Total Email Logs Generated: {log_count}")
    print(f"Total Conversions Generated: {conversion_count}")
    print("=" * 50)


if __name__ == "__main__":
    generate_mock_data()