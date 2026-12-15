package qres

// Jacobi returns the Jacobi symbol (a/n) for an odd n > 0, computed with
// quadratic reciprocity and without factoring, for Chapter 4 of T1.
func Jacobi(a, n uint64) int {
	// region jacobi
	a %= n
	t := 1
	for a != 0 {
		for a%2 == 0 {
			a /= 2
			if r := n % 8; r == 3 || r == 5 {
				t = -t // (2/n) = -1
			}
		}
		a, n = n, a // reciprocity
		if a%4 == 3 && n%4 == 3 {
			t = -t
		}
		a %= n
	}
	if n == 1 {
		return t
	}
	return 0 // gcd(a, n) > 1
	// endregion
}
