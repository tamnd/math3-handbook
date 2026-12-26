// Package games belongs to Chapter 11 of F9. It solves finite games of two players from the last move back to the
// first one, and it applies this to the opening game of the chapter, in which the players write bits.
package games

// A Player is I, who makes the first move, or II.
type Player int

// The two players.
const (
	I Player = iota
	II
)

func (p Player) String() string { return [...]string{"I", "II"}[p] }

// A Game has N moves. The players write in turn one of the numbers 0, ..., K-1, and player I starts.
type Game struct {
	N, K int
	Win  func(play []int) bool // says which finished plays player I wins
}

// Winner gives the player who has a winning strategy from the position p.
func (g Game) Winner(p []int) Player {
	// region winner
	if len(p) == g.N {
		if g.Win(p) {
			return I
		}
		return II
	}
	mover := Player(len(p) % 2)
	for m := 0; m < g.K; m++ {
		if g.Winner(append(p, m)) == mover {
			return mover
		}
	}
	return 1 - mover
	// endregion
}

// A Strategy gives a move for each position in which its player is to move.
type Strategy func(p []int) int

// Least is the strategy that plays the least good move: the least m such that the player who is to move still has a
// winning strategy after m. If there is no such m, then it plays 0.
func (g Game) Least(p []int) int {
	mover := Player(len(p) % 2)
	for m := 0; m < g.K; m++ {
		if g.Winner(append(p, m)) == mover {
			return m
		}
	}
	return 0
}

// Beats says if the player who follows the strategy s wins each play of the game.
func (g Game) Beats(s Strategy, player Player) bool {
	var from func(p []int) bool
	from = func(p []int) bool {
		if len(p) == g.N {
			return g.Win(p) == (player == I)
		}
		if Player(len(p)%2) == player {
			return from(append(p, s(p)))
		}
		for m := 0; m < g.K; m++ {
			if !from(append(p, m)) {
				return false
			}
		}
		return true
	}
	return from(nil)
}

// Ones is the opening game: n bits, and player I wins if the number of ones has the remainder r modulo m.
func Ones(n, m, r int) Game {
	return Game{N: n, K: 2, Win: func(play []int) bool {
		sum := 0
		for _, b := range play {
			sum += b
		}
		return sum%m == r
	}}
}

// OnesWinner solves the game Ones(n, m, r) with a table. It uses that only the length of a position and its number
// of ones modulo m matter. So it can treat long games.
func OnesWinner(n, m, r int) Player {
	// region table
	win := make([]Player, m) // win[s]: the winner of a finished play with s ones modulo m
	for s := range win {
		win[s] = II
	}
	win[r] = I
	for length := n - 1; length >= 0; length-- {
		mover, next := Player(length%2), make([]Player, m)
		for s := range next {
			next[s] = 1 - mover
			if win[s] == mover || win[(s+1)%m] == mover {
				next[s] = mover
			}
		}
		win = next
	}
	return win[0]
	// endregion
}

// Rule is the answer that the text proves for the game Ones(n, m, r) with m > 1: player I wins exactly if n = 2k+1
// and r is k or k+1 modulo m.
func Rule(n, m, r int) Player {
	k := n / 2
	if n%2 == 1 && (r == k%m || r == (k+1)%m) {
		return I
	}
	return II
}

// Opposite plays the first bit given by first, and then it answers each bit of the other player with the opposite bit.
func Opposite(first int) Strategy {
	return func(p []int) int {
		if len(p) == 0 {
			return first
		}
		return 1 - p[len(p)-1]
	}
}
