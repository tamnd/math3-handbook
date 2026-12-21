package data

import (
	"fmt"
	"math"
	"strings"
	"testing"
	"time"
)

const dir = "."

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6f, want %.6f", what, got, want)
	}
}

func same(t *testing.T, what string, got, want int) {
	t.Helper()
	if got != want {
		t.Errorf("%s = %d, want %d", what, got, want)
	}
}

func TestRain(t *testing.T) {
	days, err := Rain(dir)
	if err != nil {
		t.Fatal(err)
	}
	same(t, "days", len(days), 2708)
	wet, trace, winters := 0, 0, 0
	total, least := 0.0, math.Inf(1)
	for k, d := range days {
		if d.Wet() {
			wet++
			least = math.Min(least, d.Prcp)
		}
		if d.Trace {
			trace++
			if d.Prcp != 0 {
				t.Errorf("%v: trace with %v mm", d.Date, d.Prcp)
			}
		}
		total += d.Prcp
		if d.Date.Month() == time.December && d.Date.Day() == 1 {
			winters++
		}
		if k > 0 && d.Date.Sub(days[k-1].Date) != 24*time.Hour && d.Date.Month() != time.December {
			t.Errorf("gap before %v", d.Date)
		}
	}
	same(t, "winters", winters, 30)
	same(t, "wet days", wet, 536)
	same(t, "traces", trace, 98)
	near(t, "least wet amount", least, 0.3, 1e-9)
	near(t, "rain per winter", total/30, 236.7, 0.05)
	near(t, "fraction of wet days", float64(wet)/float64(len(days)), 0.1979, 5e-5)

	n := Transitions(days)
	same(t, "dry to dry", n[0][0], 1879)
	same(t, "dry to wet", n[0][1], 269)
	same(t, "wet to dry", n[1][0], 265)
	same(t, "wet to wet", n[1][1], 265)
	same(t, "pairs", n[0][0]+n[0][1]+n[1][0]+n[1][1], 2708-30)
	a := float64(n[0][1]) / float64(n[0][0]+n[0][1])
	b := float64(n[1][0]) / float64(n[1][0]+n[1][1])
	near(t, "P(wet | dry)", a, 0.1252, 5e-5)
	near(t, "P(dry | wet)", b, 0.5, 1e-12)
	near(t, "stationary wet", a/(a+b), 0.2003, 5e-5)
	near(t, "1 - a - b", 1-a-b, 0.3748, 5e-5)
}

func TestClarke(t *testing.T) {
	rows, err := Clarke(dir)
	if err != nil {
		t.Fatal(err)
	}
	same(t, "classes", len(rows), 6)
	squares, hits := 0, 0
	for k, r := range rows {
		squares += r.Squares
		if k < 5 {
			hits += k * r.Squares
		}
	}
	same(t, "squares", squares, 576)
	// The bombs in the last class are the rest of the 537.
	same(t, "hits in the last class", 537-hits, 7)
	lam := 537.0 / 576
	near(t, "rate", lam, 0.9323, 5e-5)
	p, tail, chi := math.Exp(-lam), 1.0, 0.0
	for k, r := range rows {
		e := 576 * p
		if k == 5 {
			e = 576 * tail
		}
		near(t, "expected "+r.Hits, e, r.Expected, 0.005)
		d := float64(r.Squares) - r.Expected
		chi += d * d / r.Expected
		tail -= p
		p *= lam / float64(k+1)
	}
	near(t, "chi-square", chi, 1.17, 0.005)
}

func TestEarthquakes(t *testing.T) {
	qs, err := Earthquakes(dir)
	if err != nil {
		t.Fatal(err)
	}
	same(t, "earthquakes", len(qs), 457)
	big, years := 0, map[int]int{}
	for k, q := range qs {
		if q.Mag < 7 {
			t.Errorf("%v: magnitude %v", q.Time, q.Mag)
		}
		if q.Mag >= 8 {
			big++
		}
		if y := q.Time.Year(); y < 1990 || y > 2019 {
			t.Errorf("%v: outside 1990 to 2019", q.Time)
		}
		if k > 0 && q.Time.Before(qs[k-1].Time) {
			t.Errorf("%v: out of order", q.Time)
		}
		years[q.Time.Year()]++
	}
	same(t, "magnitude 8 or more", big, 30)
	same(t, "magnitude 7 to 7.99", len(qs)-big, 427)
	same(t, "years", len(years), 30)
	mean := float64(len(qs)) / 30
	v := 0.0
	for _, c := range years {
		v += (float64(c) - mean) * (float64(c) - mean)
	}
	near(t, "mean per year", mean, 15.23, 0.005)
	near(t, "variance per year", v/29, 12.87, 0.005)
	same(t, "fewest", years[2017], 7)
	same(t, "most", years[2010], 24)
	for y, c := range years {
		if c < 7 || c > 24 {
			t.Errorf("%d: %d earthquakes", y, c)
		}
	}
}

func TestCoal(t *testing.T) {
	x, err := Coal(dir)
	if err != nil {
		t.Fatal(err)
	}
	same(t, "disasters", len(x), 191)
	first, last := CoalDate(x[0]), CoalDate(x[len(x)-1])
	if first.Format("2006-01-02") != "1851-03-15" || last.Format("2006-01-02") != "1962-03-22" {
		t.Errorf("first %v, last %v", first, last)
	}
	before, ties := 0, 0
	for k, v := range x {
		if math.Abs((v-1851)*365.25-math.Round((v-1851)*365.25)) > 1e-6 {
			t.Errorf("row %d: %v is not a whole day", k, v)
		}
		if CoalDate(v).Year() < 1891 {
			before++
		}
		if k > 0 && v < x[k-1] {
			t.Errorf("row %d: out of order", k)
		}
		if k > 0 && v == x[k-1] {
			ties++
		}
	}
	same(t, "before 1891", before, 125)
	same(t, "same day", ties, 1)
	near(t, "mean gap in days", last.Sub(first).Hours()/24/190, 213.4, 0.05)
}

func TestLotka(t *testing.T) {
	per, err := Lotka(dir)
	if err != nil {
		t.Fatal(err)
	}
	same(t, "classes", len(per), 11)
	sum, m := 0, 0
	for n, c := range per {
		sum += c
		m += n * c
	}
	same(t, "sum", sum, 9999)
	p := make([]float64, len(per))
	for n, c := range per {
		p[n] = float64(c) / float64(sum)
	}
	near(t, "mean", float64(m)/float64(sum), 1.1451, 5e-5)
	near(t, "P(no son)", p[0], 0.4981, 5e-5)
	near(t, "extinction", Extinction(p, 1e-12), 0.8797, 5e-5)
}

func TestCO2(t *testing.T) {
	ms, err := CO2(dir)
	if err != nil {
		t.Fatal(err)
	}
	same(t, "months", len(ms), 814)
	a, b := ms[0], ms[len(ms)-1]
	if a.Year != 1958 || a.Month != 3 || b.Year != 2025 || b.Month != 12 {
		t.Errorf("from %d-%d to %d-%d", a.Year, a.Month, b.Year, b.Month)
	}
	near(t, "March 1958", a.Average, 315.71, 1e-9)
	near(t, "December 2025", b.Average, 427.49, 1e-9)
	var s1959, s2025 float64
	neg, unc := 0, 0
	var filled []string // NOAA months, from May 1974, with a negative standard deviation
	for k, m := range ms {
		if k > 0 && 12*m.Year+m.Month != 12*ms[k-1].Year+ms[k-1].Month+1 {
			t.Errorf("gap before %d-%d", m.Year, m.Month)
		}
		switch m.Year {
		case 1959:
			s1959 += m.Average
		case 2025:
			s2025 += m.Average
		}
		if m.Stdev < 0 {
			neg++
			if 12*m.Year+m.Month >= 12*1974+5 {
				filled = append(filled, fmt.Sprintf("%d-%02d", m.Year, m.Month))
			}
		}
		if m.Unc < 0 {
			unc++
		}
	}
	near(t, "mean of 1959", s1959/12, 315.98, 0.005)
	near(t, "mean of 2025", s2025/12, 427.35, 0.005)
	same(t, "months with no standard deviation", neg, 196)
	same(t, "months with no uncertainty", unc, 194)
	if strings.Join(filled, " ") != "1975-12 1984-04" {
		t.Errorf("filled NOAA months %v", filled)
	}
}
