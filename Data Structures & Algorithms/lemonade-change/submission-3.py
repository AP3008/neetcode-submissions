class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        # Every customer will give us a 5. 
        # We need to give back a five on tens 
        # We need to give back change on 20's it looks like 
            # 1. three fives 
            # 2. 1 five and a ten 
        # We just keep track of the amount of tens and fives. 
        # If we ever don't have a valid way to pay them then we return false. 

        fives, tens = 0,0 
        for m in bills:
            if m == 10:
                fives -= 1
                tens +=1
            elif m == 20:
                if tens > 0 and fives > 0:
                    tens-=1
                    fives-=1
                elif fives > 2:
                    fives -= 2
                else:
                    return False 
            else:
                fives+=1 
            if fives < 0 or tens < 0:
                return False
        return True 

            


