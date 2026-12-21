// Package derandom holds the examples of D4, Chapter 11: the method of
// conditional expectations for a large cut and for k-SAT, a cut found by
// a search of a small sample space, the strategy of Breaker in a
// Maker-Breaker game, and the k-wise independent sample space of the
// polynomials over a prime field.
package derandom

import (
	"errors"
	"math/big"
)

// MaxCut places the vertices 0, ..., n-1 in this order. Each vertex goes
// to the side opposite to the majority of its placed neighbors, and a tie
// goes to side 0. The edges must join two different vertices of [0, n);
// parallel edges are allowed. It returns the side (0 or 1) of each vertex
// and the number of cut edges, which is at least half the number of edges.
func MaxCut(n int, edges [][2]int) ([]int, int, error) {
	adj, err := adjacency(n, edges)
	if err != nil {
		return nil, 0, err
	}
	// region max-cut
	side := make([]int, n)
	for v := 0; v < n; v++ {
		var count [2]int
		for _, u := range adj[v] {
			if u < v {
				count[side[u]]++
			}
		}
		if count[0] > count[1] {
			side[v] = 1
		}
	}
	// endregion
	return side, cutSize(side, edges), nil
}

// EnumerationCut searches a sample space of pairwise independent sides.
// Let b be the least integer with 2^b > n. For each seed s in [0, 2^b),
// vertex v goes to the side given by the parity of the bits of s AND
// (v+1). It returns the sides of a seed with the most cut edges, and that
// number, which is at least half the number of edges.
func EnumerationCut(n int, edges [][2]int) ([]int, int, error) {
	if _, err := adjacency(n, edges); err != nil {
		return nil, 0, err
	}
	b := 0
	for 1<<b <= n {
		b++
	}
	var best []int
	bestCut := -1
	for s := 0; s < 1<<b; s++ {
		side := make([]int, n)
		for v := range side {
			side[v] = parity(s & (v + 1))
		}
		if c := cutSize(side, edges); c > bestCut {
			best, bestCut = side, c
		}
	}
	return best, bestCut, nil
}

func adjacency(n int, edges [][2]int) ([][]int, error) {
	if n < 0 {
		return nil, errors.New("derandom: n < 0")
	}
	adj := make([][]int, n)
	for _, e := range edges {
		u, v := e[0], e[1]
		if u < 0 || u >= n || v < 0 || v >= n {
			return nil, errors.New("derandom: an edge end is out of range")
		}
		if u == v {
			return nil, errors.New("derandom: an edge is a loop")
		}
		adj[u] = append(adj[u], v)
		adj[v] = append(adj[v], u)
	}
	return adj, nil
}

func cutSize(side []int, edges [][2]int) int {
	c := 0
	for _, e := range edges {
		if side[e[0]] != side[e[1]] {
			c++
		}
	}
	return c
}

func parity(x int) int {
	p := 0
	for ; x > 0; x &= x - 1 {
		p ^= 1
	}
	return p
}

// MaxSat sets the variables 1, ..., n in turn by the method of conditional
// expectations, and a tie gives the value true. A clause is a list of
// literals: v stands for the variable v and -v for its negation. The
// variables of a clause must be distinct; an empty clause is allowed and
// is never satisfied. It returns the values (index 0 is unused) and the
// number of satisfied clauses. That number is at least the sum over the
// clauses C of 1 - 2^(-|C|), the mean for a uniform random assignment.
func MaxSat(n int, clauses [][]int) ([]bool, int, error) {
	if n < 0 {
		return nil, 0, errors.New("derandom: n < 0")
	}
	maxLen := 0
	for _, c := range clauses {
		seen := make(map[int]bool, len(c))
		for _, lit := range c {
			if lit == 0 || lit > n || lit < -n {
				return nil, 0, errors.New("derandom: a literal is out of range")
			}
			u := abs(lit)
			if seen[u] {
				return nil, 0, errors.New("derandom: a variable repeats in a clause")
			}
			seen[u] = true
		}
		maxLen = max(maxLen, len(c))
	}
	// region max-sat
	value := make([]bool, n+1)
	for v := 1; v <= n; v++ {
		// gain is 2^maxLen times E[X | v true] - E[X | v false].
		gain := new(big.Int)
		for _, c := range clauses {
			free, sat, sign := 0, false, 0
			for _, lit := range c {
				u := abs(lit)
				switch {
				case u == v:
					sign = lit / u
				case u > v:
					free++
				case (lit > 0) == value[u]:
					sat = true
				}
			}
			if sign != 0 && !sat {
				w := new(big.Int).Lsh(big.NewInt(1), uint(maxLen-free))
				if sign > 0 {
					gain.Add(gain, w)
				} else {
					gain.Sub(gain, w)
				}
			}
		}
		value[v] = gain.Sign() >= 0
	}
	// endregion
	return value, satisfied(value, clauses), nil
}

func satisfied(value []bool, clauses [][]int) int {
	s := 0
	for _, c := range clauses {
		for _, lit := range c {
			if (lit > 0) == value[abs(lit)] {
				s++
				break
			}
		}
	}
	return s
}

func abs(x int) int {
	if x < 0 {
		return -x
	}
	return x
}

// The owner of a point in a Maker-Breaker game.
const (
	Free = iota
	Maker
	Breaker
)

// BreakerMove returns the free point y with the largest weight, the sum
// of 2^(-f(A)) over the winning sets A that contain y and no point of
// Breaker, where f(A) is the number of free points of A. A tie goes to
// the smallest point, and the result is -1 if no point is free. The
// points of each set must be distinct and lie in [0, len(owner)).
func BreakerMove(owner []int, sets [][]int) (int, error) {
	maxLen, err := checkBoard(owner, sets)
	if err != nil {
		return 0, err
	}
	// region breaker
	weight := make([]*big.Int, len(owner))
	for y := range weight {
		weight[y] = new(big.Int)
	}
	for _, a := range sets {
		free, alive := 0, true
		for _, x := range a {
			alive = alive && owner[x] != Breaker
			if owner[x] == Free {
				free++
			}
		}
		if !alive || free == 0 {
			continue
		}
		w := new(big.Int).Lsh(big.NewInt(1), uint(maxLen-free))
		for _, x := range a {
			if owner[x] == Free {
				weight[x].Add(weight[x], w)
			}
		}
	}
	best := -1
	for y, o := range owner {
		if o == Free && (best < 0 || weight[y].Cmp(weight[best]) > 0) {
			best = y
		}
	}
	// endregion
	return best, nil
}

func checkBoard(owner []int, sets [][]int) (int, error) {
	for _, o := range owner {
		if o != Free && o != Maker && o != Breaker {
			return 0, errors.New("derandom: an owner is not Free, Maker or Breaker")
		}
	}
	maxLen := 0
	for _, a := range sets {
		seen := make(map[int]bool, len(a))
		for _, x := range a {
			if x < 0 || x >= len(owner) {
				return 0, errors.New("derandom: a point is out of range")
			}
			if seen[x] {
				return 0, errors.New("derandom: a point repeats in a set")
			}
			seen[x] = true
		}
		maxLen = max(maxLen, len(a))
	}
	return maxLen, nil
}

// PlayGame plays a Maker-Breaker game on the points 0, ..., points-1.
// Maker moves first, with the function maker, which gets a copy of the
// owners and must return a free point; Breaker moves by BreakerMove. The game ends
// when Maker owns all points of a winning set, or when no point is free.
// It returns true if Maker owns a whole winning set at the end.
func PlayGame(points int, sets [][]int, maker func(owner []int) int) (bool, error) {
	if points < 0 {
		return false, errors.New("derandom: points < 0")
	}
	if maker == nil {
		return false, errors.New("derandom: no Maker strategy")
	}
	owner := make([]int, points)
	if _, err := checkBoard(owner, sets); err != nil {
		return false, err
	}
	for turn := 0; ; turn++ {
		if makerWins(owner, sets) {
			return true, nil
		}
		if freeCount(owner) == 0 {
			return false, nil
		}
		if turn%2 == 0 {
			x := maker(append([]int(nil), owner...))
			if x < 0 || x >= points || owner[x] != Free {
				return false, errors.New("derandom: Maker chose a point that is not free")
			}
			owner[x] = Maker
		} else {
			y, err := BreakerMove(owner, sets)
			if err != nil {
				return false, err
			}
			owner[y] = Breaker
		}
	}
}

func makerWins(owner []int, sets [][]int) bool {
	for _, a := range sets {
		all := true
		for _, x := range a {
			all = all && owner[x] == Maker
		}
		if all {
			return true
		}
	}
	return false
}

func freeCount(owner []int) int {
	c := 0
	for _, o := range owner {
		if o == Free {
			c++
		}
	}
	return c
}

// PolySpace returns the sample space of the polynomials of degree less
// than k over the field of the p residues, for a prime p and 1 <= k <= p.
// Row r holds the values X_0, ..., X_{p-1} of the polynomial whose
// coefficients are the base-p digits of r. So for a uniform row the
// variables are k-wise independent, each uniform on [0, p). It refuses
// spaces with more than 2^20 rows.
func PolySpace(p, k int) ([][]int, error) {
	if !prime(p) {
		return nil, errors.New("derandom: p is not a prime")
	}
	if k < 1 || k > p {
		return nil, errors.New("derandom: k is not in [1, p]")
	}
	rows := 1
	for i := 0; i < k; i++ {
		if rows > (1<<20)/p {
			return nil, errors.New("derandom: more than 2^20 rows")
		}
		rows *= p
	}
	// region kwise-space
	space := make([][]int, rows)
	for r := range space {
		coef := make([]int, k)
		for j, q := 0, r; j < k; j++ {
			coef[j] = q % p
			q /= p
		}
		space[r] = make([]int, p)
		for x := 0; x < p; x++ {
			value := 0
			for j := k - 1; j >= 0; j-- {
				value = (value*x + coef[j]) % p
			}
			space[r][x] = value
		}
	}
	// endregion
	return space, nil
}

func prime(p int) bool {
	if p < 2 {
		return false
	}
	for d := 2; d*d <= p; d++ {
		if p%d == 0 {
			return false
		}
	}
	return true
}
