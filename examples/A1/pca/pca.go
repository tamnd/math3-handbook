// Package pca computes the principal components of a data matrix through the
// singular value decomposition of the centred data. It holds the listings of
// A1 Linear Algebra, Chapter 14 (Data and principal components), Sections
// 14.1, 14.2, 14.4 and 14.6.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package pca

import (
	"encoding/csv"
	"fmt"
	"io"
	"math"
	"strconv"

	"github.com/tamnd/math3-handbook/examples/A1/svd"
)

// Matrix is a dense matrix stored by rows: one row for each sample, one
// column for each feature.
type Matrix = svd.Matrix

// Centre returns the mean of each column of x and the centred data: x with
// the mean of its column taken from each entry.
func Centre(x Matrix) (mean []float64, xc Matrix) {
	// region centre
	n, d := len(x), len(x[0])
	mean = make([]float64, d)
	for _, row := range x {
		for j, v := range row {
			mean[j] += v
		}
	}
	for j := range mean {
		mean[j] /= float64(n)
	}
	xc = make(Matrix, n)
	for i, row := range x {
		xc[i] = make([]float64, d)
		for j, v := range row {
			xc[i][j] = v - mean[j]
		}
	}
	return mean, xc
	// endregion
}

// Covariance returns the sample covariance matrix xc^T xc / (n - 1) of the
// centred data xc.
func Covariance(xc Matrix) Matrix {
	// region covariance
	n, d := len(xc), len(xc[0])
	s := make(Matrix, d)
	for j := range s {
		s[j] = make([]float64, d)
		for k := range s[j] {
			for i := 0; i < n; i++ {
				s[j][k] += xc[i][j] * xc[i][k]
			}
			s[j][k] /= float64(n - 1)
		}
	}
	return s
	// endregion
}

// Standardize divides each column of the centred data xc by its sample
// standard deviation, so that each column has variance 1.
func Standardize(xc Matrix) Matrix {
	s := Covariance(xc)
	z := make(Matrix, len(xc))
	for i, row := range xc {
		z[i] = make([]float64, len(row))
		for j, v := range row {
			z[i][j] = v / math.Sqrt(s[j][j])
		}
	}
	return z
}

// Result holds the principal components of a data matrix.
type Result struct {
	Mean       []float64 // the mean of each column
	Directions Matrix    // column k is the principal direction w_k
	Variances  []float64 // the variance of the data along w_k, largest first
	Scores     Matrix    // entry (i, k) is the score of sample i on w_k
}

// PCA returns the principal components of the data x. The sign of each
// direction is chosen so that its entry of largest size is positive.
func PCA(x Matrix) Result {
	// region svd
	mean, xc := Centre(x)
	u, sigma, w, _ := svd.SVD(xc) // xc = U Σ W^T
	n := float64(len(x))
	variances := make([]float64, len(sigma))
	for k, s := range sigma {
		variances[k] = s * s / (n - 1)
	}
	// endregion
	fixSigns(u, w)
	// region scores
	scores := make(Matrix, len(u))
	for i := range u {
		scores[i] = make([]float64, len(sigma))
		for k, s := range sigma {
			scores[i][k] = u[i][k] * s // the row i of U Σ
		}
	}
	// endregion
	return Result{Mean: mean, Directions: w, Variances: variances, Scores: scores}
}

// fixSigns changes the signs of column k of u and of w together, so that the
// entry of largest size in column k of w is positive. The product U Σ W^T does
// not change.
func fixSigns(u, w Matrix) {
	for k := range w[0] {
		big := 0
		for j := range w {
			if math.Abs(w[j][k]) > math.Abs(w[big][k]) {
				big = j
			}
		}
		if w[big][k] >= 0 {
			continue
		}
		for _, m := range []Matrix{u, w} {
			for i := range m {
				m[i][k] = -m[i][k]
			}
		}
	}
}

// ReadCSV reads a table with a header line, some columns of numbers and a
// last column of labels, such as testdata/iris.csv. It returns the header,
// the numbers as a matrix and the labels.
func ReadCSV(r io.Reader) (header []string, x Matrix, labels []string, err error) {
	rows, err := csv.NewReader(r).ReadAll()
	if err != nil {
		return nil, nil, nil, err
	}
	if len(rows) < 2 {
		return nil, nil, nil, fmt.Errorf("pca: no data")
	}
	header = rows[0]
	d := len(header) - 1
	for _, row := range rows[1:] {
		v := make([]float64, d)
		for j := range v {
			if v[j], err = strconv.ParseFloat(row[j], 64); err != nil {
				return nil, nil, nil, err
			}
		}
		x = append(x, v)
		labels = append(labels, row[d])
	}
	return header, x, labels, nil
}
