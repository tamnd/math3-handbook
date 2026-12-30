---
title: Biến phân bậc hai và quỹ đạo gồ ghề
source: content/P3-probability-theory/13-brownian-motion/05-brown-paths.md
source_hash: "e75ac1ce"
translator: agent
reviewed_by: ""
---

Lấy một quỹ đạo trên $[0, 1]$ từ cách dựng của Lévy ở mức $16$ (Go, hạt giống $5$). Dọc theo phân hoạch nhị phân với bước lưới $2^{-j}$, ta cộng các bình phương của các số gia, và cả các giá trị tuyệt đối của chúng.

| bước lưới | $2^{-4}$ | $2^{-8}$ | $2^{-12}$ | $2^{-16}$ |
| --- | --- | --- | --- | --- |
| $\sum (\Delta B)^2$ | $1.2740$ | $0.9553$ | $1.0112$ | $0.9957$ |
| $\sum \lvert \Delta B \rvert$ | $3.36$ | $12.52$ | $51.06$ | $204.11$ |
| $\sqrt{2/\pi} \, 2^{j/2}$ | $3.19$ | $12.77$ | $51.06$ | $204.26$ |

Các tổng bình phương ổn định quanh $1$, độ dài của khoảng. Các tổng giá trị tuyệt đối tăng gấp đôi mỗi khi bước lưới giảm $4$ lần, và chúng bám theo $\sqrt{2/\pi} \, 2^{j/2}$. Một hàm trơn thì hành xử theo chiều ngược lại. @fig:brown-quadratic-variation vẽ ba quỹ đạo.

::: figure fig:brown-quadratic-variation {fig=p3-brown-quadratic-variation width=1.0 panels=2}
Ba quỹ đạo từ cách dựng của Lévy ở mức $16$, từ hạt giống numpy $5$. (a) Tổng bình phương các số gia dọc theo phân hoạch nhị phân với bước lưới $2^{-j}$, với $j = 0, \ldots, 16$. Các tổng ổn định quanh $1$. (b) Lôgarit cơ số $2$ của tổng các giá trị tuyệt đối của số gia, cùng đường nét đứt $\log_2\big(\sqrt{2/\pi} \, 2^{j/2}\big)$.
:::

::: definition def:brown-quadratic-variation (Biến phân bậc hai)
Cho $f : [0, t] \to \mathbb{R}$, và cho $\pi$ là một phân hoạch $0 = t_0 < t_1 < \cdots < t_m = t$ với bước lưới $\lvert \pi \rvert = \max_k (t_k - t_{k-1})$. Đặt
$$ Q(f, \pi) = \sum_{k=1}^{m} \big(f(t_k) - f(t_{k-1})\big)^2 . $$
Nếu $Q(f, \pi_n) \to q$ dọc theo một dãy phân hoạch với $\lvert \pi_n \rvert \to 0$, thì $f$ có **biến phân bậc hai** $q$ trên $[0, t]$ dọc theo $(\pi_n)$.
:::

::: lean def:brown-quadratic-variation
:::

Một hàm có đạo hàm liên tục có biến phân bậc hai bằng $0$: theo định lý giá trị trung bình, $Q(f, \pi) \le \max \lvert f' \rvert^2 \sum_k (t_k - t_{k-1})^2 \le \max \lvert f' \rvert^2 \, \lvert \pi \rvert \, t$.

::: theorem thm:brown-quadratic-variation (Biến phân bậc hai của chuyển động Brown)
Cho $B$ là một chuyển động Brown, $t > 0$, và $(\pi_n)$ là các phân hoạch của $[0, t]$ với $\lvert \pi_n \rvert \to 0$. Khi đó
$$ \mathbb{E}\big[(Q(B, \pi_n) - t)^2\big] = 2 \sum_k (t_k - t_{k-1})^2 \le 2 \lvert \pi_n \rvert \, t \to 0 . $$
Nếu $\sum_n \lvert \pi_n \rvert < \infty$, chẳng hạn với các phân hoạch nhị phân, thì $Q(B, \pi_n) \to t$ hầu chắc chắn.
:::

::: proof
Viết $\Delta_k = B_{t_k} - B_{t_{k-1}}$ và $h_k = t_k - t_{k-1}$. Khi đó $Q(B, \pi) - t = \sum_k (\Delta_k^2 - h_k)$. Các số hạng độc lập với kỳ vọng $0$, và vì $\mathbb{E} \Delta_k^4 = 3 h_k^2$, mỗi số hạng có phương sai $3h_k^2 - h_k^2 = 2h_k^2$. Phương sai của tổng là $2 \sum_k h_k^2 \le 2 \lvert \pi \rvert \sum_k h_k = 2 \lvert \pi \rvert \, t$. Với khẳng định thứ hai, bất đẳng thức Chebyshev cho $\mathbb{P}\big(\lvert Q(B, \pi_n) - t \rvert > \varepsilon\big) \le 2 \lvert \pi_n \rvert t / \varepsilon^2$. Các cận này có tổng hữu hạn, và Borel và Cantelli (P1, @thm:borel-cantelli-first) cho giới hạn hầu chắc chắn.
:::

::: lean thm:brown-quadratic-variation
:::

Phép thử Go kiểm tra phương sai này. Với phân hoạch đều của $[0, 1]$ thành $64$ phần, phương sai là $2 \cdot 64 \cdot 64^{-2} = 0.03125$. Trên $20\,000$ quỹ đạo từ hạt giống $6$, trung bình của $Q$ là $0.9984$ và phương sai mẫu của nó là $0.03171$.

::: algorithm alg:brown-quadratic-variation (Biến phân bậc hai dọc theo các phân hoạch nhị phân) {lean="none: được các phép thử Go kiểm tra"}
```go file=examples/P3/brownian/brownian.go region=qv
// QuadVar returns the sums of squared increments of a path given at the
// times k 2^-L, k = 0, ..., 2^L, along the dyadic partitions of mesh 2^-j
// for j = 0, ..., L. Entry j uses every 2^(L-j)-th point.
func QuadVar(b []float64) []float64 {
    m := len(b) - 1
    var out []float64
    for step := m; step >= 1; step /= 2 {
        q := 0.0
        for k := step; k <= m; k += step {
            d := b[k] - b[k-step]
            q += d * d
        }
        out = append(out, q)
    }
    return out
}

```
:::

::: proposition prop:brown-unbounded-variation (Biến phân không bị chặn)
Hầu chắc chắn, $B$ có biến phân toàn phần vô hạn trên mọi khoảng $[s, t]$ với $s < t$.
:::

::: proof
Cố định các số hữu tỉ $s < t$, và cho $\pi_n$ là các phân hoạch nhị phân của $[s, t]$. Đặt $V(B, \pi) = \sum_k \lvert \Delta_k \rvert$. Khi đó
$$ Q(B, \pi_n) \le \max_k \lvert \Delta_k \rvert \cdot V(B, \pi_n) . $$
Theo @thm:brown-quadratic-variation, áp dụng cho chuyển động được dịch của @thm:brown-invariance, $Q(B, \pi_n) \to t - s > 0$ hầu chắc chắn. Quỹ đạo liên tục đều trên $[s, t]$, nên $\max_k \lvert \Delta_k \rvert \to 0$. Do đó $V(B, \pi_n) \to \infty$. Các cặp số hữu tỉ là đếm được, và mỗi khoảng chứa một cặp như vậy.
:::

::: lean prop:brown-unbounded-variation
:::

Biến phân trung bình trong bảng là $\mathbb{E} \lvert \Delta_k \rvert = \sqrt{2 h / \pi}$ cộng lại trên $2^j$ phần có độ dài $h = 2^{-j}$, cho ra $\sqrt{2/\pi} \, 2^{j/2}$. Vậy không thể định nghĩa tích phân Stieltjes $\int f \, dB$ theo từng quỹ đạo cho các hàm dưới dấu tích phân liên tục tổng quát, chẳng hạn $f = B$. Thay vào đó, tích phân Itô trong P6 dùng @thm:brown-quadratic-variation, qua quy tắc $(dB_t)^2 = dt$.

## Không đâu có đạo hàm

@fig:brown-zoom vẽ một quỹ đạo trên ba cửa sổ. Hình phóng to hai lần, mỗi lần theo hệ số $16$ về thời gian. Khi phóng to, ta không thấy một đường cong thẳng hơn như với một hàm khả vi.

::: figure fig:brown-zoom {fig=p3-brown-zoom width=1.0 panels=3}
Một quỹ đạo từ cách dựng của Lévy ở mức $18$, từ hạt giống numpy $6$, trên các cửa sổ có độ rộng $1$, $\frac1{16}$ và $\frac1{256}$ quanh $t = 0.4$, mỗi cửa sổ với $1024$ bước. Khung trong mỗi ô ở hai ô đầu đánh dấu cửa sổ tiếp theo. Biên độ trên một cửa sổ có độ rộng $h$ có cấp $\sqrt{h}$, nên thang dọc co lại $4$ lần sau mỗi lần phóng to.
:::

::: theorem thm:brown-nowhere-differentiable (Tính không đâu khả vi)
Hầu chắc chắn, quỹ đạo $t \mapsto B_t$ không có đạo hàm hữu hạn tại bất kỳ điểm nào của $[0, \infty)$.
:::

::: proof
Nhờ phép dịch của @thm:brown-invariance, chỉ cần xét các điểm $t \in [0, 1)$. Giả sử $B$ có đạo hàm tại $t$. Khi đó có $M$ và $m$ với $\lvert B_s - B_t \rvert \le M (s - t)$ với mọi $s \in [t, t + 4/m]$. Gọi tập các quỹ đạo có một điểm $t$ như vậy, với $M$ và $m$ cho trước, là tập $A_{M,m}$. Ta chỉ ra rằng $A_{M,m}$ nằm trong các biến cố có xác suất nhỏ tùy ý.

Cho $n \ge m$, và cho $k$ là số nguyên với $(k - 1)/n \le t < k/n$, nên $1 \le k \le n$. Với $j = k + 1, k + 2, k + 3$, cả $j/n$ và $(j - 1)/n$ đều nằm trong $[t, t + 4/n]$. Vậy
$$ \lvert B_{j/n} - B_{(j-1)/n} \rvert \le \lvert B_{j/n} - B_t \rvert + \lvert B_t - B_{(j-1)/n} \rvert \le \frac{8M}{n} . $$
Do đó $A_{M,m}$ nằm trong biến cố
$$ \Omega_{M,n} = \bigcup_{k=1}^{n} \bigcap_{j=k+1}^{k+3} \Big\{ \lvert B_{j/n} - B_{(j-1)/n} \rvert \le \frac{8M}{n} \Big\} . $$
Ba số gia này độc lập với phân phối $N(0, 1/n)$, và hàm mật độ của $N(0, 1)$ không quá $1/\sqrt{2\pi}$. Vậy
$$ \mathbb{P}(\Omega_{M,n}) \le n \, \mathbb{P}\Big( \lvert Z \rvert \le \frac{8M}{\sqrt{n}} \Big)^3 \le n \Big( \frac{16 M}{\sqrt{2\pi n}} \Big)^3 \to 0 . $$
Vậy $A_{M,m}$ nằm trong một biến cố có xác suất $0$. Hợp của đếm được các tập $A_{M,m}$ chứa mọi quỹ đạo có đạo hàm tại một điểm nào đó trong $[0, 1)$.
:::

::: lean thm:brown-nowhere-differentiable
:::

Chứng minh này là của Dvoretzky, Erdős và Kakutani [@dvoretzky1961]. Cần đến ba số gia: với hai số gia, cận là $n \cdot (16M)^2 / (2\pi n)$, không tiến tới $0$. Chứng minh thậm chí chỉ ra rằng không có điểm nào có $\limsup_{s \downarrow t} \lvert B_s - B_t \rvert / (s - t) < \infty$. Paley, Wiener và Zygmund đã chứng minh định lý này đầu tiên, năm 1933 [@paley1933b].

Hãy so sánh điều này với N3, Chương 9. Hàm Weierstrass (N3, @def:baire-weierstrass-function) là một hàm liên tục tường minh không có đạo hàm (N3, @prop:baire-weierstrass-function). Định lý Baire chỉ ra rằng các hàm như vậy tạo thành một tập phần dư trong $C[0, 1]$ (N3, @thm:baire-nowhere-differentiable). @thm:brown-nowhere-differentiable nói rằng chúng chiếm toàn bộ độ đo Wiener. Ở đây hai khái niệm “điển hình” trùng nhau.

::: check chk:brown-paths
1. Hãy tìm $Q(f, \pi)$ với $f(s) = s$ và phân hoạch đều của $[0, 1]$ thành $n$ phần. Giới hạn của nó là gì?
2. Hãy tìm $\mathbb{E}\, Q(B, \pi)$ và $\operatorname{Var} Q(B, \pi)$ với phân hoạch $0 < \frac14 < 1$ của $[0, 1]$.
3. Hãy tìm phân phối của $B_t / t$. Xác suất $\mathbb{P}(\lvert B_t / t \rvert > 1)$ có tiến tới $0$ khi $t \downarrow 0$ không? Điều này nói gì về đạo hàm của $B$ tại $0$?
:::
