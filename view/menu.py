import curses

def choose_class(stdscr):
    stdscr.clear()
    stdscr.addstr(5, 10, "Choose your class:", curses.A_BOLD)
    stdscr.addstr(7, 12, "1 - Knight (Tank, uses shields)")
    stdscr.addstr(8, 12, "2 - Ranger (Agile, uses ranged weapons)")
    stdscr.refresh()

    while True:
        key = stdscr.getch()
        if key == ord('1'):
            return "Knight"
        elif key == ord('2'):
            return "Ranger"

def get_player_name(stdscr):
    stdscr.clear()
    stdscr.addstr(5, 10, "Enter your name: ")
    stdscr.refresh()
    curses.echo()
    name = stdscr.getstr(6, 12, 20).decode("utf-8")
    curses.noecho()
    return name

def menu_screen(stdscr):
    stdscr.clear()
    height, width = stdscr.getmaxyx()
    title = "Into The Temple Of The Python"
    instruction = "Press S to start the game"
    stdscr.addstr(height // 2 - 1, (width - len(title)) // 2, title, curses.A_BOLD)
    stdscr.addstr(height // 2 + 1, (width - len(instruction)) // 2, instruction)
    stdscr.refresh()

    while True:
        key = stdscr.getch()
        if key == ord('s') or key == ord('S'):
            return