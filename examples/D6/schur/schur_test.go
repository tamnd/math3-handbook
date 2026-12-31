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
