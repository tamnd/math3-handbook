---
title: Luật lôgarit lặp
source: content/P4-stochastic-processes/11-brownian-paths/04-bpth-lil.md
source_hash: "9e2be3f6"
translator: agent
reviewed_by: ""
---

Bây giờ ta cố định điểm xuất phát và cho thời gian tăng. Đặt
$$ \psi(t) = \sqrt{2 t \log \log t} , \qquad t > e . $$ {#eq:bpth-psi}
Tại một thời điểm cố định $t$, xác suất để $B_t$ vượt quá $\psi(t)$ là nhỏ, nhưng quỹ đạo có rất nhiều cơ hội. P3 phát biểu câu trả lời cho tổng các biến i.i.d. mà không chứng minh (@prop:slaw-lil). Ta chứng minh nó cho chuyển động Brown. Trước hết ta cần giá trị lớn nhất trên một khoảng thời gian.

::: lemma lem:bpth-maximal (Bất đẳng thức Lévy cho quỹ đạo) {lean="none: chứng minh cần nguyên lý phản xạ hoặc bất đẳng thức Doob trong thời gian liên tục, mà Lean chưa có"}
Với $T > 0$ và $\lambda > 0$,
$$ \mathbb{P}\Big( \sup_{0 \le s \le T} B_s \ge \lambda \Big) \le 2 \, \mathbb{P}(B_T \ge \lambda) . $$
:::

::: proof
Cho $0 < \mu < \lambda$. Các giá trị lưới $B(kT 2^{-j})$, $1 \le k \le 2^j$, là tổng của các biến đối xứng độc lập. Theo @prop:slaw-levy-inequality, giá trị lớn nhất của chúng không nhỏ hơn $\mu$ với xác suất không vượt quá $2 \, \mathbb{P}(B_T \ge \mu)$. Do quỹ đạo liên tục, các biến cố mà giá trị lớn nhất trên lưới $j$ lớn hơn $\mu$ tăng lên biến cố $\{\sup_{s \le T} B_s > \mu\}$ khi $j \to \infty$. Vậy
$$ \mathbb{P}\Big( \sup_{s \le T} B_s \ge \lambda \Big) \le \mathbb{P}\Big( \sup_{s \le T} B_s > \mu \Big) \le 2 \, \mathbb{P}(B_T \ge \mu) , $$
và vế phải dần về $2 \, \mathbb{P}(B_T \ge \lambda)$ khi $\mu \uparrow \lambda$.
:::

::: theorem thm:bpth-lil (Luật lôgarit lặp cho chuyển động Brown) {lean="none: luật lôgarit lặp cho chuyển động Brown có một chứng minh dài mà Lean chưa có"}
Hầu chắc chắn
$$ \limsup_{t \to \infty} \frac{B_t}{\sqrt{2 t \log \log t}} = 1 \qquad \text{và} \qquad \liminf_{t \to \infty} \frac{B_t}{\sqrt{2 t \log \log t}} = -1 . $$
:::

::: proof
*Cận trên.* Cho $\varepsilon > 0$, và chọn $q > 1$ sao cho $(1 + \varepsilon)^2 > q$. Theo @lem:bpth-maximal và @lem:bpth-tails, với mọi $n$ đủ lớn,
$$ \mathbb{P}\Big( \sup_{s \le q^n} B_s \ge (1 + \varepsilon) \psi(q^{n-1}) \Big) \le 2 \, \mathbb{P}\Big( Z \ge (1 + \varepsilon) \sqrt{\tfrac{2}{q} \log \log q^{n-1}} \Big) \le \big((n - 1) \log q\big)^{-(1 + \varepsilon)^2 / q} . $$
Số mũ nhỏ hơn $-1$, nên các số này có tổng hữu hạn. Theo bổ đề Borel-Cantelli thứ nhất, hầu chắc chắn với mọi $n$ đủ lớn và mọi $t \in [q^{n-1}, q^n]$ ta có $B_t \le (1 + \varepsilon) \psi(q^{n-1}) \le (1 + \varepsilon) \psi(t)$, vì $\psi$ tăng. Vậy hầu chắc chắn giới hạn trên không vượt quá $1 + \varepsilon$. Lấy $\varepsilon = \frac1k$ với $k = 1, 2, \ldots$

*Cận dưới.* Cho $q \ge 2$ là một số nguyên, và đặt $D_n = B_{q^n} - B_{q^{n-1}}$. Các số gia này độc lập, và $D_n \sim N(0, \theta^2 q^n)$ với $\theta = \sqrt{1 - 1/q}$. Đặt $x_n = \sqrt{2 \log(n \log q)}$. Với mọi $n$ đủ lớn, @lem:bpth-tails cho
$$ \mathbb{P}\big( D_n \ge \theta \, \psi(q^n) \big) = \mathbb{P}(Z \ge x_n) \ge \frac{\varphi(x_n)}{2 x_n} = \frac{1}{2 \sqrt{2\pi} \, x_n \, n \log q} . $$
Tổng của $1 / (n \sqrt{\log n})$ là vô hạn, nên theo bổ đề Borel-Cantelli thứ hai (@thm:borel-cantelli-second), hầu chắc chắn $D_n \ge \theta \psi(q^n)$ với vô hạn $n$. Cận trên cho chuyển động Brown $-B$ cho $B_{q^{n-1}} \ge -2 \psi(q^{n-1}) \ge -2 \psi(q^n) / \sqrt q$ với mọi $n$ đủ lớn, hầu chắc chắn. Vậy với vô hạn $n$
$$ B_{q^n} = D_n + B_{q^{n-1}} \ge \Big( \sqrt{1 - \tfrac1q} - \tfrac{2}{\sqrt q} \Big) \psi(q^n) . $$
Hầu chắc chắn điều này đúng với mọi số nguyên $q \ge 2$, và biểu thức trong ngoặc dần về $1$ khi $q \to \infty$. Vậy giới hạn trên không nhỏ hơn $1$. Khẳng định về giới hạn dưới chính là khẳng định về giới hạn trên cho $-B$.
:::

Các thời điểm $q^n$ cách nhau rất xa. Điều này làm cho các số gia $D_n$ gần lớn bằng các giá trị $B_{q^n}$, nên các giá trị này hành xử như những phép thử độc lập. Đến thời điểm $q^n$ đã có $n$ phép thử, và $\log n$ xấp xỉ $\log \log q^n$. Lôgarit kép đến từ đây.

::: corollary cor:bpth-local-lil (Luật tại thời điểm 0) {lean="none: chứng minh dựa vào luật lôgarit lặp cho chuyển động Brown, mà Lean chưa có"}
Cho $s \ge 0$. Hầu chắc chắn
$$ \limsup_{h \downarrow 0} \frac{B_{s+h} - B_s}{\sqrt{2 h \log \log(1/h)}} = 1 \qquad \text{và} \qquad \liminf_{h \downarrow 0} \frac{B_{s+h} - B_s}{\sqrt{2 h \log \log(1/h)}} = -1 . $$
:::

::: proof
Nhờ phép dịch của @thm:brown-invariance, ta có thể lấy $s = 0$. Theo phép nghịch đảo thời gian, $X_0 = 0$, $X_t = t B_{1/t}$ là một chuyển động Brown. Với $t = 1/h$ ta có $X_{1/h} = B_h / h$, và
$$ \frac{X_{1/h}}{\psi(1/h)} = \frac{B_h}{h \sqrt{(2/h) \log \log(1/h)}} = \frac{B_h}{\sqrt{2 h \log \log(1/h)}} . $$
Khi $h \downarrow 0$, @thm:bpth-lil áp dụng cho $X$ cho cả hai giới hạn.
:::

@fig:bpth-inversion minh họa ánh xạ $B \mapsto X$ cho một quỹ đạo.

::: figure fig:bpth-inversion {fig=p4-bpth-inversion width=1.0 panels=2}
Phép nghịch đảo thời gian của một quỹ đạo mô phỏng, từ hạt giống numpy $6$. (a) Quỹ đạo $B$ trên $[0, 4]$. (b) Quỹ đạo $X_t = t B_{1/t}$ trên $[0, 4]$, dựng từ cùng các giá trị. Đoạn của $B$ trên $[1, 4]$ cho đoạn của $X$ trên $[\frac14, 1]$ với cùng màu, và ngược lại. Các giá trị tại thời điểm $1$ trùng nhau.
:::

Biến cố không đáng kể trong hệ quả phụ thuộc vào $s$. Giờ đây ba cỡ của một số gia trên khoảng thời gian $h$ đã rõ. Tại một thời điểm cố định $s$ và với $h$ cố định, cỡ đó là $\sqrt h$. Tại một $s$ cố định, số gia lớn nhất dọc theo $h \downarrow 0$ lớn hơn theo thừa số $\sqrt{2 \log \log(1/h)}$. Với $s$ tệ nhất, thừa số là $\sqrt{2 \log(1/h)}$. Với $h = 2^{-20}$, hai thừa số là $2.29$ và $5.27$.

## Một giới hạn không mô phỏng nào cho thấy {#sec:bpth-lil-slow}

Lôgarit kép tăng chậm đến mức một mô phỏng thông thường chỉ phủ một khoảng rất nhỏ của nó. Tại $t = 10^6$, cận là $\psi(t) = 2.29 \sqrt t$, và $B_t$ vượt quá nó với xác suất $0.011$. Tại $t = 10^{100}$ ta có $\psi(t) = 3.30 \sqrt t$. Để đi xa hơn, @alg:bpth-lil mô phỏng $B_t / \sqrt t$ tại các thời điểm $t = e^{kd}$. Các bước có đúng phân phối Gauss.

::: algorithm alg:bpth-lil (Thương của luật lôgarit lặp trên một đồng hồ lôgarit) {lean="none: thư viện này chỉ có một đồng nhất thức, chưa có phân phối của quỹ đạo và chương trình"}
```go file=examples/P4/bmpaths/bmpaths.go region=lil
// LogPath returns B(t)/sqrt(t) at the times t = e^(kd) for k = 0, ..., n.
// From t to t' the value is multiplied by sqrt(t/t'), and the increment
// B(t') - B(t) adds a normal variable with the variance 1 - t/t'.
func LogPath(rng *rand.Rand, n int, d float64) []float64 {
    keep, sd := math.Exp(-d/2), math.Sqrt(-math.Expm1(-d))
    x := make([]float64, n+1)
    x[0] = rng.NormFloat64()
    for k := 1; k <= n; k++ {
        x[k] = keep*x[k-1] + sd*rng.NormFloat64()
    }
    return x
}

// Peaks returns, for each j = 1, 2, ..., the largest B(t)/sqrt(2 t log log t)
// over the times of the path with 2^j <= log t < 2^(j+1).
func Peaks(x []float64, d float64) []float64 {
    var out []float64
    end := float64(len(x)-1) * d
    for lo := 2.0; 2*lo <= end; lo *= 2 {
        top := math.Inf(-1)
        for k := int(math.Ceil(lo / d)); float64(k)*d < 2*lo; k++ {
            top = max(top, x[k]/math.Sqrt(2*math.Log(float64(k)*d)))
        }
        out = append(out, top)
    }
    return out
}
```
:::

Với $d = \frac1{16}$ và $2^{21}$ bước, đồng hồ đạt tới $\log t = 2^{17}$. Các thương lớn nhất $B_t / \psi(t)$ trên các khối $2^j \le \log t < 2^{j+1}$, từ hạt giống Go $1$, với $j = 4, 8, 12$ và $16$ là:
$$ 0.833 , \quad 0.964 , \quad 0.855 , \quad 0.981 . $$
Khối $j = 7$ của cùng quỹ đạo cho $1.183$. Các hạt giống khác cũng cho giá trị trên $1$ ở một số khối, và @fig:bpth-lil cho thấy một trong số đó. Khối cuối kết thúc tại $t = e^{131072}$, nơi $\log \log t$ chỉ bằng $11.8$. Các số này có cỡ đúng. Chúng không phải bằng chứng cho giới hạn $1$, và định lý không cần đến chúng.

::: figure fig:bpth-lil {fig=p4-bpth-lil width=1.0 panels=2}
Hai quỹ đạo mô phỏng và các đường cong $\pm \psi(t)$, nét đứt. (a) Một quỹ đạo với $2^{20}$ bước độ dài $1$, từ hạt giống numpy $5$. (b) Thương $B_t / \psi(t)$ trên một đồng hồ lôgarit từ $\log t = 8$ đến $2^{17}$, từ hạt giống numpy $4$. Quỹ đạo cắt mức $1$ ở một số khối và nằm dưới mức đó ở các khối khác, và hình không thể cho thấy giới hạn trên.
:::

Chương 13 nhúng một tổng các biến i.i.d. vào một chuyển động Brown và chuyển @thm:bpth-lil sang các tổng đó, như P3 đã hứa.

::: check chk:bpth-lil
1. Tính $\psi(10^6)$ và so sánh với độ lệch chuẩn của $B_{10^6}$.
2. Chứng minh cận dưới dùng cận trên ở chỗ nào?
3. Tìm $\limsup_{t \to \infty} B_t / \sqrt{t \log t}$ và $\limsup_{t \to \infty} B_t / \sqrt t$, hầu chắc chắn.
:::
