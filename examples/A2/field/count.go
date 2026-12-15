package field

import "fmt"

// GaussianBinomial returns the number of subspaces of dimension k in F_q^n,
// the product of (q^n - q^i) / (q^k - q^i) for i = 0, ..., k - 1.
func GaussianBinomial(n, k int, q int64) int64 {
	if k < 0 || k > n {
		return 0
	}
	// region gaussian
	num, den := int64(1), int64(1)
	qn, qk, qi := pow(q, n), pow(q, k), int64(1)
	for i := 0; i < k; i++ {
		num *= qn - qi // choices for the next vector of a basis of the subspace
		den *= qk - qi // bases of one subspace of dimension k
		qi *= q
	}
	return num / den
	// endregion
}

func pow(q int64, n int) int64 {
	r := int64(1)
	for ; n > 0; n-- {
		r *= q
	}
	return r
}

// CountSubspaces counts the subspaces of dimension k in F_p^n by brute
// force: it runs over every list of k vectors, keeps the lists of rank k,
// and counts the different reduced row echelon forms. Two lists span the
// same subspace exactly when they have the same reduced form, so the count
// is the number of subspaces. It costs p^(nk) eliminations, so it is only
// for small p, n and k.
func CountSubspaces(p int64, n, k int) int {
	f, err := NewFp(p)
	if err != nil {
		panic(err)
	}
	// region count
	seen := map[string]bool{}
	total := pow(p, n*k) // the number of lists of k vectors in F_p^n
	for code := int64(0); code < total; code++ {
		a := make([][]int64, k)
		c := code
		for i := range a { // read the list from the digits of code in base p
			a[i] = make([]int64, n)
			for j := range a[i] {
				a[i][j] = c % p
				c /= p
			}
		}
		r, piv := RREF[int64](f, a)
		if len(piv) == k {
			seen[fmt.Sprint(r)] = true
		}
	}
	return len(seen)
	// endregion
}
