package hopf

import "fmt"

// Hopf is a commutative Hopf algebra A = F[x_0, ..., x_(N-1)]/I. The comultiplication is given on the generators by
// polynomials in 2N variables, where x_j stands for x_j ⊗ 1 and x_(N+j) for 1 ⊗ x_j. The counit is given by the values
// ε(x_i), which are the coordinates of the unit element e, and the antipode by polynomials S(x_i) in N variables.
type Hopf[E any] struct {
	Name     string
	R        Ring[E]
	Rels     []Poly[E] // generators of the ideal I
	GB       []Poly[E] // the reduced Groebner basis of I
	Delta    []Poly[E]
	Counit   []E
	Antipode []Poly[E]
}

// New returns the Hopf algebra with the given data and computes the Groebner basis of its ideal.
func New[E any](name string, R Ring[E], rels, delta []Poly[E], counit []E, antipode []Poly[E]) *Hopf[E] {
	return &Hopf[E]{name, R, rels, R.Groebner(rels), delta, counit, antipode}
}

// tensor returns the ring of k copies of the generators and the Groebner basis of the ideal of A ⊗ ... ⊗ A in it. The
// union of the shifted bases is a Groebner basis, since leading monomials from different copies are coprime.
func (H *Hopf[E]) tensor(k int) (Ring[E], []Poly[E]) {
	S := Ring[E]{H.R.F, k * H.R.N}
	var G []Poly[E]
	for c := 0; c < k; c++ {
		for _, g := range H.GB {
			G = append(G, H.R.Shift(g, c*H.R.N, S))
		}
	}
	return S, G
}

// shifted returns the generators x_0, ..., x_(N-1) placed in copy c of a ring with k copies.
func (H *Hopf[E]) shifted(c int, S Ring[E]) []Poly[E] {
	out := make([]Poly[E], H.R.N)
	for j := range out {
		out[j] = S.Var(c*H.R.N + j)
	}
	return out
}

// Check tests the axioms of a commutative Hopf algebra on the generators: Δ, ε and S are well defined on A, Δ is
// coassociative, ε is a counit, and S is an antipode. These maps are homomorphisms of algebras, since A is commutative,
// so the identities hold on all of A when they hold on the generators.
func (H *Hopf[E]) Check() error {
	R, N, F := H.R, H.R.N, H.R.F
	R2, G2 := H.tensor(2)
	R3, G3 := H.tensor(3)
	isZero := func(S Ring[E], G []Poly[E], p Poly[E]) bool { return len(S.NormalForm(p, G)) == 0 }
	for _, f := range H.Rels {
		if !isZero(R2, G2, R.Compose(f, H.Delta, R2)) {
			return fmt.Errorf("%s: Δ is not defined on A", H.Name)
		}
		if !F.IsZero(R.Eval(f, H.Counit)) {
			return fmt.Errorf("%s: ε is not defined on A", H.Name)
		}
		if !isZero(R, H.GB, R.Compose(f, H.Antipode, R)) {
			return fmt.Errorf("%s: S is not defined on A", H.Name)
		}
	}
	// (Δ ⊗ id)Δ(x_i) and (id ⊗ Δ)Δ(x_i) in A ⊗ A ⊗ A.
	left := make([]Poly[E], 2*N)
	right := make([]Poly[E], 2*N)
	for j := 0; j < N; j++ {
		left[j] = R2.Shift(H.Delta[j], 0, R3)
		left[N+j] = R3.Var(2*N + j)
		right[j] = R3.Var(j)
		right[N+j] = R2.Shift(H.Delta[j], N, R3)
	}
	// (ε ⊗ id)Δ, (id ⊗ ε)Δ, m(S ⊗ id)Δ and m(id ⊗ S)Δ, as substitutions into Δ(x_i).
	epsL := append(make([]Poly[E], 0, 2*N), H.constants()...)
	epsL = append(epsL, H.shifted(0, R)...)
	epsR := append(append(make([]Poly[E], 0, 2*N), H.shifted(0, R)...), H.constants()...)
	antL := append(append(make([]Poly[E], 0, 2*N), H.Antipode...), H.shifted(0, R)...)
	antR := append(append(make([]Poly[E], 0, 2*N), H.shifted(0, R)...), H.Antipode...)
	for i := 0; i < N; i++ {
		d := H.Delta[i]
		if !isZero(R3, G3, R3.Sub(R2.Compose(d, left, R3), R2.Compose(d, right, R3))) {
			return fmt.Errorf("%s: Δ is not coassociative on x_%d", H.Name, i)
		}
		xi := R.Var(i)
		if !isZero(R, H.GB, R.Sub(R2.Compose(d, epsL, R), xi)) || !isZero(R, H.GB, R.Sub(R2.Compose(d, epsR, R), xi)) {
			return fmt.Errorf("%s: ε is not a counit on x_%d", H.Name, i)
		}
		e := R.Const(H.Counit[i])
		if !isZero(R, H.GB, R.Sub(R2.Compose(d, antL, R), e)) || !isZero(R, H.GB, R.Sub(R2.Compose(d, antR, R), e)) {
			return fmt.Errorf("%s: S is not an antipode on x_%d", H.Name, i)
		}
	}
	return nil
}

func (H *Hopf[E]) constants() []Poly[E] {
	out := make([]Poly[E], H.R.N)
	for j := range out {
		out[j] = H.R.Const(H.Counit[j])
	}
	return out
}

// rank returns the rank of a matrix over F, by Gaussian elimination on a copy.
func rank[E any](F Field[E], m [][]E) int {
	a := make([][]E, len(m))
	for i := range m {
		a[i] = append([]E(nil), m[i]...)
	}
	r := 0
	for c := 0; len(a) > 0 && c < len(a[0]); c++ {
		p := -1
		for i := r; i < len(a); i++ {
			if !F.IsZero(a[i][c]) {
				p = i
				break
			}
		}
		if p < 0 {
			continue
		}
		a[r], a[p] = a[p], a[r]
		inv := F.Inv(a[r][c])
		for i := range a {
			if i != r && !F.IsZero(a[i][c]) {
				f := F.Mul(a[i][c], inv)
				for k := c; k < len(a[i]); k++ {
					a[i][k] = F.Sub(a[i][k], F.Mul(f, a[r][k]))
				}
			}
		}
		r++
	}
	return r
}

// LieDim returns dim I_e/I_e^2 = dim Lie(G), where I_e is the kernel of ε. It is N minus the rank of the matrix of
// the linear terms at e of the relations, the Jacobian matrix of the relations at e.
func (H *Hopf[E]) LieDim() int {
	R := H.R
	// region liedim
	var jac [][]E
	for _, f := range H.Rels {
		row := make([]E, R.N)
		for i := range row {
			row[i] = R.Eval(R.Diff(f, i), H.Counit)
		}
		jac = append(jac, row)
	}
	return R.N - rank(R.F, jac)
	// endregion
}

// KrullDim returns the Krull dimension of A.
func (H *Hopf[E]) KrullDim() int { return H.R.KrullDim(H.GB) }

// Dim returns the dimension of A as a vector space, and false when it is larger than limit.
func (H *Hopf[E]) Dim(limit int) (int, bool) {
	b, ok := H.R.StandardMonomials(H.GB, limit)
	return len(b), ok
}

// FrobeniusKernel returns the r-th Frobenius kernel G_(r) for a Hopf algebra whose data have coefficients in the prime
// field F_p. Its ideal is generated by I and the elements F^r(x_i - ε(x_i)) = (x_i - ε(x_i))^(p^r), since ε(x_i)^p =
// ε(x_i) in F_p.
func (H *Hopf[E]) FrobeniusKernel(r int) *Hopf[E] {
	p := H.R.F.Char()
	if p == 0 {
		panic("hopf: the Frobenius needs characteristic p")
	}
	q := 1
	for k := 0; k < r; k++ {
		q *= int(p)
	}
	// region frobenius
	rels := append([]Poly[E](nil), H.Rels...)
	for i := 0; i < H.R.N; i++ {
		rels = append(rels, H.R.Pow(H.R.Sub(H.R.Var(i), H.R.Const(H.Counit[i])), q))
	}
	// endregion
	name := fmt.Sprintf("%s_(%d)", H.Name, r)
	return New(name, H.R, rels, H.Delta, H.Counit, H.Antipode)
}
