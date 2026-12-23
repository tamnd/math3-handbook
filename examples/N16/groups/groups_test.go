package groups

import (
	"math"
	"math/big"
	"math/bits"
	"slices"
	"testing"
)

// All random bits below come from Bits(12): the seed is the number of the
// chapter.
const seed = 12

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v within %v", name, got, want, tol)
	}
}

// share returns |gB sym B|/|B|, which is twice the number of the points that
// leave B, divided by the number of the points of B.
func share(out, size int) *big.Rat { return big.NewRat(int64(2*out), int64(size)) }

func TestFreeGroup(t *testing.T) {
	size, out := BallGrowth("", FreeMul, []string{"a", "A", "b", "B"}, 5)
	if !slices.Equal(size, []int{1, 5, 17, 53, 161, 485}) {
		t.Errorf("sizes %v", size)
	}
	want := []*big.Rat{big.NewRat(2, 1), big.NewRat(6, 5), big.NewRat(18, 17), big.NewRat(54, 53), big.NewRat(162, 161), big.NewRat(486, 485)}
	for n := range size {
		for _, c := range out[n] {
			if share(c, size[n]).Cmp(want[n]) != 0 {
				t.Errorf("radius %d: %v", n, share(c, size[n]))
			}
		}
	}
}

func TestPlane(t *testing.T) {
	mul := func(a, b [2]int) [2]int { return [2]int{a[0] + b[0], a[1] + b[1]} }
	size, out := BallGrowth([2]int{}, mul, [][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}, 12)
	for n := range size {
		if size[n] != 2*n*n+2*n+1 {
			t.Errorf("radius %d: %d points", n, size[n])
		}
		for _, c := range out[n] {
			if c != 2*n+1 {
				t.Errorf("radius %d: %d points leave", n, c)
			}
		}
	}
	// The squares: a step (1, 0) moves the share 2/n, a step (1, 1) the
	// share 2(2n-1)/n^2.
	for n := 1; n <= 20; n++ {
		one, two := 0, 0
		for x := range n {
			for y := range n {
				if x+1 >= n {
					one++
				}
				if x+1 >= n || y+1 >= n {
					two++
				}
			}
		}
		if share(one, n*n).Cmp(big.NewRat(2, int64(n))) != 0 || two != 2*n-1 {
			t.Errorf("square %d: %d %d", n, one, two)
		}
	}
}

func TestLamplighterBalls(t *testing.T) {
	size, out := BallGrowth(Lamp{}, LampMul, LampGens(), 12)
	if !slices.Equal(size, []int{1, 4, 10, 22, 44, 84, 155, 278, 490, 850, 1457, 2474, 4167}) {
		t.Errorf("sizes %v", size)
	}
	leave := []int{1, 2, 4, 8, 14, 26, 45, 78, 134, 226, 381, 636, 1057}
	for n := range size {
		for _, c := range out[n] {
			if c != leave[n] {
				t.Errorf("radius %d: %v", n, out[n])
			}
		}
		t.Logf("%d %d %v", n, size[n], share(out[n][0], size[n]))
	}
	near(t, "share for radius 12", 2*1057.0/4167, 0.5073, 0.00005)
}

// TestLamplighterFolner checks the sets of the pairs (A, k) with -n < k <= 0
// and A in [k, k+n).
func TestLamplighterFolner(t *testing.T) {
	for n := 1; n <= 8; n++ {
		set := map[Lamp]bool{}
		for k := -n + 1; k <= 0; k++ {
			for m := uint64(0); m < 1<<n; m++ {
				set[Lamp{m << (k + 32), k}] = true
			}
		}
		if len(set) != n<<n {
			t.Fatalf("n = %d: %d elements", n, len(set))
		}
		for i, g := range LampGens() {
			c := 0
			for x := range set {
				if !set[LampMul(g, x)] {
					c++
				}
			}
			want := big.NewRat(2, int64(n))
			if i == 2 {
				want = new(big.Rat)
			}
			if share(c, len(set)).Cmp(want) != 0 {
				t.Errorf("n = %d, generator %d: %v", n, i, share(c, len(set)))
			}
		}
	}
}

func TestLedrappier(t *testing.T) {
	const n = 65
	next := Bits(seed)
	bottom, right := make([]int, n), make([]int, n-1)
	for i := range bottom {
		bottom[i] = next()
	}
	for j := range right {
		right[j] = next()
	}
	x := Ledrappier(bottom, right)
	for s := 1; s <= 64; s *= 2 {
		for j := 0; j+s < n; j++ {
			for i := 0; i+s < n; i++ {
				if x[j][i]^x[j][i+s]^x[j+s][i] != 0 {
					t.Errorf("side %d, place (%d, %d)", s, i, j)
				}
			}
		}
	}
}

// TestLedrappierPatterns counts the patterns on a square, and the patterns
// that are 0 at the corners of a triangle of side 1 and 2.
func TestLedrappierPatterns(t *testing.T) {
	for n := 1; n <= 4; n++ {
		all, corners := 0, map[int]int{}
		for m := range 1 << (n * n) {
			at := func(i, j int) int { return m >> (i + n*j) & 1 }
			ok := true
			for j := 0; j+1 < n; j++ {
				for i := 0; i+1 < n; i++ {
					ok = ok && at(i, j)^at(i+1, j)^at(i, j+1) == 0
				}
			}
			if !ok {
				continue
			}
			all++
			for s := 1; s < n; s++ {
				if at(0, 0)+at(s, 0)+at(0, s) == 0 {
					corners[s]++
				}
			}
		}
		if all != 1<<(2*n-1) {
			t.Errorf("n = %d: %d patterns", n, all)
		}
		// A quarter for the sides 1 and 2, an eighth for the side 3.
		for s, c := range corners {
			want := map[int]int{1: 4, 2: 4, 3: 8}[s]
			if c*want != all {
				t.Errorf("n = %d, side %d: %d of %d", n, s, c, all)
			}
		}
	}
}

func TestSquareAverages(t *testing.T) {
	const n = 1024
	next := Bits(seed)
	c := make([][]int, n)
	for j := range c {
		c[j] = make([]int, n)
		for i := range c[j] {
			c[j][i] = next()
		}
	}
	s := SumTable(c)
	sums := map[int]int{4: 8, 8: 29, 16: 119, 32: 497, 64: 2080, 128: 8213, 256: 32790, 512: 131030, 1024: 524114}
	for m, want := range sums {
		if s[m][m] != want {
			t.Errorf("side %d: %d, want %d", m, s[m][m], want)
		}
		// Five standard deviations of the average of m^2 fair bits.
		near(t, "average", float64(s[m][m])/float64(m*m), 0.5, 2.5/float64(m))
	}
	direct := 0
	for j := range 37 {
		for i := range 91 {
			direct += c[j][i]
		}
	}
	if s[37][91] != direct {
		t.Errorf("table %d, direct %d", s[37][91], direct)
	}
}

// TestBadSequence follows the intervals of the lengths [log2 n] + 1, one
// after the other from 0 on, for one sequence of fair bits.
func TestBadSequence(t *testing.T) {
	next := Bits(seed)
	start := 0
	var starts, ones, zeros []int
	n := 1
	for {
		l := bits.Len(uint(n))
		if start+l > 200000 {
			break
		}
		starts = append(starts, start)
		sum := 0
		for range l {
			sum += next()
		}
		if sum == l {
			ones = append(ones, n)
		}
		if sum == 0 {
			zeros = append(zeros, n)
		}
		start += l
		n++
	}
	if !slices.Equal(starts[:8], []int{0, 1, 3, 5, 8, 11, 14, 17}) || n-1 != 15454 {
		t.Errorf("starts %v, %d intervals", starts[:8], n-1)
	}
	if !slices.Equal(ones, []int{1, 3, 8, 12, 132, 470, 489, 4053}) {
		t.Errorf("ones %v", ones)
	}
	if !slices.Equal(zeros, []int{10, 20, 34, 463, 1929, 14717}) {
		t.Errorf("zeros %v", zeros)
	}
}

// TestNotTempered checks that the differences F_n - F_k with k < n fill the
// interval [n, n^2+n) for F_n = [n^2, n^2+n].
func TestNotTempered(t *testing.T) {
	for n := 2; n <= 60; n++ {
		seen := map[int]bool{}
		for k := 1; k < n; k++ {
			for d := n*n - k*k - k; d <= n*n+n-k*k; d++ {
				seen[d] = true
			}
		}
		if len(seen) != n*n || !seen[n] || !seen[n*n+n-1] {
			t.Errorf("n = %d: %d differences", n, len(seen))
		}
	}
}
