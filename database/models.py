from sqlalchemy import BigInteger, String, ForeignKey, DateTime, Date
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker
from datetime import datetime, date
from typing import Optional
import os


# url = 'postgresql+psycopg2://neondb_owner:npg_8e7UwjHYWzRa@ep-summer-queen-adz2anyx-pooler.c-2.us-east-1.aws.neon.tech/neondb?sslmode=verify-ca&sslrootcert=isrgrootx1.pem'


# try:
#     import streamlit as st
#     if "connections" in st.secrets and "postgres" in st.secrets["connections"]:
#         url = st.secrets["connections"]["postgres"]["url"]
#     else:
#         raise Exception("No secrets in Streamlit, fallback to env")
# except Exception:
#     # Если код работает вне Streamlit (например, в GitHub Actions)
#     url = os.getenv("DATABASE_URL")

try:
    import streamlit as st
    if "connections" in st.secrets and "postgres" in st.secrets["connections"]:
        url = st.secrets["connections"]["postgres"]["url"]
        print("✅ Database URL from Streamlit secrets")
    else:
        raise Exception("No postgres in Streamlit secrets")
except Exception:
    url = os.getenv("DATABASE_URL")
    if not url:
        raise ValueError("❌ DATABASE_URL environment variable is not set!")
    print("✅ Database URL from environment variable")

if url.startswith(("postgresql://", "postgres://")):
    # Заменяем на явный psycopg2
    url = url.replace("postgres://", "postgresql+psycopg2://", 1)
    url = url.replace("postgresql://", "postgresql+psycopg2://", 1)


engine = create_engine(url, pool_pre_ping=True)


async_session = sessionmaker(engine)



# Создание таблиц
class Base(DeclarativeBase):
    pass


class History(Base):
    __tablename__ = 'history'

    id: Mapped[int] = mapped_column(primary_key=True)
    time: Mapped[datetime] = mapped_column(DateTime)
    song_id: Mapped[int] = mapped_column(ForeignKey('songs.song_id'))

    
class Song(Base):
    __tablename__ = 'songs'

    song_id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(50))
    duration: Mapped[int] = mapped_column()
    logo: Mapped[str] = mapped_column(String(50))
    release_date: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    popularity: Mapped[int] = mapped_column()
    spotify_id: Mapped[str] = mapped_column(String(50))
    acousticness: Mapped[Optional[float]] = mapped_column(nullable=True)
    danceability: Mapped[Optional[float]] = mapped_column(nullable=True)
    energy: Mapped[Optional[float]] = mapped_column(nullable=True)
    instrumentalness: Mapped[Optional[float]] = mapped_column(nullable=True)
    key: Mapped[Optional[int]] = mapped_column(nullable=True)
    liveness: Mapped[Optional[float]] = mapped_column(nullable=True)
    loudness: Mapped[Optional[float]] = mapped_column(nullable=True)
    mode: Mapped[Optional[int]] = mapped_column(nullable=True)
    speechiness: Mapped[Optional[float]] = mapped_column(nullable=True)
    tempo: Mapped[Optional[float]] = mapped_column(nullable=True)
    valence: Mapped[Optional[float]] = mapped_column(nullable=True)
    is_info: Mapped[Optional[int]] = mapped_column(nullable=True)


class Artist(Base):
    __tablename__ = 'artists'

    artist_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[Optional[str]] = mapped_column(String(30), nullable=True)
    followers: Mapped[Optional[int]] = mapped_column(nullable=True)
    popularity: Mapped[Optional[int]] = mapped_column(nullable=True)
    photo: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    country: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    birthday: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    tags: Mapped[Optional[str]] = mapped_column(String(300), nullable=True)



class Genre(Base):
    __tablename__ = 'genres'

    genre_id: Mapped[int] = mapped_column(primary_key=True)
    genre_name: Mapped[str] = mapped_column(String(50))


class Song2Artist(Base):
    __tablename__ = 'songs2artists'

    song_id: Mapped[int] = mapped_column(ForeignKey('songs.song_id'), primary_key=True)
    artist_id: Mapped[int] = mapped_column(ForeignKey('artists.artist_id'), primary_key=True)
    

class Artist2Genre(Base):
    __tablename__ = 'artists2genres'

    genre_id: Mapped[int] = mapped_column(ForeignKey('genres.genre_id'), primary_key=True)
    artist_id: Mapped[int] = mapped_column(ForeignKey('artists.artist_id'), primary_key=True)



#Base.metadata.create_all(engine)