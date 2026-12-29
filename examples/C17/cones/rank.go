package cones

import "math"

// nullVector returns a nonzero vector z with M z = 0 for an m x q matrix M
// with m < q, by Gaussian elimination with partial pivoting.
func nullVector(mat [][]float64, q int) []float64 {
	m := len(mat)
	a := make([][]float64, m)
	for i := range a {
		a[i] = append([]float64(nil), mat[i]...)
	}
	pivCol := make([]int, 0, m)
	row := 0
	for col := 0; col < q && row < m; col++ {
		p := row
		for i := row + 1; i < m; i++ {
			if math.Abs(a[i][col]) > math.Abs(a[p][col]) {
				p = i
			}
		}
		if math.Abs(a[p][col]) < 1e-12 {
			continue
		}
		a[row], a[p] = a[p], a[row]
		for i := 0; i < m; i++ {
			if i != row {
				f := a[i][col] / a[row][col]
				for j := col; j < q; j++ {
					a[i][j] -= f * a[row][j]
				}
			}
		}
		pivCol = append(pivCol, col)
		row++
	}
	isPiv := make([]bool, q)
	for _, c := range pivCol {
		isPiv[c] = true
	}
	free := 0
	for free < q && isPiv[free] {
		free++
	}
	z := make([]float64, q)
	z[free] = 1
	for r, c := range pivCol {
		z[c] = -a[r][free] / a[r][c]
	}
	return z
}

// ReduceRank takes a positive semidefinite X with <A_i, X> = b_i and returns
// a positive semidefinite matrix with the same values <A_i, .> and its rank r,
// with r(r+1)/2 <= m, by the steps of the proof of the theorem of Barvinok
// and Pataki. It does not change x.
func ReduceRank(x0 [][]float64, as [][][]float64) ([][]float64, int) {
	n := len(x0)
	x := make([][]float64, n)
	for i := range x {
		x[i] = append([]float64(nil), x0[i]...)
	}
	cons := as
	m := len(cons)
	for {
		vals, vecs := Eigen(x)
		r := 0
		for r < n && vals[r] > 1e-9*math.Max(1, vals[0]) {
			r++
		}
		if r*(r+1)/2 <= m {
			return x, r
		}
		v := make([][]float64, n) // X = V V^T with V of size n x r
		for i := range v {
			v[i] = make([]float64, r)
			for j := 0; j < r; j++ {
				v[i][j] = vecs[i][j] * math.Sqrt(vals[j])
			}
		}
		// the linear map Z -> (<V^T A_i V, Z>) on S^r has a kernel
		q := r * (r + 1) / 2
		mat := make([][]float64, m)
		for i, a := range cons {
			w := congruence(v, a)
			mat[i] = make([]float64, 0, q)
			for p := 0; p < r; p++ {
				for s := p; s < r; s++ {
					if p == s {
						mat[i] = append(mat[i], w[p][p])
					} else {
						mat[i] = append(mat[i], 2*w[p][s])
					}
				}
			}
		}
		zv := nullVector(mat, q)
		z := make([][]float64, r)
		for i := range z {
			z[i] = make([]float64, r)
		}
		idx := 0
		for p := 0; p < r; p++ {
			for s := p; s < r; s++ {
				z[p][s], z[s][p] = zv[idx], zv[idx]
				idx++
			}
		}
		// region rank
		zvals, _ := Eigen(z)
		if zvals[0] < -zvals[r-1] { // make the largest eigenvalue positive
			for i := range z {
				for j := range z[i] {
					z[i][j] = -z[i][j]
				}
			}
			zvals[0] = -zvals[r-1]
		}
		tstar := 1 / zvals[0] // I - t Z is singular at t*
		for i := 0; i < n; i++ {
			for j := 0; j < n; j++ {
				s := 0.0
				for p := 0; p < r; p++ {
					s += v[i][p] * v[j][p]
					for u := 0; u < r; u++ {
						s -= tstar * v[i][p] * z[p][u] * v[j][u]
					}
				}
				x[i][j] = s
			}
		}
		// endregion
	}
}

// congruence returns V^T A V.
func congruence(v, a [][]float64) [][]float64 {
	n, r := len(v), len(v[0])
	w := make([][]float64, r)
	for p := 0; p < r; p++ {
		w[p] = make([]float64, r)
		for s := 0; s < r; s++ {
			t := 0.0
			for i := 0; i < n; i++ {
				for j := 0; j < n; j++ {
					t += v[i][p] * a[i][j] * v[j][s]
				}
			}
			w[p][s] = t
		}
	}
	return w
}

// CycleCut holds the semidefinite bound for the largest cut of the cycle C5.
type CycleCut struct {
	MaxCut    int     // the largest cut, by trying all 32 signs
	LambdaMax float64 // the largest eigenvalue of the Laplacian
	Dual      float64 // 5 lambda_max / 4, the dual value with y = lambda_max/4
	Primal    float64 // L.X/4 with X_ij = cos(4 pi (i - j)/5)
	MinEigX   float64 // the smallest eigenvalue of X
	RankX     int     // the rank of X
}

// Cycle5 computes the bound 5(5 + sqrt 5)/8 for the cut problem on C5 from
// both sides.
func Cycle5() CycleCut {
	const n = 5
	var cc CycleCut
	lap := make([][]float64, n)
	x := make([][]float64, n)
	for i := 0; i < n; i++ {
		lap[i] = make([]float64, n)
		x[i] = make([]float64, n)
	}
	for i := 0; i < n; i++ {
		j := (i + 1) % n
		lap[i][i] += 1
		lap[j][j] += 1
		lap[i][j] -= 1
		lap[j][i] -= 1
		for k := 0; k < n; k++ {
			x[i][k] = math.Cos(4 * math.Pi * float64(i-k) / n)
		}
	}
	for s := 0; s < 1<<n; s++ {
		cut := 0
		for i := 0; i < n; i++ {
			if (s>>i)&1 != (s>>((i+1)%n))&1 {
				cut++
			}
		}
		cc.MaxCut = max(cc.MaxCut, cut)
	}
	lv, _ := Eigen(lap)
	cc.LambdaMax = lv[0]
	cc.Dual = n * lv[0] / 4
	cc.Primal = TraceDot(lap, x) / 4
	xv, _ := Eigen(x)
	cc.MinEigX = xv[n-1]
	for _, v := range xv {
		if v > 1e-9 {
			cc.RankX++
		}
	}
	return cc
}
