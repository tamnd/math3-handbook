package finitetopos

import "sort"

// A finite set with a permutation is a list sigma, where sigma[x] is the
// image of x.

// Cycles returns the lengths of the cycles of sigma in increasing order.
func Cycles(sigma []int) []int {
	seen := make([]bool, len(sigma))
	var out []int
	for x := range sigma {
		if seen[x] {
			continue
		}
		n := 0
		for y := x; !seen[y]; y = sigma[y] {
			seen[y] = true
			n++
		}
		out = append(out, n)
	}
	sort.Ints(out)
	return out
}

// Cycle returns the cycle of length n: x goes to x + 1 mod n.
func Cycle(n int) []int {
	out := make([]int, n)
	for x := range out {
		out[x] = (x + 1) % n
	}
	return out
}

// region perm
// PowerPerm returns the permutation S -> sigma(S) of the subsets of the
// set of sigma, coded as bit masks. With the relation ∈, it is the power
// object of sigma in the topos of finite sets with a permutation.
func PowerPerm(sigma []int) []int {
	out := make([]int, 1<<len(sigma))
	for S := range out {
		for x, y := range sigma {
			if S>>x&1 == 1 {
				out[S] |= 1 << y
			}
		}
	}
	return out
}

// endregion perm

// ExpPerm returns the permutation h -> tau h sigma^{-1} of the functions
// from the set of sigma to the set of tau. The function h is coded as the
// number with the digits h(0), h(1), ... in base len(tau).
func ExpPerm(sigma, tau []int) []int {
	n, m := len(sigma), len(tau)
	inv := make([]int, n)
	for x, y := range sigma {
		inv[y] = x
	}
	out := make([]int, pow(m, n))
	for code := range out {
		h := make([]int, n)
		for x, c := 0, code; x < n; x, c = x+1, c/m {
			h[x] = c % m
		}
		image, place := 0, 1
		for x := 0; x < n; x++ {
			image += tau[h[inv[x]]] * place
			place *= m
		}
		out[code] = image
	}
	return out
}

// EquivariantMaps counts the functions h with h sigma = tau h.
func EquivariantMaps(sigma, tau []int) int {
	count := 0
	for code := 0; code < pow(len(tau), len(sigma)); code++ {
		h := make([]int, len(sigma))
		for x, c := 0, code; x < len(sigma); x, c = x+1, c/len(tau) {
			h[x] = c % len(tau)
		}
		ok := true
		for x := range sigma {
			if h[sigma[x]] != tau[h[x]] {
				ok = false
			}
		}
		if ok {
			count++
		}
	}
	return count
}
