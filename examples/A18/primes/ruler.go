package primes

// Ruler returns the first n letters of the ruler word w = x_0 x_1 x_0 x_2 x_0 x_1 x_0 x_3 ..., as letter indices.
// The letter in place i = 1, 2, 3, ... is x_v, where 2^v is the largest power of 2 that divides i.
func Ruler(n int) []int {
	w := make([]int, n)
	for i := 1; i <= n; i++ {
		v := 0
		for (i>>v)&1 == 0 {
			v++
		}
		w[i-1] = v
	}
	return w
}

// LongestFactorBelow returns the length of the longest block of consecutive places of w whose letters are all
// x_0, ..., x_m.
func LongestFactorBelow(w []int, m int) int {
	best, run := 0, 0
	for _, x := range w {
		if x <= m {
			run++
			best = max(best, run)
		} else {
			run = 0
		}
	}
	return best
}

func occursAt(w, u []int, s int) bool {
	if s < 0 || s+len(u) > len(w) {
		return false
	}
	for i, x := range u {
		if w[s+i] != x {
			return false
		}
	}
	return true
}

// PeriodicOccurrences checks, for every factor u of length at most maxLen that starts in the first n places of w,
// that u also starts at s + j 2^M for every j with s + j 2^M + len(u) <= len(w), where s is the first start of u
// and M is one more than the largest letter of u. It returns the number of factors checked and the first failure.
func PeriodicOccurrences(w []int, n, maxLen int) (checked int, bad []int) {
	seen := map[string]bool{}
	for s := 0; s < n; s++ {
		for l := 1; l <= maxLen && s+l <= len(w); l++ {
			u := w[s : s+l]
			key := string(rune(l)) + fmtWord(u)
			if seen[key] {
				continue
			}
			seen[key] = true
			checked++
			m := 0
			for _, x := range u {
				m = max(m, x)
			}
			period := 1 << (m + 1)
			for t := s; t+l <= len(w); t += period {
				if !occursAt(w, u, t) {
					return checked, u
				}
			}
		}
	}
	return checked, nil
}

func fmtWord(u []int) string {
	b := make([]rune, len(u))
	for i, x := range u {
		b[i] = rune('a' + x)
	}
	return string(b)
}
