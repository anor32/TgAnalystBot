from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, String
from datetime import datetime


class Base(DeclarativeBase):
    pass


class Video(Base):
    __tablename__ = 'videos'

    id: Mapped[str] = mapped_column (String(36), primary_key=True)
    creator_id: Mapped[str] = mapped_column(String(36))
    video_created_at: Mapped[datetime]
    views_count: Mapped[int]
    likes_count: Mapped[int]
    comments_count: Mapped[int]
    reports_count: Mapped[int]
    created_at: Mapped[datetime]
    updated_at: Mapped[datetime]

    snapshots: Mapped[list['VideoSnapshot']] = relationship('VideoSnapshot', back_populates='video',uselist=True)

class VideoSnapshot(Base):
    __tablename__ = 'video_snapshots'

    id: Mapped[str] = mapped_column(String(36),primary_key=True)
    video_id: Mapped[int] = mapped_column(String(36),ForeignKey('videos.id'))
    views_count: Mapped[int]
    likes_count: Mapped[int]
    comments_count: Mapped[int]
    reports_count: Mapped[int]
    delta_views_count: Mapped[int]
    delta_likes_count: Mapped[int]
    delta_comments_count: Mapped[int]
    delta_reports_count: Mapped[int]
    created_at: Mapped[datetime]
    updated_at: Mapped[datetime]

    video: Mapped['Video'] = relationship('Video', back_populates='snapshots')