// Package classify holds the programs of C5 Chapter 5: linear and quadratic discriminant analysis, Fisher's
// discriminant directions, logistic regression by iteratively reweighted least squares, the multinomial logistic
// model by Newton's method, the k-nearest-neighbour rule and ROC curves. The data are the 569 tumours of the WDBC
// data, split as in Chapter 11, the 342 penguins, the 1797 digits and simulated points with fixed seeds.
//
// The figure programs figs/C5/c5-clf-*.py compute the same numbers with the helpers in figs/C5/_clf.py.
package classify

import (
	"math"
	"strings"

	"github.com/tamnd/math3-handbook/examples/C5/cluster"
	"github.com/tamnd/math3-handbook/examples/C5/dataset"
	"github.com/tamnd/math3-handbook/examples/C5/kernel"
)

// The seeds of the simulated data and of the split of the digits.
const (
	BayesSeed = 20260501 // the simulated points of the Bayes classifier
	ConicSeed = 20260502 // the two classes with unequal covariances
	SepSeed   = 20260503 // the separated classes
	KnnSeed   = 20260504 // the two classes of the nearest-neighbour rule
	DigitSeed = 20260505 // the split of the digits
)

// Split holds data split into training and test sets, with the classes 0, ..., K-1 as labels.
type Split struct {
	Train, Test   [][]float64
	YTrain, YTest []int
	Names         []string
}

// standardize scales the columns of the training and test rows by the means and standard deviations (divisor n-1)
// of the training rows.
func standardize(tr, te [][]float64) ([][]float64, [][]float64) {
	p, n := len(tr[0]), float64(len(tr))
	mean, sd := make([]float64, p), make([]float64, p)
	for _, x := range tr {
		for j, v := range x {
			mean[j] += v / n
		}
	}
	for _, x := range tr {
		for j, v := range x {
			sd[j] += (v - mean[j]) * (v - mean[j]) / (n - 1)
		}
	}
	f := func(X [][]float64) [][]float64 {
		Z := make([][]float64, len(X))
		for i, x := range X {
			Z[i] = make([]float64, p)
			for j, v := range x {
				Z[i][j] = (v - mean[j]) / math.Sqrt(sd[j])
			}
		}
		return Z
	}
	return f(tr), f(te)
}

// Tumours shuffles the 569 tumours with the seed of Chapter 11 and takes the first 169 as the test set. With all
// false it keeps the 10 mean measurements, otherwise all 30. With scale true the columns are standardized by the
// training tumours. The label is 1 for malignant and 0 for benign.
func Tumours(dir string, all, scale bool) (*Split, error) {
	t, err := dataset.WDBC(dir)
	if err != nil {
		return nil, err
	}
	if !all {
		t = dataset.MeanColumns(t)
	}
	idx := kernel.Shuffle(kernel.TumourSeed, len(t.X))
	s := &Split{Names: t.Names}
	for k, i := range idx {
		y := 0
		if strings.TrimSpace(t.Label[i]) == "M" {
			y = 1
		}
		if k < 169 {
			s.Test, s.YTest = append(s.Test, t.X[i]), append(s.YTest, y)
		} else {
			s.Train, s.YTrain = append(s.Train, t.X[i]), append(s.YTrain, y)
		}
	}
	if scale {
		s.Train, s.Test = standardize(s.Train, s.Test)
	}
	return s, nil
}

// Penguins returns the 342 penguins with four measurements, standardized, and the species 0 Adelie, 1 Chinstrap,
// 2 Gentoo.
func Penguins(dir string) ([][]float64, []int, error) {
	ps, err := dataset.Penguins(dir)
	if err != nil {
		return nil, nil, err
	}
	t := dataset.PenguinMatrix(ps)
	X, _ := standardize(t.X, t.X[:1])
	y := make([]int, len(X))
	for i, s := range t.Label {
		switch s {
		case "Chinstrap":
			y[i] = 1
		case "Gentoo":
			y[i] = 2
		}
	}
	return X, y, nil
}

// Digits shuffles the 1797 digits with DigitSeed and takes the first 597 as the test set. The pixel counts are
// divided by 16, so that each lies in [0, 1].
func Digits(dir string) (*Split, error) {
	t, err := dataset.Digits(dir)
	if err != nil {
		return nil, err
	}
	idx := kernel.Shuffle(DigitSeed, len(t.X))
	s := &Split{Names: t.Names}
	for k, i := range idx {
		x := make([]float64, len(t.X[i]))
		for j, v := range t.X[i] {
			x[j] = v / 16
		}
		y := int(strings.TrimSpace(t.Label[i])[0] - '0')
		if k < 597 {
			s.Test, s.YTest = append(s.Test, x), append(s.YTest, y)
		} else {
			s.Train, s.YTrain = append(s.Train, x), append(s.YTrain, y)
		}
	}
	return s, nil
}

// Gaussians draws sizes[k] points from the normal law with mean means[k] and covariance L L^T for each class k,
// where L = chols[k] is lower triangular, in the order of the classes.
func Gaussians(seed uint64, means [][]float64, chols [][][]float64, sizes []int) ([][]float64, []int) {
	r := cluster.NewRng(seed)
	var X [][]float64
	var y []int
	for k, m := range means {
		p := len(m)
		for i := 0; i < sizes[k]; i++ {
			z := make([]float64, p)
			for j := range z {
				z[j] = r.Normal()
			}
			x := make([]float64, p)
			for a := 0; a < p; a++ {
				x[a] = m[a]
				for b := 0; b <= a; b++ {
					x[a] += chols[k][a][b] * z[b]
				}
			}
			X, y = append(X, x), append(y, k)
		}
	}
	return X, y
}

// Errors counts the i with pred[i] != y[i].
func Errors(pred, y []int) int {
	e := 0
	for i := range y {
		if pred[i] != y[i] {
			e++
		}
	}
	return e
}

// Confusion returns the K by K matrix whose entry (a, b) counts the points of class a assigned to class b.
func Confusion(pred, y []int, K int) [][]int {
	C := make([][]int, K)
	for a := range C {
		C[a] = make([]int, K)
	}
	for i := range y {
		C[y[i]][pred[i]]++
	}
	return C
}
