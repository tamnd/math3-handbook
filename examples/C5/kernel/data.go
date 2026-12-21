package kernel

import (
	"math"
	"strings"

	"github.com/tamnd/math3-handbook/examples/C5/cluster"
	"github.com/tamnd/math3-handbook/examples/C5/dataset"
)

// The seeds of the simulated data and of the random splits.
const (
	RingSeed     = 20261223 // the rings of Chapter 7
	RingTestSeed = 20261224 // a second draw of the rings, the test set
	CarsSeed     = 20261101
	TumourSeed   = 20261111
	BlobSeed     = 20261226
	RFFSeed      = 20261225
)

// RingData returns 150 simulated points on each circle of radius 1 and 3, with normal noise 0.1 in the radius,
// and the labels +1 for the inner ring and -1 for the outer ring.
func RingData(seed uint64) ([][]float64, []float64) {
	X, g := cluster.Rings(cluster.NewRng(seed), 150, []float64{1, 3}, 0.1)
	y := make([]float64, len(g))
	for i, j := range g {
		y[i] = 1
		if j == 1 {
			y[i] = -1
		}
	}
	return X, y
}

// BlobData returns 20 simulated points around (0, 0) with label -1 and 20 around (2.5, 2.5) with label +1, with
// independent normal coordinates of standard deviation 1.
func BlobData() ([][]float64, []float64) {
	X, g := cluster.Blobs(cluster.NewRng(BlobSeed), [][2]float64{{0, 0}, {2.5, 2.5}}, []int{20, 20}, 1)
	y := make([]float64, len(g))
	for i, j := range g {
		y[i] = -1
		if j == 1 {
			y[i] = 1
		}
	}
	return X, y
}

// Shuffle returns a random permutation of 0, ..., n-1 by the method of Fisher and Yates.
func Shuffle(seed uint64, n int) []int {
	r := cluster.NewRng(seed)
	idx := make([]int, n)
	for i := range idx {
		idx[i] = i
	}
	for i := n - 1; i > 0; i-- {
		j := r.Intn(i + 1)
		idx[i], idx[j] = idx[j], idx[i]
	}
	return idx
}

// Cars returns the horsepower and the mpg of the 392 cars of Auto MPG that have a horsepower, the loader of
// Chapter 2 with the six cars of missing horsepower left out.
func Cars(dir string) (hp, mpg []float64, err error) {
	cs, err := dataset.Auto(dir)
	if err != nil {
		return nil, nil, err
	}
	for _, c := range cs {
		if !math.IsNaN(c.Horsepower) {
			hp = append(hp, c.Horsepower)
			mpg = append(mpg, c.MPG)
		}
	}
	return hp, mpg, nil
}

// Tumours holds the tumours split into training and test sets. The 10 mean measurements are standardized by the
// means and standard deviations of the training tumours. A label is +1 for malignant and -1 for benign.
type Tumours struct {
	Train, Test   [][]float64
	YTrain, YTest []float64
}

// LoadTumours shuffles the 569 tumours with TumourSeed and takes the first 169 as the test set.
func LoadTumours(dir string) (*Tumours, error) {
	t, err := dataset.WDBC(dir)
	if err != nil {
		return nil, err
	}
	m := dataset.MeanColumns(t)
	idx := Shuffle(TumourSeed, len(m.X))
	te, tr := idx[:169], idx[169:]
	p := len(m.X[0])
	mean, sd := make([]float64, p), make([]float64, p)
	for _, i := range tr {
		for j, v := range m.X[i] {
			mean[j] += v / float64(len(tr))
		}
	}
	for _, i := range tr {
		for j, v := range m.X[i] {
			sd[j] += (v - mean[j]) * (v - mean[j]) / float64(len(tr)-1)
		}
	}
	for j := range sd {
		sd[j] = math.Sqrt(sd[j])
	}
	out := &Tumours{}
	take := func(ids []int) ([][]float64, []float64) {
		var X [][]float64
		var y []float64
		for _, i := range ids {
			z := make([]float64, p)
			for j, v := range m.X[i] {
				z[j] = (v - mean[j]) / sd[j]
			}
			X = append(X, z)
			if strings.TrimSpace(m.Label[i]) == "M" {
				y = append(y, 1)
			} else {
				y = append(y, -1)
			}
		}
		return X, y
	}
	out.Test, out.YTest = take(te)
	out.Train, out.YTrain = take(tr)
	return out, nil
}
