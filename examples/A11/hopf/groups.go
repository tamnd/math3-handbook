package hopf

import "fmt"

// The group schemes of Section 1.2. Each constructor returns the Hopf algebra with Δ, ε and S on the generators.

// primitive returns the rings of one generator and of its tensor square, and Δx for a primitive x: Δx = x ⊗ 1 + 1 ⊗ x.
func primitive[E any](F Field[E]) (Ring[E], Ring[E], Poly[E]) {
	R, R2 := Ring[E]{F, 1}, Ring[E]{F, 2}
	return R, R2, R2.Add(R2.Var(0), R2.Var(1))
}

// Ga is the additive group: A = F[x], with x primitive, ε(x) = 0 and S(x) = -x.
func Ga[E any](F Field[E]) *Hopf[E] {
	R, _, d := primitive(F)
	return New("G_a", R, nil, []Poly[E]{d}, []E{F.Zero()}, []Poly[E]{R.Neg(R.Var(0))})
}

// Gm is the multiplicative group: A = F[x, t]/(xt - 1), with t = x^(-1), x and t grouplike, ε = 1 and S(x) = t.
func Gm[E any](F Field[E]) *Hopf[E] {
	// region gm
	R, R2 := Ring[E]{F, 2}, Ring[E]{F, 4}
	rel := R.Sub(R.Mul(R.Var(0), R.Var(1)), R.Int(1))
	delta := []Poly[E]{R2.Mul(R2.Var(0), R2.Var(2)), R2.Mul(R2.Var(1), R2.Var(3))}
	return New("G_m", R, []Poly[E]{rel}, delta, []E{F.One(), F.One()}, []Poly[E]{R.Var(1), R.Var(0)})
	// endregion
}

// Mu is the group of n-th roots of unity: A = F[x]/(x^n - 1), with x grouplike and S(x) = x^(n-1).
func Mu[E any](F Field[E], n int) *Hopf[E] {
	R, R2 := Ring[E]{F, 1}, Ring[E]{F, 2}
	rel := R.Sub(R.Pow(R.Var(0), n), R.Int(1))
	delta := []Poly[E]{R2.Mul(R2.Var(0), R2.Var(1))}
	return New(fmt.Sprintf("mu_%d", n), R, []Poly[E]{rel}, delta, []E{F.One()}, []Poly[E]{R.Pow(R.Var(0), n-1)})
}

// AlphaP is α_p in characteristic p: A = F[x]/(x^p), with x primitive.
func AlphaP[E any](F Field[E]) *Hopf[E] {
	R, _, d := primitive(F)
	rel := R.Pow(R.Var(0), int(F.Char()))
	return New("alpha_p", R, []Poly[E]{rel}, []Poly[E]{d}, []E{F.Zero()}, []Poly[E]{R.Neg(R.Var(0))})
}

// ConstantZp is the constant group Z/p in characteristic p: A = F[x]/(x^p - x), with x primitive. Here x is the
// function that sends the class of n in Z/p to the class of n in F_p.
func ConstantZp[E any](F Field[E]) *Hopf[E] {
	R, _, d := primitive(F)
	rel := R.Sub(R.Pow(R.Var(0), int(F.Char())), R.Var(0))
	return New("Z/p", R, []Poly[E]{rel}, []Poly[E]{d}, []E{F.Zero()}, []Poly[E]{R.Neg(R.Var(0))})
}

// varMatrix returns the n × n matrix of the variables x_(off + i n + j) of S.
func varMatrix[E any](S Ring[E], n, off int) [][]Poly[E] {
	m := make([][]Poly[E], n)
	for i := range m {
		m[i] = make([]Poly[E], n)
		for j := range m[i] {
			m[i][j] = S.Var(off + i*n + j)
		}
	}
	return m
}

// det returns the determinant of a square matrix of polynomials, by expansion along the first row.
func det[E any](S Ring[E], m [][]Poly[E]) Poly[E] {
	n := len(m)
	if n == 0 {
		return S.Int(1)
	}
	var d Poly[E]
	for j := 0; j < n; j++ {
		t := S.Mul(m[0][j], det(S, minor(m, 0, j)))
		if j%2 == 1 {
			t = S.Neg(t)
		}
		d = S.Add(d, t)
	}
	return d
}

func minor[E any](m [][]Poly[E], r, c int) [][]Poly[E] {
	var out [][]Poly[E]
	for i := range m {
		if i == r {
			continue
		}
		var row []Poly[E]
		for j := range m[i] {
			if j != c {
				row = append(row, m[i][j])
			}
		}
		out = append(out, row)
	}
	return out
}

// adjugate returns the matrix adj(m) with m adj(m) = adj(m) m = det(m) 1.
func adjugate[E any](S Ring[E], m [][]Poly[E]) [][]Poly[E] {
	n := len(m)
	a := make([][]Poly[E], n)
	for i := range a {
		a[i] = make([]Poly[E], n)
		for j := range a[i] {
			c := det(S, minor(m, j, i))
			if (i+j)%2 == 1 {
				c = S.Neg(c)
			}
			a[i][j] = c
		}
	}
	return a
}

// matDelta returns Δx_ij = Σ_l x_il ⊗ x_lj for the n × n matrix of the first n^2 of N generators.
func matDelta[E any](S2 Ring[E], n, N int) []Poly[E] {
	d := make([]Poly[E], 0, n*n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			var s Poly[E]
			for l := 0; l < n; l++ {
				s = S2.Add(s, S2.Mul(S2.Var(i*n+l), S2.Var(N+l*n+j)))
			}
			d = append(d, s)
		}
	}
	return d
}

func identityCounit[E any](F Field[E], n int) []E {
	e := make([]E, 0, n*n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			if i == j {
				e = append(e, F.One())
			} else {
				e = append(e, F.Zero())
			}
		}
	}
	return e
}

func flatten[E any](m [][]Poly[E]) []Poly[E] {
	var out []Poly[E]
	for _, row := range m {
		out = append(out, row...)
	}
	return out
}

// GL is GL_n: A = F[x_ij, t]/(t det - 1). The generator t = 1/det is the last one, with Δt = t ⊗ t, ε(t) = 1 and
// S(t) = det. The antipode of x_ij is t times the (i, j) entry of the adjugate matrix.
func GL[E any](F Field[E], n int) *Hopf[E] {
	N := n*n + 1
	R, R2 := Ring[E]{F, N}, Ring[E]{F, 2 * N}
	x := varMatrix(R, n, 0)
	t := R.Var(n * n)
	D := det(R, x)
	rel := R.Sub(R.Mul(t, D), R.Int(1))
	delta := append(matDelta(R2, n, N), R2.Mul(R2.Var(n*n), R2.Var(N+n*n)))
	counit := append(identityCounit(F, n), F.One())
	var anti []Poly[E]
	for _, a := range flatten(adjugate(R, x)) {
		anti = append(anti, R.Mul(t, a))
	}
	anti = append(anti, D)
	return New(fmt.Sprintf("GL_%d", n), R, []Poly[E]{rel}, delta, counit, anti)
}

// SL is SL_n: A = F[x_ij]/(det - 1), with S(x_ij) the (i, j) entry of the adjugate matrix.
func SL[E any](F Field[E], n int) *Hopf[E] {
	N := n * n
	R, R2 := Ring[E]{F, N}, Ring[E]{F, 2 * N}
	x := varMatrix(R, n, 0)
	rel := R.Sub(det(R, x), R.Int(1))
	return New(fmt.Sprintf("SL_%d", n), R, []Poly[E]{rel}, matDelta(R2, n, N), identityCounit(F, n), flatten(adjugate(R, x)))
}

// constMatrix returns the matrix c as constant polynomials.
func constMatrix[E any](S Ring[E], c [][]int64) [][]Poly[E] {
	m := make([][]Poly[E], len(c))
	for i := range c {
		for _, v := range c[i] {
			m[i] = append(m[i], S.Int(v))
		}
	}
	return m
}

func matMul[E any](S Ring[E], a, b [][]Poly[E]) [][]Poly[E] {
	out := make([][]Poly[E], len(a))
	for i := range a {
		out[i] = make([]Poly[E], len(b[0]))
		for j := range b[0] {
			for l := range b {
				out[i][j] = S.Add(out[i][j], S.Mul(a[i][l], b[l][j]))
			}
		}
	}
	return out
}

func transpose[E any](a [][]Poly[E]) [][]Poly[E] {
	out := make([][]Poly[E], len(a[0]))
	for j := range out {
		for i := range a {
			out[j] = append(out[j], a[i][j])
		}
	}
	return out
}

// formGroup returns the group of the matrices g with g^T Q g = Q for an invertible matrix Q with inverse Qinv. Its
// relations are the entries (i, j) with i <= j of g^T Q g - Q, or with i < j when skew is true, and det - 1 when
// special is true. The antipode is S(g) = Q^(-1) g^T Q.
func formGroup[E any](F Field[E], name string, Q, Qinv [][]int64, skew, special bool) *Hopf[E] {
	n := len(Q)
	N := n * n
	R, R2 := Ring[E]{F, N}, Ring[E]{F, 2 * N}
	x := varMatrix(R, n, 0)
	q := constMatrix(R, Q)
	m := matMul(R, matMul(R, transpose(x), q), x)
	var rels []Poly[E]
	for i := 0; i < n; i++ {
		for j := i; j < n; j++ {
			if skew && i == j {
				continue
			}
			rels = append(rels, R.Sub(m[i][j], q[i][j]))
		}
	}
	if special {
		rels = append(rels, R.Sub(det(R, x), R.Int(1)))
	}
	anti := flatten(matMul(R, matMul(R, constMatrix(R, Qinv), transpose(x)), q))
	return New(name, R, rels, matDelta(R2, n, N), identityCounit(F, n), anti)
}

// Sp is Sp_2n, the matrices g with g^T J g = J for J = [[0, 1], [-1, 0]] in blocks of size n. Here S(g) = -J g^T J.
func Sp[E any](F Field[E], n int) *Hopf[E] {
	J := make([][]int64, 2*n)
	Jinv := make([][]int64, 2*n)
	for i := range J {
		J[i] = make([]int64, 2*n)
		Jinv[i] = make([]int64, 2*n)
	}
	for i := 0; i < n; i++ {
		J[i][n+i], J[n+i][i] = 1, -1
		Jinv[i][n+i], Jinv[n+i][i] = -1, 1
	}
	return formGroup(F, fmt.Sprintf("Sp_%d", 2*n), J, Jinv, true, false)
}

// Orthogonal is O(q) for q(v) = v^T Q v with a symmetric invertible integer matrix Q, and SO(q) when special is
// true. The field must have characteristic different from 2, and Qinv is the inverse of Q over the field: the caller
// gives it as an integer matrix c with Q c = d 1 and the integer d, which must be a unit in the field.
func Orthogonal[E any](F Field[E], Q, c [][]int64, d int64, special bool) *Hopf[E] {
	if F.Char() == 2 {
		panic("hopf: O(q) by g^T Q g = Q needs characteristic different from 2")
	}
	n := len(Q)
	N := n * n
	R := Ring[E]{F, N}
	name := "O(q)"
	if special {
		name = "SO(q)"
	}
	H := formGroup(F, name, Q, c, false, special)
	// formGroup used c as the inverse; divide the antipode by d.
	inv := F.Inv(F.Int(d))
	for i := range H.Antipode {
		H.Antipode[i] = R.Scale(H.Antipode[i], inv)
	}
	return H
}
