#!/usr/bin/env python3
# Stack Overflow Answer Translator
# Because "just implement a monadic functor" isn't helpful

import re
import sys

def translate_tech_jargon(text):
    """Translates programmer-speak into human words. Mostly."""
    jargon_map = {
        r'\bmonad\b': 'magic box that does stuff',
        r'\bpolymorphism\b': 'thing that can be many things',
        r'\brecursive\b': 'thing that calls itself until it breaks',
        r'\basynchronous\b': 'does stuff later, maybe',
        r'\boptimize\b': 'make faster (probably)',
        r'\bjust use\b': 'copy this code without understanding',
        r'\btrivial\b': 'I spent 3 days on this',
        r'\bsimply\b': 'here be dragons',
        r'\bobviously\b': 'I forgot how I learned this',
        r'\belegant solution\b': 'unreadable one-liner'
    }
    
    for pattern, replacement in jargon_map.items():
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
    return text

def extract_steps(text):
    """Finds numbered steps because experts love counting."""
    steps = re.findall(r'\d+\.\s*([^\n]+)', text)
    if not steps:
        # No steps? Let's pretend we found some
        return ["1. Copy code from answer", 
                "2. Paste into your project", 
                "3. Pray it works"]
    return [f"{i+1}. {step}" for i, step in enumerate(steps)]

def main():
    """Main function that does the thing."""
    if len(sys.argv) > 1:
        # Read from file if provided
        with open(sys.argv[1], 'r') as f:
            answer = f.read()
    else:
        # Or just use a sample answer (because defaults are nice)
        answer = """Simply implement a monadic functor to handle the asynchronous 
        recursive polymorphism. It's trivial - just optimize the obvious solution."""
        print("No input provided. Using sample answer:\n")
    
    print("=== ORIGINAL ANSWER ===")
    print(answer)
    print("\n=== TRANSLATION ===")
    print(translate_tech_jargon(answer))
    print("\n=== PRACTICAL STEPS ===")
    for step in extract_steps(answer):
        print(f"  {step}")
    print("\nGood luck! (You'll need it)")

if __name__ == "__main__":
    main()