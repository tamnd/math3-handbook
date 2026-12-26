package hierarchy

import "fmt"

// Machine is an oracle machine in the construction of B: Run decides the input 1^n with the
// oracle, and Bound(n) bounds the number of its steps, questions included.
type Machine struct {
	Run   func(n int, oracle func(w string) bool) bool
	Bound func(n int) int
}

// word returns the word of length n whose value as a binary numeral is v.
func word(n, v int) string { return fmt.Sprintf("%0*b", n, v) }

// leastNotAsked returns the least word of length n, in the order of numbers, that is not in
// asked. It must be called with fewer than 2^n asked words.
func leastNotAsked(n int, asked map[string]bool) string {
	for v := 0; ; v++ {
		if w := word(n, v); !asked[w] {
			return w
		}
	}
}

// below reports whether b < 2^n. Each int is below 2^63, and 1<<n overflows for n >= 63.
func below(b, n int) bool { return n >= 63 || b < 1<<n }

// region stages
// Stages runs the construction of B against the machines ms. It returns the lengths n_i and
// the set B, with words written as strings of 0 and 1.
func Stages(ms []Machine) ([]int, map[string]bool) {
	b := map[string]bool{}
	var lengths []int
	low := 0 // n_i must be larger than low
	for _, m := range ms {
		n := low + 1
		for !below(m.Bound(n), n) {
			n++
		}
		asked := map[string]bool{}
		oracle := func(w string) bool { asked[w] = true; return b[w] }
		if !m.Run(n, oracle) {
			b[leastNotAsked(n, asked)] = true
		}
		lengths = append(lengths, n)
		low = max(n, m.Bound(n))
	}
	return lengths, b
}

// endregion stages

// Small returns the three machines of the example: P1 asks 0^n, P2 asks the first n words of
// length n, and P3 asks the first 2n words and counts the yes answers.
func Small() []Machine {
	first := func(k int, n int, oracle func(string) bool) int {
		yes := 0
		for v := range k {
			if oracle(word(n, v)) {
				yes++
			}
		}
		return yes
	}
	return []Machine{
		{func(n int, o func(string) bool) bool { return first(1, n, o) == 1 },
			func(n int) int { return 2 * n }},
		{func(n int, o func(string) bool) bool { return first(n, n, o) > 0 },
			func(n int) int { return 2 * n * n }},
		{func(n int, o func(string) bool) bool { return first(2*n, n, o)%2 == 0 },
			func(n int) int { return 4 * n * n }},
	}
}
