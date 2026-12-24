package spheres

import (
	"fmt"
	"math"
	"math/big"
	"math/rand"
	"slices"
	"testing"
)

// The 16 values of h(h-1)/2 modulo 28, and how often they occur for |h| <= 100.
var values = []int64{0, 1, 3, 6, 7, 8, 10, 13, 14, 15, 17, 20, 21, 22, 24, 27}
var counts = []int{12, 14, 14, 6, 16, 14, 13, 8, 16, 14, 14, 8, 14, 16, 16, 6}

func TestValues(t *testing.T) {
	list, count := Values(100)
	if !slices.Equal(list, values) {
		t.Error(list)
	}
	sum, blind := 0, 0
	for i, m := range list {
		if count[m] != counts[i] {
			t.Errorf("the value %d occurs %d times", m, count[m])
		}
		sum += count[m]
		if m%7 == 0 && m != 0 {
			blind += count[m]
		}
	}
	if sum != 201 || count[0] != 12 || blind != 46 {
		t.Error(sum, count[0], blind)
	}
	if all, _ := Values(500); !slices.Equal(all, values) {
		t.Error("other values for larger h")
	}
	if got := WithoutOrientation(list); !slices.Equal(got, []int64{0, 1, 3, 4, 6, 7, 8, 10, 11, 13, 14}) {
		t.Error(got)
	}
	var added []int64
	for _, m := range list {
		if n := mod(-m, 28); !slices.Contains(list, n) {
			added = append(added, n)
		}
	}
	slices.Sort(added)
	if !slices.Equal(added, []int64{4, 11, 18, 25}) {
		t.Error(added)
	}
}

func TestBundles(t *testing.T) {
	for h := int64(-300); h <= 300; h++ {
		w := Bundle(h)
		k := 2*h - 1
		m, ok := w.Mod28()
		l := w.Mod7()
		if !ok || m != mod(h*(h-1)/2, 28) || l != mod(k*k-1, 7) || l != m%7 {
			t.Fatal(h, l, m)
		}
		if !slices.Contains([]int64{0, 1, 3, 6}, l) {
			t.Error(h, l)
		}
		if r := mod(h, 56); (m == 0) != slices.Contains([]int64{0, 1, 8, 49}, r) {
			t.Error(h, m)
		}
	}
	for i, want := range [][2]int64{{0, 0}, {1, 1}, {3, 3}, {6, 6}, {3, 10}, {1, 15}, {0, 21}, {0, 0}} {
		w := Bundle(int64(i + 1))
		if m, _ := w.Mod28(); w.Mod7() != want[0] || m != want[1] {
			t.Error(i+1, w.Mod7(), m)
		}
	}
	if m, _ := Bundle(11).Mod28(); m != 27 {
		t.Error(m)
	}
	plumbing := Bounding{0, 8}
	if m, ok := plumbing.Mod28(); !ok || m != 27 || plumbing.Mod7() != 6 {
		t.Error("the plumbing", m, plumbing.Mod7())
	}
	// The two closed manifolds of the text would need p_2 = 81/7 and 360/7.
	if w := Bundle(2); 45*w.Signature+w.P1Square != 81 || 81%7 == 0 || 45*8%7 == 0 {
		t.Error("the signature theorem")
	}
}

func TestPlumbing(t *testing.T) {
	str := func(list []*big.Rat) string {
		s := ""
		for _, x := range list {
			s += x.RatString() + " "
		}
		return s
	}
	a := Tree(8, 2, E8)
	if got := str(Minors(a)); got != "2 3 4 5 4 3 2 1 " {
		t.Error("E_8:", got)
	}
	// The order of the exercise on principal minors: a chain with an arm of
	// q vertices, the middle vertex q and two more, then the single vertex.
	for q, want := range map[int]string{
		4: "2 3 4 5 6 7 8 1 ",
		6: "2 3 4 5 6 7 8 9 10 -1 ",
	} {
		edges := [][2]int{{q, q + 3}}
		for i := range q + 2 {
			edges = append(edges, [2]int{i, i + 1})
		}
		if got := str(Minors(Tree(q+4, 2, edges))); got != want {
			t.Error(q, got)
		}
	}
	for i := range a {
		y := make([]int64, 8)
		y[i] = 1
		for _, x := range Solve(a, y) {
			if !x.IsInt() {
				t.Error("the inverse is not integral")
			}
		}
	}
	for n := 1; n <= 12; n++ {
		var chain [][2]int
		for i := 1; i < n; i++ {
			chain = append(chain, [2]int{i - 1, i})
		}
		m := Minors(Tree(n, 2, chain))
		if m[n-1].Cmp(big.NewRat(int64(n+1), 1)) != 0 {
			t.Error("chain", n, m[n-1])
		}
	}
}

func TestOrders(t *testing.T) {
	b := Bernoulli(10)
	for i, want := range map[int]string{0: "1", 1: "-1/2", 2: "1/6", 3: "0", 4: "-1/30",
		5: "0", 6: "1/42", 7: "0", 8: "-1/30", 9: "0", 10: "5/66"} {
		if b[i].RatString() != want {
			t.Error(i, b[i])
		}
	}
	list := BoundaryOrders(25)
	for i, want := range []string{"28", "992", "8128", "261632", "1448424448", "67100672",
		"1941802827776", "753623571759104", "23998307331473408"} {
		if list[i].String() != want {
			t.Errorf("k = %d: %v", i+2, list[i])
		}
	}
	// The table of Kervaire and Milnor: order = boundaries times quotient.
	for i, x := range [][2]int64{{28, 1}, {992, 1}, {16256, 2}, {523264, 2}} {
		if list[i].Int64()*x[1] != x[0] {
			t.Error("table", x)
		}
	}
	var prime []int
	for i, x := range list {
		odd := new(big.Int).Rsh(x, x.TrailingZeroBits())
		if odd.ProbablyPrime(20) {
			prime = append(prime, i+2)
		}
	}
	if !slices.Equal(prime, []int{2, 3, 4, 7}) {
		t.Error(prime)
	}
	if a, b := len(list[22].String()), len(list[23].String()); a != 56 || b != 55 {
		t.Error("digits", a, b)
	}
}

// TestBrieskorn counts the terms i_1/a_1 + ... + i_5/a_5 for the exponents
// 6r-1, 3, 2, 2, 2.
func TestBrieskorn(t *testing.T) {
	for r := 1; r <= 28; r++ {
		a, sign := 6*r-1, 0
		for i := 1; i <= 2; i++ {
			for l := 1; l < a; l++ {
				if (9*a+2*a*i+6*l)%(12*a) < 6*a {
					sign++
				} else {
					sign--
				}
			}
		}
		if sign != 8*r {
			t.Error(r, sign)
		}
	}
}

type quat [4]float64

func (a quat) times(b quat) quat {
	return quat{
		a[0]*b[0] - a[1]*b[1] - a[2]*b[2] - a[3]*b[3],
		a[0]*b[1] + a[1]*b[0] + a[2]*b[3] - a[3]*b[2],
		a[0]*b[2] - a[1]*b[3] + a[2]*b[0] + a[3]*b[1],
		a[0]*b[3] + a[1]*b[2] - a[2]*b[1] + a[3]*b[0]}
}

func (a quat) scale(t float64) quat {
	return quat{t * a[0], t * a[1], t * a[2], t * a[3]}
}

func (a quat) norm() float64 {
	return math.Sqrt(a[0]*a[0] + a[1]*a[1] + a[2]*a[2] + a[3]*a[3])
}

func (a quat) inverse() quat {
	n := a.norm()
	return quat{a[0], -a[1], -a[2], -a[3]}.scale(1 / (n * n))
}

func (a quat) power(n int) quat {
	if n < 0 {
		return a.inverse().power(-n)
	}
	p := quat{1}
	for ; n > 0; n-- {
		p = p.times(a)
	}
	return p
}

// TestFunction compares the two formulas for the function with two critical
// points at random points of the overlap.
func TestFunction(t *testing.T) {
	r := rand.New(rand.NewSource(10))
	random := func() quat {
		return quat{r.NormFloat64(), r.NormFloat64(), r.NormFloat64(), r.NormFloat64()}
	}
	height := func(re, n float64) float64 { return re / math.Sqrt(1+n*n) }
	for range 1000 {
		u, v := random(), random()
		v = v.scale(1 / v.norm())
		h := r.Intn(11) - 5
		u1 := u.scale(1 / (u.norm() * u.norm()))
		v1 := u.power(h).times(v).times(u.power(1 - h)).scale(1 / u.norm())
		u2 := u1.times(v1.inverse())
		if d := height(v[0], u.norm()) - height(u2[0], u2.norm()); math.Abs(d) > 1e-9 {
			t.Fatal(h, u, v, d)
		}
	}
}

func ExampleBounding() {
	w := Bundle(5)
	m, ok := w.Mod28()
	fmt.Println(w.P1Square, w.Signature, w.Mod7(), m, ok)
	// Output: 324 1 3 10 true
}
