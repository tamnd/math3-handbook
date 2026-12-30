---
title: "Bài tập"
source: content/D13-posets-lattices-matroids/12-hyperplane-arrangements/exercises.md
source_hash: "4d4df99e"
translator: agent
reviewed_by: ""
---

::: exercise exr:har-coordinate {level=1}
Cho $0 \le k \le n$, và cho $\mathcal{A}$ gồm các siêu phẳng $x_1 = 0, \dots, x_k = 0$ của $\mathbb{K}^n$. Chỉ ra rằng $L(\mathcal{A})$ đẳng cấu với dàn Boole $B_k$ và $\chi(\mathcal{A}, t) = t^{n-k} (t - 1)^k$.
:::

::: exercise exr:har-parallel {level=1}
Cho $m \ge 1$, cho $a \neq 0$ trong $\mathbb{K}^n$, và cho các số $b_1, \dots, b_m \in \mathbb{K}$ khác nhau. Chỉ ra rằng các siêu phẳng $a \cdot x = b_i$ có $\chi = t^{n-1} (t - m)$.
:::

::: exercise exr:har-square {level=1}
Cho $\mathcal{A}$ gồm bốn đường thẳng $x = 0$, $x = 1$, $y = 0$ và $y = 1$ của $\mathbb{R}^2$. Vẽ $L(\mathcal{A})$, chỉ ra rằng $\chi(\mathcal{A}, t) = (t - 2)^2$, và so sánh giá trị tại $t = -1$ với số phần của mặt phẳng.
:::

::: exercise exr:har-product {level=1}
Cho $\mathcal{A}$ là một sắp xếp trong $\mathbb{K}^n$ và $\mathcal{B}$ là một sắp xếp trong $\mathbb{K}^{n'}$. Chỉ ra rằng $L(\mathcal{A} \times \mathcal{B}) \cong L(\mathcal{A}) \times L(\mathcal{B})$ và $\chi(\mathcal{A} \times \mathcal{B}, t) = \chi(\mathcal{A}, t) \, \chi(\mathcal{B}, t)$.
:::

::: exercise exr:har-general {level=2}
Cho $\mathcal{A}$ là một sắp xếp gồm $m$ siêu phẳng ở vị trí tổng quát trong $\mathbb{K}^n$. Chỉ ra rằng
$$ \chi(\mathcal{A}, t) = \sum_{k=0}^{\min(m, n)} (-1)^k \binom{m}{k} t^{n-k} . $$
Kiểm tra công thức này với các đường thẳng của @ex:har-general-lines.
:::

::: exercise exr:har-braid-zero {level=2}
Cho $\mathcal{A}$ gồm các siêu phẳng $x_i = x_j$ với $1 \le i < j \le n$ và $x_i = 0$ với $1 \le i \le n$, trong $\mathbb{Q}^n$. Chỉ ra rằng $\chi(\mathcal{A}, t) = (t - 1)(t - 2) \cdots (t - n)$ theo hai cách: bằng @thm:har-finite-field, và bằng một đồ thị cùng @prop:har-graphical.
:::

::: exercise exr:har-type-b {level=2}
Cho $\mathcal{A}$ gồm các siêu phẳng $x_i = 0$ với $1 \le i \le n$ và $x_i = x_j$, $x_i = -x_j$ với $1 \le i < j \le n$, trong $\mathbb{Q}^n$. Với các số nguyên tố lẻ $p$, đếm các điểm của $\mathbb{F}_p^n$ không nằm trên siêu phẳng nào, và chỉ ra rằng $\chi(\mathcal{A}, t) = (t - 1)(t - 3) \cdots (t - 2n + 1)$.
:::

::: exercise exr:har-linial {level=2 compute=true}
*Sắp xếp Linial* gồm các siêu phẳng $x_i - x_j = 1$ với $1 \le i < j \le n$, trong $\mathbb{Q}^n$. Tìm đa thức đặc trưng của nó bằng tay với $n = 3$. Sau đó tính đa thức này với $n \le 5$ bằng `Linial` và `CharMobius` của `examples/D13/arrangement`, và nêu các giá trị $(-1)^n \chi(-1)$. Đa thức nào trong các đa thức này tách thành các nhân tử bậc $1$ có nghiệm nguyên?
:::

::: exercise exr:har-four-cycle {level=2}
Cho $G$ là chu trình với các cạnh $12$, $23$, $34$ và $14$. Chỉ ra rằng $\chi(\mathcal{A}_G, t) = t (t - 1)(t^2 - 3t + 3)$, và suy ra rằng $\mathcal{A}_G$ không siêu giải được.
:::

::: exercise exr:har-semiorder {level=3 source=stanley2007}
Cho $\mathcal{A}$ gồm $n(n-1)$ siêu phẳng $x_i - x_j = 1$ và $x_i - x_j = -1$ với $1 \le i < j \le n$, trong $\mathbb{R}^n$. Cho hai điểm của $\mathbb{R}^n$ không nằm trên siêu phẳng nào. Chúng thuộc cùng một *miền* khi, với mỗi $H \in \mathcal{A}$, các số $a_H \cdot x - b_H$ tại hai điểm đó có cùng dấu. Với một điểm $x$ không nằm trên siêu phẳng nào, đặt $i <_x j$ khi $x_i + 1 < x_j$. Các nửa thứ tự được định nghĩa trong @exr:odm-semiorder, dựa trên các thứ tự khoảng của @sec:odm-interval.

1. Chỉ ra rằng $<_x$ là một nửa thứ tự trên $[n]$, và nó chỉ phụ thuộc vào miền chứa $x$.
2. Chỉ ra rằng hai điểm có $<_x \; = \; <_y$ thuộc cùng một miền.
3. Cho $P$ là một nửa thứ tự trên $[n]$ với một biểu diễn bằng các đoạn $[\ell(i), \ell(i) + 1]$. Chỉ ra rằng $x = c \, \ell$ không nằm trên siêu phẳng nào và có $<_x \; = P$ với một số $c < 1$ thích hợp.
4. Vậy các miền tương ứng với các nửa thứ tự trên $[n]$. Đếm các nửa thứ tự trên $[3]$, và so sánh với $(-1)^3 \chi(\mathcal{A}, -1)$, trong đó $\chi(\mathcal{A}, t) = t^3 - 6t^2 + 12t$.
:::

::: exercise exr:har-chordal {level=4 source=stanley2007}
Cho $G$ là một đồ thị với tập đỉnh $V$ và tập cạnh $E$, và giả sử $\mathcal{A}_G$ siêu giải được. Bài tập này chứng minh rằng $G$ là đồ thị dây cung, bằng quy nạp theo $\lvert E \rvert$. Giả sử $L = L(M(G))$ có hạng $r \ge 1$, cho $x_0 \lessdot \dots \lessdot x_r$ là một xích môđula, và đặt $X = x_{r-1}$ và $D = E \setminus X$.

1. Chỉ ra rằng xích $x_0, \dots, x_{r-1}$ là môđula trong $[\emptyset, X]$, và $[\emptyset, X]$ là dàn các phẳng của đồ thị $G_X$ với tập đỉnh $V$ và tập cạnh $X$.
2. Chỉ ra rằng $D$ là tập mọi cạnh của $G$ nối hai thành phần $S$ và $T$ của $G_X$.
3. Giả sử $e, f \in D$ không có đầu mút chung. Áp dụng @eq:glt-modular cho $X$ và cho bao đóng của $\{e, f\}$, và tìm một mâu thuẫn.
4. Suy ra rằng các cạnh của $D$ có một đầu mút chung $v$, và các đầu mút còn lại của chúng đôi một kề nhau.
5. Chỉ ra rằng $G$ là đồ thị dây cung.
:::

::: exercise exr:har-lean {level=2 lean=true}
Trong Lean, chứng minh rằng có chính xác $(p - 1)^2$ điểm của $\mathbb{F}_p^2$ không nằm trên đường thẳng nào trong hai đường thẳng $x = 0$ và $y = 0$. Phát biểu này dùng `ZMod p` cho $\mathbb{F}_p$. Nó đúng với mọi $p \ge 1$, và lớp `NeZero p` nói rằng $p \neq 0$.

```lean
import Mathlib

theorem card_off_axes (p : ℕ) [NeZero p] :
    (Finset.univ.filter (fun v : ZMod p × ZMod p => v.1 ≠ 0 ∧ v.2 ≠ 0)).card
      = (p - 1) ^ 2 := by
  sorry
```
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao ba nhát cắt trên một chiếc bánh cho nhiều nhất $7$ phần, và vì sao đa thức $t^2 - 3t + 3$ biết điều này. Dùng @fig:har-cuts.
- *Dạy lại cho người khác.* Trình bày trên bảng cách đi từ cách xếp chỗ của @fig:har-seats trở lại cặp $(\alpha, (B_1, \dots, B_{p-n}))$ trong chứng minh của @thm:har-shi.
- Phương pháp trường hữu hạn đếm các điểm trên $\mathbb{F}_p$, còn hình vẽ thực đếm các phần. Thảo luận vì sao một đa thức có thể làm cả hai việc, với sắp xếp bện làm ví dụ.
- Dự án: Dùng `Shi`, `Catalan` và `Count` của `examples/D13/arrangement` để đếm các điểm trên $\mathbb{F}_p$ không nằm trên siêu phẳng nào của $\mathcal{S}_4$ và của $\mathcal{C}_4$, với các số nguyên tố $p < 40$. Với các số nguyên tố nào thì số đếm khớp với @eq:har-shi và @eq:har-catalan?
