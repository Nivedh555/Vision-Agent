#!/usr/bin/env python3
"""Test what's available in vision_agents packages"""

print("=" * 60)
print("Testing vision_agents imports...")
print("=" * 60)

# Test getstream
try:
    from vision_agents.plugins import getstream
    print("\n✓ getstream available:")
    items = [x for x in dir(getstream) if not x.startswith('_')]
    for item in items:
        print(f"  - {item}")
except Exception as e:
    print(f"\n✗ getstream error: {e}")

# Test gemini
try:
    from vision_agents.plugins import gemini
    print("\n✓ gemini available:")
    items = [x for x in dir(gemini) if not x.startswith('_')]
    for item in items:
        print(f"  - {item}")
except Exception as e:
    print(f"\n✗ gemini error: {e}")

# Test deepgram
try:
    from vision_agents.plugins import deepgram
    print("\n✓ deepgram available:")
    items = [x for x in dir(deepgram) if not x.startswith('_')]
    for item in items:
        print(f"  - {item}")
except Exception as e:
    print(f"\n✗ deepgram error: {e}")

# Test elevenlabs
try:
    from vision_agents.plugins import elevenlabs
    print("\n✓ elevenlabs available:")
    items = [x for x in dir(elevenlabs) if not x.startswith('_')]
    for item in items:
        print(f"  - {item}")
except Exception as e:
    print(f"\n✗ elevenlabs error: {e}")
