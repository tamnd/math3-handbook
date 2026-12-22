// Package gluing lists the points of projective space over a finite ring
// and finds where two sections of the projective line over the integers meet.
//
// This file serves G13, Chapter 3, Schemes and gluing.
package gluing

// GCD returns the greatest common divisor of a and b, and it is never negative.
func GCD(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return max(a, -a)
}

// Points lists one unimodular vector for each point of projective n-space
// over Z/m, the first one of its class in the order of the vectors.
func Points(n, m int) [][]int {
	total := 1
	for range n + 1 {
		total *= m
	}
	// region points
	units := unitsOf(m)
	seen := make([]bool, total)
	var points [][]int
	for code := range total {
		if seen[code] {
			continue
		}
		v, g := digits(code, n+1, m)
		if g != 1 {
			continue
		}
		points = append(points, v)
		for _, u := range units {
			seen[multiple(u, v, m)] = true
		}
	}
	return points
	// endregion
}

// unitsOf lists the units of Z/m.
func unitsOf(m int) []int {
	var units []int
	for u := range m {
		if GCD(u, m) == 1 {
			units = append(units, u)
		}
	}
	return units
}

// digits writes code in base m with the given number of digits. The second
// result is the greatest common divisor of the digits and m.
func digits(code, length, m int) ([]int, int) {
	v := make([]int, length)
	g := m
	for i := length - 1; i >= 0; i-- {
		v[i] = code % m
		code /= m
		g = GCD(g, v[i])
	}
	return v, g
}

// multiple returns the code of the vector u*v over Z/m.
func multiple(u int, v []int, m int) int {
	code := 0
	for _, x := range v {
		code = code*m + u*x%m
	}
	return code
}

// Meeting is a prime over which two sections meet, with the order of
// contact and the common point modulo the prime.
type Meeting struct {
	P, Order int
	Point    [2]int
}

// Meetings finds the primes over which the different sections (a : b) and
// (c : d) of the projective line over Z meet. Both vectors are unimodular.
func Meetings(a, b, c, d int) []Meeting {
	// region sections
	det := a*d - b*c
	det = max(det, -det)
	var meetings []Meeting
	for p := 2; det > 1; p++ {
		order := 0
		for det%p == 0 {
			det /= p
			order++
		}
		if order > 0 {
			meetings = append(meetings, Meeting{p, order, normal(a, b, p)})
		}
	}
	return meetings
	// endregion
}

// normal returns the point (a : b) over Z/p in the form (1 : t) or (0 : 1).
func normal(a, b, p int) [2]int {
	a, b = (a%p+p)%p, (b%p+p)%p
	if a == 0 {
		return [2]int{0, 1}
	}
	t := 0
	for a*t%p != b {
		t++
	}
	return [2]int{1, t}
}
