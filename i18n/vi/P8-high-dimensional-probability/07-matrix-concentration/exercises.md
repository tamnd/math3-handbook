---
title: "Bài tập"
source: content/P8-high-dimensional-probability/07-matrix-concentration/exercises.md
source_hash: "084217ae"
translator: agent
reviewed_by: ""
---

::: exercise exr:mci-signs {level=1}
Cho $S = \sum_{i \le n} \varepsilon_i e_i e_i^{\mathsf T}$. Hãy tính $\sigma^2$ và $\lVert S \rVert$, và các cận của @thm:mci-khinchin và @cor:mci-expectation cho $\mathbb{E} \lVert S \rVert$.
:::

::: exercise exr:mci-projection {level=1}
Cho $P$ là ma trận của một phép chiếu trực giao có hạng $k$, và cho $s \in \mathbb{R}$. Hãy chứng tỏ rằng $e^{sP} = I + (e^s - 1)P$. Hãy tính $\operatorname{tr} e^{sP}$, và tính $\log(I + aP)$ với $a > -1$.
:::

::: exercise exr:mci-congruence {level=1}
Cho $A \preceq B$ và $C \succeq 0$. Bất đẳng thức $CAC \preceq CBC$ có đúng không? Có cần giả thiết $C \succeq 0$ không?
:::

::: exercise exr:mci-number {level=1}
Hãy tính cận của @cor:mci-expectation với $\sigma = M = 1$ và $n = 100$, rồi với $n = 10^6$.
:::

::: exercise exr:mci-trace-monotone {level=2}
Hãy chứng minh @prop:mci-trace-monotone.
:::

::: exercise exr:mci-inverse {level=2}
Cho $A$ là một ma trận xác định dương. Hãy chứng tỏ rằng $\langle x, A^{-1} x \rangle = \max_y \big( 2 \langle x, y \rangle - \langle y, Ay \rangle \big)$, và từ đó suy ra một lần nữa rằng $A \preceq B$ kéo theo $B^{-1} \preceq A^{-1}$.
:::

::: exercise exr:mci-rectangular {level=2}
Hãy chứng minh @cor:mci-rectangular bằng ma trận $X^\ast = \begin{bmatrix} 0 & X \\ X^{\mathsf T} & 0 \end{bmatrix}$. Trước hết, hãy chứng tỏ rằng $\lambda_{\max}(X^\ast) = \lVert X \rVert$.
:::

::: exercise exr:mci-expectation {level=2}
Hãy chứng minh @cor:mci-expectation.

1. Với $0 < \lambda < 3/M$, hãy chứng tỏ rằng $\mathbb{E} \lambda_{\max}(S) \le \frac1\lambda (\log n + g\sigma^2)$, với $g$ từ chứng minh của @thm:mci-bernstein. Sau đó lấy $\frac1\lambda = \frac M3 + \frac{\sigma}{\sqrt{2 \log n}}$.
2. Đối với chuẩn, hãy dùng ma trận khối có các khối $S$ và $-S$ trên đường chéo.
:::

::: exercise exr:mci-commuting {level=2}
Cho $A$ và $B$ là các ma trận đối xứng.

1. Giả sử $AB = BA$. Hãy chứng tỏ rằng $e^{A+B} = e^A e^B$, nên @eq:mci-golden-thompson là một đẳng thức.
2. Giả sử $e^{A+B} = e^A e^B$. Hãy chứng tỏ rằng $AB = BA$.
:::

::: exercise exr:mci-three {level=3}
Cho $A$, $B$ và $C$ là các ma trận của @ex:mci-three. Hãy chứng tỏ rằng $\operatorname{tr}(e^A e^B e^C) = \cosh s \, (2 - \sinh^2 s)$. Với những $s$ nào thì $\operatorname{tr} e^{A+B+C}$ lớn hơn giá trị tuyệt đối của số này?
:::

::: exercise exr:mci-variational {level=3}
Hãy chứng minh @lem:mci-variational. Gợi ý: tính $D(T \Vert P)$ với $P = e^{H + \log A}$.
:::

::: exercise exr:mci-root {level=3}
Cho $0 \preceq A \preceq B$. Hãy chứng tỏ rằng $A^{1/2} \preceq B^{1/2}$. Gợi ý: với $B$ xác định dương, hãy chứng tỏ rằng $\lVert A^{1/2} B^{-1/2} \rVert \le 1$, và so sánh các giá trị riêng của $A^{1/2} B^{-1/2}$ và của $B^{-1/4} A^{1/2} B^{-1/4}$.
:::

::: exercise exr:mci-coupons {level=3}
Trong @ex:mci-coupons, cho $0 < \eta < 1$ và $N \le (1 - \eta) n \log n$, và gọi $Z$ là số phiếu không xuất hiện.

1. Hãy chứng tỏ rằng $\operatorname{Var} Z \le \mathbb{E} Z$, rằng $\mathbb{E} Z \to \infty$, và rằng $\mathbb{P}(Z = 0) \to 0$ khi $n \to \infty$.
2. Hãy suy ra rằng không thể thay nhân tử $n$ trong dòng thứ hai của @eq:mci-chernoff bằng một hằng số.
:::

::: exercise exr:mci-khinchin {level=3}
Hãy chứng minh @thm:mci-khinchin, cho các dấu và cho các biến Gauss.
:::

::: exercise exr:mci-lower {level=3}
Đặt $S = \sum_i \varepsilon_i A_i$ và $\sigma^2 = \lVert \sum_i A_i^2 \rVert$. Hãy chứng tỏ rằng $\mathbb{E} \lvert Sx \rvert^4 \le 3 \big( \mathbb{E} \lvert Sx \rvert^2 \big)^2$ với mọi $x \in \mathbb{R}^n$, và từ đó suy ra $\mathbb{E} \lVert S \rVert \ge \sigma/\sqrt3$.
:::

::: exercise exr:mci-schatten {level=4 source=buchholz2005}
Đặt $S = \sum_i \varepsilon_i A_i$ và $V = \sum_i A_i^2$, và cho $p \ge 1$ là một số nguyên. Hãy chứng minh rằng
$$ \mathbb{E} \operatorname{tr} S^{2p} \le (2p - 1)^p \operatorname{tr} V^p . $$

1. Cho $q \ge 1$ là một số lẻ, và cho $W$, $Z$ và $A$ là các ma trận đối xứng với $W - Z = 2A$. Hãy chứng tỏ rằng $\operatorname{tr}\big( A(W^q - Z^q) \big) \le q \operatorname{tr}\big( A^2 (W^{q-1} + Z^{q-1}) \big)$.
2. Lấy kỳ vọng theo một dấu $\varepsilon_i$ trước, hãy chứng tỏ rằng $\mathbb{E} \operatorname{tr} S^{2p} \le (2p - 1) \, \mathbb{E} \operatorname{tr}(V S^{2p-2})$.
3. Hãy chứng minh bất đẳng thức Hölder cho vết của tích hai ma trận nửa xác định dương, và hoàn tất chứng minh.
4. Từ kết quả này, hãy tìm một cận cỡ $\sigma \sqrt{1 + \log n}$ cho $\mathbb{E} \lVert S \rVert$ mà không dùng hàm mũ nào.
:::

::: exercise exr:mci-families {level=2 compute=true}
Gói chương trình có ba danh sách ma trận: các ma trận $e_i e_i^{\mathsf T}$ với $i \le n$ (`DiagonalFamily`), các ma trận có phần tử $1$ tại mọi vị trí với $\lvert i - j \rvert = k$, trong đó $0 \le k < n$ (`ToeplitzFamily`), và các ma trận $A_{ij}$ của @ex:mci-gaussian-full (`FullFamily`). Hãy chia mỗi danh sách cho $\sigma$ của nó, để cả ba có cùng phương sai. Hãy tính trung bình của $\lVert \sum_i \varepsilon_i A_i \rVert$ với $n = 8, 16, 32$, và so sánh với @eq:mci-khinchin.
:::

::: exercise exr:mci-lean-congruence {level=2 lean=true}
Hãy chứng minh phần 1 của @lem:mci-order-rules trong Lean với một ma trận đối xứng $C$. Thứ tự trên các ma trận trong Mathlib là thứ tự của @def:mci-loewner.

```lean
open scoped MatrixOrder

example {n : Type*} [Fintype n] (A B C : Matrix n n ℝ) (hC : C.IsSymm) (h : A ≤ B) :
    C * A * C ≤ C * B * C := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy một bạn cùng lớp.** Hãy giải thích vì sao chứng minh của bất đẳng thức Hoeffding không dùng được cho ma trận, và định lý Lieb đưa ra điều gì thay cho $e^{a+b} = e^a e^b$.
- **Thảo luận.** Một công ty điền các ô trống trong một bảng điểm đánh giá bằng ma trận $\hat A$ của @prop:mci-completion. Người ta chỉ đánh giá những bộ phim mà họ đã chọn xem. Giả thiết nào không được thỏa mãn, và sai số có thể lệch theo hướng nào?
- **Dự án.** Hãy thay các dấu trong `EdgeSum` bằng các giá trị $1$ và $0$, trừ đi kỳ vọng, và so sánh chuẩn với @eq:mci-expectation khi có ít số hạng và khi có nhiều số hạng.
