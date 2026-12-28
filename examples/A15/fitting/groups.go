package fitting

import (
	"strings"

	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

// Parse builds the group of permutations of n points with the generators
// that gens gives in cycles, separated by semicolons.
func Parse(n int, gens string) *Group {
	var ps []perm.Perm
	for _, s := range strings.Split(gens, ";") {
		ps = append(ps, perm.MustParse(strings.TrimSpace(s), n))
	}
	return New(n, ps)
}

// A Mat is a 2 by 2 matrix, its rows one after the other.
type Mat [4]int

func (a Mat) mul(b Mat, p int) Mat {
	return Mat{(a[0]*b[0] + a[1]*b[2]) % p, (a[0]*b[1] + a[1]*b[3]) % p,
		(a[2]*b[0] + a[3]*b[2]) % p, (a[2]*b[1] + a[3]*b[3]) % p}
}

// Linear returns the action of the matrices on the p^2-1 vectors that are
// not 0, for the field with p elements.
func Linear(p int, ms ...Mat) *Group {
	var gens []perm.Perm
	for _, m := range ms {
		g := make(perm.Perm, p*p-1)
		for v := 1; v < p*p; v++ {
			x, y := v/p, v%p
			g[v-1] = (m[0]*x+m[1]*y)%p*p + (m[2]*x+m[3]*y)%p - 1
		}
		gens = append(gens, g)
	}
	return New(p*p-1, gens)
}

// The two elementary matrices generate SL_2(p).
var (
	upper = Mat{1, 1, 0, 1}
	lower = Mat{1, 0, 1, 1}
)

// CentralProduct returns the group of the maps X -> AXB^{-1} on SL_2(5), for
// A and B in SL_2(5). It has two components SL_2(5) with a common center.
func CentralProduct() *Group {
	list := []Mat{{1, 0, 0, 1}}
	at := map[Mat]int{list[0]: 0}
	for k := 0; k < len(list); k++ {
		for _, m := range []Mat{upper, lower} {
			if x := m.mul(list[k], 5); at[x] == 0 && x != list[0] {
				at[x] = len(list)
				list = append(list, x)
			}
		}
	}
	var gens []perm.Perm
	for _, m := range []Mat{upper, lower} {
		left, right := make(perm.Perm, len(list)), make(perm.Perm, len(list))
		for i, x := range list {
			left[i], right[at[x.mul(m, 5)]] = at[m.mul(x, 5)], i
		}
		gens = append(gens, left, right)
	}
	return New(len(list), gens)
}
