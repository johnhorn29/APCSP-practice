"""Game Status: refactor render_status without changing its behavior."""

def clamp(value, minimum, maximum):
    if value < minimum:
        value = minimum
    elif value > maximum:
        value = maximum
    return value

def durations(seconds):
        mins = seconds // 60
        remainder = seconds % 60
        text = str(mins) + ":"
        if remainder < 10:
            text = text + "0"
        text = text + str(remainder)
        return text

def make_bar(value, maximum):
    filled = value * 10 // maximum
    bar = "["
    for position in range(10):
        if position < filled:
            bar = bar + "#"
        else:
            bar = bar + "-"
    bar = bar + "]"
    return bar

def total_score(scores):
    total = 0
    for score in scores:
        total = total + score
    return total

def highest_score(scores):
    highest = scores[0]
    for score in scores:
        if score > highest:
            highest = score
    return highest

def count_at_least(scores, minimum):
    count = 0
    for score in scores:
        if score >= minimum:
            count = count + 1
    return count

def pick_level(total):
    if total < 100:
        level = "Rookie"
    elif total < 250:
        level = "Skilled"
    else: level = "Expert"
    return level

def render_status(name, health, energy, elapsed_seconds, best_seconds, scores):
    # Keep this function's name, parameters, and returned report.
    # Add your own helper functions above it.
    
    # Bound the two meters.
    shown_health = clamp(health, 0, 100)
    shown_energy = clamp(energy, 0 , 60)
    health_bar = make_bar(shown_health, 100)
    energy_bar = make_bar(shown_energy, 60)
    total = total_score(scores)
    highest = highest_score(scores)
    strong_count = count_at_least(scores, 80)
    level = pick_level(total)
    

    
    

    # Build two bars. // keeps the whole-number part of the division.

    
    #health_filled = shown_health * 10 // 100
#    health_bar = "["
#   for position in range(10):
 #       if position < health_filled:
  #          health_bar = health_bar + "#"
   #     else:
    #        health_bar = health_bar + "-"
    #health_bar = health_bar + "]"

    #energy_filled = shown_energy * 10 // 60
    #energy_bar = "["
    #for position in range(10):
     #   if position < energy_filled:
      #      energy_bar = energy_bar + "#"
       # else:
       #     energy_bar = energy_bar + "-"
    #energy_bar = energy_bar + "]"

    # Format two durations.
   

    #elapsed_minutes = elapsed_seconds // 60
    #elapsed_remainder = elapsed_seconds % 60
    #elapsed_text = str(elapsed_minutes) + ":"
    #if elapsed_remainder < 10:
        #elapsed_text = elapsed_text + "0"
    #elapsed_text = elapsed_text + str(elapsed_remainder)

    #best_minutes = best_seconds // 60
    #best_remainder = best_seconds % 60
    #best_text = str(best_minutes) + ":"
    #if best_remainder < 10:
     #   best_text = best_text + "0"
    #best_text = best_text + str(best_remainder)

    # Summarize the recent scores.
    

    # Return one report. \n separates its lines; there is no final \n.
    report = "PLAYER: " + name
    report = report + "\nHealth  " + health_bar + " " + str(shown_health) + "/100"
    report = report + "\nEnergy  " + energy_bar + " " + str(shown_energy) + "/60"
    report = report + "\nLevel:  " + level
    report = report + "\nTime:   " + durations(elapsed_seconds)
    report = report + "\nBest:   " + durations(best_seconds)
    report = report + "\nRecent: total=" + str(total)
    report = report + ", best=" + str(highest) + ", 80+=" + str(strong_count)
    return report


# Supplied demo. This guard keeps the demo from running when tests import the file.
if __name__ == "__main__":
    print(render_status("Nova", 75, 18, 125, 119, [40, 50, 90]))
    print()
    print(render_status("Orion", 110, -4, 61, 60, [80, 80, 90]))
