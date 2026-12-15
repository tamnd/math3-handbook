package enumerate

// DivisorCountSum returns d(1) + ... + d(n), where d(k) is the number of positive divisors of k,
// counted row by row: for each k, the divisors j of k.
func DivisorCountSum(n int) int {
	total := 0
	for k := 1; k <= n; k++ {
		for j := 1; j <= k; j++ {
			if k%j == 0 {
				total++
			}
		}
	}
	return total
}

// FloorSum returns n/1 + n/2 + ... + n/n with integer division, the same count taken column by
// column: for each j, the multiples of j up to n (thm:double-counting).
func FloorSum(n int) int {
	total := 0
	for j := 1; j <= n; j++ {
		total += n / j
	}
	return total
}
