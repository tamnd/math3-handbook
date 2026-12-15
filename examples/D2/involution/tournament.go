package involution

// A Tournament on the players 0, ..., n-1 records the winner of each game:
// Beats[i][j] is true when i beats j. Exactly one of Beats[i][j] and
// Beats[j][i] is true for i != j.
type Tournament struct {
	N     int
	Beats [][]bool
}

// Tournaments returns all 2^(n(n-1)/2) tournaments on n players.
func Tournaments(n int) []Tournament {
	var pairs [][2]int
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			pairs = append(pairs, [2]int{i, j})
		}
	}
	var all []Tournament
	for mask := 0; mask < 1<<len(pairs); mask++ {
		t := Tournament{N: n, Beats: make([][]bool, n)}
		for i := range t.Beats {
			t.Beats[i] = make([]bool, n)
		}
		for b, p := range pairs {
			if mask>>b&1 == 1 {
				t.Beats[p[0]][p[1]] = true // the smaller player wins
			} else {
				t.Beats[p[1]][p[0]] = true
			}
		}
		all = append(all, t)
	}
	return all
}

// Scores returns the number of games won by each player.
func (t Tournament) Scores() []int {
	s := make([]int, t.N)
	for i := 0; i < t.N; i++ {
		for j := 0; j < t.N; j++ {
			if t.Beats[i][j] {
				s[i]++
			}
		}
	}
	return s
}

// Sign is (-1) to the number of games that the smaller player wins: the sign
// of the term of the product of the factors (x_j - x_i), i < j, that the
// tournament picks.
func (t Tournament) Sign() int {
	sg := 1
	for i := 0; i < t.N; i++ {
		for j := i + 1; j < t.N; j++ {
			if t.Beats[i][j] {
				sg = -sg
			}
		}
	}
	return sg
}

// Key names a tournament by its games, so that tournaments can be compared.
func (t Tournament) Key() string {
	b := make([]byte, 0, t.N*t.N)
	for i := 0; i < t.N; i++ {
		for j := 0; j < t.N; j++ {
			if t.Beats[i][j] {
				b = append(b, '1')
			} else {
				b = append(b, '0')
			}
		}
	}
	return string(b)
}

// Swap is the involution of thm:invol-vandermonde-tournaments. If all scores
// are different, the tournament is transitive and Swap returns it. Otherwise
// let u < v be the first pair of players, in the order of (u, v), with the
// same score; Swap exchanges the names u and v in every game.
func Swap(t Tournament) Tournament {
	s := t.Scores()
	// region swap
	for u := 0; u < t.N; u++ {
		for v := u + 1; v < t.N; v++ {
			if s[u] != s[v] {
				continue
			}
			name := func(i int) int { // the transposition (u v)
				switch i {
				case u:
					return v
				case v:
					return u
				}
				return i
			}
			w := Tournament{N: t.N, Beats: make([][]bool, t.N)}
			for i := range w.Beats {
				w.Beats[i] = make([]bool, t.N)
			}
			for i := 0; i < t.N; i++ {
				for j := 0; j < t.N; j++ {
					w.Beats[name(i)][name(j)] = t.Beats[i][j]
				}
			}
			return w
		}
	}
	// endregion
	return t
}

// Transitive reports whether the tournament has no cycle i -> j -> k -> i.
func (t Tournament) Transitive() bool {
	for i := 0; i < t.N; i++ {
		for j := 0; j < t.N; j++ {
			for k := 0; k < t.N; k++ {
				if t.Beats[i][j] && t.Beats[j][k] && t.Beats[k][i] {
					return false
				}
			}
		}
	}
	return true
}
