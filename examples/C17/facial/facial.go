// Package facial has the programs of Chapter 9 of C17: exact facial
// reduction for small semidefinite systems with rational data.
//
// A system is {X in S^n_+ : <A_i, X> = b_i, i = 1, ..., m}. A face of S^n_+
// is stored as a matrix V whose columns are a basis of a subspace; the face is
// the set of V W V^T with W positive semidefinite. One step looks for y with
// <b, y> = 0 such that Z = sum_i y_i A_i compresses to a nonzero positive
// semidefinite matrix V^T Z V. Then each feasible X = V W V^T has
// <V^T Z V, W> = <b, y> = 0, so W has its range in the kernel of V^T Z V, and
// the face shrinks. A y with V^T Z V positive semidefinite and <b, y> < 0
// shows that the system has no solution. The search for y runs over the
// integer points of a box, so Reduce finds a certificate only if one with
// small integer entries exists; each certificate that it returns is checked
// exactly with math/big.Rat.
package facial

import (
	"fmt"
	"math/big"
)

// Mat is a matrix of rationals, stored by rows.
type Mat [][]*big.Rat

// NewMat returns the r by c zero matrix.
func NewMat(r, c int) Mat {
	m := make(Mat, r)
	for i := range m {
		m[i] = make([]*big.Rat, c)
		for j := range m[i] {
			m[i][j] = new(big.Rat)
		}
	}
	return m
}

// Identity returns the n by n identity matrix.
func Identity(n int) Mat {
	m := NewMat(n, n)
	for i := 0; i < n; i++ {
		m[i][i].SetInt64(1)
	}
	return m
}

// Unit returns the symmetric matrix E_ij + E_ji for i != j and E_ii for
// i = j, with indices from 1 as in the text.
func Unit(n, i, j int) Mat {
	m := NewMat(n, n)
	m[i-1][j-1].SetInt64(1)
	m[j-1][i-1].SetInt64(1)
	return m
}

// Cols returns the number of columns.
func (m Mat) Cols() int {
	if len(m) == 0 {
		return 0
	}
	return len(m[0])
}

// Copy returns a deep copy.
func (m Mat) Copy() Mat {
	c := NewMat(len(m), m.Cols())
	for i := range m {
		for j := range m[i] {
			c[i][j].Set(m[i][j])
		}
	}
	return c
}

// Add returns m + s n.
func (m Mat) Add(s *big.Rat, n Mat) Mat {
	c := m.Copy()
	t := new(big.Rat)
	for i := range c {
		for j := range c[i] {
			c[i][j].Add(c[i][j], t.Mul(s, n[i][j]))
		}
	}
	return c
}

// Mul returns the product m n.
func (m Mat) Mul(n Mat) Mat {
	c := NewMat(len(m), n.Cols())
	t := new(big.Rat)
	for i := range m {
		for j := 0; j < n.Cols(); j++ {
			for k := range n {
				c[i][j].Add(c[i][j], t.Mul(m[i][k], n[k][j]))
			}
		}
	}
	return c
}

// T returns the transpose.
func (m Mat) T() Mat {
	c := NewMat(m.Cols(), len(m))
	for i := range m {
		for j := range m[i] {
			c[j][i].Set(m[i][j])
		}
	}
	return c
}

// Inner returns the trace inner product <m, n> = sum m_ij n_ij.
func Inner(m, n Mat) *big.Rat {
	s, t := new(big.Rat), new(big.Rat)
	for i := range m {
		for j := range m[i] {
			s.Add(s, t.Mul(m[i][j], n[i][j]))
		}
	}
	return s
}

// IsZero reports whether all entries are 0.
func (m Mat) IsZero() bool {
	for i := range m {
		for j := range m[i] {
			if m[i][j].Sign() != 0 {
				return false
			}
		}
	}
	return true
}

// region psd
// PSD reports whether the symmetric matrix m is positive semidefinite, and
// returns its rank when it is. It eliminates with a positive diagonal pivot,
// which leaves the Schur complement; a negative diagonal entry, or a zero
// diagonal entry with a nonzero entry in its row, shows that m is not
// positive semidefinite (a 2 by 2 principal minor is negative).
func PSD(m Mat) (bool, int) {
	a := m.Copy()
	n := len(a)
	alive := make([]bool, n)
	for i := range alive {
		alive[i] = true
	}
	rank := 0
	t := new(big.Rat)
	for {
		p := -1
		for i := 0; i < n; i++ {
			if !alive[i] {
				continue
			}
			switch a[i][i].Sign() {
			case -1:
				return false, 0
			case 1:
				if p < 0 {
					p = i
				}
			}
		}
		if p < 0 {
			// All diagonal entries left are 0: m is PSD exactly when the
			// block left is 0.
			for i := 0; i < n; i++ {
				for j := 0; j < n; j++ {
					if alive[i] && alive[j] && a[i][j].Sign() != 0 {
						return false, 0
					}
				}
			}
			return true, rank
		}
		alive[p] = false
		rank++
		for i := 0; i < n; i++ {
			if !alive[i] || a[i][p].Sign() == 0 {
				continue
			}
			f := new(big.Rat).Quo(a[i][p], a[p][p])
			for j := 0; j < n; j++ {
				if alive[j] {
					a[i][j].Sub(a[i][j], t.Mul(f, a[p][j]))
				}
			}
		}
	}
}

// endregion psd

// Kernel returns a matrix whose columns are a basis of the kernel of m, from
// the reduced row echelon form.
func Kernel(m Mat) Mat {
	a := m.Copy()
	r, c := len(a), m.Cols()
	pivots := []int{}
	row := 0
	t := new(big.Rat)
	for col := 0; col < c && row < r; col++ {
		p := -1
		for i := row; i < r; i++ {
			if a[i][col].Sign() != 0 {
				p = i
				break
			}
		}
		if p < 0 {
			continue
		}
		a[row], a[p] = a[p], a[row]
		inv := new(big.Rat).Inv(a[row][col])
		for j := 0; j < c; j++ {
			a[row][j].Mul(a[row][j], inv)
		}
		for i := 0; i < r; i++ {
			if i != row && a[i][col].Sign() != 0 {
				f := new(big.Rat).Set(a[i][col])
				for j := 0; j < c; j++ {
					a[i][j].Sub(a[i][j], t.Mul(f, a[row][j]))
				}
			}
		}
		pivots = append(pivots, col)
		row++
	}
	isPivot := make([]bool, c)
	for _, p := range pivots {
		isPivot[p] = true
	}
	var basis [][]*big.Rat
	for f := 0; f < c; f++ {
		if isPivot[f] {
			continue
		}
		v := make([]*big.Rat, c)
		for j := range v {
			v[j] = new(big.Rat)
		}
		v[f].SetInt64(1)
		for k, p := range pivots {
			v[p].Neg(a[k][f])
		}
		basis = append(basis, v)
	}
	k := NewMat(c, len(basis))
	for j, v := range basis {
		for i := range v {
			k[i][j].Set(v[i])
		}
	}
	return k
}

// System is {X in S^n_+ : <A[i], X> = B[i]}.
type System struct {
	N int
	A []Mat
	B []*big.Rat
}

// Adjoint returns A^* y = sum_i y_i A_i.
func (s System) Adjoint(y []int64) Mat {
	z := NewMat(s.N, s.N)
	for i, yi := range y {
		if yi != 0 {
			z = z.Add(big.NewRat(yi, 1), s.A[i])
		}
	}
	return z
}

// Dot returns <b, y>.
func (s System) Dot(y []int64) *big.Rat {
	d, t := new(big.Rat), new(big.Rat)
	for i, yi := range y {
		d.Add(d, t.Mul(big.NewRat(yi, 1), s.B[i]))
	}
	return d
}

// Step is one step of facial reduction: the multipliers Y, the exposing
// vector Z = A^* Y, and the face V after the step.
type Step struct {
	Y []int64
	Z Mat
	V Mat
}

// Result is the outcome of Reduce. Steps lists the steps in order, and V is
// the final face. If Infeasible is true, Cert is a y with <b, y> < 0 and
// A^* y positive semidefinite on the face of the last step, which shows that
// the system has no solution.
type Result struct {
	Steps      []Step
	V          Mat
	Infeasible bool
	Cert       []int64
}

// region step
// Certify checks one step from the face V exactly: Z = A^* y, <b, y> = 0,
// V^T Z V positive semidefinite and not 0, and the new face st.V has
// st.V^T Z st.V = 0 and as many columns as the nullity of V^T Z V.
func (s System) Certify(v Mat, st Step) error {
	z := s.Adjoint(st.Y)
	if !z.Add(big.NewRat(-1, 1), st.Z).IsZero() {
		return fmt.Errorf("Z is not A^* y")
	}
	if s.Dot(st.Y).Sign() != 0 {
		return fmt.Errorf("<b, y> is not 0")
	}
	c := v.T().Mul(z).Mul(v)
	ok, r := PSD(c)
	if !ok || r == 0 {
		return fmt.Errorf("V^T Z V is not positive semidefinite and nonzero")
	}
	if st.V.Cols() != v.Cols()-r {
		return fmt.Errorf("the new face has the wrong dimension")
	}
	if st.V.Cols() > 0 && !st.V.T().Mul(z).Mul(st.V).IsZero() {
		return fmt.Errorf("Z is not 0 on the new face")
	}
	return nil
}

// endregion step

// search calls f on each integer point of {-r, ..., r}^m in the order of the
// sum of the absolute values, so that the first point with a property is one
// of the smallest.
func search(m int, r int64, f func(y []int64)) {
	for total := int64(1); total <= int64(m)*r; total++ {
		y := make([]int64, m)
		var rec func(i int, left int64)
		rec = func(i int, left int64) {
			if i == m {
				if left == 0 {
					f(y)
				}
				return
			}
			for a := -min(r, left); a <= min(r, left); a++ {
				y[i] = a
				abs := a
				if abs < 0 {
					abs = -abs
				}
				rec(i+1, left-abs)
			}
			y[i] = 0
		}
		rec(0, total)
	}
}

// Reduce runs facial reduction on s from the face S^n_+, with multipliers in
// {-r, ..., r}^m. Each step takes a y of largest compressed rank, and among
// those one with the smallest sum of absolute values. It stops when no y
// gives a step, or when it finds a certificate of infeasibility.
func Reduce(s System, r int64) Result {
	v := Identity(s.N)
	var res Result
	for v.Cols() > 0 {
		var best []int64
		bestRank := 0
		var cert []int64
		search(len(s.A), r, func(y []int64) {
			if cert != nil {
				return
			}
			c := v.T().Mul(s.Adjoint(y)).Mul(v)
			ok, rk := PSD(c)
			if !ok || rk == 0 {
				return
			}
			switch s.Dot(y).Sign() {
			case -1:
				cert = append([]int64(nil), y...)
			case 0:
				if rk > bestRank {
					best, bestRank = append([]int64(nil), y...), rk
				}
			}
		})
		if cert != nil {
			res.Infeasible, res.Cert = true, cert
			break
		}
		if best == nil {
			break
		}
		z := s.Adjoint(best)
		nv := v.Mul(Kernel(v.T().Mul(z).Mul(v)))
		st := Step{Y: best, Z: z, V: nv}
		if err := s.Certify(v, st); err != nil {
			panic(err)
		}
		res.Steps = append(res.Steps, st)
		v = nv
	}
	res.V = v
	return res
}

// Chain returns the chain system of the exercises in S^n: X_11 = 0 and
// X_{k+1,k+1} - 2 X_{kn} = 0 for k = 1, ..., n - 2, with b = 0.
func Chain(n int) System {
	s := System{N: n}
	s.A = append(s.A, Unit(n, 1, 1))
	for k := 1; k <= n-2; k++ {
		s.A = append(s.A, Unit(n, k+1, k+1).Add(big.NewRat(-1, 1), Unit(n, k, n)))
	}
	for range s.A {
		s.B = append(s.B, new(big.Rat))
	}
	return s
}
