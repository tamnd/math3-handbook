---
title: "Bài tập"
source: content/P5-information-theory/02-divergence-information/exercises.md
source_hash: "8af0f42b"
translator: agent
reviewed_by: ""
---

::: exercise exr:mutu-loaded-dice {level=1}
Hai con xúc xắc có các phân phối $p = (\frac14, \frac14, \frac18, \frac18, \frac18, \frac18)$ và $q = (\frac12, \frac14, \frac18, \frac1{16}, \frac1{32}, \frac1{32})$.

1. Tính $D(p \,\Vert\, q)$ và $D(q \,\Vert\, p)$ mà không dùng máy tính.
2. Gieo con xúc xắc $p$, và một người chơi hỏi $1, 2, 3, 4, 5, 5$ câu cho sáu mặt. Người chơi đó cần trung bình bao nhiêu câu hỏi, và bao nhiêu câu là đủ?
:::

::: exercise exr:mutu-three-bits-sum {level=1}
Cho $X_1, X_2, X_3$ là các bit cân đối độc lập và $S = X_1 + X_2 + X_3$. Tính $I(X_1; S)$, $I(X_1, X_2; S)$ và $I(X_1; S \mid X_2)$.
:::

::: exercise exr:mutu-infinite {level=1}
Cho $p = (0.9, 0.1)$ và $q = (1, 0)$.

1. Tính cả hai độ phân kỳ.
2. Ta nhận $n$ mẫu và không bao giờ muốn nói “$p$” khi $q$ đúng. Với $n$ nào thì sai số dưới $p$ không vượt quá $0.01$?
:::

::: exercise exr:mutu-self {level=1}
Chỉ ra rằng $I(X; X) = H(X)$, và $I(X; g(X)) = H(g(X))$ với mỗi hàm $g$. Khi nào thì $I(X; Y) = H(X)$?
:::

::: exercise exr:mutu-markov-condition {level=2}
Cho $X \to Y \to Z$ là một bộ ba Markov.

1. Chỉ ra rằng $I(X; Y \mid Z) = I(X; Y) - I(X; Z)$. Vậy ở đây điều kiện không thể làm tăng thông tin.
2. Tính $I(X_0; X_1 \mid X_2)$ cho các bản sao của @ex:mutu-ten-copies với $p = 0.1$.
:::

::: exercise exr:mutu-entropy-concave {level=2}
Dùng @lem:mutu-log-sum, và không dùng @thm:entr-concave, chứng minh rằng $H(\lambda p + (1 - \lambda) r) \ge \lambda H(p) + (1 - \lambda) H(r)$. Khi nào dấu bằng xảy ra với $0 < \lambda < 1$?
:::

::: exercise exr:mutu-sufficient {level=2}
Giả sử $\mathbb{P}(X = x \mid U = u) = g(T(x), u) \, k(x)$ với mọi $x$ và $u$, trong đó $g$ và $k$ là các hàm không âm và $T$ là một thống kê.

1. Chứng minh rằng $I(U; T(X)) = I(U; X)$ với mỗi phân phối của $U$.
2. Một con xúc xắc có phân phối $u$ chưa biết được gieo $n$ lần. Thống kê nào không làm mất gì?
:::

::: exercise exr:mutu-binomial {level=2}
Gọi $B_{n,a}$ là phân phối của số mặt ngửa trong $n$ lần tung một đồng xu có xác suất ra mặt ngửa $a$.

1. Chỉ ra rằng $D(B_{n,a} \,\Vert\, B_{n,b}) = n \, d(a \,\Vert\, b)$ với $0 < a, b < 1$.
2. Tính độ phân kỳ này với $n = 100$, $a = 0.5$ và $b = 0.6$.
:::

::: exercise exr:mutu-chi-square {level=2}
Cho $q(x) > 0$ với mọi $x$, và đặt $\chi^2(p, q) = \sum_x \frac{(p(x) - q(x))^2}{q(x)}$.

1. Chỉ ra rằng $D(p \,\Vert\, q) \le \log(1 + \chi^2(p, q)) \le \frac1{\ln 2} \chi^2(p, q)$.
2. Cho $q(x) \ge q_0 > 0$ với mọi $x$. Chỉ ra rằng $D(p \,\Vert\, q) \le \frac2{q_0 \ln 2} d_{TV}(p, q)^2$.
3. Với các đồng xu $0.6$ và $0.5$, so sánh các cận của phần 1 với $D$ và với cận Pinsker.
:::

::: exercise exr:mutu-uniform-chain {level=2}
Một xích trên $m$ trạng thái có ma trận chuyển $W$ với [[stationary-distribution|phân phối dừng]] là phân phối đều. Chỉ ra rằng entropy $H(p_k)$ của phân phối sau $k$ bước không bao giờ giảm theo $k$.
:::

::: exercise exr:mutu-stationary {level=2}
1. Cho $\pi$ là một phân phối dừng của kênh $W$ từ $\mathcal{X}$ đến $\mathcal{X}$. Chỉ ra rằng $D(p_k \,\Vert\, \pi)$ không bao giờ tăng dọc theo xích.
2. Lấy hai trạng thái với các hàng $(0.9, 0.1)$ và $(0.4, 0.6)$, và xuất phát từ trạng thái thứ hai. Tính $D(p_k \,\Vert\, \pi)$ và $H(p_k)$ với $k = 0, 1, 2, 3$. Bạn thấy gì ở entropy?
:::

::: exercise exr:mutu-erasure {level=2}
Kênh xóa với xác suất $\alpha$ thay đầu vào bằng một chữ cái mới $e$ với xác suất $\alpha$, và trong trường hợp ngược lại thì gửi nguyên đầu vào. Đầu vào $X$ nhận giá trị trong một tập hữu hạn, và $U \to X \to Y$. Chỉ ra rằng $I(U; Y) = (1 - \alpha) I(U; X)$.
:::

::: exercise exr:mutu-small-tilt {level=3}
Cho $p$ là một phân phối trên $\mathcal{X}$, và cho $g$ là một hàm với $\sum_x p(x) g(x) = 0$. Với $\varepsilon$ nhỏ, đặt $q_\varepsilon(x) = p(x)(1 + \varepsilon g(x))$.

1. Chỉ ra rằng $D(p \,\Vert\, q_\varepsilon) = \frac{\varepsilon^2}{2 \ln 2} \sum_x p(x) g(x)^2 + O(\varepsilon^3)$.
2. Chỉ ra kết quả tương tự cho $D(q_\varepsilon \,\Vert\, p)$. Vậy độ phân kỳ gần như đối xứng với các phân phối gần nhau.
:::

::: exercise exr:mutu-chernoff {level=3}
Cho $p \ne q$ dương tại mọi điểm của $\mathcal{X}$, và đặt $\varphi(\lambda) = \log \sum_x p(x)^\lambda q(x)^{1 - \lambda}$ với $0 \le \lambda \le 1$. Đặt $C = -\min \varphi$.

1. Chỉ ra rằng $\varphi$ lồi ngặt, và đạt giá trị nhỏ nhất tại một điểm $\lambda^* \in (0, 1)$. Với phân phối $r(x) = p(x)^{\lambda^*} q(x)^{1 - \lambda^*} 2^C$, chỉ ra rằng $D(r \,\Vert\, p) = D(r \,\Vert\, q) = C$.
2. Tìm một kiểm định mà cả hai sai số không vượt quá $2^{-nC}$.
3. Chỉ ra rằng với mỗi kiểm định, sai số lớn hơn trong hai sai số ít nhất là $2^{-nC - c \sqrt n - 2}$, với một hằng số $c$. Dùng @thm:mutu-stein cho các cặp $(r, p)$ và $(r, q)$.
:::

::: exercise exr:mutu-best-constant {level=3}
Cho $U$ và $X$ là các bit cân đối với $\mathbb{P}(X = U) = \frac12 + \delta$, và cho $Y$ là $X$ sau khi đi qua kênh đối xứng nhị phân với nhiễu $p$. Tìm giới hạn của $I(U; Y)/I(U; X)$ khi $\delta \to 0$. Kết luận rằng không thể thay $(1 - 2p)^2$ trong @thm:mutu-contraction bằng một số nhỏ hơn.
:::

::: exercise exr:mutu-tree {level=4 source=evansschulman1999}
Mỗi nút của một cây có $b$ nút con. Gốc mang một bit cân đối $S$. Mỗi nút khác mang bit của nút cha, nhưng bị đảo với xác suất $p$, và tất cả các nhiễu này độc lập. Gọi $L_n$ là từ gồm mọi bit ở độ sâu $n$. Từ $L_n$ cho biết bao nhiêu về $S$?

1. Gọi $S'$ là bit của một nút con của gốc, và $L'$ là từ gồm các bit ở độ sâu $n$ nằm dưới nút con này. Chỉ ra rằng $L' \to S' \to S$, rằng $S$ là một bản sao có nhiễu của $S'$, và rằng $I(S; L') \le (1 - 2p)^2 I(S'; L')$.
2. Chỉ ra rằng $I(S; L_n) \le (b (1 - 2p)^2)^n$. Vì sao @thm:mutu-contraction-many không cho kết quả này?
3. Cho $g$ là một hàm bất kỳ đoán $S$ từ $L_n$. Chỉ ra rằng $\mathbb{P}(g(L_n) = S) \le \frac12 + \sqrt{\frac{\ln 2}2 I(S; L_n)}$. Điều gì xảy ra khi $n \to \infty$ nếu $b(1 - 2p)^2 < 1$?
:::

::: exercise exr:mutu-four-bits {level=2 compute=true}
Lấy $n = 4$ bit cân đối và tất cả $2^{16} = 65536$ hàm $f$ nhận giá trị trong $\{0, 1\}$.

1. Tính $I(f(X^4); Y^4)$ với các nhiễu $0.01$, $0.05$, $0.1$, $0.25$ và $0.4$. Những hàm nào có giá trị lớn nhất?
2. Tìm giá trị lớn thứ hai với mỗi nhiễu, và một hàm đạt được giá trị đó.
:::

::: exercise exr:mutu-lean-log-sum {level=2 lean=true}
Chứng minh trong Lean bất đẳng thức tổng lôgarit cho hai số hạng. Chặn mỗi số hạng bằng `Real.log_le_sub_one_of_pos`, với $t = (a_1 + a_2)/(b_1 + b_2)$.

```lean
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic

theorem log_sum_two {a₁ a₂ b₁ b₂ : ℝ} (ha₁ : 0 < a₁) (ha₂ : 0 < a₂)
    (hb₁ : 0 < b₁) (hb₂ : 0 < b₂) :
    (a₁ + a₂) * Real.log ((a₁ + a₂) / (b₁ + b₂)) ≤
      a₁ * Real.log (a₁ / b₁) + a₂ * Real.log (a₂ / b₂) := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy lại cho một bạn cùng lớp.** Dùng việc đặt cược để giải thích vì sao hai cái giá $0.737$ và $0.531$ khác nhau. Sau đó giải thích các bit $X$, $Y$ và $X + Y$ modulo $2$ cho một người vẽ ba hình tròn.
- **Thảo luận.** Một tin tức đi qua năm trang web, và mỗi trang viết lại bài của trang trước đó. Bất đẳng thức xử lý dữ liệu nói gì về một trang thứ sáu đã đọc cả năm trang?
- **Dự án.** Lấy các chữ cái của một văn bản dài. Ước lượng thông tin tương hỗ giữa một chữ cái và chữ cái đứng sau đó $k$ vị trí, với $k = 1, \ldots, 10$. Làm thế nào để thấy phần nào của các con số chỉ là hiệu ứng của mẫu hữu hạn?
