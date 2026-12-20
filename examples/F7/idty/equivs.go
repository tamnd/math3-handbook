package idty

// region idty-equivs
// A Map from Fin n to Fin m is the list of its values f(0), ..., f(n-1).
type Map []int

// Maps lists the m^n maps from Fin n to Fin m in lexicographic order.
func Maps(n, m int) []Map {
	out := []Map{{}}
	for i := 0; i < n; i++ {
		var next []Map
		for _, f := range out {
			for v := 0; v < m; v++ {
				next = append(next, append(append(Map{}, f...), v))
			}
		}
		out = next
	}
	return out
}

// left tells if g ∘ f is the identity of Fin n.
func left(g, f Map) bool {
	for i, v := range f {
		if g[v] != i {
			return false
		}
	}
	return true
}

// BiInvertible tells if f : Fin n → Fin m has a map g with g ∘ f = id and
// a map h with f ∘ h = id, by a search through all maps Fin m → Fin n.
func BiInvertible(f Map, n, m int) (hasG, hasH bool) {
	for _, g := range Maps(m, n) {
		if left(g, f) {
			hasG = true
		}
		if left(f, g) {
			hasH = true
		}
	}
	return hasG, hasH
}

// Equivs lists the bi-invertible maps from Fin n to Fin m.
func Equivs(n, m int) []Map {
	var out []Map
	for _, f := range Maps(n, m) {
		if g, h := BiInvertible(f, n, m); g && h {
			out = append(out, f)
		}
	}
	return out
}

// endregion
