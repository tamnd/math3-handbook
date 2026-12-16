package divide

import (
	"math"
	"math/big"
	"math/cmplx"
	"math/rand"
	"slices"
	"strings"
	"testing"
)

func TestCountInversions(t *testing.T) {
	rnd := rand.New(rand.NewSource(1))
	for trial := 0; trial < 300; trial++ {
		n := rnd.Intn(80)
		a := make([]int, n)
		for i := range a {
			a[i] = rnd.Intn(20)
		}
		want := 0
		for i := range a {
			for j := i + 1; j < n; j++ {
				if a[i] > a[j] {
					want++
				}
			}
		}
		s := slices.Clone(a)
		if got := CountInversions(s); got != want {
			t.Fatalf("inversions of %v: got %d, want %d", a, got, want)
		}
		if !slices.IsSorted(s) {
			t.Fatalf("not sorted: %v", s)
		}
	}
	if got := CountInversions([]int{2, 4, 1, 3, 5}); got != 3 {
		t.Fatalf("2 4 1 3 5: got %d", got)
	}
}

func TestClosestPair(t *testing.T) {
	rnd := rand.New(rand.NewSource(2))
	for trial := 0; trial < 20; trial++ {
		p := make([]Point, 2000)
		for i := range p {
			p[i] = Point{rnd.Float64(), rnd.Float64()}
			if trial%2 == 1 { // many equal x
				p[i].X = float64(rnd.Intn(30))
			}
		}
		got, want := ClosestPair(p), BruteClosest(p)
		if got != want {
			t.Fatalf("trial %d: got %v, want %v", trial, got, want)
		}
	}
}

func randomDecimal(rnd *rand.Rand, n int) string {
	var sb strings.Builder
	sb.WriteByte(byte('1' + rnd.Intn(9)))
	for i := 1; i < n; i++ {
		sb.WriteByte(byte('0' + rnd.Intn(10)))
	}
	return sb.String()
}

func TestMulAgainstBig(t *testing.T) {
	rnd := rand.New(rand.NewSource(3))
	for _, n := range []int{1, 3, 4, 9, 50, 333, 1000, 4000} {
		for _, m := range []int{n, n/2 + 1} {
			x, y := randomDecimal(rnd, n), randomDecimal(rnd, m)
			bx, _ := new(big.Int).SetString(x, 10)
			by, _ := new(big.Int).SetString(y, 10)
			want := new(big.Int).Mul(bx, by).String()
			if got := String(Mul(Digits(x, 4), Digits(y, 4)), 4); got != want {
				t.Fatalf("Karatsuba %s * %s = %s, want %s", x, y, got, want)
			}
			if got := String(MulNTT(Digits(x, 1), Digits(y, 1)), 1); got != want {
				t.Fatalf("NTT %s * %s = %s, want %s", x, y, got, want)
			}
		}
	}
	// pure Karatsuba, cut 1, against the school method
	for n := 1; n < 40; n++ {
		a, b := make([]int, n), make([]int, n)
		for i := range a {
			a[i], b[i] = rnd.Intn(Base), rnd.Intn(Base)
		}
		if !slices.Equal(Karatsuba(a, b, 1), School(a, b)) {
			t.Fatalf("Karatsuba and School differ at n = %d", n)
		}
	}
	if got := String(Mul(Digits("1234", 4), Digits("5678", 4)), 4); got != "7006652" {
		t.Fatalf("1234 * 5678 = %s", got)
	}
}

func TestKaratsubaProducts(t *testing.T) {
	p := 1
	for k := 0; k <= 10; k++ {
		if got := KaratsubaProducts(1 << k); got != p {
			t.Fatalf("n = 2^%d: %d products, want %d", k, got, p)
		}
		p *= 3
	}
}

func maxErr(x, y []complex128) float64 {
	e := 0.0
	for i := range x {
		e = max(e, cmplx.Abs(x[i]-y[i]))
	}
	return e
}

func TestFFT(t *testing.T) {
	rnd := rand.New(rand.NewSource(4))
	for n := 1; n <= 1024; n *= 2 {
		a := make([]complex128, n)
		for i := range a {
			a[i] = complex(rnd.Float64()*2-1, rnd.Float64()*2-1)
		}
		for _, s := range []float64{1, -1} {
			want := DFT(a, s)
			rec := FFT(a, s)
			it := slices.Clone(a)
			FFTIter(it, s)
			if e := maxErr(rec, want); e > 1e-9 {
				t.Fatalf("recursive FFT, n = %d: error %g", n, e)
			}
			if e := maxErr(it, want); e > 1e-9 {
				t.Fatalf("iterative FFT, n = %d: error %g", n, e)
			}
		}
		back := FFT(FFT(a, 1), -1)
		for i := range back {
			back[i] /= complex(float64(n), 0)
		}
		if e := maxErr(back, a); e > 1e-9 {
			t.Fatalf("inverse, n = %d: error %g", n, e)
		}
	}
	// the transform of length 4 of 1, 2, 3, 4
	y := FFT([]complex128{1, 2, 3, 4}, 1)
	want := []complex128{10, -2 - 2i, -2, -2 + 2i}
	if e := maxErr(y, want); e > 1e-12 {
		t.Fatalf("length 4: %v", y)
	}
}

func TestPolyMulFFT(t *testing.T) {
	rnd := rand.New(rand.NewSource(5))
	for trial := 0; trial < 50; trial++ {
		a, b := make([]int, 1+rnd.Intn(100)), make([]int, 1+rnd.Intn(100))
		fa, fb := make([]float64, len(a)), make([]float64, len(b))
		for i := range a {
			a[i] = rnd.Intn(1000)
			fa[i] = float64(a[i])
		}
		for i := range b {
			b[i] = rnd.Intn(1000)
			fb[i] = float64(b[i])
		}
		want := School(a, b)
		got := PolyMulFFT(fa, fb)
		for i := range want {
			if math.Abs(got[i]-float64(want[i])) > 1e-6*float64(1+want[i]) {
				t.Fatalf("coefficient %d: %v, want %d", i, got[i], want[i])
			}
		}
	}
}

func TestNTTPrime(t *testing.T) {
	if P-1 != 119<<23 || 119 != 7*17 {
		t.Fatal("P - 1 is not 2^23 * 7 * 17")
	}
	for d := uint64(2); d*d <= P; d++ {
		if P%d == 0 {
			t.Fatalf("%d divides P", d)
		}
	}
	// 3 generates the units: 3^((P-1)/q) != 1 for the primes q = 2, 7, 17
	for _, q := range []uint64{2, 7, 17} {
		if PowMod(G, (P-1)/q) == 1 {
			t.Fatalf("3^((P-1)/%d) = 1", q)
		}
	}
	w := PowMod(G, (P-1)>>23) // a root of unity of order 2^23
	if PowMod(w, 1<<23) != 1 || PowMod(w, 1<<22) != P-1 {
		t.Fatal("the root has the wrong order")
	}
	// the transform of length 4 modulo P, and its inverse
	a := []uint64{1, 2, 3, 4}
	NTT(a, false)
	i4 := PowMod(G, (P-1)/4)
	want := []uint64{10, (P - 2 + P - 2*i4%P) % P, P - 2, (P - 2 + 2*i4) % P}
	if !slices.Equal(a, want) {
		t.Fatalf("NTT of 1 2 3 4: %v, want %v", a, want)
	}
	NTT(a, true)
	if !slices.Equal(a, []uint64{1, 2, 3, 4}) {
		t.Fatalf("inverse NTT: %v", a)
	}
}

func benchMul(b *testing.B, n, cut int) {
	rnd := rand.New(rand.NewSource(6))
	x, y := make([]int, n), make([]int, n)
	for i := range x {
		x[i], y[i] = rnd.Intn(Base), rnd.Intn(Base)
	}
	b.ResetTimer()
	for range b.N {
		if cut == 0 {
			School(x, y)
		} else {
			Karatsuba(x, y, cut)
		}
	}
}

// BenchmarkMul times the school method (cut 0) and Karatsuba's method
// with the cuts 1 and 32 on numbers of n digits in base 10^4.
func BenchmarkMul(b *testing.B) {
	for _, n := range []int{16, 32, 64, 128, 256, 512, 1024, 2048, 4096} {
		for _, cut := range []int{0, 1, 32} {
			b.Run(itoa(n)+"/cut"+itoa(cut), func(b *testing.B) { benchMul(b, n, cut) })
		}
	}
}

func itoa(n int) string { return big.NewInt(int64(n)).String() }
