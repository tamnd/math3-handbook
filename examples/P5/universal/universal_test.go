package universal

import (
	"fmt"
	"math"
	"math/big"
	"slices"
	"strconv"
	"strings"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v within %v", name, got, want, tol)
	}
}

func word(s string) []int {
	x := make([]int, len(s))
	for i := range x {
		x[i] = int(s[i] - '0')
	}
	return x
}

func TestEstimate(t *testing.T) {
	for _, c := range []struct {
		text string
		p    *big.Rat
	}{
		{"0010", big.NewRat(5, 128)},
		{"1000", big.NewRat(5, 128)},
		{"0100", big.NewRat(5, 128)},
		{"001", big.NewRat(1, 16)},
		{"0110", big.NewRat(3, 128)},
		{"0000000011", big.NewRat(429, 262144)},
		{"0010000100", big.NewRat(429, 262144)},
	} {
		if got := Estimate(word(c.text)); got.Cmp(c.p) != 0 {
			t.Errorf("Estimate(%s) = %v, want %v", c.text, got, c.p)
		}
	}
	// The probabilities of all words of ten bits have the sum 1.
	sum := new(big.Rat)
	for v := range 1 << 10 {
		sum.Add(sum, Estimate(word(fmt.Sprintf("%010b", v))))
	}
	if sum.Cmp(big.NewRat(1, 1)) != 0 {
		t.Errorf("sum over the words = %v", sum)
	}
}

func TestRegret(t *testing.T) {
	for n := 1; n <= 300; n++ {
		for b := 0; b <= n; b++ {
			half, one := Regret(n-b, b)
			if half > 0.5*math.Log2(float64(n))+1+1e-9 {
				t.Fatalf("n = %d, b = %d: regret %v is above the bound", n, b, half)
			}
			if one > math.Log2(float64(n+1))+1e-9 {
				t.Fatalf("n = %d, b = %d: regret %v of the second rule", n, b, one)
			}
		}
	}
	for _, c := range []struct {
		a, b      int
		half, one float64
	}{
		{8, 2, 2.036, 1.732}, {50, 0, 3.651, 5.672}, {25, 25, 3.155, 2.518},
		{1000, 0, 5.809, 9.967}, {500, 500, 5.309, 4.658}, {900, 100, 5.309, 5.394},
		{90, 10, 3.656, 3.736}, {90000, 10000, 8.631, 8.716},
	} {
		half, one := Regret(c.a, c.b)
		near(t, fmt.Sprint("regret ", c.a, c.b), half, c.half, 1e-3)
		near(t, fmt.Sprint("second rule ", c.a, c.b), one, c.one, 1e-3)
	}
	x := make([]int, 1000)
	for i := range 100 {
		x[7*i] = 1
	}
	near(t, "cost of the first file", Cost(x, 2, 0, 0.5), 474.305, 1e-3)
}

func TestExample(t *testing.T) {
	x := word("1011010100010")
	want := []Phrase{{0, 1}, {0, 0}, {1, 1}, {2, 1}, {4, 0}, {2, 0}, {1, 0}}
	got := Parse(x)
	if !slices.Equal(got, want) {
		t.Errorf("Parse = %v", got)
	}
	if l := CodeLength(got, 2); l != 21 {
		t.Errorf("code length %d, want 21", l)
	}
	cut := Parse(word("0001101001"))
	if !slices.Equal(cut, []Phrase{{0, 0}, {1, 0}, {0, 1}, {3, 0}, {4, 0}, {3, -1}}) {
		t.Errorf("Parse = %v", cut)
	}
	if l := CodeLength(cut, 2); l != 16 {
		t.Errorf("code length %d, want 16", l)
	}
	in := make([]byte, 0)
	for _, d := range word("1100110000111") {
		in = append(in, byte(d))
	}
	y, read := Decode(in, 9, 2)
	if !slices.Equal(y, word("110110111")) || read != 13 {
		t.Errorf("Decode = %v after %d bits", y, read)
	}
}

func TestRoundTrip(t *testing.T) {
	g := Random(5)
	for _, m := range []int{2, 3, 5, 256} {
		for n := 1; n <= 400; n += 7 {
			x := make([]int, n)
			bias := g.Next()
			for i := range x {
				if g.Next() < bias {
					x[i] = int(g.Next() * float64(m))
				}
			}
			code := Encode(x, m)
			phrases := Parse(x)
			if len(code) != CodeLength(phrases, m) {
				t.Fatalf("length %d, want %d", len(code), CodeLength(phrases, m))
			}
			y, read := Decode(code, n, m)
			if !slices.Equal(x, y) || read != len(code) {
				t.Fatalf("m = %d, n = %d: the text did not come back", m, n)
			}
			c := float64(len(phrases))
			if float64(len(code)) > c*(math.Log2(c)+1+float64(CeilLog(m))) {
				t.Fatalf("m = %d, n = %d: the code word is too long", m, n)
			}
		}
	}
}

func TestSpecialTexts(t *testing.T) {
	var x []int
	for v := 1; v <= 65535; v++ {
		x = append(x, word(strconv.FormatInt(int64(v), 2))...)
	}
	p := Parse(x)
	if len(x) != 983041 || len(p) != 65535 || CodeLength(p, 2) != 1048560 {
		t.Errorf("numbers: %d bits, %d phrases, %d bits", len(x), len(p), CodeLength(p, 2))
	}
	p = Parse(make([]int, 1000000))
	if len(p) != 1414 || CodeLength(p, 2) != 14920 || p[1413] != (Phrase{1009, -1}) {
		t.Errorf("zeros: %d phrases, %d bits, last %v", len(p), CodeLength(p, 2), p[len(p)-1])
	}
	for n := 1; n <= 500; n++ {
		if c := len(Parse(make([]int, n))); c != int(math.Ceil((math.Sqrt(float64(8*n+1))-1)/2)) {
			t.Errorf("%d zeros have %d phrases", n, c)
		}
	}
	// All words of 1, ..., k bits, one after the other.
	x = nil
	for k := 1; k <= 12; k++ {
		for v := range 1 << k {
			x = append(x, word(fmt.Sprintf("%0*b", k, v))...)
		}
		n, c := (k-1)<<(k+1)+2, 2<<k-2
		if len(x) != n || len(Parse(x)) != c {
			t.Errorf("k = %d: %d bits, %d phrases", k, len(x), len(Parse(x)))
		}
	}
}

// The numbers of the figure on the rates.
func TestRates(t *testing.T) {
	for _, c := range []struct {
		n, phrases int
		lz, kt     float64
	}{
		{1000, 111, 0.7600, 0.5112}, {10000, 693, 0.6599, 0.4924},
		{100000, 4751, 0.5832, 0.4663}, {1000000, 36679, 0.5580, 0.4683},
	} {
		x := Coin(1, c.n, 0.1)
		p := Parse(x)
		if len(p) != c.phrases {
			t.Errorf("coin, n = %d: %d phrases", c.n, len(p))
		}
		near(t, "coin, phrases", float64(CodeLength(p, 2))/float64(c.n), c.lz, 1e-4)
		near(t, "coin, estimator", Cost(x, 2, 0, 0.5)/float64(c.n), c.kt, 1e-4)
	}
	for _, c := range []struct {
		n, phrases     int
		lz, k0, k1, k3 float64
	}{
		{1000, 131, 0.9230, 0.8053, 0.6322, 0.6436},
		{10000, 806, 0.7842, 0.7541, 0.5938, 0.5965},
		{100000, 5622, 0.7052, 0.7211, 0.5667, 0.5671},
		{1000000, 43606, 0.6758, 0.7219, 0.5691, 0.5691},
	} {
		x := Chain(1, c.n)
		p := Parse(x)
		if len(p) != c.phrases {
			t.Errorf("chain, n = %d: %d phrases", c.n, len(p))
		}
		n := float64(c.n)
		near(t, "chain, phrases", float64(CodeLength(p, 2))/n, c.lz, 1e-4)
		near(t, "chain, order 0", Cost(x, 2, 0, 0.5)/n, c.k0, 1e-4)
		near(t, "chain, order 1", Cost(x, 2, 1, 0.5)/n, c.k1, 1e-4)
		near(t, "chain, order 3", Cost(x, 2, 3, 0.5)/n, c.k3, 1e-4)
	}
}

func TestInteger(t *testing.T) {
	for k, want := range map[int]string{
		1: "1", 2: "0100", 3: "0101", 4: "01100", 1000: "0001010111101000",
	} {
		if got := Integer(k); got != want {
			t.Errorf("Integer(%d) = %s, want %s", k, got, want)
		}
	}
	var all strings.Builder
	for k := 1; k <= 5000; k++ {
		w := Integer(k)
		l := math.Log2(float64(k))
		if float64(len(w)) > l+2*math.Log2(1+l)+1+1e-9 {
			t.Errorf("Integer(%d) has %d bits", k, len(w))
		}
		all.WriteString(w)
	}
	rest := all.String()
	for k := 1; k <= 5000; k++ {
		var got int
		if got, rest = ReadInteger(rest); got != k {
			t.Fatalf("ReadInteger = %d, want %d", got, k)
		}
	}
	if rest != "" {
		t.Errorf("%d bits are left", len(rest))
	}
}

func TestReturns(t *testing.T) {
	r := Returns(Chain(1, 1000000), 1)
	sum := 0
	for _, v := range r {
		sum += v
	}
	if len(r) != 199963 || slices.Max(r) != 115 {
		t.Errorf("%d times, the longest is %d", len(r), slices.Max(r))
	}
	near(t, "mean time", float64(sum)/float64(len(r)), 5.0008, 1e-4)
	if b := Back(word("00000000"), 4, 4); b != 1 {
		t.Errorf("Back = %d, want 1", b)
	}
}

// window codes 2000 words of n flips of a coin, each with the 100,000 flips
// before it as the window. It returns the means of (1/n) log R and of the
// length of the code word divided by n, and the number of words not found.
func window(n int) (logR, code float64, none int) {
	const size, words = 100000, 2000
	x := Coin(1, 1000000, 0.1)
	for i := range words {
		at := size + 449*i
		r := Back(x[at-size:at+n], size, n)
		if r == 0 {
			none++
			r = size + 1
			code += float64(n)
		}
		logR += math.Log2(float64(r))
		code += float64(len(Integer(r)))
	}
	total := float64(words * n)
	return logR / total, code / total, none
}

// The numbers of the figure on return times.
func TestWindow(t *testing.T) {
	for _, c := range []struct {
		n, none    int
		logR, code float64
	}{
		{2, 0, 0.373, 1.197}, {4, 0, 0.375, 0.928}, {8, 1, 0.394, 0.810},
		{12, 7, 0.409, 0.759}, {16, 38, 0.418, 0.741},
	} {
		logR, code, none := window(c.n)
		if none != c.none {
			t.Errorf("n = %d: %d words not found", c.n, none)
		}
		near(t, "log R", logR, c.logR, 6e-4)
		near(t, "code", code, c.code, 6e-4)
	}
}

func TestFiles(t *testing.T) {
	var numbers, products strings.Builder
	for i := 1; i <= 20000; i++ {
		fmt.Fprintln(&numbers, i)
	}
	for i := 1; i <= 100; i++ {
		for j := 1; j <= 100; j++ {
			fmt.Fprintf(&products, "%d x %d = %d\n", i, j, i*j)
		}
	}
	for _, c := range []struct {
		name          string
		x             []int
		bytes, phrase int
		lz            float64
		half, small   [4]float64
	}{
		{"numbers", letters(numbers.String()), 108894, 20036, 3.931,
			[4]float64{3.357, 3.241, 3.629, 4.940}, [4]float64{3.346, 3.161, 3.200, 3.900}},
		{"chain", Chain(1, 100000), 100000, 5622, 1.099,
			[4]float64{0.735, 0.591, 0.609, 0.638}, [4]float64{0.722, 0.569, 0.571, 0.575}},
		{"products", letters(products.String()), 144696, 22317, 3.321,
			[4]float64{3.525, 2.833, 2.768, 3.396}, [4]float64{3.517, 2.756, 2.402, 2.441}},
	} {
		p := Parse(c.x)
		n := float64(len(c.x))
		if len(c.x) != c.bytes || len(p) != c.phrase {
			t.Errorf("%s: %d bytes, %d phrases", c.name, len(c.x), len(p))
		}
		near(t, c.name, float64(CodeLength(p, 256))/n, c.lz, 6e-4)
		for k := range 4 {
			near(t, c.name+" 1/2", Cost(c.x, 256, k, 0.5)/n, c.half[k], 6e-4)
			near(t, c.name+" 1/32", Cost(c.x, 256, k, 1.0/32)/n, c.small[k], 6e-4)
		}
	}
}

func letters(s string) []int {
	x := make([]int, len(s))
	for i := range x {
		x[i] = int(s[i])
	}
	return x
}
