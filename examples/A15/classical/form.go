// Package classical computes with the groups of Chapter 9 of A15: the
// matrices that keep an alternating, a Hermitian or a quadratic form over a
// finite field. It counts isotropic vectors, chooses random isometries, has
// the orders of the groups, and follows S_8 into O_6^+(2).
package classical

import "github.com/tamnd/math3-handbook/examples/A15/linear"

// Kind is one of the three kinds of forms.
type Kind int

// The three kinds of forms of def:liet-forms.
const (
	Alternating Kind = iota
	Hermitian
	Quadratic
)

// Form is a form on the column vectors of length N over a field. The Hermitian
// forms need a field with r*r elements.
type Form struct {
	*linear.Field
	Kind Kind
	N    int
	Gram linear.Mat // the numbers B(b_i, b_j) for the standard basis b_i
	Diag []int      // the numbers Q(b_i), for a quadratic form
}

// plane writes the hyperbolic plane into the rows and columns i and i+1.
func (f *Form) plane(i int) {
	f.Gram[i][i+1], f.Gram[i+1][i] = 1, 1
	if f.Kind == Alternating {
		f.Gram[i+1][i] = f.Neg(1)
	}
}

// Symplectic returns the alternating form on dimension 2m whose basis consists
// of m hyperbolic pairs e_1, f_1, e_2, f_2, ...
func Symplectic(k *linear.Field, m int) *Form {
	f := &Form{Field: k, Kind: Alternating, N: 2 * m, Gram: linear.Diag(make([]int, 2*m)...)}
	for i := 0; i < f.N; i += 2 {
		f.plane(i)
	}
	return f
}

// Unitary returns the Hermitian form on dimension n with floor(n/2) hyperbolic
// pairs and, for odd n, a last vector u with B(u, u) = 1.
func Unitary(k *linear.Field, n int) *Form {
	f := &Form{Field: k, Kind: Hermitian, N: n, Gram: linear.Diag(make([]int, n)...)}
	for i := 0; i+1 < n; i += 2 {
		f.plane(i)
	}
	if n%2 == 1 {
		f.Gram[n-1][n-1] = 1
	}
	return f
}

// Orthogonal returns the quadratic form of thm:liet-forms on dimension n. For
// even n the sign is +1 or -1. For odd n the last vector has the value c.
func Orthogonal(k *linear.Field, n, sign, c int) *Form {
	f := &Form{Field: k, Kind: Quadratic, N: n, Gram: linear.Diag(make([]int, n)...), Diag: make([]int, n)}
	pairs := n / 2
	if n%2 == 1 {
		f.Diag[n-1], f.Gram[n-1][n-1] = c, k.Add[c][c]
	} else if sign < 0 {
		pairs--
	}
	for i := range pairs {
		f.plane(2 * i)
	}
	if pairs < n/2 { // the form x^2 + sxy + ty^2 without a zero
		s, t := irreducible(k)
		i := n - 2
		f.Diag[i], f.Diag[i+1] = 1, t
		f.Gram[i][i], f.Gram[i+1][i+1] = k.Add[1][1], k.Add[t][t]
		f.Gram[i][i+1], f.Gram[i+1][i] = s, s
	}
	return f
}

// irreducible returns s, t such that x^2 + sx + t has no root in the field.
func irreducible(k *linear.Field) (s, t int) {
	for s = range k.Q {
		for t = 1; t < k.Q; t++ {
			root := false
			for x := range k.Q {
				root = root || k.Add[k.Mul[x][k.Add[x][s]]][t] == 0
			}
			if !root {
				return s, t
			}
		}
	}
	panic("each finite field has an irreducible polynomial of degree 2")
}

// Bar returns a^r in the field with r*r elements for a Hermitian form, and a
// for the other forms.
func (f *Form) Bar(a int) int {
	if f.Kind == Hermitian {
		return f.Pow(a, f.Root())
	}
	return a
}

// Root returns the q of the group: the field has q*q elements for a Hermitian
// form and q elements otherwise.
func (f *Form) Root() int {
	q := f.Field.Q
	if f.Kind == Hermitian {
		for q = 2; q*q < f.Field.Q; q++ {
		}
	}
	return q
}

// B returns the value B(u, v) of the form, for a quadratic form the value of
// its polar form.
func (f *Form) B(u, v []int) (sum int) {
	for i, a := range u {
		a = f.Bar(a)
		for j, b := range v {
			sum = f.Add[sum][f.Mul[f.Mul[a][f.Gram[i][j]]][b]]
		}
	}
	return sum
}

// Value returns Q(v) for a quadratic form and B(v, v) for the other forms.
func (f *Form) Value(v []int) (sum int) {
	if f.Kind != Quadratic {
		return f.B(v, v)
	}
	for i, a := range v {
		sum = f.Add[sum][f.Mul[f.Diag[i]][f.Mul[a][a]]]
		for j := range i {
			sum = f.Add[sum][f.Mul[f.Gram[i][j]][f.Mul[a][v[j]]]]
		}
	}
	return sum
}

// Vectors lists all vectors. The zero vector is the first one.
func (f *Form) Vectors() (vs [][]int) {
	total := 1
	for range f.N {
		total *= f.Field.Q
	}
	for a := range total {
		v := make([]int, f.N)
		for i := f.N - 1; i >= 0; i-- {
			v[i], a = a%f.Field.Q, a/f.Field.Q
		}
		vs = append(vs, v)
	}
	return vs
}

// Isotropic lists the isotropic vectors, without the zero vector.
func (f *Form) Isotropic() (vs [][]int) {
	for _, v := range f.Vectors()[1:] {
		if f.Value(v) == 0 {
			vs = append(vs, v)
		}
	}
	return vs
}

// Keeps reports whether the matrix g is an isometry. It compares the values on
// the basis, which is enough.
func (f *Form) Keeps(g linear.Mat) bool {
	for i := range g {
		u := column(g, i)
		if f.Value(u) != f.Value(unit(f.N, i)) {
			return false
		}
		for j := range g {
			if f.B(u, column(g, j)) != f.Gram[i][j] {
				return false
			}
		}
	}
	return f.Det(g) != 0
}

func column(g linear.Mat, j int) []int {
	v := make([]int, len(g))
	for i := range g {
		v[i] = g[i][j]
	}
	return v
}

func unit(n, i int) []int {
	v := make([]int, n)
	v[i] = 1
	return v
}
