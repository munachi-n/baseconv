class BaseConverter:
    def __init__(self, digits="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"):
        self.digits = digits
    
    def from_decimal(self, num, base):
        if num == 0:
            return "0"
        if base < 2 or base > len(self.digits):
            raise ValueError("Base must be between 2 and", len(self.digits))
        
        digits = []
        while num > 0:
            digits.append(self.digits[num % base])
            num //= base
        return ''.join(reversed(digits))
    
    def to_decimal(self, num_str, base):
        if base < 2 or base > len(self.digits):
            raise ValueError("Base must be between 2 and", len(self.digits))
        
        num_str = num_str.upper()
        result = 0
        for char in num_str:
            value = self.digits.index(char)
            if value >= base:
                raise ValueError(f"Invalid digit {char} for base {base}")
            result = result * base + value
        return result
    
    def to_base62(self, num):
        return self.from_decimal(num, 62)
    
    def from_base62(self, num_str):
        return self.to_decimal(num_str, 62)
