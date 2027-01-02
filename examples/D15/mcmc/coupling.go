package mcmc

import (
	"math/big"
)

// Outcome is one outcome of a coupled step, with its probability.
type Outcome struct {
	X, Y []int
	P    *big.Rat
}

// region colouring-coupling

// ColouringCoupling returns the exact joint law of one coupled step of the chain GlauberColouring on all
// colourings, from two colourings x and y that differ only at the vertex v, as in the proof of Levin, Peres and
// Wilmer. Both copies update the same vertex w. If w is not a neighbour of v, both draw the same colour from
// A_w(x) = A_w(y). If w is a neighbour of v, let the copy with the smaller set A_w be the first one, called x in the
// comments: a colour U is drawn uniformly from A_w(y) and given to y; x gets U if U is not x(v); if U = x(v), x gets
// y(v) when the two sets have the same size, and a fresh uniform colour of A_w(x) otherwise.
func ColouringCoupling(g *Graph, q int, x, y []int, v int) []Outcome {
	var out []Outcome
	pw := big.NewRat(1, int64(g.N))
	set := func(z []int, w, c int) []int {
		z2 := append([]int(nil), z...)
		z2[w] = c
		return z2
	}
	for w := 0; w < g.N; w++ {
		if w == v || !g.Adjacent(v, w) {
			a := Allowed(g, q, x, w)
			for _, c := range a {
				p := new(big.Rat).Mul(pw, big.NewRat(1, int64(len(a))))
				out = append(out, Outcome{set(x, w, c), set(y, w, c), p})
			}
			continue
		}
		sx, sy, swap := x, y, false
		if len(Allowed(g, q, x, w)) > len(Allowed(g, q, y, w)) {
			sx, sy, swap = y, x, true
		}
		ax, ay := Allowed(g, q, sx, w), Allowed(g, q, sy, w)
		for _, u := range ay {
			pu := new(big.Rat).Mul(pw, big.NewRat(1, int64(len(ay))))
			var pairs [][2]int
			var probs []*big.Rat
			switch {
			case u != sx[v]:
				pairs, probs = [][2]int{{u, u}}, []*big.Rat{pu}
			case len(ax) == len(ay):
				pairs, probs = [][2]int{{sy[v], u}}, []*big.Rat{pu}
			default:
				for _, c := range ax {
					pairs = append(pairs, [2]int{c, u})
					probs = append(probs, new(big.Rat).Mul(pu, big.NewRat(1, int64(len(ax)))))
				}
			}
			for k, pr := range pairs {
				nx, ny := set(sx, w, pr[0]), set(sy, w, pr[1])
				if swap {
					nx, ny = ny, nx
				}
				out = append(out, Outcome{nx, ny, probs[k]})
			}
		}
	}
	return out
}

// endregion

// Hamming returns the number of vertices where x and y differ.
func Hamming(x, y []int) int {
	d := 0
	for i := range x {
		if x[i] != y[i] {
			d++
		}
	}
	return d
}

// CheckCoupling checks that the two marginals of the outcomes are the rows of c at the states i and j, where
// index gives the number of a state from its code in base q. It returns the expected Hamming distance after the
// step and whether the marginals are right.
func CheckCoupling(c *Chain, out []Outcome, i, j int, index map[int]int, q int) (*big.Rat, bool) {
	mx, my := map[int]*big.Rat{}, map[int]*big.Rat{}
	e := new(big.Rat)
	for _, o := range out {
		for _, t := range []struct {
			m map[int]*big.Rat
			z []int
		}{{mx, o.X}, {my, o.Y}} {
			k := index[Code(t.z, q)]
			if t.m[k] == nil {
				t.m[k] = new(big.Rat)
			}
			t.m[k].Add(t.m[k], o.P)
		}
		e.Add(e, new(big.Rat).Mul(o.P, big.NewRat(int64(Hamming(o.X, o.Y)), 1)))
	}
	ok := true
	for _, t := range []struct {
		m map[int]*big.Rat
		s int
	}{{mx, i}, {my, j}} {
		if len(t.m) != len(c.Rows[t.s]) {
			ok = false
		}
		for _, en := range c.Rows[t.s] {
			p := t.m[en.To]
			if p == nil || p.Cmp(new(big.Rat).SetFrac(en.Num, c.Den)) != 0 {
				ok = false
			}
		}
	}
	return e, ok
}

// HardcoreCoupling returns the joint law of one coupled step of Glauber dynamics for the hardcore model from the
// sets x and y = x with v added: the same vertex and the same coin in both copies. Sets are given as 0/1 vectors.
func HardcoreCoupling(g *Graph, lambda *big.Rat, x, y []int) []Outcome {
	one := big.NewRat(1, 1)
	pOcc := new(big.Rat).Quo(lambda, new(big.Rat).Add(one, lambda))
	pEmp := new(big.Rat).Sub(one, pOcc)
	pw := big.NewRat(1, int64(g.N))
	var out []Outcome
	upd := func(z []int, w int, occ bool) []int {
		z2 := append([]int(nil), z...)
		z2[w] = 0
		if occ {
			for _, u := range g.Adj[w] {
				if z[u] == 1 {
					return z2
				}
			}
			z2[w] = 1
		}
		return z2
	}
	for w := 0; w < g.N; w++ {
		out = append(out, Outcome{upd(x, w, true), upd(y, w, true), new(big.Rat).Mul(pw, pOcc)})
		out = append(out, Outcome{upd(x, w, false), upd(y, w, false), new(big.Rat).Mul(pw, pEmp)})
	}
	return out
}
