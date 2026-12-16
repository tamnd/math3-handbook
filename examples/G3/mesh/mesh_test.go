package mesh

import (
	"math"
	"testing"
)

func TestCubeCorner(t *testing.T) {
	// The unit cube cut into 12 triangles: each corner has three right angles, so its defect is pi/2, and the
	// defects add up to 4 pi, which is 2 pi times the Euler characteristic 2.
	var c Mesh
	for i := 0; i < 8; i++ {
		c.V = append(c.V, Vec{float64(i & 1), float64(i >> 1 & 1), float64(i >> 2 & 1)})
	}
	faces := [][4]int{{0, 1, 3, 2}, {4, 6, 7, 5}, {0, 4, 5, 1}, {2, 3, 7, 6}, {0, 2, 6, 4}, {1, 5, 7, 3}}
	for _, f := range faces {
		c.T = append(c.T, [3]int{f[0], f[1], f[2]}, [3]int{f[0], f[2], f[3]})
	}
	_, d, _ := c.Curvatures()
	sum := 0.0
	for i, x := range d {
		if math.Abs(x-math.Pi/2) > 1e-12 {
			t.Errorf("corner %d: defect %g", i, x)
		}
		sum += x
	}
	if math.Abs(sum-4*math.Pi) > 1e-12 {
		t.Errorf("total defect %g", sum)
	}
}

// torusErrors returns the largest errors of D_i/A_i against K and of <L_i, N_i>/(2 A_i) against H.
func torusErrors(a, r float64, n, m int, alternate bool) (eK, eH, total float64) {
	t := Torus(a, r, n, m, alternate)
	area, d, l := t.Curvatures()
	for i := 0; i < n; i++ {
		u := 2 * math.Pi * float64(i) / float64(n)
		for j := 0; j < m; j++ {
			v := 2 * math.Pi * float64(j) / float64(m)
			k := i*m + j
			c := math.Cos(v)
			K := c / (r * (a + r*c))
			H := -(a + 2*r*c) / (2 * r * (a + r*c))
			N := Vec{c * math.Cos(u), c * math.Sin(u), math.Sin(v)}
			eK = math.Max(eK, math.Abs(d[k]/area[k]-K))
			eH = math.Max(eH, math.Abs(l[k].Dot(N)/(2*area[k])-H))
			total += d[k]
		}
	}
	return eK, eH, total
}

func TestTorusConvergence(t *testing.T) {
	// On the regular mesh the errors fall by about 4 when n doubles; the total defect is 0, the Euler
	// characteristic of the torus.
	var pK, pH float64
	for _, n := range []int{16, 32, 64, 128} {
		eK, eH, total := torusErrors(2, 0.8, n, n/2, false)
		t.Logf("regular n = %d: error in K %.3g, in H %.3g", n, eK, eH)
		if math.Abs(total) > 1e-9 {
			t.Errorf("regular n = %d: total defect %g", n, total)
		}
		if pK > 0 && (pK/eK < 3.5 || pH/eH < 3.5) {
			t.Errorf("regular n = %d: ratios %g, %g", n, pK/eK, pH/eH)
		}
		pK, pH = eK, eH
	}
	if pK > 2e-3 || pH > 1e-3 {
		t.Errorf("regular: errors %g, %g", pK, pH)
	}
}

func TestTorusAlternate(t *testing.T) {
	// With alternating diagonals the errors do not go to 0: they stay near 0.52 for K and 0.4 for H.
	for _, n := range []int{32, 128} {
		eK, eH, total := torusErrors(2, 0.8, n, n/2, true)
		t.Logf("alternate n = %d: error in K %.3g, in H %.3g", n, eK, eH)
		if eK < 0.5 || eH < 0.3 || math.Abs(total) > 1e-9 {
			t.Errorf("alternate n = %d: errors %g, %g, total %g", n, eK, eH, total)
		}
	}
}
