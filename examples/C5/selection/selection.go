// Package selection has the programs of Chapter 6 of C5: the split of the cars into training and test cars and the
// polynomial fits of mpg on horsepower, the exact bias and variance of polynomial fits and of nearest neighbours on
// simulated data, the training error, the test error and Mallows's Cp of ridge regression of the wines, AIC and
// BIC, k-fold cross-validation, the leave-one-out shortcut for a linear smoother with a quadratic penalty,
// generalized cross-validation, the cross-validated lasso of the wines with the one standard error rule, the bias of
// selection outside the folds on simulated noise, and the bootstrap estimates of prediction error.
//
// It reuses the cars of examples/C5/linmodel, the wines, the ridge regression and the lasso of examples/C5/shrink,
// and the generator SplitMix64 of examples/C5/cluster, which figs/C5/_msel.py implements bit for bit, so that the
// Go tests and the figure programs draw the same splits, folds and simulated data.
package selection

import (
	"math"
	"sort"

	"github.com/tamnd/math3-handbook/examples/C3/mat"
	"github.com/tamnd/math3-handbook/examples/C5/cluster"
	"github.com/tamnd/math3-handbook/examples/C5/linmodel"
	"github.com/tamnd/math3-handbook/examples/C5/shrink"
)

// The split of the cars of Section 6.1, and the folds of Section 6.5.
const (
	NTrain    = 50
	SplitSeed = 7
	KFolds    = 10
	FoldSeed  = 6
)

// ranks returns the rows 0, ..., n-1 in the order of one uniform number per row from the generator with the seed,
// smallest first; ties keep the order of the rows.
func ranks(r *cluster.Rng, n int) []int {
	u := make([]float64, n)
	for i := range u {
		u[i] = r.Float()
	}
	idx := make([]int, n)
	for i := range idx {
		idx[i] = i
	}
	sort.SliceStable(idx, func(a, b int) bool { return u[idx[a]] < u[idx[b]] })
	return idx
}

// Folds returns the fold, 0 to k-1, of each of n rows: the row of rank r goes to fold r mod k.
func Folds(n, k int, seed uint64) []int {
	return foldsFrom(cluster.NewRng(seed), n, k)
}

func foldsFrom(r *cluster.Rng, n, k int) []int {
	f := make([]int, n)
	for rank, i := range ranks(r, n) {
		f[i] = rank % k
	}
	return f
}

// KFold returns the k-fold cross-validated error (1/n) sum_i L_i and the mean loss of each fold (the algorithm
// alg:msel-kfold). For each fold j, fit gets the other rows and returns the loss of a held-out row.
func KFold(fold []int, k int, fit func(train []int) func(i int) float64) (float64, []float64) {
	// region kfold
	n := len(fold)
	total, errs := 0.0, make([]float64, k)
	for j := range k {
		var train, held []int
		for i, f := range fold {
			if f == j {
				held = append(held, i)
			} else {
				train = append(train, i)
			}
		}
		loss := fit(train) // fit on the other folds
		for _, i := range held {
			l := loss(i)
			total += l
			errs[j] += l / float64(len(held))
		}
	}
	// endregion
	return total / float64(n), errs
}

// OneSE returns the index of the cross-validated error that is least, and the first index whose error is at most
// that least error plus its standard error. The indices run from the simplest model to the most complex.
func OneSE(cv, se []float64) (best, oneSE int) {
	for i, v := range cv {
		if v < cv[best] {
			best = i
		}
	}
	for i, v := range cv {
		if v <= cv[best]+se[best] {
			return best, i
		}
	}
	return best, best
}

// SE returns the standard error of the mean of the fold errors: their standard deviation over sqrt(k).
func SE(errs []float64) float64 {
	k := float64(len(errs))
	m := 0.0
	for _, e := range errs {
		m += e / k
	}
	s := 0.0
	for _, e := range errs {
		s += (e - m) * (e - m)
	}
	return math.Sqrt(s / (k - 1) / k)
}

// Penalized is the fit that minimizes ||y - X b||^2 + lam sum_j omega_j b_j^2, a linear smoother y -> S y with
// S = X (X^T X + lam Omega)^{-1} X^T.
type Penalized struct {
	Beta, Fitted, Diag []float64 // the coefficients, S y and the diagonal S_ii
}

// FitPenalized solves (X^T X + lam Omega) b = X^T y and computes S_ii = x_i^T (X^T X + lam Omega)^{-1} x_i.
func FitPenalized(X *mat.Dense, y []float64, lam float64, omega []float64) (*Penalized, error) {
	A := mat.Mul(X.T(), X)
	for j, w := range omega {
		A.Set(j, j, A.At(j, j)+lam*w)
	}
	lu, err := mat.Factor(A)
	if err != nil {
		return nil, err
	}
	f := &Penalized{Beta: lu.Solve(X.MulTVec(y))}
	f.Fitted = X.MulVec(f.Beta)
	f.Diag = make([]float64, X.Rows)
	for i := range X.Rows {
		x := X.Row(i)
		f.Diag[i] = mat.Dot(x, lu.Solve(x))
	}
	return f, nil
}

// LOOShortcut returns the leave-one-out residuals (y_i - yhat_i) / (1 - S_ii) of a linear smoother and their mean
// square (the algorithm alg:msel-loocv-smoother).
func LOOShortcut(y, fitted, diag []float64) ([]float64, float64) {
	// region loocv
	r := make([]float64, len(y))
	s := 0.0
	for i := range y {
		r[i] = (y[i] - fitted[i]) / (1 - diag[i]) // the residual of the fit without row i
		s += r[i] * r[i]
	}
	// endregion
	return r, s / float64(len(y))
}

// GCV returns the generalized cross-validation error (1/n) ||y - S y||^2 / (1 - tr S / n)^2 (the algorithm
// alg:msel-gcv).
func GCV(y, fitted []float64, trace float64) float64 {
	n := float64(len(y))
	s := 0.0
	for i := range y {
		s += (y[i] - fitted[i]) * (y[i] - fitted[i])
	}
	return s / n / ((1 - trace/n) * (1 - trace/n))
}

// Criteria returns AIC = -2 log L + 2p and BIC = -2 log L + p log n of a Gaussian linear model with the residual
// sum of squares rss on n rows and p parameters, the variance included, at the maximum of the likelihood, where
// -2 log L = n log(2 pi rss / n) + n (the algorithm alg:msel-criteria).
func Criteria(rss float64, n, p int) (aic, bic float64) {
	m2 := float64(n)*math.Log(2*math.Pi*rss/float64(n)) + float64(n)
	return m2 + 2*float64(p), m2 + float64(p)*math.Log(float64(n))
}

// Cars holds the 392 cars with horsepower mapped onto [-1, 1] (46 to -1, 230 to 1), and the split of Section 6.1:
// one uniform number per car from the seed SplitSeed, and the NTrain cars with the smallest numbers train.
type Cars struct {
	T, Y, HP    []float64
	Train, Test []int
}

// LoadCars reads the cars from dir.
func LoadCars(dir string) (*Cars, error) {
	c, err := linmodel.LoadCars(dir)
	if err != nil {
		return nil, err
	}
	test, train := shrink.TestRows(len(c.MPG), NTrain, SplitSeed) // the NTrain smallest numbers are the training cars
	return &Cars{T: linmodel.ToUnit(c.HP), Y: c.MPG, HP: c.HP, Train: train, Test: test}, nil
}

func pick(x []float64, rows []int) []float64 {
	out := make([]float64, len(rows))
	for k, i := range rows {
		out[k] = x[i]
	}
	return out
}

// Poly fits the polynomial of degree d to the rows and returns its coefficients.
func (c *Cars) Poly(rows []int, d int) []float64 {
	return linmodel.FitQR(linmodel.Powers(pick(c.T, rows), d), pick(c.Y, rows)).Beta
}

// MSE returns the mean squared error of the polynomial b over the rows.
func (c *Cars) MSE(b []float64, rows []int) float64 {
	pred := linmodel.Powers(pick(c.T, rows), len(b)-1).MulVec(b)
	s := 0.0
	for k, i := range rows {
		s += (c.Y[i] - pred[k]) * (c.Y[i] - pred[k])
	}
	return s / float64(len(rows))
}

// Errors returns the training and test errors of the polynomial of degree d fitted to the training cars.
func (c *Cars) Errors(d int) (train, test float64) {
	b := c.Poly(c.Train, d)
	return c.MSE(b, c.Train), c.MSE(b, c.Test)
}

// CV returns the k-fold cross-validated error of the degree d on the training cars, with folds from the seed.
func (c *Cars) CV(d, k int, seed uint64) float64 {
	fold := Folds(len(c.Train), k, seed)
	cv, _ := KFold(fold, k, func(train []int) func(int) float64 {
		b := c.Poly(pickInt(c.Train, train), d)
		return func(i int) float64 { return c.MSE(b, []int{c.Train[i]}) }
	})
	return cv
}

func pickInt(x []int, rows []int) []int {
	out := make([]int, len(rows))
	for k, i := range rows {
		out[k] = x[i]
	}
	return out
}

// LOOGCV returns the leave-one-out error by the shortcut, with S_ii the hat values, and the generalized
// cross-validated error of the degree d on the training cars.
func (c *Cars) LOOGCV(d int) (loo, gcv float64) {
	y := pick(c.Y, c.Train)
	f := linmodel.FitQR(linmodel.Powers(pick(c.T, c.Train), d), y)
	_, loo = LOOShortcut(y, f.Fitted, f.Hat)
	return loo, GCV(y, f.Fitted, float64(d+1))
}
