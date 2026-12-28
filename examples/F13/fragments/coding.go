package fragments

// Beta is the number at place i in the sequence with the code c, d.
func Beta(c, d, i int) int { return c % (1 + (i+1)*d) }

// Codes corrects one place after the other, as in the proof of the coding
// lemma, and returns c after each place. The number d must be large enough:
// no two of the divisors may have a common factor.
func Codes(values []int, d int) []int {
	var cs []int
	c, all := 0, 1
	for i, v := range values {
		m := 1 + (i+1)*d
		must(v < m && gcd(all, m) == 1, "d = %d is too small at place %d", d, i)
		for c%m != v {
			c += all
		}
		all *= m
		cs = append(cs, c)
	}
	return cs
}

func gcd(a, b int) int {
	for b > 0 {
		a, b = b, a%b
	}
	return a
}
