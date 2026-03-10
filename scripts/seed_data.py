from app.database import SessionLocal
from app.models import MainClass, Subcategory, Theme, ThemeVariant, ThemeImage


def main():
    db = SessionLocal()

    try:
        # 1. 建立大分類
        main_class = MainClass(
            code="CPPMT",
            name="Common and Popular Player Made Theme"
        )
        db.add(main_class)
        db.flush()

        # 2. 建立小分類
        subcategory = Subcategory(
            main_class_id=main_class.id,
            name="Classic Themes",
            sort_order=1
        )
        db.add(subcategory)
        db.flush()

        # 3. 建立主題
        theme = Theme(
            subcategory_id=subcategory.id,
            name="Highlighter",
            abbreviation=None,
            element="Non-Specific",
            creator="Unknown",
            notes="N/A",
            is_placeholder=0
        )
        db.add(theme)
        db.flush()

        # 4. 建立三個欄位的顏色 / 材質
        db.add_all([
            ThemeVariant(theme_id=theme.id, slot=1, color="Pitch", material="N/S"),
            ThemeVariant(theme_id=theme.id, slot=2, color="Pitch", material="N/S"),
            ThemeVariant(theme_id=theme.id, slot=3, color="N/S", material="Neon"),
        ])

        # 5. 如果你之後有主題卡圖 / 龍身圖，可以先加
        # 沒有圖片的話這段先註解掉也可以
        db.add_all([
            ThemeImage(
                theme_id=theme.id,
                image_type="theme_card",
                image_path="images/theme_cards/highlighter.png",
                title="Highlighter Theme Card",
                description="Theme reference card",
                sort_order=1
            ),
            ThemeImage(
                theme_id=theme.id,
                image_type="dragon_preview",
                image_path="images/dragon_previews/highlighter_1.png",
                title="Highlighter on Dragon",
                description="Preview on dragon body",
                sort_order=1
            ),
        ])

        db.commit()
        print("Seed data inserted successfully.")

    except Exception as e:
        db.rollback()
        print("Seed failed:", e)

    finally:
        db.close()


if __name__ == "__main__":
    main()
