package lsq

import (
	"errors"

	"github.com/tamnd/math3-handbook/examples/A1/qr"
)

// ErrTooFewPoints reports a fit of degree d to at most d points.
var ErrTooFewPoints = errors.New("lsq: a fit of degree d needs more than d points")

// PolyFit returns the coefficients c_0, ..., c_d of the polynomial
// c_0 + c_1 t + ... + c_d t^d of degree at most d that is nearest to the data
// (t_i, y_i) in least squares. It solves the problem by QR.
func PolyFit(t, y []float64, d int) ([]float64, error) {
	// region polyfit
	if len(t) <= d {
		return nil, ErrTooFewPoints
	}
	a := qr.Zero(len(t), d+1)
	for i, ti := range t {
		p := 1.0
		for j := 0; j <= d; j++ {
			a[i][j] = p // the entry t_i^j of the matrix
			p *= ti
		}
	}
	return QR(a, y)
	// endregion
}

// Line returns the intercept c and the slope d of the regression line
// y = c + d t, by the formulas with the means of t and y.
func Line(t, y []float64) (c, d float64) {
	n := float64(len(t))
	tm, ym := 0.0, 0.0
	for i := range t {
		tm += t[i] / n
		ym += y[i] / n
	}
	sty, stt := 0.0, 0.0
	for i := range t {
		sty += (t[i] - tm) * (y[i] - ym)
		stt += (t[i] - tm) * (t[i] - tm)
	}
	d = sty / stt
	return ym - d*tm, d
}
