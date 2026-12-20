// Package dataset loads the nine data sets of C5 from the CSV files in examples/C5/data. The README.md of that
// folder records the source, the licence, the size and the changes of each file. Every loader takes the folder as
// its first argument, so the tests and the programs of the other packages call it with "../data".
//
// A missing value, written NA in the files, becomes NaN. The figure programs in figs/C5 read the same files.
package dataset

import (
	"encoding/csv"
	"fmt"
	"math"
	"os"
	"path/filepath"
	"strconv"
	"strings"
)

// read returns the header and the rows of the CSV file name in dir.
func read(dir, name string) ([]string, [][]string, error) {
	f, err := os.Open(filepath.Join(dir, name))
	if err != nil {
		return nil, nil, err
	}
	defer f.Close()
	rows, err := csv.NewReader(f).ReadAll()
	if err != nil {
		return nil, nil, fmt.Errorf("%s: %w", name, err)
	}
	if len(rows) == 0 {
		return nil, nil, fmt.Errorf("%s: empty file", name)
	}
	return rows[0], rows[1:], nil
}

// num reads a number, with NA as NaN.
func num(s string) (float64, error) {
	if s == "NA" {
		return math.NaN(), nil
	}
	return strconv.ParseFloat(s, 64)
}

// nums reads the fields of a row as numbers.
func nums(fields []string) ([]float64, error) {
	x := make([]float64, len(fields))
	for j, s := range fields {
		v, err := num(s)
		if err != nil {
			return nil, err
		}
		x[j] = v
	}
	return x, nil
}

// Table is a data matrix with a label for each row: X[i] is row i, Names[j] names column j.
type Table struct {
	Names []string
	X     [][]float64
	Label []string
}

// Iris loads the 150 flowers: four measurements in cm and the species.
func Iris(dir string) (*Table, error) {
	h, rows, err := read(dir, "iris.csv")
	if err != nil {
		return nil, err
	}
	t := &Table{Names: h[:4]}
	for _, r := range rows {
		x, err := nums(r[:4])
		if err != nil {
			return nil, err
		}
		t.X = append(t.X, x)
		t.Label = append(t.Label, r[4])
	}
	return t, nil
}

// Penguin is one bird of the Palmer penguins. A missing measurement is NaN, and a missing sex is "".
type Penguin struct {
	Species, Island, Sex string
	Bill, Depth, Flipper float64 // bill length, bill depth and flipper length in mm
	Mass                 float64 // body mass in g
	Year                 int
}

// Complete reports whether the four body measurements are present.
func (p Penguin) Complete() bool {
	for _, v := range []float64{p.Bill, p.Depth, p.Flipper, p.Mass} {
		if math.IsNaN(v) {
			return false
		}
	}
	return true
}

// Penguins loads the 344 birds.
func Penguins(dir string) ([]Penguin, error) {
	_, rows, err := read(dir, "penguins.csv")
	if err != nil {
		return nil, err
	}
	out := make([]Penguin, 0, len(rows))
	for _, r := range rows {
		x, err := nums(r[2:6])
		if err != nil {
			return nil, err
		}
		year, err := strconv.Atoi(r[7])
		if err != nil {
			return nil, err
		}
		sex := r[6]
		if sex == "NA" {
			sex = ""
		}
		out = append(out, Penguin{Species: r[0], Island: r[1], Sex: sex,
			Bill: x[0], Depth: x[1], Flipper: x[2], Mass: x[3], Year: year})
	}
	return out, nil
}

// PenguinMatrix returns the 342 by 4 matrix of the birds with all four body measurements, in the order of the
// file, with the species as the labels.
func PenguinMatrix(ps []Penguin) *Table {
	t := &Table{Names: []string{"bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"}}
	for _, p := range ps {
		if p.Complete() {
			t.X = append(t.X, []float64{p.Bill, p.Depth, p.Flipper, p.Mass})
			t.Label = append(t.Label, p.Species)
		}
	}
	return t
}

// Geyser holds the 299 eruptions of Old Faithful. Coded[i] is true when the duration of eruption i was recorded
// only as short, medium or long.
type Geyser struct {
	Waiting, Duration []float64 // in minutes
	Coded             []bool
}

// LoadGeyser loads the 299 eruptions.
func LoadGeyser(dir string) (*Geyser, error) {
	_, rows, err := read(dir, "geyser.csv")
	if err != nil {
		return nil, err
	}
	g := &Geyser{}
	for _, r := range rows {
		x, err := nums(r)
		if err != nil {
			return nil, err
		}
		g.Waiting = append(g.Waiting, x[0])
		g.Duration = append(g.Duration, x[1])
		g.Coded = append(g.Coded, x[2] == 1)
	}
	return g, nil
}

// Measured returns the 221 by 2 matrix of the eruptions with a measured duration: the wait and the duration.
func (g *Geyser) Measured() [][]float64 {
	var X [][]float64
	for i := range g.Waiting {
		if !g.Coded[i] {
			X = append(X, []float64{g.Waiting[i], g.Duration[i]})
		}
	}
	return X
}

// Wine loads the 1599 red wines: the 11 chemical measurements, with the quality score as the label.
func Wine(dir string) (*Table, error) {
	h, rows, err := read(dir, "winequality-red.csv")
	if err != nil {
		return nil, err
	}
	t := &Table{Names: h[:11]}
	for _, r := range rows {
		x, err := nums(r[:11])
		if err != nil {
			return nil, err
		}
		t.X = append(t.X, x)
		t.Label = append(t.Label, r[11])
	}
	return t, nil
}

// WDBC loads the 569 tumours: the 30 measurements of the cell nuclei, with the diagnosis M or B as the label.
func WDBC(dir string) (*Table, error) {
	h, rows, err := read(dir, "wdbc.csv")
	if err != nil {
		return nil, err
	}
	t := &Table{Names: h[2:]}
	for _, r := range rows {
		x, err := nums(r[2:])
		if err != nil {
			return nil, err
		}
		t.X = append(t.X, x)
		t.Label = append(t.Label, r[1])
	}
	return t, nil
}

// MeanColumns returns the columns of t whose names end in _mean, the 10 mean measurements of the WDBC data.
func MeanColumns(t *Table) *Table {
	var keep []int
	out := &Table{Label: t.Label}
	for j, s := range t.Names {
		if strings.HasSuffix(s, "_mean") {
			keep = append(keep, j)
			out.Names = append(out.Names, s)
		}
	}
	for _, x := range t.X {
		y := make([]float64, len(keep))
		for k, j := range keep {
			y[k] = x[j]
		}
		out.X = append(out.X, y)
	}
	return out
}

// Digits loads the 1797 images of 8 by 8 pixels: 64 counts from 0 to 16, with the digit as the label.
func Digits(dir string) (*Table, error) {
	h, rows, err := read(dir, "digits8x8.csv")
	if err != nil {
		return nil, err
	}
	t := &Table{Names: h[:64]}
	for _, r := range rows {
		x, err := nums(r[:64])
		if err != nil {
			return nil, err
		}
		t.X = append(t.X, x)
		t.Label = append(t.Label, r[64])
	}
	return t, nil
}

// Bitmaps loads the same 1797 digits as binary bitmaps of 32 by 32 pixels. Row i of the result has 1024 entries 0
// or 1, the rows of the bitmap from top to bottom, each from left to right.
func Bitmaps(dir string) (*Table, error) {
	t := &Table{}
	for _, name := range []string{"digits32-part1.csv", "digits32-part2.csv"} {
		_, rows, err := read(dir, name)
		if err != nil {
			return nil, err
		}
		for _, r := range rows {
			if len(r[0]) != 256 {
				return nil, fmt.Errorf("%s: a bitmap of %d hexadecimal digits", name, len(r[0]))
			}
			x := make([]float64, 0, 1024)
			for _, c := range r[0] {
				v, err := strconv.ParseUint(string(c), 16, 8)
				if err != nil {
					return nil, err
				}
				for b := 3; b >= 0; b-- {
					x = append(x, float64(v>>uint(b)&1))
				}
			}
			t.X = append(t.X, x)
			t.Label = append(t.Label, r[1])
		}
	}
	return t, nil
}

// Car is one car of the Auto MPG data. A missing horsepower is NaN.
type Car struct {
	MPG, Displacement, Horsepower, Weight, Acceleration float64
	Cylinders, Year, Origin                             int
	Name                                                string
}

// Auto loads the 398 cars.
func Auto(dir string) ([]Car, error) {
	_, rows, err := read(dir, "auto-mpg.csv")
	if err != nil {
		return nil, err
	}
	out := make([]Car, 0, len(rows))
	for _, r := range rows {
		x, err := nums(r[:8])
		if err != nil {
			return nil, err
		}
		out = append(out, Car{MPG: x[0], Cylinders: int(x[1]), Displacement: x[2], Horsepower: x[3],
			Weight: x[4], Acceleration: x[5], Year: int(x[6]), Origin: int(x[7]), Name: r[8]})
	}
	return out, nil
}

// Karate holds Zachary's club: the club that each of the 34 members joined after the split, and the 78 ties.
// Members are numbered from 1, as in the paper.
type Karate struct {
	Club  []string // Club[k] is the club of member k + 1
	Edges [][2]int
}

// LoadKarate loads the 34 members and the 78 ties.
func LoadKarate(dir string) (*Karate, error) {
	_, rows, err := read(dir, "karate-members.csv")
	if err != nil {
		return nil, err
	}
	k := &Karate{}
	for _, r := range rows {
		k.Club = append(k.Club, r[1])
	}
	_, rows, err = read(dir, "karate-edges.csv")
	if err != nil {
		return nil, err
	}
	for _, r := range rows {
		a, err1 := strconv.Atoi(r[0])
		b, err2 := strconv.Atoi(r[1])
		if err1 != nil || err2 != nil {
			return nil, fmt.Errorf("karate-edges.csv: bad row %v", r)
		}
		k.Edges = append(k.Edges, [2]int{a, b})
	}
	return k, nil
}

// City is one of the 20 world cities, with its latitude and longitude in degrees.
type City struct {
	Name, Country string
	Lat, Lon      float64
}

// Cities loads the 20 cities.
func Cities(dir string) ([]City, error) {
	_, rows, err := read(dir, "cities.csv")
	if err != nil {
		return nil, err
	}
	var out []City
	for _, r := range rows {
		x, err := nums(r[3:5])
		if err != nil {
			return nil, err
		}
		out = append(out, City{Name: r[0], Country: r[1], Lat: x[0], Lon: x[1]})
	}
	return out, nil
}
