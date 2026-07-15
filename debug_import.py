import importlib.util
import sys

# Load the module directly
spec = importlib.util.spec_from_file_location("word_generator", "app/generators/word_generator.py")
module = importlib.util.module_from_spec(spec)

print(f"Module spec: {spec}")
print(f"Module: {module}")

try:
    spec.loader.exec_module(module)
    print("✅ Module executed successfully")
    print(f"Module contents: {dir(module)}")
    print(f"WordGenerator in module: {'WordGenerator' in dir(module)}")
except Exception as e:
    print(f"❌ Error executing module:")
    import traceback
    traceback.print_exc()
