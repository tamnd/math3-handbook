package schur

import (
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D6/symfun"
)

func x(i int) Poly {
	var m Mono
	m[i-1] = 1
	return Poly{m: 1}
}

func TestOpening(t *testing.T) {
	// The eight tableaux of shape (2, 1) with entries 1, 2, 3.
	count := 0
	Tableaux(Partition{2, 1}, nil, 3, func(map[[2]int]int) { count++ })
	if count != 8 {
		t.Fatalf("got %d tableaux of shape (2, 1), want 8", count)
	}
	// The sum over the tournaments of three players.
	want := x(1).Add(x(2), 1).Mul(x(1).Add(x(3), 1)).Mul(x(2).Add(x(3), 1))
	if got := ByTableaux(Partition{2, 1}, nil, 3); !got.Equal(want) {
		t.Fatalf("s_21(x1, x2, x3) = %v", got)
	}
	// For n players: the staircase (n-1, ..., 1) has 2^{n(n-1)/2} tableaux.
	for n := 1; n <= 5; n++ {
		var st Partition
		for k := n - 1; k >= 1; k-- {
			st = append(st, k)
		}
		count = 0
		Tableaux(st, nil, n, func(map[[2]int]int) { count++ })
		if count != 1<<(n*(n-1)/2) {
			t.Errorf("staircase of size %d: %d tableaux", n, count)
		}
	}
}

func TestThreeDefinitions(t *testing.T) {
	for n := 1; n <= 4; n++ {
		for size := 0; size <= 6; size++ {
			for _, lam := range Partitions(size) {
				s := ByTableaux(lam, nil, n)
				if lam.Len() > n {
					if len(s) != 0 {
						t.Errorf("s_%v in %d variables is not 0", lam, n)
					}
					continue
				}
				if q := ByQuotient(lam, n); !q.Equal(s) {
					t.Errorf("quotient for %v, n = %d", lam, n)
				}
				for r := lam.Len(); r <= lam.Len()+1; r++ {
					if d := ByJacobiTrudi(lam, nil, n, r); !d.Equal(s) {
						t.Errorf("Jacobi-Trudi for %v, n = %d, r = %d", lam, n, r)
					}
				}
				if d := ByJacobiTrudiE(lam, nil, n, lam.Part(1)); !d.Equal(s) {
					t.Errorf("dual Jacobi-Trudi for %v, n = %d", lam, n)
				}
			}
		}
	}
}

func TestSkew(t *testing.T) {
	n := 3
	for size := 0; size <= 5; size++ {
		for _, lam := range Partitions(size) {
			for k := 0; k <= size; k++ {
				for _, mu := range Partitions(k) {
					r := max(lam.Len(), mu.Len())
					d := ByJacobiTrudi(lam, mu, n, r)
					s := ByTableaux(lam, mu, n) // 0 if mu is not inside lam
					if !d.Equal(s) {
						t.Errorf("skew Jacobi-Trudi for %v/%v", lam, mu)
					}
				}
			}
		}
	}
}

func TestPieri(t *testing.T) {
	n := 4
	for size := 0; size <= 4; size++ {
		for _, mu := range Partitions(size) {
			for k := 0; k <= 3; k++ {
				sum := Poly{}
				for _, lam := range HorizontalStrips(mu, k, n) {
					sum = sum.Add(ByTableaux(lam, nil, n), 1)
				}
				if !ByTableaux(mu, nil, n).Mul(Complete(k, n)).Equal(sum) {
					t.Errorf("Pieri h_%d on %v", k, mu)
				}
				sum = Poly{}
				for _, lam := range VerticalStrips(mu, k, n) {
					sum = sum.Add(ByTableaux(lam, nil, n), 1)
				}
				if !ByTableaux(mu, nil, n).Mul(Elementary(k, n)).Equal(sum) {
					t.Errorf("Pieri e_%d on %v", k, mu)
				}
			}
		}
	}
	got := HorizontalStrips(Partition{2, 1}, 2, 5)
	if len(got) != 4 {
		t.Errorf("s_21 h_2 has %d terms, want 4: %v", len(got), got)
	}
}

// kostka returns K_{λμ}, the coefficient of x^μ in s_λ(x_1, ..., x_ℓ(μ)).
func kostka(lam, mu Partition) int64 {
	var m Mono
	copy(m[:], mu)
	return ByTableaux(lam, nil, len(mu))[m]
}

func TestOrthonormal(t *testing.T) {
	for size := 1; size <= 7; size++ {
		ps := Partitions(size)
		s := make([]symfun.Func, len(ps))
		for a, lam := range ps {
			for _, mu := range ps {
				if k := kostka(lam, mu); k != 0 {
					s[a] = s[a].Add(symfun.M(symfun.Partition(mu)).Scale(big.NewRat(k, 1)))
				}
			}
		}
		for a := range ps {
			for b := range ps {
				want := big.NewRat(0, 1)
				if a == b {
					want = big.NewRat(1, 1)
				}
				if got := symfun.Inner(s[a], s[b]); got.Cmp(want) != 0 {
					t.Errorf("<s_%v, s_%v> = %v", ps[a], ps[b], got)
				}
			}
		}
	}
}

func TestHookContent(t *testing.T) {
	for n := 1; n <= 5; n++ {
		for size := 0; size <= 7; size++ {
			for _, lam := range Partitions(size) {
				if got, want := HookContent(lam, n), PrincipalByTableaux(lam, n); !got.Equal(want) {
					t.Errorf("hook-content for %v, n = %d: %v, want %v", lam, n, got, want)
				}
			}
		}
	}
	want := QPoly{0, 1, 2, 2, 2, 1} // q(1 + q)^2(1 + q^2)
	if got := HookContent(Partition{2, 1}, 3); !got.Equal(want) {
		t.Errorf("s_21(1, q, q^2) = %v", got)
	}
}

func TestBox(t *testing.T) {
	want := QPoly{1, 1, 3, 3, 4, 3, 3, 1, 1}
	if got := PlanePartitions(2, 2, 2); !got.Equal(want) {
		t.Fatalf("the box 2 x 2 x 2: %v", got)
	}
	for a := 1; a <= 4; a++ {
		for b := 1; b <= 4; b++ {
			for c := 1; c <= 4; c++ {
				pp := PlanePartitions(a, b, c)
				if !pp.Equal(MacMahon(a, b, c)) {
					t.Errorf("box %d x %d x %d", a, b, c)
				}
				rect := make(Partition, a)
				for i := range rect {
					rect[i] = b
				}
				shift := make(QPoly, rect.N()+1)
				shift[rect.N()] = 1
				if !PrincipalByTableaux(rect, a+c).Equal(shift.Mul(pp)) {
					t.Errorf("tableaux of the rectangle for the box %d x %d x %d", a, b, c)
				}
			}
		}
	}
}

func TestRowHooks(t *testing.T) {
	// The hooks of row i and the numbers l_i - l_k for k > i are 1, ..., l_i.
	for size := 0; size <= 11; size++ {
		for _, lam := range Partitions(size) {
			for n := max(lam.Len(), 1); n <= 7; n++ {
				l := func(k int) int { return lam.Part(k) + n - k }
				for i := 1; i <= n; i++ {
					seen := make(map[int]bool)
					for j := 1; j <= lam.Part(i); j++ {
						seen[lam.Hook(i, j)] = true
					}
					for k := i + 1; k <= n; k++ {
						seen[l(i)-l(k)] = true
					}
					ok := len(seen) == l(i)
					for v := 1; v <= l(i); v++ {
						ok = ok && seen[v]
					}
					if !ok {
						t.Errorf("row %d of %v, n = %d: %v", i, lam, n, seen)
					}
				}
			}
		}
	}
}

func TestBoxBijection(t *testing.T) {
	// The tableau T of the rectangle goes to π_{ij} = T_{a+1-i, b+1-j} - (a+1-i).
	// The map is injective, so the two equal counts make it a bijection.
	for a := 1; a <= 4; a++ {
		for b := 1; b <= 4; b++ {
			for c := 1; c <= 4; c++ {
				rect := make(Partition, a)
				for i := range rect {
					rect[i] = b
				}
				var count, want int64
				Tableaux(rect, nil, a+c, func(T map[[2]int]int) {
					count++
					pi := func(i, j int) int { return T[[2]int{a + 1 - i, b + 1 - j}] - (a + 1 - i) }
					volume, weight := 0, 0
					for i := 1; i <= a; i++ {
						for j := 1; j <= b; j++ {
							v := pi(i, j)
							volume += v
							weight += T[[2]int{i, j}] - 1
							if v < 0 || v > c || i > 1 && v > pi(i-1, j) || j > 1 && v > pi(i, j-1) {
								t.Errorf("box %d x %d x %d: no plane partition from %v", a, b, c, T)
							}
						}
					}
					if weight != volume+rect.N() {
						t.Errorf("box %d x %d x %d: weight %d, volume %d", a, b, c, weight, volume)
					}
				})
				for _, v := range PlanePartitions(a, b, c) {
					want += v
				}
				if count != want {
					t.Errorf("box %d x %d x %d: %d tableaux, %d plane partitions", a, b, c, count, want)
				}
			}
		}
	}
}

func TestBoundedSum(t *testing.T) {
	// The sum of s_λ(x_1, ..., x_n) over the λ with λ_1 ≤ c, times the
	// determinant for 0, is the determinant for c.
	delta := func(n, c int) Poly {
		m := make([][]Poly, n)
		for i := range m {
			m[i] = make([]Poly, n)
			for j := range m[i] {
				var high, low Mono
				high[j], low[j] = c+2*n-i-1, i
				m[i][j] = Poly{high: 1}.Add(Poly{low: 1}, -1)
			}
		}
		return det(m)
	}
	for n := 1; n <= 4; n++ {
		for c := 0; c <= 4 && (n <= 3 || c <= 2); c++ {
			sum := Poly{}
			for size := 0; size <= n*c; size++ {
				for _, lam := range Partitions(size) {
					if lam.Len() <= n && lam.Part(1) <= c {
						sum = sum.Add(ByTableaux(lam, nil, n), 1)
					}
				}
			}
			if !sum.Mul(delta(n, 0)).Equal(delta(n, c)) {
				t.Errorf("the bounded sum for n = %d, c = %d", n, c)
			}
		}
	}
}
