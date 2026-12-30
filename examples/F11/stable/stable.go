// Package stable has the program of F11 Chapter 10. It holds the groups pi_k(S^n) of the spheres for 1 <= k <= 8 and
// 1 <= n <= 6, as Toda computed them for spaces, and checks the pattern of the Freudenthal suspension theorem in the
// table: one step along a stem keeps the group when k <= 2n - 2. A finite model shows examples. It proves no theorem
// of type theory.
package stable

// region table
// MaxK and MaxN bound the table: it has pi_k(S^n) for 1 <= k <= MaxK and 1 <= n <= MaxN.
const (
	MaxK = 8
	MaxN = 6
)

// table[n-1][k-1] is the name of pi_k(S^n). The groups are the classical groups of the spheres as spaces, from Toda
// (1962) and Table 8.1 of the book of 2013. "Z/2^2" is the product of two copies of Z/2.
var table = [MaxN][MaxK]string{
	{"Z", "0", "0", "0", "0", "0", "0", "0"},
	{"0", "Z", "Z", "Z/2", "Z/2", "Z/12", "Z/2", "Z/2"},
	{"0", "0", "Z", "Z/2", "Z/2", "Z/12", "Z/2", "Z/2"},
	{"0", "0", "0", "Z", "Z/2", "Z/2", "Z x Z/12", "Z/2^2"},
	{"0", "0", "0", "0", "Z", "Z/2", "Z/2", "Z/24"},
	{"0", "0", "0", "0", "0", "Z", "Z/2", "Z/2"},
}

// Group returns the name of pi_k(S^n), and false when the place is outside the table.
func Group(n, k int) (string, bool) {
	if n < 1 || n > MaxN || k < 1 || k > MaxK {
		return "", false
	}
	return table[n-1][k-1], true
}

// endregion

// RangeEnd returns 2n - 2, the last k for which part 1 of thm:freu-spheres gives an isomorphism
// pi_k(S^n) -> pi_{k+1}(S^{n+1}).
func RangeEnd(n int) int { return 2*n - 2 }

// Place is a place (n, k) of the table.
type Place struct{ N, K int }

// region agree
// StablePlaces returns the places (n, k) with 1 <= k <= 2n - 2 for which both pi_k(S^n) and pi_{k+1}(S^{n+1}) are
// in the table, and reports whether the two groups have the same name at each of them.
func StablePlaces() (places []Place, agree bool) {
	agree = true
	for n := 1; n < MaxN; n++ {
		for k := 1; k <= RangeEnd(n) && k < MaxK; k++ {
			places = append(places, Place{n, k})
			a, _ := Group(n, k)
			b, _ := Group(n+1, k+1)
			if a != b {
				agree = false
			}
		}
	}
	return places, agree
}

// endregion

// region changes
// Changes returns, for the stem s, the n with 1 <= n < MaxN for which pi_{n+s}(S^n) and pi_{n+1+s}(S^{n+1}) are
// both in the table and have different names.
func Changes(s int) []int {
	var out []int
	for n := 1; n < MaxN; n++ {
		a, ok1 := Group(n, n+s)
		b, ok2 := Group(n+1, n+1+s)
		if ok1 && ok2 && a != b {
			out = append(out, n)
		}
	}
	return out
}

// endregion
