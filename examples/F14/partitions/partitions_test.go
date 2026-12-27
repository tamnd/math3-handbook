package partitions

import (
	"math/big"
	"slices"
	"testing"
)

func rat(a, b int64) *big.Rat { return big.NewRat(a, b) }

// Section 12.2: the traces of the permutations of n factors.
func TestCycles(t *testing.T) {
	want := map[int][]int{2: {0, 1, 1}, 3: {0, 2, 3, 1}, 4: {0, 6, 11, 6, 1}}
	for n, w := range want {
		got := make([]int, n+1)
		for _, p := range Perms(n) {
			got[Cycles(p)]++
			// The trace of the diagram that joins i to w(i) has one factor for
			// each cycle.
			label := make([]int, 2*n)
			for i := range n {
				label[i], label[n+p[i]] = i, i
			}
			if c := New(n, n, label...).Loops(); c != Cycles(p) {
				t.Errorf("%v: %d loops and %d cycles", p, c, Cycles(p))
			}
		}
		if !slices.Equal(got, w) {
			t.Errorf("n=%d: %v, want %v", n, got, w)
		}
	}
}

// Section 12.3: the sum of t^cyc(w) w is the product of the t+J_i.
func TestJucysMurphy(t *testing.T) {
	const n, x = 5, 7
	index := map[[n]int]int{}
	perms := Perms(n)
	for i, w := range perms {
		index[[n]int(w)] = i
	}
	sum := make([]int, len(perms))
	id := [n]int{0, 1, 2, 3, 4}
	sum[index[id]] = 1
	for k := range n {
		next := make([]int, len(perms))
		for i, w := range perms {
			next[i] += x * sum[i]
			for j := range k {
				v := [n]int(w) // w composed with the transposition (j k) before it
				v[j], v[k] = v[k], v[j]
				next[index[v]] += sum[i]
			}
		}
		sum = next
	}
	for i, w := range perms {
		want := 1
		for range Cycles(w) {
			want *= x
		}
		if sum[i] != want {
			t.Fatalf("%v: %d, want %d", w, sum[i], want)
		}
	}
}

func TestDimensions(t *testing.T) {
	for _, c := range []struct {
		t    *big.Rat
		want []*big.Rat
	}{
		{rat(2, 1), []*big.Rat{rat(4, 1), rat(2, 1), rat(0, 1)}},
		{rat(-1, 1), []*big.Rat{rat(0, 1), rat(0, 1), rat(-1, 1)}},
		{rat(1, 2), []*big.Rat{rat(5, 16), rat(-1, 8), rat(1, 16)}},
		{rat(4, 1), []*big.Rat{rat(20, 1), rat(20, 1), rat(4, 1)}},
	} {
		for i, s := range Shapes(3) {
			if got := Dim(s, c.t); got.Cmp(c.want[i]) != 0 {
				t.Errorf("t=%v, shape %v: %v, want %v", c.t, s, got, c.want[i])
			}
		}
	}
	// The sum of f dim S over the shapes is t^n, and the sum of f² is n!.
	for n := 1; n <= 8; n++ {
		x, fact := rat(-7, 3), rat(1, 1)
		sum, squares := new(big.Rat), new(big.Rat)
		for _, s := range Shapes(n) {
			f := rat(Tableaux(s), 1)
			sum.Add(sum, new(big.Rat).Mul(f, Dim(s, x)))
			squares.Add(squares, new(big.Rat).Mul(f, f))
		}
		for k := range n {
			fact.Mul(fact, rat(int64(k+1), 1))
		}
		if sum.Cmp(power(x, n)) != 0 || squares.Cmp(fact) != 0 {
			t.Errorf("n=%d: %v and %v", n, sum, squares)
		}
	}
}

// Section 12.4: the first n with n! > N^{2n}.
func TestGrowth(t *testing.T) {
	for _, c := range [][2]int64{{2, 9}, {3, 22}} {
		fact, pow := rat(1, 1), rat(1, 1)
		var n int64
		for n = 0; fact.Cmp(pow) <= 0; {
			n++
			fact.Mul(fact, rat(n, 1))
			pow.Mul(pow, rat(c[0]*c[0], 1))
		}
		if n != c[1] {
			t.Errorf("N=%d: n=%d, want %d", c[0], n, c[1])
		}
	}
}

// Section 12.6: composition is composition of matrices, and the ranks.
func TestPartitionFunctor(t *testing.T) {
	for n := 1; n <= 3; n++ {
		up, mid, down := Colorings(2, n), Colorings(1, n), Colorings(2, n)
		for _, b := range All(2, 1) {
			for _, a := range All(1, 2) {
				ab, lost := Mul(a, b)
				for _, x := range up {
					for _, z := range down {
						var sum int64
						for _, y := range mid {
							sum += b.Entry(slices.Concat(x, y)) * a.Entry(slices.Concat(y, z))
						}
						want := ab.Entry(slices.Concat(x, z))
						for range lost {
							want *= int64(n)
						}
						if sum != want {
							t.Fatalf("n=%d, %v after %v: %d, want %d", n, a, b, sum, want)
						}
					}
				}
			}
		}
	}
	if got := len(All(4, 0)); got != 15 {
		t.Errorf("%d partitions of 4 points", got)
	}
	for n, want := range []int{0, 1, 8, 14, 15, 15} {
		if got := Rank(4, n); got != want {
			t.Errorf("n=%d: rank %d, want %d", n, got, want)
		}
	}
	atMost3 := 0
	for _, d := range All(6, 0) {
		if d.Blocks() <= 3 {
			atMost3++
		}
	}
	if got := Rank(6, 3); atMost3 != 122 || got != 122 {
		t.Errorf("6 points: %d partitions with at most 3 blocks, rank %d", atMost3, got)
	}
}

// Section 12.7: the pairing by the trace has the kernel of the functor to
// representations of S_n, and no kernel for t = 1/2.
func TestNegligible(t *testing.T) {
	for n, want := range []int{1, 1, 8, 14, 15} {
		if got := GramRank(2, rat(int64(n), 1)); n > 0 && got != want {
			t.Errorf("t=%d: rank %d, want %d", n, got, want)
		}
	}
	for _, x := range []*big.Rat{rat(1, 2), rat(-1, 1), rat(7, 3)} {
		if got := GramRank(2, x); got != 15 {
			t.Errorf("t=%v: rank %d", x, got)
		}
	}
}

func TestJordan(t *testing.T) {
	for _, c := range []struct {
		p, r, s int
		want    []int
	}{
		{2, 2, 2, []int{2, 2}},
		{3, 2, 2, []int{1, 3}},
		{3, 2, 3, []int{3, 3}},
		{5, 2, 2, []int{1, 3}},
		{5, 2, 3, []int{2, 4}},
		{5, 2, 4, []int{3, 5}},
		{5, 3, 3, []int{1, 3, 5}},
		{5, 3, 4, []int{2, 5, 5}},
		{5, 4, 4, []int{1, 5, 5, 5}},
	} {
		if got := Jordan(c.p, c.r, c.s); !slices.Equal(got, c.want) {
			t.Errorf("p=%d: J%d⊗J%d is %v, want %v", c.p, c.r, c.s, got, c.want)
		}
	}
	// The rule of the products in the Verlinde category.
	for _, p := range []int{2, 3, 5, 7} {
		for r := 1; r < p; r++ {
			for s := 1; s < p; s++ {
				var want []int
				for i := 1; i <= min(r, s, p-r, p-s); i++ {
					want = append(want, max(r-s, s-r)+2*i-1)
				}
				if got := Kept(p, r, s); !slices.Equal(got, want) {
					t.Errorf("p=%d: L%d⊗L%d is %v, want %v", p, r, s, got, want)
				}
			}
		}
	}
}
