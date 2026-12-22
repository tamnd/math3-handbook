package grss

import (
	"errors"

	"github.com/tamnd/math3-handbook/examples/A10/grco"
)

// ErrAction says that the numbers do not define a semidirect product of
// cyclic groups of coprime orders.
var ErrAction = errors.New("grss: no semidirect product of coprime orders")

// Page returns the orders of the groups E_2^{p,q} = H^p(C_n, H^q(C_m, Z))
// for p, q <= top, for the semidirect product of C_m and C_n in which the
// generator of C_n acts on C_m as x -> ux. The orders m and n are coprime.
// The entry [p][q] is 1 for the zero group, and it is 0 for the group Z,
// which is at the place (0, 0) only.
func Page(m, n, u, top int) ([][]int, error) {
	u = (u%m + m) % m
	if gcd(m, n) != 1 || power(u, n, m) != 1%m {
		return nil, ErrAction
	}
	e := make([][]int, top+1)
	for p := range e {
		e[p] = make([]int, top+1)
		for q := range e[p] {
			e[p][q] = 1
			if q == 0 && p%2 == 0 && p > 0 {
				e[p][q] = n
			}
			// H^q(C_m, Z) is Z/m for even q > 0. The generator acts on
			// it as the inverse of u^k with q = 2k. The group generated
			// by u^k has the same invariants.
			if q%2 == 0 && q > 0 {
				e[p][q] = cyclic(p, n, m, power(u, q/2, m))
			}
		}
	}
	e[0][0] = 0
	return e, nil
}

// cyclic returns the order of H^p(C_n, Z/m), where the generator acts on
// Z/m as the unit v. It uses the periodic complex with the maps v-1 and
// 1 + v + ... + v^{n-1}.
func cyclic(p, n, m, v int) int {
	norm, x := 0, 1%m
	for range n {
		norm = (norm + x) % m
		x = x * v % m
	}
	fixed := gcd(v-1, m)   // the order of the kernel of v-1
	killed := gcd(norm, m) // the order of the kernel of the norm
	switch {
	case p == 0:
		return fixed
	case p%2 == 0:
		return fixed / (m / killed)
	default:
		return killed / (m / fixed)
	}
}

// Limit returns the orders of H^0, ..., H^top of the group with values in
// Z, from its second page. For coprime orders all differentials are 0. The
// first entry is 0, for the group Z.
func Limit(page [][]int) []int {
	order := make([]int, len(page))
	for n := range order {
		order[n] = 1
		for p := range n + 1 {
			order[n] *= page[p][n-p]
		}
	}
	return order
}

// Semidirect returns the table of the semidirect product that belongs to
// Page.
func Semidirect(m, n, u int) grco.Table {
	k := grco.Kernel{Add: grco.Cyclic(m), Act: make([][]int, n)}
	for g := range n {
		k.Act[g] = make([]int, m)
		for a := range m {
			k.Act[g][a] = power(u, g, m) * a % m
		}
	}
	return grco.Extension(grco.Cyclic(n), k, func(int, int) int { return 0 })
}

func power(u, k, m int) int {
	x := 1 % m
	for range k {
		x = x * u % m
	}
	return x
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return max(a, -a)
}
