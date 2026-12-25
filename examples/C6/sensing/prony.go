package sensing

import (
	"math/cmplx"
	"sort"
)

// region prony

// Prony returns the vector x with at most k entries that are not 0 and with
// y[i] = sum over l of x[l] node[l]^i for i = 0, ..., 2k-1.
func Prony(y, node []complex128, k int) []complex128 {
	x := make([]complex128, len(node))
	for r := k; r > 0; r-- {
		h, b := make([][]complex128, r), make([]complex128, r)
		for i := range h {
			h[i], b[i] = append([]complex128(nil), y[i:i+r]...), -y[i+r]
		}
		c, ok := gauss(h, b)
		if !ok {
			continue // x has fewer than r entries that are not 0
		}
		order, size := make([]int, len(node)), make([]float64, len(node))
		for l, z := range node {
			p := complex(1, 0)
			for i := r - 1; i >= 0; i-- {
				p = p*z + c[i]
			}
			order[l], size[l] = l, cmplx.Abs(p)
		}
		sort.Slice(order, func(i, j int) bool { return size[order[i]] < size[order[j]] })
		v := make([][]complex128, r)
		for i := range v {
			v[i] = make([]complex128, r)
			for j, l := range order[:r] { // the r nodes nearest to a zero
				v[i][j] = cmplx.Pow(node[l], complex(float64(i), 0))
			}
		}
		if w, ok := gauss(v, append([]complex128(nil), y[:r]...)); ok {
			for j, l := range order[:r] {
				x[l] = w[j]
			}
		}
		break
	}
	return x
}

// endregion

// gauss solves hc = b by elimination with row changes, in place. It reports
// false when a pivot is below 10^-12 times the largest entry of h.
func gauss(h [][]complex128, b []complex128) ([]complex128, bool) {
	n, most := len(b), 0.0
	for i := range h {
		for _, v := range h[i] {
			most = max(most, cmplx.Abs(v))
		}
	}
	for j := range n {
		p := j
		for i := j; i < n; i++ {
			if cmplx.Abs(h[i][j]) > cmplx.Abs(h[p][j]) {
				p = i
			}
		}
		if cmplx.Abs(h[p][j]) <= 1e-12*most {
			return nil, false
		}
		h[j], h[p], b[j], b[p] = h[p], h[j], b[p], b[j]
		for i := j + 1; i < n; i++ {
			q := h[i][j] / h[j][j]
			for l := j; l < n; l++ {
				h[i][l] -= q * h[j][l]
			}
			b[i] -= q * b[j]
		}
	}
	for i := n - 1; i >= 0; i-- {
		for l := i + 1; l < n; l++ {
			b[i] -= h[i][l] * b[l]
		}
		b[i] /= h[i][i]
	}
	return b, true
}
