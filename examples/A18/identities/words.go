package identities

import (
	"sort"
	"strings"
)

// Words are strings of letters; the order of the letters is the order of the bytes, so a < b < c.

// DegLexLess reports whether u comes before v when words are ordered first by length and then by letters.
func DegLexLess(u, v string) bool {
	if len(u) != len(v) {
		return len(u) < len(v)
	}
	return u < v
}

// Factors returns the distinct factors of length j of w, in decreasing order.
func Factors(w string, j int) []string {
	seen := map[string]bool{}
	for i := 0; i+j <= len(w); i++ {
		seen[w[i:i+j]] = true
	}
	out := make([]string, 0, len(seen))
	for f := range seen {
		out = append(out, f)
	}
	sort.Sort(sort.Reverse(sort.StringSlice(out)))
	return out
}

// Complexity returns the number of distinct factors of length j of w.
func Complexity(w string, j int) int { return len(Factors(w, j)) }

// Divisible reports whether the blocks U_1, ..., U_d are nonempty and every order of them other than the identity
// gives a word that comes before U_1 ... U_d. All these words have the same length, so the order is that of letters.
func Divisible(blocks []string) bool {
	for _, b := range blocks {
		if b == "" {
			return false
		}
	}
	w := strings.Join(blocks, "")
	for _, tau := range Perms(len(blocks))[1:] {
		var s strings.Builder
		for _, i := range tau {
			s.WriteString(blocks[i])
		}
		if !(s.String() < w) {
			return false
		}
	}
	return true
}

// Chain follows the proof of Shirshov's theorem. It looks in w for d >= 2 distinct factors s_1 > s_2 > ... > s_d of
// length d-1 at positions i_1 < i_2 < ... < i_d with i_(t+1) >= i_t + d - 1. When it finds them, it returns the
// blocks U_t = w[i_t : i_(t+1)] for t < d and U_d = s_d, whose product is a factor of w, and the position i_1.
func Chain(w string, d int) (blocks []string, start int, ok bool) {
	if d < 2 {
		return nil, 0, false
	}
	j := d - 1
	fs := Factors(w, j)
	pos := make([]int, 0, d)
	var rec func(next, from int) bool
	rec = func(next, from int) bool { // next: least index in fs allowed for the next factor
		if len(pos) == d {
			return true
		}
		for f := next; f < len(fs); f++ {
			k := strings.Index(w[from:], fs[f])
			if k < 0 {
				continue
			}
			pos = append(pos, from+k)
			if rec(f+1, from+k+j) {
				return true
			}
			pos = pos[:len(pos)-1]
		}
		return false
	}
	if !rec(0, 0) {
		return nil, 0, false
	}
	for t := 0; t < d-1; t++ {
		blocks = append(blocks, w[pos[t]:pos[t+1]])
	}
	blocks = append(blocks, w[pos[d-1]:pos[d-1]+j])
	return blocks, pos[0], true
}

// Fibonacci returns the prefix of length n of the Fibonacci word, the limit of the words f_1 = b, f_2 = ba and
// f_(k+1) = f_k f_(k-1). The letters are a < b.
func Fibonacci(n int) string {
	u, v := "b", "ba"
	for len(v) < n {
		u, v = v, v+u
	}
	return v[:n]
}

// Periodic returns the prefix of length n of the word u u u ... .
func Periodic(u string, n int) string {
	return strings.Repeat(u, n/len(u)+1)[:n]
}

// SmallestPeriod returns the least p >= 1 with w[i] = w[i+p] for all i with i+p < len(w).
func SmallestPeriod(w string) int {
	for p := 1; p < len(w); p++ {
		if w[p:] == w[:len(w)-p] {
			return p
		}
	}
	return len(w)
}

// Window returns the least L such that every factor of length L of w contains u as a factor, or -1 if there is
// no such L.
func Window(w, u string) int {
	for l := len(u); l <= len(w); l++ {
		ok := true
		for i := 0; i+l <= len(w); i++ {
			if !strings.Contains(w[i:i+l], u) {
				ok = false
				break
			}
		}
		if ok {
			return l
		}
	}
	return -1
}
