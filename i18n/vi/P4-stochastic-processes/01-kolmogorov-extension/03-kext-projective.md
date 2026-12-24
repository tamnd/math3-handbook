---
title: Họ xạ ảnh
source: content/P4-stochastic-processes/01-kolmogorov-extension/03-kext-projective.md
source_hash: "338f69fe"
translator: agent
reviewed_by: ""
---

Cho $X$ là một quá trình với các phân phối hữu hạn chiều $\mu_J$. Với các tập hữu hạn $I \subseteq J$, @eq:kext-proj-compose cho $\mu_X \circ \pi_I^{-1} = (\mu_X \circ \pi_J^{-1}) \circ \pi_{JI}^{-1}$. Vậy phân phối trên $E^I$ là ảnh của phân phối trên $E^J$ khi ta quên đi các thời điểm của $J \setminus I$. @fig:kext-projection minh họa điều này với ba thời điểm.

::: figure fig:kext-projection {fig=p4-kext-projection width=1.0 panels=2}
Ánh xạ $\pi_{JI}$ với $J = \{t_1, t_2, t_3\}$ và $I = \{t_1, t_3\}$. (a) Một quỹ đạo $\omega$, các giá trị của nó tại ba thời điểm, và hai giá trị mà $\pi_{JI}$ giữ lại. (b) Các ánh xạ $\pi_J$, $\pi_I$ và $\pi_{JI}$, với $\pi_I = \pi_{JI} \circ \pi_J$.
:::

::: definition def:kext-projective-family (Họ xạ ảnh)
Cho $(E, \mathcal{E})$ là một không gian đo được và $T$ là một tập khác rỗng. Với mỗi tập hữu hạn khác rỗng $J \subseteq T$, cho $\mu_J$ là một xác suất trên $(E^J, \mathcal{E}^{\otimes J})$. Họ $(\mu_J)$ là một **họ độ đo xạ ảnh** khi
$$ \mu_J \circ \pi_{JI}^{-1} = \mu_I \qquad \text{với mọi tập hữu hạn khác rỗng } I \subseteq J \subseteq T . $$ {#eq:kext-projective}
:::

::: lean def:kext-projective-family
:::

Các phân phối hữu hạn chiều của mỗi quá trình tạo thành một họ xạ ảnh. Định lý mở rộng của @sec:kext-extension là chiều ngược lại.

Trong thực hành, các phân phối đi kèm với các danh sách thời điểm có thứ tự. Với mỗi danh sách $t_1, \ldots, t_k$ gồm các thời điểm phân biệt, cho $\nu_{t_1 \ldots t_k}$ là một phân phối trên $E^k$. Một họ như vậy xác định một họ xạ ảnh khi và chỉ khi, với mọi tập $B_i \in \mathcal{E}$ và mọi hoán vị $\sigma$ của $\{1, \ldots, k\}$,
$$ \nu_{t_{\sigma(1)} \ldots t_{\sigma(k)}}(B_{\sigma(1)} \times \cdots \times B_{\sigma(k)}) = \nu_{t_1 \ldots t_k}(B_1 \times \cdots \times B_k) , $$ {#eq:kext-permute}
$$ \nu_{t_1 \ldots t_k}(B_1 \times \cdots \times B_{k-1} \times E) = \nu_{t_1 \ldots t_{k-1}}(B_1 \times \cdots \times B_{k-1}) . $$ {#eq:kext-remove}
Thật vậy, @eq:kext-permute nói rằng phân phối phụ thuộc vào tập $J = \{t_1, \ldots, t_k\}$ chứ không phụ thuộc vào thứ tự. Cùng với nó, @eq:kext-remove bỏ đi một thời điểm bất kỳ, và bỏ đi nhiều lần sẽ cho mỗi $\pi_{JI}$. Các hộp tạo thành một π-hệ sinh ra $\mathcal{E}^{\otimes J}$, nên chỉ cần đẳng thức trên các hộp, theo @thm:pspace-law-unique. Ngược lại, cả hai điều kiện đều là trường hợp riêng của @eq:kext-projective.

## Ba nguồn của các họ tương thích

::: example ex:kext-products (Các tích)
Với mỗi $t \in T$, cho $\nu_t$ là một phân phối trên $E$, và cho $\mu_J = \bigotimes_{t \in J} \nu_t$ là phân phối tích. Với một hộp trên $I \subseteq J$,
$$ \mu_J\Big(\pi_{JI}^{-1}\Big(\prod_{t \in I} B_t\Big)\Big) = \prod_{t \in I} \nu_t(B_t) \prod_{t \in J \setminus I} \nu_t(E) = \mu_I\Big(\prod_{t \in I} B_t\Big) , $$
vì $\nu_t(E) = 1$. Vậy họ này là xạ ảnh. Một quá trình có các phân phối này có các giá trị $X_t$ độc lập với các phân phối $\nu_t$.
:::

Một hàm thực $K$ trên $T \times T$ là nửa xác định dương khi nó đối xứng và $\sum_{i, j} a_i a_j K(t_i, t_j) \ge 0$ với mọi danh sách hữu hạn các thời điểm $t_i$ và các số thực $a_i$. Khi đó mỗi ma trận $K_J = (K(s, t))_{s, t \in J}$ đối xứng và nửa xác định dương.

::: proposition prop:kext-gaussian-consistent (Các họ Gauss là tương thích)
Cho $m \colon T \to \mathbb{R}$, và cho $K$ là một hàm nửa xác định dương trên $T \times T$. Với một tập hữu hạn $J \subseteq T$, đặt $m_J = (m(t))_{t \in J}$ và $\mu_J = \mathcal{N}(m_J, K_J)$. Khi đó $(\mu_J)$ là một họ xạ ảnh.
:::

::: proof
Phân phối $\mu_J$ tồn tại theo phần 1 của @prop:lind-gaussian-linear. Với $I \subseteq J$, ánh xạ $\pi_{JI}$ là tuyến tính, $y \mapsto Ay$, trong đó $A$ là ma trận cỡ $I \times J$ với $A_{tt} = 1$ khi $t \in I$ và các phần tử khác bằng $0$. Cho $Y \sim \mathcal{N}(m_J, K_J)$. Theo phần 2 của @prop:lind-gaussian-linear, $AY \sim \mathcal{N}(A m_J, A K_J A^{\mathsf T})$. Vectơ $A m_J$ là $m_I$, còn ma trận $A K_J A^{\mathsf T}$ giữ lại các hàng và các cột của $K_J$ có chỉ số trong $I$, nên nó là $K_I$. Do đó $\mu_J \circ \pi_{JI}^{-1} = \mu_I$.
:::

::: lean prop:kext-gaussian-consistent
:::

Hiệp phương sai $\min(s, t)$ của @eq:kext-min-cov là nửa xác định dương trên $[0, \infty)$. Thật vậy, $\min(s, t) = \int_0^\infty \mathbf{1}_{[0, s]}(u) \mathbf{1}_{[0, t]}(u) \, du$, nên
$$ \sum_{i, j} a_i a_j \min(t_i, t_j) = \int_0^\infty \Big( \sum_i a_i \mathbf{1}_{[0, t_i]}(u) \Big)^2 du \ge 0 . $$
@fig:kext-consistency kiểm tra tính tương thích với các thời điểm $1, 2, 3$ và $1, 3$. Phép thử Go lấy tích phân hàm mật độ của $\mu_{\{1, 2, 3\}}$ theo giá trị ở giữa tại ba điểm $(y_1, y_3)$, và kết quả khớp với hàm mật độ của $\mu_{\{1, 3\}}$ đến $10^{-9}$. Tại $(0.5, 1)$ cả hai đều bằng $0.093299$.

::: figure fig:kext-consistency {fig=p4-kext-consistency width=1.0 panels=2}
Hai phân phối biên của họ Gauss với hiệp phương sai $\min(s, t)$ khớp nhau. (a) Các cặp $(y_1, y_3)$ của $500$ vectơ mô phỏng từ $\mu_{\{1, 2, 3\}}$, hạt giống numpy $3$, cùng các đường mức của hàm mật độ của $\mu_{\{1, 3\}}$. (b) Trên đường thẳng $y_1 = 0.5$, hàm mật độ của $\mu_{\{1, 2, 3\}}$ lấy tích phân theo $y_2$ (các điểm) và hàm mật độ của $\mu_{\{1, 3\}}$ (đường cong).
:::

Để lấy mẫu $\mathcal{N}(0, K_J)$, ta phân tích $K_J = L L^{\mathsf T}$ với một ma trận tam giác dưới $L$, và lấy $LZ$ với các $Z_i$ chuẩn tắc độc lập. Đây là phần 1 của @prop:lind-gaussian-linear.

::: algorithm alg:kext-gaussian-sample (Lấy mẫu một họ Gauss tại hữu hạn thời điểm) {lean="none: thư viện này chưa phát biểu nhân tử Cholesky và tính đúng đắn của nó"}
```go file=examples/P4/projective/projective.go region=gaussian
// CovMatrix returns the matrix K with K[i][j] = k(t[i], t[j]).
func CovMatrix(t []float64, k func(s, u float64) float64) [][]float64 {
    K := make([][]float64, len(t))
    for i := range t {
        K[i] = make([]float64, len(t))
        for j := range t {
            K[i][j] = k(t[i], t[j])
        }
    }
    return K
}

// Cholesky returns the lower triangular matrix L with L L^T = K, for a
// symmetric positive definite matrix K.
func Cholesky(K [][]float64) ([][]float64, error) {
    n := len(K)
    L := make([][]float64, n)
    for i := range L {
        L[i] = make([]float64, i+1)
        for j := 0; j <= i; j++ {
            s := K[i][j]
            for k := 0; k < j; k++ {
                s -= L[i][k] * L[j][k]
            }
            if i == j {
                if s <= 0 {
                    return nil, errors.New("projective: matrix not positive definite")
                }
                L[i][i] = math.Sqrt(s)
            } else {
                L[i][j] = s / L[j][j]
            }
        }
    }
    return L, nil
}

// GaussianSample returns L Z for a vector Z of independent standard normal
// variables. If L L^T = K, the result has the law N(0, K).
func GaussianSample(rng *rand.Rand, L [][]float64) []float64 {
    z := make([]float64, len(L))
    for i := range z {
        z[i] = rng.NormFloat64()
    }
    x := make([]float64, len(L))
    for i, row := range L {
        for j, l := range row {
            x[i] += l * z[j]
        }
    }
    return x
}

```
:::

Với $\min(s, t)$ tại các thời điểm $1, 2, 3$, nhân tử $L$ có các hàng $(1)$, $(1, 1)$ và $(1, 1, 1)$. Vậy $LZ = (Z_1, Z_1 + Z_2, Z_1 + Z_2 + Z_3)$ là bước ngẫu nhiên Gauss của phần mở đầu.

::: example ex:kext-markov-family (Các họ Markov)
Cho $P$ là một hạch Markov trên $E$ (@def:mkv-kernel) và $\mu$ là một phân phối trên $E$. Với các thời điểm $0 \le t_1 < \cdots < t_k$ trong $\mathbb{N}$, đặt
$$ \nu_{t_1 \ldots t_k}(B_1 \times \cdots \times B_k) = \int_{B_1} \mu P^{t_1}(dx_1) \int_{B_2} P^{t_2 - t_1}(x_1, dx_2) \cdots \int_{B_k} P^{t_k - t_{k-1}}(x_{k-1}, dx_k) , $$ {#eq:kext-markov-fdd}
và định nghĩa các thứ tự khác bằng @eq:kext-permute. Công thức cho các giá trị trên các hộp. Bước 1 của chứng minh trong @sec:kext-ionescu, với $\mu P^{t_1}$ và các hạch $P^{t_{i+1} - t_i}$, cho một phân phối duy nhất có các giá trị này, và các hộp xác định nó. Việc bỏ thời điểm cuối dùng $P^{t_k - t_{k-1}}(x, E) = 1$. Việc bỏ một thời điểm ở giữa $t_i$ dùng hợp thành $P^{t_i - t_{i-1}} P^{t_{i+1} - t_i} = P^{t_{i+1} - t_{i-1}}$ của @prop:mkv-kernel-compose. Việc bỏ thời điểm đầu dùng $(\mu P^{t_1}) P^{t_2 - t_1} = \mu P^{t_2}$. Vậy họ này là xạ ảnh. P3 đã kiểm tra trường hợp các thời điểm $1, \ldots, n$ (@ex:indep-markov-consistent).
:::

Hàm Go `MarkovFamily` tính các phân phối này trên một tập hữu hạn, và `Inconsistency` kiểm tra hai điều kiện.

::: algorithm alg:kext-consistency (Kiểm tra tính tương thích của một họ trên một tập hữu hạn)
```go file=examples/P4/projective/projective.go region=consistency
// Drop returns the image of the law under the map that deletes the
// coordinate i: the masses are summed over the value at the time Times[i].
func (l Law) Drop(i int) Law {
    k := len(l.Times)
    times := slices.Delete(slices.Clone(l.Times), i, i+1)
    p := make([]float64, len(l.P)/l.M)
    for c, mass := range l.P {
        d := digits(c, l.M, k)
        p[index(slices.Delete(d, i, i+1), l.M)] += mass
    }
    return Law{times, l.M, p}
}

// Permute returns the image of the law under the map that puts the
// coordinates in the order perm: the new coordinate j is the old perm[j].
func (l Law) Permute(perm []int) Law {
    k := len(l.Times)
    times := make([]int, k)
    for j, q := range perm {
        times[j] = l.Times[q]
    }
    p := make([]float64, len(l.P))
    e := make([]int, k)
    for c, mass := range l.P {
        d := digits(c, l.M, k)
        for j, q := range perm {
            e[j] = d[q]
        }
        p[index(e, l.M)] += mass
    }
    return Law{times, l.M, p}
}

// Family gives a law on {0, ..., M-1}^J for each list J of distinct times.
type Family func(times []int) Law

// Inconsistency tests a family on the list of times J. It compares the law
// of J with deletions and swaps of the laws of shorter or reordered lists,
// for each coordinate and each pair of neighbours. It returns the largest
// difference of two masses, which is 0 for a consistent family.
func Inconsistency(f Family, times []int) float64 {
    l := f(times)
    worst := 0.0
    cmp := func(a, b Law) {
        for c := range a.P {
            worst = math.Max(worst, math.Abs(a.P[c]-b.P[c]))
        }
    }
    for i := range times {
        if len(times) > 1 {
            cmp(l.Drop(i), f(slices.Delete(slices.Clone(times), i, i+1)))
        }
        if i+1 < len(times) {
            perm := make([]int, len(times))
            for j := range perm {
                perm[j] = j
            }
            perm[i], perm[i+1] = i+1, i
            cmp(l.Permute(perm), f(l.Permute(perm).Times))
        }
    }
    return worst
}

```
:::

::: lean alg:kext-consistency
:::

Lấy xích trên $\{0, 1, 2\}$ với các hàng $(0.9, 0.1, 0)$, $(0.2, 0.5, 0.3)$ và $(0, 0.4, 0.6)$, xuất phát tại $0$. Trên các danh sách thời điểm $(0, 2, 5)$, $(7, 1, 3, 4)$ và $(2, 0)$, phép thử trả về nhiều nhất $10^{-12}$. Phân phối tại các thời điểm $(1, 2)$ gán cho $(0, 0)$ khối lượng $0.81$, cho $(0, 1)$ khối lượng $0.09$ và cho $(1, 1)$ khối lượng $0.05$. Một họ không tương thích là phân phối của $\lvert J \rvert$ đồng xu độc lập với $\mathbb{P}(1) = 1 / (\lvert J \rvert + 1)$. Trên các thời điểm $(4, 0, 9)$, phép thử trả về $0.1181$.

::: check chk:kext-projective
1. Hãy chứng tỏ rằng $K(s, t) = st$ là nửa xác định dương trên $\mathbb{R}$, và tìm một quá trình có hiệp phương sai này.
2. Hãy kiểm tra @eq:kext-remove với hai đồng xu độc lập, mỗi thời điểm có $\mathbb{P}(1) = p$.
3. Với xích ở trên, hãy cộng các khối lượng của phân phối tại $(1, 2)$ có giá trị thứ hai bằng $0$, và so sánh với $(\mu P^2)(0)$.
:::
