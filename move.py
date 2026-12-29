from board import square_name
from constants import SYMBOLS, UCI_PROMOTIONS
from board import square_index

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
    
    @classmethod
    def from_uci(cls, text: str) -> "Move":
        if len(text) != 4 and len(text) != 5:
            raise ValueError(f"Invalid UCI provided: {text!r}")
        
        promotion = 0
        if len(text) == 5:
            if text[4] not in UCI_PROMOTIONS:
                raise ValueError(f"Invalid promotion piece: {text[4]!r}")
            promotion = UCI_PROMOTIONS[text[4]]            
            
        from_sq = square_index(text[0] + text[1])
        to_sq = square_index(text[2] + text[3])
        
        return cls(from_sq, to_sq, promotion)
        
        
        
        