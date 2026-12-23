package hardy

import "math"

// Piece is a function on the cells Lo, ..., Lo+len(Values)-1 of a table of n
// cells of [0, 1). It is Coef times an atom on this dyadic interval.
type Piece struct {
	Lo     int
	Values []float64
	Coef   float64
}

// means returns the means of f over the dyadic intervals. The entry [s][i]
// is the mean over the i-th block of 2^s cells. Rounding errors are set to 0.
func means(f []float64) [][]float64 {
	size := 0.0
	for _, v := range f {
		size = math.Max(size, math.Abs(v))
	}
	all := [][]float64{append([]float64(nil), f...)}
	for len(all[len(all)-1]) > 1 {
		last := all[len(all)-1]
		next := make([]float64, len(last)/2)
		for i := range next {
			next[i] = (last[2*i] + last[2*i+1]) / 2
			if math.Abs(next[i]) < 1e-13*size {
				next[i] = 0
			}
		}
		all = append(all, next)
	}
	return all
}

// good replaces f by its mean on the maximal dyadic intervals for which the
// mean over the interval or over one half has a modulus above height. It
// returns the new table and the intervals as pairs (first cell, cells).
func good(f []float64, mean [][]float64, height float64) ([]float64, [][2]int) {
	g := append([]float64(nil), f...)
	var chosen [][2]int
	var visit func(s, i int)
	visit = func(s, i int) {
		large := math.Abs(mean[s][i]) > height
		if s > 0 {
			large = large || math.Abs(mean[s-1][2*i]) > height || math.Abs(mean[s-1][2*i+1]) > height
		}
		if large {
			lo, cells := i<<s, 1<<s
			for c := lo; c < lo+cells; c++ {
				g[c] = mean[s][i]
			}
			chosen = append(chosen, [2]int{lo, cells})
		} else if s > 0 {
			visit(s-1, 2*i)
			visit(s-1, 2*i+1)
		}
	}
	visit(len(mean)-1, 0)
	return g, chosen
}

// Atoms cuts a table f with 2^m cells and the mean 0 into multiples of atoms
// on dyadic intervals.
func Atoms(f []float64) []Piece {
	n := len(f)
	mean := means(f)
	height := 0.0
	for _, v := range f {
		height = math.Max(height, math.Abs(v))
	}
	if height == 0 {
		return nil
	}
	height = math.Exp2(math.Ceil(math.Log2(height)))
	var pieces []Piece
	// region atoms
	upper := f
	for zero := false; !zero; {
		height /= 2
		lower, chosen := good(f, mean, height)
		for _, r := range chosen {
			lo, cells := r[0], r[1]
			piece := Piece{Lo: lo, Values: make([]float64, cells)}
			for c := range piece.Values {
				piece.Values[c] = upper[lo+c] - lower[lo+c]
				size := math.Abs(piece.Values[c]) * float64(cells) / float64(n)
				piece.Coef = math.Max(piece.Coef, size)
			}
			if piece.Coef > 0 {
				pieces = append(pieces, piece)
			}
		}
		zero = true
		for _, v := range lower {
			zero = zero && v == 0
		}
		upper = lower
	}
	return pieces
	// endregion
}

// Total returns the sum of the coefficients.
func Total(pieces []Piece) float64 {
	sum := 0.0
	for _, p := range pieces {
		sum += p.Coef
	}
	return sum
}

// Maximal returns the integral over [0, 1) of the dyadic maximal function
// with the modulus outside the mean.
func Maximal(f []float64) float64 {
	mean := means(f)
	sum := 0.0
	for c := range f {
		best := 0.0
		for s := range mean {
			best = math.Max(best, math.Abs(mean[s][c>>s]))
		}
		sum += best
	}
	return sum / float64(len(f))
}

// Square returns the norm in L^1(0, 1) of the dyadic square function of f.
func Square(f []float64) float64 {
	mean := means(f)
	sum := 0.0
	for c := range f {
		squares := 0.0
		for s := 0; s+1 < len(mean); s++ {
			d := mean[s][c>>s] - mean[s+1][c>>(s+1)]
			squares += d * d
		}
		sum += math.Sqrt(squares)
	}
	return sum / float64(len(f))
}
