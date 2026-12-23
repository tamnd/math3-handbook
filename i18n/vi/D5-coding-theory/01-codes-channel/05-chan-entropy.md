---
title: "Hàm entropy và thể tích của một quả cầu"
source: content/D5-coding-theory/01-codes-channel/05-chan-entropy.md
source_hash: "2bc9a775"
translator: agent
reviewed_by: ""
---

Trên kênh nhị phân đối xứng, nhiễu $z$ có khoảng $pn$ chữ số 1. Có khoảng $2^{h(p) n}$ từ chứa khoảng $pn$ chữ số 1, và mục này tìm số mũ đó.

::: definition def:chan-entropy (Các hàm entropy)
**Hàm entropy nhị phân** là
$$ h(x) = -x \log_2 x - (1 - x) \log_2 (1 - x) \quad (0 \le x \le 1) , $$
với $0 \log_2 0 = 0$. Với một số nguyên $q \ge 2$, **hàm entropy q-phân** là
$$ h_q(x) = x \log_q (q - 1) - x \log_q x - (1 - x) \log_q (1 - x) \quad (0 \le x \le 1) . $$
:::

::: lean def:chan-entropy
:::

Vậy $h_2 = h$, với $h(0.01) = 0.0808$, $h(0.1) = 0.4690$ và $h(1/2) = 1$. Mathlib dùng lôgarit tự nhiên: `Real.binEntropy` là $h \ln 2$ và `Real.qaryEntropy q` là $h_q \ln q$.

::: proposition prop:chan-entropy-increasing (Hình dạng của $h_q$)
Hàm $h_q$ liên tục trên $[0, 1]$, với $h_q(0) = 0$ và $h_q(1 - 1/q) = 1$. Nó tăng thực sự trên $[0, 1 - 1/q]$, nên nó ánh xạ một-một khoảng này lên $[0, 1]$.
:::

::: proof
Tính liên tục tại hai đầu mút suy ra từ $x \log_q x \to 0$ khi $x \to 0$. Tại $x = 1 - 1/q$, thay $\log_q x = \log_q (q - 1) - 1$ và $\log_q (1 - x) = -1$ vào định nghĩa để được $h_q(x) = 1$. Với $0 < x < 1$, các số hạng $\pm 1/\ln q$ trong đạo hàm triệt tiêu, và
$$ h_q'(x) = \log_q \frac{(q - 1)(1 - x)}{x} . $$
Đạo hàm này dương khi $(q - 1)(1 - x) > x$, tức là khi $x < 1 - 1/q$.
:::

::: lean prop:chan-entropy-increasing
:::

@fig:chan-entropy vẽ $h_q$ với $q = 2, 3, 4$.

::: figure fig:chan-entropy {fig=d5-chan-entropy width=1}
Các hàm entropy $h_2 = h$, $h_3$ và $h_4$ trên $[0, 1]$. Mỗi hàm tăng đến đỉnh 1 tại $x = 1 - 1/q$ (dấu chấm) rồi giảm đến $\log_q (q - 1)$ tại $x = 1$.
:::

## Thể tích của một quả cầu

::: theorem thm:chan-ball-entropy (Quả cầu và entropy) {lean="none: Mathlib không có ước lượng cho tổng các hệ số nhị thức bằng hàm entropy; chứng minh dài"}
Cho $q \ge 2$ và $n \ge 1$, và cho $r$ là một số nguyên với $0 \le r \le (1 - 1/q) n$. Đặt $x = r/n$. Khi đó
$$ \frac{1}{n + 1} \, q^{h_q(x) n} \le V_q(n, r) \le q^{h_q(x) n} . $$ {#eq:chan-ball-entropy}
:::

::: proof
Với $x = 0$, cả hai cận đều đúng, vì $V_q(n, 0) = 1$. Cho $x > 0$. Lấy $\log_q$ cho thấy
$$ \Bigl( \frac{x}{q - 1} \Bigr)^{r} (1 - x)^{n - r} = q^{-h_q(x) n} , $$ {#eq:chan-entropy-term}
vì $r = xn$ và $n - r = (1 - x) n$.

Với cận trên, khai triển $1 = (x + (1 - x))^n$ và giữ lại các số hạng có $i \le r$:
$$ 1 \ge \sum_{i=0}^{r} \binom{n}{i} x^i (1 - x)^{n - i} = \sum_{i=0}^{r} \binom{n}{i} (q - 1)^i \, (1 - x)^n \Bigl( \frac{x}{(q - 1)(1 - x)} \Bigr)^{i} . $$
Số trong ngoặc không vượt quá 1, vì $x \le 1 - 1/q$, nên lũy thừa $i$ của nó không nhỏ hơn lũy thừa $r$. Theo @eq:chan-entropy-term, mỗi số hạng không nhỏ hơn $\binom{n}{i} (q - 1)^i q^{-h_q(x) n}$, và $1 \ge V_q(n, r) \, q^{-h_q(x) n}$.

Với cận dưới, $n + 1$ số $T_i = \binom{n}{i} x^i (1 - x)^{n - i}$ có tổng bằng 1, nên số lớn nhất ít nhất là $1/(n + 1)$. Số lớn nhất là $T_r$, vì
$$ \frac{T_{i+1}}{T_i} = \frac{(n - i) \, x}{(i + 1)(1 - x)} \ge 1 \iff i \le xn - 1 + x = r - 1 + x $$
và $0 < x < 1$, nên các số hạng tăng cho đến $T_r$ rồi giảm. Theo @eq:chan-entropy-term,
$$ V_q(n, r) \ge \binom{n}{r} (q - 1)^r = T_r \, q^{h_q(x) n} \ge \frac{1}{n + 1} \, q^{h_q(x) n} . $$
:::

Với $n = 100$ và $r = 10$, thể tích là $V_2(100, 10) = 1.94 \cdot 10^{13}$, và @eq:chan-ball-entropy cho $1.3 \cdot 10^{12} \le V_2(100, 10) \le 1.3 \cdot 10^{14}$. Thừa số $n + 1$ giữa hai cận là nhỏ so với thể tích. Vậy $\frac{1}{n} \log_2 V_2(n, xn)$ nằm giữa $h(x) - \frac{1}{n} \log_2 (n + 1)$ và $h(x)$. Với $x = 0.1$, nó bằng $0.4414$ tại $n = 100$ và $0.4646$ tại $n = 1000$, so với $h(0.1) = 0.4690$ (@fig:chan-ball-volume, @exr:chan-ball-entropy-limit).

::: figure fig:chan-ball-volume {fig=d5-chan-ball-volume width=1}
Số mũ $\frac{1}{n} \log_2 V_2(n, \lfloor xn \rfloor)$ với $n = 20, 100, 1000$, và $h(x)$ (đường cong đậm) trên $[0, 1/2]$. Các đường cong nằm dưới $h$ và tiến gần đến nó khi $n$ tăng.
:::

Đối với kênh, nhiễu nằm trong một tập gồm khoảng $2^{h(p) n}$ từ. Một mã mà bên nhận giải mã được giữ các tập này quanh các từ mã khác nhau tách rời nhau, nên tốc độ của nó nhiều nhất là khoảng $1 - h(p)$.

::: check chk:chan-entropy
1. Tính $h(1/4)$ và $h_3(1/3)$ đến ba chữ số.
2. Kiểm tra @eq:chan-ball-entropy với $q = 2$, $n = 4$ và $r = 2$.
3. Vì sao chứng minh của cận trên cần $x \le 1 - 1/q$?
:::
