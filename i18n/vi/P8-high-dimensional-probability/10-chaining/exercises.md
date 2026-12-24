---
title: "Bài tập"
source: content/P8-high-dimensional-probability/10-chaining/exercises.md
source_hash: "f6bd7a42"
translator: agent
reviewed_by: ""
---

::: exercise exr:chn-two-points {level=1}
Cho $T$ có hai điểm với khoảng cách $a > 0$, và cho $(X_t)$ là một quá trình Gauss quy tâm với mêtric chính tắc $d$. Hãy tính $\mathbb{E} \sup_t X_t$ và cả hai cận của @thm:chn-dudley với nhân tử $4 \sqrt2$.
:::

::: exercise exr:chn-line {level=1}
1. Hãy tìm các tâm của một họ có ít hình cầu nhất trong @eq:chn-line-cover với $\varepsilon = \frac12$.
2. Hãy tìm $N([0, A], d, \varepsilon)$ với $d(s, t) = \lvert s - t \rvert^b$, trong đó $A > 0$ và $0 < b \le 1$. Hãy chứng tỏ rằng tích phân entropy hữu hạn với mỗi $b$.
:::

::: exercise exr:chn-zero {level=1}
Cho $(X_t)$ có gia số dưới Gauss đối với $d$.

1. Hãy chứng tỏ rằng $X_s = X_t$ hầu chắc chắn nếu $d(s, t) = 0$.
2. Cho $d(s, t) = 0$ với mọi $s, t \in T$. Có đúng là hầu chắc chắn $X_s = X_t$ với mọi $s, t \in T$ không?
:::

::: exercise exr:chn-diameter {level=1}
Hãy chứng tỏ rằng $\int_0^\infty \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon \le 2 \int_0^{\Delta(T)/2} \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon$ nếu $T$ bị chặn. Hãy chứng tỏ thêm rằng đây là một đẳng thức với mọi tập $T$ có hai điểm.
:::

::: exercise exr:chn-sum-integral {level=2}
Đặt $\varepsilon_k = 2^{-k} \Delta(T)$, $S = \sum_{k \ge 1} \varepsilon_k \sqrt{\log N(T, d, \varepsilon_k)}$ và $J = \int_0^{\Delta(T)/2} \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon$.

1. Hãy chứng tỏ rằng $J \le S \le 2J$.
2. Lấy các lưới có bán kính $q^k \Delta(T)$ với một $q \in (0, 1)$ cố định. Nhân tử nào thay cho $4 \sqrt2$ trong chứng minh của @thm:chn-dudley, và $q$ nào là tốt nhất?
:::

::: exercise exr:chn-separable {level=2}
Hãy chứng minh @prop:chn-separable. Với $t \in T$ và một $\omega$ trong không gian xác suất, cho $C_t(\omega)$ là tập mọi giới hạn trong $[-\infty, \infty]$ của các dãy $X_{s_k}(\omega)$ với $s_k \in D$ và $s_k \to t$.

1. Hãy chứng tỏ rằng $C_t(\omega)$ đóng và khác rỗng, và $X_t \in C_t$ hầu chắc chắn.
2. Đặt $\tilde X_t = X_t$ nếu $X_t \in C_t$, và cho $\tilde X_t$ là phần tử lớn nhất của $C_t$ trong trường hợp còn lại. Hãy chứng tỏ rằng đây là một bản sửa đổi khả li.
3. Hãy chứng minh khẳng định về kỳ vọng của cận trên đúng.
:::

::: exercise exr:chn-lipschitz-lower {level=2}
Hãy chứng minh cận dưới trong @prop:chn-lipschitz-entropy. Trên mỗi đoạn trong số $m = \lfloor \frac{1}{4 \varepsilon} \rfloor$ đoạn có độ dài $\frac1m$, đặt một hàm hình lều có chiều cao $\frac{1}{2m}$ hoặc không đặt gì.
:::

::: exercise exr:chn-cross {level=2}
Cho $K = \{ x \in \mathbb{R}^n : \sum_i \lvert x_i \rvert \le 1 \}$ và $n \ge 2$. Hãy chứng tỏ rằng tích phân entropy của $K$ không vượt quá $C (\log n)^{3/2}$. Dùng @lem:gcp-maurey với $\varepsilon \ge \frac1n$ và @prop:rmn-volume với các $\varepsilon$ nhỏ hơn. Hãy so sánh kết quả với $w(K)$.
:::

::: exercise exr:chn-monotone {level=2}
Cho $\mathcal{M}$ là lớp các hàm không giảm $f : [0, 1] \to [0, 1]$.

1. Hãy chứng tỏ rằng $N(\mathcal{M}, \lVert \cdot \rVert_\infty, \varepsilon) = \infty$ với $\varepsilon \le \frac12$.
2. Viết $f(x) = \int_0^1 \mathbf{1}\{f(x) > u\} \, du$, và chứng minh $\mathbb{E} \sup_{f \in \mathcal{M}} \lvert P_N f - Pf \rvert \le 1.26/\sqrt N$ với mọi phân phối $P$ trên $[0, 1]$.
:::

::: exercise exr:chn-two-sided {level=3}
Hãy chứng minh bất đẳng thức bên phải của @prop:chn-two-sided. Cho $\Delta = \Delta(T) > 0$.

1. Hãy chứng tỏ rằng $S \ge \frac12 \Delta \sqrt{\log 2}$.
2. Hãy chặn tích phân entropy trên $(0, \Delta/n)$ bằng một hằng số nhân với $\Delta$, và tích phân trên $(\Delta/n, \Delta/2)$ bằng $S \log n$.
:::

::: exercise exr:chn-cube {level=3}
Hãy chứng minh phần 2 của @prop:chn-higher-dimension với $n = 3$.

1. Chia hình lập phương thành $m^3$ ô và làm tròn các giá trị tại tâm của các ô. Hãy chứng tỏ rằng $\log N(\mathcal{F}_3, \lVert \cdot \rVert_\infty, \varepsilon) \le C \varepsilon^{-3}$ với $0 < \varepsilon \le \sqrt3$.
2. Hãy chứng minh @eq:chn-truncated, rồi suy ra $E_N \le C N^{-1/3}$.
3. Cho $P$ là phân phối đều. Hãy chứng tỏ rằng $E_N \ge \frac15 N^{-1/3}$.
:::

::: exercise exr:chn-psi1 {level=3}
Cho $(X_t)_{t \in T}$ là một quá trình quy tâm có $\lVert X_s - X_t \rVert_{\psi_1} \le K d(s, t)$, và cho $T$ bị chặn.

1. Hãy chứng minh $\mathbb{E} \sup_t X_t \le 4 K \int_0^{\Delta(T)/2} \log ( 1 + N(T, d, \varepsilon) ) \, d\varepsilon$ bằng @prop:sgv-orlicz-maximum.
2. Cho $\log N(T, d, \varepsilon) \le C \varepsilon^{-a}$. Với những $a > 0$ nào, tích phân này hữu hạn?
3. Hãy tìm một ví dụ cho thấy rằng không thể thay $\log$ bằng $\sqrt{\log}$.
:::

::: exercise exr:chn-moments {level=3}
Cho $p \ge 1$ và $\mathbb{E} \lvert X_s - X_t \rvert^p \le d(s, t)^p$ với mọi $s, t \in T$. Cho $T$ bị chặn, và $N(T, d, \varepsilon) \le A \varepsilon^{-a}$ với $0 < \varepsilon \le \Delta(T)$, trong đó $0 < a < p$.

1. Cho $\mathbb{E} \lvert Z_i \rvert^p \le r^p$ với $i \le M$. Hãy chứng tỏ rằng $\mathbb{E} \max_i \lvert Z_i \rvert \le M^{1/p} r$.
2. Cho $F \subseteq T$ hữu hạn và $0 < \eta \le \delta \le \Delta(T)$. Hãy chứng tỏ rằng với một hằng số $C$ chỉ phụ thuộc vào $A$, $a$ và $p$
$$ \mathbb{E} \max_{s, t \in F, \; d(s, t) < \eta} \lvert X_s - X_t \rvert \le C \big( \delta^{1 - a/p} + \eta \, \delta^{-2a/p} \big) . $$
Hãy bắt đầu các chuỗi tại một lưới bán kính $\delta$. Với mỗi cặp điểm cuối xuất hiện, hãy chọn một cặp $(s, t)$.
3. Hãy suy ra rằng có một bản sửa đổi với các quỹ đạo liên tục.
:::

::: exercise exr:chn-cosines {level=3}
Cho $\delta > 0$ và $\sum_{k \ge 2} a_k^2 (\log k)^{1+\delta} < \infty$, và đặt $X_t = \sum_{k \ge 1} a_k g_k \cos kt$ với $t \in [0, 2\pi]$.

1. Hãy chứng tỏ rằng $\min(4, k^2 h^2) \le C_\delta \big( \frac{\log(k+1)}{\log(1/h)} \big)^{1+\delta}$ với $k \ge 1$ và $0 < h \le \frac12$.
2. Hãy chặn $d(s, t)$ và các số phủ, và chứng tỏ rằng $(X_t)$ có một bản sửa đổi với các quỹ đạo liên tục.
3. Với những $b \ge 0$ nào, kết quả này áp dụng được cho $a_k = k^{-1/2} (\log k)^{-b}$, $k \ge 2$?
:::

::: exercise exr:chn-ellipsoid {level=3}
Cho $\mathcal{E}$ là ellipsoid của @eq:chn-ellipsoid và $n \ge 2$.

1. Hãy chứng tỏ rằng $N(\mathcal{E}, \varepsilon) \ge \varepsilon^{-m} (m!)^{-1/2}$ với $1 \le m \le n$. Dùng phép chiếu lên $m$ tọa độ đầu tiên.
2. Hãy chứng tỏ rằng $\log N(\mathcal{E}, \frac{1}{2 \sqrt m}) \ge m \log 2$, và tích phân entropy ít nhất là $\frac17 \log n$.
:::

::: exercise exr:chn-stationary {level=4 source=fernique1975}
Cho $T$ là một nhóm giao hoán hữu hạn, và cho $(X_t)_{t \in T}$ là một quá trình Gauss quy tâm có $d(s + v, t + v) = d(s, t)$ với mọi $s, t, v$. Ta chứng tỏ rằng tích phân entropy của $T$ không vượt quá $C \, \mathbb{E} \sup_t X_t$. Đặt $B(r) = \{ t : d(t, 0) < r \}$, $F(r) = \mathbb{E} \sup_{t \in B(r)} X_t$ và $L(r) = \log N(T, d, r)$.

1. Cho $0 < \sigma \le \frac14$ và cho $t_1, \ldots, t_M \in B(r/2)$ có khoảng cách đôi một ít nhất là $a$, với $a \le r$. Dùng @thm:gcp-sudakov và @thm:lsi-herbst, hãy chứng tỏ rằng $F(r) \ge c \, a \sqrt{\log M} - 2 \sigma a \sqrt{\log M} + F(\sigma a)$.
2. Hãy chứng tỏ rằng $\log N(B(r/2), d, a) \ge L(a) - L(r/2)$. Hãy suy ra rằng với một hằng số tuyệt đối $\sigma$ và một hằng số $c' > 0$, ta có $F(r) \ge c' a \sqrt{L(a) - L(r/2)} + F(\sigma a)$ với $a \le r/2$.
3. Lấy $a = \frac14 \sigma r$ và lặp lại. Giữa các hiệu $L(a) - L(r/2)$ có những khoảng trống. Hãy lấp các khoảng trống này bằng một lượt thứ hai, và chứng minh khẳng định.
4. Cho $X_t = \sum_k a_k ( g_k \cos kt + g_k' \sin kt )$ với hữu hạn số hạng. Hãy chứng tỏ khẳng định cho quá trình này trên $T = [0, 2\pi)$ với cùng hằng số, sai khác một nhân tử $2$.
:::

::: exercise exr:chn-compute {level=2 compute=true}
Cho $T_n$ gồm $n$ điểm đầu tiên của @prop:chn-gap, và đặt $a_k = (1 + \log k)^{-1/2}$.

1. Hãy chứng tỏ rằng $N(T_n, d, \varepsilon) = 1 + \lvert \{ k < n : a_k^2 + a_n^2 \ge \varepsilon^2 \} \rvert$, và viết tích phân entropy thành một tổng hữu hạn.
2. Hãy viết $\mathbb{E} \max_{k \le n} X_k$ thành một tích phân của các tích của hàm phân phối chuẩn.
3. Hãy tính cả hai số với $n = 10, 10^2, \ldots, 10^6$.
:::

::: exercise exr:chn-lean-link {level=2 lean=true}
Hãy chứng minh một bước của chuỗi trong Lean: nếu $A$ là một lưới của tập hữu hạn $B$ thì giá trị lớn nhất trên $B$ không vượt quá giá trị lớn nhất trên $A$ cộng với mắt xích lớn nhất.

```lean
example {α : Type*} [MetricSpace α] (x : α → ℝ) (A B : Finset α)
    (hA : A.Nonempty) (hB : B.Nonempty) (ε : ℝ)
    (h : ∀ s ∈ B, ∃ t ∈ A, dist s t < ε) :
    ∃ p : α → α, (∀ s ∈ B, p s ∈ A ∧ dist s (p s) < ε) ∧
      B.sup' hB x ≤ A.sup' hA x + B.sup' hB (fun s => x s - x (p s)) := by
  sorry
```
:::

## Cùng trao đổi

- **Thảo luận.** Một công ty thử $1000$ phiên bản gần giống nhau của một trang web trên cùng những người truy cập. Phương pháp xâu chuỗi cho biết gì về sai số lớn nhất, và khoảng cách là gì?
- **Dự án.** Lấy $200$ điểm trên một đường tròn, trong một hình vuông và trong một hình cầu của $\mathbb{R}^{10}$. Những tỉ lệ nào cho phần lớn của tổng trong @alg:chn-dudley?
