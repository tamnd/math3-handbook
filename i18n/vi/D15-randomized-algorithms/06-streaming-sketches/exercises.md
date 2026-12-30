---
title: "Bài tập"
source: content/D15-randomized-algorithms/06-streaming-sketches/exercises.md
source_hash: "d06797c9"
translator: agent
reviewed_by: ""
---

::: exercise exr:skch-moments-small {level=1}
Tìm $f$, $F_0$, $F_1$, $F_2$ và $F_\infty$ cho luồng $\mathtt{cabccacdcb}$ trên các phần tử $\mathtt{a}, \dots, \mathtt{d}$. Có phần tử đa số nào không?
:::

::: exercise exr:skch-exact-count {level=1}
Chứng minh rằng một thuật toán tất định báo độ dài chính xác của mọi luồng có nhiều nhất $N$ phần tử cần ít nhất $\lceil \log_2(N+1) \rceil$ bit, và chừng ấy bit là đủ.
:::

::: exercise exr:skch-boyer-moore {level=1}
Chứng minh rằng @alg:skch-misra-gries với $k = 1$ là phép bỏ phiếu đa số của @sec:skch-misra-gries. Chứng minh trực tiếp rằng nếu một phần tử đến hơn $N/2$ lần thì nó là ứng viên khi kết thúc.
:::

::: exercise exr:skch-morris-small {level=1}
Tìm các phân phối của $X_2$ và $X_3$ cho bộ đếm Morris, và kiểm tra $\mathbb{E}\,2^{X_2} = 3$ và $\mathbb{E}\,2^{X_3} = 4$.
:::

::: exercise exr:skch-cm-never-less {level=1}
Chứng minh rằng trong mô hình máy tính tiền, ước lượng Count-Min thỏa mãn $\hat f_i \ge f_i$ với mọi cách chọn các hàm băm. Cũng chứng minh rằng $\hat f_i = f_i$ khi trong một hàng nào đó, không phần tử nào khác có số đếm dương ở chung ô với $i$.
:::

::: exercise exr:skch-three-wise {level=2}
Cho $s_1, s_2, s_3$ là các dấu độc lập, phân phối đều, và $s_4 = s_1 s_2 s_3$. Chứng minh rằng bốn dấu này độc lập 3-bộ. Với $f = (1, 1, 1, 1)$, tìm phân phối của $Z = \sum_i s_i f_i$ và $\mathrm{Var}(Z^2)$. So sánh với cận $2F_2^2$ của @lem:skch-ams-moments.
:::

::: exercise exr:skch-inner-product {level=2}
Hai luồng trên $[n]$ có các vectơ số đếm $f$ và $g$. Dùng cùng các dấu độc lập 4-bộ cho cả hai, và đặt $Z_f = \sum_i s_i f_i$ và $Z_g = \sum_i s_i g_i$. Chứng minh rằng $\mathbb{E}[Z_f Z_g] = \sum_i f_i g_i$ và
$$
\mathrm{Var}(Z_f Z_g) = F_2(f)F_2(g) + (f \cdot g)^2 - 2\sum_i f_i^2 g_i^2
    \le 2F_2(f)F_2(g) .
$$
:::

::: exercise exr:skch-turnstile-cm {level=2}
Cho các số đếm có cả hai dấu, và nhắc lại rằng $\lVert f \rVert_1 = \sum_j |f_j|$. Hãy đưa ra các số đếm và các hàm băm mà với chúng, ước lượng Count-Min của @def:skch-count-min là $f_i - \lVert f \rVert_1 + 1$. Sau đó chứng minh: nếu mỗi hàng có chiều rộng $w = \lceil 4/\varepsilon \rceil$ thì trung vị theo $d$ hàng, với $d$ lẻ và $d \ge 8\ln(1/\delta)$, cách $f_i$ không quá $\varepsilon\lVert f \rVert_1$ với xác suất ít nhất là $1 - \delta$.
:::

::: exercise exr:skch-beta-moments {level=2}
Cho $V_{(k)}$ là giá trị nhỏ thứ $k$ trong $m$ giá trị độc lập, phân phối đều trên $(0, 1)$. Dùng @prop:skch-kmv-mean và @prop:cl-beta-moments để tìm $\mathbb{E}V_{(k)}$ và $\mathrm{Var}V_{(k)}$. Với $m = 5$ và $k = 2$, tính cả hai và $\mathbb{P}(V_{(2)} \le 1/2)$.
:::

::: exercise exr:skch-zipf-compute {level=2 compute=true}
Dùng `Zipf` của mã trong chương để rút một luồng gồm $N = 10^6$ phần tử từ phân phối $\mathbb{P}(i) \propto 1/i$ trên $[10^4]$, với bộ sinh `rand.NewPCG(2026, 6)`. Với mỗi lần chạy $r = 1, \dots, 100$, lấy một bộ sinh `rand.NewPCG(r, 6)` và dùng nó theo thứ tự sau.

1. AMS trên $\mathbb{F}_{2^{16}}$: trung vị của $5$ trung bình của $64$ bản sao. Báo cáo các sai số tương đối của $F_2$.
2. Count-Min với $d = 3$, $w = 272$ và $p = 2^{31} - 1$. Báo cáo tỷ lệ các phần tử có sai số lớn hơn $0.01N$ và sai số lớn nhất.
3. Chín bản sao của bản phác thảo ở @def:skch-kmv với $k = 66$, mỗi bản có một khóa được rút từ bộ sinh. Báo cáo sai số tương đối của trung vị.

So sánh các kết quả với các cận của chương.
:::

::: exercise exr:skch-equality-reduction {level=2}
Đặt $L = \lfloor n/2 \rfloor$, và cho một thuật toán luồng dữ liệu tất định trên $[n]$ tính $F_0$ chính xác với $s$ bit. Với $x \in \{0, 1\}^L$, cho $S_x$ là luồng gồm các phần tử $2j - 1 + x_j$, với $j = 1, \dots, L$. Hãy dựng một giao thức tất định (@def:fing-protocol) cho tính bằng nhau trên các xâu $L$ bit với chi phí $s + 1$. Suy ra từ @prop:fing-equality-lower rằng $s \ge L$.
:::

::: exercise exr:skch-copies {level=2}
Với $\varepsilon = 0.1$, đếm số bản phác thảo mà @thm:skch-ams dùng khi $\delta = 0.01$ và khi $\delta = 10^{-6}$. So sánh với số bản sao mà một trung bình duy nhất cần nếu bất đẳng thức Chebyshev, không có trung vị, phải cho xác suất thất bại $\delta$.
:::

::: exercise exr:skch-base {level=3}
Cho $0 < a \le 1$. Một bộ đếm với cơ số $1 + a$ cộng $1$ vào $X$ với xác suất $(1 + a)^{-X}$ và báo $((1 + a)^X - 1)/a$. Chứng minh rằng giá trị báo có trung bình $n$ và phương sai $a\,n(n-1)/2$. Với xác suất cao, $X$ cần bao nhiêu bit?
:::

::: exercise exr:skch-least-hash {level=3}
Chỉ giữ giá trị băm nhỏ nhất $V_{(1)}$ của $m = F_0$ phần tử phân biệt, với một hàm băm ngẫu nhiên hoàn toàn. Chứng minh rằng $\mathbb{E}[1/V_{(1)}]$ là vô hạn. Chứng minh rằng $\mathbb{P}(V_{(1)} \le 1/(2m)) \ge 1 - e^{-1/2}$ và rằng $\mathbb{P}(V_{(1)} \ge \lambda/m) \le e^{-\lambda}$ với $\lambda > 0$. Một bản sao của giá trị nhỏ nhất cho bạn biết gì về $m$?
:::

::: exercise exr:skch-cvm {level=4}
Bài tập này chứng minh bộ ước lượng của @sec:skch-known. Cho $N \ge 1$, $0 < \varepsilon, \delta < 1$, và $T = \lceil (12/\varepsilon^2)\log_2(8N/\delta) \rceil$. Chạy thuật toán với cỡ bộ đệm $T$ trên một luồng gồm $N$ phần tử, trong đó có $F_0$ phần tử phân biệt. Nó báo thất bại nếu bộ đệm vẫn đầy sau một lần giảm một nửa.

1. Chứng minh rằng sau một lần giảm một nửa, bộ đệm vẫn đầy với xác suất $2^{-T}$. Suy ra rằng thất bại có xác suất nhiều nhất là $N2^{-T} \le \delta/8$.
2. Từ đây trở đi, bỏ quy tắc thất bại. Cho mỗi lần đến một dãy đồng xu cân đối riêng. Cho $Y_{k,j}$ là tập các phần tử trong $a_1, \dots, a_j$ mà lần đến cuối cùng của chúng có $k$ đồng xu đầu tiên đều ngửa. Chứng minh rằng mỗi phần tử như vậy nằm trong $Y_{k,j}$ một cách độc lập với xác suất $2^{-k}$. Chứng minh rằng các đồng xu có thể điều khiển lần chạy sao cho $X = Y_{k,j}$ mỗi khi $p = 2^{-k}$ sau phần tử $j$.
3. Nếu $F_0 < T$ thì bộ đệm không bao giờ đầy, và giá trị báo là chính xác. Cho $F_0 \ge T$, và cho $\kappa$ là số $k$ lớn nhất có $F_0/2^k \ge T/4$. Nếu $p$ xuống dưới $2^{-\kappa}$ tại phần tử $j$ thì $|Y_{\kappa,j}| = T$, trong khi $\mathbb{E}|Y_{\kappa,j}| < T/2$. Dùng @thm:bins-chernoff và cận hợp để chứng minh rằng điều này có xác suất nhiều nhất là $\delta/4$.
4. Với $q \le \kappa$, dùng @cor:bins-chernoff-forms để chặn xác suất để $|2^q|Y_{q,N}| - F_0| > \varepsilon F_0$. Lấy tổng theo $q$, một tổng hình học, và được nhiều nhất là $\delta/2$.
5. Kết luận rằng giá trị báo cách $F_0$ không quá $\varepsilon F_0$ với xác suất ít nhất là $1 - \delta$. Tính $T$ với $\varepsilon = 0.1$, $\delta = 0.01$ và $N = 10^6$.
:::

::: exercise exr:skch-lean {level=2 lean=true}
Trong Lean, hãy chứng minh bước của @prop:skch-morris cho một phân phối $p$ trên $\{0, \dots, K\}$: trung bình của $2^{X'}$ là trung bình của $2^X$ cộng $1$.

```lean
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

open Finset

theorem morris_step (K : ℕ) (p : ℕ → ℝ)
    (hp : ∑ k ∈ range (K + 1), p k = 1) :
    ∑ k ∈ range (K + 1),
        p k * ((1 - (1 / 2 : ℝ) ^ k) * 2 ^ k + (1 / 2 : ℝ) ^ k * 2 ^ (k + 1))
      = ∑ k ∈ range (K + 1), p k * 2 ^ k + 1 := by
  sorry
```
:::

## Cùng trao đổi

- Một người bạn nói rằng một bản phác thảo gồm $1600$ bộ đếm không thể biết $F_2$ của một luồng gồm một tỷ phần tử. @thm:skch-ams hứa điều gì, và nó không hứa điều gì?
- Count-Min, Count Sketch và Misra-Gries đều trả lời các truy vấn điểm. Với một luồng các yêu cầu web, bạn sẽ chọn cái nào, và vì sao?
