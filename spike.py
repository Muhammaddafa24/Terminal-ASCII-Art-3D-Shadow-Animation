import time, sys, itertools, os

ascii = [
"  ___    ____    _____    ____  ",
" / _ \\  |___ \\  |__  /   |___ \\ ",
"| | | |   __) |   / /      __) |",
"| | | |  |__ <   / /      |__ < ",
"| |_| |  ___) | / /__     ___) |",
" \\___/  |____/ /_____|   |____/ ",
"                                "
]

shadow_chars_1 = ['.', '-', '*', '•', ':']
shadow_chars_2 = ['`', '_', '~', '^']

main_colors = ['31', '32', '33', '34', '35', '36']
shadow_grad = ['31', '33', '32', '36', '34', '35']
outline_colors = ['90', '37']

cycle_shadow1 = itertools.cycle(shadow_chars_1)
cycle_shadow2 = itertools.cycle(shadow_chars_2)
cycle_main_color = itertools.cycle(main_colors)
cycle_grad = itertools.cycle(shadow_grad)
cycle_outline = itertools.cycle(outline_colors)

clear_cmd = 'cls' if os.name == 'nt' else 'clear'


def colorize(code, text):
    return f"\033[{code}m{text}\033[0m"


try:
    while True:

        sh1 = next(cycle_shadow1)
        sh2 = next(cycle_shadow2)

        # Animasi naik
        for space in range(1, 22):

            os.system(clear_cmd)

            main_col = next(cycle_main_color)
            outline_col = next(cycle_outline)

            indent = " " * space

            # Outline kiri dan kanan
            outline = colorize(outline_col, sh2 * (space + 10))

            print(outline)

            # Cetak ASCII 
            for line in ascii:
                print(indent + colorize(main_col, line))

            # Shadow layer 1
            grad1 = next(cycle_grad)
            print(" " + colorize(grad1, sh1 * (space + 5)))

            # Shadow layer 2
            grad2 = next(cycle_grad)
            print("  " + colorize(grad2, sh2 * (space + 8)))

            print(outline)

            time.sleep(0.06)

        # Animasi turun
        for space in range(21, 0, -1):

            os.system(clear_cmd)

            main_col = next(cycle_main_color)
            outline_col = next(cycle_outline)

            indent = " " * space

            outline = colorize(outline_col, sh2 * (space + 10))
            print(outline)

            for line in ascii:
                print(indent + colorize(main_col, line))

            grad1 = next(cycle_grad)
            print(" " + colorize(grad1, sh1 * (space + 5)))

            grad2 = next(cycle_grad)
            print("  " + colorize(grad2, sh2 * (space + 8)))

            print(outline)

            time.sleep(0.06)

except KeyboardInterrupt:
    print("\nProgram dihentikan.")
    sys.exit()
