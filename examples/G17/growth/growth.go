// Package growth has the programs of G17, Chapter 3: the spheres of a group from a normal form (Section 3.2), harmonic
// functions on a ball (Section 3.5) and the word problem of Grigorchuk's group (Section 3.9).
package growth

// region spheres

// Spheres returns the numbers of elements of length 0, 1, ..., n. The
// elements are normal forms, and gens contains the inverse of each of its
// elements. The program keeps only the last two spheres.
func Spheres[E comparable](one E, gens []E, mul func(g, s E) E, n int) []int {
	last, sphere := map[E]bool{}, map[E]bool{one: true}
	sizes := []int{1}
	for k := 1; k <= n; k++ {
		next := map[E]bool{}
		for g := range sphere {
			for _, s := range gens {
				if h := mul(g, s); !last[h] && !sphere[h] {
					next[h] = true
				}
			}
		}
		last, sphere = sphere, next
		sizes = append(sizes, len(next))
	}
	return sizes
}

// endregion

// Balls returns the sums b(0), ..., b(n) of the sizes of the spheres.
func Balls(spheres []int) []int {
	b := make([]int, len(spheres))
	sum := 0
	for k, s := range spheres {
		sum += s
		b[k] = sum
	}
	return b
}

// Vec is an element of Z^3 or, as (p, q, r), of the Heisenberg group.
type Vec [3]int

// Add is the product of Z^3.
func Add(g, h Vec) Vec { return Vec{g[0] + h[0], g[1] + h[1], g[2] + h[2]} }

// Heisenberg is the product of the integer Heisenberg group.
func Heisenberg(g, h Vec) Vec { return Vec{g[0] + h[0], g[1] + h[1], g[2] + h[2] + g[0]*h[1]} }

// Generators of Z^2, of Z^3 and of the Heisenberg group.
var (
	Two   = []Vec{{1}, {-1}, {0, 1}, {0, -1}}
	Three = []Vec{{1}, {-1}, {0, 1}, {0, -1}, {0, 0, 1}, {0, 0, -1}}
)

// Lamp is an element (A, p) of the lamplighter group. Bit 32+i of On says whether i is in A, so |i| <= 31 must hold.
type Lamp struct {
	On uint64
	P  int
}

// Lamplighter is the product (A, p)(B, q) for the generators below.
func Lamplighter(g, h Lamp) Lamp {
	on := h.On
	if g.P >= 0 {
		on <<= g.P
	} else {
		on >>= -g.P
	}
	return Lamp{g.On ^ on, g.P + h.P}
}

// Lamps has the generators a, t and t^-1 of the lamplighter group.
var Lamps = []Lamp{{1 << 32, 0}, {0, 1}, {0, -1}}

// Affine is the map u -> 2^K u + M/2^J of BS(1, 2), with M odd or J = 0.
type Affine struct{ K, M, J int }

// BS is the product of BS(1, 2): the map h followed by the map g.
func BS(g, h Affine) Affine {
	// g(h(u)) = 2^(gk+hk) u + 2^gk hm/2^hj + gm/2^gj
	m, j := h.M, h.J-g.K
	if j < 0 {
		m, j = m<<-j, 0
	}
	n, i := g.M, g.J
	for i < j {
		n, i = 2*n, i+1
	}
	for j < i {
		m, j = 2*m, j+1
	}
	m += n
	for j > 0 && m%2 == 0 {
		m, j = m/2, j-1
	}
	return Affine{g.K + h.K, m, j}
}

// Maps has the generators a, a^-1, t and t^-1 of BS(1, 2).
var Maps = []Affine{{0, 1, 0}, {0, -1, 0}, {1, 0, 0}, {-1, 0, 0}}
