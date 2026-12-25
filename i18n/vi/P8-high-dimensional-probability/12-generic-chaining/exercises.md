---
title: "Bài tập"
source: content/P8-high-dimensional-probability/12-generic-chaining/exercises.md
source_hash: "48f5b89c"
translator: agent
reviewed_by: ""
---

::: exercise exr:gnc-two-points {level=1}
Cho $T = \{s, t\}$ với $d(s, t) = a$. Hãy tìm $\gamma_2(T, d)$. Hãy so sánh số này với $\mathbb{E} \max(X_s, X_t)$ của một quá trình Gauss quy tâm có mêtric chính tắc $d$.
:::

::: exercise exr:gnc-sizes {level=1}
1. Hãy tính $2^{2^n}$, $\sqrt{\log 2^{2^n}}$ và $2^{n/2}$ với $n \le 4$.
2. Một dãy khác gồm các tập tăng dần có $\lvert V_n \rvert \le 2^n$ và tổng $d(t, V_0) + \sum_{n \ge 1} \sqrt n \, d(t, V_n)$. Lấy $2^k$ điểm có mọi khoảng cách bằng $1$. Cận trên đúng nhỏ nhất của tổng này có cỡ nào? Hãy so sánh với $\gamma_2(T, d)$.
:::

::: exercise exr:gnc-lipschitz {level=1}
Cho $f : T \to T'$ thỏa mãn $d'(f(s), f(t)) \le L \, d(s, t)$ với mọi $s, t \in T$. Hãy chứng tỏ $\gamma_2(f(T), d') \le L \, \gamma_2(T, d)$. Từ đó suy ra điều gì về hình chiếu của một tập $T \subset \mathbb{R}^n$ lên một không gian con?
:::

::: exercise exr:gnc-cardinality {level=1}
Cho $T$ có $N \ge 2$ điểm. Hãy chứng tỏ $\gamma_2(T, d) \le 4.2 \, \Delta(T) \sqrt{\log N}$.
:::

::: exercise exr:gnc-dudley {level=2}
Hãy chứng minh @prop:gnc-dudley. Giả sử tích phân entropy $I$ hữu hạn, và cho $\varepsilon_n$ là cận dưới đúng của mọi $\varepsilon > 0$ có $N(T, d, \varepsilon) \le 2^{2^n}$.

1. Hãy chặn $\Delta(T)$ và $\sum_{n \ge 0} 2^{n/2} \varepsilon_n$ bằng một hằng số nhân với $I$.
2. Hãy xây dựng một dãy chấp nhận được từ các lưới có bán kính lớn hơn $\varepsilon_0, \varepsilon_1, \ldots$ một ít.
:::

::: exercise exr:gnc-partitions {level=2}
Hãy chứng minh bất đẳng thức bên phải của @prop:gnc-partitions. Lấy một dãy chấp nhận được $(T_n)$ với $S = \sup_t \sum_n 2^{n/2} d(t, T_n) < \infty$.

1. Cắt $T$ thành các ô theo điểm gần nhất của $T_n$ và theo cỡ của $d(t, T_n)$, sai khác nhân tử $2$. Mọi khoảng cách dưới $2^{-n} \Delta(T)$ thuộc cùng một lớp. Hãy chứng tỏ ô của $t$ có đường kính không vượt quá $4 d(t, T_n) + 2 \cdot 2^{-n} \Delta(T)$.
2. Hãy xây dựng một dãy phân hoạch chấp nhận được từ các ô này, và tìm $C$.
:::

::: exercise exr:gnc-equal {level=2}
Cho $T$ có $N \ge 2$ điểm với $d(s, t) = a$ khi $s \ne t$. Hãy chứng tỏ $\gamma_2(T, d) = a \sum_n 2^{n/2}$, trong đó tổng lấy trên $n = 0$ và mọi $n \ge 1$ có $2^{2^n} < N$. Hãy suy ra $0.7 \, a \sqrt{\log N} \le \gamma_2(T, d) \le 4.2 \, a \sqrt{\log N}$.
:::

::: exercise exr:gnc-union {level=2}
Cho $d$ là một khoảng cách trên $T \cup S$, và cho $T \cap S \ne \emptyset$. Hãy chứng tỏ $\gamma_2(T \cup S, d) \le (2 + \sqrt2) \max( \gamma_2(T, d), \gamma_2(S, d) )$. Vì sao cần có một điểm chung?
:::

::: exercise exr:gnc-tail {level=2}
Hãy chứng minh @cor:gnc-tail. Với $u \ge 0$, cho $m \ge 0$ là số nguyên nhỏ nhất có $2^m \ge u^2$.

1. Hãy thay các mắt xích của các mức $n \le m$ bằng một mắt xích từ $t_0$ đến mỗi điểm của $T_m$, và chứng minh @eq:gnc-tail.
2. Hãy lấy tích phân của đuôi để được cận cho $\mathbb{E} Y^2$.
:::

::: exercise exr:gnc-chevet {level=2}
Hãy chứng minh @cor:gnc-chevet. Đặt $X_{x,y} = \langle Ax, y \rangle$ trên $T \times S$.

1. Hãy chứng tỏ $\lVert X_{x,y} - X_{x',y'} \rVert_{\psi_2} \le C K \big( r(S) \lvert x - x' \rvert + r(T) \lvert y - y' \rvert \big)$.
2. Hãy so sánh với quá trình Gauss nêu sau hệ quả.
:::

::: exercise exr:gnc-subset {level=2}
Một dãy chấp nhận được của $T$ có thể có các điểm nằm ngoài một tập con $S$.

1. Cho $S \subseteq T$ hữu hạn và khác rỗng. Hãy chứng tỏ $\gamma_2(S, d) \le 2 \gamma_2(T, d)$.
2. Dùng ba điểm trên một đường thẳng, hãy chứng tỏ nhân tử $2$ là tốt nhất.
:::

::: exercise exr:gnc-hull {level=3}
Hãy chứng minh @prop:gnc-hull bằng một dãy chấp nhận được tối ưu, sai khác nhân tử $2$.

1. Hãy chứng tỏ các mắt xích trong chuỗi của $t$ thỏa mãn $\sum_{n \ge 1} 2^{n/2} d(\pi_n(t), \pi_{n-1}(t)) \le \theta$ với một số $\theta \le CM$.
2. Hãy nhân các mắt xích của mức $n$ với các hệ số để chuẩn $L^2$ bằng $\theta \, 2^{-n/2}$, xếp các mắt xích này thành một dãy và chứng minh @eq:gnc-hull.
3. Hãy viết $X_t$ thành giới hạn của các tổ hợp lồi.
:::

::: exercise exr:gnc-measure {level=3}
Hãy chứng minh @prop:gnc-measure.

1. Với bất đẳng thức bên phải, hãy trộn các độ đo đều trên các tập $T_n$ với các trọng số $2^{-n-1}$.
2. Với bất đẳng thức bên trái, cho $r_n(t)$ là cận dưới đúng của mọi $\varepsilon > 0$ có $\mu(B(t, \varepsilon)) \ge 2^{-2^n}$. Hãy chặn $\sum_n 2^{n/2} r_n(t)$ bằng cận trên đúng trong @eq:gnc-measure.
3. Hãy lấy các tập tối đại gồm các điểm $t$ có $r_n(t) \le 2^{-j} \Delta(T)$ và có khoảng cách đôi một ít nhất là $4 \cdot 2^{-j} \Delta(T)$, rồi hoàn thành chứng minh.
:::

::: exercise exr:gnc-ellipsoid {level=3}
Hãy chứng minh bất đẳng thức bên phải của @prop:gnc-ellipsoid mà không dùng biến Gauss. Chia các tọa độ thành các khối $2^k \le i < 2^{k+1}$, và cho $x^{(k)}$ là phần của $x$ trong khối $k$.

1. Đặt $\alpha_k = a_{2^k}$. Hãy chặn $\sum_k 2^k \alpha_k^2$ và các độ dài $\lvert x^{(k)} \rvert$ với $x \in \mathcal{E}$.
2. Với mỗi $l$, hãy xây dựng một tập $V_l$ từ các lưới trong các khối $k < l$. Bán kính của lưới có thể phụ thuộc vào cỡ của $\lvert x^{(k)} \rvert$.
3. Hãy chặn $\sum_l 2^{l/2} d(x, V_l)$, và hoàn thành chứng minh bằng @exr:gnc-subset.
:::

::: exercise exr:gnc-escape {level=3}
Cho $A$ là một ma trận như trong @lem:gnc-increments, và cho $T \subseteq S^{n-1}$ đóng và khác rỗng.

1. Hãy chứng tỏ với các hằng số tuyệt đối $c, C > 0$: nếu $m \ge C K^4 (w(T) + 1)^2$ thì $\mathbb{P}(\ker A \cap T \ne \emptyset) \le 2 \exp(-cm/K^4)$.
2. Hãy so sánh kết quả này với @thm:gcp-escape cho một ma trận Gauss.
3. Cho $A$ có các phần tử là các dấu ngẫu nhiên độc lập và cho $n \ge 2$. Hãy tìm một tập $T$ gồm hai điểm sao cho xác suất trong phần 1 bằng $2^{1-m}$.
:::

::: exercise exr:gnc-bernoulli {level=4 source=bednorzlatala2014}
Cho $T \subseteq \ell^2$ khác rỗng.

1. Hãy chứng minh @eq:gnc-bernoulli-easy, và chứng tỏ $b(T) \le \sup_{t \in T_1} \sum_i \lvert t_i \rvert + \sqrt{\pi/2} \, w(T_2)$ nếu $T \subseteq T_1 + T_2$.
2. Giả sử @thm:gnc-bernoulli đúng với một hằng số $C$ cho mọi tập hữu hạn gồm các dãy hữu hạn. Hãy chứng minh định lý với cùng hằng số $C$ cho một tập đếm được $T = \{t^1, t^2, \ldots\}$ có $b(T) < \infty$. Hãy cắt $t^1, \ldots, t^k$ sau tọa độ thứ $k$, và tìm một giới hạn của các cách phân tích.
3. Hãy mở rộng kết quả cho mọi $T$.
:::

::: exercise exr:gnc-computing {level=2 compute=true}
Hãy lấy $50$ tập ngẫu nhiên, mỗi tập gồm từ $10$ đến $200$ điểm Gauss chuẩn tắc trong $\mathbb{R}^n$ với $1 \le n \le 30$, và nhân mỗi điểm với $10^{-2U}$, trong đó $U \in [0, 1]$ có phân phối đều. Hãy tính $Q$ bằng @alg:gnc-partition và một ước lượng của $w(T)$ từ $2000$ mẫu. Các giá trị lớn nhất và nhỏ nhất của $Q/w(T)$ là bao nhiêu? Theo @eq:gnc-computing, những giá trị nào không thể xảy ra?
:::

::: exercise exr:gnc-lean-sums {level=2 lean=true}
Hãy chứng minh trong Lean hai kết quả đếm của chương này.

```lean
open Finset

example (m : ℕ) :
    ∑ n ∈ range (m + 1), (√2 : ℝ) ^ n ≤ 4 * √2 ^ m := by
  sorry

example {α : Type*} (T : Finset α) (n : ℕ) (h : #T ≤ 2 ^ 2 ^ n) :
    #(T ×ˢ T) ≤ 2 ^ 2 ^ (n + 1) := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy một bạn cùng lớp.** Dùng @fig:gnc-two-sums để giải thích vì sao tổng các giá trị lớn nhất của các cột có thể lớn hơn nhiều so với tổng hàng lớn nhất.
- **Thảo luận.** Hằng số của định lý chính rất lớn. Một định lý như vậy có ích cho những câu hỏi nào?
- **Dự án.** Sửa @alg:gnc-partition để mỗi phần được cắt theo quy tắc của @lem:gnc-cut, với các ước lượng của $F(H)$ từ các mẫu. So sánh các kết quả.
