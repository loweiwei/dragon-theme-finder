from app.database import SessionLocal
from app.models import Theme


def main():
    db = SessionLocal()

    themes = db.query(Theme).all()

    print("Themes in database:")
    for theme in themes:
        print(theme.id, theme.name, theme.element)

    db.close()


if __name__ == "__main__":
    main()
