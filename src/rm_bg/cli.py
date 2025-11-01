import argparse
from typing import Optional, Tuple
from .core import remove_background


def parse_bg_color(s: Optional[str]):
    if s is None:
        return None
    s = s.strip()
    if s.startswith('#'):
        s = s[1:]
    parts = s.split(',')
    if len(parts) == 3:
        return tuple(int(p) for p in parts)
    if len(s) == 6:
        return tuple(int(s[i:i+2], 16) for i in (0, 2, 4))
    raise argparse.ArgumentTypeError('bg-color must be #RRGGBB or r,g,b')


def main():
    parser = argparse.ArgumentParser(description='Remove background from an image')
    parser.add_argument('input', help='Input image path')
    parser.add_argument('-o', '--output', help='Output image path', required=True)
    parser.add_argument('--keep-format', action='store_true', help='Keep original format (requires --bg-color for non-PNG)')
    parser.add_argument('--bg-color', type=parse_bg_color, help='Background color when keeping format (hex #RRGGBB or r,g,b)')

    args = parser.parse_args()

    if args.keep_format and args.bg_color is None:
        parser.error('--keep-format requires --bg-color for non-PNG outputs')

    remove_background(args.input, args.output, keep_format=args.keep_format, bg_color=args.bg_color)


if __name__ == '__main__':
    main()
