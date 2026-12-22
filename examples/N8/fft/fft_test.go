package fft

import (
	"math"
	"math/big"
	"math/cmplx"
	"math/rand"
	"os"
	"strings"
	"testing"
	"time"
)

func near(t *testing.T, name string, got, value, tol float64) {
	t.Helper()
	if math.Abs(got-value) > tol {
		t.Errorf("%s = %.15g, want %.15g", name, got, value)
	}
}

func nearC(t *testing.T, name string, got, value complex128, tol float64) {
	t.Helper()
	if cmplx.Abs(got-value) > tol {
		t.Errorf("%s = %.15g, want %.15g", name, got, value)
	}
}

func largest(a, b []complex128) float64 {
	d := 0.0
	for j := range a {
		d = math.Max(d, cmplx.Abs(a[j]-b[j]))
	}
	return d
}

func signal(N int) []complex128 {
	r := rand.New(rand.NewSource(1))
	a := make([]complex128, N)
	for j := range a {
		a[j] = complex(2*r.Float64()-1, 0)
	}
	return a
}

// Section 9.1: the four-point example of A2. The plain sums of (1, 2, 3, 4)
// are 10, -2+2i, -2, -2-2i.
func TestFourPoints(t *testing.T) {
	a := []complex128{1, 2, 3, 4}
	A, count := DFT(a)
	for k, v := range []complex128{10, -2 + 2i, -2, -2 - 2i} {
		nearC(t, "A[k]", A[k], v, 1e-14)
	}
	if count != 16 {
		t.Errorf("%d multiplications for 4 points", count)
	}
	B, count := FFT(a)
	if largest(A, B) > 1e-14 || count != 4 {
		t.Errorf("the fast transform on 4 points gives %v with %d multiplications", B, count)
	}
}

// Section 9.6: (N/2) log2 N multiplications, with 5120 for N = 1024, 192 for
// N = 64 and 12 for N = 8; 5120 against 1048576 is a factor of 204.8.
func TestCount(t *testing.T) {
	n := 0
	for N := 1; N <= 1024; N *= 2 {
		a := signal(N)
		direct, square := DFT(a)
		A, c := FFT(a)
		c2 := InPlace(a)
		if c != N/2*n || c2 != c || square != N*N {
			t.Errorf("N = %d: counts %d, %d, %d", N, c, c2, square)
		}
		if largest(direct, A) > 1e-10 || largest(direct, a) > 1e-10 {
			t.Errorf("N = %d: the transforms differ", N)
		}
		switch N {
		case 8:
			if c != 12 {
				t.Errorf("%d for 8", c)
			}
		case 64:
			if c != 192 {
				t.Errorf("%d for 64", c)
			}
		case 1024:
			if c != 5120 || square != 1048576 {
				t.Errorf("%d and %d for 1024", c, square)
			}
			near(t, "ratio", float64(square)/float64(c), 204.8, 1e-12)
		}
		n++
	}
	// for N = 2^20 the ratio is 2^21/20 = 104857.6
	near(t, "ratio at 2^20", math.Pow(2, 40)/(math.Pow(2, 19)*20), 104857.6, 1e-6)
}

// The transform of (1, 0, ..., 0) is constant.
func TestDelta(t *testing.T) {
	a := make([]complex128, 32)
	a[0] = 1
	InPlace(a)
	for _, v := range a {
		nearC(t, "transform of the point mass", v, 1, 0)
	}
}

func TestInverse(t *testing.T) {
	a := signal(4096)
	b := append([]complex128{}, a...)
	InPlace(b)
	if d := largest(Inverse(b), a); d > 1e-14 {
		t.Errorf("round trip on 4096 points: %g", d)
	}
}

// Section 9.6: N = p q without factors between the transforms.
func TestCoprime(t *testing.T) {
	a := signal(15)
	A, _ := DFT(a)
	if d := largest(Coprime(a, 3, 5), A); d > 1e-13 {
		t.Errorf("15 = 3 * 5: %g", d)
	}
	b := []complex128{1, 2, 3, 4, 5, 6}
	B, _ := DFT(b)
	if d := largest(Coprime(b, 2, 3), B); d > 1e-13 {
		t.Errorf("6 = 2 * 3: %g", d)
	}
	nearC(t, "B[3]", B[3], -3, 1e-13)
	nearC(t, "B[2]", B[2], complex(-3, math.Sqrt(3)), 1e-13)
	nearC(t, "B[1]", B[1], complex(-3, 3*math.Sqrt(3)), 1e-13)
}

// Section 9.5: the Walsh transform of the worked example, and W^2 = 8 I.
func TestWalsh(t *testing.T) {
	f := []float64{1, 0, 1, 0, 0, 1, 1, 0}
	g := append([]float64{}, f...)
	if c := Walsh(g); c != 24 {
		t.Errorf("%d additions and subtractions for 8 values", c)
	}
	for k, v := range []float64{4, 2, 0, -2, 0, 2, 0, 2} {
		near(t, "Walsh transform", g[k], v, 0)
	}
	Walsh(g)
	for k := range f {
		near(t, "double Walsh transform", g[k], 8*f[k], 0)
	}
	h := make([]float64, 1024)
	if c := Walsh(h); c != 10240 {
		t.Errorf("%d operations for 1024 values", c)
	}
}

// Section 9.5: the walk on Z/12Z that stays with probability 1/2, by the
// steps and by the eigenvalues cos^2(pi k/12), and the bound of the section.
func TestWalk(t *testing.T) {
	const N = 12
	for n, d := range map[int]float64{1: 0.75, 5: 0.4740, 25: 0.1100} {
		p := Walk(N, n, 0.5)
		for x := range N {
			s := 0.0
			for k := range N {
				s += math.Pow(math.Cos(math.Pi*float64(k)/N), 2*float64(n)) * math.Cos(2*math.Pi*float64(k*x)/N)
			}
			near(t, "p(x)", p[x], s/N, 1e-14)
		}
		near(t, "distance", Distance(p), d, 5e-5)
		sum := 0.0
		for k := 1; k < N; k++ {
			sum += math.Pow(math.Cos(math.Pi*float64(k)/N), 4*float64(n))
		}
		upper, lower := math.Sqrt(sum)/2, math.Pow(math.Cos(math.Pi/N), 2*float64(n))/2
		t.Logf("n = %d: distance %.6f between %.6f and %.6f", n, Distance(p), lower, upper)
		if Distance(p) > upper || Distance(p) < lower {
			t.Errorf("n = %d: the bounds fail", n)
		}
	}
	// the first n with distance at most 1/4
	first := func(N int) int {
		n := 0
		for Distance(Walk(N, n, 0.5)) > 0.25 {
			n++
		}
		return n
	}
	for N, want := range map[int]int{12: 14, 24: 55, 48: 219} {
		if n := first(N); n != want {
			t.Errorf("N = %d: distance at most 1/4 after %d steps", N, n)
		}
	}
	// the simple walk alternates between the even and the odd points
	p := Walk(N, 25, 0)
	for x := 0; x < N; x += 2 {
		near(t, "simple walk at an even point after 25 steps", p[x], 0, 0)
	}
	near(t, "distance of the simple walk", Distance(p), 0.5, 0.03)
	t.Logf("simple walk after 25 steps: distance %.6f", Distance(p))
}

// The exercises: the walk on three bits, by its steps and by its eigenvalues,
// and the characters of the group of three bits that are 1 at 110 and at 011.
func TestCubeWalk(t *testing.T) {
	p := make([]float64, 8)
	p[0] = 1
	for n := 1; n <= 10; n++ {
		q := make([]float64, 8)
		for x := range q {
			q[x] = p[x]/2 + (p[x^1]+p[x^2]+p[x^4])/6
		}
		p = q
		near(t, "p_t(0)", p[0], (1+3*math.Pow(2.0/3, float64(n))+3*math.Pow(1.0/3, float64(n)))/8, 1e-15)
		if n == 2 {
			near(t, "p_2(0)", p[0], 1.0/3, 1e-15)
		}
	}
	count := 0
	for a := range 8 {
		if (a>>2+a>>1)&1 == 0 && (a>>1+a)&1 == 0 {
			count++
		}
	}
	if count != 2 {
		t.Errorf("%d characters are 1 at 110 and at 011", count)
	}
}

// The exercises: the circulant with the first row (2, -1, 0, -1), the best
// radix of Cooley and Tukey, and the second of sound of Section 9.1.
func TestSmallNumbers(t *testing.T) {
	A, _ := DFT([]complex128{2, -1, 0, -1})
	for k, v := range []complex128{0, 2, 4, 2} {
		nearC(t, "eigenvalue", A[k], v, 1e-14)
	}
	near(t, "3/log2 3", 3/math.Log2(3), 1.893, 5e-4)
	near(t, "gain of radix 3", 1-1.5/math.Log2(3), 0.055, 0.005)
	near(t, "44100^2", 44100*44100, 1.9e9, 0.05e9)
}

// Section 9.5: the doubled sequence and the sum of cosines.
func TestCosine(t *testing.T) {
	x := []float64{1, 2, 3, 4, 4, 3, 2, 1}
	n := len(x)
	y := make([]complex128, 2*n)
	for j, v := range x {
		y[j], y[2*n-1-j] = complex(v, 0), complex(v, 0)
	}
	Y, _ := FFT(y)
	for k := range n {
		s := 0.0
		for j, v := range x {
			s += v * math.Cos(math.Pi*float64(k)*(float64(j)+0.5)/float64(n))
		}
		nearC(t, "Y[k]", Y[k], cmplx.Rect(2*s, math.Pi*float64(k)/float64(2*n)), 1e-13)
	}
}

// Section 9.7: (1 + x)(1 - x) = 1 - x^2, the example of the section, and two
// numbers with 1000 digits.
func TestMultiply(t *testing.T) {
	for k, v := range Multiply([]complex128{1, 1}, []complex128{1, -1}) {
		nearC(t, "1 - x^2", v, []complex128{1, 0, -1}[k], 1e-15)
	}
	c := Multiply([]complex128{1, 2, 3}, []complex128{4, 5, 1})
	if len(c) != 5 {
		t.Errorf("%d coefficients", len(c))
	}
	for k, v := range c {
		nearC(t, "product", v, []complex128{4, 13, 23, 17, 3}[k], 1e-13)
	}
	x, y := strings.Repeat("9", 1000), strings.Repeat("9", 1000)
	for trial := range 20 {
		if trial > 0 {
			r := rand.New(rand.NewSource(int64(trial)))
			b := make([]byte, 2000)
			for i := range b {
				b[i] = byte('1' + r.Intn(9))
			}
			x, y = string(b[:1000]), string(b[1000:])
		}
		X, _ := new(big.Int).SetString(x, 10)
		Y, _ := new(big.Int).SetString(y, 10)
		z, worst := MultiplyIntegers(x, y)
		if z != X.Mul(X, Y).String() {
			t.Error("a product of two numbers with 1000 digits is wrong")
		}
		if worst > 1e-9 {
			t.Errorf("the largest rounding is %g", worst)
		}
		if trial < 3 {
			t.Logf("largest rounding %.3g", worst)
		}
	}
	if z, _ := MultiplyIntegers("321", "154"); z != "49434" {
		t.Errorf("321 * 154 = %s", z)
	}
	if z, _ := MultiplyIntegers("0", "25"); z != "0" {
		t.Errorf("0 * 25 = %s", z)
	}
	// 1999 coefficients, length 2048, three transforms, products and factors
	if c := InPlace(make([]complex128, 2048)); 3*c != 33792 || 3*c+2048 != 35840 {
		t.Errorf("%d multiplications for one transform of length 2048", c)
	}
}

// Section 9.4: the primes up to 1000 and up to 10^6 in the classes mod 5, and
// the two sums over the character with chi(2) = i and over the real one.
func TestPrimes(t *testing.T) {
	want := map[int][]int{1000: {1, 40, 47, 42, 38}, 1000000: {1, 19617, 19622, 19665, 19593}}
	for x, w := range want {
		n := PrimeCounts(x, 5)
		t.Log(x, n)
		for r := range n {
			if n[r] != w[r] {
				t.Errorf("primes up to %d in the class %d: %d", x, r, n[r])
			}
		}
	}
	// L(1, chi) for the real character mod 5, 1 - 1/2 - 1/3 + 1/4 + ...
	s := 0.0
	for n := 5*400000 - 1; n > 0; n-- {
		s += []float64{0, 1, -1, -1, 1}[n%5] / float64(n)
	}
	near(t, "L(1, chi)", s, 2/math.Sqrt(5)*math.Log((1+math.Sqrt(5))/2), 1e-6)
	near(t, "L(1, chi)", s, 0.4304, 5e-5)
}

// The Compute exercise. The times depend on the machine, so they are printed
// and not checked: go test -run Times -v with FFT_TIMES=1.
func TestTimes(t *testing.T) {
	top := 12
	if os.Getenv("FFT_TIMES") != "" {
		top = 16
	}
	for n := 4; n <= top; n += 2 {
		a := signal(1 << n)
		start := time.Now()
		A, _ := DFT(a)
		direct := time.Since(start)
		best := time.Hour
		for range 5 {
			b := append([]complex128{}, a...)
			start = time.Now()
			InPlace(b)
			best = min(best, time.Since(start))
			if d := largest(A, b); d > 1e-6 {
				t.Errorf("N = 2^%d: the largest difference is %g", n, d)
			}
		}
		b := append([]complex128{}, a...)
		InPlace(b)
		t.Logf("N = 2^%d: direct %v, fast %v, largest difference %.2g, round trip %.2g", n, direct, best, largest(A, b), largest(Inverse(b), a))
	}
}
