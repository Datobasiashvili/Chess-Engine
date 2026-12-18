from board import square_name
from constants import SYMBOLS

# Move.promotion stores just moves, no colors of promotions
class Move():
    def __init__(self, from_sq: int, to_sq: int, promotion:int=0):
        self.from_sq = from_sq
        self.to_sq = to_sq
        self.promotion = promotion
        
    def __str__(self):
        from_sq_name = square_name(self.from_sq)
        to_sq_name = square_name(self.to_sq)
        if self.promotion != 0:
            promotion_name = SYMBOLS[self.promotion]
            return from_sq_name + to_sq_name + promotion_name
        return from_sq_name + to_sq_name
        
    
    def __repr__(self):
        return str(self)
    
        
        
        
        