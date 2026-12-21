package selection

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/C3/mat"
	"github.com/tamnd/math3-handbook/examples/C5/cluster"
	"github.com/tamnd/math3-handbook/examples/C5/dataset"
	"github.com/tamnd/math3-handbook/examples/C5/linmodel"
	"github.com/tamnd/math3-handbook/examples/C5/shrink"
)

// RidgeRow is ridge regression of the training wines at one weight: the effective degrees of freedom, the training
// error, the test error and Cp = training error + 2 sigma^2 (1 + df) / n, the 1 for the intercept.
type RidgeRow struct {
	Lam, DF, Train, Test, Cp float64
}

// RidgeWines returns sigma^2 = RSS / (n - 12) of least squares and the rows for the weights 10^(k/20),
// k = -40, ..., 120, of Chapter 4.
func RidgeWines(w *shrink.Wines) (float64, []RidgeRow, error) {
	q := w.Fit
	rd, err := shrink.NewRidge(q)
	if err != nil {
		return 0, nil, err
	}
	n := float64(q.N)
	rss := func(b []float64) float64 {
		s := 0.0
		for _, r := range q.Residual(b) {
			s += r * r
		}
		return s
	}
	sigma2 := rss(rd.Coef(0)) / (n - float64(q.P) - 1)
	var rows []RidgeRow
	for k := -40; k <= 120; k++ {
		lam := math.Pow(10, float64(k)/20)
		b := rd.Coef(lam)
		df := rd.DF(lam)
		tr := rss(b) / n
		rows = append(rows, RidgeRow{lam, df, tr, w.TestError(b), tr + 2*sigma2*(1+df)/n})
	}
	return sigma2, rows, nil
}

// rawWines returns the 11 measurements and the quality of the training wines of Chapter 4, in the order of the
// file.
func rawWines(dir string) ([][]float64, []float64, error) {
	t, err := dataset.Wine(dir)
	if err != nil {
		return nil, nil, err
	}
	train, _ := shrink.TestRows(len(t.X), shrink.TestSize, shrink.Seed)
	var X [][]float64
	var y []float64
	for _, i := range train {
		X = append(X, t.X[i])
		y = append(y, float64(t.Label[i][0]-'0'))
	}
	return X, y, nil
}

// LassoCV runs k-fold cross-validation of the lasso of the training wines over the weights of grid, with folds
// from the seed. Each fold standardizes its own training rows (divisor n) and centres their quality, and the path
// is solved with warm starts to the tolerance tol. It returns the cross-validated errors and their standard errors.
func LassoCV(dir string, grid []float64, k int, seed uint64, tol float64) (cv, se []float64, err error) {
	X, y, err := rawWines(dir)
	if err != nil {
		return nil, nil, err
	}
	p := len(X[0])
	fold := Folds(len(y), k, seed)
	E := make([][]float64, k) // E[j][l]: the mean loss of fold j at the weight l
	cv = make([]float64, len(grid))
	for j := range k {
		var tr, va []int
		for i, f := range fold {
			if f == j {
				va = append(va, i)
			} else {
				tr = append(tr, i)
			}
		}
		m := float64(len(tr))
		mu, sc, yb := make([]float64, p), make([]float64, p), 0.0
		for _, i := range tr {
			yb += y[i] / m
			for c := range p {
				mu[c] += X[i][c] / m
			}
		}
		for _, i := range tr {
			for c := range p {
				sc[c] += (X[i][c] - mu[c]) * (X[i][c] - mu[c]) / m
			}
		}
		z := func(i int) []float64 {
			v := make([]float64, p)
			for c := range p {
				v[c] = (X[i][c] - mu[c]) / math.Sqrt(sc[c])
			}
			return v
		}
		var Z [][]float64
		var yc []float64
		for _, i := range tr {
			Z = append(Z, z(i))
			yc = append(yc, y[i]-yb)
		}
		q := shrink.NewProblem(Z, yc)
		b := make([]float64, p)
		E[j] = make([]float64, len(grid))
		for l, lam := range grid {
			q.CD(b, lam, tol, 100000, nil)
			for _, i := range va {
				e := y[i] - yb - mat.Dot(z(i), b)
				E[j][l] += e * e / float64(len(va))
				cv[l] += e * e / float64(len(y))
			}
		}
	}
	se = make([]float64, len(grid))
	for l := range grid {
		errs := make([]float64, k)
		for j := range k {
			errs[j] = E[j][l]
		}
		se[l] = SE(errs)
	}
	return cv, se, nil
}

// RidgeFoldCV returns the k-fold cross-validated errors of ridge regression with an unpenalized intercept of the
// training wines at each weight of lams, with folds from the seed. Each fold standardizes the measurements with the
// means and scales (divisor n) of its own training rows, as LassoCV does, so the held-out rows take no part in it.
func RidgeFoldCV(dir string, lams []float64, k int, seed uint64) ([]float64, error) {
	X, y, err := rawWines(dir)
	if err != nil {
		return nil, err
	}
	n, p := len(y), len(X[0])
	fold := Folds(n, k, seed)
	cv := make([]float64, len(lams))
	for j := range k {
		var tr, va []int
		for i, f := range fold {
			if f == j {
				va = append(va, i)
			} else {
				tr = append(tr, i)
			}
		}
		m := float64(len(tr))
		mu, sc := make([]float64, p), make([]float64, p)
		for _, i := range tr {
			for c := range p {
				mu[c] += X[i][c] / m
			}
		}
		for _, i := range tr {
			for c := range p {
				sc[c] += (X[i][c] - mu[c]) * (X[i][c] - mu[c]) / m
			}
		}
		row := func(i int) []float64 {
			v := make([]float64, p+1)
			v[0] = 1
			for c := range p {
				v[c+1] = (X[i][c] - mu[c]) / math.Sqrt(sc[c])
			}
			return v
		}
		Xt := mat.New(len(tr), p+1)
		yt := make([]float64, len(tr))
		for r, i := range tr {
			copy(Xt.Row(r), row(i))
			yt[r] = y[i]
		}
		G, rhs := mat.Mul(Xt.T(), Xt), Xt.MulTVec(yt)
		for l, lam := range lams {
			A := G.Copy()
			for c := 1; c <= p; c++ {
				A.Set(c, c, A.At(c, c)+lam)
			}
			lu, err := mat.Factor(A)
			if err != nil {
				return nil, err
			}
			b := lu.Solve(rhs)
			for _, i := range va {
				e := y[i] - mat.Dot(row(i), b)
				cv[l] += e * e / float64(n)
			}
		}
	}
	return cv, nil
}

// design returns [1 Z] for the standardized training wines.
func design(q *shrink.Problem) *mat.Dense {
	X := mat.New(q.N, q.P+1)
	for i := range q.N {
		X.Set(i, 0, 1)
		for j, c := range q.Cols {
			X.Set(i, j+1, c[i])
		}
	}
	return X
}

// Boot holds the estimates of the prediction error of least squares on the training wines: the training error,
// the bootstrap estimate, the leave-one-out bootstrap estimate and the .632 estimate.
type Boot struct {
	Err, Boot, LOO, E632 float64
}

// Bootstrap draws B bootstrap samples of the training wines by Intn from the generator with the seed and refits
// least squares with an intercept on each.
func Bootstrap(q *shrink.Problem, B int, seed uint64) Boot {
	X := design(q)
	y := q.Y
	n := q.N
	sq := func(b []float64, i int) float64 {
		e := y[i] - mat.Dot(X.Row(i), b)
		return e * e
	}
	var out Boot
	b := linmodel.FitQR(X, y)
	out.Err = b.RSS / float64(n)
	r := cluster.NewRng(seed)
	tot, cnt := make([]float64, n), make([]float64, n)
	for range B {
		in := make([]bool, n)
		Xb := mat.New(n, X.Cols)
		yb := make([]float64, n)
		for k := range n {
			i := r.Intn(n)
			in[i] = true
			copy(Xb.Row(k), X.Row(i))
			yb[k] = y[i]
		}
		bb := linmodel.FitQR(Xb, yb).Beta
		for i := range n {
			l := sq(bb, i)
			out.Boot += l / float64(n*B)
			if !in[i] {
				tot[i] += l
				cnt[i]++
			}
		}
	}
	for i := range n {
		out.LOO += tot[i] / cnt[i] / float64(n)
	}
	out.E632 = 0.368*out.Err + 0.632*out.LOO
	return out
}

// RidgeCV returns the leave-one-out and the generalized cross-validated errors of ridge regression with an
// unpenalized intercept on the training wines standardized once, at the weight lam. Both use one fit to all rows;
// the scaling uses the measurements only, not the quality.
func RidgeCV(q *shrink.Problem, lam float64) (loo, gcv float64, err error) {
	X := design(q)
	omega := make([]float64, X.Cols)
	for j := 1; j < X.Cols; j++ {
		omega[j] = 1
	}
	f, err := FitPenalized(X, q.Y, lam, omega)
	if err != nil {
		return 0, 0, err
	}
	_, loo = LOOShortcut(q.Y, f.Fitted, f.Diag)
	tr := 0.0
	for _, s := range f.Diag {
		tr += s
	}
	return loo, GCV(q.Y, f.Fitted, tr), nil
}
