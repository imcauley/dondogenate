import argparse
import sys
import time
import os

bite = [
"ΘΘΘΘΘΘΘΘΘΘΘΘ■■■■■■■■ΘΘΘΘΘΘΘΘΘΘΘΘΘΘΘ",
"ΘΘΘΘΘ■■■■ΘΘΘ■      ■■ΘΘΘΘΘΘΘΘΘΘΘΘΘΘ",
"ΘΘΘ■■    ■Θ■         ■ΘΘΘΘΘ■ΘΘΘΘΘΘΘ",
"Θ■■       ■■         ■■■■■■ ■ΘΘΘΘΘΘ",
"■                    ■        ■ΘΘΘΘ",
"                              ■ΘΘΘΘ",
"                              ■ΘΘΘΘ",
"                             ■Θ■■■Θ",
"                            ■■    ■",
"                                  ■",
"                                  ■",
"                                  ■",
"                                  ■",
"                                 ■Θ",
"                              ■■■ΘΘ"
]

dog1 = [
"            __",
"(\\,--------'()'--o",
" (_    ___    /~\"",
"  (_(_)  (_)_)"
]

dog2 = [
    "            __",
    "/),--------'()'--o",
    " (_    ___    /~\"",
    "  (_)_)  (_(_)"
]

def write_bites(num):
    with open("/tmp/dog", "w") as f:
        f.write(str(num))

def should_show_bite(file_lines) -> bool:
    with open ("/tmp/dog") as f:
        l = f.readline()
        if l == '':
            num_opens = 0
        else:
            num_opens = int(l)

    write_bites(num_opens + 1)
    return num_opens >= 2

def add_bite_to_line(line, line_num):
    bite_line = bite[line_num]
    bitten_line = ""
    
    if len(line) < len(bite_line):
        bitten_line = bite_line.replace('Θ', ' ')
    else:
        for index, char in enumerate(line):
            if index >= len(bite_line):
                bitten_line += char
            else:
                bite_char = bite_line[index]
                
                if bite_char == "Θ":
                    bitten_line += char
                else:
                    bitten_line += bite_char

    if bitten_line[-1] != "\n":
        bitten_line += "\n"

    return bitten_line

def show_file(file_name):
    line_count = 0
    with open(file_name) as f:
        line_count = sum(1 for _ in f)

    with open(file_name) as f:
        show_bite = should_show_bite(line_count)

        current_line = 0
        for line in f:
            if show_bite:
                if line_count - current_line <= 14:
                    bite_line_num = 14 - (line_count - current_line)
                    print(add_bite_to_line(line, bite_line_num), end='')
                else:
                    print(line, end='')
            else:
                print(line, end='')
            current_line += 1

def walk_dog():
    write_bites(0)
    width = 80
    delay = 0.2
    for pos in range(width):
        # Clear screen (cross-platform)
        os.system('cls' if os.name == 'nt' else 'clear')

        if pos % 2 == 0:
            dog = dog1
        else:
            dog = dog2
        # Print each line with leading spaces
        for line in dog:
            print(' ' * pos + line)

        time.sleep(delay)

    os.system('cls' if os.name == 'nt' else 'clear')

def main() -> None:
    parser = argparse.ArgumentParser("dog")
    parser.add_argument("filename", type=str, nargs="?")
    parser.add_argument("-w", "--walk", action='store_true')

    args = parser.parse_args()

    if args.walk:
        walk_dog()
    else:
        show_file(args.filename)

