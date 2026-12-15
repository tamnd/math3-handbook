package permutations

// FallingFactorial returns n(n-1)...(n-k+1), the number of injections from a k-set to an n-set.
func FallingFactorial(n, k int) int {
	p := 1
	for i := 0; i < k; i++ {
		p *= n - i
	}
	return p
}

// Factorial returns n!.
func Factorial(n int) int { return FallingFactorial(n, n) }

// Binomial returns the number of k-subsets of an n-set. Each step of the loop is exact: after step i the value is
// the number of i-subsets of an (n-k+i)-set, an integer.
func Binomial(n, k int) int {
	if k < 0 || k > n {
		return 0
	}
	if k > n-k {
		k = n - k
	}
	b := 1
	for i := 1; i <= k; i++ {
		b = b * (n - k + i) / i
	}
	return b
}

// Multinomial returns n!/(k1! k2! ... km!) with n = k1 + ... + km, as a product of binomial coefficients.
func Multinomial(ks ...int) int {
	m, n := 1, 0
	for _, k := range ks {
		n += k
		m *= Binomial(n, k)
	}
	return m
}

// Necklaces counts the words of length n over k letters up to rotation, by brute force: it counts the words that
// are the least of their rotations in lexicographic order.
func Necklaces(n, k int) int {
	w := make([]int, n)
	count := 0
	for {
		least := true
		for r := 1; r < n && least; r++ {
			for i := 0; i < n; i++ {
				x, y := w[(i+r)%n], w[i]
				if x != y {
					least = x > y
					break
				}
			}
		}
		if least {
			count++
		}
		i := n - 1
		for i >= 0 && w[i] == k-1 {
			w[i] = 0
			i--
		}
		if i < 0 {
			return count
		}
		w[i]++
	}
}
