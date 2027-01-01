What does this model.fit do is it creates that bar (basicaaly the weitage (the importance of that tables columns))
like say we have
hours_studied   attedance   prev_marks  
from these model.fit creates a weitage of each of the things say hours_studied have moreimportance and then attendance and then prev_marks
    8 hours, 90% attendance, 70 marks
    0.813 × 8 = 6.507
    0.066 × 90 = 5.911
    0.092 × 70 = 6.412
    ──────
    18.830 − 14.526 = 4.30 ← z


the .fit work is to find the precised weitage for every column one by one and it does it many times and learns from that to understand that and findthe proper perfect weightage 

 
<!-- .fit() finds the weights -> the weights gives us the score -> the sigmoid turns the score into a chance -> above 50% means pass -->