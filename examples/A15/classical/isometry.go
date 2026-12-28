package classical

import (
	"math/rand/v2"

	"github.com/tamnd/math3-handbook/examples/A15/linear"
)

// Random returns an isometry of f. Each isometry has the same chance. It is
// alg:liet-isometry: the images of the basis vectors are chosen one by one.
func (f *Form) Random(r *rand.Rand) linear.Mat {
	// region isometry
	g := linear.Diag(make([]int, f.N)...)
	for i := range f.N {
		b := unit(f.N, i)
		x0, kernel := f.solve(g, i) // the solutions of B(gb_j, x) = B(b_j, b_i) for j < i
		for {
			x := append([]int(nil), x0...)
			for _, w := range kernel {
				c := r.IntN(f.Field.Q)
				for k := range x {
					x[k] = f.Add[x[k]][f.Mul[c][w[k]]]
				}
			}
			if !zero(x) && f.Value(x) == f.Value(b) {
				for k := range x {
					g[k][i] = x[k]
				}
				break
			}
		}
	}
	// endregion
	return g
}

func zero(v []int) bool {
	for _, a := range v {
		if a != 0 {
			return false
		}
	}
	return true
}

// solve returns one solution x of the i equations B(gb_j, x) = B(b_j, b_i)
// with j < i, and a basis of the solutions of the equations B(gb_j, x) = 0.
func (f *Form) solve(g linear.Mat, i int) (x0 []int, kernel [][]int) {
	rows := make([][]int, i)
	for j := range rows {
		rows[j] = make([]int, f.N+1)
		for k := range f.N {
			rows[j][k] = f.B(column(g, j), unit(f.N, k))
		}
		rows[j][f.N] = f.Gram[j][i]
	}
	pivots, rank := make([]int, 0, i), 0
	for c := 0; c < f.N && rank < i; c++ {
		p := rank
		for p < i && rows[p][c] == 0 {
			p++
		}
		if p == i {
			continue
		}
		rows[p], rows[rank] = rows[rank], rows[p]
		s := f.Inv(rows[rank][c])
		for k := range rows[rank] {
			rows[rank][k] = f.Mul[s][rows[rank][k]]
		}
		for p := range rows {
			if s := f.Neg(rows[p][c]); p != rank && s != 0 {
				for k := range rows[p] {
					rows[p][k] = f.Add[rows[p][k]][f.Mul[s][rows[rank][k]]]
				}
			}
		}
		pivots, rank = append(pivots, c), rank+1
	}
	x0 = make([]int, f.N)
	free := map[int]bool{}
	for c := range f.N {
		free[c] = true
	}
	for j, c := range pivots {
		x0[c], free[c] = rows[j][f.N], false
	}
	for c := range f.N {
		if free[c] {
			w := unit(f.N, c)
			for j, p := range pivots {
				w[p] = f.Neg(rows[j][c])
			}
			kernel = append(kernel, w)
		}
	}
	return x0, kernel
}

// Transvection returns v -> v + cB(a, v)a, the transvection of an alternating
// or a Hermitian form.
func (f *Form) Transvection(a []int, c int) linear.Mat {
	return f.matrix(func(v []int) int { return f.Mul[c][f.B(a, v)] }, a)
}

// Reflection returns v -> v - B(a, v)Q(a)^(-1)a, the reflection of a quadratic
// form for a vector a with Q(a) other than 0.
func (f *Form) Reflection(a []int) linear.Mat {
	c := f.Neg(f.Inv(f.Value(a)))
	return f.matrix(func(v []int) int { return f.Mul[c][f.B(a, v)] }, a)
}

// matrix returns the matrix of v -> v + s(v)a.
func (f *Form) matrix(s func([]int) int, a []int) linear.Mat {
	m := linear.One(f.N)
	for j := range f.N {
		c := s(unit(f.N, j))
		for i := range f.N {
			m[i][j] = f.Add[m[i][j]][f.Mul[c][a[i]]]
		}
	}
	return m
}

// Generators returns all transvections of an alternating or a Hermitian form,
// and all reflections of a quadratic form.
func (f *Form) Generators() (ms []linear.Mat) {
	for _, v := range f.Points(f.N) {
		switch value := f.Value(v); {
		case f.Kind == Quadratic && value != 0 && !zero(f.polar(v)):
			ms = append(ms, f.Reflection(v))
		case f.Kind != Quadratic && value == 0:
			for c := 1; c < f.Field.Q; c++ {
				if f.Kind == Alternating || f.Add[c][f.Bar(c)] == 0 {
					ms = append(ms, f.Transvection(v, c))
				}
			}
		}
	}
	return ms
}

// polar returns the values B(v, b_j) on the basis.
func (f *Form) polar(v []int) []int {
	w := make([]int, f.N)
	for j := range w {
		w[j] = f.B(v, unit(f.N, j))
	}
	return w
}
