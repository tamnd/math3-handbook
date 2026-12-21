package symmetric

import (
	"math/big"
	"slices"
	"testing"
)

func ints(t *testing.T, v []*big.Rat) []int64 {
	t.Helper()
	out := make([]int64, len(v))
	for i, x := range v {
		if !x.IsInt() {
			t.Fatalf("value %v is not an integer", x)
		}
		out[i] = x.Num().Int64()
	}
	return out
}

func index(parts []Partition, lam Partition) int {
	return slices.IndexFunc(parts, func(p Partition) bool { return slices.Equal(p, lam) })
}

func TestPartitionCounts(t *testing.T) {
	want := []int{1, 2, 3, 5, 7, 11, 15, 22, 30, 42}
	for n := 1; n <= 10; n++ {
		if got := len(Partitions(n)); got != want[n-1] {
			t.Fatalf("p(%d) = %d, want %d", n, got, want[n-1])
		}
	}
	if got := len(Partitions(30)); got != 5604 {
		t.Fatalf("p(30) = %d", got)
	}
}

func TestClassSizes(t *testing.T) {
	for n := 1; n <= 12; n++ {
		s := new(big.Rat)
		total := new(big.Int)
		for _, c := range Classes(n) {
			s.Add(s, new(big.Rat).SetFrac(big.NewInt(1), c.Z))
			total.Add(total, c.Size)
		}
		if s.Cmp(big.NewRat(1, 1)) != 0 || total.Cmp(new(big.Int).MulRange(1, int64(n))) != 0 {
			t.Fatalf("n = %d: sum of 1/z is %v, sum of sizes is %v", n, s, total)
		}
	}
	if z := Centralizer(Partition{2, 2, 1}); z.Int64() != 8 {
		t.Fatalf("z(2,2,1) = %v", z)
	}
	var sizes []int64
	for _, c := range Classes(5) {
		sizes = append(sizes, c.Size.Int64())
	}
	if !slices.Equal(sizes, []int64{24, 30, 20, 20, 15, 10, 1}) {
		t.Fatalf("class sizes of S5: %v", sizes)
	}
}

// fixedTabloids counts the tabloids of shape mu fixed by a permutation p, listing all the tabloids as maps from the
// points to the rows.
func fixedTabloids(mu Partition, p []int) int64 {
	n := len(p)
	row := make([]int, n)
	room := append([]int(nil), mu...)
	var rec func(i int) int64
	rec = func(i int) int64 {
		if i == n {
			for x := range n {
				if row[p[x]] != row[x] {
					return 0
				}
			}
			return 1
		}
		var s int64
		for r := range room {
			if room[r] > 0 {
				room[r]--
				row[i] = r
				s += rec(i + 1)
				room[r]++
			}
		}
		return s
	}
	return rec(0)
}

func permOfType(rho Partition) []int {
	var p []int
	start := 0
	for _, r := range rho {
		for k := range r {
			p = append(p, start+(k+1)%r)
		}
		start += r
	}
	return p
}

func TestXiCountsTabloids(t *testing.T) {
	for n := 1; n <= 6; n++ {
		for _, mu := range Partitions(n) {
			for _, rho := range Partitions(n) {
				if a, b := Xi(mu, rho), fixedTabloids(mu, permOfType(rho)); a != b {
					t.Fatalf("xi^%v(%v) = %d, but %d tabloids are fixed", mu, rho, a, b)
				}
			}
		}
	}
	if d := Xi(Partition{3, 2}, Partition{1, 1, 1, 1, 1}); d != 10 {
		t.Fatalf("dim M^(3,2) = %d", d)
	}
}

// matrices counts the matrices of nonnegative integers with row sums r and column sums c, with entries at most top.
func matrices(r, c Partition, top int) int64 {
	col := append([]int(nil), c...)
	var rows func(i int) int64
	var fill func(i, j, left int) int64
	rows = func(i int) int64 {
		if i == len(r) {
			for _, x := range col {
				if x != 0 {
					return 0
				}
			}
			return 1
		}
		return fill(i, 0, r[i])
	}
	fill = func(i, j, left int) int64 {
		if j == len(col) {
			if left != 0 {
				return 0
			}
			return rows(i + 1)
		}
		var s int64
		for a := 0; a <= min(left, col[j], top); a++ {
			col[j] -= a
			s += fill(i, j+1, left-a)
			col[j] += a
		}
		return s
	}
	return rows(0)
}

func TestInnerProductsCountMatrices(t *testing.T) {
	for n := 1; n <= 6; n++ {
		cl := Classes(n)
		parts := Partitions(n)
		for _, lam := range parts {
			x := YoungChar(cl, lam)
			for _, mu := range parts {
				y := YoungChar(cl, mu)
				if got := Inner(cl, x, y); got.Cmp(big.NewRat(matrices(lam, mu, n), 1)) != 0 {
					t.Fatalf("<xi^%v, xi^%v> = %v", lam, mu, got)
				}
				// <xi^lam, sgn xi^mu'> counts the 0-1 matrices with row sums lam and column sums mu'.
				z := YoungChar(cl, Conjugate(mu))
				for c := range z {
					z[c].Mul(z[c], big.NewRat(Sign(cl[c].Type), 1))
				}
				got := Inner(cl, x, z)
				if got.Cmp(big.NewRat(matrices(lam, Conjugate(mu), 1), 1)) != 0 {
					t.Fatalf("<xi^%v, sgn xi^%v'> = %v", lam, mu, got)
				}
				if slices.Equal(lam, mu) && got.Cmp(big.NewRat(1, 1)) != 0 {
					t.Fatalf("the common constituent of %v is not unique", lam)
				}
				if !Dominates(mu, lam) && got.Sign() != 0 {
					t.Fatalf("%v and %v' share a constituent", lam, mu)
				}
			}
		}
	}
}

func TestTables(t *testing.T) {
	for n := 1; n <= 7; n++ {
		cl := Classes(n)
		parts, chi := Table(n)
		var squares int64
		for i, lam := range parts {
			row := ints(t, chi[i])
			deg := row[len(row)-1]
			if deg <= 0 {
				t.Fatalf("n = %d: degree of chi^%v is %d", n, lam, deg)
			}
			squares += deg * deg
			for j := range parts {
				want := big.NewRat(0, 1)
				if i == j {
					want = big.NewRat(1, 1)
				}
				if got := Inner(cl, chi[i], chi[j]); got.Cmp(want) != 0 {
					t.Fatalf("n = %d: <chi^%v, chi^%v> = %v", n, lam, parts[j], got)
				}
			}
			// chi^lam' = sgn chi^lam
			k := index(parts, Conjugate(lam))
			for c := range cl {
				if chi[k][c].Cmp(new(big.Rat).Mul(chi[i][c], big.NewRat(Sign(cl[c].Type), 1))) != 0 {
					t.Fatalf("n = %d: chi^%v' is not sgn chi^%v", n, lam, lam)
				}
			}
			// the constituents of xi^lam are the chi^mu with mu dominating lam, and chi^lam once
			x := YoungChar(cl, lam)
			for j, mu := range parts {
				m := Inner(cl, x, chi[j])
				if (i == j && m.Cmp(big.NewRat(1, 1)) != 0) || (!Dominates(mu, lam) && m.Sign() != 0) {
					t.Fatalf("n = %d: chi^%v occurs %v times in xi^%v", n, mu, m, lam)
				}
			}
		}
		if squares != new(big.Int).MulRange(1, int64(n)).Int64() {
			t.Fatalf("n = %d: sum of squares %d", n, squares)
		}
	}
}

func TestS5(t *testing.T) {
	_, chi := Table(5)
	want := [][]int64{
		{1, 1, 1, 1, 1, 1, 1},
		{-1, 0, -1, 1, 0, 2, 4},
		{0, -1, 1, -1, 1, 1, 5},
		{1, 0, 0, 0, -2, 0, 6},
		{0, 1, -1, -1, 1, -1, 5},
		{-1, 0, 1, 1, 0, -2, 4},
		{1, -1, -1, 1, 1, -1, 1},
	}
	for i := range want {
		if got := ints(t, chi[i]); !slices.Equal(got, want[i]) {
			t.Fatalf("row %d of the table of S5: %v", i, got)
		}
	}
}

func TestS6(t *testing.T) {
	parts, chi := Table(6)
	var degrees []int64
	for i := range parts {
		row := ints(t, chi[i])
		degrees = append(degrees, row[len(row)-1])
	}
	if !slices.Equal(degrees, []int64{1, 5, 9, 10, 5, 16, 10, 5, 9, 5, 1}) {
		t.Fatalf("degrees of S6: %v", degrees)
	}
	// Only (3,2,1) is its own conjugate, so only chi^(3,2,1) splits on A6.
	for _, lam := range parts {
		if slices.Equal(lam, Conjugate(lam)) != slices.Equal(lam, Partition{3, 2, 1}) {
			t.Fatalf("self-conjugate partitions of 6: %v", lam)
		}
	}
	if !Dominates(Partition{4, 1, 1}, Partition{3, 2, 1}) || Dominates(Partition{4, 1, 1}, Partition{3, 3}) ||
		Dominates(Partition{3, 3}, Partition{4, 1, 1}) {
		t.Fatalf("dominance on partitions of 6")
	}
}
