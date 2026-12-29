---
title: "Bài tập"
source: content/D13-posets-lattices-matroids/06-mobius-functions-of-lattices/exercises.md
source_hash: "01e6e79e"
translator: agent
reviewed_by: ""
---

::: exercise exr:mfl-small {level=1}
Tính $\mu(\hat{0}, \hat{1})$ cho hình thoi $M_3$, có ba nguyên tử, và cho lục giác $H$, với $\hat{0} < a < c < \hat{1}$ và $\hat{0} < b < d < \hat{1}$ và không có quan hệ nào khác. Chỉ ra rằng $H$ phân bậc hạng $3$ nhưng không phải là dàn nửa môđula, và quy tắc về dấu của @thm:mfl-sign sai với $H$.
:::

::: exercise exr:mfl-weisner-three {level=1}
Trong $B_3$, cho $a = \{1\}$. Với mỗi $z \in B_3$, liệt kê các tập $x$ có $x \cup a = z$, và kiểm tra @eq:mfl-weisner. Sau đó cho $a = \{1, 2\}$, và kiểm tra @eq:mfl-weisner-dual với mỗi $w$.
:::

::: exercise exr:mfl-crosscut-chain {level=1}
Cho $L$ là một xích có $n \ge 1$ phần tử. Tìm các số $N_k$ của @thm:mfl-crosscut. Với $n \ge 3$, tìm mọi nhát cắt ngang của $L$, và kiểm tra @eq:mfl-crosscut-general cho từng nhát cắt ngang đó.
:::

::: exercise exr:mfl-divisors-complement {level=1}
Tìm các phần tử của $D_{12}$ không có phần bù. Giải thích $\mu(1, 12) = 0$ một lần bằng @cor:mfl-no-complement và một lần bằng @cor:mfl-atoms.
:::

::: exercise exr:mfl-chain-algebra {level=1}
Cho $L$ là xích $0 < 1 < 2$. Viết $e_0$, $e_1$ và $e_2$ của @prop:mfl-idempotents trong cơ sở $0, 1, 2$ của $A(L)$. Kiểm tra $e_1 e_1 = e_1$ và $e_1 e_2 = 0$ với phép nhân $x \cdot y = x \wedge y$.
:::

::: exercise exr:mfl-diamonds {level=2}
Với $n \ge 1$, cho $M_n$ là dàn gồm $\hat{0}$, $n$ nguyên tử và $\hat{1}$. Chỉ ra rằng $\mu(\hat{0}, \hat{1}) = n - 1$ theo ba cách: bằng @thm:mfl-weisner, bằng @thm:mfl-crosscut và bằng @thm:mfl-crapo. Những phần tử nào của $M_n$ có các phần bù so sánh được với nhau?
:::

::: exercise exr:mfl-partitions {level=2}
Đặt $\mu_n = \mu(\hat{0}, \hat{1})$ trong $\Pi_n$. Áp dụng phần 2 của @thm:mfl-weisner cho đối nguyên tử $a = \{1, \dots, n - 1\} | \{n\}$ để chỉ ra rằng $\mu_n = -(n - 1) \mu_{n-1}$ với $n \ge 2$. Suy ra $\mu_n = (-1)^{n-1} (n - 1)!$, giá trị của @thm:mob-partition-lattice. Dùng @prop:mob-partition-intervals cho các đoạn $[x, \hat{1}]$.
:::

::: exercise exr:mfl-subspaces {level=2}
Đặt $\mu_n = \mu(\hat{0}, \hat{1})$ trong dàn các không gian con của $\mathbb{F}_p^n$. Áp dụng phần 2 của @thm:mfl-weisner cho một siêu phẳng $a$ để chỉ ra rằng $\mu_n = -p^{n-1} \mu_{n-1}$ với $n \ge 1$. Suy ra giá trị $(-1)^n p^{\binom{n}{2}}$ của @thm:mob-subspace.
:::

::: exercise exr:mfl-coatoms {level=2 source=stanley2012}
Cho $L$ là một dàn hữu hạn, và cho $X \subseteq L \setminus \{\hat{1}\}$ chứa mọi đối nguyên tử. Gọi $M_k$ là số các tập $S \subseteq X$ có $\lvert S \rvert = k$ và $\bigwedge S = \hat{0}$. Chứng minh rằng $\mu(\hat{0}, \hat{1}) = \sum_{k \ge 0} (-1)^k M_k$ theo hai cách: từ dạng của @thm:mfl-crosscut với một tập $X$ thay cho $A$, áp dụng cho dàn đối ngẫu, và trực tiếp. Áp dụng kết quả cho $B_3$ và các đối nguyên tử của nó.
:::

::: exercise exr:mfl-lcm {level=2}
Dùng @prop:mfl-determinant với $f(k) = 1/k$ để chứng minh rằng

$$ \det \bigl[ \operatorname{lcm}(i, j) \bigr]_{i, j = 1}^{n} = \prod_{k=1}^{n} \Bigl( k \prod_{p \mid k} (1 - p) \Bigr) , $$

trong đó $p$ chạy qua các số nguyên tố chia hết $k$. Kiểm tra trực tiếp giá trị với $n = 3$.
:::

::: exercise exr:mfl-strict-chain {level=2}
Cho $P$ là một xích có $n$ phần tử. Tìm $\Omega^{\circ}(P, m)$, và kiểm tra @eq:mfl-reciprocity với giá trị của $\Omega(P, m)$ từ @sec:lnx-order-polynomial.
:::

::: exercise exr:mfl-intervals {level=2 compute=true}
Với $n \ge 1$, gọi $I_n$ là tập gồm các đoạn $\{i, i + 1, \dots, j\}$ với $1 \le i \le j \le n$, cùng với $\varnothing$, sắp theo quan hệ bao hàm.

1. Chỉ ra rằng $I_n$ là một dàn.
2. Dựng $I_n$ bằng `FromRelation` của `examples/D13/lattice`, và dùng `FromLattice` và `MuFrom` của `examples/D13/mobiuslat` để tính $\mu(\varnothing, \{1, \dots, n\})$ với $n = 1, \dots, 8$. Kiểm tra rằng các giá trị là $-1, 1, 0, 0, 0, 0, 0, 0$.
3. Chứng minh các giá trị này bằng @thm:mfl-crosscut.
:::

::: exercise exr:mfl-complemented {level=3 compute=true}
Mệnh đề đảo của @cor:mfl-no-complement sai.

1. Dùng `All` và `IsComplemented` của `examples/D13/lattice` và `MuFrom` của `examples/D13/mobiuslat` để chỉ ra rằng mọi dàn có phần bù với nhiều nhất 7 phần tử đều thỏa mãn $\mu(\hat{0}, \hat{1}) \ne 0$.
2. Tìm một dàn có phần bù với 8 phần tử và $\mu(\hat{0}, \hat{1}) = 0$. Lấy ba nguyên tử, và cho một nguyên tử nằm dưới đúng một phần tử, không kể chính nó và $\hat{1}$.
:::

::: exercise exr:mfl-gcd-power {level=3}
Cho $k \ge 1$. Với $m \ge 1$, gọi $J_k(m)$ là số các bộ $k$ số $(i_1, \dots, i_k) \in [m]^k$ với $\gcd(i_1, \dots, i_k, m) = 1$. Chứng minh rằng $\sum_{d \mid m} J_k(d) = m^k$, và suy ra

$$ \det \bigl[ \gcd(i, j)^k \bigr]_{i, j = 1}^{n} = J_k(1) \, J_k(2) \cdots J_k(n) . $$

Chỉ ra rằng $J_1 = \varphi$, nên trường hợp $k = 1$ chính là @eq:mfl-smith.
:::

::: exercise exr:mfl-nbb {level=4 source=blasssagan1997}
Cho $L$ là một dàn hữu hạn với tập nguyên tử $A$, và cố định một thứ tự toàn phần $\lhd$ trên $A$. Một tập khác rỗng $D \subseteq A$ là *bị chặn dưới* nếu có một nguyên tử $a$ thỏa mãn $a \lhd d$ với mỗi $d \in D$ và $a \le \bigvee D$. Một tập $S \subseteq A$ là *NBB* nếu không có tập con nào của $S$ bị chặn dưới. A. Blass và B. Sagan đã chứng minh

$$ \mu(\hat{0}, x) = \sum_{S \text{ NBB}, \; \bigvee S = x} (-1)^{\lvert S \rvert} . $$

1. Chỉ ra rằng tổng của $(-1)^{\lvert S \rvert}$ trên mọi $S \subseteq A$ với $\bigvee S = x$ bằng $\mu(\hat{0}, x)$.
2. Với một tập $S$ không phải là NBB, gọi $a_0(S)$ là nguyên tử nhỏ nhất theo $\lhd$ chặn dưới một tập con nào đó của $S$. Đặt $S^{*} = S \mathbin{\triangle} \{a_0(S)\}$. Chỉ ra rằng $\bigvee S^{*} = \bigvee S$.
3. Chỉ ra rằng $S^{*}$ không phải là NBB và $a_0(S^{*}) = a_0(S)$. Khi $a_0 \notin S$, một tập con $D^{\prime}$ của $S \cup \{a_0\}$ chứa $a_0$ có thể được thay bằng $(D^{\prime} \setminus \{a_0\}) \cup D$, trong đó $D \subseteq S$ là một tập bị $a_0$ chặn dưới.
4. Kết luận định lý. Sau đó tìm các tập NBB của $\Pi_3$ đối với thứ tự $12 \lhd 13 \lhd 23$.
:::

::: exercise exr:mfl-lean {level=2 lean=true}
Trong Lean, chứng minh @eq:mfl-determinant cho xích $0 < 1 < 2$, trong đó $x \wedge y = \min(x, y)$. Mathlib có `Matrix.det_fin_three`.

```lean
import Mathlib

open Matrix

theorem chain_three_det (f : Fin 3 → ℚ) :
    (Matrix.of fun i j : Fin 3 => f (min i j)).det = f 0 * (f 1 - f 0) * (f 2 - f 1) := by
  sorry
```
:::

## Cùng trao đổi

- Định lý Weisner, định lý nhát cắt ngang và định lý của Crapo đều thu hẹp hệ thức truy hồi cho $\mu$ về ít phần tử hơn. Giải thích cho một người bạn mỗi định lý giữ lại những phần tử nào, với $\Pi_4$ làm ví dụ.
- *Dạy lại cho người khác.* Giải thích bốn bước của chứng minh @thm:mfl-crapo trên bảng đen. Vẽ $N_5$ và hỏi người nghe những cặp nào còn lại sau mỗi bước.
- Vì sao luật thuận nghịch cần đa thức thứ tự ngặt? Thử $m = 1$ với tập sắp thứ tự $2 + 1$, và nói xem $\Omega(P, -1) = 0$ có nghĩa là gì.
- Dự án: Với mỗi dàn có nhiều nhất 7 phần tử, tìm số lớn nhất và số nhỏ nhất các hạng tử mà @thm:mfl-crapo cần khi $a$ chạy qua mọi cách chọn. Dùng `Complements` của `examples/D13/mobiuslat`.
