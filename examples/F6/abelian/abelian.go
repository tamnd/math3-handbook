// Package abelian computes with finite abelian groups and integer matrices,
// as in Chapter 9 of F6. A finite abelian group is a product of cyclic
// groups Z/n, and a homomorphism between two such groups is an integer
// matrix. The package finds the kernel and the cokernel of an integer
// matrix by the Smith normal form of the package smith of A4, checks that a
// sequence of homomorphisms is exact, and builds the connecting map of the
// snake lemma with its six-term exact sequence.
package abelian

import (
	"fmt"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A4/smith"
)

// Group is the finite abelian group Z/n_1 × ... × Z/n_k. Each modulus is at
// least 1, and Z/1 is the zero group. The empty Group is the zero group.
type Group []int64

// Order returns n_1 n_2 ... n_k.
func (g Group) Order() int {
	n := 1
	for _, m := range g {
		n *= int(m)
	}
	return n
}

// Element returns the element with index i, in mixed radix, so that the
// indices 0, 1, ..., Order() - 1 list each element once.
func (g Group) Element(i int) []int64 {
	x := make([]int64, len(g))
	for j := len(g) - 1; j >= 0; j-- {
		x[j] = int64(i) % g[j]
		i /= int(g[j])
	}
	return x
}

// Index is the inverse of Element. It reduces x first.
func (g Group) Index(x []int64) int {
	i := 0
	for j, m := range g {
		i = i*int(m) + int(mod(x[j], m))
	}
	return i
}

// Add returns x + y.
func (g Group) Add(x, y []int64) []int64 {
	z := make([]int64, len(g))
	for j, m := range g {
		z[j] = mod(x[j]+y[j], m)
	}
	return z
}

// Neg returns -x.
func (g Group) Neg(x []int64) []int64 {
	z := make([]int64, len(g))
	for j, m := range g {
		z[j] = mod(-x[j], m)
	}
	return z
}

func mod(a, m int64) int64 {
	r := a % m
	if r < 0 {
		r += m
	}
	return r
}

// Hom is a homomorphism Src → Dst. The entry M[i][j] is the image of the
// generator j of Src in the factor i of Dst.
type Hom struct {
	Src, Dst Group
	M        [][]int64
}

// NewHom returns the homomorphism with matrix m. It fails when m does not
// give a well defined map: n_j M[i][j] must be 0 in Z/Dst[i], where n_j is
// the order of the generator j of Src.
func NewHom(src, dst Group, m [][]int64) (Hom, error) {
	if len(m) != len(dst) {
		return Hom{}, fmt.Errorf("abelian: %d rows, want %d", len(m), len(dst))
	}
	for i := range m {
		if len(m[i]) != len(src) {
			return Hom{}, fmt.Errorf("abelian: row %d has %d entries, want %d", i, len(m[i]), len(src))
		}
		for j := range m[i] {
			if mod(src[j]*m[i][j], dst[i]) != 0 {
				return Hom{}, fmt.Errorf("abelian: entry (%d, %d) is not well defined", i, j)
			}
		}
	}
	return Hom{Src: src, Dst: dst, M: m}, nil
}

// MustHom is NewHom for matrices known to be well defined.
func MustHom(src, dst Group, m [][]int64) Hom {
	f, err := NewHom(src, dst, m)
	if err != nil {
		panic(err)
	}
	return f
}

// Apply returns f(x).
func (f Hom) Apply(x []int64) []int64 {
	y := make([]int64, len(f.Dst))
	for i, m := range f.Dst {
		var s int64
		for j := range x {
			s += f.M[i][j] * x[j]
		}
		y[i] = mod(s, m)
	}
	return y
}

// Then returns the composite g ∘ f.
func (f Hom) Then(g Hom) Hom {
	m := make([][]int64, len(g.Dst))
	for i := range m {
		m[i] = make([]int64, len(f.Src))
		for j := range m[i] {
			for k := range f.Dst {
				m[i][j] += g.M[i][k] * f.M[k][j]
			}
			m[i][j] = mod(m[i][j], g.Dst[i])
		}
	}
	return Hom{Src: f.Src, Dst: g.Dst, M: m}
}

// Set is a subset of a group, as a set of element indices.
type Set map[int]bool

// Kernel returns the set of x with f(x) = 0.
func (f Hom) Kernel() Set {
	k := Set{}
	for i := 0; i < f.Src.Order(); i++ {
		if f.Dst.Index(f.Apply(f.Src.Element(i))) == 0 {
			k[i] = true
		}
	}
	return k
}

// Image returns the set of the f(x).
func (f Hom) Image() Set {
	im := Set{}
	for i := 0; i < f.Src.Order(); i++ {
		im[f.Dst.Index(f.Apply(f.Src.Element(i)))] = true
	}
	return im
}

// IsMono reports whether f is injective, and IsEpi whether it is onto.
func (f Hom) IsMono() bool { return len(f.Kernel()) == 1 }

// IsEpi reports whether f is onto.
func (f Hom) IsEpi() bool { return len(f.Image()) == f.Dst.Order() }

// Equal reports whether two homomorphisms with the same source and target
// agree on the generators.
func (f Hom) Equal(g Hom) bool {
	for j := range f.Src {
		e := make([]int64, len(f.Src))
		e[j] = 1
		if f.Dst.Index(f.Apply(e)) != g.Dst.Index(g.Apply(e)) {
			return false
		}
	}
	return true
}

func equalSets(a, b Set) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if !b[i] {
			return false
		}
	}
	return true
}

// Exact reports whether f_1, ..., f_m, with f_k: A_k → A_{k+1}, is exact at
// each inner group A_2, ..., A_m: the image of f_k is the kernel of f_{k+1}.
func Exact(fs ...Hom) bool {
	// region exact
	for k := 0; k+1 < len(fs); k++ {
		f, g := fs[k], fs[k+1]
		if !equalSets(f.Image(), g.Kernel()) { // im f = ker g in A_{k+1}
			return false
		}
	}
	// endregion
	return true
}

// KerCoker describes an integer matrix A: Z^k → Z^n. Kernel is a basis of
// the kernel of A, as k-vectors. Coker is the structure of Z^n / A Z^k.
type KerCoker struct {
	Kernel [][]*big.Int
	Coker  smith.Structure
}

// KernelCokernel finds the kernel and the cokernel of A by the Smith normal
// form D = P A Q. The last k - r columns of Q span the kernel, where r is
// the rank, and the diagonal of D gives the cokernel.
func KernelCokernel(a [][]int64) KerCoker {
	// region kernel
	s := smith.Smith[*big.Int](smith.Int{}, smith.Ints(a))
	k := len(a[0])
	var ker [][]*big.Int
	for j := s.Rank; j < k; j++ { // A Q e_j = P^{-1} D e_j = 0
		v := make([]*big.Int, k)
		for i := range v {
			v[i] = s.Q[i][j]
		}
		ker = append(ker, v)
	}
	coker := smith.StructureOf(a) // Z^{n-r} ⊕ Z/d_1 ⊕ ... ⊕ Z/d_r
	// endregion
	return KerCoker{Kernel: ker, Coker: coker}
}

// Snake is a commutative diagram with rows A → B → C → 0 and
// 0 → A2 → B2 → C2 and vertical maps a, b, c. I and P are the maps of the
// top row, I2 and P2 the maps of the bottom row.
type Snake struct {
	I, P, I2, P2, A, B, C Hom
}

// Check returns nil when the diagram commutes, the rows are exact, P is
// onto and I2 is injective. These are the hypotheses of the snake lemma.
func (s Snake) Check() error {
	if !s.I.Then(s.B).Equal(s.A.Then(s.I2)) {
		return fmt.Errorf("abelian: the left square does not commute")
	}
	if !s.P.Then(s.C).Equal(s.B.Then(s.P2)) {
		return fmt.Errorf("abelian: the right square does not commute")
	}
	if !Exact(s.I, s.P) || !s.P.IsEpi() {
		return fmt.Errorf("abelian: the top row is not exact")
	}
	if !Exact(s.I2, s.P2) || !s.I2.IsMono() {
		return fmt.Errorf("abelian: the bottom row is not exact")
	}
	return nil
}

// coset returns the least index in the coset x + H of the subgroup H of g.
// Two elements have the same coset exactly when they get the same index.
func coset(g Group, h Set, x []int64) int {
	best := -1
	for i := range h {
		j := g.Index(g.Add(x, g.Element(i)))
		if best < 0 || j < best {
			best = j
		}
	}
	return best
}

// Delta returns the connecting map δ(z) for z in the kernel of c, as the
// coset index of an element of A2 modulo the image of a. It tries every
// lift y of z and fails when two lifts give two cosets, so a nil error
// shows that δ(z) is well defined.
func (s Snake) Delta(z []int64) (int, error) {
	imA := s.A.Image()
	d := -1
	for i := 0; i < s.B.Src.Order(); i++ {
		// region snake
		y := s.B.Src.Element(i)
		if s.C.Src.Index(s.P.Apply(y)) != s.C.Src.Index(z) {
			continue // y is not a lift of z
		}
		by := s.B.Apply(y) // P2(b(y)) = c(P(y)) = c(z) = 0
		x := -1            // the unique x in A2 with I2(x) = b(y)
		for j := 0; j < s.I2.Src.Order(); j++ {
			if s.I2.Dst.Index(s.I2.Apply(s.I2.Src.Element(j))) == s.B.Dst.Index(by) {
				x = j
			}
		}
		if x < 0 {
			return 0, fmt.Errorf("abelian: b(y) is not in the image of I2")
		}
		cls := coset(s.A.Dst, imA, s.A.Dst.Element(x)) // δ(z) = x + im a
		// endregion
		if d >= 0 && cls != d {
			return 0, fmt.Errorf("abelian: two lifts of z give two values of δ")
		}
		d = cls
	}
	return d, nil
}

// Sequence checks that ker a → ker b → ker c → coker a → coker b → coker c
// is exact. It returns the orders of the six groups.
func (s Snake) Sequence() ([6]int, error) {
	var ord [6]int
	if err := s.Check(); err != nil {
		return ord, err
	}
	kerA, kerB, kerC := s.A.Kernel(), s.B.Kernel(), s.C.Kernel()
	imA, imB, imC := s.A.Image(), s.B.Image(), s.C.Image()
	ord = [6]int{len(kerA), len(kerB), len(kerC),
		s.A.Dst.Order() / len(imA), s.B.Dst.Order() / len(imB), s.C.Dst.Order() / len(imC)}
	A, B, C := s.A.Src, s.B.Src, s.C.Src
	A2, B2, C2 := s.A.Dst, s.B.Dst, s.C.Dst
	// at ker b: I(ker a) = ker b ∩ ker P
	left, right := Set{}, Set{}
	for i := range kerA {
		left[B.Index(s.I.Apply(A.Element(i)))] = true
	}
	for i := range kerB {
		if C.Index(s.P.Apply(B.Element(i))) == 0 {
			right[i] = true
		}
	}
	if !equalSets(left, right) {
		return ord, fmt.Errorf("abelian: not exact at ker b")
	}
	// at ker c: P(ker b) = ker δ, and at coker a: im δ = ker(coker a → coker b)
	left, right = Set{}, Set{}
	for i := range kerB {
		left[C.Index(s.P.Apply(B.Element(i)))] = true
	}
	zero := coset(A2, imA, A2.Element(0))
	imDelta := Set{}
	for i := range kerC {
		d, err := s.Delta(C.Element(i))
		if err != nil {
			return ord, err
		}
		if d == zero {
			right[i] = true
		}
		imDelta[d] = true
	}
	if !equalSets(left, right) {
		return ord, fmt.Errorf("abelian: not exact at ker c")
	}
	right = Set{}
	for i := 0; i < A2.Order(); i++ {
		if imB[B2.Index(s.I2.Apply(A2.Element(i)))] {
			right[coset(A2, imA, A2.Element(i))] = true
		}
	}
	if !equalSets(imDelta, right) {
		return ord, fmt.Errorf("abelian: not exact at coker a")
	}
	// at coker b: the classes of I2(A2) are the classes y with P2(y) in im c
	left, right = Set{}, Set{}
	for i := 0; i < A2.Order(); i++ {
		left[coset(B2, imB, s.I2.Apply(A2.Element(i)))] = true
	}
	for i := 0; i < B2.Order(); i++ {
		if imC[C2.Index(s.P2.Apply(B2.Element(i)))] {
			right[coset(B2, imB, B2.Element(i))] = true
		}
	}
	if !equalSets(left, right) {
		return ord, fmt.Errorf("abelian: not exact at coker b")
	}
	return ord, nil
}

// Five checks the hypotheses of the five lemma for the rows f and g, with
// f[k]: A_k → A_{k+1} and g[k]: B_k → B_{k+1}, and the vertical maps
// v[k]: A_k → B_k. The rows must be exact, the squares must commute, v[0]
// must be onto, v[1] and v[3] bijective and v[4] injective. When they hold,
// Five reports whether v[2] is bijective; the five lemma says it always is.
func Five(f, g [4]Hom, v [5]Hom) (bool, error) {
	if !Exact(f[:]...) || !Exact(g[:]...) {
		return false, fmt.Errorf("abelian: a row is not exact")
	}
	for k := range f {
		if !f[k].Then(v[k+1]).Equal(v[k].Then(g[k])) {
			return false, fmt.Errorf("abelian: square %d does not commute", k+1)
		}
	}
	if !v[0].IsEpi() || !v[1].IsMono() || !v[1].IsEpi() ||
		!v[3].IsMono() || !v[3].IsEpi() || !v[4].IsMono() {
		return false, fmt.Errorf("abelian: a vertical map fails its hypothesis")
	}
	return v[2].IsMono() && v[2].IsEpi(), nil
}
