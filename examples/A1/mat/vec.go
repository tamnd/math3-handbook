// Package mat holds the vectors and matrices of A1 Linear Algebra.
//
// A1, Chapter 1: Vectors. This file has the operations on vectors of Section 1.2 to 1.6.
package mat

import (
	"errors"
	"math"
)

// Vec is a vector with len(v) real entries.
type Vec []float64

// ErrSize reports two vectors with different numbers of entries.
var ErrSize = errors.New("mat: the vectors have different numbers of entries")

// region dot

// Dot returns the dot product u1*v1 + ... + un*vn.
func Dot(u, v Vec) (float64, error) {
	if len(u) != len(v) {
		return 0, ErrSize
	}
	s := 0.0
	for i := range u {
		s += u[i] * v[i]
	}
	return s, nil
}

// endregion

// Add returns u + v.
func Add(u, v Vec) (Vec, error) {
	if len(u) != len(v) {
		return nil, ErrSize
	}
	w := make(Vec, len(u))
	for i := range u {
		w[i] = u[i] + v[i]
	}
	return w, nil
}

// Scale returns c times v.
func Scale(c float64, v Vec) Vec {
	w := make(Vec, len(v))
	for i := range v {
		w[i] = c * v[i]
	}
	return w
}

// Length returns the length sqrt(v . v).
func Length(v Vec) float64 {
	s, _ := Dot(v, v)
	return math.Sqrt(s)
}

// Angle returns the angle between u and v in radians. Neither vector may be zero.
func Angle(u, v Vec) (float64, error) {
	d, err := Dot(u, v)
	if err != nil {
		return 0, err
	}
	lu, lv := Length(u), Length(v)
	if lu == 0 || lv == 0 {
		return 0, errors.New("mat: the zero vector has no angle")
	}
	c := d / (lu * lv)
	// Rounding can push the quotient just past 1 or -1; Cauchy-Schwarz says it lies between them.
	return math.Acos(math.Max(-1, math.Min(1, c))), nil
}

// Cross returns the cross product of two vectors of R^3.
func Cross(u, v Vec) (Vec, error) {
	if len(u) != 3 || len(v) != 3 {
		return nil, errors.New("mat: the cross product needs two vectors with 3 entries")
	}
	return Vec{
		u[1]*v[2] - u[2]*v[1],
		u[2]*v[0] - u[0]*v[2],
		u[0]*v[1] - u[1]*v[0],
	}, nil
}
