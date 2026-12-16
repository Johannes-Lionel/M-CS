def total_scores(students):
    totals = []
    
    for marks in students:
        total = 0
        print("ENTRY", marks, "total", total)
        for mark in marks:
            
            total += mark
        totals.append(total)
    return totals
