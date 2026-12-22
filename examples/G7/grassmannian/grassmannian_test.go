package grassmannian

import (
	"fmt"
	"math"
	"math/bits"
	"math/rand/v2"
	"slices"
	"testing"
)

func TestJoinAndLine(t *testing.T) {
	const p = 101
	q := Join(Vec{1, 0, 2, 3}, Vec{0, 1, 4, 5}, p)
	want := Plucker{1, 4, 5, p - 2, p - 3, p - 2}
	if q != want {
		t.Fatalf("Join = %v, want %v", q, want)
	}
	if Q(q, p) != 0 {
		t.Error("the Plücker relation fails")
	}
	u, v, ok := Line(q, p)
	if !ok || u != (Vec{0, 1, 4, 5}) || v != (Vec{p - 1, 0, p - 2, p - 3}) {
		t.Errorf("Line = %v, %v, %v", u, v, ok)
	}
	if _, _, ok := Line(Plucker{1, 0, 0, 0, 0, 1}, p); ok {
		t.Error("a line for a point outside the Klein quadric")
	}
	if _, _, ok := Line(Plucker{}, p); ok {
		t.Error("a line for the vector 0")
	}
}

// All points of P^5 over F_p on the quadric Q = 0 are lines, and Line and Join
// are inverse to each other.
func TestNumberOfLines(t *testing.T) {
	for p, want := range map[int]int{2: 35, 3: 130, 5: 806, 7: 2850} {
		lines := Lines(p)
		if len(lines) != want || want != (p*p+1)*(p*p+p+1) {
			t.Errorf("p = %d: %d lines, want %d", p, len(lines), want)
		}
		for _, q := range lines {
			u, v, ok := Line(q, p)
			if !ok || Normalize(Join(u, v, p), p) != q {
				t.Fatalf("p = %d: the line %v does not come back", p, q)
			}
		}
		zeros := 0
		total := p * p * p * p * p * p
		for n := 1; n < total; n++ {
			var q Plucker
			for i, m := 0, n; i < 6; i, m = i+1, m/p {
				q[i] = m % p
			}
			if Q(q, p) == 0 {
				zeros++
			}
		}
		if zeros != want*(p-1) {
			t.Errorf("p = %d: %d zeros of Q", p, zeros)
		}
	}
}

// The sum of q^d(I) over the Schubert cells is the product formula for the
// number of the r-dimensional subspaces of F_q^n.
func TestCells(t *testing.T) {
	pow := func(q, e int) int {
		s := 1
		for range e {
			s *= q
		}
		return s
	}
	for _, c := range []struct{ r, n, q, want int }{
		{2, 4, 2, 35}, {2, 4, 3, 130}, {2, 4, 4, 357}, {2, 4, 5, 806}, {2, 4, 7, 2850}, {2, 5, 2, 155},
	} {
		sum := 0
		for set := range 1 << c.n {
			if bits.OnesCount(uint(set)) != c.r {
				continue
			}
			d := 0 // the pairs i < j with i in the set and j not in it
			for j := range c.n {
				if set>>j&1 == 0 {
					d += bits.OnesCount(uint(set & (1<<j - 1)))
				}
			}
			sum += pow(c.q, d)
		}
		num, den := 1, 1
		for i := range c.r {
			num *= pow(c.q, c.n) - pow(c.q, i)
			den *= pow(c.q, c.r) - pow(c.q, i)
		}
		if sum != c.want || num != c.want*den {
			t.Errorf("Gr(%d, %d) over F_%d: %d by cells, %d/%d by bases, want %d", c.r, c.n, c.q, sum, num, den, c.want)
		}
	}
	// A plane of F_2^5 is a set {u, v, u+v} of three vectors that are not 0.
	planes := map[[3]int]bool{}
	for u := 1; u < 32; u++ {
		for v := 1; v < u; v++ {
			w := [3]int{u, v, u ^ v}
			slices.Sort(w[:])
			planes[w] = true
		}
	}
	if len(planes) != 155 {
		t.Errorf("%d planes in F_2^5, want 155", len(planes))
	}
}

func TestGoldenRatio(t *testing.T) {
	for p, want := range map[int]int{2: 0, 3: 0, 5: 1, 11: 2} {
		lines, infinite := Transversals(Model(1, 1, 1, 0, p), p)
		if infinite || len(lines) != want {
			t.Errorf("p = %d: %v, %v, want %d lines", p, lines, infinite, want)
		}
	}
	// Over F_11 the eigenvalues are 8 and 4. The line T_a for a = (l, 1) goes
	// through [l : 1 : 0 : 0] and [0 : 0 : l : 1].
	lines, _ := Transversals(Model(1, 1, 1, 0, 11), 11)
	for _, l := range []int{8, 4} {
		q := Normalize(Join(Vec{l, 1, 0, 0}, Vec{0, 0, l, 1}, 11), 11)
		if !slices.Contains(lines, q) {
			t.Errorf("the line for the eigenvalue %d is missing", l)
		}
	}
	// Over the real numbers: the point [l*l : l : l : 1] of T_a is on u = Av.
	phi := (1 + math.Sqrt(5)) / 2
	for _, l := range []float64{phi, 1 - phi} {
		if math.Abs(l*l-(l+1)) > 1e-12 {
			t.Errorf("%v is not an eigenvalue", l)
		}
	}
}

// Transversals agrees with a search in the list of all lines.
func TestTransversalsBySearch(t *testing.T) {
	rng := rand.New(rand.NewPCG(7, 10))
	for _, p := range []int{2, 3, 5} {
		all := Lines(p)
		for range 2000 {
			var ls [4]Plucker
			for i := range ls {
				ls[i] = all[rng.IntN(len(all))]
			}
			var want []Plucker
			for _, q := range all {
				if B(ls[0], q, p) == 0 && B(ls[1], q, p) == 0 && B(ls[2], q, p) == 0 && B(ls[3], q, p) == 0 {
					want = append(want, q)
				}
			}
			got, infinite := Transversals(ls, p)
			if infinite {
				continue
			}
			if len(got) != len(want) {
				t.Fatalf("p = %d, %v: %v, want %v", p, ls, got, want)
			}
			for _, q := range got {
				if !slices.Contains(want, q) {
					t.Fatalf("p = %d, %v: the line %v is wrong", p, ls, q)
				}
			}
		}
	}
}

func TestShares(t *testing.T) {
	for _, p := range []int{2, 3, 5, 7, 11} {
		got := AllModels(p)
		want := Tally{
			None:     p * p * (p - 1) * (p - 1) / 2,
			One:      p * (p*p - 1),
			Two:      p * p * (p*p - 1) / 2,
			Infinite: p,
		}
		if got != want {
			t.Errorf("p = %d: %+v, want %+v", p, got, want)
		}
	}
	// The table of shares in the solution of the exercise, in percent: none,
	// one, two, infinitely many. The seeds are fixed.
	for p, want := range map[int]string{
		2:   "0.5 6.6 36.2 56.7",
		3:   "3.2 12.7 55.7 28.4",
		11:  "27.5 8.4 63.0 1.0",
		101: "47.1 0.9 52.0 0.0",
	} {
		const trials = 100000
		c := Random(trials, p, rand.New(rand.NewPCG(10, uint64(p))))
		share := func(n int) float64 { return 100 * float64(n) / trials }
		got := fmt.Sprintf("%.1f %.1f %.1f %.1f", share(c.None), share(c.One), share(c.Two), share(c.Infinite))
		if got != want {
			t.Errorf("p = %d: the shares are %s, want %s", p, got, want)
		}
	}
}
