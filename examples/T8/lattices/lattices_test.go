package lattices

import (
	"fmt"
	"math"
	"math/big"
	"slices"
	"strings"
	"testing"
)

var (
	r2, r3, r5 = Root(2, 2), Root(3, 2), Root(5, 2)
	c2, c4     = Root(2, 3), Root(4, 3)
	pair       = []*big.Int{r2, r3}
	cubes      = []*big.Int{c2, c4}
)

func ints(rows ...[]int64) [][]*big.Int {
	var b [][]*big.Int
	for _, r := range rows {
		var v []*big.Int
		for _, x := range r {
			v = append(v, big.NewInt(x))
		}
		b = append(b, v)
	}
	return b
}

// starts tests that x is printed with the digits s, without rounding.
func starts(t *testing.T, name string, x float64, s string) {
	t.Helper()
	if got := fmt.Sprintf("%.14f", x); !strings.HasPrefix(got, s) {
		t.Errorf("%s = %s, printed as %s", name, got, s)
	}
}

func same(t *testing.T, name string, got, want any) {
	t.Helper()
	if fmt.Sprint(got) != fmt.Sprint(want) {
		t.Errorf("%s = %v, want %v", name, got, want)
	}
}

// Section 1.1: the ten best denominators and their errors.
func TestBestDenominators(t *testing.T) {
	best := Best(pair, 5000)
	same(t, "best", best, []int64{1, 3, 7, 22, 34, 41, 1183, 1463, 2646, 4109})
	table := []string{"0.4142", "0.2426", "0.1244", "0.1127", "0.1103", "0.0172", "0.0161", "0.0097", "0.0091", "0.0035"}
	for i, q := range best {
		e := Float(Error(q, pair, nil))
		same(t, fmt.Sprint("E ", q), fmt.Sprintf("%.4f", e), table[i])
		if e*math.Sqrt(float64(q)) >= 1 {
			t.Errorf("E(%d) is above the bound of Dirichlet", q)
		}
	}
	starts(t, "41 sqrt 2", 41*math.Sqrt2, "57.9827")
	starts(t, "41 sqrt 3", 41*math.Sqrt(3), "71.0140")
	starts(t, "E(12)", Float(Error(12, pair, nil)), "0.215")
	same(t, "sqrt 2, sqrt 5", Best([]*big.Int{r2, r5}, 50), []int64{1, 3, 5, 12, 17})
	for q, s := range map[int64]string{1: "0.4142", 3: "0.2917", 5: "0.1803", 12: "0.1671", 17: "0.0416"} {
		starts(t, "error", Float(Error(q, []*big.Int{r2, r5}, nil)), s)
	}
}

// Sections 1.1 and 1.2: small values of linear forms.
func TestForms(t *testing.T) {
	x, y := Combine([]int64{5, 4}, pair), Combine([]int64{58, 71}, pair)
	p, d := Nearest(x)
	same(t, "integer", p, 14)
	starts(t, "form (5, 4)", Float(d), "-0.000728")
	p, d = Nearest(y)
	same(t, "integer", p, 205)
	starts(t, "form (58, 71)", Float(d), "-0.00000604")
	for q := int64(1); q < 12; q++ {
		if Float(Error(q, []*big.Int{r2}, nil)) < 0.05 {
			t.Errorf("%d is a smaller denominator than 12", q)
		}
	}
	starts(t, "12", Float(Error(12, []*big.Int{r2}, nil)), "0.029")
	starts(t, "5", Float(Error(5, []*big.Int{r2}, nil)), "0.071")
}

// Section 1.3: the constant of the norm and the smallest product.
func TestCubeRootsForm(t *testing.T) {
	c := 1 + math.Sqrt(3)*(math.Cbrt(2)+math.Cbrt(4))
	starts(t, "C", c, "5.93")
	starts(t, "1/C^2", 1/(c*c), "0.0284")
	low, at := math.Inf(1), [2]int64{}
	a, b := Float(c2), Float(c4)
	for q := int64(0); q <= 300; q++ {
		for r := int64(-300); r <= 300; r++ {
			if q == 0 && r <= 0 {
				continue
			}
			x := float64(q)*a + float64(r)*b
			h := float64(max(q, r, -r))
			if v := h * h * math.Abs(x-math.Round(x)); v < low {
				low, at = v, [2]int64{q, r}
			}
		}
	}
	same(t, "place", at, [2]int64{5, 8})
	starts(t, "smallest product", low, "0.0759")
	starts(t, "1/(1 + 2 sqrt 2)", 1/(1+2*math.Sqrt2), "0.261")
}

// Section 1.6 and an exercise: one denominator for the two cube roots.
func TestCubeRootsDenominator(t *testing.T) {
	best := Best(cubes, 6000)
	same(t, "best", best, []int64{1, 3, 7, 12, 46, 177, 681, 858, 2620, 5921})
	errors := []string{"0.4126", "0.2378", "0.1806", "0.1191", "0.0436", "0.0300", "0.0201", "0.0123", "0.0092", "0.0075"}
	products := []string{"0.413", "0.412", "0.478", "0.412", "0.296", "0.399", "0.525", "0.359", "0.473", "0.574"}
	for i, q := range best {
		e := Float(Error(q, cubes, nil))
		same(t, "error", fmt.Sprintf("%.4f", e), errors[i])
		same(t, "product", fmt.Sprintf("%.3f", e*math.Sqrt(float64(q))), products[i])
	}
	low, at := math.Inf(1), int64(0)
	for q := int64(1); q < 300000; q++ { // floats are exact enough here, and fast
		x, y := float64(q)*math.Cbrt(2), float64(q)*math.Cbrt(4)
		e := max(math.Abs(x-math.Round(x)), math.Abs(y-math.Round(y)))
		if v := math.Sqrt(float64(q)) * e; v < low {
			low, at = v, q
		}
	}
	same(t, "place", at, 46)
	starts(t, "smallest product", low, "0.2959")
}

// Sections 1.4 to 1.6: the constants, and the two minima in the plane.
func TestConstants(t *testing.T) {
	ball := func(n int) float64 { return math.Pow(math.Pi, float64(n)/2) / math.Gamma(float64(n)/2+1) }
	for n, s := range []string{"2.0", "10.1", "79.3"} {
		m := float64(n + 1)
		starts(t, "C_n", math.Pow(4, m)*math.Pow(m, m/2)/ball(n+1)+1e-12, s)
	}
	for n, s := range []string{"1.0", "3.24", "10.9"} {
		m := float64(n + 1)
		starts(t, "c(n)", m*math.Pow(4, m)/(ball(n+1)*ball(n+1))+1e-12, s)
	}
	var squares []float64
	for a := -9; a <= 9; a++ {
		for b := -9; b <= 9; b++ {
			x, y := float64(2*a+3*b), float64(b-a)
			squares = append(squares, x*x/4+y*y)
		}
	}
	slices.Sort(squares)
	same(t, "squares of the minima", squares[:5], []float64{0, 2, 2, 3.25, 3.25})
	starts(t, "lambda_1", math.Sqrt2, "1.41")
	starts(t, "lambda_2", math.Sqrt(3.25), "1.80")
	starts(t, "product", math.Sqrt(2*3.25)*2*math.Pi, "16.0")
	starts(t, "lambda_2 of the figure", math.Hypot(0.3, 2), "2.02")
}

// Section 1.7: Kronecker's theorem and the first digits of powers.
func TestKronecker(t *testing.T) {
	half := new(big.Int).Rsh(Scale, 1)
	beta := []*big.Int{half, half}
	for q, s := range map[int64]string{88: "0.0795", 752: "0.0114", 8970: "0.00434"} {
		starts(t, fmt.Sprint("distance ", q), Float(Error(q, pair, beta)), s)
	}
	starts(t, "8970 sqrt 2", 8970*math.Sqrt2, "12685.4956")
	starts(t, "8970 sqrt 3", 8970*math.Sqrt(3), "15536.4957")
	same(t, "2026", FirstPower([]int64{2}, []string{"2026"}), 589)
	same(t, "2027", FirstPower([]int64{2}, []string{"2027"}), 6997)
	same(t, "31 and 27", FirstPower([]int64{2, 3}, []string{"31", "27"}), 3390)
	for _, c := range []struct {
		base, k int64
		s       string
	}{{2, 589, "20261306"}, {2, 6997, "20271209"}, {5, 589, "493"}, {2, 3390, "3102"}, {3, 3390, "2760"}} {
		if p := new(big.Int).Exp(big.NewInt(c.base), big.NewInt(c.k), nil).String(); !strings.HasPrefix(p, c.s) {
			t.Errorf("%d^%d starts with %s", c.base, c.k, p[:8])
		}
	}
	starts(t, "10/2.027", 10/2.027, "4.933")
	starts(t, "10/2.026", 10/2.026, "4.935")
}

// Section 1.8: the basis in the plane.
func TestLLLPlane(t *testing.T) {
	b := ints([]int64{11, 2}, []int64{15, 4})
	swaps, passes := LLL(b)
	same(t, "basis", b, ints([]int64{3, -2}, []int64{1, 4}))
	same(t, "exchanges, passes", []int{swaps, passes}, []int{2, 3})
	if Reduced(ints([]int64{2, 0}, []int64{1, 1})) {
		t.Error("(2, 0), (1, 1) is not LLL-reduced")
	}
}

// Section 1.8: the denominator 4109 for three square roots.
func TestLLL4109(t *testing.T) {
	b := DenominatorBasis([]*big.Int{r2, r3, r5}, 10_000_000)
	same(t, "first row", b[0], []int64{1, 14142136, 17320508, 22360680})
	swaps, passes := LLL(b)
	same(t, "vector", b[0], []int64{-4109, -36824, 32628, -34120})
	same(t, "exchanges, passes", []int{swaps, passes}, []int{23, 41})
	if !Reduced(b) {
		t.Error("the basis is not reduced")
	}
	for i, want := range []int64{5811, 7117, 9188} {
		p, d := Nearest(new(big.Int).Mul(big.NewInt(4109), []*big.Int{r2, r3, r5}[i]))
		same(t, "numerator", p, want)
		if math.Abs(Float(d)) >= 0.0036 {
			t.Errorf("error %v", Float(d))
		}
	}
	b = DenominatorBasis(pair, 1_000_000)
	LLL(b)
	same(t, "denominator for two roots", new(big.Int).Abs(b[0][0]), 4109)
}

// Section 1.8: a polynomial from the six decimals of sqrt 2 + sqrt 3.
func TestLLLPolynomial(t *testing.T) {
	x := new(big.Int).Mul(big.NewInt(3146264), new(big.Int).Quo(Scale, big.NewInt(1_000_000)))
	powers := []*big.Int{new(big.Int).Set(Scale)}
	for i := range 4 {
		p := new(big.Int).Mul(powers[i], x)
		powers = append(powers, p.Quo(p, Scale))
	}
	b := RelationBasis(powers, 1_000_000)
	LLL(b)
	same(t, "vector", b[0], []int64{1, 0, -10, 0, 1, -21})
	starts(t, "root", math.Sqrt2+math.Sqrt(3), "3.1462643")
	// x^4 - 10x^2 + 1 at x = sqrt 2 + sqrt 3, with x^2 = 5 + 2 sqrt 6.
	y := 5 + 2*math.Sqrt(6)
	if v := y*y - 10*y + 1; math.Abs(v) > 1e-12 {
		t.Errorf("value %v", v)
	}
}

// The bounds of the theorem on LLL, on bases with small random entries.
func TestLLLBounds(t *testing.T) {
	seed := int64(1)
	next := func() int64 {
		seed = seed * 48271 % 2147483647
		return seed%19 - 9
	}
	for range 40 {
		b := ints([]int64{next(), next(), next()}, []int64{next(), next(), next()}, []int64{next(), next(), next()})
		for i := range b {
			b[i][i].Add(b[i][i], big.NewInt(30)) // the diagonal is larger, so the rows are independent
		}
		d, _ := Gram(b)
		size := 0.0
		for _, v := range b {
			size = max(size, float64(Dot(v, v).Int64()))
		}
		swaps, passes := LLL(b)
		if !Reduced(b) || passes > 2*swaps+2 || float64(swaps) > 3*math.Log(size)/math.Log(4.0/3) {
			t.Fatalf("basis %v: %d exchanges, %d passes", b, swaps, passes)
		}
		e, _ := Gram(b)
		if e[3].Cmp(d[3]) != 0 {
			t.Fatal("the covolume changed")
		}
		for i := int64(-3); i <= 3; i++ {
			for j := int64(-3); j <= 3; j++ {
				for k := int64(-3); k <= 3; k++ {
					v := row(3)
					subtract(v, big.NewInt(i), b[0])
					subtract(v, big.NewInt(j), b[1])
					subtract(v, big.NewInt(k), b[2])
					n := Dot(v, v)
					if n.Sign() > 0 && Dot(b[0], b[0]).Cmp(n.Lsh(n, 2)) > 0 {
						t.Fatalf("a vector in %v is too short", b)
					}
				}
			}
		}
	}
}
