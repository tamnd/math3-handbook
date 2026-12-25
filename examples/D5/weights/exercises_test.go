package weights

import (
	"fmt"
	"maps"
	"math"
	"math/big"
	"math/bits"
	"math/rand/v2"
	"slices"
	"strconv"
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D5/gf"
)

func ints(s string) (v []int) {
	for _, x := range strings.Split(s, ",") {
		n, _ := strconv.Atoi(strings.TrimSpace(x))
		v = append(v, n)
	}
	return v
}

// The integer parts in the solution of exr:macw-compute, the best upper bounds of the table of A. E. Brouwer (which
// starts at n = 6), and the lengths for which the solution says that both are equal.
var lpTable = []struct {
	d                    int
	floors, best, equals string
}{
	{4, "2,2,4,8,16,25,42,85,170,292,512,1024,2048,3640,6553,13107,26214,47662,87381,174762,349525",
		"4,8,16,20,40,72,144,256,512,1024,2048,3276,6551,13102,26168,43688,87333,172361,344308", "6,7,8,14,15,16"},
	{6, "2,2,3,4,6,12,24,40,64,128,256,425,682,1289,2373,4443,7723,13775,24107",
		"2,2,2,4,6,12,24,32,64,128,256,340,673,1237,2279,4096,6941,13674,24106", "6,7,9,10,11,12,14,15,16"},
	{8, "2,2,2,3,4,5,8,16,32,50,81,145,290,571,1024,2048,4096",
		"1,1,2,2,2,2,4,4,8,16,32,36,64,128,256,512,1024,2048,4096", "8,9,10,12,14,15,16,22,23,24"},
}

func TestComputeTable(t *testing.T) {
	for _, row := range lpTable {
		var floors, equals []int
		best := ints(row.best)
		for n := row.d; n <= 24; n++ {
			v := int(Floor(lp(t, n, 2, row.d)).Int64())
			floors = append(floors, v)
			if n >= 6 {
				if v < best[n-6] {
					t.Errorf("n=%d d=%d: %d is less than the table", n, row.d, v)
				}
				if v == best[n-6] {
					equals = append(equals, n)
				}
			}
		}
		if !slices.Equal(floors, ints(row.floors)) || !slices.Equal(equals, ints(row.equals)) {
			t.Errorf("d=%d: %v, equal at %v", row.d, floors, equals)
		}
	}
	for d, want := range map[[2]int]string{{8, 4}: "16", {9, 4}: "128/5", {13, 6}: "40", {17, 8}: "2688/53", {20, 8}: "10752/37", {24, 8}: "4096"} {
		if v := lp(t, d[0], 2, d[1]).RatString(); v != want {
			t.Errorf("%v: %s, want %s", d, v, want)
		}
	}
}

// TestBinomialMoments tests eq:macw-binomial-moments for all r, and eq:macw-paper.
func TestBinomialMoments(t *testing.T) {
	for _, c := range []struct {
		a []*big.Int
		q int
	}{{sparse(7, 3, 7, 4, 7, 7, 1), 2}, {sparse(12, 6, 264, 9, 440, 12, 24), 3}, {MDS(7, 3, 8), 8}, {MDS(5, 5, 4), 4}, {sparse(3), 5}, {sparse(6, 1, 3, 2, 3, 3, 1), 2}} {
		n, q := len(c.a)-1, int64(c.q)
		b, ok := Dual(c.a, c.q)
		if !ok {
			t.Fatal(c)
		}
		size := new(big.Int)
		for _, x := range c.a {
			size.Add(size, x)
		}
		for r := 0; r <= n; r++ {
			left, right, l2, r2 := new(big.Int), new(big.Int), new(big.Int), new(big.Int)
			for i, x := range c.a {
				left.Add(left, new(big.Int).Mul(binomial(i, r), x))
				l2.Add(l2, new(big.Int).Mul(binomial(n-i, r), x))
				if i <= r {
					r2.Add(r2, new(big.Int).Mul(binomial(n-i, n-r), b[i]))
				}
			}
			for j := 0; j <= r; j++ {
				x := new(big.Int).Mul(binomial(n-j, r-j), power(int(q-1), r-j))
				x.Mul(x, b[j])
				if j%2 == 1 {
					x.Neg(x)
				}
				right.Add(right, x)
			}
			left.Mul(left, power(c.q, r))
			l2.Mul(l2, power(c.q, r))
			if left.Cmp(right.Mul(right, size)) != 0 || l2.Cmp(r2.Mul(r2, size)) != 0 {
				t.Errorf("n=%d q=%d r=%d: %v %v, %v %v", n, q, r, left, right, l2, r2)
			}
		}
	}
}

func TestSmallExercises(t *testing.T) {
	for _, c := range []struct {
		a    []*big.Int
		q    int
		want string
	}{
		{big64([]int{1, 0, 0, 1}), 2, "[1 0 3 0]"}, {big64([]int{1, 0, 0, 2}), 3, "[1 0 6 2]"},
		{big64([]int{1, 0, 0, 0, 1}), 2, "[1 0 6 0 1]"}, {big64([]int{1, 0, 2, 0, 1}), 2, "[1 0 2 0 1]"},
		{sparse(23, 8, 506, 12, 1288, 16, 253), 2, fmt.Sprint(sparse(23, 7, 253, 8, 506, 11, 1288, 12, 1288, 15, 506, 16, 253, 23, 1))},
		{sparse(11, 6, 132, 9, 110), 3, fmt.Sprint(sparse(11, 5, 132, 6, 132, 8, 330, 9, 110, 11, 24))},
	} {
		if b, ok := Dual(c.a, c.q); !ok || fmt.Sprint(b) != c.want {
			t.Errorf("%v: %v", c.a, b)
		}
	}
	if _, ok := Dual(big64([]int{1, 0, 0, 3, 0}), 2); ok {
		t.Error("0, 3, 3, 3 is possible")
	}
	if k := Krawtchouk(4, 2)[2]; fmt.Sprint(k) != "[6 0 -2 0 6]" {
		t.Error(k)
	}
	if p := Undetected(sparse(4, 2, 6, 4, 1), 0.5); p != 7.0/16 {
		t.Error(p)
	}
	h, _ := Dual(sparse(127, 64, 127), 2)
	p := 0.001
	x, y := Undetected(h, p), (1+127*math.Pow(1-2*p, 64))/128-math.Pow(1-p, 127)
	if h[3].Int64() != 2667 || math.Abs(x-y) > 1e-12 || math.Abs(x-2.43e-6) > 1e-8 || math.Abs(1-math.Pow(1-p, 127)-0.119) > 5e-4 {
		t.Error(h[3], x, y)
	}
}

// TestCoset tests eq:macw-coset for random binary codes at integer points (x, y).
func TestCoset(t *testing.T) {
	rng := rand.New(rand.NewPCG(1, 2))
	pow := func(x, e int) int { return int(power(x, e).Int64()) }
	const n = 7
	for range 100 {
		g, b := make([]uint, rng.IntN(5)), rng.UintN(1<<n)
		for i := range g {
			g[i] = rng.UintN(1 << n)
		}
		code := map[uint]bool{0: true}
		for _, r := range g {
			for w := range maps.Clone(code) {
				code[w^r] = true
			}
		}
		x, y := rng.IntN(7)-3, rng.IntN(7)-3
		left, right, dual := 0, 0, 0
		for u := range code {
			w := bits.OnesCount(u ^ b)
			left += pow(x, n-w) * pow(y, w)
		}
	words:
		for v := range uint(1 << n) {
			for _, r := range g {
				if bits.OnesCount(v&r)%2 == 1 {
					continue words
				}
			}
			dual++
			w := bits.OnesCount(v)
			right += (1 - 2*(bits.OnesCount(v&b)%2)) * pow(x+y, n-w) * pow(x-y, w)
		}
		if left*dual != right {
			t.Fatal(g, b, x, y, left, right, dual)
		}
	}
}

// TestSymmetryAndHalf tests K_k(n) and the symmetry for q = 2, the certificate for n = 2d, and the polynomial L_2 for
// n = 90 of the solution of exr:macw-lloyd.
func TestSymmetryAndHalf(t *testing.T) {
	for n := 1; n <= 12; n++ {
		for q := 2; q <= 5; q++ {
			for k, row := range Krawtchouk(n, q) {
				s := big.NewInt(int64(1 - 2*(k%2)))
				if row[n].Cmp(new(big.Int).Mul(s, binomial(n, k))) != 0 {
					t.Error(n, q, k)
				}
				for i := range row {
					if q == 2 && row[n-i].Cmp(new(big.Int).Mul(s, row[i])) != 0 {
						t.Error(n, k, i)
					}
				}
			}
		}
	}
	for d := 1; d <= 12; d++ {
		y := make([]*big.Rat, 2*d+1)
		for k := range y {
			y[k] = new(big.Rat)
		}
		y[0].SetInt64(1)
		y[1].SetInt64(1)
		y[2].SetFrac64(1, int64(d))
		dist := Distances(2*d, 3, d) // all distances from d on
		if b, ok := Certify(2*d, 2, dist, y); !ok || b.Cmp(big.NewRat(int64(4*d), 1)) != 0 {
			t.Error(d, b, ok)
		}
	}
	for x := 1; x <= 90; x++ {
		v := Lloyd(90, 2, 2, x)
		if v.Int64() != int64(2*(x*x-91*x+2048)) || v.Sign() == 0 {
			t.Error(x, v)
		}
	}
}

// TestTernary tests the steps of exr:macw-ternary: the coefficient in the solution is positive without its sign, and it
// is the number of words of weight 3m+3 of the weight enumerator with A_3 = ... = A_3m = 0.
func TestTernary(t *testing.T) {
	psi, eta := integers(1, 8), integers(0, 1, -3, 3, -1)
	for N := 1; N <= 30; N++ {
		m, v := N/3, N%3
		term := func(j int) []*big.Int {
			a := integers(1)
			for range N - 3*j {
				a = product(a, psi)
			}
			for range j {
				a = product(a, eta)
			}
			return a
		}
		sum := make([]*big.Int, N+m+2)
		for i := range sum {
			sum[i] = new(big.Int)
		}
		for j := range m + 1 {
			c := new(big.Int).Neg(sum[j])
			if j == 0 {
				c.SetInt64(1)
			}
			for i, x := range term(j) {
				sum[i].Add(sum[i], new(big.Int).Mul(c, x))
			}
		}
		f := integers(8)
		for range 2 - v {
			f = product(f, psi)
		}
		c := new(big.Int)
		for i, x := range f {
			if i <= m { // [z^(m-i)] (1-z)^(-3m-3)
				c.Add(c, new(big.Int).Mul(x, binomial(3*m+2+m-i, m-i)))
			}
		}
		r := new(big.Rat).SetFrac(c.Mul(c, big.NewInt(int64(N))), big.NewInt(int64(m+1)))
		if c.Sign() <= 0 || r.Cmp(new(big.Rat).SetInt(sum[m+1])) != 0 {
			t.Errorf("n=%d: %v, enumerator %v", 4*N, r, sum[m+1])
		}
		if N == 3 && sum[2].Int64() != 264 {
			t.Error(sum)
		}
	}
}

// TestMDSLength tests the formula for A_(d+1) of exr:macw-mds-length, and the constant weight of simplex codes.
func TestMDSLength(t *testing.T) {
	for q := 2; q <= 9; q++ {
		for n := 2; n <= 12; n++ {
			for k := 2; k <= n; k++ {
				d := n - k + 1
				want := new(big.Int).Mul(binomial(n, d+1), big.NewInt(int64((q-1)*(q-d))))
				if x := MDS(n, k, q)[d+1]; x.Cmp(want) != 0 {
					t.Error(q, n, k, x)
				}
			}
		}
	}
	a := Distribution(gf.Prime(3), [][]int{{1, 0, 1, 1}, {0, 1, 1, 2}}, 3)
	if fmt.Sprint(a) != "[1 0 0 8 0]" {
		t.Error(a)
	}
}
