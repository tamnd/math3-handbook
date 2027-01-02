package hopf

import (
	"fmt"
)

// Table is a finite-dimensional Hopf algebra by its structure constants in a basis b_0, ..., b_(Dim-1).
type Table[E any] struct {
	F        Field[E]
	Dim      int
	Mul      [][][]E // Mul[i][j] holds the coordinates of b_i b_j
	Comul    [][]E   // Comul[k][i*Dim+j] is the coefficient of b_i ⊗ b_j in Δ(b_k)
	Unit     []E     // the coordinates of 1
	Counit   []E     // ε(b_k)
	Antipode [][]E   // the coordinates of S(b_k)
}

// Table returns the structure constants of a finite-dimensional Hopf algebra in the basis of the standard monomials.
func (H *Hopf[E]) Table(limit int) (*Table[E], error) {
	R, F, N := H.R, H.R.F, H.R.N
	basis, ok := R.StandardMonomials(H.GB, limit)
	if !ok {
		return nil, fmt.Errorf("%s: dimension larger than %d", H.Name, limit)
	}
	n := len(basis)
	index := make(map[string]int, n)
	for i, e := range basis {
		index[monoKey(e)] = i
	}
	mono := func(e []int) Poly[E] { return Poly[E]{{e, F.One()}} }
	coords := func(p Poly[E]) []E {
		v := make([]E, n)
		for i := range v {
			v[i] = F.Zero()
		}
		for _, t := range R.NormalForm(p, H.GB) {
			v[index[monoKey(t.Exp)]] = t.Coef
		}
		return v
	}
	T := &Table[E]{F: F, Dim: n}
	T.Mul = make([][][]E, n)
	for i := range basis {
		T.Mul[i] = make([][]E, n)
		for j := range basis {
			T.Mul[i][j] = coords(R.Mul(mono(basis[i]), mono(basis[j])))
		}
	}
	R2, G2 := H.tensor(2)
	for _, e := range basis {
		row := make([]E, n*n)
		for i := range row {
			row[i] = F.Zero()
		}
		for _, t := range R2.NormalForm(R.Compose(mono(e), H.Delta, R2), G2) {
			i, j := index[monoKey(t.Exp[:N])], index[monoKey(t.Exp[N:])]
			row[i*n+j] = t.Coef
		}
		T.Comul = append(T.Comul, row)
		T.Counit = append(T.Counit, R.Eval(mono(e), H.Counit))
		T.Antipode = append(T.Antipode, coords(R.Compose(mono(e), H.Antipode, R)))
	}
	T.Unit = coords(R.Int(1))
	return T, nil
}

func (T *Table[E]) zero() []E {
	v := make([]E, T.Dim)
	for i := range v {
		v[i] = T.F.Zero()
	}
	return v
}

// Prod returns the product uv.
func (T *Table[E]) Prod(u, v []E) []E {
	F, w := T.F, T.zero()
	for i := range u {
		if F.IsZero(u[i]) {
			continue
		}
		for j := range v {
			if F.IsZero(v[j]) {
				continue
			}
			c := F.Mul(u[i], v[j])
			for k, m := range T.Mul[i][j] {
				w[k] = F.Add(w[k], F.Mul(c, m))
			}
		}
	}
	return w
}

// Power returns u^n.
func (T *Table[E]) Power(u []E, n int) []E {
	r := append([]E(nil), T.Unit...)
	for ; n > 0; n-- {
		r = T.Prod(r, u)
	}
	return r
}

// Coprod returns Δ(u) as a vector of length Dim^2.
func (T *Table[E]) Coprod(u []E) []E {
	F := T.F
	w := make([]E, T.Dim*T.Dim)
	for i := range w {
		w[i] = F.Zero()
	}
	for k := range u {
		if F.IsZero(u[k]) {
			continue
		}
		for i, c := range T.Comul[k] {
			w[i] = F.Add(w[i], F.Mul(u[k], c))
		}
	}
	return w
}

func (T *Table[E]) tensor(u, v []E) []E {
	w := make([]E, T.Dim*T.Dim)
	for i := range u {
		for j := range v {
			w[i*T.Dim+j] = T.F.Mul(u[i], v[j])
		}
	}
	return w
}

func (T *Table[E]) counit(u []E) E {
	s := T.F.Zero()
	for k := range u {
		s = T.F.Add(s, T.F.Mul(u[k], T.Counit[k]))
	}
	return s
}

func equal[E any](F Field[E], u, v []E) bool {
	for i := range u {
		if !F.IsZero(F.Sub(u[i], v[i])) {
			return false
		}
	}
	return true
}

func basisVec[E any](F Field[E], n, i int) []E {
	v := make([]E, n)
	for k := range v {
		v[k] = F.Zero()
	}
	v[i] = F.One()
	return v
}

// Check tests all axioms of a commutative Hopf algebra on the basis: the algebra is commutative and associative with
// unit, Δ is coassociative with counit ε, Δ and ε are homomorphisms of algebras, and S is an antipode. It costs about
// Dim^6 operations, so it is meant for small Dim.
func (T *Table[E]) Check() error {
	F, n := T.F, T.Dim
	b := func(i int) []E { return basisVec(F, n, i) }
	// The product on A ⊗ A.
	prod2 := func(u, v []E) []E {
		w := make([]E, n*n)
		for i := range w {
			w[i] = F.Zero()
		}
		for i := range u {
			if F.IsZero(u[i]) {
				continue
			}
			for j := range v {
				if F.IsZero(v[j]) {
					continue
				}
				x := T.Mul[i/n][j/n]
				y := T.Mul[i%n][j%n]
				c := F.Mul(u[i], v[j])
				for a := range x {
					if F.IsZero(x[a]) {
						continue
					}
					for bb := range y {
						w[a*n+bb] = F.Add(w[a*n+bb], F.Mul(c, F.Mul(x[a], y[bb])))
					}
				}
			}
		}
		return w
	}
	for i := 0; i < n; i++ {
		if !equal(F, T.Prod(T.Unit, b(i)), b(i)) {
			return fmt.Errorf("1 is not a unit")
		}
		for j := 0; j < n; j++ {
			if !equal(F, T.Prod(b(i), b(j)), T.Prod(b(j), b(i))) {
				return fmt.Errorf("not commutative")
			}
			bij := T.Prod(b(i), b(j))
			if !equal(F, T.Coprod(bij), prod2(T.Coprod(b(i)), T.Coprod(b(j)))) {
				return fmt.Errorf("Δ is not multiplicative")
			}
			if !T.F.IsZero(F.Sub(T.counit(bij), F.Mul(T.Counit[i], T.Counit[j]))) {
				return fmt.Errorf("ε is not multiplicative")
			}
			for k := 0; k < n; k++ {
				if !equal(F, T.Prod(bij, b(k)), T.Prod(b(i), T.Prod(b(j), b(k)))) {
					return fmt.Errorf("not associative")
				}
			}
		}
	}
	if !equal(F, T.Coprod(T.Unit), T.tensor(T.Unit, T.Unit)) || !F.IsZero(F.Sub(T.counit(T.Unit), F.One())) {
		return fmt.Errorf("Δ or ε does not keep 1")
	}
	for k := 0; k < n; k++ {
		d := T.Coprod(b(k))
		// (Δ ⊗ id)Δ and (id ⊗ Δ)Δ, with the index (a n + c) n + e of b_a ⊗ b_c ⊗ b_e.
		left := make([]E, n*n*n)
		right := make([]E, n*n*n)
		for i := range left {
			left[i], right[i] = F.Zero(), F.Zero()
		}
		el, er := T.zero(), T.zero()
		sl, sr := T.zero(), T.zero()
		for ij, c := range d {
			if F.IsZero(c) {
				continue
			}
			i, j := ij/n, ij%n
			for ac, x := range T.Comul[i] {
				left[ac*n+j] = F.Add(left[ac*n+j], F.Mul(c, x))
			}
			for ce, x := range T.Comul[j] {
				right[i*n*n+ce] = F.Add(right[i*n*n+ce], F.Mul(c, x))
			}
			for m := range el {
				if m == j {
					el[m] = F.Add(el[m], F.Mul(c, T.Counit[i]))
				}
				if m == i {
					er[m] = F.Add(er[m], F.Mul(c, T.Counit[j]))
				}
			}
			cs := T.Prod(T.Antipode[i], b(j))
			cr := T.Prod(b(i), T.Antipode[j])
			for m := range sl {
				sl[m] = F.Add(sl[m], F.Mul(c, cs[m]))
				sr[m] = F.Add(sr[m], F.Mul(c, cr[m]))
			}
		}
		if !equal(F, left, right) {
			return fmt.Errorf("Δ is not coassociative")
		}
		if !equal(F, el, b(k)) || !equal(F, er, b(k)) {
			return fmt.Errorf("ε is not a counit")
		}
		e := make([]E, n)
		for m := range e {
			e[m] = F.Mul(T.Counit[k], T.Unit[m])
		}
		if !equal(F, sl, e) || !equal(F, sr, e) {
			return fmt.Errorf("S is not an antipode")
		}
	}
	return nil
}

// Dual returns the dual Hopf algebra A* in the dual basis: the product of A* is the transpose of Δ, its
// comultiplication is the transpose of the product, its unit is ε, its counit is evaluation at 1, and its antipode is
// the transpose of S.
func (T *Table[E]) Dual() *Table[E] {
	n, F := T.Dim, T.F
	D := &Table[E]{F: F, Dim: n, Unit: append([]E(nil), T.Counit...), Counit: append([]E(nil), T.Unit...)}
	// region dual
	D.Mul = make([][][]E, n)
	for i := 0; i < n; i++ {
		D.Mul[i] = make([][]E, n)
		for j := 0; j < n; j++ {
			D.Mul[i][j] = make([]E, n)
			for k := 0; k < n; k++ {
				D.Mul[i][j][k] = T.Comul[k][i*n+j]
			}
		}
	}
	D.Comul = make([][]E, n)
	D.Antipode = make([][]E, n)
	for k := 0; k < n; k++ {
		D.Comul[k] = make([]E, n*n)
		D.Antipode[k] = make([]E, n)
		for i := 0; i < n; i++ {
			for j := 0; j < n; j++ {
				D.Comul[k][i*n+j] = T.Mul[i][j][k]
			}
			D.Antipode[k][i] = T.Antipode[i][k]
		}
	}
	// endregion
	return D
}

// GroupLikes returns the grouplike elements g, with Δ(g) = g ⊗ g and ε(g) = 1, of a Hopf algebra over F_p, by a
// search through all p^Dim vectors. For the Hopf algebra O(G)* these are the points G(F_p).
func GroupLikes(T *Table[int64]) [][]int64 {
	p := T.F.Char()
	total := int64(1)
	for i := 0; i < T.Dim; i++ {
		total *= p
		if total > 1<<22 {
			panic("hopf: too many vectors to search")
		}
	}
	var out [][]int64
	v := make([]int64, T.Dim)
	for c := int64(0); c < total; c++ {
		x := c
		for i := range v {
			v[i] = x % p
			x /= p
		}
		if T.counit(v) == 1 && equal(T.F, T.Coprod(v), T.tensor(v, v)) {
			out = append(out, append([]int64(nil), v...))
		}
	}
	return out
}

// PrimitiveDim returns the dimension of the space of the primitive elements a, with Δ(a) = a ⊗ 1 + 1 ⊗ a.
func (T *Table[E]) PrimitiveDim() int {
	n, F := T.Dim, T.F
	rows := make([][]E, n*n)
	for r := range rows {
		rows[r] = make([]E, n)
	}
	for k := 0; k < n; k++ {
		bk := basisVec(F, n, k)
		d := T.Coprod(bk)
		l, r := T.tensor(bk, T.Unit), T.tensor(T.Unit, bk)
		for i := range d {
			rows[i][k] = F.Sub(F.Sub(d[i], l[i]), r[i])
		}
	}
	return n - rank(F, rows)
}

// Reduced tells whether the algebra has no nonzero nilpotent element, in characteristic p. The Frobenius a ↦ a^p is
// F_p-linear, and the algebra is reduced exactly when it is injective.
func Reduced(T *Table[int64]) bool {
	p := int(T.F.Char())
	rows := make([][]int64, T.Dim)
	for k := 0; k < T.Dim; k++ {
		rows[k] = T.Power(basisVec[int64](T.F, T.Dim, k), p)
	}
	return rank[int64](T.F, rows) == T.Dim
}

// IsoFromGenerator tests whether x ↦ y extends to an isomorphism of Hopf algebras from H, a finite Hopf algebra with
// one generator x, onto T. It checks that the relations of H hold for y, that the powers of y that correspond to the
// basis of H are a basis of T, and that Δ and ε agree on x and y. A bijective homomorphism of bialgebras also respects
// the antipodes, since the antipode of a bialgebra is unique.
func IsoFromGenerator[E any](H *Hopf[E], T *Table[E], y []E) error {
	if H.R.N != 1 {
		return fmt.Errorf("%s: more than one generator", H.Name)
	}
	F, n := T.F, T.Dim
	basis, ok := H.R.StandardMonomials(H.GB, n)
	if !ok || len(basis) != n {
		return fmt.Errorf("%s: dimensions differ", H.Name)
	}
	value := func(f Poly[E]) []E {
		v := T.zero()
		for _, t := range f {
			w := T.Power(y, t.Exp[0])
			for k := range v {
				v[k] = F.Add(v[k], F.Mul(t.Coef, w[k]))
			}
		}
		return v
	}
	for _, f := range H.Rels {
		if !equal(F, value(f), T.zero()) {
			return fmt.Errorf("%s: a relation fails for the image", H.Name)
		}
	}
	rows := make([][]E, n)
	for i, e := range basis {
		rows[i] = T.Power(y, e[0])
	}
	if rank(F, rows) != n {
		return fmt.Errorf("%s: the map is not bijective", H.Name)
	}
	d := make([]E, n*n)
	for i := range d {
		d[i] = F.Zero()
	}
	for _, t := range H.Delta[0] {
		w := T.tensor(T.Power(y, t.Exp[0]), T.Power(y, t.Exp[1]))
		for i := range d {
			d[i] = F.Add(d[i], F.Mul(t.Coef, w[i]))
		}
	}
	if !equal(F, d, T.Coprod(y)) {
		return fmt.Errorf("%s: Δ does not agree", H.Name)
	}
	if !F.IsZero(F.Sub(T.counit(y), H.Counit[0])) {
		return fmt.Errorf("%s: ε does not agree", H.Name)
	}
	return nil
}

// ConstantGroup returns the Hopf algebra F^Γ of the functions on a finite group Γ, given by its multiplication table
// mul[a][b] = ab on the elements 0, ..., n-1. The basis is δ_0, ..., δ_(n-1), with δ_g δ_h = δ_g when g = h and 0
// otherwise, Δ(δ_g) = Σ_(ab = g) δ_a ⊗ δ_b, ε(δ_g) = 1 for g = e and 0 otherwise, and S(δ_g) = δ_(g^(-1)).
func ConstantGroup[E any](F Field[E], mul [][]int) *Table[E] {
	n := len(mul)
	e := -1
	for a := 0; a < n; a++ {
		isUnit := true
		for b := 0; b < n; b++ {
			if mul[a][b] != b || mul[b][a] != b {
				isUnit = false
				break
			}
		}
		if isUnit {
			e = a
		}
	}
	if e < 0 {
		panic("hopf: the table has no unit element")
	}
	T := &Table[E]{F: F, Dim: n}
	T.Mul = make([][][]E, n)
	for g := 0; g < n; g++ {
		T.Mul[g] = make([][]E, n)
		for h := 0; h < n; h++ {
			T.Mul[g][h] = T.zero()
			if g == h {
				T.Mul[g][h][g] = F.One()
			}
		}
		row := make([]E, n*n)
		for i := range row {
			row[i] = F.Zero()
		}
		for a := 0; a < n; a++ {
			for b := 0; b < n; b++ {
				if mul[a][b] == g {
					row[a*n+b] = F.One()
				}
			}
		}
		T.Comul = append(T.Comul, row)
		if g == e {
			T.Counit = append(T.Counit, F.One())
		} else {
			T.Counit = append(T.Counit, F.Zero())
		}
		for h := 0; h < n; h++ {
			if mul[g][h] == e {
				T.Antipode = append(T.Antipode, basisVec(F, n, h))
			}
		}
	}
	T.Unit = make([]E, n)
	for g := range T.Unit {
		T.Unit[g] = F.One()
	}
	return T
}

// Points returns the points of the group scheme with coordinates in F_p: the vectors x in F_p^N at which all
// relations vanish, found by a search through all p^N vectors.
func Points(H *Hopf[int64]) [][]int64 {
	p, N := H.R.F.Char(), H.R.N
	total := int64(1)
	for i := 0; i < N; i++ {
		total *= p
		if total > 1<<24 {
			panic("hopf: too many vectors to search")
		}
	}
	var out [][]int64
	x := make([]int64, N)
	for c := int64(0); c < total; c++ {
		y := c
		for i := range x {
			x[i] = y % p
			y /= p
		}
		ok := true
		for _, f := range H.Rels {
			if H.R.Eval(f, x) != 0 {
				ok = false
				break
			}
		}
		if ok {
			out = append(out, append([]int64(nil), x...))
		}
	}
	return out
}
