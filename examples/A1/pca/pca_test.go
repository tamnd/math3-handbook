package pca

import (
	"fmt"
	"math"
	"os"
	"testing"
)

func near(a, b, tol float64) bool { return math.Abs(a-b) <= tol }

// The five points of Section 14.1. Their mean is (4, 5), the covariance
// matrix is [[5, 4], [4, 5]], the principal directions are (1, 1)/√2 and
// (-1, 1)/√2 with the variances 9 and 1, and the singular values of the
// centred data are 6 and 2.
var five = Matrix{{1, 2}, {3, 4}, {4, 5}, {5, 8}, {7, 6}}

func TestFivePoints(t *testing.T) {
	mean, xc := Centre(five)
	if mean[0] != 4 || mean[1] != 5 {
		t.Fatalf("mean %v", mean)
	}
	s := Covariance(xc)
	want := Matrix{{5, 4}, {4, 5}}
	for j := range s {
		for k := range s[j] {
			if !near(s[j][k], want[j][k], 1e-12) {
				t.Fatalf("covariance %v", s)
			}
		}
	}
	r := PCA(five)
	if !near(r.Variances[0], 9, 1e-12) || !near(r.Variances[1], 1, 1e-12) {
		t.Fatalf("variances %v", r.Variances)
	}
	h := 1 / math.Sqrt2
	if !near(r.Directions[0][0], h, 1e-12) || !near(r.Directions[1][0], h, 1e-12) {
		t.Fatalf("w1 %v", r.Directions)
	}
	if !near(math.Abs(r.Directions[0][1]), h, 1e-12) || !near(r.Directions[0][1], -r.Directions[1][1], 1e-12) {
		t.Fatalf("w2 %v", r.Directions)
	}
	// The scores on w1 are (-6, -2, 0, 4, 4)/√2.
	for i, v := range []float64{-6, -2, 0, 4, 4} {
		if !near(r.Scores[i][0], v*h, 1e-12) {
			t.Fatalf("scores %v", r.Scores)
		}
	}
}

// The best line of the five points through the mean has the sum of squared
// distances (n - 1) λ2 = 4; the regression line y = 5 + 0.8 (x - 4) has the sum
// of squared vertical distances 7.2 and of squared distances 7.2/1.64.
func TestBestLine(t *testing.T) {
	r := PCA(five)
	sum := 0.0
	for _, row := range r.Scores {
		sum += row[1] * row[1] // the squared distance to the line of w1
	}
	if !near(sum, 4, 1e-12) {
		t.Fatalf("PCA line: %v", sum)
	}
	vert := 0.0
	for _, p := range five {
		e := p[1] - (5 + 0.8*(p[0]-4))
		vert += e * e
	}
	if !near(vert, 7.2, 1e-12) || !(vert/1.64 > sum) {
		t.Fatalf("regression line: %v", vert)
	}
}

// The four points of the exercise on a cloud in space lie in a plane: the
// variances are 48, 12 and 0, and the normal of the plane is (2, -2, 1)/3.
func TestPlaneCloud(t *testing.T) {
	x := Matrix{{5, 7, 5}, {1, 5, 9}, {1, -1, -3}, {-3, -3, 1}}
	r := PCA(x)
	for k, v := range []float64{48, 12, 0} {
		if !near(r.Variances[k], v, 1e-9) {
			t.Fatalf("variances %v", r.Variances)
		}
	}
	for j, v := range []float64{2, -2, 1} {
		if !near(r.Directions[j][2], v/3, 1e-9) {
			t.Fatalf("normal %v", r.Directions)
		}
	}
}

func iris(t *testing.T) (Matrix, []string) {
	f, err := os.Open("testdata/iris.csv")
	if err != nil {
		t.Fatal(err)
	}
	defer f.Close()
	_, x, labels, err := ReadCSV(f)
	if err != nil {
		t.Fatal(err)
	}
	return x, labels
}

func TestIris(t *testing.T) {
	x, labels := iris(t)
	if len(x) != 150 || labels[0] != "setosa" || labels[149] != "virginica" {
		t.Fatalf("read %d rows", len(x))
	}
	r := PCA(x)
	for j, v := range []float64{5.8433, 3.0573, 3.7580, 1.1993} {
		if !near(r.Mean[j], v, 5e-5) {
			t.Fatalf("mean %v", r.Mean)
		}
	}
	total := 0.0
	for k, v := range []float64{4.2282, 0.2427, 0.0782, 0.0238} {
		if !near(r.Variances[k], v, 5e-5) {
			t.Fatalf("variances %v", r.Variances)
		}
		total += r.Variances[k]
	}
	// The total variance is the trace of the covariance matrix.
	_, xc := Centre(x)
	s := Covariance(xc)
	if !near(total, s[0][0]+s[1][1]+s[2][2]+s[3][3], 1e-9) {
		t.Fatalf("total %v", total)
	}
	for j, v := range []float64{0.3614, -0.0845, 0.8567, 0.3583} {
		if !near(r.Directions[j][0], v, 5e-5) {
			t.Fatalf("w1 %v", r.Directions)
		}
	}
	// The scores are uncorrelated: their covariance matrix is diagonal.
	c := Covariance(r.Scores)
	for j := range c {
		for k := range c[j] {
			if j != k && !near(c[j][k], 0, 1e-9) {
				t.Fatalf("scores correlated: %v", c)
			}
		}
	}
	// The standardized data: the eigenvalues of the correlation matrix.
	z := PCA(Standardize(xc))
	for k, v := range []float64{2.9185, 0.9140, 0.1468, 0.0207} {
		if !near(z.Variances[k], v, 5e-5) {
			t.Fatalf("standardized variances %v", z.Variances)
		}
	}
}

// Example prints the principal components of the iris data. Run it with
// go test -run Example -v.
func Example() {
	// region iris
	f, err := os.Open("testdata/iris.csv")
	if err != nil {
		panic(err)
	}
	defer f.Close()
	_, x, _, err := ReadCSV(f)
	if err != nil {
		panic(err)
	}
	r := PCA(x)
	total := 0.0
	for _, v := range r.Variances {
		total += v
	}
	for k, v := range r.Variances {
		fmt.Printf("w%d = (%6.3f %6.3f %6.3f %6.3f)  variance %.4f  share %4.1f%%\n", k+1,
			r.Directions[0][k], r.Directions[1][k], r.Directions[2][k], r.Directions[3][k],
			v, 100*v/total)
	}
	// endregion

	// Output:
	// w1 = ( 0.361 -0.085  0.857  0.358)  variance 4.2282  share 92.5%
	// w2 = ( 0.657  0.730 -0.173 -0.075)  variance 0.2427  share  5.3%
	// w3 = (-0.582  0.598  0.076  0.546)  variance 0.0782  share  1.7%
	// w4 = ( 0.315 -0.320 -0.480  0.754)  variance 0.0238  share  0.5%
}
