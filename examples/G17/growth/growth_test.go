package growth

import (
	"math"
	"math/rand"
	"slices"
	"strings"
	"testing"
)

func check(t *testing.T, name string, got, want []int) {
	t.Helper()
	if !slices.Equal(got, want) {
		t.Errorf("%s: got %v, want %v", name, got, want)
	}
}

// TestTables has the table of Section 3.1.
func TestTables(t *testing.T) {
	z2 := Balls(Spheres(Vec{}, Two, Add, 20))
	z3 := Spheres(Vec{}, Three, Add, 20)
	bs := Balls(Spheres(Affine{}, Maps, BS, 9))
	lamp := Balls(Spheres(Lamp{}, Lamps, Lamplighter, 9))
	h := Balls(Spheres(Vec{}, Two, Heisenberg, 9))
	names := map[[3]int]int{}
	var grig []int
	for _, l := range Elements(9, names) {
		grig = append(grig, len(l))
	}
	check(t, "Grigorchuk spheres", grig, []int{1, 4, 6, 12, 17, 28, 40, 68, 95, 156})
	check(t, "BS", bs[:7], []int{1, 5, 17, 43, 93, 191, 375})
	check(t, "L", lamp[:7], []int{1, 4, 10, 22, 44, 84, 155})
	check(t, "H", h[:7], []int{1, 5, 17, 53, 135, 299, 593})
	for n := 0; n <= 20; n++ {
		if z2[n] != 2*n*n+2*n+1 {
			t.Error("Z^2", n, z2[n])
		}
		if n > 0 && z3[n] != 4*n*n+2 || Balls(z3)[n] != (2*n+1)*(2*n*n+2*n+3)/3 {
			t.Error("Z^3", n, z3[n])
		}
	}
	t.Log("Z^2", z2[:10])
	t.Log("H", h)
	t.Log("BS", bs)
	t.Log("L", lamp)
	t.Log("Grigorchuk", Balls(grig))
}

// TestHeisenberg has ex:grow-heisenberg-numbers: the balls up to n = 24.
func TestHeisenberg(t *testing.T) {
	b := Balls(Spheres(Vec{}, Two, Heisenberg, 24))
	for n := 12; n <= 24; n++ {
		if q := math.Pow(float64(n), 4); float64(b[n]) < q/3 || float64(b[n]) > q/2 {
			t.Error("b(n) is not between n^4/3 and n^4/2", n, b[n])
		}
	}
	for n := 1; n <= 24; n++ {
		if q := math.Pow(float64(n), 4); float64(b[n]) < q/40000 || float64(b[n]) > 8*q {
			t.Error("the bounds of prop:grow-heisenberg", n)
		}
	}
	d := math.Log2(float64(b[24]) / float64(b[12]))
	if math.Abs(d-3.993) > 0.0005 {
		t.Error("degree", d)
	}
	t.Log("b(6), b(12), b(24), degree:", b[6], b[12], b[24], d, "b(24)/24^4", float64(b[24])/math.Pow(24, 4))
}

// TestLamplighter has ex:grow-lamplighter: the rate is the golden ratio.
func TestLamplighter(t *testing.T) {
	s := Spheres(Lamp{}, Lamps, Lamplighter, 16)
	check(t, "spheres", s[:9], []int{1, 3, 6, 12, 22, 40, 71, 123, 212})
	b := Balls(s)
	phi := (1 + math.Sqrt(5)) / 2
	for n := range b {
		if r := math.Pow(float64(b[n]), 1/float64(n)); n > 0 && r < phi {
			t.Error("root below the rate", n, r)
		}
	}
	t.Log("b(16)", b[16], "root", math.Pow(float64(b[16]), 1.0/16), "quotient", float64(b[16])/float64(b[15]), "phi", phi)
}

// TestCat has ex:grow-cat: the 2^n sums of the vectors M^i v are different.
func TestCat(t *testing.T) {
	const n = 12
	v := [2]int{1, 0}
	sums := map[[2]int]bool{{0, 0}: true}
	for i := 1; i <= n; i++ {
		v = [2]int{2*v[0] + v[1], v[0] + v[1]}
		next := map[[2]int]bool{}
		for u := range sums {
			next[u] = true
			next[[2]int{u[0] + v[0], u[1] + v[1]}] = true
		}
		sums = next
		if len(sums) != 1<<i {
			t.Error("sums", i, len(sums))
		}
	}
}

// TestGrigorchuk has the orders and the lemmas of Section 3.9.
func TestGrigorchuk(t *testing.T) {
	names := map[[3]int]int{}
	for w, want := range map[string]int{"ad": 4, "ac": 8, "ab": 16, "abac": 8, "abad": 16, "acad": 16, "bcd": 1, "adadadad": 1} {
		if got := Order(w, 64, names); got != want {
			t.Errorf("order of %s: %d, want %d", w, got, want)
		}
		if IsOne(w) != (want == 1) || !IsOne(strings.Repeat(w, want)) || want > 1 && IsOne(strings.Repeat(w, want/2)) {
			t.Error("IsOne", w)
		}
	}
	list := Elements(12, names)
	length := map[int]int{}
	var sizes []int
	for k, l := range list {
		sizes = append(sizes, len(l))
		for _, w := range l {
			length[Name(w, names)] = k
		}
	}
	t.Log("spheres", sizes)
	t.Log("balls", Balls(sizes))
	// lem:grow-contraction for the elements of length at most 12.
	slack, count := -100.0, 0
	for k, l := range list {
		for _, w := range l {
			parts, ok := []string{w}, true
			for level := 0; level < 3 && ok; level++ {
				var next []string
				for _, v := range parts {
					odd, v0, v1 := Split(v)
					ok = ok && odd == 0
					next = append(next, v0, v1)
				}
				parts = next
			}
			if !ok {
				continue
			}
			sum := 0
			for _, v := range parts {
				sum += length[Name(v, names)]
			}
			count++
			slack = max(slack, float64(sum)-0.75*float64(k))
			if 4*sum > 3*k+27 {
				t.Error("contraction", w, sum)
			}
		}
	}
	t.Log("elements that fix level 3:", count, "largest value of sum - 3/4 length:", slack)
	// The words of the lower bound: v has the second part w, and its first part is in the group of a and d.
	for _, l := range list[:8] {
		for _, w := range l {
			v := Lift(w)
			odd, _, v1 := Split(v)
			if odd != 0 || Name(v1, names) != Name(w, names) || len(Reduce(v)) > 2*len(w)+1 {
				t.Error("lift", w, v)
			}
		}
	}
}

// Lift replaces a, b, c, d by aca, d, b, c, as in exr:grow-square-root.
func Lift(w string) string {
	v := ""
	for _, u := range w {
		v += map[rune]string{'a': "aca", 'b': "d", 'c': "b", 'd': "c"}[u]
	}
	return v
}

// TestPoincare tests lem:grow-poincare and lem:grow-reverse-poincare on the Heisenberg group.
func TestPoincare(t *testing.T) {
	b := Balls(Spheres(Vec{}, Two, Heisenberg, 9))
	elements, inner, next := Ball(Vec{}, Two, Heisenberg, 9)
	random := rand.New(rand.NewSource(17))
	sum := func(f []float64, n int, m float64) float64 {
		s := 0.0
		for _, v := range f[:b[n]] {
			s += (v - m) * (v - m)
		}
		return s
	}
	worst := 0.0
	for try := 0; try < 8; try++ {
		f := make([]float64, len(elements))
		for x, g := range elements {
			f[x] = random.NormFloat64()
			switch try {
			case 0:
				f[x] = float64(g[0])
			case 1:
				f[x] = float64(g[2])
			case 2:
				f[x] = float64(g[0] * g[1])
			}
		}
		Extend(next, inner, f, 1e-8)
		for x := 0; x < inner; x++ {
			if s := f[next[x][0]] + f[next[x][1]] + f[next[x][2]] + f[next[x][3]] - 4*f[x]; math.Abs(s) > 1e-6 {
				t.Fatal("not harmonic", try, x, s)
			}
			if try == 1 && math.Abs(f[x]-float64(elements[x][2])) > 1e-6 {
				t.Fatal("r is harmonic, so it is its own extension")
			}
		}
		for R := 1; 2*R+1 <= 9; R++ {
			left, right := Slope2(next, b[R], f), 4/float64(R*R)*sum(f, 2*R+1, 0)
			worst = max(worst, left/right)
			if left > right {
				t.Error("reverse Poincare", try, R, left, right)
			}
		}
		for R := 1; 2*R <= 8; R++ {
			mean := 0.0
			for _, v := range f[:b[R]] {
				mean += v / float64(b[R])
			}
			left := sum(f, R, mean)
			right := 2 * float64(R*R*b[2*R]) / float64(b[R]) * Slope2(next, b[2*R], f)
			if left > right {
				t.Error("Poincare", try, R, left, right)
			}
		}
	}
	t.Log("largest quotient of the two sides of lem:grow-reverse-poincare:", worst)
}

// TestDimension has the numbers of exr:grow-harmonic-dimension.
func TestDimension(t *testing.T) {
	for _, group := range []struct {
		name string
		mul  func(g, s Vec) Vec
		m    int
	}{{"Z^2", Add, 13}, {"H", Heisenberg, 17}} {
		for _, n := range []int{3, 5, 9} {
			_, inner, next := Ball(Vec{}, Two, group.mul, n)
			d := Eigenvalues(Profile(next, inner, group.m))
			t.Logf("%s n = %d, ball %d: %.4f", group.name, n, len(next), d[:7])
		}
	}
}
