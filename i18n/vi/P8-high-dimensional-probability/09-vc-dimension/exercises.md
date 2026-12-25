---
title: "Bài tập"
source: content/P8-high-dimensional-probability/09-vc-dimension/exercises.md
source_hash: "61037fd0"
translator: agent
reviewed_by: ""
---

::: exercise exr:vcu-unit-intervals {level=1}
Hãy tìm số chiều VC của lớp các đoạn $[a, a + 1]$ với $a \in \mathbb{R}$.
:::

::: exercise exr:vcu-seven {level=1}
Hãy chứng tỏ rằng một lớp gồm $7$ tập có số chiều VC không vượt quá $2$. Hãy tìm một lớp gồm $7$ tập và có số chiều $1$.
:::

::: exercise exr:vcu-three-points {level=1}
Các đoạn bị chặn của $\mathbb{R}$, kể cả đoạn rỗng, cắt ra những tập con nào của $\{1, 2, 3\}$? Lớp gồm các tập con này tách hoàn toàn bao nhiêu tập con của $\{1, 2, 3\}$? Hãy so sánh với @lem:vcu-pajor.
:::

::: exercise exr:vcu-one-function {level=1}
1. Cho $f$ khả tích. Hãy tính $R_N(\{f\})$.
2. Hãy tính $R_2(\{0, f\})$ với hàm hằng $f = 1$.
:::

::: exercise exr:vcu-pajor {level=2}
Hãy chứng minh @lem:vcu-pajor bằng quy nạp theo số phần tử của $F$.
:::

::: exercise exr:vcu-powers {level=2}
1. Cho $1 \le d \le N$. Hãy chứng tỏ rằng $\binom Nd \ge (N/d)^d$. Vậy tổng trong @eq:vcu-sauer nằm giữa $(N/d)^d$ và $(eN/d)^d$.
2. Cho $N \ge 1$ và $d \ge 0$. Hãy chứng tỏ rằng $\sum_{k \le d} \binom Nk \le (N + 1)^d$. Gợi ý: viết một tập con có nhiều nhất $d$ điểm thành một danh sách gồm $d$ phần tử.
:::

::: exercise exr:vcu-discs {level=2}
Hãy chứng tỏ rằng lớp các hình tròn mở của mặt phẳng có số chiều VC là $3$. Gợi ý cho cận trên: với bốn điểm, hãy tìm các trọng số $v_i$ thỏa mãn $\sum_i v_i = 0$ và $\sum_i v_i x_i = 0$.
:::

::: exercise exr:vcu-complement {level=2}
Cho $\mathcal{A}^c$ là lớp gồm các phần bù của các tập trong $\mathcal{A}$.

1. Hãy chứng tỏ rằng $\mathcal{A}$ và $\mathcal{A}^c$ tách hoàn toàn những tập như nhau và có cùng hàm tăng trưởng.
2. Hãy tìm số chiều VC của $\mathcal{A} \cup \mathcal{A}^c$ với các nửa đường thẳng $(-\infty, t]$.
:::

::: exercise exr:vcu-tail {level=2}
Hãy chứng minh @prop:vcu-tail.
:::

::: exercise exr:vcu-k-intervals {level=2}
Cho $k \ge 1$. Hãy tìm số chiều VC của lớp gồm mọi hợp của nhiều nhất $k$ đoạn bị chặn của $\mathbb{R}$.
:::

::: exercise exr:vcu-linear {level=3}
Hãy chứng minh @prop:vcu-linear. Với cận dưới, hãy tìm $k$ điểm mà tại đó ta có thể chọn tùy ý các giá trị của $f \in L$.
:::

::: exercise exr:vcu-radon {level=3}
1. Hãy chứng minh bổ đề Radon: có thể chia $n + 2$ điểm khác nhau bất kỳ của $\mathbb{R}^n$ thành hai phần sao cho bao lồi của hai phần này có một điểm chung.
2. Hãy dùng bổ đề này, không dùng @prop:vcu-linear, để chứng tỏ rằng các nửa không gian $\{x : \langle a, x \rangle \le b\}$ không tách hoàn toàn tập nào gồm $n + 2$ điểm.
3. Hãy chứng tỏ rằng các nửa không gian này tách hoàn toàn tập gồm $0$ và $n$ vectơ đơn vị $e_1, \ldots, e_n$.
:::

::: exercise exr:vcu-sine {level=3}
1. Hãy chứng minh khẳng định trong @ex:vcu-sine.
2. Công thức cho $m$ nào khi $N = 3$ và $B = \emptyset$? Hãy kiểm tra ba dấu.
:::

::: exercise exr:vcu-lower {level=3}
Cho $\mathcal{A}$ có số chiều VC hữu hạn $d \ge 2$, và cho $N \ge d$. Cho $P$ là phân phối đều trên một tập $F$ gồm $d$ điểm bị tách hoàn toàn, và cho $N_j$ là số điểm của mẫu nằm tại điểm thứ $j$ của $F$.

1. Hãy chứng tỏ rằng $\sup_{A \in \mathcal{A}} \lvert P_N(A) - P(A) \rvert \ge \frac12 \sum_{j=1}^d \lvert \frac{N_j}{N} - \frac1d \rvert$.
2. Đặt $Y = N_1 - \frac Nd$. Hãy chứng tỏ rằng $\mathbb{E} \lvert Y \rvert \ge (\mathbb{E} Y^2)^{3/2} / (\mathbb{E} Y^4)^{1/2}$ và $\mathbb{E} Y^4 \le 5 (\mathbb{E} Y^2)^2$.
3. Hãy suy ra rằng kỳ vọng của sai số lớn nhất ít nhất là $\frac{1}{2\sqrt{10}} \sqrt{d/N}$.
4. Hãy tìm một lớp có số chiều $1$ mà sai số lớn nhất bằng $0$ với mọi phân phối và mọi mẫu.
:::

::: exercise exr:vcu-net {level=3}
Hãy chứng minh @prop:vcu-net. Cho $X$ là mẫu và $X'$ là một mẫu thứ hai gồm $N$ điểm. Cho $\mathcal{C}$ là lớp con đếm được trong quy tắc về cận trên đúng.

1. Cho $E_1$ là biến cố mà $X$ không cắt một $C \in \mathcal{C}$ nào đó có $P(C) > \frac\varepsilon2$. Hãy chứng tỏ rằng chỉ cần chứng minh $\mathbb{P}(E_1) \le \frac12$.
2. Cho $E_2$ là biến cố mà $X$ không cắt một $C \in \mathcal{C}$ nào đó chứa ít nhất $\varepsilon N/4$ điểm của $X'$. Hãy chứng tỏ rằng $\mathbb{P}(E_2) \ge \frac12 \mathbb{P}(E_1)$.
3. Với mỗi $i$, hãy đổi chỗ $X_i$ và $X_i'$ với xác suất $\frac12$, sao cho các phép đổi chỗ này độc lập với nhau, và chứng tỏ rằng $\mathbb{P}(E_2) \le \Pi(2N) \, 2^{-\varepsilon N/4}$.
4. Hãy thay độ lớn của $N$ vào.
:::

::: exercise exr:vcu-haussler {level=4 source=haussler1995}
Cho $\mathcal{A}$ có số chiều VC hữu hạn $d \ge 1$, cho $P$ là một phân phối và $0 < \varepsilon \le 1$. Hãy chứng minh rằng $P(\mathcal{A}, d_P, \varepsilon) \le 2 (4e/\varepsilon^2)^d$.

1. Cho $V \subset \{0, 1\}^m$ là một tập khác rỗng. Giả sử $V$, xem như một lớp gồm các tập con của $\{1, \ldots, m\}$, có số chiều VC không vượt quá $d$. Nối hai vectơ của $V$ bằng một cạnh nếu chúng khác nhau tại đúng một vị trí. Hãy chứng tỏ rằng có nhiều nhất $d \lvert V \rvert$ cạnh.
2. Cho mỗi $v \in V$ có một trọng số $w(v) \ge 0$, và cho mỗi cạnh có trọng số bằng trọng số nhỏ hơn trong hai trọng số của hai đầu cạnh. Hãy chứng tỏ rằng tổng các trọng số của mọi cạnh không vượt quá $d \sum_v w(v)$.
3. Cho $A_1, \ldots, A_k \in \mathcal{A}$ đôi một cách nhau ít nhất $\varepsilon$. Lấy $s = \lceil 4d/\varepsilon^2 \rceil$ điểm độc lập $Y_1, \ldots, Y_s$ có phân phối $P$. Cho $V$ là tập các vectơ $(\mathbf{1}_{A_i}(Y_1), \ldots, \mathbf{1}_{A_i}(Y_s))$, và cho $w(v)$ là số các chỉ số $i$ có vectơ $v$. Với $Y_1, \ldots, Y_{s-1}$ cố định, hãy tìm một cận dưới cho kỳ vọng của tổng trọng số của các cạnh ở vị trí cuối.
4. Hãy kết luận. Vì sao trong chứng minh này không có $\log k$?
:::

::: exercise exr:vcu-table {level=2 compute=true}
Cho $P$ là phân phối Gauss chuẩn tắc trên $\mathbb{R}^2$. Hàm `HalfPlaneError` trong `examples/P8/vc/` cho sai số lớn nhất trên mọi nửa mặt phẳng với một mẫu.

1. Hãy ước lượng kỳ vọng của sai số lớn nhất với $N = 10, 30, 100, 300$ và $1000$, và so sánh kết quả với cận của @thm:vcu-uniform khi dùng $c(N)$ thay cho $\Pi(N)$.
2. Hãy nhân các trung bình với $\sqrt N$. Bạn có thấy một nhân tử $\sqrt{\log N}$ không?
:::

::: exercise exr:vcu-lean-line {level=2 lean=true}
Hãy chứng minh @prop:vcu-half-spaces với $n = 1$ bằng Lean: các tập $\{x : ax \le b\}$ tách hoàn toàn $\{0, 1\}$ và không tách hoàn toàn tập nào gồm ba điểm.

```lean
example :
    (∀ B ⊆ ({0, 1} : Finset ℝ), ∃ a b : ℝ, ∀ x ∈ ({0, 1} : Finset ℝ), x ∈ B ↔ a * x ≤ b) ∧
    ∀ F : Finset ℝ, F.card = 3 → ∃ B ⊆ F, ¬ ∃ a b : ℝ, ∀ x ∈ F, x ∈ B ↔ a * x ≤ b := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy một bạn cùng lớp.** Hãy dùng lớp gồm mọi tập hữu hạn để giải thích vì sao một quy tắc không sai lần nào trên mẫu vẫn có thể vô ích với các điểm mới. Số chiều VC có liên quan gì đến điều này?
- **Thảo luận.** Một công ty thử $1000$ quy tắc trên cùng một bộ dữ liệu kiểm tra và công bố tỉ lệ sai của quy tắc tốt nhất. Số này có thể cách giá trị thật bao xa?
- **Dự án.** Hãy viết một chương trình tìm số chiều VC của các hình tam giác, hoặc của các hình vuông có cạnh song song với các trục, bằng cách tìm kiếm trên các điểm ngẫu nhiên. Phần nào của câu trả lời không bao giờ chứng minh được bằng cách tìm kiếm?
