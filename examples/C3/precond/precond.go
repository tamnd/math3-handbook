// Package precond has the programs of Chapter 13 of C3: incomplete LU by levels of fill (IC(0) and ILU(0) at level
// 0), its modified form, ILUT by a drop tolerance, the Jacobi and SSOR preconditioners, preconditioned conjugate
// gradients with the extreme eigenvalues of the preconditioned matrix from its coefficients, flexible GMRES, the
// sparse approximate inverse on the pattern of A, and the block diagonal preconditioner of a saddle point system.
//
// The figure programs in figs/C3/_pcd.py follow the same rules, so that the counts agree. Each solver starts from
// x0 = 0 and returns the relative residual norms, entry k after k steps.
package precond

import (
	"container/heap"
	"math"
	"sort"

	"github.com/tamnd/math3-handbook/examples/C3/sparse"
)

// Op is a linear map given by its product with a vector.
type Op func(x []float64) []float64

func dot(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

func norm(x []float64) float64 { return math.Sqrt(dot(x, x)) }

// Grid returns the matrix of the m by m grid with the points numbered row by row: 4 on the diagonal, lo to the
// previous point and hi to the next point in each direction. Grid(m, -1, -1) is the 5-point matrix.
func Grid(m int, lo, hi float64) *sparse.CSR {
	n := m * m
	A := &sparse.CSR{N: n, RowPtr: make([]int, n+1)}
	for v := 0; v < n; v++ {
		i, j := v/m, v%m
		add := func(w int, a float64) { A.Col = append(A.Col, w); A.Val = append(A.Val, a) }
		if i > 0 {
			add(v-m, lo)
		}
		if j > 0 {
			add(v-1, lo)
		}
		add(v, 4)
		if j < m-1 {
			add(v+1, hi)
		}
		if i < m-1 {
			add(v+m, hi)
		}
		A.RowPtr[v+1] = len(A.Val)
	}
	return A
}

// ConvDiff is h^2 times the centered difference matrix of -u_xx - u_yy + w (u_x + u_y), h = 1/(m+1).
func ConvDiff(m int, w float64) *sparse.CSR {
	h := 1 / float64(m+1)
	return Grid(m, -1-w*h/2, -1+w*h/2)
}

// Row is a sparse row: the columns in increasing order and their values.
type Row struct {
	Col []int
	Val []float64
}

// Factor is an incomplete factorization L U: L unit lower triangular (its strict part is stored) and U upper
// triangular with the diagonal first in each row.
type Factor struct {
	L, U []Row
}

// NNZ counts the stored entries of L and U, with the unit diagonal of L counted once.
func (F *Factor) NNZ() (l, u int) {
	for i := range F.L {
		l += len(F.L[i].Col) + 1
		u += len(F.U[i].Col)
	}
	return l, u
}

type intHeap []int

func (h intHeap) Len() int           { return len(h) }
func (h intHeap) Less(i, j int) bool { return h[i] < h[j] }
func (h intHeap) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *intHeap) Push(x any)        { *h = append(*h, x.(int)) }
func (h *intHeap) Pop() any {
	old := *h
	x := old[len(old)-1]
	*h = old[:len(old)-1]
	return x
}

// ILU computes an incomplete LU factorization of A row by row in the IKJ order. With tol = 0 a fill entry is kept
// if its level lev(i, k) + lev(k, j) + 1 is at most level, where the entries of A have level 0; level 0 gives IC(0)
// for a symmetric matrix and ILU(0). With tol > 0 (ILUT) every entry of row i off the diagonal below tol ||a_i||_2
// is dropped, and level is ignored. With modified the dropped fill is added to the diagonal, so that L U and A have
// the same row sums (MIC and MILU).
func ILU(A *sparse.CSR, level int, tol float64, modified bool) *Factor {
	// region ilu
	n := A.N
	F := &Factor{L: make([]Row, n), U: make([]Row, n)}
	ulev := make([][]int, n) // the levels of the entries of U
	w := make([]float64, n)  // the working row
	lev := make([]int, n)    // the levels of its entries
	in := make([]bool, n)    // the pattern of the working row
	for i := 0; i < n; i++ {
		var pat []int
		h := &intHeap{}
		an := 0.0
		for p := A.RowPtr[i]; p < A.RowPtr[i+1]; p++ {
			j := A.Col[p]
			w[j], lev[j], in[j] = A.Val[p], 0, true
			pat = append(pat, j)
			an += A.Val[p] * A.Val[p]
			if j < i {
				heap.Push(h, j)
			}
		}
		tau := tol * math.Sqrt(an)
		dropped := 0.0
		for h.Len() > 0 {
			k := heap.Pop(h).(int)
			lik := w[k] / F.U[k].Val[0] // the multiplier l_ik
			if tol > 0 && math.Abs(lik) < tau {
				in[k] = false
				continue
			}
			w[k] = lik
			for q := 1; q < len(F.U[k].Col); q++ {
				j, f, l := F.U[k].Col[q], -lik*F.U[k].Val[q], lev[k]+ulev[k][q]+1
				switch {
				case in[j]:
					w[j] += f
					lev[j] = min(lev[j], l)
				case tol == 0 && l > level:
					dropped += f // a fill entry outside the pattern
				default:
					w[j], lev[j], in[j] = f, l, true
					pat = append(pat, j)
					if j < i {
						heap.Push(h, j)
					}
				}
			}
		}
		if modified {
			w[i] += dropped
		}
		sort.Ints(pat)
		U := Row{Col: []int{i}, Val: []float64{w[i]}}
		ul := []int{lev[i]}
		for _, j := range pat {
			if !in[j] || j == i {
				in[j] = false
				continue
			}
			in[j] = false
			if tol > 0 && math.Abs(w[j]) < tau {
				continue
			}
			if j < i {
				F.L[i].Col = append(F.L[i].Col, j)
				F.L[i].Val = append(F.L[i].Val, w[j])
			} else {
				U.Col = append(U.Col, j)
				U.Val = append(U.Val, w[j])
				ul = append(ul, lev[j])
			}
		}
		F.U[i], ulev[i] = U, ul
	}
	// endregion ilu
	return F
}

// Solve returns (L U)^-1 r by forward and back substitution.
func (F *Factor) Solve(r []float64) []float64 {
	n := len(r)
	y := append([]float64(nil), r...)
	for i := 0; i < n; i++ {
		for q, j := range F.L[i].Col {
			y[i] -= F.L[i].Val[q] * y[j]
		}
	}
	for i := n - 1; i >= 0; i-- {
		for q := 1; q < len(F.U[i].Col); q++ {
			y[i] -= F.U[i].Val[q] * y[F.U[i].Col[q]]
		}
		y[i] /= F.U[i].Val[0]
	}
	return y
}

// Jacobi returns r -> D^-1 r for the diagonal D of A.
func Jacobi(A *sparse.CSR) Op {
	d := make([]float64, A.N)
	for i := 0; i < A.N; i++ {
		for p := A.RowPtr[i]; p < A.RowPtr[i+1]; p++ {
			if A.Col[p] == i {
				d[i] = A.Val[p]
			}
		}
	}
	return func(r []float64) []float64 {
		z := make([]float64, len(r))
		for i := range r {
			z[i] = r[i] / d[i]
		}
		return z
	}
}

// SSOR returns r -> M^-1 r for M = (D - omega L) D^-1 (D - omega L^T) / (omega (2 - omega)), A = D - L - L^T:
// a forward and a backward triangular solve with a scaling by D between them.
func SSOR(A *sparse.CSR, omega float64) Op {
	n := A.N
	d := make([]float64, n)
	for i := 0; i < n; i++ {
		for p := A.RowPtr[i]; p < A.RowPtr[i+1]; p++ {
			if A.Col[p] == i {
				d[i] = A.Val[p]
			}
		}
	}
	return func(r []float64) []float64 {
		y := make([]float64, n)
		for i := 0; i < n; i++ {
			s := omega * (2 - omega) * r[i]
			for p := A.RowPtr[i]; p < A.RowPtr[i+1] && A.Col[p] < i; p++ {
				s -= omega * A.Val[p] * y[A.Col[p]]
			}
			y[i] = s / d[i]
		}
		for i := range y {
			y[i] *= d[i]
		}
		for i := n - 1; i >= 0; i-- {
			s := y[i]
			for p := A.RowPtr[i+1] - 1; p >= A.RowPtr[i] && A.Col[p] > i; p-- {
				s -= omega * A.Val[p] * y[A.Col[p]]
			}
			y[i] = s / d[i]
		}
		return y
	}
}

// Identity is the preconditioner M = I.
func Identity(r []float64) []float64 { return append([]float64(nil), r...) }

// PCG runs preconditioned conjugate gradients on A x = b from x0 = 0 until ||r_k|| <= tol ||b|| or maxIter steps.
// It returns the relative residual norms, x, and the coefficients alpha_k and beta_k.
func PCG(A, Minv Op, b []float64, tol float64, maxIter int) (res, x, alpha, beta []float64) {
	// region pcg
	n := len(b)
	x = make([]float64, n)
	r := append([]float64(nil), b...)
	z := Minv(r)
	p := append([]float64(nil), z...)
	rz, nb := dot(r, z), norm(b)
	res = []float64{1}
	for k := 0; k < maxIter && res[k] > tol; k++ {
		q := A(p)
		a := rz / dot(p, q)
		for i := range x {
			x[i] += a * p[i]
			r[i] -= a * q[i]
		}
		res = append(res, norm(r)/nb)
		z = Minv(r) // the preconditioned residual
		rzNew := dot(r, z)
		bk := rzNew / rz
		for i := range p {
			p[i] = z[i] + bk*p[i]
		}
		rz = rzNew
		alpha, beta = append(alpha, a), append(beta, bk)
	}
	// endregion pcg
	return res, x, alpha, beta
}

// Extremes returns the smallest and the largest eigenvalue of the Lanczos matrix J_k built from the coefficients
// of k steps of (preconditioned) CG: delta_{j+1} = 1/alpha_j + beta_{j-1}/alpha_{j-1} on the diagonal and
// eta_{j+1} = sqrt(beta_j)/alpha_j beside it. The eigenvalues are found by bisection with Sturm counts.
func Extremes(alpha, beta []float64) (lo, hi float64) {
	k := len(alpha)
	d, e := make([]float64, k), make([]float64, k)
	for j := 0; j < k; j++ {
		d[j] = 1 / alpha[j]
		if j > 0 {
			d[j] += beta[j-1] / alpha[j-1]
		}
		if j < k-1 {
			e[j] = math.Sqrt(beta[j]) / alpha[j]
		}
	}
	a, b := math.Inf(1), math.Inf(-1)
	for j := 0; j < k; j++ {
		g := math.Abs(e[j])
		if j > 0 {
			g += math.Abs(e[j-1])
		}
		a, b = math.Min(a, d[j]-g), math.Max(b, d[j]+g)
	}
	count := func(x float64) int { // the number of eigenvalues below x
		c, q := 0, 1.0
		for j := 0; j < k; j++ {
			off := 0.0
			if j > 0 {
				off = e[j-1] * e[j-1] / q
			}
			q = d[j] - x - off
			if q == 0 {
				q = 1e-300
			}
			if q < 0 {
				c++
			}
		}
		return c
	}
	find := func(idx int) float64 { // the eigenvalue with index idx, counting from 0
		l, u := a, b
		for it := 0; it < 200 && u-l > 1e-15*math.Max(1, math.Abs(u)); it++ {
			mid := (l + u) / 2
			if count(mid) > idx {
				u = mid
			} else {
				l = mid
			}
		}
		return (l + u) / 2
	}
	return find(0), find(k - 1)
}

// Kappa estimates kappa(M^-1 A) from PCG on A x = 1 run until the relative residual is below 1e-13.
func Kappa(A *sparse.CSR, Minv Op) float64 {
	b := make([]float64, A.N)
	for i := range b {
		b[i] = 1
	}
	_, _, al, be := PCG(A.MatVec, Minv, b, 1e-13, 2000)
	lo, hi := Extremes(al, be)
	return hi / lo
}

// FGMRES runs flexible GMRES on A x = b from x0 = 0 without restarts: z_j = prec(j, v_j) may change from step to
// step, and x_k = Z_k y_k with y_k from the Hessenberg matrix of A Z_k = V_{k+1} H_k. With a fixed preconditioner
// this is GMRES with right preconditioning. It returns the relative residual norms and x.
func FGMRES(A Op, b []float64, prec func(j int, v []float64) []float64, tol float64, maxIter int) (res, x []float64) {
	// region fgmres
	n, nb := len(b), norm(b)
	V, Z := [][]float64{make([]float64, n)}, [][]float64{}
	for i := range b {
		V[0][i] = b[i] / nb
	}
	H := make([][]float64, maxIter+1) // column j of H in H[j], rotated
	cs, sn, g := make([]float64, maxIter), make([]float64, maxIter), make([]float64, maxIter+1)
	g[0] = nb
	res = []float64{1}
	k := 0
	for j := 0; j < maxIter; j++ {
		Z = append(Z, prec(j, V[j])) // z_j = M_j^-1 v_j
		w := A(Z[j])
		h := make([]float64, j+2)
		for i := 0; i <= j; i++ {
			h[i] = dot(V[i], w)
			for t := range w {
				w[t] -= h[i] * V[i][t]
			}
		}
		hn := norm(w)
		h[j+1] = hn
		for i := 0; i < j; i++ {
			h[i], h[i+1] = cs[i]*h[i]+sn[i]*h[i+1], -sn[i]*h[i]+cs[i]*h[i+1]
		}
		rr := math.Hypot(h[j], hn)
		cs[j], sn[j] = h[j]/rr, hn/rr
		h[j], h[j+1] = rr, 0
		g[j+1], g[j] = -sn[j]*g[j], cs[j]*g[j]
		H[j], k = h, j+1
		res = append(res, math.Abs(g[k])/nb)
		if res[k] <= tol || hn == 0 {
			break
		}
		v := make([]float64, n)
		for t := range w {
			v[t] = w[t] / hn
		}
		V = append(V, v)
	}
	y := make([]float64, k) // back substitution with the rotated H
	for i := k - 1; i >= 0; i-- {
		s := g[i]
		for j := i + 1; j < k; j++ {
			s -= H[j][i] * y[j]
		}
		y[i] = s / H[i][i]
	}
	x = make([]float64, n)
	for j := 0; j < k; j++ {
		for t := range x {
			x[t] += y[j] * Z[j][t]
		}
	}
	// endregion fgmres
	return res, x
}

// FirstBelow is the first k with h[k] <= t, or -1.
func FirstBelow(h []float64, t float64) int {
	for k, v := range h {
		if v <= t {
			return k
		}
	}
	return -1
}

// lstsq solves min ||C y - e|| for a small dense C of full column rank by modified Gram-Schmidt.
func lstsq(C [][]float64, e []float64) []float64 {
	m, n := len(C), len(C[0])
	Q := make([][]float64, n) // the columns
	R := make([][]float64, n)
	for j := 0; j < n; j++ {
		q := make([]float64, m)
		for i := 0; i < m; i++ {
			q[i] = C[i][j]
		}
		R[j] = make([]float64, n)
		for i := 0; i < j; i++ {
			R[i][j] = dot(Q[i], q)
			for t := range q {
				q[t] -= R[i][j] * Q[i][t]
			}
		}
		R[j][j] = norm(q)
		for t := range q {
			q[t] /= R[j][j]
		}
		Q[j] = q
	}
	y := make([]float64, n)
	for i := n - 1; i >= 0; i-- {
		s := dot(Q[i], e)
		for j := i + 1; j < n; j++ {
			s -= R[i][j] * y[j]
		}
		y[i] = s / R[i][i]
	}
	return y
}

// SPAI returns the sparse approximate inverse on the pattern of A as a dense matrix: column j of M minimizes
// ||A m_j - e_j||_2 over the vectors with nonzeros in the pattern J of column j of A. Only the rows I of A that
// meet J matter, so each column is a least squares problem of size |I| by |J|.
func SPAI(A *sparse.CSR) [][]float64 {
	// region spai
	n, D := A.N, A.Dense()
	M := make([][]float64, n)
	for i := range M {
		M[i] = make([]float64, n)
	}
	for j := 0; j < n; j++ {
		var J, I []int
		for i := 0; i < n; i++ {
			if D[i][j] != 0 {
				J = append(J, i) // the pattern of column j
			}
		}
		for i := 0; i < n; i++ {
			for _, c := range J {
				if D[i][c] != 0 {
					I = append(I, i) // the rows that meet J
					break
				}
			}
		}
		C, e := make([][]float64, len(I)), make([]float64, len(I))
		for r, i := range I {
			C[r] = make([]float64, len(J))
			for c, t := range J {
				C[r][c] = D[i][t]
			}
			if i == j {
				e[r] = 1
			}
		}
		y := lstsq(C, e)
		for c, t := range J {
			M[t][j] = y[c]
		}
	}
	// endregion spai
	return M
}

// Saddle returns the saddle point matrix K = [A B^T; B 0] with A = tridiag(-1, 4, -1) of size n and B of size m by
// n with b_ij = sin(i j), i and j counted from 1, and the block diagonal P = diag(A, B A^-1 B^T).
func Saddle(n, m int) (K, P [][]float64) {
	N := n + m
	K, P = make([][]float64, N), make([][]float64, N)
	for i := range K {
		K[i], P[i] = make([]float64, N), make([]float64, N)
	}
	A := make([][]float64, n)
	for i := 0; i < n; i++ {
		A[i] = make([]float64, n)
		A[i][i] = 4
		if i > 0 {
			A[i][i-1] = -1
		}
		if i < n-1 {
			A[i][i+1] = -1
		}
		copy(K[i], A[i])
		copy(P[i], A[i])
	}
	B := make([][]float64, m)
	for i := 0; i < m; i++ {
		B[i] = make([]float64, n)
		for j := 0; j < n; j++ {
			B[i][j] = math.Sin(float64((i + 1) * (j + 1)))
			K[n+i][j], K[j][n+i] = B[i][j], B[i][j]
		}
	}
	L := Cholesky(A)
	W := make([][]float64, m) // W = L^-1 B^T, stored by columns
	for i := 0; i < m; i++ {
		W[i] = forward(L, B[i])
	}
	for i := 0; i < m; i++ {
		for j := 0; j < m; j++ {
			P[n+i][n+j] = dot(W[i], W[j])
		}
	}
	return K, P
}

// Cholesky returns the lower triangular L with A = L L^T for a dense symmetric positive definite A.
func Cholesky(A [][]float64) [][]float64 {
	n := len(A)
	L := make([][]float64, n)
	for i := range L {
		L[i] = make([]float64, n)
		for j := 0; j <= i; j++ {
			s := A[i][j]
			for k := 0; k < j; k++ {
				s -= L[i][k] * L[j][k]
			}
			if i == j {
				L[i][i] = math.Sqrt(s)
			} else {
				L[i][j] = s / L[j][j]
			}
		}
	}
	return L
}

func forward(L [][]float64, b []float64) []float64 {
	y := append([]float64(nil), b...)
	for i := range y {
		for k := 0; k < i; k++ {
			y[i] -= L[i][k] * y[k]
		}
		y[i] /= L[i][i]
	}
	return y
}

// Congruence returns L^-1 K L^-T for P = L L^T, the split preconditioned matrix.
func Congruence(K, P [][]float64) (H, L [][]float64) {
	n := len(K)
	L = Cholesky(P)
	T := make([][]float64, n) // T = L^-1 K, a column at a time, K symmetric
	for j := 0; j < n; j++ {
		T[j] = forward(L, K[j]) // column j of L^-1 K
	}
	H = make([][]float64, n)
	for i := range H {
		H[i] = make([]float64, n)
	}
	for i := 0; i < n; i++ {
		row := make([]float64, n) // row i of L^-1 K
		for j := 0; j < n; j++ {
			row[j] = T[j][i]
		}
		c := forward(L, row) // (L^-1 K L^-T) row i
		for j := 0; j < n; j++ {
			H[i][j] = c[j]
		}
	}
	return H, L
}

// SymEig returns the eigenvalues of a dense symmetric matrix in increasing order by cyclic Jacobi rotations.
func SymEig(S [][]float64) []float64 {
	n := len(S)
	A := make([][]float64, n)
	for i := range A {
		A[i] = append([]float64(nil), S[i]...)
	}
	for sweep := 0; sweep < 100; sweep++ {
		off := 0.0
		for i := 0; i < n; i++ {
			for j := i + 1; j < n; j++ {
				off += A[i][j] * A[i][j]
			}
		}
		if off < 1e-30 {
			break
		}
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				if A[p][q] == 0 {
					continue
				}
				th := (A[q][q] - A[p][p]) / (2 * A[p][q])
				t := math.Copysign(1, th) / (math.Abs(th) + math.Sqrt(th*th+1))
				c := 1 / math.Sqrt(t*t+1)
				s := t * c
				for k := 0; k < n; k++ {
					akp, akq := A[k][p], A[k][q]
					A[k][p], A[k][q] = c*akp-s*akq, s*akp+c*akq
				}
				for k := 0; k < n; k++ {
					apk, aqk := A[p][k], A[q][k]
					A[p][k], A[q][k] = c*apk-s*aqk, s*apk+c*aqk
				}
			}
		}
	}
	ev := make([]float64, n)
	for i := range ev {
		ev[i] = A[i][i]
	}
	sort.Float64s(ev)
	return ev
}

// DenseOp is the product with a dense matrix.
func DenseOp(A [][]float64) Op {
	return func(x []float64) []float64 {
		y := make([]float64, len(A))
		for i := range A {
			y[i] = dot(A[i], x)
		}
		return y
	}
}
