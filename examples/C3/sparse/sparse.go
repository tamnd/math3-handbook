// Package sparse has the programs of Chapter 8 of C3: a matrix in compressed sparse row form and its product with
// a vector, the 5-point matrix of the k by k grid, the graph of a symmetric matrix, the elimination tree by Liu's
// algorithm with path compression, the column counts of the Cholesky factor from the tree, the reverse
// Cuthill-McKee, minimum degree and nested dissection orders, and an up-looking sparse Cholesky factorization.
//
// The rules for ties are those of the figure programs in figs/C3/_spm.py, so that the counts agree.
package sparse

import (
	"container/heap"
	"errors"
	"math"
	"sort"
)

// ErrNotPositive is returned when Cholesky meets a pivot that is not positive.
var ErrNotPositive = errors.New("sparse: matrix is not positive definite")

// CSR is an n by n matrix in compressed sparse row form, counting from 0: the entries of row i are Val[p] in the
// columns Col[p] for RowPtr[i] <= p < RowPtr[i+1], with the columns of each row in increasing order.
type CSR struct {
	N      int
	RowPtr []int
	Col    []int
	Val    []float64
}

// NNZ is the number of stored entries.
func (A *CSR) NNZ() int { return A.RowPtr[A.N] }

// FromDense stores the nonzero entries of a square dense matrix.
func FromDense(D [][]float64) *CSR {
	n := len(D)
	A := &CSR{N: n, RowPtr: make([]int, n+1)}
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			if D[i][j] != 0 {
				A.Col = append(A.Col, j)
				A.Val = append(A.Val, D[i][j])
			}
		}
		A.RowPtr[i+1] = len(A.Val)
	}
	return A
}

// Dense returns the matrix as a dense array.
func (A *CSR) Dense() [][]float64 {
	D := make([][]float64, A.N)
	for i := range D {
		D[i] = make([]float64, A.N)
		for p := A.RowPtr[i]; p < A.RowPtr[i+1]; p++ {
			D[i][A.Col[p]] = A.Val[p]
		}
	}
	return D
}

// MatVec returns y = Ax. It reads each stored entry once and costs 2 nnz(A) flops.
func (A *CSR) MatVec(x []float64) []float64 {
	y := make([]float64, A.N)
	// region csr-matvec
	for i := 0; i < A.N; i++ {
		s := 0.0
		for p := A.RowPtr[i]; p < A.RowPtr[i+1]; p++ {
			s += A.Val[p] * x[A.Col[p]]
		}
		y[i] = s
	}
	// endregion
	return y
}

// Grid returns the 5-point matrix of the k by k grid, with the points numbered row by row (v = k i + j): 4 on the
// diagonal and -1 for each pair of neighbours.
func Grid(k int) *CSR {
	n := k * k
	A := &CSR{N: n, RowPtr: make([]int, n+1)}
	for v := 0; v < n; v++ {
		i, j := v/k, v%k
		add := func(w int, a float64) { A.Col = append(A.Col, w); A.Val = append(A.Val, a) }
		if i > 0 {
			add(v-k, -1)
		}
		if j > 0 {
			add(v-1, -1)
		}
		add(v, 4)
		if j < k-1 {
			add(v+1, -1)
		}
		if i < k-1 {
			add(v+k, -1)
		}
		A.RowPtr[v+1] = len(A.Val)
	}
	return A
}

// Graph returns the graph of a matrix with a symmetric pattern: the neighbours of each vertex, in increasing order,
// without the vertex itself.
func (A *CSR) Graph() [][]int {
	g := make([][]int, A.N)
	for i := 0; i < A.N; i++ {
		for p := A.RowPtr[i]; p < A.RowPtr[i+1]; p++ {
			if A.Col[p] != i {
				g[i] = append(g[i], A.Col[p])
			}
		}
	}
	return g
}

// Permute returns P A P^T for the order: row and column order[i] of A become row and column i.
func (A *CSR) Permute(order []int) *CSR {
	n := A.N
	pos := make([]int, n)
	for i, v := range order {
		pos[v] = i
	}
	B := &CSR{N: n, RowPtr: make([]int, n+1)}
	type ent struct {
		c int
		v float64
	}
	for i, v := range order {
		row := []ent{}
		for p := A.RowPtr[v]; p < A.RowPtr[v+1]; p++ {
			row = append(row, ent{pos[A.Col[p]], A.Val[p]})
		}
		sort.Slice(row, func(a, b int) bool { return row[a].c < row[b].c })
		for _, e := range row {
			B.Col = append(B.Col, e.c)
			B.Val = append(B.Val, e.v)
		}
		B.RowPtr[i+1] = len(B.Val)
	}
	return B
}

// Etree returns the elimination tree of a matrix with a symmetric pattern: parent[j] is the first row i > j with
// l_ij != 0, or -1 when column j of L has no entry below the diagonal. It is Liu's algorithm with path compression:
// for each entry a_ik with k < i it climbs from k to the root of the subtree found so far and hangs that root
// under i; the links anc are pointed to i on the way.
func (A *CSR) Etree() []int {
	n := A.N
	parent := make([]int, n)
	anc := make([]int, n)
	// region etree
	for i := 0; i < n; i++ {
		parent[i], anc[i] = -1, -1
		for p := A.RowPtr[i]; p < A.RowPtr[i+1]; p++ {
			for r := A.Col[p]; r != -1 && r < i; {
				next := anc[r]
				anc[r] = i
				if next == -1 {
					parent[r] = i
				}
				r = next
			}
		}
	}
	// endregion
	return parent
}

// Children returns the children of each vertex of a forest given by parent, in increasing order.
func Children(parent []int) [][]int {
	ch := make([][]int, len(parent))
	for j, p := range parent {
		if p >= 0 {
			ch[p] = append(ch[p], j)
		}
	}
	return ch
}

// Height returns the number of levels of a forest given by parent, with parent[j] > j: the largest number of
// vertices on a path from a vertex up to its root.
func Height(parent []int) int {
	lev := make([]int, len(parent))
	h := 0
	for j := len(parent) - 1; j >= 0; j-- {
		lev[j] = 1
		if parent[j] >= 0 {
			lev[j] = lev[parent[j]] + 1
		}
		if lev[j] > h {
			h = lev[j]
		}
	}
	return h
}

// ColCounts returns the number of nonzeros of each column of the Cholesky factor L, the diagonal included. The
// rows below the diagonal of column j are those of column j of A joined with those of the columns of the children
// of j in the elimination tree, without j itself; the structure of a child is dropped once its parent has it.
func (A *CSR) ColCounts() []int {
	n := A.N
	ch := Children(A.Etree())
	cols := make([][]int, n)
	mark := make([]int, n)
	for i := range mark {
		mark[i] = -1
	}
	count := make([]int, n)
	// region symbolic
	for j := 0; j < n; j++ {
		mark[j] = j
		s := []int{}
		for p := A.RowPtr[j]; p < A.RowPtr[j+1]; p++ {
			if i := A.Col[p]; i > j && mark[i] != j {
				mark[i] = j
				s = append(s, i)
			}
		}
		for _, c := range ch[j] {
			for _, i := range cols[c] {
				if mark[i] != j {
					mark[i] = j
					s = append(s, i)
				}
			}
			cols[c] = nil
		}
		cols[j] = s
		count[j] = len(s) + 1
	}
	// endregion
	return count
}

// Sum returns the sum of the entries of a slice.
func Sum(c []int) int {
	s := 0
	for _, v := range c {
		s += v
	}
	return s
}

// Work returns the flops of the Cholesky factorization with these column counts: column j with c_j nonzeros costs
// one square root, c_j - 1 divisions and (c_j - 1) c_j / 2 multiply-add pairs, which is c_j^2 in all.
func Work(c []int) int {
	s := 0
	for _, v := range c {
		s += v * v
	}
	return s
}

// Bandwidth returns the largest |i - j| with a_ij != 0.
func (A *CSR) Bandwidth() int {
	b := 0
	for i := 0; i < A.N; i++ {
		for p := A.RowPtr[i]; p < A.RowPtr[i+1]; p++ {
			if d := i - A.Col[p]; d > b {
				b = d
			} else if -d > b {
				b = -d
			}
		}
	}
	return b
}

// Envelope returns the number of pairs (i, j) with f_i <= j < i, where f_i is the first column of row i.
func (A *CSR) Envelope() int {
	e := 0
	for i := 0; i < A.N; i++ {
		f := i
		if A.RowPtr[i] < A.RowPtr[i+1] && A.Col[A.RowPtr[i]] < f {
			f = A.Col[A.RowPtr[i]]
		}
		e += i - f
	}
	return e
}

// RCM returns the reverse Cuthill-McKee order of a graph: breadth-first search from a vertex of least degree (the
// lowest number on ties), the new neighbours of each vertex taken in the order of increasing degree (the lowest
// number on ties), and the whole order reversed. Each component starts again at its vertex of least degree.
func RCM(g [][]int) []int {
	n := len(g)
	seen := make([]bool, n)
	order := make([]int, 0, n)
	less := func(a, b int) bool { return len(g[a]) < len(g[b]) || len(g[a]) == len(g[b]) && a < b }
	// region rcm
	for len(order) < n {
		s := -1
		for v := 0; v < n; v++ {
			if !seen[v] && (s == -1 || less(v, s)) {
				s = v
			}
		}
		seen[s] = true
		order = append(order, s)
		for h := len(order) - 1; h < len(order); h++ {
			nb := []int{}
			for _, w := range g[order[h]] {
				if !seen[w] {
					seen[w] = true
					nb = append(nb, w)
				}
			}
			sort.Slice(nb, func(a, b int) bool { return less(nb[a], nb[b]) })
			order = append(order, nb...)
		}
	}
	for i, j := 0, n-1; i < j; i, j = i+1, j-1 {
		order[i], order[j] = order[j], order[i]
	}
	// endregion
	return order
}

type item struct{ deg, v int }
type minHeap []item

func (h minHeap) Len() int { return len(h) }
func (h minHeap) Less(a, b int) bool {
	return h[a].deg < h[b].deg || h[a].deg == h[b].deg && h[a].v < h[b].v
}
func (h minHeap) Swap(a, b int) { h[a], h[b] = h[b], h[a] }
func (h *minHeap) Push(x any)   { *h = append(*h, x.(item)) }
func (h *minHeap) Pop() any {
	old := *h
	x := old[len(old)-1]
	*h = old[:len(old)-1]
	return x
}

// MinDegree returns the minimum degree order of a graph, found on the explicit elimination graph: at each step a
// vertex of least current degree (the lowest number on ties) is eliminated and its neighbours are joined in pairs.
// A heap holds the pairs (degree, vertex); a pair whose degree is out of date is skipped when it comes out.
func MinDegree(g [][]int) []int {
	n := len(g)
	adj := make([]map[int]bool, n)
	h := &minHeap{}
	for v := range g {
		adj[v] = map[int]bool{}
		for _, w := range g[v] {
			adj[v][w] = true
		}
		heap.Push(h, item{len(g[v]), v})
	}
	done := make([]bool, n)
	order := make([]int, 0, n)
	// region min-degree
	for len(order) < n {
		it := heap.Pop(h).(item)
		v := it.v
		if done[v] || it.deg != len(adj[v]) {
			continue
		}
		done[v] = true
		order = append(order, v)
		for w := range adj[v] {
			delete(adj[w], v)
			for x := range adj[v] {
				if x != w {
					adj[w][x] = true
				}
			}
		}
		for w := range adj[v] {
			heap.Push(h, item{len(adj[w]), w})
		}
		adj[v] = nil
	}
	// endregion
	return order
}

// NestedDissection returns the nested dissection order of the k by k grid. A rectangle of rows r0 to r1 - 1 and
// columns c0 to c1 - 1 is split by its middle column when it is at least as wide as it is high, and by its middle
// row otherwise; the two parts are numbered first and the separator last.
func NestedDissection(k int) []int {
	order := make([]int, 0, k*k)
	// region nested-dissection
	var rec func(r0, r1, c0, c1 int)
	rec = func(r0, r1, c0, c1 int) {
		if r1 <= r0 || c1 <= c0 {
			return
		}
		if c1-c0 >= r1-r0 {
			m := c0 + (c1-c0)/2
			rec(r0, r1, c0, m)
			rec(r0, r1, m+1, c1)
			for i := r0; i < r1; i++ {
				order = append(order, i*k+m)
			}
		} else {
			m := r0 + (r1-r0)/2
			rec(r0, m, c0, c1)
			rec(m+1, r1, c0, c1)
			for j := c0; j < c1; j++ {
				order = append(order, m*k+j)
			}
		}
	}
	rec(0, k, 0, k)
	// endregion
	return order
}

// Natural returns the order 0, 1, ..., n - 1.
func Natural(n int) []int {
	o := make([]int, n)
	for i := range o {
		o[i] = i
	}
	return o
}

// CSC is a lower triangular factor stored by columns: the entries of column j are Val[p] in the rows Row[p] for
// ColPtr[j] <= p < ColPtr[j+1], the diagonal first and the other rows in increasing order.
type CSC struct {
	N      int
	ColPtr []int
	Row    []int
	Val    []float64
}

// Cholesky computes the factor L of A = L L^T for a symmetric positive definite A, row by row (up-looking). Row k
// of L solves a triangular system with the rows above it; its pattern is the subtree of the elimination tree that
// the entries a_ik, i < k, reach on their way up to k.
func (A *CSR) Cholesky() (*CSC, error) {
	n := A.N
	parent := A.Etree()
	cnt := A.ColCounts()
	cols := make([][]int, n)
	vals := make([][]float64, n)
	for j := 0; j < n; j++ {
		cols[j] = make([]int, 0, cnt[j])
		vals[j] = make([]float64, 0, cnt[j])
	}
	x := make([]float64, n)
	mark := make([]int, n)
	for i := range mark {
		mark[i] = -1
	}
	// region sparse-cholesky
	for k := 0; k < n; k++ {
		// the pattern of row k: climb the tree from each a_ik, i < k
		mark[k] = k
		s := []int{}
		d := 0.0
		for p := A.RowPtr[k]; p < A.RowPtr[k+1]; p++ {
			i := A.Col[p]
			if i > k {
				continue
			}
			if i == k {
				d = A.Val[p]
				continue
			}
			x[i] = A.Val[p]
			for ; mark[i] != k; i = parent[i] {
				mark[i] = k
				s = append(s, i)
			}
		}
		sort.Ints(s) // children come before their parents
		// solve with the rows above for row k of L
		for _, j := range s {
			lkj := x[j] / vals[j][0]
			x[j] = 0
			for q := 1; q < len(cols[j]); q++ {
				x[cols[j][q]] -= vals[j][q] * lkj
			}
			d -= lkj * lkj
			cols[j] = append(cols[j], k)
			vals[j] = append(vals[j], lkj)
		}
		if d <= 0 {
			return nil, ErrNotPositive
		}
		cols[k] = append(cols[k], k)
		vals[k] = append(vals[k], math.Sqrt(d))
	}
	// endregion
	L := &CSC{N: n, ColPtr: make([]int, n+1)}
	for j := 0; j < n; j++ {
		L.Row = append(L.Row, cols[j]...)
		L.Val = append(L.Val, vals[j]...)
		L.ColPtr[j+1] = len(L.Row)
	}
	return L, nil
}

// Dense returns the factor as a dense array.
func (L *CSC) Dense() [][]float64 {
	D := make([][]float64, L.N)
	for i := range D {
		D[i] = make([]float64, L.N)
	}
	for j := 0; j < L.N; j++ {
		for p := L.ColPtr[j]; p < L.ColPtr[j+1]; p++ {
			D[L.Row[p]][j] = L.Val[p]
		}
	}
	return D
}

// Fill returns the counts of the Cholesky factor of the 5-point matrix of the k by k grid in the four orders of
// the chapter: natural, reverse Cuthill-McKee, minimum degree and nested dissection, each as nnz(L) and the work.
func Fill(k int) (nnz, work [4]int) {
	A := Grid(k)
	g := A.Graph()
	orders := [4][]int{Natural(k * k), RCM(g), MinDegree(g), NestedDissection(k)}
	for t, o := range orders {
		c := A.Permute(o).ColCounts()
		nnz[t], work[t] = Sum(c), Work(c)
	}
	return
}
