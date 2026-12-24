// Package capsets has the programs of D7 Chapter 9. It searches for the largest cap sets in small dimensions, builds
// products and unions of products of cap sets, and counts the monomials in the bounds of the polynomial method.
package capsets

import (
	"math"
	"math/big"
	"math/bits"
	"math/rand/v2"
)

// Pow returns 3^n.
func Pow(n int) int {
	p := 1
	for range n {
		p *= 3
	}
	return p
}

// A point of the space of dimension n over the field with 3 elements is a number from 0 to 3^n - 1. Its digits to the
// base 3 are the coordinates, and the first coordinate is the lowest digit.

// Point returns the point with the given coordinates.
func Point(coords ...int) int {
	p := 0
	for i := len(coords) - 1; i >= 0; i-- {
		p = 3*p + coords[i]
	}
	return p
}

// Coords returns the n coordinates of the point p.
func Coords(p, n int) []int {
	c := make([]int, n)
	for i := range c {
		c[i], p = p%3, p/3
	}
	return c
}

// Third returns the point c with a + b + c = 0. If a and b are different, then c is the third point of their line.
func Third(a, b int) int {
	c, pow := 0, 1
	for a > 0 || b > 0 {
		c += (6 - a%3 - b%3) % 3 * pow
		a, b, pow = a/3, b/3, 3*pow
	}
	return c
}

// HasLine tells whether three different points of the set lie on a line. The points must be different.
func HasLine(set []int) bool {
	in := make(map[int]bool, len(set))
	for _, a := range set {
		in[a] = true
	}
	for i, a := range set {
		for _, b := range set[:i] {
			if in[Third(a, b)] {
				return true
			}
		}
	}
	return false
}

// Largest returns a largest cap set in dimension n, for 1 <= n <= 3. It also returns the number of the cap sets of this
// size that contain the origin and the n unit points, and the number of calls of the search.
func Largest(n int) (best []int, count, calls int) {
	third := make([][]int, Pow(n))
	for a := range third {
		third[a] = make([]int, len(third))
		for b := range third {
			third[a][b] = Third(a, b)
		}
	}
	// region search
	var set []int
	var try func(free uint32)
	add := func(free uint32, p int) uint32 { // put p into the set, return the points that stay free
		free &^= 1 << p
		for _, a := range set {
			free &^= 1 << third[a][p]
		}
		set = append(set, p)
		return free
	}
	try = func(free uint32) {
		calls++
		if len(set)+bits.OnesCount32(free) < len(best) {
			return // not even all free points would reach the record
		}
		if free == 0 {
			if len(set) > len(best) {
				best, count = append([]int(nil), set...), 0
			}
			count++
			return
		}
		p := bits.TrailingZeros32(free)
		try(add(free, p)) // the sets with p
		set = set[:len(set)-1]
		try(free &^ (1 << p)) // the sets without p
	}
	free := add(uint32(1<<Pow(n)-1), 0)
	for i := range n {
		free = add(free, Pow(i)) // the unit point with the coordinate i equal to 1
	}
	try(free)
	// endregion
	return best, count, calls
}

// Greedy goes through all points of dimension n in a random order. It takes each point that makes no line with the
// points taken before.
func Greedy(n int, rng *rand.Rand) []int {
	blocked := make([]bool, Pow(n))
	var set []int
	for _, p := range rng.Perm(len(blocked)) {
		if blocked[p] {
			continue
		}
		for _, a := range set {
			blocked[Third(a, p)] = true
		}
		set = append(set, p)
	}
	return set
}

// Quadric returns the 20 points of dimension 4 with x1^2 + x2^2 + x3^2 = x4^2 that are not the origin.
func Quadric() []int {
	var set []int
	for p := 1; p < 81; p++ {
		x := Coords(p, 4)
		if (x[0]*x[0]+x[1]*x[1]+x[2]*x[2]+2*x[3]*x[3])%3 == 0 {
			set = append(set, p)
		}
	}
	return set
}

// Product returns the product of the set a in dimension m and the set b.
func Product(a []int, m int, b []int) []int {
	// region product
	ab := make([]int, 0, len(a)*len(b))
	for _, x := range a {
		for _, y := range b {
			ab = append(ab, x+Pow(m)*y) // the coordinates of x, then those of y
		}
	}
	// endregion
	return ab
}

// Triple returns the three sets in dimension 6 of the text, with 12, 112 and 112 points.
func Triple() (a0, a1, a2 []int) {
	block := map[int]bool{} // the ten blocks as sets of coordinates
	for _, b := range [][3]int{{1, 2, 3}, {1, 2, 4}, {1, 3, 5}, {1, 4, 6}, {1, 5, 6}, {2, 3, 6}, {2, 4, 5}, {2, 5, 6}, {3, 4, 5}, {3, 4, 6}} {
		block[1<<(b[0]-1)|1<<(b[1]-1)|1<<(b[2]-1)] = true
	}
	for p := range Pow(6) {
		support, ones := 0, 0
		for i, x := range Coords(p, 6) {
			if x != 0 {
				support |= 1 << i
			}
			if x == 1 {
				ones++
			}
		}
		switch weight := bits.OnesCount(uint(support)); {
		case weight == 1:
			a0 = append(a0, p)
		case weight == 3 && block[support]:
			a1 = append(a1, p)
		case weight == 3:
			a2 = append(a2, p)
		case weight == 6 && ones%2 == 0:
			a1, a2 = append(a1, p), append(a2, p)
		}
	}
	return a0, a1, a2
}

// Fits tells whether x + y + z is never 0 for x in a, y in b and z in c.
func Fits(a, b, c []int) bool {
	in := map[int]bool{}
	for _, z := range c {
		in[z] = true
	}
	for _, x := range a {
		for _, y := range b {
			if in[Third(x, y)] {
				return false
			}
		}
	}
	return true
}

// Degrees returns the numbers of monomials in n variables with exponents at most d, sorted by their degree.
func Degrees(n, d int) []*big.Int {
	// region degrees
	coef := []*big.Int{big.NewInt(1)}
	for range n { // multiply by 1 + x + ... + x^d
		next := make([]*big.Int, len(coef)+d)
		for i := range next {
			next[i] = new(big.Int)
		}
		for i, c := range coef {
			for j := 0; j <= d; j++ {
				next[i+j].Add(next[i+j], c)
			}
		}
		coef = next
	}
	// endregion
	return coef
}

// M returns the number of monomials in n variables with exponents at most d and degree at most dn/3. For d = 2 this is
// the number M(n) of the text.
func M(n, d int) *big.Int {
	sum := new(big.Int)
	for i, c := range Degrees(n, d) {
		if 3*i <= d*n {
			sum.Add(sum, c)
		}
	}
	return sum
}

// Sunflower returns the bound 3(n+1)(C(n,0) + ... + C(n,k)) with k = n/3 rounded down.
func Sunflower(n int) *big.Int {
	return new(big.Int).Mul(big.NewInt(int64(3*(n+1))), M(n, 1))
}

// Root returns the root of order n of the positive number x.
func Root(x *big.Int, n int) float64 {
	mant := new(big.Float)
	e := new(big.Float).SetInt(x).MantExp(mant)
	m, _ := mant.Float64()
	return math.Exp((math.Log(m) + float64(e)*math.Ln2) / float64(n))
}
