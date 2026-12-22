package cyclic

import (
	"math/rand/v2"
	"reflect"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D5/gf"
	"github.com/tamnd/math3-handbook/examples/D5/golay"
)

var f2 = gf.Prime(2)

func poly(exponents ...int) gf.Poly {
	a := make(gf.Poly, slices.Max(exponents)+1)
	for _, e := range exponents {
		a[e] = 1
	}
	return a
}

// g23 is the generator polynomial of the cyclic Golay code in the text.
var g23 = poly(0, 2, 4, 5, 6, 10, 11)

func TestCodes(t *testing.T) {
	codes := Codes(2, 7)
	if len(codes) != 8 {
		t.Fatalf("%d codes of length 7", len(codes))
	}
	for _, c := range codes {
		if c.G.Deg() != len(c.Zeros) {
			t.Errorf("%v has the zeros %v", c.G, c.Zeros)
		}
		t.Log(c.Zeros, c.G, Dual(f2, c.G, 7), Idempotent(f2, c.G, 7))
	}
	// The number of codes is 2^s, and every generator divides x^n - 1.
	for _, tc := range [][3]int{{2, 1, 1}, {2, 15, 5}, {2, 23, 3}, {3, 8, 5}, {3, 11, 3}, {4, 5, 3}, {3, 13, 5}} {
		q, n, s := tc[0], tc[1], tc[2]
		codes := Codes(q, n)
		if len(codes) != 1<<s {
			t.Errorf("q = %d, n = %d: %d codes", q, n, len(codes))
		}
		if q == 4 { // the subfield with 4 elements lies in the field with 16
			continue
		}
		f := gf.Of(q)
		seen := map[int]bool{}
		for _, c := range codes {
			h := Check(f, c.G, n)
			d := Dual(f, c.G, n)
			if d.Deg() != n-c.G.Deg() || Check(f, d, n).Deg() != c.G.Deg() {
				t.Errorf("dual of %v", c.G)
			}
			if !reflect.DeepEqual(Dual(f, d, n), c.G) {
				t.Errorf("the dual of the dual of %v", c.G)
			}
			if f.PolyMul(c.G, h).Deg() != n {
				t.Errorf("check polynomial of %v", c.G)
			}
			// Each row of the code is orthogonal to each row of the dual.
			for i := range n - c.G.Deg() {
				for j := range n - d.Deg() {
					u, v := Pad(f.PolyMul(poly(i), c.G), n), Pad(f.PolyMul(poly(j), d), n)
					sum := 0
					for l := range n {
						sum = f.Add(sum, f.Mul(u[l], v[l]))
					}
					if sum != 0 {
						t.Errorf("%v and %v are not orthogonal", u, v)
					}
				}
			}
			e := Idempotent(f, c.G, n)
			if !slices.Equal(Mul(f, e, e, n), e) || !slices.Equal(FromIdempotent(f, e, n), c.G) {
				t.Errorf("idempotent of %v: %v", c.G, e)
			}
			key := 0
			for _, z := range c.Zeros {
				key |= 1 << z
			}
			seen[key] = true
		}
		if len(seen) != len(codes) {
			t.Errorf("q = %d, n = %d: equal defining sets", q, n)
		}
	}
}

func TestEncode(t *testing.T) {
	g := poly(0, 1, 3)
	for m := range 16 {
		msg := []int{m & 1, m >> 1 & 1, m >> 2 & 1, m >> 3 & 1}
		c := Encode(f2, g, msg)
		if !slices.Equal(c[3:], msg) || f2.PolyMod(c, g).Deg() >= 0 {
			t.Errorf("%v gives %v", msg, c)
		}
		if f2.PolyMod(Shift(c), g).Deg() >= 0 {
			t.Errorf("the shift of %v", c)
		}
	}
	if c := Encode(f2, g, []int{1, 0, 1, 1}); !slices.Equal(c, []int{1, 0, 0, 1, 0, 1, 1}) {
		t.Errorf("message 1011: %v", c)
	}
	f := gf.Prime(3)
	r := rand.New(rand.NewPCG(1, 2))
	for _, c := range Codes(3, 11) {
		if c.G.Deg() == 0 {
			continue
		}
		msg := make([]int, 11-c.G.Deg())
		for i := range msg {
			msg[i] = r.IntN(3)
		}
		if w := Encode(f, c.G, msg); f.PolyMod(w, c.G).Deg() >= 0 || !slices.Equal(w[c.G.Deg():], msg) {
			t.Errorf("ternary: %v gives %v", msg, w)
		}
	}
}

// TestBursts looks at every cyclic burst of length at most n-k+1 of two codes. Only the shifts of g are missed.
func TestBursts(t *testing.T) {
	for _, tc := range []struct {
		g gf.Poly
		n int
	}{{poly(0, 1, 3), 7}, {poly(0, 1, 4), 15}, {g23, 23}} {
		r, missed := tc.g.Deg(), 0
		for b := 1; b < 2<<r; b += 2 {
			for i := range tc.n {
				e := make([]int, tc.n)
				for j := range r + 1 {
					e[(i+j)%tc.n] = b >> j & 1
				}
				if f2.PolyMod(e, tc.g).Deg() < 0 {
					if missed++; b>>r&1 == 0 {
						t.Errorf("n = %d: burst %b at %d is a codeword", tc.n, b, i)
					}
				}
			}
		}
		if missed != tc.n {
			t.Errorf("n = %d: %d missed", tc.n, missed)
		}
	}
}

// TestGolay checks the divisor of x^23 - 1, the weights, and the permutation to the code of Chapter 3.
func TestGolay(t *testing.T) {
	Check(f2, g23, 23)
	rows := Rows(g23, 23)
	want := golay.BinaryWeights(golay.Golay23(), 23)
	if got := golay.BinaryWeights(rows, 23); !reflect.DeepEqual(got, want) {
		t.Errorf("weights %v", got)
	}
	words := map[uint64]bool{0: true}
	for i := range uint64(1 << 12) {
		w := uint64(0)
		for j, r := range golay.Golay23() {
			if i>>j&1 == 1 {
				w ^= r
			}
		}
		words[w] = true
	}
	for _, r := range rows {
		w := uint64(0)
		for i, to := range toGolay {
			w |= r >> i & 1 << (to - 1)
		}
		if !words[w] {
			t.Errorf("the image of %b is not in the code of Chapter 3", r)
		}
	}
}

// toGolay[i] is the position in the Golay code of Chapter 3, from 1 to 23, of the letter of x^i.
var toGolay = [23]int{1, 2, 3, 4, 5, 12, 17, 21, 19, 18, 14, 10, 16, 22, 20, 9, 7, 15, 8, 6, 13, 11, 23}

func TestTernaryGolay(t *testing.T) {
	f := gf.Prime(3)
	for _, c := range Codes(3, 11) {
		if c.G.Deg() != 5 {
			continue
		}
		var rows [][]int
		for i := range 6 {
			rows = append(rows, Pad(f.PolyMul(poly(i), c.G), 11))
		}
		t.Log(c.Zeros, c.G, golay.Weights(rows, 3))
		if w := golay.Weights(rows, 3); w[5] == 0 || w[1]+w[2]+w[3]+w[4] != 0 {
			t.Errorf("%v has the weights %v", c.G, w)
		}
	}
}

func TestResidue(t *testing.T) {
	for _, tc := range []struct{ p, odd, even int }{
		{7, 3, 4}, {17, 5, 6}, {23, 7, 8}, {31, 7, 8}, {41, 9, 10}, {47, 11, 12},
	} {
		if tc.p > 31 && testing.Short() {
			continue
		}
		first, second := Residue(tc.p)
		for _, g := range []gf.Poly{first, second} {
			if g.Deg() != (tc.p-1)/2 {
				t.Errorf("p = %d: the degree is %d", tc.p, g.Deg())
			}
			odd, even := MinWeights(Rows(g, tc.p))
			t.Log(tc.p, g, odd, even)
			if odd != tc.odd || even != tc.even {
				t.Errorf("p = %d: odd %d, even %d", tc.p, odd, even)
			}
			gleasonPrange(t, g, tc.p)
		}
	}
	first, _ := Residue(23)
	t.Log(first, g23)
}

// gleasonPrange checks that i -> -1/i maps the extended code onto itself. The point at infinity has the number p.
func gleasonPrange(t *testing.T, g gf.Poly, p int) {
	for i := range p - g.Deg() {
		c := append(Pad(f2.PolyMul(poly(i), g), p), 0)
		for _, v := range c[:p] {
			c[p] ^= v
		}
		d := make([]int, p+1)
		for j, v := range c {
			to := 0
			switch j {
			case 0:
				to = p
			case p:
				to = 0
			default:
				for to = 1; to*j%p != p-1; to++ {
				}
			}
			d[to] = v
		}
		sum := 0
		for _, v := range d {
			sum ^= v
		}
		if f2.PolyMod(d[:p], g).Deg() >= 0 || sum != 0 {
			t.Errorf("p = %d: the image of row %d is not in the code", p, i)
		}
	}
}

func BenchmarkResidue47(b *testing.B) {
	g, _ := Residue(47)
	for b.Loop() {
		MinWeights(Rows(g, 47))
	}
}
