// Package exact computes with exact sequences, as in Chapter 2 of A6
// Modules. It finds the homology of a complex of free Z-modules from the
// Smith normal forms of its matrices, with the package smith of A4, and it
// builds the six terms of the snake lemma for a map of short exact sequences
// of finite abelian groups, with the connecting map, and checks that the
// sequence is exact. It also gives the index of a map of finite groups.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package exact

import (
	"errors"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A4/smith"
)

// Homology describes the group H_k of a complex of free Z-modules: it is
// Z^Betti plus the cyclic groups Z/(t) for the numbers t in Torsion, which
// are greater than 1 and divide one another in turn.
type Homology struct {
	Betti   int
	Torsion []int64
}

// ErrComplex says that the matrices do not form a complex.
var ErrComplex = errors.New("exact: the matrices do not form a complex")

// Complex returns the homology H_0, ..., H_top of the complex
// 0 -> Z^{n_top} -> ... -> Z^{n_1} -> Z^{n_0} -> 0, where dims[k] = n_k and
// d[k-1] is the matrix of the map Z^{n_k} -> Z^{n_{k-1}}, with n_{k-1} rows
// and n_k columns. It checks the sizes and that each product d_{k-1} d_k is
// zero. The rank of ker d_k is n_k - rank d_k; the image of d_{k+1} has the
// invariant factors of d_{k+1}, so H_k has the Betti number
// n_k - rank d_k - rank d_{k+1} and the invariant factors of d_{k+1} that
// are greater than 1 as torsion.
func Complex(dims []int, d [][][]int64) ([]Homology, error) {
	top := len(dims) - 1
	if len(d) != top {
		return nil, ErrComplex
	}
	for k := 1; k <= top; k++ {
		m := d[k-1]
		if len(m) != dims[k-1] {
			return nil, ErrComplex
		}
		for _, row := range m {
			if len(row) != dims[k] {
				return nil, ErrComplex
			}
		}
		if k >= 2 && !zeroProduct(d[k-2], m) {
			return nil, ErrComplex
		}
	}
	// region homology
	rank := make([]int, top+2) // rank[k] is the rank of d_k
	torsion := make([][]int64, top+2)
	for k := 1; k <= top; k++ {
		if dims[k] == 0 || dims[k-1] == 0 {
			continue // the zero map has rank 0
		}
		s := smith.Smith(smith.Int{}, smith.Ints(d[k-1]))
		rank[k] = s.Rank
		for _, t := range s.Diagonal() {
			if t.Cmp(big.NewInt(1)) > 0 {
				torsion[k] = append(torsion[k], t.Int64())
			}
		}
	}
	h := make([]Homology, top+1)
	for k := 0; k <= top; k++ {
		h[k] = Homology{Betti: dims[k] - rank[k] - rank[k+1], Torsion: torsion[k+1]}
	}
	// endregion
	return h, nil
}

func zeroProduct(a, b [][]int64) bool {
	for i := range a {
		for j := range b[0] {
			var s int64
			for t := range b {
				s += a[i][t] * b[t][j]
			}
			if s != 0 {
				return false
			}
		}
	}
	return true
}

// Group is the finite abelian group Z/Mod[0] + ... + Z/Mod[r-1]. An element
// is a vector x with 0 <= x[i] < Mod[i]; the package also numbers the
// elements 0, ..., Order()-1, with the first coordinate changing fastest.
// The group with no factors is the zero group.
type Group struct {
	Mod []int
}

// Order returns the number of elements.
func (g Group) Order() int {
	n := 1
	for _, m := range g.Mod {
		n *= m
	}
	return n
}

// Vec returns the element with the number i.
func (g Group) Vec(i int) []int {
	v := make([]int, len(g.Mod))
	for k, m := range g.Mod {
		v[k] = i % m
		i /= m
	}
	return v
}

// Num returns the number of the element v, reducing each coordinate.
func (g Group) Num(v []int) int {
	i, w := 0, 1
	for k, m := range g.Mod {
		i += (((v[k] % m) + m) % m) * w
		w *= m
	}
	return i
}

// Add returns the number of x + y.
func (g Group) Add(x, y int) int {
	a, b := g.Vec(x), g.Vec(y)
	for k := range a {
		a[k] += b[k]
	}
	return g.Num(a)
}

// Neg returns the number of -x.
func (g Group) Neg(x int) int {
	a := g.Vec(x)
	for k := range a {
		a[k] = -a[k]
	}
	return g.Num(a)
}

// Hom is a homomorphism From -> To, given by the images Img[k] of the
// generators of From, as vectors of To.
type Hom struct {
	From, To Group
	Img      [][]int
}

// ErrHom says that the images do not define a homomorphism: Mod[k] times the
// image of the k-th generator must be zero.
var ErrHom = errors.New("exact: the images do not define a homomorphism")

// Check returns ErrHom when h is not well defined.
func (h Hom) Check() error {
	if len(h.Img) != len(h.From.Mod) {
		return ErrHom
	}
	for k, v := range h.Img {
		w := make([]int, len(v))
		for i := range v {
			w[i] = v[i] * h.From.Mod[k]
		}
		if len(v) != len(h.To.Mod) || h.To.Num(w) != 0 {
			return ErrHom
		}
	}
	return nil
}

// Apply returns the number of h(x).
func (h Hom) Apply(x int) int {
	v := h.From.Vec(x)
	w := make([]int, len(h.To.Mod))
	for k, c := range v {
		for i := range w {
			w[i] += c * h.Img[k][i]
		}
	}
	return h.To.Num(w)
}

// Kernel returns the numbers of the elements that h sends to 0.
func (h Hom) Kernel() []int {
	var out []int
	for x := 0; x < h.From.Order(); x++ {
		if h.Apply(x) == 0 {
			out = append(out, x)
		}
	}
	return out
}

// Image returns the set of the numbers of the elements h(x).
func (h Hom) Image() map[int]bool {
	out := map[int]bool{}
	for x := 0; x < h.From.Order(); x++ {
		out[h.Apply(x)] = true
	}
	return out
}

// Index returns |coker h| / |ker h| as a fraction p/q in lowest terms.
func (h Hom) Index() *big.Rat {
	coker := h.To.Order() / len(h.Image())
	return big.NewRat(int64(coker), int64(len(h.Kernel())))
}

// Compose returns g after h, as a map h.From -> g.To.
func Compose(g, h Hom) Hom {
	img := make([][]int, len(h.From.Mod))
	for k := range img {
		e := make([]int, len(h.From.Mod))
		e[k] = 1
		img[k] = g.To.Vec(g.Apply(h.Apply(h.From.Num(e))))
	}
	return Hom{From: h.From, To: g.To, Img: img}
}

// Snake is the sequence
// 0 -> ker a -> ker b -> ker c -> coker a -> coker b -> coker c -> 0
// of a map of short exact sequences. Each kernel is a list of elements;
// each element of a cokernel is written as the least number in its coset.
// Delta maps each element of ker c to its image in coker a.
type Snake struct {
	KerA, KerB, KerC       []int
	CokerA, CokerB, CokerC []int
	Delta                  map[int]int
}

// ErrSquare says that the rows are not exact or the squares do not commute.
var ErrSquare = errors.New("exact: the rows are not short exact or the diagram does not commute")

// rep returns the least element of the coset x + H, for a subgroup H.
func rep(g Group, sub map[int]bool, x int) int {
	best := -1
	for y := range sub {
		z := g.Add(x, y)
		if best < 0 || z < best {
			best = z
		}
	}
	return best
}

func cosets(g Group, sub map[int]bool) []int {
	seen := map[int]bool{}
	var out []int
	for x := 0; x < g.Order(); x++ {
		r := rep(g, sub, x)
		if !seen[r] {
			seen[r] = true
			out = append(out, r)
		}
	}
	return out
}

func shortExact(f, g Hom) bool {
	return len(f.Kernel()) == 1 && len(g.Image()) == g.To.Order() &&
		len(f.Image()) == len(g.Kernel()) && allIn(f.Image(), g.Kernel())
}

func allIn(s map[int]bool, list []int) bool {
	in := map[int]bool{}
	for _, x := range list {
		in[x] = true
	}
	for x := range s {
		if !in[x] {
			return false
		}
	}
	return true
}

// SnakeOf builds the snake sequence of the diagram with exact rows
// 0 -> A -f-> B -g-> C -> 0 and 0 -> A' -f2-> B' -g2-> C' -> 0 and the
// vertical maps a, b, c, with b f = f2 a and c g = g2 b.
func SnakeOf(f, g, f2, g2, a, b, c Hom) (Snake, error) {
	if !shortExact(f, g) || !shortExact(f2, g2) {
		return Snake{}, ErrSquare
	}
	for x := 0; x < f.From.Order(); x++ {
		if b.Apply(f.Apply(x)) != f2.Apply(a.Apply(x)) {
			return Snake{}, ErrSquare
		}
	}
	for x := 0; x < g.From.Order(); x++ {
		if c.Apply(g.Apply(x)) != g2.Apply(b.Apply(x)) {
			return Snake{}, ErrSquare
		}
	}
	s := Snake{KerA: a.Kernel(), KerB: b.Kernel(), KerC: c.Kernel(),
		CokerA: cosets(a.To, a.Image()), CokerB: cosets(b.To, b.Image()),
		CokerC: cosets(c.To, c.Image()), Delta: map[int]int{}}
	// region snake
	imA := a.Image()
	for _, z := range s.KerC {
		var y int // 1. lift z to y in B, with g(y) = z
		for y = 0; g.Apply(y) != z; y++ {
		}
		w := b.Apply(y) // 2. g2(b(y)) = c(z) = 0, so w lies in f2(A')
		var x int       // 3. find x in A' with f2(x) = w
		for x = 0; f2.Apply(x) != w; x++ {
		}
		s.Delta[z] = rep(a.To, imA, x) // 4. delta(z) is the class of x
	}
	// endregion
	return s, nil
}

// Orders returns the numbers of elements of the six terms.
func (s Snake) Orders() [6]int {
	return [6]int{len(s.KerA), len(s.KerB), len(s.KerC), len(s.CokerA), len(s.CokerB), len(s.CokerC)}
}

// Exact checks that the snake sequence is exact at each of its six terms,
// with the maps induced by f, g, delta, f2 and g2.
func (s Snake) Exact(f, g, f2, g2, a, b, c Hom) bool {
	imA, imB, imC := a.Image(), b.Image(), c.Image()
	fk := func(x int) int { return f.Apply(x) }
	gk := func(x int) int { return g.Apply(x) }
	dk := func(x int) int { return s.Delta[x] }
	fc := func(x int) int { return rep(b.To, imB, f2.Apply(x)) }
	gc := func(x int) int { return rep(c.To, imC, g2.Apply(x)) }
	maps := []func(int) int{fk, gk, dk, fc, gc}
	terms := [][]int{s.KerA, s.KerB, s.KerC, s.CokerA, s.CokerB, s.CokerC}
	zero := []int{0, 0, 0, rep(a.To, imA, 0), rep(b.To, imB, 0), 0}
	// exact at the first term: the map ker a -> ker b is one to one
	if countTo(terms[0], maps[0], zero[1]) != 1 {
		return false
	}
	for i := 1; i <= 4; i++ { // exact at terms 1 to 4: image = kernel
		img := map[int]bool{}
		for _, x := range terms[i-1] {
			img[maps[i-1](x)] = true
		}
		var ker []int
		for _, x := range terms[i] {
			if maps[i](x) == zero[i+1] {
				ker = append(ker, x)
			}
		}
		if len(img) != len(ker) || !allIn(img, ker) {
			return false
		}
	}
	// exact at the last term: the map coker b -> coker c is onto
	img := map[int]bool{}
	for _, x := range terms[4] {
		img[maps[4](x)] = true
	}
	return len(img) == len(terms[5])
}

func countTo(xs []int, m func(int) int, z int) int {
	n := 0
	for _, x := range xs {
		if m(x) == z {
			n++
		}
	}
	return n
}
