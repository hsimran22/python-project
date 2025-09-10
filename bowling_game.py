"""
Bowling Game Implementation
A module for calculating bowling game scores.
"""

class BowlingGame:
    """
    A class to represent a 10-pin bowling game and calculate scores.
    
    This class handles the scoring for a complete game of 10-pin bowling,
    including strikes, spares, and the special scoring rules for the 10th frame.
    
    Attributes:
        rolls (list): List of all rolls made in the game
        current_roll (int): Index of the current roll
    """
    
    def __init__(self):
        """
        Initialize a new bowling game.
        
        Creates empty lists to track rolls and sets the current roll index to 0.
        """
        # Initialize a new game with 10 frames
        # Each frame has up to 2 rolls (except the 10th frame which can have 3)
        self.rolls = []
        self.current_roll = 0  

    def roll(self, pins):
        """
        Record a roll in the game.
        
        Args:
            pins (int): Number of pins knocked down in this roll (0-10)
            
        Raises:
            ValueError: If pins is not between 0 and 10
        """
        if not isinstance(pins, int) or pins < 0 or pins > 10:
            raise ValueError("Pins must be an integer between 0 and 10")
        
        self.rolls.append(pins)
        self.current_roll += 1

    def score(self):
        """
        Calculate the total score for the current game.
        
        Returns:
            int: The total score for the game
        """
        if len(self.rolls) == 0:
            return 0
            
        score = 0
        frame_index = 0
        
        # Calculate score for frames 1-9
        for frame in range(9):
            if frame_index >= len(self.rolls):
                break
                
            if self._is_strike(frame_index):
                # Strike: 10 + next 2 rolls
                score += 10 + self._strike_bonus(frame_index)
                frame_index += 1
            elif self._is_spare(frame_index):
                # Spare: 10 + next 1 roll
                score += 10 + self._spare_bonus(frame_index)
                frame_index += 2
            else:
                # Open frame: sum of 2 rolls
                score += self._frame_points(frame_index)
                frame_index += 2
        
        # Calculate score for 10th frame
        score += self._tenth_frame_score(frame_index)
        
        return score

    def _is_strike(self, frame_index):
        """
        Check if the roll at frame_index is a strike.
        
        Args:
            frame_index (int): Index of the roll to check
            
        Returns:
            bool: True if the roll is a strike, False otherwise
        """
        return (frame_index < len(self.rolls) and 
                self.rolls[frame_index] == 10)

    def _is_spare(self, frame_index):
        """
        Check if the rolls at frame_index and frame_index + 1 form a spare.
        
        Args:
            frame_index (int): Index of the first roll in a frame
            
        Returns:
            bool: True if the rolls form a spare, False otherwise
        """
        return (frame_index + 1 < len(self.rolls) and 
                self.rolls[frame_index] + self.rolls[frame_index + 1] == 10)

    def _strike_bonus(self, frame_index):
        """
        Calculate the bonus points for a strike.
        
        Args:
            frame_index (int): Index of the strike roll
            
        Returns:
            int: The value of the next two rolls after the strike
        """
        if frame_index + 2 >= len(self.rolls):
            return 0
        return self.rolls[frame_index + 1] + self.rolls[frame_index + 2]

    def _spare_bonus(self, frame_index):
        """
        Calculate the bonus points for a spare.
        
        Args:
            frame_index (int): Index of the first roll in a spare
            
        Returns:
            int: The value of the roll after the spare
        """
        if frame_index + 2 >= len(self.rolls):
            return 0
        return self.rolls[frame_index + 2]

    def _frame_points(self, frame_index):
        """
        Calculate points for a regular frame (no strike or spare).
        
        Args:
            frame_index (int): Index of the first roll in the frame
            
        Returns:
            int: Sum of the two rolls in the frame
        """
        if frame_index + 1 >= len(self.rolls):
            return self.rolls[frame_index] if frame_index < len(self.rolls) else 0
        return self.rolls[frame_index] + self.rolls[frame_index + 1]

    def _tenth_frame_score(self, frame_index):
        """
        Calculate the score for the 10th frame.
        
        The 10th frame has special rules:
        - If you get a strike or spare, you get extra rolls
        - All rolls in the 10th frame count toward the score
        
        Args:
            frame_index (int): Index of the first roll in the 10th frame
            
        Returns:
            int: Total points for the 10th frame
        """
        if frame_index >= len(self.rolls):
            return 0
            
        # Count all remaining rolls for the 10th frame
        tenth_frame_score = 0
        for i in range(frame_index, len(self.rolls)):
            tenth_frame_score += self.rolls[i]
            
        return tenth_frame_score

    def is_game_complete(self):
        """
        Check if the game is complete.

        Returns:
            bool: True if all necessary rolls have been made
        """
        if len(self.rolls) == 0:
            return False

        frame_index = 0

        # Process frames 1-9
        for frame in range(9):
            if frame_index >= len(self.rolls):
                return False

            if self.rolls[frame_index] == 10:  # Strike
                frame_index += 1
            else:
                if frame_index + 1 >= len(self.rolls):
                    return False
                frame_index += 2

        # Check 10th frame completion
        if frame_index >= len(self.rolls):
            return False

        # 10th frame scenarios
        if self.rolls[frame_index] == 10:  # Strike in 10th
            return len(self.rolls) >= frame_index + 3
        elif (
            frame_index + 1 < len(self.rolls)
            and self.rolls[frame_index] + self.rolls[frame_index + 1] == 10
        ):  # Spare in 10th
            return len(self.rolls) >= frame_index + 3
        else:  # Open frame
            return len(self.rolls) >= frame_index + 2

        """
        Check if the game is complete.

        Returns:
            bool: True if all necessary rolls have been made
        """
        if len(self.rolls) == 0:
            return False

        frame_index = 0

        # Process frames 1-9
        for frame in range(9):
            if frame_index >= len(self.rolls):
                return False

            if self.rolls[frame_index] == 10:  # Strike
                frame_index += 1
            else:
                if frame_index + 1 >= len(self.rolls):
                    return False
                frame_index += 2

        # Check 10th frame completion
        if frame_index >= len(self.rolls):
            return False

        # 10th frame scenarios:
        if self.rolls[frame_index] == 10:  # Strike in 10th
            # Need 3 total rolls for 10th frame
            return len(self.rolls) >= frame_index + 3
        elif (
            frame_index + 1 < len(self.rolls)
            and self.rolls[frame_index] + self.rolls[frame_index + 1] == 10
        ):  # Spare in 10th
            # Need 3 total rolls for 10th frame
            return len(self.rolls) >= frame_index + 3
        else:  # Open frame in 10th
            # Need 2 total rolls for 10th frame
            return len(self.rolls) >= frame_index + 2
