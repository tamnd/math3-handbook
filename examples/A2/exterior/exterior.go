package exterior

// A2, Chapter 12: Exterior algebra. This file computes with k-vectors
// of R^n in the basis e_S of Section 12.2: the wedge product, the
// Plücker coordinates of a subspace, the volume of a parallelotope and
// the Hodge star of Section 12.6.

import (
	"errors"
	"math"
)

// ErrShape reports arguments whose sizes do not fit the operation.
var ErrShape = errors.New("exterior: the sizes do not fit")

// Subsets returns the k-element subsets of {0, ..., n-1} in
// lexicographic order. Each subset is an increasing slice.
func Subsets(n, k int) [][]int {
	var out [][]int
	if k < 0 || k > n {
		return out
	}
	s := make([]int, k)
	for i := range s {
		s[i] = i
	}
	for {
		out = append(out, append([]int(nil), s...))
		i := k - 1
		for i >= 0 && s[i] == n-k+i {
			i--
		}
		if i < 0 {
			return out
		}
		s[i]++
		for j := i + 1; j < k; j++ {
			s[j] = s[j-1] + 1
		}
	}
}

func key(s []int) string {
	b := make([]byte, len(s))
	for i, x := range s {
		b[i] = byte(x)
	}
	return string(b)
}

// KVector is an element of the k-th exterior power of R^n. C[i] is the
// coefficient of e_S for the i-th subset S of Subsets(N, K).
type KVector struct {
	N, K int
	C    []float64
}

// Zero returns the zero k-vector of R^n.
func Zero(n, k int) KVector {
	return KVector{N: n, K: k, C: make([]float64, len(Subsets(n, k)))}
}

// FromVector returns the vector v of R^n as a 1-vector.
func FromVector(v []float64) KVector {
	return KVector{N: len(v), K: 1, C: append([]float64(nil), v...)}
}

// region wedge
// Wedge returns p ∧ q. On basis elements, e_S ∧ e_T is zero when S and
// T meet, and otherwise it is (-1)^m e_{S ∪ T}, where m counts the pairs
// s in S, t in T with s > t: the transpositions that sort S then T.
func Wedge(p, q KVector) (KVector, error) {
	if p.N != q.N || p.K+q.K > p.N {
		return KVector{}, ErrShape
	}
	r := Zero(p.N, p.K+q.K)
	index := map[string]int{}
	for i, u := range Subsets(r.N, r.K) {
		index[key(u)] = i
	}
	ss, ts := Subsets(p.N, p.K), Subsets(q.N, q.K)
	for i, s := range ss {
		if p.C[i] == 0 {
			continue
		}
		for j, t := range ts {
			if q.C[j] == 0 {
				continue
			}
			u, sign, ok := merge(s, t)
			if ok {
				r.C[index[key(u)]] += sign * p.C[i] * q.C[j]
			}
		}
	}
	return r, nil
}

// endregion

// region merge

// merge sorts the concatenation of s and t. It returns the union, the
// sign of the sorting permutation, and false if s and t meet.
func merge(s, t []int) ([]int, float64, bool) {
	u := make([]int, 0, len(s)+len(t))
	sign := 1.0
	i, j := 0, 0
	for i < len(s) || j < len(t) {
		switch {
		case j == len(t) || (i < len(s) && s[i] < t[j]):
			u = append(u, s[i])
			i++
		case i == len(s) || t[j] < s[i]:
			// t[j] jumps over the len(s)-i elements of s still waiting.
			if (len(s)-i)%2 == 1 {
				sign = -sign
			}
			u = append(u, t[j])
			j++
		default:
			return nil, 0, false
		}
	}
	return u, sign, true
}

// endregion

// WedgeVectors returns v_1 ∧ ... ∧ v_k for vectors of R^n.
func WedgeVectors(vs ...[]float64) (KVector, error) {
	if len(vs) == 0 {
		return KVector{}, ErrShape
	}
	p := FromVector(vs[0])
	for _, v := range vs[1:] {
		if len(v) != p.N {
			return KVector{}, ErrShape
		}
		var err error
		if p, err = Wedge(p, FromVector(v)); err != nil {
			return KVector{}, err
		}
	}
	return p, nil
}

// Det returns the determinant of a square matrix by elimination with
// partial pivoting. The matrix is not changed.
func Det(a [][]float64) float64 {
	n := len(a)
	m := make([][]float64, n)
	for i := range a {
		m[i] = append([]float64(nil), a[i]...)
	}
	d := 1.0
	for c := 0; c < n; c++ {
		p := c
		for r := c + 1; r < n; r++ {
			if math.Abs(m[r][c]) > math.Abs(m[p][c]) {
				p = r
			}
		}
		if m[p][c] == 0 {
			return 0
		}
		if p != c {
			m[p], m[c] = m[c], m[p]
			d = -d
		}
		d *= m[c][c]
		for r := c + 1; r < n; r++ {
			f := m[r][c] / m[c][c]
			for j := c; j < n; j++ {
				m[r][j] -= f * m[c][j]
			}
		}
	}
	return d
}

// region plucker
// Plucker returns the Plücker coordinates of the span of k vectors of
// R^n: for each k-subset S of the rows, in lexicographic order, the
// determinant of the k by k matrix of the rows in S. By Section 12.3
// these are the coefficients of v_1 ∧ ... ∧ v_k.
func Plucker(vs ...[]float64) ([]float64, error) {
	k := len(vs)
	if k == 0 {
		return nil, ErrShape
	}
	n := len(vs[0])
	var out []float64
	for _, s := range Subsets(n, k) {
		m := make([][]float64, k)
		for i, row := range s {
			m[i] = make([]float64, k)
			for j, v := range vs {
				if len(v) != n {
					return nil, ErrShape
				}
				m[i][j] = v[row]
			}
		}
		out = append(out, Det(m))
	}
	return out, nil
}

// PluckerRelation returns p12 p34 - p13 p24 + p14 p23 for the six
// coordinates of a 2-vector of R^4, in the order 12, 13, 14, 23, 24, 34.
// It is zero exactly for the decomposable 2-vectors.
func PluckerRelation(p []float64) float64 {
	return p[0]*p[5] - p[1]*p[4] + p[2]*p[3]
}

// endregion

// Norm returns the Euclidean norm of the coefficients of p. For
// p = v_1 ∧ ... ∧ v_k it is the k-dimensional volume of the
// parallelotope spanned by the v_i (Section 12.6).
func Norm(p KVector) float64 {
	s := 0.0
	for _, c := range p.C {
		s += c * c
	}
	return math.Sqrt(s)
}

// GramVolume returns the square root of det(G), where G is the Gram
// matrix of the vectors, G[i][j] = <v_i, v_j>.
func GramVolume(vs ...[]float64) float64 {
	k := len(vs)
	g := make([][]float64, k)
	for i := range g {
		g[i] = make([]float64, k)
		for j := range g[i] {
			for t := range vs[i] {
				g[i][j] += vs[i][t] * vs[j][t]
			}
		}
	}
	return math.Sqrt(math.Max(Det(g), 0))
}

// region hodge
// Hodge returns the Hodge star of a k-vector of R^n with the standard
// inner product and orientation: the basis element e_S goes to
// sign(S, S') e_{S'}, where S' is the complement of S and the sign is
// that of the permutation that sorts S then S'.
func Hodge(p KVector) KVector {
	r := Zero(p.N, p.N-p.K)
	index := map[string]int{}
	for i, u := range Subsets(r.N, r.K) {
		index[key(u)] = i
	}
	for i, s := range Subsets(p.N, p.K) {
		c := complement(p.N, s)
		_, sign, _ := merge(s, c)
		r.C[index[key(c)]] += sign * p.C[i]
	}
	return r
}

func complement(n int, s []int) []int {
	in := make([]bool, n)
	for _, x := range s {
		in[x] = true
	}
	var c []int
	for x := 0; x < n; x++ {
		if !in[x] {
			c = append(c, x)
		}
	}
	return c
}

// endregion
