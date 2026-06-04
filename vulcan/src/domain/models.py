"""
Database Models for VULCAN Enterprise.
Using SQLAlchemy ORM.
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Float
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class Campaign(Base):
    __tablename__ = 'campaigns'
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String, nullable=True)
    status = Column(String, default="pending")  # pending, running, completed, failed
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    targets = relationship("Target", back_populates="campaign", cascade="all, delete-orphan")
    reports = relationship("Report", back_populates="campaign")

class Target(Base):
    __tablename__ = 'targets'
    
    id = Column(Integer, primary_key=True, index=True)
    campaign_id = Column(Integer, ForeignKey('campaigns.id'))
    host = Column(String)
    port = Column(Integer)
    service = Column(String)  # ssh, ftp, http, hash
    username = Column(String, nullable=True)
    hash_value = Column(String, nullable=True)  # Se for alvo de hash cracking
    created_at = Column(DateTime, default=datetime.utcnow)
    
    campaign = relationship("Campaign", back_populates="targets")
    findings = relationship("Finding", back_populates="target")

class Finding(Base):
    __tablename__ = 'findings'
    
    id = Column(Integer, primary_key=True, index=True)
    target_id = Column(Integer, ForeignKey('targets.id'))
    password_found = Column(String)
    time_taken_seconds = Column(Float)
    attempts_made = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    target = relationship("Target", back_populates="findings")

class Report(Base):
    __tablename__ = 'reports'
    
    id = Column(Integer, primary_key=True, index=True)
    campaign_id = Column(Integer, ForeignKey('campaigns.id'))
    report_type = Column(String) # json, pdf, html
    file_path = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    campaign = relationship("Campaign", back_populates="reports")
