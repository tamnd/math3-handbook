package rs

import (
	"math/rand"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D5/cyclic"
	"github.com/tamnd/math3-handbook/examples/D5/gf"
)

// rank returns the rank of the matrix a over f.
func rank(f *gf.Field, a [][]int) int {
	a = slices.Clone(a)
	for i := range a {
		a[i] = slices.Clone(a[i])
	}
	r := 0
	for c := 0; r < len(a) && c < len(a[0]); c++ {
		i := r
		for i < len(a) && a[i][c] == 0 {
			i++
		}
		if i == len(a) {
			continue
		}
		a[r], a[i] = a[i], a[r]
		inv := f.Inv(a[r][c])
		for i := range a {
			if i == r || a[i][c] == 0 {
				continue
			}
			t := f.Mul(a[i][c], inv)
			for j := range a[i] {
				a[i][j] = f.Sub(a[i][j], f.Mul(t, a[r][j]))
			}
		}
		r++
	}
	return r
}

func weight(c []int) int {
	w := 0
	for _, x := range c {
		if x != 0 {
			w++
		}
	}
	return w
}

// messages calls visit for all the q^k messages.
func messages(q, k int, visit func([]int)) {
	m := make([]int, k)
	for {
		visit(m)
		i := 0
		for i < k && m[i] == q-1 {
			m[i] = 0
			i++
		}
		if i == k {
			return
		}
		m[i]++
	}
}

func dot(f *gf.Field, a, b []int) int {
	s := 0
	for i := range a {
		s = f.Add(s, f.Mul(a[i], b[i]))
	}
	return s
}

func powers(f *gf.Field, alpha, n int) []int {
	a := make([]int, n)
	for i := range a {
		a[i] = f.Pow(alpha, i)
	}
	return a
}

func randomWord(r *rand.Rand, q, n int) []int {
	w := make([]int, n)
	for i := range w {
		w[i] = r.Intn(q)
	}
	return w
}

// TestSmallMDS finds the minimum weight of small Reed-Solomon codes by going through all codewords.
func TestSmallMDS(t *testing.T) {
	for _, q := range []int{2, 3, 4, 5, 7, 8, 9} {
		f := gf.Of(q)
		for n := 1; n <= q; n++ {
			for k := 1; k <= min(n, 4); k++ {
				a := make([]int, n) // the points 0, 1, ..., n-1 of the field
				for i := range a {
					a[i] = i
				}
				least := n + 1
				seen := 0
				messages(q, k, func(m []int) {
					if w := weight(Encode(f, a, Ones(n), m)); w > 0 {
						least = min(least, w)
						seen++
					}
				})
				if least != n-k+1 {
					t.Errorf("RS_%d[%d,%d]: distance %d", q, n, k, least)
				}
			}
		}
	}
}

// TestLine prints the codewords of RS_5[4,2] and their weights, for the exercise.
func TestLine(t *testing.T) {
	f := gf.Of(5)
	count := make([]int, 5)
	messages(5, 2, func(m []int) {
		c := Encode(f, []int{1, 2, 3, 4}, Ones(4), m)
		count[weight(c)]++
		t.Log(m, c)
	})
	t.Log("weights", count)
	if !slices.Equal(count, []int{1, 0, 0, 16, 8}) {
		t.Error("wrong weights")
	}
}

// TestColumns draws 1000 random choices of 5 columns of the generator matrix of RS_16[15,5].
func TestColumns(t *testing.T) {
	f := gf.Of(16)
	g := Matrix(f, powers(f, f.Generator(), 15), Ones(15), 5)
	for _, row := range g {
		logs := make([]int, 15)
		for i, x := range row {
			logs[i] = f.Log(x)
		}
		t.Log(logs)
	}
	r := rand.New(rand.NewSource(1))
	for range 1000 {
		cols := r.Perm(15)[:5]
		sub := make([][]int, 5)
		for i, row := range g {
			for _, c := range cols {
				sub[i] = append(sub[i], row[c])
			}
		}
		if rank(f, sub) != 5 {
			t.Fatal("dependent columns", cols)
		}
	}
}

// TestDual checks the multipliers of the dual code for random points and multipliers, and n = 1, 2 among them.
func TestDual(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for _, q := range []int{2, 3, 4, 5, 7, 8, 9, 16} {
		f := gf.Of(q)
		for range 60 {
			n := 1 + r.Intn(q)
			a := r.Perm(q)[:n]
			v := make([]int, n)
			for i := range v {
				v[i] = 1 + r.Intn(q-1)
			}
			u := DualMultipliers(f, a, v)
			for k := 1; k < n; k++ {
				g, h := Matrix(f, a, v, k), Matrix(f, a, u, n-k)
				if rank(f, g) != k || rank(f, h) != n-k {
					t.Fatal("wrong rank")
				}
				for _, x := range g {
					for _, y := range h {
						if dot(f, x, y) != 0 {
							t.Fatalf("q = %d, n = %d, k = %d: not orthogonal", q, n, k)
						}
					}
				}
			}
			// The scalar product of the two full rows of degree sum n-1 is the coefficient 1.
			if n > 1 && dot(f, Matrix(f, a, v, 1)[0], Matrix(f, a, u, n)[n-1]) != 1 {
				t.Fatal("the coefficient of x^(n-1) is wrong")
			}
		}
	}
	f := gf.Of(5)
	t.Log("points 0, 1, 2, 4 over F_5:", DualMultipliers(f, []int{0, 1, 2, 4}, Ones(4)))
	f = gf.Of(16)
	a := powers(f, f.Generator(), 15)
	if u := DualMultipliers(f, a, Ones(15)); !slices.Equal(u, a) { // u_i = a_i/n and n = 1 in F_16
		t.Error("multipliers of the full length", u)
	}
}

// TestTwoEncoders checks that both encoders give the same code for n = q-1 and every k, and the transform formula.
func TestTwoEncoders(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for _, q := range []int{3, 4, 5, 7, 8, 9, 11, 13, 16} {
		f := gf.Of(q)
		n, alpha := q-1, f.Generator()
		a := powers(f, alpha, n)
		for k := 1; k < n; k++ {
			g := Generator(f, alpha, 1, n-k)
			for range 40 {
				m := randomWord(r, q, k)
				c := Encode(f, a, Ones(n), m)
				if f.PolyMod(c, g).Deg() >= 0 { // the first code lies in the second one, and both have dimension k
					t.Fatalf("q = %d, k = %d: not a multiple of g", q, k)
				}
				w := f.Fourier(c, alpha)
				for j := range w { // V_j = n f_{-j} = -f_{-j}
					i := (n - j) % n
					x := 0
					if i < k {
						x = f.Neg(m[i])
					}
					if w[j] != x {
						t.Fatalf("q = %d: transform at %d is %d, not %d", q, j, w[j], x)
					}
				}
				e := EncodeCyclic(f, alpha, m)
				if !slices.Equal(e[n-k:], m) {
					t.Fatal("not systematic")
				}
				if p := f.Interpolate(a, e); p.Deg() >= k {
					t.Fatal("the cyclic codeword is no evaluation word")
				}
			}
		}
	}
	f := gf.Of(16)
	m := []int{1, 0, 0, 1, 0} // for the text: the message 1 + x^3 in RS_16[15,5]
	t.Log("evaluation", Encode(f, powers(f, f.Generator(), 15), Ones(15), m))
	t.Log("cyclic", EncodeCyclic(f, f.Generator(), m))
	f = gf.Of(5)
	t.Log("F_5, alpha", f.Generator(), "g for k = 2:", Generator(f, f.Generator(), 1, 2))
	t.Log("message 1+3x:", Encode(f, powers(f, f.Generator(), 4), Ones(4), []int{1, 3}), EncodeCyclic(f, f.Generator(), []int{1, 3}))
}

// TestTables prints the defining sets, dimensions and true distances of the binary BCH codes of length 7, 15 and 31.
func TestTables(t *testing.T) {
	type row struct{ delta, k, d int }
	want := map[int][]row{
		7:  {{3, 4, 3}, {5, 1, 7}, {7, 1, 7}},
		15: {{3, 11, 3}, {5, 7, 5}, {7, 5, 7}, {9, 1, 15}, {11, 1, 15}, {13, 1, 15}, {15, 1, 15}},
		31: {{3, 26, 3}, {5, 21, 5}, {7, 16, 7}, {9, 11, 11}, {11, 11, 11}, {13, 6, 15}, {15, 6, 15}, {17, 1, 31}},
	}
	for _, m := range []int{3, 4, 5} {
		f := gf.Of(1 << m)
		n := 1<<m - 1
		for _, w := range want[n] {
			zeros, g := BCH(f, f.Generator(), 2, 1, w.delta)
			odd, even := cyclic.MinWeights(cyclic.Rows(g, n))
			d := odd
			if even > 0 {
				d = min(d, even)
			}
			t.Logf("n=%d delta=%d zeros=%v run=%d g=%v k=%d d=%d", n, w.delta, zeros, Run(zeros, n), g, n-g.Deg(), d)
			if n-g.Deg() != w.k || d != w.d || Run(zeros, n) < w.delta-1 || len(zeros) != g.Deg() {
				t.Errorf("n = %d, delta = %d: k = %d, d = %d", n, w.delta, n-g.Deg(), d)
			}
		}
	}
}

// TestBound compares the run of zeros with the true distance for all binary cyclic codes of six lengths.
func TestBound(t *testing.T) {
	for _, n := range []int{7, 9, 15, 17, 21, 23} {
		equal, total := 0, 0
		for _, c := range cyclic.Codes(2, n) {
			if len(c.Zeros) == n || len(c.Zeros) == 0 {
				continue
			}
			odd, even := cyclic.MinWeights(cyclic.Rows(c.G, n))
			d := odd
			if odd == 0 || even > 0 && even < odd {
				d = even
			}
			total++
			b := Run(c.Zeros, n) + 1
			if b > d {
				t.Errorf("n = %d, zeros %v: bound %d, distance %d", n, c.Zeros, b, d)
			}
			if b == d {
				equal++
			}
			if n == 23 {
				t.Log(c.Zeros, "bound", b, "distance", d)
			}
		}
		t.Logf("n = %d: %d codes, the longest run gives the distance for %d", n, total, equal)
	}
}

// TestHamming checks that delta = 3 gives the Hamming codes, and delta = 2 gives the same codes for q = 2.
func TestHamming(t *testing.T) {
	for m := 2; m <= 6; m++ {
		f := gf.Of(1 << m)
		n := 1<<m - 1
		z, _ := BCH(f, f.Generator(), 2, 1, min(3, n))
		z2, _ := BCH(f, f.Generator(), 2, 1, 2)
		if len(z) != m || !slices.Equal(z, z2) {
			t.Error(m, z)
		}
	}
}

// TestSubfield compares the binary words inside RS_16[15,k] with the BCH code, and Delsarte's theorem by rank.
func TestSubfield(t *testing.T) {
	f := gf.Of(16)
	alpha := f.Generator()
	for k := 1; k < 15; k++ {
		_, g := BCH(f, alpha, 2, 1, 16-k)
		n := 15
		// The binary words in the code, counted from the checks: the rows of H split into 4 binary rows.
		h := Matrix(f, powers(f, alpha, n), powers(f, alpha, n), n-k) // the dual code: exponents 1..n-k
		var bin [][]int
		for _, row := range h {
			for bit := range 4 {
				b := make([]int, n)
				for i, x := range row {
					b[i] = x >> bit & 1
				}
				bin = append(bin, b)
			}
		}
		dim := n - rank(gf.Of(2), bin)
		var traces [][]int // the traces of beta*c for the rows c of h and a basis beta
		for _, row := range h {
			for bit := range 4 {
				b := make([]int, n)
				for i, x := range row {
					b[i] = f.Trace(f.Mul(1<<bit, x), 2)
				}
				traces = append(traces, b)
			}
		}
		if r := rank(gf.Of(2), traces); r != n-dim {
			t.Errorf("k = %d: trace code of dimension %d", k, r)
		}
		t.Logf("k = %d: dimension %d, bound %d", k, dim, n-4*(n-k))
		if dim != n-g.Deg() {
			t.Errorf("k = %d: BCH dimension %d, subfield %d", k, n-g.Deg(), dim)
		}
	}
}

// TestConcat finds the true distance of small concatenated codes by going through all codewords.
func TestConcat(t *testing.T) {
	inner := [][]int{{1, 0, 1}, {0, 1, 1}} // the [3,2,2] code
	f := gf.Of(4)
	for k := 1; k <= 4; k++ {
		least := 99
		messages(4, k, func(m []int) {
			if w := weight(Concat(f, []int{0, 1, 2, 3}, m, inner)); w > 0 {
				least = min(least, w)
			}
		})
		t.Logf("RS_4[4,%d] with [3,2,2]: distance %d, product %d", k, least, 2*(5-k))
		if least < 2*(5-k) {
			t.Error("below the product")
		}
	}
	// RS_8[7,3,5] with the simplex code [7,3,4], and with the trivial code [3,3,1]
	f = gf.Of(8)
	simplex := [][]int{{1, 0, 0, 1, 1, 0, 1}, {0, 1, 0, 1, 0, 1, 1}, {0, 0, 1, 0, 1, 1, 1}}
	trivial := [][]int{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}
	for _, in := range [][][]int{simplex, trivial} {
		for k := 1; k <= 4; k++ {
			count := map[int]int{}
			messages(8, k, func(m []int) { count[weight(Concat(f, powers(f, f.Generator(), 7), m, in))]++ })
			least := 99
			for w := range count {
				if w > 0 {
					least = min(least, w)
				}
			}
			t.Logf("RS_8[7,%d] with inner length %d: distance %d, outer %d", k, len(in[0]), least, 8-k)
		}
	}
}

// TestInterleave sends bursts over 8 interleaved codewords and counts the errors in each word.
func TestInterleave(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	const depth, n = 8, 15
	words := make([][]int, depth)
	for i := range words {
		words[i] = randomWord(r, 16, n)
	}
	sent := Interleave(words)
	for i, w := range Deinterleave(sent, depth) {
		if !slices.Equal(w, words[i]) {
			t.Fatal("not the inverse")
		}
	}
	for b := 1; b <= n; b++ {
		for start := range depth * n { // the burst may pass the end
			y := slices.Clone(sent)
			for j := range depth * b {
				y[(start+j)%len(y)] ^= 1 + r.Intn(15)
			}
			for i, w := range Deinterleave(y, depth) {
				e := 0
				for j := range w {
					if w[j] != words[i][j] {
						e++
					}
				}
				if e != b {
					t.Fatalf("burst %d at %d: %d errors in word %d", depth*b, start, e, i)
				}
			}
		}
	}
}

// TestBytes checks the field of the QR code and the compact disc: x^8 + x^4 + x^3 + x^2 + 1.
func TestBytes(t *testing.T) {
	f, err := gf.New(2, []int{1, 0, 1, 1, 1, 0, 0, 0, 1})
	if err != nil {
		t.Fatal(err)
	}
	if f.Order(2) != 255 {
		t.Error("x has the order", f.Order(2))
	}
	g := Generator(f, 2, 0, 4)
	logs := make([]int, len(g))
	for i, x := range g {
		logs[i] = f.Log(x)
	}
	t.Log("four zeros from 1:", g, "logarithms", logs)
}
