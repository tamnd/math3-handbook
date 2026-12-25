package imaging

import "math"

// Table is the table of steps for gray values in the examples of the standard.
var Table = Image{
	{16, 11, 10, 16, 24, 40, 51, 61},
	{12, 12, 14, 19, 26, 58, 60, 55},
	{14, 13, 16, 24, 40, 57, 69, 56},
	{14, 17, 22, 29, 51, 87, 80, 62},
	{18, 22, 37, 56, 68, 109, 103, 77},
	{24, 35, 55, 64, 81, 104, 113, 92},
	{49, 64, 78, 87, 103, 121, 120, 101},
	{72, 92, 95, 98, 112, 100, 103, 99},
}

// Cosines returns the matrix whose row k is the vector c_k of the transform of
// type II in dimension n.
func Cosines(n int) Image {
	return New(n, n, func(k, j int) float64 {
		a := math.Sqrt(2 / float64(n))
		if k == 0 {
			a = math.Sqrt(1 / float64(n))
		}
		return a * math.Cos(math.Pi*float64(k)*(float64(j)+0.5)/float64(n))
	})
}

// Mul returns the product of two matrices.
func Mul(a, b Image) Image {
	return New(len(a), len(b[0]), func(i, j int) float64 {
		s := 0.0
		for k := range b {
			s += a[i][k] * b[k][j]
		}
		return s
	})
}

// T returns the transpose of a.
func T(a Image) Image {
	return New(len(a[0]), len(a), func(i, j int) float64 { return a[j][i] })
}

// Block returns the rounded coefficients q of the 8 by 8 block f with gray
// values from 0 to 255, and the block that a reader rebuilds from them. The
// steps are scale times Table.
func Block(f Image, scale float64) (q, g Image) {
	// region jpeg
	c := Cosines(8)
	step := func(k, l int) float64 { return math.Max(1, math.Round(scale*Table[k][l])) }
	y := Mul(Mul(c, New(8, 8, func(i, j int) float64 { return f[i][j] - 128 })), T(c))
	q = New(8, 8, func(k, l int) float64 { return math.Round(y[k][l] / step(k, l)) })
	z := New(8, 8, func(k, l int) float64 { return q[k][l] * step(k, l) })
	g = Mul(Mul(T(c), z), c)
	g = New(8, 8, func(i, j int) float64 { return math.Max(0, math.Min(255, math.Round(g[i][j]+128))) })
	// endregion
	return q, g
}

// JPEG applies Block to all blocks of f and counts the coefficients that are
// not 0. The numbers of rows and columns of f are multiples of 8.
func JPEG(f Image, scale float64) (g Image, count int) {
	g = New(len(f), len(f[0]), nil)
	for i := 0; i < len(f); i += 8 {
		for j := 0; j < len(f[0]); j += 8 {
			q, b := Block(New(8, 8, func(k, l int) float64 { return f[i+k][j+l] }), scale)
			for k := range b {
				copy(g[i+k][j:], b[k])
				for _, v := range q[k] {
					if v != 0 {
						count++
					}
				}
			}
		}
	}
	return g, count
}

// Scene is the test picture with n rows and columns and gray values from 0 to
// 255: a ramp, a disc, a bar and a fine grating.
func Scene(n int) Image {
	return New(n, n, func(i, j int) float64 {
		x, y := (float64(j)+0.5)/float64(n), (float64(i)+0.5)/float64(n)
		v := 60 + 100*x
		if math.Hypot(x-0.32, y-0.36) <= 0.2 {
			v = 220 - 60*y
		}
		if x >= 0.68 && x <= 0.76 && y >= 0.1 && y <= 0.6 {
			v = 30
		}
		if y >= 0.72 && y <= 0.92 && x >= 0.1 && x <= 0.9 {
			v = 128 + 90*math.Sin(2*math.Pi*(4*x+14*x*x))
		}
		return math.Round(v)
	})
}
