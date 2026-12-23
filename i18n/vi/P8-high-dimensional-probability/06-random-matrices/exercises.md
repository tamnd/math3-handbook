---
title: "Bài tập"
source: content/P8-high-dimensional-probability/06-random-matrices/exercises.md
source_hash: "d780fbd6"
translator: agent
reviewed_by: ""
---

::: exercise exr:rmn-interval {level=1}
Cho $T = [0, 1]$ và $\varepsilon = \frac{1}{10}$. Hãy tính $P(T, 2 \varepsilon)$, $N(T, \varepsilon)$ và $P(T, \varepsilon)$, rồi so sánh chúng với @eq:rmn-packing. Cần ít nhất bao nhiêu hình cầu đóng bán kính $\frac{1}{10}$ để phủ $T$?
:::

::: exercise exr:rmn-row {level=1}
Đặt $m = 1$, để $A$ chỉ gồm một hàng đẳng hướng $X^{\mathsf T}$ trong $\mathbb{R}^n$ với $\lVert X \rVert_{\psi_2} \le K$. Khi đó $s_1(A)$ và $s_n(A)$ là gì? @thm:rmn-two-sided nói gì về $\lvert X \rvert$, và @thm:rvd-norm nói gì nếu các tọa độ độc lập?
:::

::: exercise exr:rmn-diagonal {level=1}
Cho $D$ là một ma trận đường chéo $n \times n$.

1. Các phần tử trên đường chéo là các dấu ngẫu nhiên độc lập. Hãy tính $\lVert D \rVert$ và so sánh với @eq:rmn-upper.
2. Các phần tử trên đường chéo độc lập và có phân phối $N(0, 1)$. Chuẩn $\lVert D \rVert$ có cỡ nào? Hãy dùng @prop:sgv-gaussian-maximum.
:::

::: exercise exr:rmn-equality {level=1}
1. Hãy tìm một tập $T$ có hai điểm và một số $\varepsilon$ sao cho $P(T, 2 \varepsilon) = N(T, \varepsilon) = P(T, \varepsilon) = 2$.
2. Hãy tìm một tập $T$ có ba điểm và một số $\varepsilon$ sao cho $P(T, 2 \varepsilon) = 1$ và $N(T, \varepsilon) = 3$.
:::

::: exercise exr:rmn-packing {level=2}
Hãy chứng minh @prop:rmn-packing. Hãy xét cả trường hợp một trong các số bằng $\infty$.
:::

::: exercise exr:rmn-net-norm {level=2}
Hãy chứng minh cả hai phần của @lem:rmn-net-norm.
:::

::: exercise exr:rmn-cube {level=2}
Cho $T = \{0, 1\}^n$ với khoảng cách Hamming $d_H$, và đặt $V(n, r) = \sum_{j \le r} \binom nj$.

1. Hãy chứng minh $\frac{2^n}{V(n, r)} \le P(T, d_H, r + 1)$ và $P(T, d_H, 2s + 1) \le \frac{2^n}{V(n, s)}$ với các số nguyên $r, s \ge 0$.
2. Dùng @thm:hoeffding, hãy chứng minh rằng $T$ có ít nhất $e^{n/8}$ điểm đôi một cách nhau hơn $n/4$.
:::

::: exercise exr:rmn-symmetric {level=2}
Cho $S$ là một ma trận ngẫu nhiên đối xứng $n \times n$. Các phần tử của $S$ nằm trên đường chéo và phía trên đường chéo độc lập, có kỳ vọng $0$ và $\lVert S_{ij} \rVert_{\psi_2} \le K$. Hãy chứng minh rằng với mọi $t \ge 0$, ta có $\lVert S \rVert \le 9K (\sqrt n + t)$ với xác suất ít nhất là $1 - 2e^{-t^2}$.
:::

::: exercise exr:rmn-decoupling {level=2}
Hãy chứng minh @lem:rmn-decoupling.

1. Cho $\delta_1, \ldots, \delta_n$ độc lập với $X$ và độc lập với nhau, mỗi biến nhận các giá trị $0$ và $1$ với xác suất $\frac12$. Hãy chứng tỏ rằng $\langle X, BX \rangle$ là kỳ vọng theo $\delta$ của $4 \sum_{i,j} \delta_i (1 - \delta_j) b_{ij} X_i X_j$, rồi dùng bất đẳng thức Jensen.
2. Hãy suy ra rằng có một tập $I$ thỏa mãn $\mathbb{E} F(\langle X, BX \rangle) \le \mathbb{E} F\big( 4 \sum_{i \in I, j \notin I} b_{ij} X_i X_j' \big)$.
3. Hãy chứng tỏ rằng các số hạng còn lại của $4 \langle X, BX' \rangle$ có kỳ vọng có điều kiện bằng $0$, rồi dùng bất đẳng thức Jensen một lần nữa.
:::

::: exercise exr:rmn-mean-norm {level=2}
Cho $A$ như trong @thm:rmn-upper. Hãy chứng tỏ rằng $\mathbb{E} \lVert A \rVert \le 12K(\sqrt m + \sqrt n)$. Gợi ý: $\mathbb{E} Z \le a + \int_a^\infty \mathbb{P}(Z > u) \, du$ với $Z \ge 0$ và $a \ge 0$.
:::

::: exercise exr:rmn-lower {level=3}
Cho $G$ là một ma trận $m \times n$ có các phần tử độc lập với phân phối $N(0, 1)$.

1. Hãy chứng tỏ rằng $\mathbb{E} \lVert G \rVert \ge \frac{1}{\sqrt{2\pi}} (\sqrt m + \sqrt n)$. Gợi ý: $\sqrt m \, \lvert z \rvert \ge \sum_i \lvert z_i \rvert$ với $z \in \mathbb{R}^m$.
2. Gọi $G_1$ là hàng thứ nhất và đặt $x = G_1/\lvert G_1 \rvert$. Hãy tìm phân phối của $\lvert Gx \rvert^2$, rồi suy ra rằng $\mathbb{E} \lVert G \rVert^2 \ge m + n - 1$.
:::

::: exercise exr:rmn-distance {level=3}
Hãy chứng minh @cor:rmn-distance. Hãy xử lý căn bậc hai như trong chứng minh của @thm:rmn-two-sided.
:::

::: exercise exr:rmn-low-rank {level=3}
Cho $1 \le r \le \min(m, n)$, và gọi $R_r$ là tập các ma trận thực $X$ cỡ $m \times n$ có hạng không quá $r$ và $\lVert X \rVert_F \le 1$. Hãy chứng minh rằng với $0 < \varepsilon \le 1$
$$ N(R_r, \lVert \cdot \rVert_F, \varepsilon) \le \Big( \frac5\varepsilon \Big)^{(m + n) r} . $$
Gợi ý: viết $X = Y Z^{\mathsf T}$ với $\lVert Y \rVert_F \le 1$ và $Z^{\mathsf T} Z = I_r$.
:::

::: exercise exr:rmn-density {level=3}
Cho $G$ như trong @thm:rmn-smallest và đặt $R = \lvert G^{-1} e_1 \rvert$.

1. Hãy tìm mật độ của $1/R$ và mật độ của $R$.
2. Hãy chứng tỏ rằng $G^{-1} e_1 / R$ có phân phối đều trên $S^{n-1}$ và độc lập với $R$. Gợi ý: $G$ và $GU$ có cùng phân phối nếu $U$ là một ma trận trực giao.
3. Dùng $\lVert G^{-1} \rVert_F^2 = \sum_i \lvert G^{-1} e_i \rvert^2$ và cận hợp, hãy chặn $\mathbb{P}(s_n(G) \le \varepsilon/\sqrt n)$. Hướng ngẫu nhiên trong chứng minh của @thm:rmn-smallest cho ta lợi gì?
:::

::: exercise exr:rmn-three-groups {level=3}
Cho $n$ người thuộc ba nhóm, mỗi nhóm có $n/3$ người. Xác suất là $p$ trong cùng một nhóm và $q < p$ giữa hai nhóm khác nhau, kể cả trên đường chéo của bảng $A$. Đặt $\bar A = \mathbb{E} A$.

1. Hãy tìm các giá trị riêng của $\bar A$. Vì sao không thể áp dụng @thm:rmn-davis-kahan cho giá trị riêng thứ hai?
2. Đặt $E = A - \bar A$ và $h = n(p - q)/3$, và giả sử $\lVert E \rVert \le h/2$. Gọi $Y$ là ma trận $n \times 3$ có các cột là các vectơ riêng trực chuẩn của $A$ ứng với ba giá trị riêng lớn nhất, và gọi $\Pi$ là phép chiếu lên ảnh của $\bar A$. Hãy chứng tỏ rằng $\lVert Y - \Pi Y \rVert \le 2 \lVert E \rVert / h$.
3. Hãy chứng tỏ rằng các hàng của $\sqrt n \, \Pi Y$ không đổi trên mỗi nhóm, và nếu $\lVert E \rVert \le h/4$ thì các hàng ứng với hai nhóm khác nhau cách nhau ít nhất là $2$. Có thể có bao nhiêu hàng của $\sqrt n \, Y$ cách hàng của nhóm tương ứng trong $\sqrt n \, \Pi Y$ một khoảng lớn hơn $\frac12$?
:::

::: exercise exr:rmn-komlos {level=4 source=komlos1967}
Cho $A$ là một ma trận $n \times n$ gồm các dấu ngẫu nhiên độc lập, và đặt $L = \lceil \log n \rceil$. Hãy chứng minh rằng $\mathbb{P}(A \text{ suy biến}) \to 0$ khi $n \to \infty$.

1. Một không gian con $k$ chiều của $\mathbb{R}^n$ chứa nhiều nhất $2^k$ vectơ gồm các dấu. Hãy dùng điều này cho $n - L$ hàng đầu tiên.
2. Cho $a \in \mathbb{R}^n$ có ít nhất $k \ge 1$ tọa độ khác $0$. Hãy chứng tỏ rằng xác suất để một hàng trực giao với $a$ không vượt quá $\binom{k}{\lfloor k/2 \rfloor} 2^{-k}$.
3. Xét các vectơ $a \ne 0$ có ít hơn $n/20$ tọa độ khác $0$. Hãy chứng tỏ rằng, với một xác suất tiến tới $1$, không vectơ nào như vậy trực giao với $n - L$ hàng đầu tiên.
:::

::: exercise exr:rmn-errors {level=2 compute=true}
Hàm `Network` trong `examples/P8/matrices/` tạo một bảng ngẫu nhiên với hai nhóm, mỗi nhóm có $n/2$ người, và hàm `Errors` đếm những người mà vectơ riêng thứ hai xếp vào sai nhóm.

1. Lấy $n = 400$ và $p + q = 0.4$. Hãy tính trung bình của số lỗi trên $20$ bảng, ứng với mỗi giá trị $p - q = 0.20, 0.16, 0.12, 0.08$ và $0.04$.
2. Hãy so sánh giá trị riêng thứ hai $n(p-q)/2$ của $\bar A$ với chuẩn của nhiễu, ở đây vào khoảng $2 \sqrt{n \cdot 0.2 \cdot 0.8} = 16$. Phương pháp thất bại ở đâu?
:::

::: exercise exr:rmn-lean-net {level=2 lean=true}
Hãy chứng minh bước chính của @eq:rmn-net-symmetric trong Lean. Giả thiết `hS` cho một vectơ đơn vị mà tại đó dạng có giá trị tuyệt đối bằng $\lVert S \rVert$. Một vectơ như vậy tồn tại nếu $S$ đối xứng trên một không gian hữu hạn chiều khác $\{0\}$.

```lean
open scoped InnerProductSpace

example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (S : E →L[ℝ] E) (N : Set E) (ε M : ℝ) (hε : ε < 1 / 2)
    (hS : ∃ x, ‖x‖ = 1 ∧ |⟪S x, x⟫_ℝ| = ‖S‖)
    (hN : ∀ x, ‖x‖ = 1 → ∃ y ∈ N, ‖y‖ = 1 ∧ ‖x - y‖ ≤ ε)
    (hM : ∀ y ∈ N, |⟪S y, y⟫_ℝ| ≤ M) :
    ‖S‖ ≤ M / (1 - 2 * ε) := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy một bạn cùng lớp.** Hãy giải thích vì sao một cận cho một hướng không phải là một cận cho chuẩn, và vì sao một tập hữu hạn các hướng cùng với một cận đuôi khắc phục được điều này.
- **Thảo luận.** Một công ty chia người dùng thành hai nhóm bằng vectơ riêng thứ hai của một bảng các liên lạc. Những giả thiết nào của @thm:rmn-communities có thể không đúng với dữ liệu thực, và phương pháp trả về kết quả gì nếu không có nhóm nào?
- **Dự án.** Hãy lấy ngẫu nhiên các ma trận $n \times n$ gồm các dấu với $n$ từ $2$ đến $12$, và đếm các ma trận suy biến. Hãy so sánh tỉ lệ các ma trận suy biến với xác suất để có hai hàng hoặc hai cột bằng nhau hay đối nhau.
