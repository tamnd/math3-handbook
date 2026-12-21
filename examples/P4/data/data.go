// Package data loads the six data sets of P4 from the files in examples/P4/data. The README.md of that folder
// records the source, the licence, the size and the changes of each file. Every loader takes the folder as its first
// argument, so the tests and the programs of the other packages call it with "../data".
//
// The test file checks the numbers that the page "The data of this book" prints.
package data

import (
	"bufio"
	"encoding/csv"
	"fmt"
	"math"
	"os"
	"path/filepath"
	"strconv"
	"strings"
	"time"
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

// Day is one day of rain at Los Angeles Downtown/USC.
type Day struct {
	Date  time.Time
	Prcp  float64 // precipitation in mm
	Trace bool    // GHCN-Daily measurement flag T: a trace, recorded as 0
}

// Wet reports whether the day has a measurable amount of rain: at least 0.01 inch, which the file stores as 0.3 mm.
func (d Day) Wet() bool { return d.Prcp > 0 }

// Rain loads the 2708 days of the 30 winters from December 1991 to February 2021.
func Rain(dir string) ([]Day, error) {
	_, rows, err := read(dir, "la-rain-djf.csv")
	if err != nil {
		return nil, err
	}
	days := make([]Day, 0, len(rows))
	for _, r := range rows {
		t, err := time.Parse("2006-01-02", r[0])
		if err != nil {
			return nil, err
		}
		p, err := strconv.ParseFloat(r[1], 64)
		if err != nil {
			return nil, err
		}
		days = append(days, Day{Date: t, Prcp: p, Trace: r[2] == "T"})
	}
	return days, nil
}

// Transitions counts the pairs of consecutive days inside one winter: n[i][j] is the number of days in state j
// that follow a day in state i, with 0 for dry and 1 for wet. A pair across two winters does not count.
func Transitions(days []Day) [2][2]int {
	var n [2][2]int
	state := func(d Day) int {
		if d.Wet() {
			return 1
		}
		return 0
	}
	for k := 1; k < len(days); k++ {
		if days[k].Date.Sub(days[k-1].Date) == 24*time.Hour {
			n[state(days[k-1])][state(days[k])]++
		}
	}
	return n
}

// ClarkeRow is one class of squares in Clarke's table.
type ClarkeRow struct {
	Hits     string // "0" to "4", or "5+" for five or more
	Squares  int
	Expected float64 // Clarke's expected number under the Poisson law
}

// Clarke loads the six classes of the 576 squares of south London.
func Clarke(dir string) ([]ClarkeRow, error) {
	_, rows, err := read(dir, "clarke1946.csv")
	if err != nil {
		return nil, err
	}
	out := make([]ClarkeRow, 0, len(rows))
	for _, r := range rows {
		n, err := strconv.Atoi(r[1])
		if err != nil {
			return nil, err
		}
		e, err := strconv.ParseFloat(r[2], 64)
		if err != nil {
			return nil, err
		}
		out = append(out, ClarkeRow{Hits: r[0], Squares: n, Expected: e})
	}
	return out, nil
}

// Quake is one earthquake of the USGS catalogue.
type Quake struct {
	Time  time.Time
	Lat   float64
	Lon   float64
	Depth float64 // km
	Mag   float64
	Place string
}

// Earthquakes loads the 457 earthquakes of magnitude 7 or more from 1990 to 2019.
func Earthquakes(dir string) ([]Quake, error) {
	h, rows, err := read(dir, "earthquakes-m7.csv")
	if err != nil {
		return nil, err
	}
	col := map[string]int{}
	for j, s := range h {
		col[s] = j
	}
	out := make([]Quake, 0, len(rows))
	for _, r := range rows {
		t, err := time.Parse(time.RFC3339, r[col["time"]])
		if err != nil {
			return nil, err
		}
		var x [4]float64
		for j, c := range []string{"latitude", "longitude", "depth", "mag"} {
			if x[j], err = strconv.ParseFloat(r[col[c]], 64); err != nil {
				return nil, err
			}
		}
		out = append(out, Quake{Time: t, Lat: x[0], Lon: x[1], Depth: x[2], Mag: x[3], Place: r[col["place"]]})
	}
	return out, nil
}

// Coal loads the 191 dates of the British coal-mining disasters, as decimal years.
func Coal(dir string) ([]float64, error) {
	_, rows, err := read(dir, "coal.csv")
	if err != nil {
		return nil, err
	}
	out := make([]float64, 0, len(rows))
	for _, r := range rows {
		v, err := strconv.ParseFloat(r[0], 64)
		if err != nil {
			return nil, err
		}
		out = append(out, v)
	}
	return out, nil
}

// CoalDate turns a decimal year of the coal file into a date. The file counts days of 1/365.25 year from
// 31 December 1850, so 1851.2026 is day 74, which is 15 March 1851.
func CoalDate(x float64) time.Time {
	d := int(math.Round((x - 1851) * 365.25))
	return time.Date(1850, 12, 31, 0, 0, 0, 0, time.UTC).AddDate(0, 0, d)
}

// Lotka loads Lotka's law of the number of sons: per[n] is the number, out of 10 000 newborn white males of
// 1920 in the United States, who will have n sons, for n = 0 to 10.
func Lotka(dir string) ([]int, error) {
	_, rows, err := read(dir, "lotka1920.csv")
	if err != nil {
		return nil, err
	}
	per := make([]int, len(rows))
	for i, r := range rows {
		n, err := strconv.Atoi(r[0])
		if err != nil {
			return nil, err
		}
		if n != i {
			return nil, fmt.Errorf("lotka1920.csv: row %d has %d sons", i, n)
		}
		if per[i], err = strconv.Atoi(r[1]); err != nil {
			return nil, err
		}
	}
	return per, nil
}

// Extinction returns the smallest root in [0, 1] of f(s) = s, where f is the generating function of the
// offspring law p. It iterates s = f(s) from s = 0 until the step is below tol.
func Extinction(p []float64, tol float64) float64 {
	f := func(s float64) float64 {
		v := 0.0
		for n := len(p) - 1; n >= 0; n-- {
			v = v*s + p[n]
		}
		return v
	}
	s := 0.0
	for {
		t := f(s)
		if math.Abs(t-s) < tol {
			return t
		}
		s = t
	}
}

// Month is one month of the Mauna Loa record.
type Month struct {
	Year, Month int
	Average     float64 // monthly mean CO2 in ppm
	Deseason    float64 // the mean with the average seasonal cycle removed
	Days        int     // days of data, -1 if unknown
	Stdev       float64 // standard deviation of the days, negative if not available
	Unc         float64 // uncertainty of the monthly mean, negative if not available
}

// CO2 loads the 814 months from March 1958 to December 2025. Lines that start with # are comments.
func CO2(dir string) ([]Month, error) {
	f, err := os.Open(filepath.Join(dir, "co2_mm_mlo.txt"))
	if err != nil {
		return nil, err
	}
	defer f.Close()
	var out []Month
	sc := bufio.NewScanner(f)
	for sc.Scan() {
		line := sc.Text()
		if strings.HasPrefix(line, "#") || strings.TrimSpace(line) == "" {
			continue
		}
		fs := strings.Fields(line)
		if len(fs) != 8 {
			return nil, fmt.Errorf("co2_mm_mlo.txt: %q", line)
		}
		var m Month
		if m.Year, err = strconv.Atoi(fs[0]); err != nil {
			return nil, err
		}
		if m.Month, err = strconv.Atoi(fs[1]); err != nil {
			return nil, err
		}
		if m.Average, err = strconv.ParseFloat(fs[3], 64); err != nil {
			return nil, err
		}
		if m.Deseason, err = strconv.ParseFloat(fs[4], 64); err != nil {
			return nil, err
		}
		if m.Days, err = strconv.Atoi(fs[5]); err != nil {
			return nil, err
		}
		if m.Stdev, err = strconv.ParseFloat(fs[6], 64); err != nil {
			return nil, err
		}
		if m.Unc, err = strconv.ParseFloat(fs[7], 64); err != nil {
			return nil, err
		}
		out = append(out, m)
	}
	return out, sc.Err()
}
