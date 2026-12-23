package index

import (
	"errors"
	"fmt"
	"math"
	"math/big"
	"math/rand"
	"testing"
)

func box(x0, y0, x1, y1 int64) Box {
	r := func(x int64) *big.Rat { return big.NewRat(x, 4) }
	return Box{r(4 * x0), r(4 * y0), r(4 * x1), r(4 * y1)}
}

// quarter is the square of the side 1/2 with the centre (x, y).
func quarter(x, y int64) Box {
	return Box{big.NewRat(4*x-1, 4), big.NewRat(4*y-1, 4), big.NewRat(4*x+1, 4), big.NewRat(4*y+1, 4)}
}

// power returns the real and the imaginary part of z^k, and of the power of
// the conjugate for k < 0.
func power(k int) (p, q Poly) {
	c := int64(1)
	if k < 0 {
		k, c = -k, -1
	}
	p, q = Poly{}, Poly{}
	for j := 0; j <= k; j++ {
		b := new(big.Int).Binomial(int64(k), int64(j)).Int64()
		if j%4 >= 2 {
			b = -b
		}
		if j%2 == 0 {
			p[[2]int{k - j, j}] = b
		} else {
			q[[2]int{k - j, j}] = c * b
		}
	}
	return p, q
}

func TestPowers(t *testing.T) {
	for k := -5; k <= 5; k++ {
		p, q := power(k)
		if k == 0 {
			p, q = Poly{{0, 0}: 1}, Poly{{0, 0}: 0}
		}
		if got, err := Winding(p, q, box(-1, -2, 3, 1)); err != nil || got != k {
			t.Errorf("k = %d: got %d, %v", k, got, err)
		}
	}
	if got, err := Winding(Poly{{2, 0}: 1}, Poly{{0, 1}: 1}, box(-1, -1, 1, 1)); err != nil || got != 0 {
		t.Errorf("(x^2, y): got %d, %v", got, err)
	}
	if _, err := Winding(Poly{{1, 0}: 1}, Poly{{0, 1}: 1}, box(0, 0, 1, 1)); !errors.Is(err, ErrZero) {
		t.Errorf("zero in a corner: got %v", err)
	}
}

func TestExerciseFields(t *testing.T) {
	for _, c := range []struct {
		name string
		p, q Poly
		want int
	}{
		{"(x^2 - y^2, 2xy)", Poly{{2, 0}: 1, {0, 2}: -1}, Poly{{1, 1}: 2}, 2},
		{"grad xy", Poly{{0, 1}: 1}, Poly{{1, 0}: 1}, -1},
		{"grad x^3 - 3xy^2", Poly{{2, 0}: 3, {0, 2}: -3}, Poly{{1, 1}: -6}, -2},
		{"(x^2 - y^2, xy) minus sign", Poly{{2, 0}: 1, {0, 2}: -1}, Poly{{1, 1}: -1}, -2},
	} {
		if got, err := Winding(c.p, c.q, box(-1, -1, 1, 1)); err != nil || got != c.want {
			t.Errorf("%s: got %d, %v", c.name, got, err)
		}
	}
}

// ExampleWinding counts the nine zeros of (x^3 - x, y^3 - y).
func ExampleWinding() {
	p := Poly{{3, 0}: 1, {1, 0}: -1}
	q := Poly{{0, 3}: 1, {0, 1}: -1}
	sum := 0
	for y := int64(1); y >= -1; y-- {
		for x := int64(-1); x <= 1; x++ {
			k, _ := Winding(p, q, quarter(x, y))
			fmt.Printf("%3d", k)
			sum += k
		}
		fmt.Println()
	}
	big, _ := Winding(p, q, box(-2, -2, 2, 2))
	fmt.Println("sum", sum, "large square", big)
	// Output:
	//   1 -1  1
	//  -1  1 -1
	//   1 -1  1
	// sum 1 large square 1
}

// torus returns one of the two curves of the right-handed torus link (2, 2n).
// The point goes from the outside to the bottom of the torus, so that its
// rounds and its way along the torus form a right-handed screw.
func torus(n int, phase float64) Polygon {
	var out Polygon
	m := 40 * max(n, 1)
	for i := 0; i < m; i++ {
		s := 2 * math.Pi * float64(i) / float64(m)
		r := 3 + math.Cos(float64(n)*s+phase)
		out = append(out, round([3]float64{r * math.Cos(s), r * math.Sin(s), -math.Sin(float64(n)*s + phase)}))
	}
	return out
}

func round(x [3]float64) Vec {
	var v Vec
	for i := range x {
		v[i] = int64(math.Round(x[i] * 10000))
	}
	return v
}

func reverse(p Polygon) Polygon {
	out := make(Polygon, len(p))
	for i, x := range p {
		out[len(p)-1-i] = x
	}
	return out
}

func TestTorusLinks(t *testing.T) {
	for n := 1; n <= 10; n++ {
		k, l := torus(n, 0), torus(n, math.Pi)
		a, err1 := Linking(k, l)
		b, err2 := Linking(l, k)
		c, err3 := Linking(reverse(k), l)
		if err1 != nil || err2 != nil || err3 != nil || a != n || b != n || c != -n {
			t.Errorf("n = %d: %d %d %d %v %v %v", n, a, b, c, err1, err2, err3)
		}
	}
}

var (
	hopfK = Polygon{{1, -1, 0}, {1, 1, 0}, {-1, 1, 0}, {-1, -1, 0}}
	hopfL = Polygon{{0, 0, -1}, {0, 0, 1}, {3, 0, 1}, {3, 0, -1}}

	whiteheadK = Polygon{{4, -4, 0}, {4, 4, 0}, {-4, 4, 0}, {-4, -4, 0}}
	whiteheadL = Polygon{{0, 0, 2}, {4, 2, -2}, {8, 2, -2}, {8, -2, 2}, {4, -2, 2},
		{0, 0, -2}, {-4, 2, 2}, {-8, 2, 2}, {-8, -2, -2}, {-4, -2, -2}}
)

func ExampleLinking() {
	fmt.Println(Linking(hopfK, hopfL))
	fmt.Println(Linking(hopfK, reverse(hopfL)))
	fmt.Println(Linking(whiteheadK, whiteheadL))
	// Output:
	// 1 <nil>
	// -1 <nil>
	// 0 <nil>
}

func TestWhiteheadSigns(t *testing.T) {
	var kOver, lOver []int
	for i, a := range whiteheadK {
		b := whiteheadK[(i+1)%4]
		for j, c := range whiteheadL {
			d := whiteheadL[(j+1)%len(whiteheadL)]
			if s := crossing(a, b, c, d); s != 0 {
				kOver = append(kOver, s)
			}
			if s := crossing(c, d, a, b); s != 0 {
				lOver = append(lOver, s)
			}
		}
	}
	if len(kOver) != 2 || len(lOver) != 2 || kOver[0]+kOver[1] != 0 || lOver[0]+lOver[1] != 0 {
		t.Errorf("signs %v %v", kOver, lOver)
	}
}

func TestErrors(t *testing.T) {
	if _, err := Linking(hopfK, Polygon{{1, 0, -1}, {1, 0, 1}, {3, 0, 1}}); !errors.Is(err, ErrMeet) {
		t.Errorf("crossing sides: %v", err)
	}
	if _, err := Linking(hopfK, Polygon{{1, 0, 0}, {1, 5, 0}, {3, 0, 1}}); !errors.Is(err, ErrMeet) {
		t.Errorf("sides on one line: %v", err)
	}
	if n, err := Linking(hopfK, Polygon{{1, 2, 0}, {1, 5, 0}, {3, 0, 1}}); err != nil || n != 0 {
		t.Errorf("disjoint sides on one line: %d %v", n, err)
	}
	if _, err := Linking(hopfK, Polygon{{Limit + 1, 0, 0}, {0, 0, 5}, {0, 1, 5}}); !errors.Is(err, ErrSize) {
		t.Errorf("size: %v", err)
	}
	if _, err := Linking(hopfK, Polygon{{0, 0, 5}, {0, 0, 5}, {0, 1, 5}}); !errors.Is(err, ErrSide) {
		t.Errorf("side: %v", err)
	}
}

func hopfCurves() (k, l Curve) {
	k = func(s float64) (x, dx [3]float64) {
		return [3]float64{math.Cos(s), math.Sin(s), 0}, [3]float64{-math.Sin(s), math.Cos(s), 0}
	}
	l = func(t float64) (x, dx [3]float64) {
		return [3]float64{1 + math.Cos(t), 0, math.Sin(t)}, [3]float64{-math.Sin(t), 0, math.Cos(t)}
	}
	return k, l
}

func ExampleGauss() {
	k, l := hopfCurves()
	for _, n := range []int{8, 16, 32, 64} {
		fmt.Printf("%d %.12f\n", n, Gauss(k, l, n))
	}
	// Output:
	// 8 -1.016089793938
	// 16 -1.000061891856
	// 32 -1.000000000938
	// 64 -1.000000000000
}

// region random
// fourier returns a random closed curve with the frequencies 1, 2 and 3.
func fourier(rng *rand.Rand) Curve {
	var a, b [4][3]float64
	for f := 1; f <= 3; f++ {
		for i := range a[f] {
			a[f][i] = rng.NormFloat64() / float64(f)
			b[f][i] = rng.NormFloat64() / float64(f)
		}
	}
	return func(t float64) (x, dx [3]float64) {
		for f := 1; f <= 3; f++ {
			w := float64(f)
			s, c := math.Sincos(w * t)
			for i := range x {
				x[i] += a[f][i]*c + b[f][i]*s
				dx[i] += w * (b[f][i]*c - a[f][i]*s)
			}
		}
		return x, dx
	}
}

// inscribe returns the polygon through n points of the curve, with the unit
// 1/10000.
func inscribe(c Curve, n int) Polygon {
	out := make(Polygon, n)
	for i := range out {
		x, _ := c(2 * math.Pi * float64(i) / float64(n))
		out[i] = round(x)
	}
	return out
}

// endregion

func distance(k, l Curve, n int) float64 {
	d := math.Inf(1)
	for i := 0; i < n; i++ {
		x, _ := k(2 * math.Pi * float64(i) / float64(n))
		for j := 0; j < n; j++ {
			y, _ := l(2 * math.Pi * float64(j) / float64(n))
			d = min(d, math.Hypot(math.Hypot(x[0]-y[0], x[1]-y[1]), x[2]-y[2]))
		}
	}
	return d
}

func TestRandomCurves(t *testing.T) {
	rng := rand.New(rand.NewSource(1833))
	count := map[int]int{}
	worst := 0.0
	for pairs := 0; pairs < 50; {
		k, l := fourier(rng), fourier(rng)
		if distance(k, l, 200) < 0.15 {
			continue
		}
		pairs++
		n, err := Linking(inscribe(k, 200), inscribe(l, 200))
		if err != nil {
			t.Fatal(err)
		}
		e := math.Abs(Gauss(k, l, 400) - float64(n))
		worst = max(worst, e)
		if e > 1e-6 {
			t.Errorf("pair %d: error %g for %d", pairs, e, n)
		}
		count[n]++
	}
	t.Logf("linking numbers %v, largest error %.2g", count, worst)
}

func det(m [][]float64) float64 {
	n := len(m)
	a := make([][]float64, n)
	for i := range a {
		a[i] = append([]float64{}, m[i]...)
	}
	d := 1.0
	for c := 0; c < n; c++ {
		p := c
		for r := c; r < n; r++ {
			if math.Abs(a[r][c]) > math.Abs(a[p][c]) {
				p = r
			}
		}
		if a[p][c] == 0 {
			return 0
		}
		if p != c {
			a[p], a[c] = a[c], a[p]
			d = -d
		}
		d *= a[c][c]
		for r := c + 1; r < n; r++ {
			f := a[r][c] / a[c][c]
			for k := c; k < n; k++ {
				a[r][k] -= f * a[c][k]
			}
		}
	}
	return d
}

// TestSigns checks the determinants of the chapter on random matrices: the
// diagonal and two maps, the graph and the diagonal, and a section of a
// bundle and the zero section.
func TestSigns(t *testing.T) {
	rng := rand.New(rand.NewSource(4))
	random := func(rows, cols int) [][]float64 {
		m := make([][]float64, rows)
		for i := range m {
			for j := 0; j < cols; j++ {
				m[i] = append(m[i], float64(rng.Intn(9)-4))
			}
		}
		return m
	}
	id := func(i, j int) float64 {
		if i == j {
			return 1
		}
		return 0
	}
	near := func(name string, x, y float64) {
		if math.Abs(x-y) > 1e-6*(1+math.Abs(y)) {
			t.Errorf("%s: %g and %g", name, x, y)
		}
	}
	for n := 1; n <= 4; n++ {
		for p := 0; p <= n; p++ {
			q := n - p
			a, b := random(n, p), random(n, q)
			ab := make([][]float64, n)
			block := make([][]float64, 2*n)
			for i := 0; i < n; i++ {
				ab[i] = append(append([]float64{}, a[i]...), b[i]...)
				block[i] = append(append([]float64{}, a[i]...), make([]float64, q)...)
				block[n+i] = append(make([]float64, p), b[i]...)
				for j := 0; j < n; j++ {
					block[i] = append(block[i], id(i, j))
					block[n+i] = append(block[n+i], id(i, j))
				}
			}
			near("two maps", det(block), math.Pow(-1, float64(q))*det(ab))
		}
		m := random(n, n)
		graph, section, diff := make([][]float64, 2*n), make([][]float64, 2*n), make([][]float64, n)
		for i := 0; i < n; i++ {
			for j := 0; j < n; j++ {
				graph[i] = append(graph[i], id(i, j))
				section[i] = append(section[i], m[i][j])
				diff[i] = append(diff[i], id(i, j)-m[i][j])
				graph[n+i] = append(graph[n+i], m[i][j])
				section[n+i] = append(section[n+i], id(i, j))
			}
			for j := 0; j < n; j++ {
				graph[i] = append(graph[i], id(i, j))
				section[i] = append(section[i], 0)
				graph[n+i] = append(graph[n+i], id(i, j))
				section[n+i] = append(section[n+i], id(i, j))
			}
		}
		near("graph", det(graph), det(diff))
		near("section", det(section), det(m))
	}
}
