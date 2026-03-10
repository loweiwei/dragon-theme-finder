from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class MainClass(Base):
    __tablename__ = "main_classes"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String, unique=True, nullable=False)
    name = Column(String, nullable=False)

    subcategories = relationship("Subcategory", back_populates="main_class", cascade="all, delete-orphan")


class Subcategory(Base):
    __tablename__ = "subcategories"

    id = Column(Integer, primary_key=True, index=True)
    main_class_id = Column(Integer, ForeignKey("main_classes.id"), nullable=False)
    name = Column(String, nullable=False)
    sort_order = Column(Integer, default=0)

    main_class = relationship("MainClass", back_populates="subcategories")
    themes = relationship("Theme", back_populates="subcategory", cascade="all, delete-orphan")


class Theme(Base):
    __tablename__ = "themes"

    id = Column(Integer, primary_key=True, index=True)
    subcategory_id = Column(Integer, ForeignKey("subcategories.id"), nullable=False)
    name = Column(String, nullable=False, index=True)
    abbreviation = Column(String, nullable=True)
    element = Column(String, nullable=True)
    creator = Column(String, nullable=True)
    notes = Column(Text, nullable=True)
    is_placeholder = Column(Integer, default=0)

    subcategory = relationship("Subcategory", back_populates="themes")
    variants = relationship("ThemeVariant", back_populates="theme", cascade="all, delete-orphan")
    images = relationship("ThemeImage", back_populates="theme", cascade="all, delete-orphan")


class ThemeVariant(Base):
    __tablename__ = "theme_variants"

    id = Column(Integer, primary_key=True, index=True)
    theme_id = Column(Integer, ForeignKey("themes.id"), nullable=False)
    slot = Column(Integer, nullable=False)
    color = Column(String, nullable=True, index=True)
    material = Column(String, nullable=True)

    theme = relationship("Theme", back_populates="variants")


class ThemeImage(Base):
    __tablename__ = "theme_images"

    id = Column(Integer, primary_key=True, index=True)
    theme_id = Column(Integer, ForeignKey("themes.id"), nullable=False)
    image_type = Column(String, nullable=False)   # theme_card / dragon_preview
    image_path = Column(String, nullable=False)
    title = Column(String, nullable=True)
    description = Column(Text, nullable=True)
    sort_order = Column(Integer, default=0)

    theme = relationship("Theme", back_populates="images")
