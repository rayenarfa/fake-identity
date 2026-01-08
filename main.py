#!/usr/bin/env python3
"""
Fake Identity Generator - CLI
A fully offline Python CLI application that generates realistic but completely fake identities.
"""

import argparse
import json
import sys
from generators.assembler import generate_identity, export_identity


def main():
    parser = argparse.ArgumentParser(
        prog="fake-identity-generator",
        description="Generate realistic fake identities offline",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py generate
  python main.py generate --seed 12345
  python main.py generate --output identity.txt
  python main.py generate --format json --output identity.json
  python main.py generate --format both --output identity
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Commands')
    
    generate_parser = subparsers.add_parser('generate', help='Generate a new identity')
    generate_parser.add_argument(
        '--seed', '-s',
        type=int,
        help='Optional seed for reproducible generation'
    )
    generate_parser.add_argument(
        '--format', '-f',
        choices=['text', 'json', 'both'],
        default='text',
        help='Output format (default: text)'
    )
    generate_parser.add_argument(
        '--output', '-o',
        type=str,
        help='Export to file (without extension, will add .txt/.json as needed)'
    )
    
    args = parser.parse_args()
    
    if args.command != 'generate':
        parser.print_help()
        sys.exit(1)
    
    # Generate identity
    identity = generate_identity(args.seed)
    
    # Handle output
    if args.format == 'json':
        json_output = json.dumps(identity, indent=2)
        if args.output:
            file_path = args.output if args.output.endswith('.json') else f"{args.output}.json"
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(json_output)
            print(f"Identity exported to {file_path}")
        else:
            print(json_output)
    
    elif args.format == 'text':
        text_output = export_identity(identity)
        if args.output:
            file_path = args.output if args.output.endswith('.txt') else f"{args.output}.txt"
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(text_output)
            print(f"Identity exported to {file_path}")
        else:
            print(text_output)
    
    elif args.format == 'both':
        text_output = export_identity(identity)
        json_output = json.dumps(identity, indent=2)
        
        if args.output:
            base_path = args.output.rstrip('.txt').rstrip('.json')
            txt_path = f"{base_path}.txt"
            json_path = f"{base_path}.json"
            
            with open(txt_path, 'w', encoding='utf-8') as f:
                f.write(text_output)
            with open(json_path, 'w', encoding='utf-8') as f:
                f.write(json_output)
            
            print(f"Identity exported to {txt_path} and {json_path}")
        else:
            print(text_output)
            print("\n--- JSON ---\n")
            print(json_output)


if __name__ == '__main__':
    main()



