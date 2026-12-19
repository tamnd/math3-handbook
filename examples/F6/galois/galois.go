// Package galois computes with adjunctions, as in Chapter 6 of F6. It finds
// the left and the right adjoints of a monotone map between two finite
// posets, when they exist, and the closure operator and the closed
// elements of a Galois connection. It checks the unit, the counit and the
// triangle identities of an adjunction between two finite categories given
// by tables, and the triangle identities of the free monoid adjunction on
// words of bounded length.
package galois

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/F6/fincat"
	"github.com/tamnd/math3-handbook/examples/F6/functors"
)

// Poset is a partial order on {0, ..., N-1}: Leq[x][y] says x ≤ y.
type Poset struct {
	N   int
	Leq [][]bool
}

// New returns the poset on {0, ..., n-1} with the order leq.
func New(n int, leq func(x, y int) bool) *Poset {
	P := &Poset{N: n, Leq: make([][]bool, n)}
	for x := range P.Leq {
		P.Leq[x] = make([]bool, n)
		for y := range P.Leq[x] {
			P.Leq[x][y] = leq(x, y)
		}
	}
	return P
}

// Check returns nil when P is reflexive, antisymmetric and transitive.
func (P *Poset) Check() error {
	for x := 0; x < P.N; x++ {
		if !P.Leq[x][x] {
			return fmt.Errorf("galois: %d ≤ %d fails", x, x)
		}
		for y := 0; y < P.N; y++ {
			if x != y && P.Leq[x][y] && P.Leq[y][x] {
				return fmt.Errorf("galois: %d ≤ %d and %d ≤ %d", x, y, y, x)
			}
			for z := 0; z < P.N; z++ {
				if P.Leq[x][y] && P.Leq[y][z] && !P.Leq[x][z] {
					return fmt.Errorf("galois: the order is not transitive at %d, %d, %d", x, y, z)
				}
			}
		}
	}
	return nil
}

// Cat returns P as a category, with one morphism x → y when x ≤ y.
func (P *Poset) Cat() *fincat.Cat {
	c, err := fincat.Preorder(P.N, func(x, y int) bool { return P.Leq[x][y] })
	if err != nil {
		panic(err)
	}
	return c
}

// Monotone reports whether f, a map from P to Q, keeps the order.
func Monotone(P, Q *Poset, f []int) bool {
	for x := 0; x < P.N; x++ {
		for y := 0; y < P.N; y++ {
			if P.Leq[x][y] && !Q.Leq[f[x]][f[y]] {
				return false
			}
		}
	}
	return true
}

// IsGalois reports whether F: P → Q and G: Q → P form a Galois connection
// F ⊣ G: F(x) ≤ y in Q if and only if x ≤ G(y) in P, for all x and y.
func IsGalois(P, Q *Poset, F, G []int) bool {
	for x := 0; x < P.N; x++ {
		for y := 0; y < Q.N; y++ {
			if Q.Leq[F[x]][y] != P.Leq[x][G[y]] {
				return false
			}
		}
	}
	return true
}

// LeftAdjoint returns the left adjoint F: P → Q of G: Q → P, and false
// when G has none. F(x) must be the least y with x ≤ G(y), which is the
// meet of these y in a lattice.
func LeftAdjoint(P, Q *Poset, G []int) ([]int, bool) {
	F := make([]int, P.N)
	// region left
	for x := 0; x < P.N; x++ {
		least := -1
		for y := 0; y < Q.N; y++ {
			if !P.Leq[x][G[y]] {
				continue // y is not in the set {y : x ≤ G(y)}
			}
			if least == -1 || Q.Leq[y][least] {
				least = y
			}
		}
		if least == -1 {
			return nil, false // the set is empty
		}
		for y := 0; y < Q.N; y++ {
			if P.Leq[x][G[y]] && !Q.Leq[least][y] {
				return nil, false // the set has no least element
			}
		}
		F[x] = least
	}
	if !IsGalois(P, Q, F, G) {
		return nil, false // G is not monotone
	}
	// endregion
	return F, true
}

// RightAdjoint returns the right adjoint G: Q → P of F: P → Q, and false
// when F has none. G(y) must be the greatest x with F(x) ≤ y.
func RightAdjoint(P, Q *Poset, F []int) ([]int, bool) {
	G := make([]int, Q.N)
	for y := 0; y < Q.N; y++ {
		greatest := -1
		for x := 0; x < P.N; x++ {
			if Q.Leq[F[x]][y] && (greatest == -1 || P.Leq[greatest][x]) {
				greatest = x
			}
		}
		if greatest == -1 {
			return nil, false
		}
		for x := 0; x < P.N; x++ {
			if Q.Leq[F[x]][y] && !P.Leq[x][greatest] {
				return nil, false
			}
		}
		G[y] = greatest
	}
	if !IsGalois(P, Q, F, G) {
		return nil, false
	}
	return G, true
}

// Closure returns the closure operator c = G ∘ F of a Galois connection
// F ⊣ G on P, and its closed elements, the x with c(x) = x.
func Closure(F, G []int) (c, closed []int) {
	// region closure
	c = make([]int, len(F))
	for x := range F {
		c[x] = G[F[x]]
		if c[x] == x {
			closed = append(closed, x)
		}
	}
	// endregion
	return c, closed
}

// IsClosureOperator reports whether c is monotone, extensive (x ≤ c(x))
// and idempotent (c(c(x)) = c(x)) on P.
func IsClosureOperator(P *Poset, c []int) bool {
	if !Monotone(P, P, c) {
		return false
	}
	for x := 0; x < P.N; x++ {
		if !P.Leq[x][c[x]] || c[c[x]] != c[x] {
			return false
		}
	}
	return true
}

// Adjunction is the data of an adjunction F ⊣ G between finite
// categories: F goes from C to D and G from D to C, Unit[x] is a morphism
// x → G(F(x)) of C, and Counit[y] is a morphism F(G(y)) → y of D.
type Adjunction struct {
	F, G   *functors.Functor
	Unit   []int
	Counit []int
}

// Check returns nil when the unit and the counit are natural and the two
// triangle identities hold: ε_{F(x)} ∘ F(η_x) = 1 and G(ε_y) ∘ η_{G(y)} = 1.
func (a *Adjunction) Check() error {
	F, G := a.F, a.G
	C, D := F.C, F.D
	if err := F.Check(); err != nil {
		return err
	}
	if err := G.Check(); err != nil {
		return err
	}
	for x := 0; x < C.Objects; x++ {
		if C.Src[a.Unit[x]] != x || C.Tgt[a.Unit[x]] != G.Ob[F.Ob[x]] {
			return fmt.Errorf("galois: the unit at %d has the wrong ends", x)
		}
	}
	for y := 0; y < D.Objects; y++ {
		if D.Src[a.Counit[y]] != F.Ob[G.Ob[y]] || D.Tgt[a.Counit[y]] != y {
			return fmt.Errorf("galois: the counit at %d has the wrong ends", y)
		}
	}
	for f := range C.Src { // G F f ∘ η_x = η_y ∘ f
		if C.Comp[G.Mor[F.Mor[f]]][a.Unit[C.Src[f]]] != C.Comp[a.Unit[C.Tgt[f]]][f] {
			return fmt.Errorf("galois: the unit is not natural at %s", C.Name(f))
		}
	}
	for g := range D.Src { // g ∘ ε_y = ε_z ∘ F G g
		if D.Comp[g][a.Counit[D.Src[g]]] != D.Comp[a.Counit[D.Tgt[g]]][F.Mor[G.Mor[g]]] {
			return fmt.Errorf("galois: the counit is not natural at %s", D.Name(g))
		}
	}
	// region triangles
	for x := 0; x < C.Objects; x++ {
		if D.Comp[a.Counit[F.Ob[x]]][F.Mor[a.Unit[x]]] != D.Id[F.Ob[x]] {
			return fmt.Errorf("galois: the left triangle fails at %d", x)
		}
	}
	for y := 0; y < D.Objects; y++ {
		if C.Comp[G.Mor[a.Counit[y]]][a.Unit[G.Ob[y]]] != C.Id[G.Ob[y]] {
			return fmt.Errorf("galois: the right triangle fails at %d", y)
		}
	}
	// endregion
	return nil
}

// Transpose returns the morphism x → G(y) of C that corresponds to the
// morphism f: F(x) → y of D, namely G(f) ∘ η_x.
func (a *Adjunction) Transpose(x, f int) int {
	if a.F.D.Src[f] != a.F.Ob[x] {
		panic("galois: the morphism does not start at F(x)")
	}
	return a.F.C.Comp[a.G.Mor[f]][a.Unit[x]]
}

// FromGalois returns the adjunction between the categories of P and Q
// that a Galois connection F ⊣ G gives. Each unit and counit is the one
// morphism x → G(F(x)) and F(G(y)) → y.
func FromGalois(P, Q *Poset, F, G []int) (*Adjunction, error) {
	if !IsGalois(P, Q, F, G) {
		return nil, fmt.Errorf("galois: F and G are not a Galois connection")
	}
	CP, CQ := P.Cat(), Q.Cat()
	along := func(A, B *fincat.Cat, h []int) *functors.Functor {
		H := &functors.Functor{C: A, D: B, Ob: h, Mor: make([]int, A.Morphisms())}
		for f := range A.Src {
			H.Mor[f] = B.Hom(h[A.Src[f]], h[A.Tgt[f]])[0]
		}
		return H
	}
	a := &Adjunction{F: along(CP, CQ, F), G: along(CQ, CP, G), Unit: make([]int, P.N), Counit: make([]int, Q.N)}
	for x := 0; x < P.N; x++ {
		a.Unit[x] = CP.Hom(x, G[F[x]])[0]
	}
	for y := 0; y < Q.N; y++ {
		a.Counit[y] = CQ.Hom(F[G[y]], y)[0]
	}
	return a, nil
}

// Monoid is a finite monoid on {0, ..., n-1} with the product Mul and the
// unit E.
type Monoid struct {
	Mul [][]int
	E   int
}

// Eval returns the product of the letters of the word w in M. This is the
// counit ε_M: F(U(M)) → M of the free monoid adjunction.
func (M *Monoid) Eval(w []int) int {
	p := M.E
	for _, a := range w {
		p = M.Mul[p][a]
	}
	return p
}

// Words returns the words of length at most n over the letters
// {0, ..., k-1}, the shortest first.
func Words(k, n int) [][]int {
	out := [][]int{{}}
	layer := [][]int{{}}
	for l := 1; l <= n; l++ {
		var next [][]int
		for _, w := range layer {
			for a := 0; a < k; a++ {
				next = append(next, append(append([]int{}, w...), a))
			}
		}
		out = append(out, next...)
		layer = next
	}
	return out
}

// FreeMonoidTriangles checks the triangle identities of the free monoid
// adjunction F ⊣ U on words of length at most n. The unit η_S sends a
// letter s to the word (s), and the counit ε_M multiplies the letters. The
// left identity says that ε_{F(S)} ∘ F(η_S) is the identity of F(S), for
// the set S of k letters. The right identity says that U(ε_M) ∘ η_{U(M)}
// is the identity of U(M).
func FreeMonoidTriangles(k, n int, M *Monoid) error {
	for _, w := range Words(k, n) {
		// F(η_S) sends w to the word of the one-letter words of w, and
		// ε_{F(S)} concatenates them.
		lifted := make([][]int, len(w))
		for i, s := range w {
			lifted[i] = []int{s} // F(η_S)
		}
		var back []int
		for _, u := range lifted {
			back = append(back, u...) // ε_{F(S)}
		}
		if fmt.Sprint(back) != fmt.Sprint(w) {
			return fmt.Errorf("galois: the left triangle fails at %v", w)
		}
	}
	for m := range M.Mul {
		if M.Eval([]int{m}) != m {
			return fmt.Errorf("galois: the right triangle fails at %d", m)
		}
	}
	return nil
}

// Extend returns the homomorphism from the free monoid on k letters to M
// that extends the map phi of the letters, as a table on the words of
// length at most n, in the order of Words.
func Extend(phi []int, n int, M *Monoid) []int {
	ws := Words(len(phi), n)
	out := make([]int, len(ws))
	for i, w := range ws {
		img := make([]int, len(w))
		for j, s := range w {
			img[j] = phi[s]
		}
		out[i] = M.Eval(img)
	}
	return out
}
