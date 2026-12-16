package smith

import (
	"math/big"
	"sort"
)

// Structure describes Z^n / A Z^k: it is Z^Free plus the cyclic groups
// Z/(d) for the invariant factors d, which are greater than 1 and divide one
// another in turn. Each elementary divisor is a prime power p^e, listed as
// the pair (p, e).
type Structure struct {
	Free       int
	Invariant  []*big.Int
	Elementary [][2]*big.Int
}

// region structure
// StructureOf reads the structure of Z^n / A Z^k from the Smith form of A.
func StructureOf(a [][]int64) Structure {
	n := len(a)
	s := Smith[*big.Int](Int{}, Ints(a))
	st := Structure{Free: n - s.Rank}
	for _, d := range s.Diagonal() {
		if d.Cmp(big.NewInt(1)) == 0 {
			continue // Z/(1) = 0 adds nothing
		}
		st.Invariant = append(st.Invariant, d)
		for _, pe := range primePowers(d) {
			st.Elementary = append(st.Elementary, pe)
		}
	}
	sort.Slice(st.Elementary, func(i, j int) bool {
		x, y := st.Elementary[i], st.Elementary[j]
		if c := x[0].Cmp(y[0]); c != 0 {
			return c < 0
		}
		return x[1].Cmp(y[1]) < 0
	})
	return st
}

// primePowers splits d > 1 into the prime powers p^e of the Chinese
// remainder theorem, by trial division.
func primePowers(d *big.Int) [][2]*big.Int {
	var out [][2]*big.Int
	m := new(big.Int).Set(d)
	for p := big.NewInt(2); new(big.Int).Mul(p, p).Cmp(m) <= 0; p = new(big.Int).Add(p, big.NewInt(1)) {
		e := 0
		for new(big.Int).Mod(m, p).Sign() == 0 {
			m.Quo(m, p)
			e++
		}
		if e > 0 {
			out = append(out, [2]*big.Int{new(big.Int).Set(p), big.NewInt(int64(e))})
		}
	}
	if m.Cmp(big.NewInt(1)) > 0 {
		out = append(out, [2]*big.Int{m, big.NewInt(1)})
	}
	return out
}

// endregion

// MinorGCD returns the gcd of all j by j minors of a matrix of integers, and
// 0 when they are all zero. It takes time exponential in the size, so it
// serves the tests and small examples only.
func MinorGCD(a [][]int64, j int) *big.Int {
	m := Ints(a)
	g := new(big.Int)
	rows := subsets(len(a), j)
	cols := subsets(len(a[0]), j)
	for _, r := range rows {
		for _, c := range cols {
			sub := make([][]*big.Int, j)
			for x, i := range r {
				sub[x] = make([]*big.Int, j)
				for y, l := range c {
					sub[x][y] = m[i][l]
				}
			}
			g.GCD(nil, nil, g, new(big.Int).Abs(Det[*big.Int](Int{}, sub)))
		}
	}
	return g
}

func subsets(n, j int) [][]int {
	var out [][]int
	var rec func(start int, cur []int)
	rec = func(start int, cur []int) {
		if len(cur) == j {
			out = append(out, append([]int(nil), cur...))
			return
		}
		for i := start; i < n; i++ {
			rec(i+1, append(cur, i))
		}
	}
	rec(0, nil)
	return out
}
