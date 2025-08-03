# display in 7x5 leds by grok https://grok.com/share/bGVnYWN5_66939d15-eea4-4300-8f8b-9e86c8261767

import neopixel
import machine
import time

# Initialize NeoPixel matrix (7x5) on pin 13
np = neopixel.NeoPixel(machine.Pin(13), 35)

# Define 3x5 font for letters and numbers
font = {
    ' ':[0,0,0,0,0],
    '0': [
        0b111,
        0b101,
        0b101,
        0b101,
        0b111
    ],
    '1': [
        0b010,
        0b110,
        0b010,
        0b010,
        0b111
    ],
    '2': [
        0b111,
        0b001,
        0b111,
        0b100,
        0b111
    ],
    '3': [
        0b111,
        0b001,
        0b111,
        0b001,
        0b111
    ],
    '4': [
        0b101,
        0b101,
        0b111,
        0b001,
        0b001
    ],
    '5': [
        0b111,
        0b100,
        0b111,
        0b001,
        0b111
    ],
    '6': [
        0b111,
        0b100,
        0b111,
        0b101,
        0b111
    ],
    '7': [
        0b111,
        0b001,
        0b001,
        0b001,
        0b001
    ],
    '8': [
        0b111,
        0b101,
        0b111,
        0b101,
        0b111
    ],
    '9': [
        0b111,
        0b101,
        0b111,
        0b001,
        0b111
    ],
    'A': [
        0b111,
        0b101,
        0b111,
        0b101,
        0b101
    ],
    'B': [
        0b110,
        0b101,
        0b110,
        0b101,
        0b110
    ],
    'C': [
        0b111,
        0b100,
        0b100,
        0b100,
        0b111
    ],
    'D': [
        0b110,
        0b101,
        0b101,
        0b101,
        0b110
    ],
    'E': [
        0b111,
        0b100,
        0b111,
        0b100,
        0b111
    ],
    'F': [
        0b111,
        0b100,
        0b111,
        0b100,
        0b100
    ],
    'G': [
        0b111,
        0b100,
        0b101,
        0b101,
        0b111
    ],
    'H': [
        0b101,
        0b101,
        0b111,
        0b101,
        0b101
    ],
    'I': [
        0b111,
        0b010,
        0b010,
        0b010,
        0b111
    ],
    'J': [
        0b001,
        0b001,
        0b001,
        0b101,
        0b111
    ],
    'K': [
        0b101,
        0b101,
        0b110,
        0b101,
        0b101
    ],
    'L': [
        0b100,
        0b100,
        0b100,
        0b100,
        0b111
    ],
    'M': [
        0b101,
        0b111,
        0b101,
        0b101,
        0b101
    ],
    'N': [
        0b101,
        0b111,
        0b111,
        0b101,
        0b101
    ],
    'O': [
        0b111,
        0b101,
        0b101,
        0b101,
        0b111
    ],
    'P': [
        0b111,
        0b101,
        0b111,
        0b100,
        0b100
    ],
    'Q': [
        0b111,
        0b101,
        0b101,
        0b111,
        0b001
    ],
    'R': [
        0b111,
        0b101,
        0b110,
        0b101,
        0b101
    ],
    'S': [
        0b111,
        0b100,
        0b111,
        0b001,
        0b111
    ],
    'T': [
        0b111,
        0b010,
        0b010,
        0b010,
        0b010
    ],
    'U': [
        0b101,
        0b101,
        0b101,
        0b101,
        0b111
    ],
    'V': [
        0b101,
        0b101,
        0b101,
        0b101,
        0b010
    ],
    'W': [
        0b101,
        0b101,
        0b101,
        0b111,
        0b101
    ],
    'X': [
        0b101,
        0b101,
        0b010,
        0b101,
        0b101
    ],
    'Y': [
        0b101,
        0b101,
        0b010,
        0b010,
        0b010
    ],
    'Z': [
        0b111,
        0b001,
        0b010,
        0b100,
        0b111
    ]
}

# Convert x,y coordinates to NeoPixel index (assuming zigzag wiring)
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

# Display a character at specified x position (0 for left, 4 for right)
def display_char(char, x_pos, color=(255, 255, 255)):
    if char not in font or x_pos not in [0, 4]:
        return
    
    clear_display()
    char_data = font[char]
    
    for y in range(5):  # 5 rows
        row = char_data[y]
        for x in range(3):  # 3 columns
            if row & (1 << (2 - x)):  # Check each bit
                idx = xy_to_index(x_pos + x, y)
                np[idx] = color
    
    np.write()

# Example usage
def main():
    brillo = 50
    while True:
        for i in range(10):
            color = (brillo,brillo,brillo)
            display_char(' ',4,color)
            display_char(str(i),0,color)
            time.sleep(0.5)
        # Display 'A' on left side (x=0)
        display_char('A', 0, (brillo, 0, 0))  # Red
        time.sleep(1)
        
        # Display '1' on right side (x=4)
        display_char('1', 4, (0, brillo, 0))  # Green
        time.sleep(1)
        
        # Display 'Z' on left side (x=0)
        display_char('Z', 0, (0, 0, brillo))  # Blue
        time.sleep(1)
        
        # Display '5' on right side (x=4)
        display_char('5', 4, (brillo, brillo, 0))  # Yellow
        time.sleep(1)

if __name__ == "__main__":
    main()