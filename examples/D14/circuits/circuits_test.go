package circuits

import (
	"math/big"
	"math/rand/v2"
	"slices"
	"testing"
)

// inputs calls f with each word of n bits. The first bit is the highest digit of i.
func inputs(n int, f func(i int, x []bool)) {
	x := make([]bool, n)
	for i := range 1 << n {
		for j := range x {
			x[j] = i>>(n-1-j)&1 == 1
		}
		f(i, x)
	}
}

func TestLeast(t *testing.T) {
	size := Least(4)
	if got := Counts(size); !slices.Equal(got, []int{5, 33, 114, 80, 24}) {
		t.Fatalf("functions with 0, 1, 2, 3, 4 gates: %v", got)
	}
	maj := X1&X2 | X2&X3 | X1&X3
	if size[maj] != 4 || size[X1^X2^X3] != 2 {
		t.Fatalf("majority %d, parity %d", size[maj], size[X1^X2^X3])
	}
	two := make([]int, 2) // the 16 functions of the first two variables
	for o := range Op(16) {
		two[size[combine(o, X1, X2)]]++
	}
	if !slices.Equal(two, []int{4, 12}) {
		t.Fatalf("functions of two variables with 0 and 1 gates: %v", two)
	}
}

func TestFormulas(t *testing.T) {
	var all, plain []Op
	for o := range Op(16) {
		all = append(all, o)
		if o != Xor && o != Iff {
			plain = append(plain, o)
		}
	}
	if Formulas(all) != Least(4) {
		t.Fatal("a formula needs more gates than a circuit")
	}
	form := Formulas(plain)
	if got := Counts(form); !slices.Equal(got, []int{5, 27, 64, 30, 80, 32, 0, 16, 0, 2}) {
		t.Fatalf("formulas without the parity of two bits: %v", got)
	}
	if n := form[X1^X2^X3]; n != 9 {
		t.Fatalf("parity: %d", n)
	}
}

func TestMajorityAndAdder(t *testing.T) {
	m := Majority()
	inputs(3, func(_ int, x []bool) {
		n := 0
		for _, b := range x {
			if b {
				n++
			}
		}
		if m.Eval(x)[0] != (n >= 2) {
			t.Fatalf("majority of %v", x)
		}
	})
	if len(m.Gates) != 4 || m.Depth() != 3 {
		t.Fatalf("majority: %d gates, depth %d", len(m.Gates), m.Depth())
	}
	for n := 1; n <= 5; n++ {
		c := Adder(n)
		if len(c.Gates) != 5*n-3 {
			t.Fatalf("adder for %d bits: %d gates", n, len(c.Gates))
		}
		inputs(2*n, func(_ int, x []bool) {
			value := func(b []bool) int {
				v := 0
				for i, bit := range b {
					if bit {
						v += 1 << i
					}
				}
				return v
			}
			if value(c.Eval(x)) != value(x[:n])+value(x[n:]) {
				t.Fatalf("n = %d: wrong sum at %v", n, x)
			}
		})
	}
}

func TestFromTable(t *testing.T) {
	r := rand.New(rand.NewPCG(14, 6))
	for _, v := range [][2]int{{2, 0}, {4, 1}, {5, 1}, {8, 2}, {10, 2}} {
		n, k := v[0], v[1]
		table := make([]bool, 1<<n)
		for i := range table {
			table[i] = r.IntN(2) == 1
		}
		c := FromTable(n, k, table)
		inputs(n, func(i int, x []bool) {
			if c.Eval(x)[0] != table[i] {
				t.Fatalf("n = %d, k = %d: wrong value at %d", n, k, i)
			}
		})
		if n*len(c.Gates) >= 13<<n {
			t.Fatalf("n = %d: %d gates", n, len(c.Gates))
		}
	}
}

func TestSequences(t *testing.T) {
	half := new(big.Int).Lsh(big.NewInt(1), 63)
	if s := Sequences(6, 5); s.Cmp(half) >= 0 {
		t.Fatalf("n = 6, 5 gates: %v", s)
	}
	if s := Sequences(6, 5).String(); s != "9471369255321600" {
		t.Fatalf("n = 6, 5 gates: %s", s)
	}
	if s := Sequences(6, 6).String(); s != "25610582466389606400" {
		t.Fatalf("n = 6, 6 gates: %s", s)
	}
	for n := 6; n <= 14; n++ {
		half := new(big.Int).Lsh(big.NewInt(1), 1<<n-1)
		if Sequences(n, 1<<n/(2*n)).Cmp(half) >= 0 {
			t.Fatalf("n = %d: too many circuits", n)
		}
	}
}

func TestBarrington(t *testing.T) {
	if Gamma != Cycle(Perm{0, 2, 1, 4, 3}) {
		t.Fatalf("the commutator is %v", Gamma)
	}
	r := rand.New(rand.NewPCG(14, 8))
	check := func(c *Circuit) {
		p := c.Program(c.Out[0], Alpha)
		if len(p) > 1<<(2*c.Depth()) {
			t.Fatalf("depth %d, length %d", c.Depth(), len(p))
		}
		inputs(c.N, func(_ int, x []bool) {
			want := One
			if c.Eval(x)[0] {
				want = Alpha
			}
			if Run(p, x) != want {
				t.Fatalf("wrong product at %v", x)
			}
		})
	}
	for range 300 {
		check(Random(r, 4, 1+r.IntN(7), false))
		check(Random(r, 4, 1+r.IntN(4), true).WithoutXor())
	}
	// The complete tree of depth 6 with 64 leaves on 8 variables gives 4^6 instructions.
	c := &Circuit{N: 8}
	level := make([]int, 64)
	for i := range level {
		level[i] = c.Input(1 + i%8)
	}
	for d := 0; len(level) > 1; d++ {
		next := make([]int, len(level)/2)
		for i := range next {
			next[i] = c.Add([]Op{And, Or}[d%2], level[2*i], level[2*i+1])
		}
		level = next
	}
	c.Out = level
	if n := len(c.Program(c.Out[0], Alpha)); c.Depth() != 6 || n != 4096 {
		t.Fatalf("depth %d, length %d", c.Depth(), n)
	}
	check(c)
}
