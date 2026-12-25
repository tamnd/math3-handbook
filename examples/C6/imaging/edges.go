package imaging

import "math"

// Gradient returns the central differences along the rows and the columns.
func Gradient(f Image) (dx, dy Image) {
	m, n := len(f), len(f[0])
	dx = New(m, n, func(i, j int) float64 { return (f.At(i, j+1) - f.At(i, j-1)) / 2 })
	dy = New(m, n, func(i, j int) float64 { return (f.At(i+1, j) - f.At(i-1, j)) / 2 })
	return dx, dy
}

// Sobel returns the differences along the rows and the columns with the masks
// of Sobel, divided by 8.
func Sobel(f Image) (dx, dy Image) {
	mean, diff := []float64{0.25, 0.5, 0.25}, []float64{0.5, 0, -0.5}
	return Separable(f, mean, diff), Separable(f, diff, mean)
}

// Canny returns the edge pixels of f: it smooths with width s, keeps the
// pixels where the gradient is largest across the edge, and accepts chains
// that rise above high and stay above low.
func Canny(f Image, s, low, high float64) [][]bool {
	m, n := len(f), len(f[0])
	edge, weak := make([][]bool, m), make([][]bool, m)
	for i := range edge {
		edge[i], weak[i] = make([]bool, n), make([]bool, n)
	}
	inside := func(i, j int) bool { return 0 <= i && i < m && 0 <= j && j < n }
	// region canny
	dx, dy := Gradient(Smooth(f, s))
	size := New(m, n, func(i, j int) float64 { return math.Hypot(dx[i][j], dy[i][j]) })
	for i := range weak {
		for j := range weak[i] {
			// the step (a, b) to the neighbor nearest to the direction of the gradient
			t := math.Round(math.Atan2(dy[i][j], dx[i][j])*4/math.Pi) * math.Pi / 4
			a, b := int(math.Round(math.Sin(t))), int(math.Round(math.Cos(t)))
			z := size[i][j]
			weak[i][j] = z >= low && z > size.At(i+a, j+b) && z >= size.At(i-a, j-b)
		}
	}
	var follow func(i, j int)
	follow = func(i, j int) {
		if !inside(i, j) || edge[i][j] || !weak[i][j] {
			return
		}
		edge[i][j] = true
		for k := 0; k < 9; k++ {
			follow(i+k/3-1, j+k%3-1)
		}
	}
	for i := range weak {
		for j := range weak[i] {
			if size[i][j] >= high {
				follow(i, j)
			}
		}
	}
	// endregion
	return edge
}
