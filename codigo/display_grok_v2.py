import neopixel
import machine
import time

# Initialize NeoPixel matrix (7x5) on pin 13
np = neopixel.NeoPixel(machine.Pin(13), 35)

# Define 5x5 font for letters and numbers
font = {
    '0': [
        0b11111,
        0b10001,
        0b10001,
        0b10001,
        0b11111
    ],
    '1': [
        0b00100,
        0b01100,
        0b00100,
        0b00100,
        0b11111
    ],
    '2': [
        0b11111,
        0b00001,
        0b11111,
        0b10000,
        0b11111
    ],
    '3': [
        0b11111,
        0b00001,
        0b11111,
        0b00001,
        0b11111
    ],
    '4': [
        0b10001,
        0b10001,
        0b11111,
        0b00001,
        0b00001
    ],
    '5': [
        0b11111,
        0b10000,
        0b11111,
        0b00001,
        0b11111
    ],
    '6': [
        0b11111,
        0b10000,
        0b11111,
        0b10001,
        0b11111
    ],
    '7': [
        0b11111,
        0b00001,
        0b00001,
        0b00001,
        0b00001
    ],
    '8': [
        0b11111,
        0b10001,
        0b11111,
        0b10001,
        0b11111
    ],
    '9': [
        0b11111,
        0b10001,
        0b11111,
        0b00001,
        0b11111
    ],
    'A': [
        0b11111,
        0b10001,
        0b11111,
        0b10001,
        0b10001
    ],
    'B': [
        0b11110,
        0b10001,
        0b11110,
        0b10001,
        0b11110
    ],
    'C': [
        0b11111,
        0b10000,
        0b10000,
        0b10000,
        0b11111
    ],
    'D': [
        0b11110,
        0b10001,
        0b10001,
        0b10001,
        0b11110
    ],
    'E': [
        0b11111,
        0b10000,
        0b11111,
        0b10000,
        0b11111
    ],
    'F': [
        0b11111,
        0b10000,
        0b11111,
        0b10000,
        0b10000
    ],
    'G': [
        0b11111,
        0b10000,
        0b10011,
        0b10001,
        0b11111
    ],
    'H': [
        0b10001,
        0b10001,
        0b11111,
        0b10001,
        0b10001
    ],
    'I': [
        0b11111,
        0b00100,
        0b00100,
        0b00100,
        0b11111
    ],
    'J': [
        0b00001,
        0b00001,
        0b00001,
        0b10001,
        0b11111
    ],
    'K': [
        0b10001,
        0b10010,
        0b11100,
        0b10010,
        0b10001
    ],
    'L': [
        0b10000,
        0b10000,
        0b10000,
        0b10000,
        0b11111
    ],
    'M': [
        0b10001,
        0b11011,
        0b10101,
        0b10001,
        0b10001
    ],
    'N': [
        0b10001,
        0b11001,
        0b10101,
        0b10011,
        0b10001
    ],
    'O': [
        0b11111,
        0b10001,
        0b10001,
        0b10001,
        0b11111
    ],
    'P': [
        0b11111,
        0b10001,
        0b11111,
        0b10000,
        0b10000
    ],
    'Q': [
        0b11111,
        0b10001,
        0b10001,
        0b11111,
        0b00001
    ],
    'R': [
        0b11111,
        0b10001,
        0b11111,
        0b10010,
        0b10001
    ],
    'S': [
        0b11111,
        0b10000,
        0b11111,
        0b00001,
        0b11111
    ],
    'T': [
        0b11111,
        0b00100,
        0b00100,
        0b00100,
        0b00100
    ],
    'U': [
        0b10001,
        0b10001,
        0b10001,
        0b10001,
        0b11111
    ],
    'V': [
        0b10001,
        0b10001,
        0b10001,
        0b01010,
        0b00100
    ],
    'W': [
        0b10001,
        0b10001,
        0b10101,
        0b11011,
        0b10001
    ],
    'X': [
        0b10001,
        0b01010,
        0b00100,
        0b01010,
        0b10001
    ],
    'Y': [
        0b10001,
        0b01010,
        0b00100,
        0b00100,
        0b00100
    ],
    'Z': [
        0b11111,
        0b00010,
        0b00100,
        0b01000,
        0b11111
    ],
    ' ': [
        0b00000,
        0b00000,
        0b00000,
        0b00000,
        0b00000
    ]
}

# Convert x,y coordinates to NeoPixel index (zigzag wiring)
def xy_to_index(x, y):
    if y % 2 == 0:
        return y * 7 + x
    else:
        return y * 7 + (6 - x)

# Clear the display
def clear_display():
    for i in range(35):
        np[i] = (0, 0, 0)
    np.write()

# Display a single character at specified x position
def display_char(char, x_pos, color=(255, 255, 255)):
    if char.upper() not in font or x_pos < 0 or x_pos > 2:
        return
    
    char_data = font[char.upper()]
    for y in range(5):  # 5 rows
        row = char_data[y]
        for x in range(5):  # 5 columns
            if row & (1 << (4 - x)):  # Check each bit
                idx = xy_to_index(x_pos + x, y)
                if 0 <= idx < 35:  # Ensure index is within bounds
                    np[idx] = color

# Display a string character by character
def display_string_sequential(text, delay=0.5, color=(255, 255, 255)):
    for char in text:
        clear_display()
        display_char(char, 1, color)  # Center character (x=1 to fit 5x5)
        np.write()
        time.sleep(delay)

# Display a string with scrolling
def display_string_scroll(text, delay=0.2, color=(55, 55, 55)):
    # Create a buffer for the entire text
    buffer_width = len(text) * 6 - 1  # 5 pixels per char + 1 pixel gap
    buffer = [[0] * buffer_width for _ in range(5)]
    
    # Fill buffer with character data
    for i, char in enumerate(text):
        if char.upper() in font:
            char_data = font[char.upper()]
            for y in range(5):
                for x in range(5):
                    if char_data[y] & (1 << (4 - x)):
                        buffer[y][i * 6 + x] = 1
    
    # Scroll the buffer across the display
    for offset in range(buffer_width - 6 + 1):
        clear_display()
        for y in range(5):
            for x in range(7):
                if offset + x < buffer_width and buffer[y][offset + x]:
                    idx = xy_to_index(x, y)
                    np[idx] = color
        np.write()
        time.sleep(delay)

# Example usage
def main():
    brillo = 20
    # Sequential display example
    display_string_sequential("HELLO", 0.5, (brillo, 0, 0))  # Red, 0.5s per char
    
    # Scrolling display example
    display_string_scroll("HELLO WORLD", 0.2, (0, brillo, 0))  # Green, 0.2s per step
    
    # Sequential display example
    display_string_sequential("12345", 0.5, (0, 0, brillo))  # Blue, 0.5s per char

if __name__ == "__main__":
    main()