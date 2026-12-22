package exto

// Extension is the extension of Z/M by Z/N with the group
// E = <u, e | N u = 0, M e = K u>. The element y e + x u is the pair (y, x)
// with 0 <= y < M and 0 <= x < N.
type Extension struct{ M, N, K int }

// region baer
// Add returns the sum of two elements of E, with the carry M e = K u.
func (e Extension) Add(a, b [2]int) [2]int {
	y, x := a[0]+b[0], a[1]+b[1]
	if y >= e.M {
		y, x = y-e.M, x+e.K
	}
	return [2]int{y, x % e.N}
}

// BaerSum returns the K of the Baer sum of e and f, which have the same M > 1
// and the same N. A pair (a, b) with a[0] = b[0] is an element of the sum.
func BaerSum(e, f Extension) int {
	var a, b [2]int
	for range e.M {
		a, b = e.Add(a, [2]int{1, 0}), f.Add(b, [2]int{1, 0})
		a, b[1] = e.Add(a, [2]int{0, b[1]}), 0 // (a, b + x u) ~ (a + x u, b)
	}
	return a[1]
}

// endregion

// Equivalent reports whether some isomorphism of the groups is the identity
// on Z/N and on Z/M. It must send e to e + t u, so it exists when
// e.K + e.M t = f.K in Z/N for some t.
func Equivalent(e, f Extension) bool {
	for t := range e.N {
		if (e.K+e.M*t-f.K)%e.N == 0 {
			return true
		}
	}
	return false
}
