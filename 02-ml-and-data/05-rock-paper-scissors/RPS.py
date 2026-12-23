def player(prev_play,
           opponent_history=[],
           my_history=[],
           play_order=[{
               "RR": 0,
               "RP": 0,
               "RS": 0,
               "PR": 0,
               "PP": 0,
               "PS": 0,
               "SR": 0,
               "SP": 0,
               "SS": 0
           }]):
    counter = {'R': 'P', 'P': 'S', 'S': 'R'}
    counter2 = {'R': 'S', 'P': 'R', 'S': 'P'}  # Pour battre kris/mrugesh
    choice_cycle = ["R", "R", "P", "P", "S"]

    if not prev_play:
        opponent_history.clear()
        my_history.clear()
        play_order[0] = {
            "RR": 0,
            "RP": 0,
            "RS": 0,
            "PR": 0,
            "PP": 0,
            "PS": 0,
            "SR": 0,
            "SP": 0,
            "SS": 0
        }

    if prev_play:
        opponent_history.append(prev_play)

    def is_quincy(opp_hist):
        return all(opp_hist[i] == choice_cycle[(i + 1) % 5]
                   for i in range(len(opp_hist)))

    def is_kris(opp_hist, my_hist):
        if len(opp_hist) < 2 or opp_hist[0] != 'P' or len(opp_hist) > len(
                my_hist):
            return False
        for j in range(1, len(opp_hist)):
            if opp_hist[j] != counter[my_hist[j - 1]]:
                return False
        return True

    opp_len = len(opponent_history)
    if opp_len == 0:
        guess = 'S'  # Bat le 1er coup 'P' de kris/abbey
    else:
        if is_quincy(opponent_history):
            game_num = opp_len + 1
            opp_choice = choice_cycle[game_num % 5]
            guess = counter[opp_choice]
        elif is_kris(opponent_history, my_history):
            if len(my_history) == 0:
                guess = 'S'
            else:
                guess = counter2[my_history[-1]]
        elif opponent_history[0] == 'R':
            # Mrugesh
            last_ten_my = my_history[-10:]
            most_my = max(set(last_ten_my),
                          key=last_ten_my.count) if last_ten_my else (
                              'R' if not my_history else my_history[-1])
            guess = counter2[most_my]
        else:
            # Abbey
            if len(my_history) == 0:
                predicted = 'R'
            else:
                last_my = my_history[-1]
                potential_plays = [last_my + c for c in 'RPS']
                sub_order = {
                    k: play_order[0].get(k, 0)
                    for k in potential_plays
                }
                if all(v == 0 for v in sub_order.values()):
                    predicted = ['R', 'P',
                                 'S'][len(my_history) %
                                      3]  # Cycle pour varier au début
                else:
                    max_key = max(sub_order, key=sub_order.get)
                    predicted = max_key[-1]
            her_play = counter[predicted]
            guess = counter[her_play]

    my_history.append(guess)
    if len(my_history) >= 2:
        last_two = my_history[-2] + my_history[-1]
        play_order[0][last_two] = play_order[0].get(last_two, 0) + 1

    return guess
