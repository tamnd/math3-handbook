---
title: "Bài tập"
source: content/P8-high-dimensional-probability/04-convex-distance/exercises.md
source_hash: "ff98656e"
translator: agent
reviewed_by: ""
---

::: exercise exr:tcd-by-hand {level=1}
Cho $x = (1, 1, 1)$ và $A = \{(0, 1, 1), (1, 0, 1)\}$ trong $\{0, 1\}^3$.

1. Hãy tìm $d_H(x, A)$, các vectơ sai khác, và $d_T(x, A)$.
2. Cận trên đúng trong @eq:tcd-convex-distance đạt được tại những giá nào?
3. Thêm điểm $(1, 1, 0)$ vào $A$. Bây giờ khoảng cách lồi là bao nhiêu?
:::

::: exercise exr:tcd-one-point-set {level=1}
Cho $X$ có phân phối đều trên $\{1, \ldots, m\}^n$ với $m \ge 2$, và cho $A = \{y\}$. Hãy tính $\mathbb{P}(A) \, \mathbb{E} \, e^{d_T(X, A)^2/4}$. Hãy kiểm tra rằng số này nhỏ hơn $1$.
:::

::: exercise exr:tcd-maximum {level=1}
1. Hàm $f(x) = \max_i x_i$ có lồi trên $[0, 1]^n$ không? Nó có là $1$-Lipschitz không?
2. Với hàm này, @thm:tcd-convex cho cận nào? Với những $t$ nào thì cận này cho thông tin?
:::

::: exercise exr:tcd-hamming {level=1}
1. Cho $S = \{0, 1\}^n$ và $x = 0$. Hãy tìm $d_H(x, A)$ và $d_T(x, A)$ với $A$ là tập các điểm có đúng một tọa độ bằng $1$. Hãy so sánh với @eq:tcd-compare.
2. Cho $A \ne \emptyset$ là một tập compact. Hãy suy ra từ @thm:tcd-talagrand rằng $\mathbb{P}(A) \, \mathbb{P}(d_H(X, A) \ge s) \le e^{-s^2/(4n)}$ với $s \ge 0$.
:::

::: exercise exr:tcd-hull {level=2}
Hãy chứng minh @prop:tcd-hull.

1. Hãy chứng tỏ $V(x, A)$ là một tập compact và lồi, nên giá trị nhỏ nhất tồn tại.
2. Cho $v \in V(x, A)$ và cho $\alpha$ là một cách chọn được phép trong @eq:tcd-convex-distance. Hãy chứng tỏ $\min_{u \in U(x, A)} \langle \alpha, u \rangle \le \lvert v \rvert$.
3. Cho $v \ne 0$ là điểm của $V(x, A)$ gần $0$ nhất. Hãy dùng @thm:lsp-projection để chứng tỏ $\langle v, u \rangle \ge \lvert v \rvert^2$ với mọi $u \in V(x, A)$, rồi hoàn tất chứng minh. Điều gì xảy ra khi $v = 0$?
:::

::: exercise exr:tcd-exponent {level=2}
Hãy chứng minh @lem:tcd-exponent.

1. Với $r$ cố định, hãy tìm $\lambda \in [0, 1]$ sao cho $-\lambda \log r + \frac14 (1 - \lambda)^2$ nhỏ nhất.
2. Hãy chứng minh @eq:tcd-exponent khi $r \le e^{-1/2}$.
3. Cho $r = e^{-y}$ với $0 \le y \le \frac12$. Hãy chứng tỏ khẳng định trở thành $g(y) \ge 0$ với $g(y) = \log(2 - e^{-y}) - y + y^2$, và hãy chứng tỏ $g(0) = g'(0) = 0$ và $g'' \ge 0$.
:::

::: exercise exr:tcd-mean {level=2}
Cho $Y = f(X)$ như trong @thm:tcd-convex.

1. Hãy chứng tỏ $\lvert \mathbb{E}Y - Mf \rvert \le \int_0^\infty \min(1, 4e^{-t^2/4}) \, dt < 3.21$.
2. Hãy chứng tỏ $\min(1, 4e^{-u}) \le 2e^{-u/2}$ với $u \ge 0$. Hãy suy ra từ @lem:cms-median-mean rằng $\mathbb{P}(\lvert Y - \mathbb{E}Y \rvert \ge t) \le 2e^{-t^2/96}$ với $t \ge 0$.
:::

::: exercise exr:tcd-eigenvalue {level=2}
Cho $R$ là một ma trận đối xứng ngẫu nhiên cỡ $n \times n$. Các phần tử $r_{ij}$ với $i \le j$ độc lập và thuộc $[-K, K]$, trong đó $K > 0$. Gọi $\lambda_1 \ge \cdots \ge \lambda_n$ là các giá trị riêng của $R$.

1. Hãy chứng tỏ $\lambda_1$ là một hàm lồi của các phần tử $r_{ij}$ với $i \le j$, và hàm này là $\sqrt2$-Lipschitz.
2. Cho $M$ là một trung vị của $\lambda_1$. Hãy chứng minh $\mathbb{P}(\lvert \lambda_1 - M \rvert \ge t) \le 4e^{-t^2/(32K^2)}$ với $t \ge 0$.
:::

::: exercise exr:tcd-measurable {level=2}
Hãy chứng minh @lem:tcd-measurable. Cho $x^{(k)} \to x$ trong $S$ sao cho $d_T(x^{(k)}, A) \le a$ với mọi $k$.

1. Hãy chứng tỏ có thể lấy một dãy con sao cho tập $U = U(x^{(k)}, A)$ là như nhau với mọi $k$.
2. Cho $u \in U$. Hãy tìm một $y \in A$ sao cho $h(x, y)_i \le u_i$ với mọi $i$. Gợi ý: chọn $y^{(k)} \in A$ sao cho $h(x^{(k)}, y^{(k)}) = u$ rồi dùng tính compact.
3. Hãy kết luận rằng $d_T(x, A) \le a$.
:::

::: exercise exr:tcd-squares {level=3}
Hãy chứng minh @lem:tcd-squares.

1. Cho $D$ là một tam giác vuông có cạnh huyền nối $P$ với $Q$, và cho $p \in D$. Hãy chứng tỏ $\lvert P - p \rvert^2 + \lvert p - Q \rvert^2 \le \lvert P - Q \rvert^2$.
2. Cho $D$ là một tam giác vuông cân có cạnh huyền nối $P$ với $Q$ và có độ dài $c$. Hãy chứng tỏ rằng với hữu hạn điểm bất kỳ của $D$, luôn có một đường đi từ $P$ đến $Q$ qua mọi điểm đó, sao cho tổng bình phương các bước không vượt quá $c^2$. Gợi ý: cắt $D$ thành hai tam giác bằng đường cao hạ từ đỉnh góc vuông $R$, nối một đường đi từ $P$ đến $R$ với một đường đi từ $R$ đến $Q$, rồi bỏ $R$.
3. Hãy cắt hình vuông theo một đường chéo và chứng minh bổ đề.
:::

::: exercise exr:tcd-bins {level=3}
Một thùng chứa được tổng trọng lượng $1$. Gọi $B(x)$ là số thùng ít nhất cho $n$ đồ vật có các trọng lượng $x_1, \ldots, x_n \in [0, b]$, trong đó $0 < b \le 1$.

1. Hãy chứng tỏ các đồ vật có tổng trọng lượng $w$ xếp vừa vào không quá $2w + 1$ thùng.
2. Hãy chứng tỏ $B(x) \le B(y) + 1 + 2 \sum_i x_i \mathbf{1}_{x_i \ne y_i}$ với mọi $x, y \in [0, b]^n$.
3. Cho $X_1, \ldots, X_n$ độc lập và thuộc $[0, b]$, và cho $M$ là một trung vị của $B(X)$. Hãy chứng tỏ $\mathbb{P}(\lvert B(X) - M \rvert \ge 1 + t) \le 4 e^{-t^2/(16b^2n)}$ với $t > 0$.
:::

::: exercise exr:tcd-tour-mean {level=3}
Hãy chứng minh @prop:tcd-tour-mean.

1. Hãy suy ra $T(x) \le 2\sqrt N$ từ @lem:tcd-squares.
2. Cho $X_1, \ldots, X_N$ độc lập và có phân phối đều, $N \ge 2$, và gọi $D_i$ là khoảng cách từ $X_i$ đến điểm khác gần nhất. Hãy chứng tỏ $\mathbb{P}(D_i \ge r) \ge (1 - \pi r^2)^{N-1}$ với $0 \le r \le \pi^{-1/2}$, và $T(X) \ge \sum_i D_i$.
3. Hãy chứng tỏ $\mathbb{E}D_i \ge \frac1{2 \sqrt N}$. Gợi ý: đặt $J_k = \int_0^{\pi/2} \cos^k\varphi \, d\varphi$, khi đó $J_{k-1}J_k = \frac\pi{2k}$.
:::

::: exercise exr:tcd-lower-tail {level=3}
Đuôi dưới của @thm:tcd-convex dùng tính lồi ở đâu?

1. Trong chứng minh của đuôi dưới, tập nào trong hai tập phải lồi? Hãy chứng tỏ định lý đúng với mỗi hàm $1$-Lipschitz $f$ sao cho mọi tập $\{ f \le a \}$ đều lồi.
2. Cho $n$ chẵn, cho $X$ có phân phối đều trên $\{0, 1\}^n$, và cho $A$ là tập của @sec:tcd-opening. Hàm $f(x) = -d(x, A)$ trên $[0, 1]^n$ là $1$-Lipschitz. Hãy chứng tỏ $\mathbb{P}(f(X) \le Mf - n^{1/4})$ không tiến tới $0$ khi $n \to \infty$. Bước nào của chứng minh không còn đúng?
:::

::: exercise exr:tcd-banach {level=3}
Cho $Z = \lVert \sum \varepsilon_i v_i \rVert$ và $\sigma > 0$ như trong @cor:tcd-banach.

1. Hãy chứng tỏ $\sigma$ hữu hạn, và $g(x) = \lVert \sum x_i v_i \rVert$ có hằng số Lipschitz $\sigma$ trên $[-1, 1]^n$. Hãy chứng minh @cor:tcd-banach.
2. Hãy chứng tỏ $g$ không có hằng số Lipschitz nào nhỏ hơn.
3. Hãy chứng tỏ $\mathbb{E}Z^2 - (\mathbb{E}Z)^2 \le 64\sigma^2$.
:::

::: exercise exr:tcd-constant {level=3}
Cho $\kappa > \frac14$. Hãy chứng tỏ bất đẳng thức $\mathbb{P}(A) \, \mathbb{E} \, e^{\kappa d_T(X, A)^2} \le 1$ sai với một phân phối tích nào đó và một tập $A$ nào đó. Vế trái tăng theo $\kappa$, nên ta có thể giả sử $\kappa < \frac12$.

Chọn $p \in (0, 1)$ sao cho $\kappa' = \kappa(1 - p) > \frac14$. Cho $X_1, \ldots, X_n$ là các bit độc lập, mỗi bit bằng $1$ với xác suất $p$. Đặt $s_n = \sqrt{np(1-p)}$, cho $a, b > 0$, và gọi $A$ là tập các điểm của $\{0, 1\}^n$ có không quá $np - as_n$ tọa độ bằng $1$.

1. Cho $n$ lớn, và cho $x$ có ít nhất $np + bs_n$ tọa độ bằng $1$. Hãy dùng @eq:tcd-levels để chứng tỏ $d_T(x, A)^2 \ge \frac{(a + b)^2s_n^2}{np + bs_n}$.
2. Hãy chứng tỏ $\liminf_{n \to \infty} \mathbb{P}(A) \, \mathbb{E} \, e^{\kappa d_T(X, A)^2} \ge \Phi(-a) \, \Phi(-b) \, e^{\kappa'(a + b)^2}$.
3. Lấy $b = \frac{2\kappa'a}{1 - 2\kappa'}$ và cho $a \to \infty$.
:::

::: exercise exr:tcd-passage {level=4 source=kesten1993}
Đánh số các cạnh nối các điểm kề nhau của lưới $\mathbb{Z}^d$, $d \ge 2$, và gán cho cạnh thứ $k$ một thời gian ngẫu nhiên $X_k \in [0, 1]$, sao cho các thời gian này độc lập với nhau. Thời gian của một đường đi là tổng thời gian của các cạnh của nó. Thời gian đi qua đầu tiên $T_n$ là cận dưới đúng của thời gian của các đường đi từ $0$ đến $(n, 0, \ldots, 0)$. Phương pháp này lấy từ [@talagrand1995].

1. Giả sử $X_k \ge \delta > 0$ với mọi $k$. Hãy chứng tỏ có một đường đi với thời gian nhỏ nhất, và đường đi này có không quá $n/\delta$ cạnh. Vậy $T_n$ chỉ phụ thuộc vào hữu hạn cạnh.
2. Cho $\pi(x)$ là một đường đi có thời gian nhỏ nhất ứng với các giá trị $x$. Hãy chứng tỏ $-T_n$ thỏa mãn @eq:tcd-weights với $\alpha_k(x) = 1$ khi $k \in \pi(x)$ và $0$ nếu không. Hãy chứng minh $\mathbb{P}(\lvert T_n - M \rvert \ge t) \le 4e^{-\delta t^2/(4n)}$ với một trung vị $M$ và $t \ge 0$.
:::

::: exercise exr:tcd-random-set {level=2 compute=true}
Cho $A$ là một tập gồm $m$ điểm ngẫu nhiên của $\{0, 1\}^{10}$, với $m = 10$, $50$, $100$ và $300$.

1. Hãy tính $d_T(x, A)$ với cả $1024$ điểm $x$ bằng @alg:tcd-least-norm. Hãy tìm khoảng cách lồi lớn nhất và khoảng cách Hamming lớn nhất.
2. Hãy tính $\mathbb{P}(A) \, \mathbb{E} \, e^{d_T(X, A)^2/4}$ với phân phối đều. Hãy làm lại với các bit độc lập, mỗi bit bằng $1$ với xác suất $\frac1{10}$.
3. Hãy so sánh các tích này với $1$ và với $\mathbb{P}(A)$.
:::

::: exercise exr:tcd-lean-patterns {level=2 lean=true}
Hãy chứng minh trong Lean rằng vectơ sai khác của $x$ và $y$ có bình phương độ dài là $d_H(x, y)$, và không có các giá $\alpha$ nào với $\sum \alpha_i^2 = 1$ làm cho $\{y\}$ đắt hơn $\sqrt{d_H(x, y)}$. Hai điều này gộp lại là @ex:tcd-one-point. Các tên hữu ích là `hammingDist`, `Finset.card_filter` và `Finset.sum_mul_sq_le_sq_mul_sq`.

```lean
theorem pattern_sq {n : ℕ} {β : Type*} [DecidableEq β] (x y : Fin n → β) :
    ∑ i, (if x i ≠ y i then (1 : ℝ) else 0) ^ 2 = hammingDist x y := by
  sorry

example {n : ℕ} {β : Type*} [DecidableEq β] (x y : Fin n → β) (α : Fin n → ℝ)
    (h : ∑ i, α i ^ 2 = 1) :
    (∑ i, α i * if x i ≠ y i then (1 : ℝ) else 0) ^ 2 ≤ hammingDist x y := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy một bạn cùng lớp.** Hãy giải thích khoảng cách lồi như một trò chơi: một người đặt các giá, và người kia chọn một điểm của $A$. Hãy chơi với @ex:tcd-two-points.
- **Thảo luận.** Những giả thiết nào của @thm:tcd-tour đúng với một dịch vụ giao hàng?
- **Dự án.** Hãy tìm các trọng số như trong @eq:tcd-weights cho độ dài của một dãy con chung dài nhất, và so sánh cận với một mô phỏng.
