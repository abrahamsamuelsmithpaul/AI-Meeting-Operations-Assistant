import traceback

try:
    from app.generators.word_generator import WordGenerator
    print("✅ Import successful!")
    print(f"WordGenerator class: {WordGenerator}")
except Exception as e:
    print("❌ Import failed!")
    print(f"Error: {e}")
    traceback.print_exc()
