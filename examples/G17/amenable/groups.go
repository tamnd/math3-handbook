package amenable

// Vec is an element of Z^3 or, as (p, q, r), of the integer Heisenberg group.
type Vec [3]int

// Add is the product of Z^3.
func Add(g, h Vec) Vec { return Vec{g[0] + h[0], g[1] + h[1], g[2] + h[2]} }

// Heisenberg is the product of the integer Heisenberg group.
func Heisenberg(g, h Vec) Vec { return Vec{g[0] + h[0], g[1] + h[1], g[2] + h[2] + g[0]*h[1]} }

// Generators of Z, of Z^2 (and of the Heisenberg group) and of Z^3.
var (
	One   = []Vec{{1}, {-1}}
	Two   = []Vec{{1}, {-1}, {0, 1}, {0, -1}}
	Three = []Vec{{1}, {-1}, {0, 1}, {0, -1}, {0, 0, 1}, {0, 0, -1}}
)

// Box is the set of the vectors with 0 <= x < a, 0 <= y < b and 0 <= z < c.
func Box(a, b, c int) map[Vec]bool {
	f := map[Vec]bool{}
	for i := 0; i < a*b*c; i++ {
		f[Vec{i % a, i / a % b, i / a / b}] = true
	}
	return f
}

// Lamp is an element (A, p) of the lamplighter group. Bit 32+i of On says whether i is in A, so |i| <= 31 must hold.
type Lamp struct {
	On uint64
	P  int
}

// Lamplighter is the product (A, p)(B, q).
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

// LampSet is the set of the (A, p) with A in {0, ..., n-1} and 0 <= p < n.
func LampSet(n int) map[Lamp]bool {
	f := map[Lamp]bool{}
	for on := uint64(0); on < 1<<n; on++ {
		for p := 0; p < n; p++ {
			f[Lamp{on << 32, p}] = true
		}
	}
	return f
}

// Free is the product of a reduced word g and a letter s of F_2. The inverses of a and b are A and B.
func Free(g, s string) string {
	if n := len(g); n > 0 && g[n-1]^s[0] == 'a'^'A' {
		return g[:n-1]
	}
	return g + s
}

// Letters has the generators of F_2.
var Letters = []string{"a", "A", "b", "B"}

// Affine is the map u -> 2^K u + D of BS(1, 2) with an integer D and K >= 0, or a map outside this set, with Out true.
type Affine struct {
	K, D int
	Out  bool
}

// BS is the product g s for a generator s of BS(1, 2).
func BS(g, s Affine) Affine {
	if g.Out || g.K+s.K < 0 {
		return Affine{Out: true}
	}
	return Affine{K: g.K + s.K, D: g.D + s.D<<g.K}
}

// Maps has the generators a, a^-1, t and t^-1 of BS(1, 2).
var Maps = []Affine{{D: 1}, {D: -1}, {K: 1}, {K: -1}}

// AffineSet is the set of the maps u -> 2^k u + d with 0 <= k < n and 0 <= d < 2^n.
func AffineSet(n int) map[Affine]bool {
	f := map[Affine]bool{}
	for k := 0; k < n; k++ {
		for d := 0; d < 1<<n; d++ {
			f[Affine{K: k, D: d}] = true
		}
	}
	return f
}
