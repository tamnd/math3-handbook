package realizers

import (
	"math"
	"sort"
)

// region graph
// CPair is the Cantor code of a pair: <m, n> = (m+n)(m+n+1)/2 + n.
func CPair(m, n int) int { return (m+n)*(m+n+1)/2 + n }

// Unpair inverts CPair.
func Unpair(c int) (int, int) {
	s := int((math.Sqrt(8*float64(c)+1) - 1) / 2)
	for s*(s+1)/2 > c {
		s--
	}
	for (s+1)*(s+2)/2 <= c {
		s++
	}
	n := c - s*(s+1)/2
	return s - n, n
}

// Finite returns e_n, the set of the places of the binary digits 1 of n.
func Finite(n int) []int {
	var e []int
	for i := 0; n > 0; i, n = i+1, n>>1 {
		if n&1 == 1 {
			e = append(e, i)
		}
	}
	return e
}

// Code returns the number n with e_n = xs, for distinct xs below 62.
func Code(xs []int) int {
	n := 0
	for _, x := range xs {
		n |= 1 << x
	}
	return n
}

// Set is an element of the graph model, given by a test of membership.
type Set func(int) bool

// Of returns the finite set with the given elements.
func Of(xs ...int) Set {
	m := map[int]bool{}
	for _, x := range xs {
		m[x] = true
	}
	return func(v int) bool { return m[v] }
}

// subsetCodes lists the codes n with e_n contained in the finite set b.
func subsetCodes(b []int) []int {
	out := []int{0}
	for _, x := range b {
		for _, n := range out {
			out = append(out, n|1<<x)
		}
	}
	return out
}

// Apply returns a.b = {m : <n, m> in a for some n with e_n in b}, for a
// finite b. Only the finite subsets of b matter: this is continuity.
func Apply(a Set, b []int) Set {
	codes := subsetCodes(b)
	return func(m int) bool {
		for _, n := range codes {
			if a(CPair(n, m)) {
				return true
			}
		}
		return false
	}
}

// ApplyFin returns a.b for a finite a, as a sorted finite set.
func ApplyFin(a []int, b Set) []int {
	seen := map[int]bool{}
	var out []int
	for _, c := range a {
		n, m := Unpair(c)
		ok := true
		for _, x := range Finite(n) {
			ok = ok && b(x)
		}
		if ok && !seen[m] {
			seen[m] = true
			out = append(out, m)
		}
	}
	sort.Ints(out)
	return out
}

// GK is k = {<n, <l, m>> : m in e_n}, so that k.a.b = a.
func GK(c int) bool {
	n, r := Unpair(c)
	_, m := Unpair(r)
	return Of(Finite(n)...)(m)
}

// GS is s = {<n0, <n1, <n2, m>>> : m in (e_n0.e_n2).(e_n1.e_n2)}.
func GS(c int) bool {
	n0, r := Unpair(c)
	n1, r2 := Unpair(r)
	n2, m := Unpair(r2)
	e2 := Of(Finite(n2)...)
	ac := ApplyFin(Finite(n0), e2)
	bc := ApplyFin(Finite(n1), e2)
	return Of(ApplyFin(ac, Of(bc...))...)(m)
}

// Graph returns {<2^n, f(n)> : n < bound}, the element that sends {n} to
// {f(n)} for n below the bound.
func Graph(f func(int) int, bound int) Set {
	m := map[int]bool{}
	for n := 0; n < bound; n++ {
		m[CPair(1<<n, f(n))] = true
	}
	return func(v int) bool { return m[v] }
}

// Below lists the elements of a below a bound.
func Below(a Set, bound int) []int {
	var out []int
	for m := 0; m < bound; m++ {
		if a(m) {
			out = append(out, m)
		}
	}
	return out
}

// endregion graph
