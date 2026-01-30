class WrongNumberOfPlayersError(Exception):
    pass
class NoSuchStrategyError(Exception):
    pass

def rps_game_winner(players):
    if len(players) != 2:
        raise WrongNumberOfPlayersError("Количество игроков додно быть равно 2")

    player1_name, player1_move = players[0]
    player2_name, player2_move = players[1]

    valid_moves = ['R', 'P', 'S']
    if player1_move not in valid_moves:
        raise NoSuchStrategyError(f'Ход игрока {player1_name} должен быть \'R', 'P', 'S\' ')
    if player2_move not in valid_moves:
        raise NoSuchStrategyError(f'Ход игрока {player2_name} должен быть \'R', 'P', 'S\' ')

    if player1_move == player2_move:
        return f"{player1_name}, {player1_move}"

    win_moves = {
        ('R', 'S'): True,
        ('S', 'P'): True,
        ('P', 'R'): True,
        ('R', 'P'): False,
        ('P', 'S'): False,
        ('S', 'R'): False,
    }

    if(win_moves.get((player1_move, player2_move), False)):
        return f"{player1_name}, {player1_move}"
    else:
        return f"{player2_name}, {player2_move}"


#tests
if __name__ == '__main__':
    result = rps_game_winner([['player1', 'P'], ['player2', 'S']])
    print(result)
    result = rps_game_winner([['player1', 'P'], ['player2', 'S'], ['player3', 'P']])
    print(result)
    result = rps_game_winner([['player1', 'P'], ['player2', 'A']])
    print(result)
