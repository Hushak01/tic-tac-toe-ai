import math
import random
import time
from enum import Enum
from typing import List, Tuple, Optional
from dataclasses import dataclass

# --- 1. Domain Models ---

class Player(str, Enum):
    X = "X" # AI
    O = "O" # Human

    @property
    def opponent(self) -> 'Player':
        return Player.O if self == Player.X else Player.X

class GameState(Enum):
    ONGOING = "Ongoing"
    DRAW = "Draw"
    X_WON = "X_WON"
    O_WON = "O_WON"

class Difficulty(str, Enum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"

# Type aliases for clarity
Coordinate = Tuple[int, int]
Grid = List[List[Optional[Player]]]

# --- 2. Core Logic & State Management ---

class Board:
    """Encapsulates the Tic-Tac-Toe grid and optimized state validations."""
    SIZE = 3

    def __init__(self, grid: Optional[Grid] = None, empty_cells: int = 9):
        if grid:
            self.grid = grid
            self.empty_cells = empty_cells
        else:
            self.grid = [[None for _ in range(self.SIZE)] for _ in range(self.SIZE)]
            self.empty_cells = self.SIZE * self.SIZE

    def get_legal_moves(self) -> List[Coordinate]:
        """Returns a list of available (row, col) coordinates."""
        return [(r, c) for r in range(self.SIZE) for c in range(self.SIZE) if self.grid[r][c] is None]

    def make_move(self, move: Coordinate, player: Player) -> 'Board':
        """Returns a new Board instance with the move applied (Immutability for AI)."""
        r, c = move
        new_grid = [row[:] for row in self.grid]
        new_grid[r][c] = player
        return Board(new_grid, self.empty_cells - 1)

    def check_winner(self, last_move: Coordinate, player: Player) -> bool:
        """Optimized win check: Only evaluates the intersecting lines of the last move."""
        r, c = last_move
        
        if all(self.grid[r][i] == player for i in range(self.SIZE)): return True
        if all(self.grid[i][c] == player for i in range(self.SIZE)): return True
        if r == c and all(self.grid[i][i] == player for i in range(self.SIZE)): return True
        if r + c == self.SIZE - 1 and all(self.grid[i][self.SIZE - 1 - i] == player for i in range(self.SIZE)): return True
            
        return False

# --- 3. Game Engine & AI ---

class GameEngine:
    """Decoupled core engine responsible for gameplay and AI generation."""
    
    def __init__(self):
        self.board = Board()

    def get_state(self, last_move: Optional[Coordinate], last_player: Optional[Player]) -> GameState:
        if last_move and last_player:
            if self.board.check_winner(last_move, last_player):
                return GameState.X_WON if last_player == Player.X else GameState.O_WON
        if self.board.empty_cells == 0:
            return GameState.DRAW
        return GameState.ONGOING

    def apply_move(self, move: Coordinate, player: Player) -> None:
        self.board = self.board.make_move(move, player)

    def get_ai_move(self, difficulty: Difficulty, ai_player: Player = Player.X) -> Optional[Coordinate]:
        legal_moves = self.board.get_legal_moves()
        if not legal_moves:
            return None

        if difficulty == Difficulty.EASY:
            return random.choice(legal_moves)
        elif difficulty == Difficulty.MEDIUM:
            return self._get_medium_move(legal_moves, ai_player)
        else:
            return self._get_hard_move(legal_moves, ai_player)

    def _get_medium_move(self, moves: List[Coordinate], ai_player: Player) -> Coordinate:
        human = ai_player.opponent
        
        for move in moves:
            if self.board.make_move(move, ai_player).check_winner(move, ai_player): return move
            
        for move in moves:
            if self.board.make_move(move, human).check_winner(move, human): return move
            
        if (1, 1) in moves: return (1, 1)
            
        corners = [m for m in moves if m in [(0,0), (0,2), (2,0), (2,2)]]
        if corners: return random.choice(corners)
            
        return random.choice(moves)

    def _get_hard_move(self, moves: List[Coordinate], ai_player: Player) -> Coordinate:
        best_val = -math.inf
        best_moves = []
        
        for move in moves:
            new_board = self.board.make_move(move, ai_player)
            move_val = self._alphabeta(new_board, move, ai_player, 0, -math.inf, math.inf, False)
            
            if move_val > best_val:
                best_val = move_val
                best_moves = [move]
            elif move_val == best_val:
                best_moves.append(move)
                
        return random.choice(best_moves)

    def _alphabeta(self, board: Board, last_move: Coordinate, last_player: Player, 
                   depth: int, alpha: float, beta: float, is_max: bool) -> float:
        
        if board.check_winner(last_move, last_player):
            return (10 - depth) if last_player == Player.X else (depth - 10)
        if board.empty_cells == 0:
            return 0
            
        current_player = Player.X if is_max else Player.O

        if is_max:
            max_eval = -math.inf
            for move in board.get_legal_moves():
                eval_val = self._alphabeta(board.make_move(move, current_player), move, current_player, depth + 1, alpha, beta, False)
                max_eval = max(max_eval, eval_val)
                alpha = max(alpha, eval_val)
                if beta <= alpha: break
            return max_eval
        else:
            min_eval = math.inf
            for move in board.get_legal_moves():
                eval_val = self._alphabeta(board.make_move(move, current_player), move, current_player, depth + 1, alpha, beta, True)
                min_eval = min(min_eval, eval_val)
                beta = min(beta, eval_val)
                if beta <= alpha: break
            return min_eval

# --- 4. Application Layer (Restored Features) ---

@dataclass
class Session:
    wins: int = 0
    losses: int = 0
    draws: int = 0
    difficulty: Difficulty = Difficulty.MEDIUM
    last_start: Player = Player.X
    alternate_start: bool = True

class TicTacToeCLI:
    """Handles terminal interface, user input validation, and game loop execution."""
    
    def __init__(self):
        self.session = Session()

    def print_board(self, board: Board):
        print("\n    0   1   2")
        for r in range(Board.SIZE):
            row_display = [player.value if player else " " for player in board.grid[r]]
            print(f"{r}   " + " | ".join(row_display))
            if r < Board.SIZE - 1:
                print("   " + "-" * 9)

    def print_stats(self):
        print(f"\n--- Stats: Wins: {self.session.wins} | Losses: {self.session.losses} | Draws: {self.session.draws} ---")

    def print_settings(self):
        print(f"Current difficulty: {self.session.difficulty.value}")
        print(f"Alternate starting player: {'ON' if self.session.alternate_start else 'OFF'}")

    def handle_pre_game_settings(self):
        """Restored interactable pre-game settings menu."""
        while True:
            choice = input("\nCommands: 'chg' change difficulty, 'alt' toggle alternate start, 'start' or Enter to begin: ").strip().lower()
            if choice == 'chg':
                self._choose_difficulty()
                self.print_settings()
            elif choice == 'alt':
                self.session.alternate_start = not self.session.alternate_start
                print(f"Alternate start toggled to {'ON' if self.session.alternate_start else 'OFF'}")
            elif choice in ('', 'start'):
                break
            else:
                print("Unknown command. Please enter 'chg', 'alt', or 'start' (or just press Enter).")

    def _choose_difficulty(self):
        """Restored difficulty selection."""
        while True:
            diff_input = input("Choose difficulty (easy, medium, hard): ").lower().strip()
            try:
                self.session.difficulty = Difficulty(diff_input)
                break
            except ValueError:
                print("Invalid choice. Please enter: easy, medium, or hard.")

    def _choose_starting_player(self) -> Player:
        """Restored explicit starting player selection."""
        while True:
            choice = input("Do you want to start first? (yes/no): ").lower().strip()
            if choice in ("yes", "y"):
                return Player.O
            if choice in ("no", "n"):
                return Player.X
            print("Please answer 'yes' or 'no'.")

    def get_human_move(self, engine: GameEngine) -> Coordinate:
        legal_moves = engine.board.get_legal_moves()
        while True:
            try:
                user_input = input("\nYour move (Row Col): ").strip().split()
                if len(user_input) != 2:
                    raise ValueError("Please enter exactly two numbers, like: 1 2")
                r, c = map(int, user_input)
                move = (r, c)
                
                if move not in legal_moves:
                    print("Invalid move. Cell is either out of bounds or occupied.")
                    continue
                return move
            except ValueError as e:
                print(f"Invalid input: {e}")

    def play_game(self):
        self.print_stats()
        self.print_settings()
        self.handle_pre_game_settings()

        engine = GameEngine()
        
        # Restored starting player logic
        if self.session.alternate_start:
            current_player = Player.O if self.session.last_start == Player.X else Player.X
            print(f"\nStarting player: {'You' if current_player == Player.O else 'AI'}")
        else:
            current_player = self._choose_starting_player()
            
        self.session.last_start = current_player
        print(f"\nBoard positions use row and column numbers from 0 to {Board.SIZE - 1}.")
        self.print_board(engine.board)
        
        last_move = None

        while True:
            if current_player == Player.O:
                move = self.get_human_move(engine)
            else:
                if self.session.difficulty == Difficulty.HARD:
                    print("\nAI is thinking...")
                    time.sleep(1)
                move = engine.get_ai_move(self.session.difficulty, Player.X)
                if not move: break
                print(f"\nAI (X) plays: {move[0]} {move[1]}")

            engine.apply_move(move, current_player)
            self.print_board(engine.board)
            last_move = move

            state = engine.get_state(last_move, current_player)
            if state != GameState.ONGOING:
                self._handle_game_over(state)
                break
                
            current_player = current_player.opponent

    def _handle_game_over(self, state: GameState):
        if state == GameState.O_WON:
            print("\nGame over: You (O) win!")
            self.session.wins += 1
        elif state == GameState.X_WON:
            print("\nGame over: AI (X) wins!")
            self.session.losses += 1
        else:
            print("\nGame over: It's a draw!")
            self.session.draws += 1

    def run(self):
        print("Welcome to Tic-Tac-Toe with Difficulty Levels!")
        while True:
            self.play_game()
            
            retry = input("\nPlay again? (y/n): ").strip().lower()
            if retry not in ('y', 'yes'):
                print("\nThanks for playing!")
                self.print_stats()
                break

if __name__ == "__main__":
    app = TicTacToeCLI()
    app.run()
