// Package pca has the programs of Chapter 3 of C5: principal components by the thin SVD of the centred data, the
// errors of the truncated SVD in three unitarily invariant norms, parallel analysis on simulated data, and classical
// multidimensional scaling of a matrix of squared distances. It reads the iris, penguin, digit and city files of
// examples/C5/data with a small loader of its own. The SVD is the Golub-Reinsch program of examples/C3/svd, and the
// symmetric eigenvalue problem of classical scaling is solved by the cyclic Jacobi method of examples/C1/eigen.
package pca

import (
	"encoding/csv"
	"errors"
	"fmt"
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"sort"
	"strconv"

	"github.com/tamnd/math3-handbook/examples/C1/eigen"
	"github.com/tamnd/math3-handbook/examples/C3/mat"
	"github.com/tamnd/math3-handbook/examples/C3/svd"
)

// EarthRadius is the radius in km of the sphere on which GreatCircle measures distances.
const EarthRadius = 6371.0

// Read returns the header and the rows of the CSV file name in the folder dir.
func Read(dir, name string) (header []string, rows [][]string, err error) {
	f, err := os.Open(filepath.Join(dir, name))
	if err != nil {
		return nil, nil, err
	}
	defer f.Close()
	all, err := csv.NewReader(f).ReadAll()
	if err != nil {
		return nil, nil, err
	}
	if len(all) == 0 {
		return nil, nil, fmt.Errorf("%s: empty file", name)
	}
	return all[0], all[1:], nil
}

// numbers converts the fields from..to-1 of each row to a matrix. A row with NA in one of these fields is skipped
// when skipNA is true, and is an error otherwise. It also returns the indices of the rows it kept.
func numbers(rows [][]string, from, to int, skipNA bool) (*mat.Dense, []int, error) {
	var data [][]float64
	var kept []int
outer:
	for i, r := range rows {
		x := make([]float64, to-from)
		for j := from; j < to; j++ {
			if r[j] == "NA" {
				if skipNA {
					continue outer
				}
				return nil, nil, fmt.Errorf("row %d: missing value", i+1)
			}
			v, err := strconv.ParseFloat(r[j], 64)
			if err != nil {
				return nil, nil, fmt.Errorf("row %d: %v", i+1, err)
			}
			x[j-from] = v
		}
		data = append(data, x)
		kept = append(kept, i)
	}
	return mat.FromRows(data), kept, nil
}

// Iris returns the 150 by 4 matrix of the iris measurements in cm and the species.
func Iris(dir string) (*mat.Dense, []string, error) {
	_, rows, err := Read(dir, "iris.csv")
	if err != nil {
		return nil, nil, err
	}
	X, _, err := numbers(rows, 0, 4, false)
	if err != nil {
		return nil, nil, err
	}
	sp := make([]string, len(rows))
	for i, r := range rows {
		sp[i] = r[4]
	}
	return X, sp, nil
}

// Penguins returns the 342 by 4 matrix of the penguins with all four body measurements (bill length, bill depth,
// flipper length, body mass) and their species.
func Penguins(dir string) (*mat.Dense, []string, error) {
	_, rows, err := Read(dir, "penguins.csv")
	if err != nil {
		return nil, nil, err
	}
	X, kept, err := numbers(rows, 2, 6, true)
	if err != nil {
		return nil, nil, err
	}
	sp := make([]string, len(kept))
	for i, k := range kept {
		sp[i] = rows[k][0]
	}
	return X, sp, nil
}

// Digits returns the 1797 by 64 matrix of the 8 by 8 digits, grey levels 0 to 16 row by row, and the labels.
func Digits(dir string) (*mat.Dense, []int, error) {
	_, rows, err := Read(dir, "digits8x8.csv")
	if err != nil {
		return nil, nil, err
	}
	X, _, err := numbers(rows, 0, 64, false)
	if err != nil {
		return nil, nil, err
	}
	lab := make([]int, len(rows))
	for i, r := range rows {
		if lab[i], err = strconv.Atoi(r[64]); err != nil {
			return nil, nil, err
		}
	}
	return X, lab, nil
}

// Cities returns the names and the latitudes and longitudes in degrees of the 20 cities.
func Cities(dir string) ([]string, [][2]float64, error) {
	_, rows, err := Read(dir, "cities.csv")
	if err != nil {
		return nil, nil, err
	}
	names := make([]string, len(rows))
	ll := make([][2]float64, len(rows))
	for i, r := range rows {
		names[i] = r[0]
		for j := 0; j < 2; j++ {
			if ll[i][j], err = strconv.ParseFloat(r[3+j], 64); err != nil {
				return nil, nil, err
			}
		}
	}
	return names, ll, nil
}

// Centre returns X with its column means taken away, and the means.
func Centre(X *mat.Dense) (*mat.Dense, []float64) {
	m := make([]float64, X.Cols)
	for i := 0; i < X.Rows; i++ {
		for j := 0; j < X.Cols; j++ {
			m[j] += X.At(i, j)
		}
	}
	for j := range m {
		m[j] /= float64(X.Rows)
	}
	C := X.Copy()
	for i := 0; i < X.Rows; i++ {
		for j := 0; j < X.Cols; j++ {
			C.Set(i, j, X.At(i, j)-m[j])
		}
	}
	return C, m
}

// Standardize returns the centred X with each column divided by its standard deviation (divisor n - 1).
func Standardize(X *mat.Dense) *mat.Dense {
	C, _ := Centre(X)
	for j := 0; j < C.Cols; j++ {
		s := 0.0
		for i := 0; i < C.Rows; i++ {
			s += C.At(i, j) * C.At(i, j)
		}
		s = math.Sqrt(s / float64(C.Rows-1))
		for i := 0; i < C.Rows; i++ {
			C.Set(i, j, C.At(i, j)/s)
		}
	}
	return C
}

// Components holds principal components: the thin SVD X_c = U Σ Vᵀ of the centred data, the mean, and the
// variances lambda_j = sigma_j^2 / (n - 1).
type Components struct {
	Mean  []float64
	U     *mat.Dense // n by r, r = min(n, p)
	Sigma []float64  // decreasing
	V     *mat.Dense // p by r, the loadings
	Var   []float64  // the eigenvalues of S
}

// PCA computes principal components by the thin SVD of the centred data, never forming S. Each loading is turned
// so that its entry of largest modulus is positive.
func PCA(X *mat.Dense) (*Components, error) {
	// region eym-pca
	Xc, m := Centre(X)
	U, sigma, V, _, err := svd.SVD(Xc)
	if err != nil {
		return nil, err
	}
	for j := range sigma {
		big := 0
		for i := 1; i < V.Rows; i++ {
			if math.Abs(V.At(i, j)) > math.Abs(V.At(big, j)) {
				big = i
			}
		}
		if V.At(big, j) < 0 {
			for i := 0; i < V.Rows; i++ {
				V.Set(i, j, -V.At(i, j))
			}
			for i := 0; i < U.Rows; i++ {
				U.Set(i, j, -U.At(i, j))
			}
		}
	}
	lam := make([]float64, len(sigma))
	for j, s := range sigma {
		lam[j] = s * s / float64(X.Rows-1)
	}
	// endregion
	return &Components{Mean: m, U: U, Sigma: sigma, V: V, Var: lam}, nil
}

// Scores returns the n by k matrix of the first k scores, U_k Σ_k = X_c V_k.
func (c *Components) Scores(k int) *mat.Dense {
	Z := mat.New(c.U.Rows, k)
	for i := 0; i < c.U.Rows; i++ {
		for j := 0; j < k; j++ {
			Z.Set(i, j, c.U.At(i, j)*c.Sigma[j])
		}
	}
	return Z
}

// Truncated returns the truncated SVD A_k = U_k Σ_k V_kᵀ of the centred data.
func (c *Components) Truncated(k int) *mat.Dense {
	Ak := mat.New(c.U.Rows, c.V.Rows)
	for i := 0; i < c.U.Rows; i++ {
		for l := 0; l < c.V.Rows; l++ {
			s := 0.0
			for j := 0; j < k; j++ {
				s += c.U.At(i, j) * c.Sigma[j] * c.V.At(l, j)
			}
			Ak.Set(i, l, s)
		}
	}
	return Ak
}

// CountFor returns the least k whose first k variances hold at least the share (between 0 and 1) of the total.
func CountFor(lam []float64, share float64) int {
	total := 0.0
	for _, l := range lam {
		total += l
	}
	s := 0.0
	for k, l := range lam {
		s += l
		if s >= share*total {
			return k + 1
		}
	}
	return len(lam)
}

// Tails returns the norms of the tail (sigma_{k+1}, sigma_{k+2}, ...): the largest entry, the 2-norm and the sum.
// These are the 2-norm, the Frobenius norm and the nuclear norm of A - A_k.
func Tails(sigma []float64, k int) (two, fro, nuc float64) {
	for _, s := range sigma[k:] {
		two = math.Max(two, s)
		fro += s * s
		nuc += s
	}
	return two, math.Sqrt(fro), nuc
}

// Parallel runs parallel analysis in the form of the covariance matrix. It simulates reps matrices of the size of X
// whose columns are independent normal samples with the standard deviations of the columns of X, and returns the
// mean over the reps of the eigenvalues of their sample covariance matrices, in decreasing order.
func Parallel(X *mat.Dense, reps int, seed uint64) ([]float64, error) {
	n, p := X.Rows, X.Cols
	C, _ := Centre(X)
	sd := make([]float64, p)
	for j := 0; j < p; j++ {
		for i := 0; i < n; i++ {
			sd[j] += C.At(i, j) * C.At(i, j)
		}
		sd[j] = math.Sqrt(sd[j] / float64(n-1))
	}
	rng := rand.New(rand.NewPCG(seed, seed^0x9e3779b97f4a7c15))
	mean := make([]float64, min(n, p))
	// region eym-parallel
	for r := 0; r < reps; r++ {
		Y := mat.New(n, p)
		for i := 0; i < n; i++ {
			for j := 0; j < p; j++ {
				Y.Set(i, j, sd[j]*rng.NormFloat64())
			}
		}
		Yc, _ := Centre(Y)
		s, err := svd.Values(Yc)
		if err != nil {
			return nil, err
		}
		for j := range mean {
			mean[j] += s[j] * s[j] / float64(n-1) / float64(reps)
		}
	}
	// endregion
	return mean, nil
}

// Retained returns the number of leading variances that are larger than the null values at the same place.
func Retained(lam, null []float64) int {
	k := 0
	for k < len(lam) && k < len(null) && lam[k] > null[k] {
		k++
	}
	return k
}

// GreatCircle returns the matrix of the great-circle distances in km between the points with the given latitudes
// and longitudes in degrees, on a sphere of radius EarthRadius.
func GreatCircle(ll [][2]float64) [][]float64 {
	n := len(ll)
	u := make([][3]float64, n)
	for i, p := range ll {
		phi, lam := p[0]*math.Pi/180, p[1]*math.Pi/180
		u[i] = [3]float64{math.Cos(phi) * math.Cos(lam), math.Cos(phi) * math.Sin(lam), math.Sin(phi)}
	}
	D := make([][]float64, n)
	for i := range D {
		D[i] = make([]float64, n)
		for j := range D[i] {
			c := u[i][0]*u[j][0] + u[i][1]*u[j][1] + u[i][2]*u[j][2]
			D[i][j] = EarthRadius * math.Acos(math.Max(-1, math.Min(1, c)))
		}
	}
	return D
}

// DoubleCentre returns B = -J D J / 2 with the centring matrix J = I - 11ᵀ/n: b_ij = -(d_ij - r_i - r_j + m) / 2,
// where r_i is the mean of row i of D and m the mean of all its entries.
func DoubleCentre(D [][]float64) [][]float64 {
	n := len(D)
	r := make([]float64, n)
	m := 0.0
	for i := range D {
		for j := range D[i] {
			r[i] += D[i][j] / float64(n)
		}
		m += r[i] / float64(n)
	}
	B := make([][]float64, n)
	for i := range B {
		B[i] = make([]float64, n)
		for j := range B[i] {
			B[i][j] = -0.5 * (D[i][j] - r[i] - r[j] + m)
		}
	}
	return B
}

// ErrNegative is returned by MDS when fewer than k eigenvalues of B are positive.
var ErrNegative = errors.New("pca: fewer than k positive eigenvalues")

// MDS runs classical scaling on the matrix D of squared distances. It returns all the eigenvalues of B = -J D J / 2
// in decreasing order and the n by k configuration whose column j is sqrt(lambda_j) times the unit eigenvector of
// lambda_j.
func MDS(D [][]float64, k int) (lam []float64, Y [][]float64, err error) {
	// region eym-mds
	B := DoubleCentre(D)
	l, V, _ := eigen.JacobiEig(B, 1e-15)
	idx := make([]int, len(l))
	for i := range idx {
		idx[i] = i
	}
	sort.Slice(idx, func(a, b int) bool { return l[idx[a]] > l[idx[b]] })
	lam = make([]float64, len(l))
	for i, j := range idx {
		lam[i] = l[j]
	}
	if k > 0 && lam[k-1] <= 0 {
		return lam, nil, ErrNegative
	}
	Y = make([][]float64, len(B))
	for i := range Y {
		Y[i] = make([]float64, k)
		for j := 0; j < k; j++ {
			Y[i][j] = math.Sqrt(lam[j]) * V[i][idx[j]]
		}
	}
	// endregion
	return lam, Y, nil
}
