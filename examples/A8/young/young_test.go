package young

import (
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A8/symmetric"
)

func TestHooks(t *testing.T) {
	if Dim(Partition{3, 2}).Int64() != 5 {
		t.Fatal("f^(3,2) is not 5")
	}
	if Dim(Partition{4, 3, 2, 1}).Int64() != 768 {
		t.Fatal("f^(4,3,2,1) is not 768")
	}
	prod := 1
	for _, row := range Hooks(Partition{4, 3, 2, 1}) {
		for _, h := range row {
			prod *= h
		}
	}
	if prod != 4725 {
		t.Fatalf("the product of the hooks of (4,3,2,1) is %d", prod)
	}
	sum := new(big.Int)
	for _, lam := range symmetric.Partitions(10) {
		f := Dim(lam)
		sum.Add(sum, new(big.Int).Mul(f, f))
	}
	if sum.Cmp(new(big.Int).MulRange(1, 10)) != 0 {
		t.Fatal("the squares of f^lambda do not add up to 10!")
	}
}

func TestStandard(t *testing.T) {
	for n := 1; n <= 8; n++ {
		for _, lam := range symmetric.Partitions(n) {
			std := Standard(lam)
			if int64(len(std)) != Dim(lam).Int64() {
				t.Fatalf("%v: %d standard tableaux, hook formula %v", lam, len(std), Dim(lam))
			}
			for _, s := range std {
				for i := range s {
					for j := range s[i] {
						if j > 0 && s[i][j-1] > s[i][j] || i > 0 && s[i-1][j] > s[i][j] {
							t.Fatalf("%v is not standard", s)
						}
					}
				}
			}
		}
	}
}

func TestMurnaghanNakayama(t *testing.T) {
	if Char(Partition{3, 2}, Partition{5}) != 0 {
		t.Fatal("chi^(3,2) does not vanish at a 5-cycle")
	}
	for n := 1; n <= 7; n++ {
		parts, chi := symmetric.Table(n)
		cl := symmetric.Classes(n)
		for a, lam := range parts {
			for c := range cl {
				if !chi[a][c].IsInt() || chi[a][c].Num().Int64() != Char(lam, cl[c].Type) {
					t.Fatalf("n=%d: chi^%v at %v", n, lam, cl[c].Type)
				}
			}
		}
	}
	// the values at an n-cycle
	for n := 1; n <= 9; n++ {
		for _, lam := range symmetric.Partitions(n) {
			want := int64(0)
			if lam[0]+len(lam)-1 == n {
				want = 1
				if len(lam)%2 == 0 {
					want = -1
				}
			}
			if Char(lam, Partition{n}) != want {
				t.Fatalf("chi^%v at an %d-cycle", lam, n)
			}
		}
	}
}

func TestYoungRule(t *testing.T) {
	for n := 1; n <= 7; n++ {
		parts := symmetric.Partitions(n)
		for _, mu := range parts {
			for _, rho := range parts {
				var s int64
				for _, lam := range parts {
					s += Kostka(lam, mu) * Char(lam, rho)
				}
				if s != symmetric.Xi(mu, rho) {
					t.Fatalf("Young's rule fails for mu=%v at %v", mu, rho)
				}
			}
			if Kostka(mu, mu) != 1 {
				t.Fatalf("K_{mu mu} is not 1 for %v", mu)
			}
			for _, lam := range parts {
				if Kostka(lam, mu) != 0 && !symmetric.Dominates(lam, mu) {
					t.Fatalf("K_{%v %v} is not 0", lam, mu)
				}
			}
		}
	}
}

// perms returns all permutations of 1, ..., n, with sigma[0] unused.
func perms(n int) [][]int {
	var out [][]int
	p := make([]int, n+1)
	used := make([]bool, n+1)
	var rec func(i int)
	rec = func(i int) {
		if i > n {
			out = append(out, append([]int(nil), p...))
			return
		}
		for a := 1; a <= n; a++ {
			if !used[a] {
				used[a] = true
				p[i] = a
				rec(i + 1)
				used[a] = false
			}
		}
	}
	rec(1)
	return out
}

func cycleType(sigma []int) Partition {
	n := len(sigma) - 1
	seen := make([]bool, n+1)
	var rho Partition
	for a := 1; a <= n; a++ {
		l := 0
		for b := a; !seen[b]; b = sigma[b] {
			seen[b] = true
			l++
		}
		if l > 0 {
			rho = append(rho, l)
		}
	}
	for i := range rho {
		for j := i + 1; j < len(rho); j++ {
			if rho[j] > rho[i] {
				rho[i], rho[j] = rho[j], rho[i]
			}
		}
	}
	return rho
}

func mul(a, b [][]int64) [][]int64 {
	c := make([][]int64, len(a))
	for i := range a {
		c[i] = make([]int64, len(b[0]))
		for j := range b[0] {
			for k := range b {
				c[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return c
}

func TestSpecht(t *testing.T) {
	for n := 2; n <= 5; n++ {
		ps := perms(n)
		for _, lam := range symmetric.Partitions(n) {
			mat := map[int][][]int64{}
			for k, s := range ps {
				m := Matrix(s, lam)
				mat[k] = m
				var tr int64
				for i := range m {
					tr += m[i][i]
				}
				if tr != Char(lam, cycleType(s)) {
					t.Fatalf("trace of %v on S^%v", s, lam)
				}
			}
			if n > 4 {
				continue
			}
			// rho(s) rho(u) = rho(su), with (su)(a) = s(u(a))
			for a, s := range ps {
				for b, u := range ps {
					su := make([]int, n+1)
					for x := 1; x <= n; x++ {
						su[x] = s[u[x]]
					}
					got := mul(mat[a], mat[b])
					want := Matrix(su, lam)
					for i := range got {
						for j := range got[i] {
							if got[i][j] != want[i][j] {
								t.Fatalf("S^%v is not a representation", lam)
							}
						}
					}
				}
			}
		}
	}
	// the matrices of (1 2) and (2 3) on S^(2,1)
	m := Matrix([]int{0, 2, 1, 3}, Partition{2, 1})
	if m[0][0] != 1 || m[1][0] != -1 || m[0][1] != 0 || m[1][1] != -1 {
		t.Fatalf("(1 2) on S^(2,1): %v", m)
	}
}
