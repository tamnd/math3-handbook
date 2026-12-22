package roots

import (
	"fmt"
	"math/big"
	"sync"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A9/algebras"
	"github.com/tamnd/math3-handbook/examples/A9/casimir"
)

type entry struct {
	name  string
	l     algebras.Algebra
	diag  [][]int
	count int
	roots []Root
}

// table lists the classical algebras of rank at most 4, with their roots.
var table = sync.OnceValue(func() []entry {
	var out []entry
	put := func(name string, count int, l algebras.Algebra, d [][]int) {
		rs, err := Roots(l, d)
		if err != nil {
			panic(name + ": " + err.Error())
		}
		out = append(out, entry{name, l, d, count, rs})
	}
	for n := 1; n <= 4; n++ {
		l, d := SL(n + 1)
		put(fmt.Sprintf("sl_%d", n+1), n*(n+1), l, d)
		l, d = SO(2*n + 1)
		put(fmt.Sprintf("so_%d", 2*n+1), 2*n*n, l, d)
		l, d = SP(n)
		put(fmt.Sprintf("sp_%d", 2*n), 2*n*n, l, d)
		if n >= 2 {
			l, d = SO(2 * n)
			put(fmt.Sprintf("so_%d", 2*n), 2*n*(n-1), l, d)
		}
	}
	return out
})

func weights(rs []Root) []Weight {
	var ws []Weight
	for _, r := range rs {
		ws = append(ws, r.Weight)
	}
	return ws
}

func TestClassical(t *testing.T) {
	seen := map[string]int{}
	for _, c := range table() {
		rs := c.roots
		seen[c.name] = len(rs)
		if len(rs) != c.count {
			t.Errorf("%s has %d roots, want %d", c.name, len(rs), c.count)
		}
		if len(c.diag)+len(rs) != c.l.Dim() {
			t.Errorf("%s: rank + roots = %d, dimension %d", c.name, len(c.diag)+len(rs), c.l.Dim())
		}
		zero := Weights(c.l, c.diag)[make(Weight, len(c.diag)).key()]
		if len(zero.Basis) != len(c.diag) {
			t.Errorf("%s: the centralizer has dimension %d", c.name, len(zero.Basis))
		}
		phi := SetOf(weights(rs))
		for _, a := range rs {
			for _, b := range rs {
				if b.Weight.key() == a.Weight.key() || b.Weight.key() == a.Weight.Neg().key() {
					continue
				}
				r, q := String(phi, b.Weight, a.Weight)
				if p := Pair(b, a); p.Cmp(big.NewRat(int64(r-q), 1)) != 0 {
					t.Errorf("%s: beta(h_alpha) = %v, r - q = %d", c.name, p, r-q)
				}
				if r+q > 3 {
					t.Errorf("%s: a string of length %d", c.name, r+q+1)
				}
				// [L_alpha, L_beta] = L_(alpha + beta)
				if phi[a.Weight.plus(b.Weight, 1).key()] == algebras.IsZero(algebras.Bracket(a.E, b.E)) {
					t.Errorf("%s: the bracket of two root spaces is wrong", c.name)
				}
			}
		}
	}
	for name, n := range map[string]int{"sl_3": 6, "so_5": 8, "sp_4": 8, "sp_6": 18, "so_8": 24, "so_3": 2, "sp_2": 2, "so_4": 4} {
		if seen[name] != n {
			t.Errorf("%s: %d roots, want %d", name, seen[name], n)
		}
	}
}

// form returns the inner product of two weights on H* that the Killing form gives, where q is the inverse of the
// matrix of the Killing form on H.
func form(q algebras.Matrix, a, b Weight) *big.Rat {
	s := new(big.Rat)
	for i := range a {
		for j := range b {
			s.Add(s, new(big.Rat).Mul(q[i][j], big.NewRat(int64(a[i]*b[j]), 1)))
		}
	}
	return s
}

func TestLengths(t *testing.T) {
	want := map[string][]string{
		"sl_2": {"1/2"}, "sl_3": {"1/3"}, "sl_4": {"1/4"}, "sl_5": {"1/5"}, "so_3": {"1/2"}, "so_4": {"1/2"},
		"so_5": {"1/6", "1/3"}, "sp_4": {"1/6", "1/3"}, "sp_2": {"1/2"}, "so_8": {"1/6"},
	}
	for _, c := range table() {
		rs := c.roots
		if c.l.Dim() > 28 {
			continue // so_9 and sp_8 take long
		}
		g := Gram(rs, len(c.diag))
		q, err := casimir.Dual(g)
		if err != nil {
			t.Fatal(c.name, err)
		}
		// Gram agrees with the trace of ad a_i ad a_j
		for i := range c.diag {
			if c.l.Dim() > 21 {
				break // the traces of the large algebras take long
			}
			for j := range c.diag {
				k := algebras.TraceOfProduct(c.l.Ad(diagonal(c.diag[i])), c.l.Ad(diagonal(c.diag[j])))
				if k.Cmp(g[i][j]) != 0 {
					t.Errorf("%s: kappa(a_%d, a_%d) = %v, sum over roots %v", c.name, i, j, k, g[i][j])
				}
			}
		}
		lengths := map[string]bool{}
		for _, r := range rs {
			lengths[form(q, r.Weight, r.Weight).RatString()] = true
			for _, s := range rs {
				// 2 (beta, alpha) / (alpha, alpha) = beta(h_alpha)
				x := form(q, s.Weight, r.Weight)
				x.Quo(x.Mul(x, big.NewRat(2, 1)), form(q, r.Weight, r.Weight))
				if x.Cmp(Pair(s, r)) != 0 {
					t.Errorf("%s: the coroot is wrong", c.name)
				}
			}
		}
		if w, ok := want[c.name]; ok {
			if len(w) != len(lengths) {
				t.Errorf("%s: lengths %v", c.name, lengths)
			}
			for _, x := range w {
				if !lengths[x] {
					t.Errorf("%s: no root with (alpha, alpha) = %s in %v", c.name, x, lengths)
				}
			}
		}
	}
}

func diagonal(a []int) algebras.Matrix {
	m := algebras.Zero(len(a), len(a))
	for i, x := range a {
		m[i][i].SetInt64(int64(x))
	}
	return m
}

func TestSO2(t *testing.T) {
	l, d := SO(2)
	rs, err := Roots(l, d)
	if err != nil || len(rs) != 0 || l.Dim() != 1 {
		t.Errorf("so_2: dimension %d, roots %v, error %v", l.Dim(), rs, err)
	}
}

func TestG2Strings(t *testing.T) {
	var ws []Weight
	for _, r := range algebras.CartanG2.Roots() {
		ws = append(ws, Weight(r))
	}
	if len(ws) != 12 {
		t.Fatalf("G_2 has %d roots", len(ws))
	}
	phi := SetOf(ws)
	longest := 0
	for _, a := range ws {
		count := map[int]int{}
		for _, b := range ws {
			if b.key() == a.key() || b.key() == a.Neg().key() {
				continue
			}
			r, q := String(phi, b, a)
			if q == 0 {
				count[r+1]++
			}
			longest = max(longest, r+q+1)
		}
		short := algebras.CartanG2.Inner(a, a).Cmp(big.NewRat(1, 1)) == 0
		want := map[int]int{1: 2, 4: 2} // through a short root
		if !short {
			want = map[int]int{1: 2, 2: 4}
		}
		if fmt.Sprint(count) != fmt.Sprint(want) {
			t.Errorf("strings along %v: %v, want %v", a, count, want)
		}
	}
	if longest != 4 {
		t.Errorf("the longest string has length %d", longest)
	}
	if r, q := String(phi, Weight{0, 1}, Weight{1, 0}); r != 0 || q != 3 {
		t.Errorf("the string of alpha_2: r = %d, q = %d", r, q)
	}
}

// TestPrint prints the coroots of so_5 and sp_4, which the solution of the exercise shows.
func TestPrint(t *testing.T) {
	for _, m := range []string{"so_5", "sp_4"} {
		for _, c := range table() {
			if c.name != m {
				continue
			}
			rs := c.roots
			for _, r := range rs {
				var h []string
				for _, x := range r.Coroot {
					h = append(h, x.RatString())
				}
				t.Log(m, r.Weight, h)
			}
		}
	}
}
