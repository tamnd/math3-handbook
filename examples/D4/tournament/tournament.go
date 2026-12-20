// Package tournament computes with the tournaments of D4 Chapter 1: the property S_k (alg:fmm-property-sk), the
// exhaustive search for small tournaments with S_k (alg:fmm-tournament-search), the quadratic residue tournaments,
// random tournaments, and the count of Hamiltonian paths in Szele's theorem.
package tournament

import (
	"math/bits"
	"math/rand/v2"
)

// Tournament is a tournament on the players 0, ..., N-1, with N <= 64. Bit j of Beats[i] is 1 when i beats j.
type Tournament struct {
	N     int
	Beats []uint64
}

// Wins reports whether i beats j.
func (t Tournament) Wins(i, j int) bool { return t.Beats[i]>>uint(j)&1 == 1 }

// set makes i beat j.
func (t Tournament) set(i, j int) {
	t.Beats[i] |= 1 << uint(j)
	t.Beats[j] &^= 1 << uint(i)
}

// Residue returns the quadratic residue tournament on the integers modulo a prime p with p mod 4 = 3: the player i
// beats the player j when j - i is a nonzero square modulo p. Since -1 is not a square modulo p, exactly one of j - i
// and i - j is a square, so this is a tournament.
func Residue(p int) Tournament {
	square := make([]bool, p)
	for x := 1; x < p; x++ {
		square[x*x%p] = true
	}
	t := Tournament{N: p, Beats: make([]uint64, p)}
	for i := 0; i < p; i++ {
		for j := 0; j < p; j++ {
			if i != j && square[((j-i)%p+p)%p] {
				t.Beats[i] |= 1 << uint(j)
			}
		}
	}
	return t
}

// Random returns a tournament on n players in which each game is won by either player with probability 1/2,
// independently.
func Random(rng *rand.Rand, n int) Tournament {
	t := Tournament{N: n, Beats: make([]uint64, n)}
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			if rng.IntN(2) == 0 {
				t.set(i, j)
			} else {
				t.set(j, i)
			}
		}
	}
	return t
}

// region propertysk
// HasSk reports whether every set of k players of t is beaten by one other
// player. If not, it also returns a set of k players with no common winner.
// The mask w holds the players that beat every player chosen so far.
func HasSk(t Tournament, k int) (bool, []int) {
	beatenBy := make([]uint64, t.N)
	for i := 0; i < t.N; i++ {
		for j := 0; j < t.N; j++ {
			if t.Wins(i, j) {
				beatenBy[j] |= 1 << uint(i)
			}
		}
	}
	set := make([]int, 0, k)
	var grow func(from int, w uint64) bool
	grow = func(from int, w uint64) bool {
		if len(set) == k {
			return w != 0
		}
		for v := from; v < t.N; v++ {
			set = append(set, v)
			if !grow(v+1, w&beatenBy[v]) {
				return false
			}
			set = set[:len(set)-1]
		}
		return true
	}
	if grow(0, ^uint64(0)>>uint(64-t.N)) {
		return true, nil
	}
	return false, set
}

// endregion

// region search
// Search goes through all 2^(n(n-1)/2) tournaments on the players
// 0, ..., n-1, for n <= 7. Bit g of the number code decides the g-th game
// {i, j}, i < j, in the order (0,1), (0,2), ..., (n-2,n-1): i beats j when the
// bit is 1. It returns how many tournaments have S_k, and the first of them.
func Search(n, k int) (int, *Tournament) {
	games := n * (n - 1) / 2
	count := 0
	var first *Tournament
	for code := uint64(0); code < 1<<uint(games); code++ {
		t := Tournament{N: n, Beats: make([]uint64, n)}
		g := 0
		for i := 0; i < n; i++ {
			for j := i + 1; j < n; j++ {
				if code>>uint(g)&1 == 1 {
					t.set(i, j)
				} else {
					t.set(j, i)
				}
				g++
			}
		}
		if ok, _ := HasSk(t, k); ok {
			if first == nil {
				first = &t
			}
			count++
		}
	}
	return count, first
}

// endregion

// SampleSk draws the given number of random tournaments on n players and returns how many have S_k.
func SampleSk(rng *rand.Rand, n, k, samples int) int {
	hits := 0
	for s := 0; s < samples; s++ {
		if ok, _ := HasSk(Random(rng, n), k); ok {
			hits++
		}
	}
	return hits
}

// region hampaths
// HamPaths counts the Hamiltonian paths of t: the orders v_1, ..., v_n of
// all players in which v_i beats v_(i+1) for each i. Entry ways[S][v] is the
// number of paths through the set S of players that end at v.
func HamPaths(t Tournament) int64 {
	n := t.N
	ways := make([][]int64, 1<<uint(n))
	for s := range ways {
		ways[s] = make([]int64, n)
	}
	for v := 0; v < n; v++ {
		ways[1<<uint(v)][v] = 1
	}
	for s := 1; s < 1<<uint(n); s++ {
		for v := 0; v < n; v++ {
			if ways[s][v] == 0 {
				continue
			}
			for u := 0; u < n; u++ {
				if s>>uint(u)&1 == 0 && t.Wins(v, u) {
					ways[s|1<<uint(u)][u] += ways[s][v]
				}
			}
		}
	}
	var total int64
	for _, w := range ways[1<<uint(n)-1] {
		total += w
	}
	return total
}

// endregion

// MaxHamPaths returns the largest number of Hamiltonian paths of a tournament on n players, n <= 6, by going through
// all tournaments.
func MaxHamPaths(n int) int64 {
	games := n * (n - 1) / 2
	var best int64
	for code := uint64(0); code < 1<<uint(games); code++ {
		t := Tournament{N: n, Beats: make([]uint64, n)}
		g := 0
		for i := 0; i < n; i++ {
			for j := i + 1; j < n; j++ {
				if code>>uint(g)&1 == 1 {
					t.set(i, j)
				} else {
					t.set(j, i)
				}
				g++
			}
		}
		if h := HamPaths(t); h > best {
			best = h
		}
	}
	return best
}

// LargestTransitive returns the largest number of players of t that form a transitive subtournament, by trying all
// subsets in order of size. A set is transitive when its players have distinct scores inside the set.
func LargestTransitive(t Tournament) int {
	best := 0
	for s := uint64(1); s < 1<<uint(t.N); s++ {
		size := bits.OnesCount64(s)
		if size <= best {
			continue
		}
		var seen uint64
		ok := true
		for v := 0; v < t.N && ok; v++ {
			if s>>uint(v)&1 == 1 {
				score := bits.OnesCount64(t.Beats[v] & s)
				if seen>>uint(score)&1 == 1 {
					ok = false
				}
				seen |= 1 << uint(score)
			}
		}
		if ok {
			best = size
		}
	}
	return best
}
