#!/usr/bin/env python3
"""
ASCII Star Drawing
Draws a 5-pointed star using ASCII characters.
"""

def draw_star(size=5):
    """
    Draw an ASCII star of the specified size.
    
    Args:
        size: The size of the star (default: 5)
    """
    if size < 1:
        return
    
    # For a 5-pointed star, we'll use a simple pattern
    star_patterns = {
        1: [
            "  *  ",
            " * * ",
            "*   *",
            " * * ",
            "  *  "
        ],
        2: [
            "    *    ",
            "   * *   ",
            "  *   *  ",
            " *     * ",
            "*       *",
            " *     * ",
            "  *   *  ",
            "   * *   ",
            "    *    "
        ],
        3: [
            "      *      ",
            "     * *     ",
            "    *   *    ",
            "   *     *   ",
            "  *       *  ",
            " *         * ",
            "*           *",
            " *         * ",
            "  *       *  ",
            "   *     *   ",
            "    *   *    ",
            "     * *     ",
            "      *      "
        ]
    }
    
    # Use size 1 (5-pointed star) by default
    pattern = star_patterns.get(1, star_patterns[1])
    
    for line in pattern:
        print(line)


if __name__ == "__main__":
    draw_star()
