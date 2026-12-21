// Package lefschetz computes Lefschetz numbers and fixed points, the
// algorithms of G5 Chapter 12. Number takes the boundary matrices of a finite
// chain complex of free groups and the matrices of a chain map, checks that
// they commute, and returns the alternating sum of the traces
// (alg:lef-number). HomologyTraces computes the traces of the induced maps on
// rational homology instead, so the two agree by the Hopf trace formula.
// TorusCount returns |det(I - A)|, the number of fixed points of the map f_A
// of the torus, and TorusFixed lists them for a 2 x 2 matrix A
// (alg:lef-torus).
package lefschetz

import (
	"errors"
	"fmt"
	"math/big"
)

// Matrix is an integer matrix with explicit sizes, so that a matrix with no
// rows still knows its number of columns.
type Matrix struct {
	Rows, Cols int
	E          [][]int64
}

// New returns the rows x cols matrix with the given entries, row by row. With
// no entries it returns the zero matrix.
func New(rows, cols int, entries ...int64) Matrix {
	if len(entries) != 0 && len(entries) != rows*cols {
		panic(fmt.Sprintf("lefschetz: %d entries for a %d x %d matrix", len(entries), rows, cols))
	}
	m := Matrix{Rows: rows, Cols: cols, E: make([][]int64, rows)}
	for i := range m.E {
		m.E[i] = make([]int64, cols)
		if len(entries) != 0 {
			copy(m.E[i], entries[i*cols:(i+1)*cols])
		}
	}
	return m
}

// Identity returns the n x n identity matrix.
func Identity(n int) Matrix {
	m := New(n, n)
	for i := 0; i < n; i++ {
		m.E[i][i] = 1
	}
	return m
}

func mul(a, b Matrix) Matrix {
	if a.Cols != b.Rows {
		panic("lefschetz: sizes do not match")
	}
	c := New(a.Rows, b.Cols)
	for i := 0; i < a.Rows; i++ {
		for k := 0; k < a.Cols; k++ {
			if a.E[i][k] == 0 {
				continue
			}
			for j := 0; j < b.Cols; j++ {
				c.E[i][j] += a.E[i][k] * b.E[k][j]
			}
		}
	}
	return c
}

func equal(a, b Matrix) bool {
	if a.Rows != b.Rows || a.Cols != b.Cols {
		return false
	}
	for i := range a.E {
		for j := range a.E[i] {
			if a.E[i][j] != b.E[i][j] {
				return false
			}
		}
	}
	return true
}

// check verifies the sizes and the relations D_k F_k = F_{k-1} D_k. D[k] is
// the boundary C_k -> C_{k-1} for 1 <= k <= N, and D[0] is not used.
func check(d, f []Matrix) error {
	n := len(f) - 1
	if n < 0 || len(d) != len(f) {
		return errors.New("lefschetz: need F_0, ..., F_N and D_0, ..., D_N")
	}
	for k := 0; k <= n; k++ {
		if f[k].Rows != f[k].Cols {
			return fmt.Errorf("lefschetz: F_%d is not square", k)
		}
	}
	for k := 1; k <= n; k++ {
		if d[k].Rows != f[k-1].Rows || d[k].Cols != f[k].Rows {
			return fmt.Errorf("lefschetz: D_%d is %d x %d, want %d x %d", k, d[k].Rows, d[k].Cols, f[k-1].Rows, f[k].Rows)
		}
		if !equal(mul(d[k], f[k]), mul(f[k-1], d[k])) {
			return fmt.Errorf("lefschetz: D_%d F_%d != F_%d D_%d, not a chain map", k, k, k-1, k)
		}
		if k >= 2 && !equal(mul(d[k-1], d[k]), New(d[k-1].Rows, d[k].Cols)) {
			return fmt.Errorf("lefschetz: D_%d D_%d != 0", k-1, k)
		}
	}
	return nil
}

// Number returns the alternating sum of the traces of F_0, ..., F_N, after
// checking that F is a chain map for the boundaries D (alg:lef-number).
func Number(d, f []Matrix) (int64, error) {
	if err := check(d, f); err != nil {
		return 0, err
	}
	var s int64
	for k, m := range f {
		var t int64
		for i := 0; i < m.Rows; i++ {
			t += m.E[i][i]
		}
		if k%2 == 0 {
			s += t
		} else {
			s -= t
		}
	}
	return s, nil
}

// rat returns the matrix with rational entries.
func rat(m Matrix) [][]*big.Rat {
	out := make([][]*big.Rat, m.Rows)
	for i := range out {
		out[i] = make([]*big.Rat, m.Cols)
		for j := range out[i] {
			out[i][j] = new(big.Rat).SetInt64(m.E[i][j])
		}
	}
	return out
}

// reduce brings the rows x cols matrix a to reduced row echelon form in place
// and returns the pivot columns.
func reduce(a [][]*big.Rat, cols int) []int {
	var piv []int
	r := 0
	for c := 0; c < cols && r < len(a); c++ {
		p := -1
		for i := r; i < len(a); i++ {
			if a[i][c].Sign() != 0 {
				p = i
				break
			}
		}
		if p < 0 {
			continue
		}
		a[r], a[p] = a[p], a[r]
		inv := new(big.Rat).Inv(a[r][c])
		for j := 0; j < cols; j++ {
			a[r][j].Mul(a[r][j], inv)
		}
		for i := range a {
			if i == r || a[i][c].Sign() == 0 {
				continue
			}
			x := new(big.Rat).Set(a[i][c])
			for j := 0; j < cols; j++ {
				a[i][j].Sub(a[i][j], new(big.Rat).Mul(x, a[r][j]))
			}
		}
		piv = append(piv, c)
		r++
	}
	return piv
}

// kernel returns a basis of the kernel of the rows x cols matrix m over Q.
func kernel(m Matrix) [][]*big.Rat {
	a := rat(m)
	piv := reduce(a, m.Cols)
	isPiv := make([]bool, m.Cols)
	for _, c := range piv {
		isPiv[c] = true
	}
	var out [][]*big.Rat
	for free := 0; free < m.Cols; free++ {
		if isPiv[free] {
			continue
		}
		v := make([]*big.Rat, m.Cols)
		for j := range v {
			v[j] = new(big.Rat)
		}
		v[free].SetInt64(1)
		for r, c := range piv {
			v[c].Neg(a[r][free])
		}
		out = append(out, v)
	}
	return out
}

// columns returns the columns of m as rational vectors.
func columns(m Matrix) [][]*big.Rat {
	out := make([][]*big.Rat, m.Cols)
	for j := range out {
		out[j] = make([]*big.Rat, m.Rows)
		for i := range out[j] {
			out[j][i] = new(big.Rat).SetInt64(m.E[i][j])
		}
	}
	return out
}

// solve writes y in the basis given by the columns vs, which are linearly
// independent and span a space that contains y.
func solve(vs [][]*big.Rat, y []*big.Rat) ([]*big.Rat, error) {
	n, k := len(y), len(vs)
	a := make([][]*big.Rat, n)
	for i := range a {
		a[i] = make([]*big.Rat, k+1)
		for j := 0; j < k; j++ {
			a[i][j] = new(big.Rat).Set(vs[j][i])
		}
		a[i][k] = new(big.Rat).Set(y[i])
	}
	piv := reduce(a, k+1)
	if len(piv) != k || (len(piv) > 0 && piv[len(piv)-1] == k) {
		return nil, errors.New("lefschetz: vector not in the span")
	}
	x := make([]*big.Rat, k)
	for r := 0; r < k; r++ {
		x[r] = new(big.Rat).Set(a[r][k])
	}
	return x, nil
}

// independent returns the vectors of vs that are not in the span of the
// earlier ones, after the vectors of base.
func independent(base, vs [][]*big.Rat, dim int) [][]*big.Rat {
	cur := append([][]*big.Rat{}, base...)
	var out [][]*big.Rat
	for _, v := range vs {
		try := append(append([][]*big.Rat{}, cur...), v)
		a := make([][]*big.Rat, dim)
		for i := range a {
			a[i] = make([]*big.Rat, len(try))
			for j := range try {
				a[i][j] = new(big.Rat).Set(try[j][i])
			}
		}
		if len(reduce(a, len(try))) == len(try) {
			cur = try
			out = append(out, v)
		}
	}
	return out
}

// HomologyTraces returns, for each k, the trace of the map that F induces on
// H_k of the chain complex with rational coefficients. It chooses a basis
// b_1, ..., b_s of the boundaries B_k, extends it by cycles h_1, ..., h_m to
// a basis of the cycles Z_k, and reads the trace from the coefficients of
// F h_i on h_i. Their alternating sum is the Lefschetz number.
func HomologyTraces(d, f []Matrix) ([]*big.Rat, error) {
	if err := check(d, f); err != nil {
		return nil, err
	}
	n := len(f) - 1
	out := make([]*big.Rat, n+1)
	for k := 0; k <= n; k++ {
		ck := f[k].Rows
		var z [][]*big.Rat
		if k == 0 {
			z = columns(Identity(ck))
		} else {
			z = kernel(d[k])
		}
		var b [][]*big.Rat
		if k < n {
			b = independent(nil, columns(d[k+1]), ck)
		}
		h := independent(b, z, ck)
		basis := append(append([][]*big.Rat{}, b...), h...)
		fr := rat(f[k])
		t := new(big.Rat)
		for i, v := range h {
			y := make([]*big.Rat, ck)
			for r := 0; r < ck; r++ {
				y[r] = new(big.Rat)
				for c := 0; c < ck; c++ {
					y[r].Add(y[r], new(big.Rat).Mul(fr[r][c], v[c]))
				}
			}
			x, err := solve(basis, y)
			if err != nil {
				return nil, err
			}
			t.Add(t, x[len(b)+i])
		}
		out[k] = t
	}
	return out, nil
}

// Alternating returns the sum of (-1)^k t_k.
func Alternating(t []*big.Rat) *big.Rat {
	s := new(big.Rat)
	for k, x := range t {
		if k%2 == 0 {
			s.Add(s, x)
		} else {
			s.Sub(s, x)
		}
	}
	return s
}

// det returns the determinant of a square integer matrix by the fraction
// free elimination of Bareiss.
func det(m Matrix) *big.Int {
	n := m.Rows
	a := make([][]*big.Int, n)
	for i := range a {
		a[i] = make([]*big.Int, n)
		for j := range a[i] {
			a[i][j] = big.NewInt(m.E[i][j])
		}
	}
	sign, prev := 1, big.NewInt(1)
	for k := 0; k < n-1; k++ {
		if a[k][k].Sign() == 0 {
			p := -1
			for i := k + 1; i < n; i++ {
				if a[i][k].Sign() != 0 {
					p = i
					break
				}
			}
			if p < 0 {
				return new(big.Int)
			}
			a[k], a[p] = a[p], a[k]
			sign = -sign
		}
		for i := k + 1; i < n; i++ {
			for j := k + 1; j < n; j++ {
				x := new(big.Int).Mul(a[i][j], a[k][k])
				x.Sub(x, new(big.Int).Mul(a[i][k], a[k][j]))
				a[i][j] = x.Quo(x, prev)
			}
		}
		prev = a[k][k]
	}
	if n == 0 {
		return big.NewInt(1)
	}
	r := new(big.Int).Set(a[n-1][n-1])
	if sign < 0 {
		r.Neg(r)
	}
	return r
}

// IMinus returns I - A for a square matrix A.
func IMinus(a Matrix) Matrix {
	m := New(a.Rows, a.Cols)
	for i := 0; i < a.Rows; i++ {
		for j := 0; j < a.Cols; j++ {
			m.E[i][j] = -a.E[i][j]
		}
		m.E[i][i]++
	}
	return m
}

// Power returns A^n for n >= 0.
func Power(a Matrix, n int) Matrix {
	p := Identity(a.Rows)
	for ; n > 0; n-- {
		p = mul(p, a)
	}
	return p
}

// TorusL returns L(f_A) = det(I - A) (thm:lef-torus).
func TorusL(a Matrix) *big.Int { return det(IMinus(a)) }

// TorusCount returns |det(I - A)|, the number of fixed points of f_A on
// R^n / Z^n when it is not 0.
func TorusCount(a Matrix) *big.Int { return new(big.Int).Abs(TorusL(a)) }

func gcd(a, b int64) int64 {
	if a < 0 {
		a = -a
	}
	if b < 0 {
		b = -b
	}
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

func mod(a, m int64) int64 {
	a %= m
	if a < 0 {
		a += m
	}
	return a
}

// TorusFixed lists the fixed points of f_A for a 2 x 2 integer matrix A with
// D = det(I - A) != 0, as the pairs (i, j) of the points (i, j) / |D| with
// 0 <= i, j < |D| (step 4 of alg:lef-torus). For each i it solves the first
// congruence of (A - I)(i, j) = 0 modulo |D| in j, and keeps the solutions of
// the second one.
func TorusFixed(a Matrix) (int64, [][2]int64, error) {
	if a.Rows != 2 || a.Cols != 2 {
		return 0, nil, errors.New("lefschetz: TorusFixed needs a 2 x 2 matrix")
	}
	dd := TorusCount(a)
	if !dd.IsInt64() || dd.Sign() == 0 {
		return 0, nil, errors.New("lefschetz: det(I - A) is 0 or too large")
	}
	d := dd.Int64()
	b11, b12 := a.E[0][0]-1, a.E[0][1]
	b21, b22 := a.E[1][0], a.E[1][1]-1
	var pts [][2]int64
	g := gcd(b12, d)
	for i := int64(0); i < d; i++ {
		// b12 j = -b11 i (mod d) has solutions only if g divides b11 i.
		rhs := mod(-b11*i, d)
		if rhs%g != 0 {
			continue
		}
		step := d / g
		var j0 int64
		if step > 1 {
			bb, rr := mod(b12/g, step), (rhs/g)%step
			j0 = mod(rr*inverse(bb, step), step)
		}
		for j := j0; j < d; j += step {
			if mod(b21*i+b22*j, d) == 0 {
				pts = append(pts, [2]int64{i, j})
			}
		}
	}
	return d, pts, nil
}

// inverse returns the inverse of a modulo m, for gcd(a, m) = 1.
func inverse(a, m int64) int64 {
	x := new(big.Int).ModInverse(big.NewInt(a), big.NewInt(m))
	return x.Int64()
}
