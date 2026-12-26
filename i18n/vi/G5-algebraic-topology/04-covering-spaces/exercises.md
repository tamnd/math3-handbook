---
title: "Bài tập"
source: content/G5-algebraic-topology/04-covering-spaces/exercises.md
source_hash: "4bb21b32"
translator: agent
reviewed_by: ""
---

::: exercise exr:covr-square-map {level=1}
Cho $p_2(z) = z^2$ trên đường tròn đơn vị $S^1 \subseteq \mathbb{C}$. Với $w \in S^1$, hãy chứng tỏ rằng $U = S^1 \setminus \{ -w \}$ được phủ đều, và hãy viết ra hai lá của nó cùng nghịch đảo của $p_2$ trên mỗi lá. Sau đó hãy tìm các phép nâng từ $1$ của các vòng $\omega_1$ và $\omega_2$, và cho biết phép nâng nào là một vòng.
:::

::: exercise exr:covr-deck-line {level=1}
Cho $\varphi$ là một phép biến đổi phủ của $p \colon \mathbb{R} \to S^1$. Hãy chứng tỏ rằng $\varphi(x) - x$ là một số nguyên với mỗi $x$, và nó không phụ thuộc vào $x$. Hãy kết luận rằng $\operatorname{Deck}(\mathbb{R}) \cong \mathbb{Z}$, và kiểm tra rằng đẳng cấu của @thm:covr-deck-group gửi lớp có bậc $n$ tới phép tịnh tiến một đoạn $n$.
:::

::: exercise exr:covr-torus-six {level=1}
Cho $f \colon T^2 \to T^2$ là ánh xạ cảm sinh trên $T^2 = \mathbb{R}^2 / \mathbb{Z}^2$ bởi $(x, y) \mapsto (2 x, 3 y)$. Hãy chứng tỏ rằng $f$ được định nghĩa tốt, và liệt kê các điểm của thớ trên lớp của $(0, 0)$. Hãy chứng tỏ rằng $f$ là một ánh xạ phủ có $6$ lá. Hãy tính $f_* \colon \mathbb{Z}^2 \to \mathbb{Z}^2$ và kiểm tra @prop:covr-sheets.
:::

::: exercise exr:covr-lean-line {level=1 lean=true}
Hãy chứng minh trong Lean rằng ánh xạ $\mathbb{R} \to \mathbb{R} / \mathbb{Z}$ là một ánh xạ phủ. Trong Mathlib, `AddCircle (1 : ℝ)` là thương của $\mathbb{R}$ theo nhóm con $\mathbb{Z}$, phép ép kiểu `(↑)` là ánh xạ thương, và `IsCoveringMap` là @def:covr-covering.

```lean
import Mathlib.Topology.Covering.AddCircle
import Mathlib.Topology.Instances.AddCircle.Real

example : IsCoveringMap ((↑) : ℝ → AddCircle (1 : ℝ)) := by
  sorry
```
:::

::: lean exr:covr-lean-line
:::

::: exercise exr:covr-simply-connected-trivial {level=2}
Cho $X$ đơn liên và liên thông đường địa phương, và cho $p \colon \tilde{X} \to X$ là một ánh xạ phủ. Hãy chứng tỏ rằng mỗi thành phần liên thông đường của $\tilde{X}$ là mở, và $p$ ánh xạ nó đồng phôi lên $X$. Hãy kết luận rằng $\tilde{X}$ đẳng cấu với một phủ tầm thường $X \times D \to X$ với $D$ rời rạc.
:::

::: exercise exr:covr-rpn-torus {level=2}
Cho $n \ge 2$. Hãy chứng tỏ rằng mọi ánh xạ $\mathbb{R}P^n \to S^1 \times S^1$ đều đồng luân không. Sau đó hãy tìm một ánh xạ $S^1 \times S^1 \to \mathbb{R}P^2$ không đồng luân không, và chứng minh rằng nó không đồng luân không.
:::

::: exercise exr:covr-seven-covers {level=2}
Hãy dùng @cor:covr-permutations để liệt kê các không gian phủ $3$ lá liên thông của hình số tám sai khác đẳng cấu, bằng các cặp $(\sigma, \tau)$ hoán vị của $\{ 1, 2, 3 \}$. Hãy chứng tỏ rằng có bảy không gian như vậy. Những không gian nào là chuẩn tắc? Với mỗi không gian, hãy cho số nhóm con của $F_2$ trong lớp liên hợp của nó, và kiểm tra rằng tổng các số này bằng $13$.
:::

::: exercise exr:covr-lens-higher {level=2}
Cho $n \ge 2$, $m \ge 2$, và cho $r_1, \dots, r_n$ là các số nguyên nguyên tố cùng nhau với $m$. Cho $\mathbb{Z}/m$ tác động lên $S^{2n - 1} \subseteq \mathbb{C}^n$ bởi $k \cdot (z_1, \dots, z_n) = (\zeta^{k r_1} z_1, \dots, \zeta^{k r_n} z_n)$, với $\zeta = e^{2 \pi i / m}$. Hãy chứng tỏ rằng không gian quỹ đạo có nhóm cơ bản $\mathbb{Z}/m$. Sai khác đẳng cấu, nó có bao nhiêu không gian phủ liên thông đường?
:::

::: exercise exr:covr-torus-klein {level=2}
Cho $G$ là nhóm của @ex:covr-klein. Hãy chứng tỏ rằng các ánh xạ $a^m b^{2 k}$ là các phép tịnh tiến theo các vectơ $(m, 2 k)$, và chúng tạo thành một nhóm con chuẩn tắc $G_0$ chỉ số $2$ trong $G$. Hãy chứng tỏ rằng $\mathbb{R}^2 / G_0$ là một mặt xuyến và ánh xạ cảm sinh $\mathbb{R}^2 / G_0 \to \mathbb{R}^2 / G$ là một ánh xạ phủ $2$ lá. Nhóm con nào của $\pi_1(K)$ ứng với nó?
:::

::: exercise exr:covr-sheets-divide {level=2}
Cho $X$ liên thông đường và liên thông đường địa phương. Cho $p \colon \tilde{X} \to X$ và $p' \colon \tilde{X}' \to X$ là các ánh xạ phủ với $\tilde{X}$ và $\tilde{X}'$ liên thông đường, và cho $r \colon \tilde{X} \to \tilde{X}'$ là một ánh xạ với $p' \circ r = p$. Phần cuối của chứng minh @thm:covr-universal chỉ ra rằng $r$ là toàn ánh và là một ánh xạ phủ. Cho $p$ có $n$ lá, với $n$ hữu hạn. Hãy chứng tỏ rằng $p'$ có một số hữu hạn $m$ lá, và $r$ có $n / m$ lá. Sau đó hãy tìm mọi ánh xạ $r$ như vậy cho $p(z) = z^6$ và $p'(z) = z^2$ trên đường tròn.
:::

::: exercise exr:covr-warsaw {level=3}
Cho $Y \subseteq \mathbb{R}^2$ là đường tròn Warsaw: đường cong sin đóng của nhà tôpô $\{ (x, \sin(1/x)) : 0 < x \le 1 \} \cup (\{ 0 \} \times [-1, 1])$, cùng với một cung nằm ngoài nó đi từ $(1, \sin 1)$ tới $(0, -1)$.

1. Hãy chứng tỏ rằng $Y$ liên thông đường nhưng không liên thông đường địa phương.
2. Hãy chứng tỏ rằng $\pi_1(Y)$ tầm thường.
3. Hãy tìm một ánh xạ $f \colon Y \to S^1$ không có phép nâng lên $\mathbb{R}$, và giải thích bước nào của chứng minh @thm:covr-lifting-criterion không thực hiện được.
:::

::: exercise exr:covr-orbit-plane {level=3}
Cho $\mathbb{Z}$ tác động lên $Y = \mathbb{R}^2 \setminus \{ 0 \}$ bởi $n \cdot (x, y) = (2^n x, 2^{-n} y)$. Hãy chứng tỏ rằng đây là một tác động phủ. Hãy chứng tỏ rằng không gian quỹ đạo $Y / \mathbb{Z}$ không Hausdorff, bằng các ảnh của $(1, 0)$ và $(0, 1)$. Hãy tìm $\pi_1(Y / \mathbb{Z}) / q_* \pi_1(Y)$.
:::

::: exercise exr:covr-earring-bouquet {level=3}
Cho $B = \bigvee_{n \ge 1} S^1$ là bó đếm được đường tròn của @def:svk-bouquet, với tôpô của một đồ thị, và cho $W$ là bông tai Hawaii. Hãy chứng tỏ rằng $B$ nửa địa phương đơn liên và không compact. Hãy chứng tỏ rằng ánh xạ $B \to W$ gửi đường tròn thứ $n$ lên $C_n$ là một song ánh liên tục nhưng không phải là một phép đồng phôi.
:::

::: exercise exr:covr-rank-covers {level=3}
Cho $X$ là một đồ thị hữu hạn liên thông có $V$ đỉnh và $E$ cạnh, và cho $p \colon \tilde{X} \to X$ là một không gian phủ $n$ lá liên thông. Hãy chứng tỏ rằng $\tilde{X}$ là một đồ thị có $n V$ đỉnh và $n E$ cạnh, mà các cạnh là các phép nâng của các cạnh của $X$. Hãy suy ra từ @cor:svk-graph-rank rằng một nhóm con chỉ số $n$ trong một nhóm tự do hạng $r$ là nhóm tự do hạng $n (r - 1) + 1$. Với những $s$ nào thì $F_3$ có một nhóm con chỉ số hữu hạn là nhóm tự do hạng $s$?
:::

::: exercise exr:covr-hall-general {level=4 source=hall1949}
Cho $s_n(F_k)$ là số nhóm con chỉ số $n$ trong nhóm tự do $F_k$ hạng $k \ge 1$.

1. Hãy chứng tỏ rằng $s_n(F_k) = n (n!)^{k - 1} - \sum_{j = 1}^{n - 1} ((n - j)!)^{k - 1} s_j(F_k)$, và kiểm tra rằng công thức này cho $s_n(F_1) = 1$.
2. Hãy chứng tỏ rằng $s_n(F_k) / (n (n!)^{k - 1}) \to 1$ khi $n \to \infty$ với $k \ge 2$.
:::

::: exercise exr:covr-stallings-howson {level=4 source=stallings1983}
Cho $H$ và $J$ là các nhóm con hữu hạn sinh của $F_k$, với các đồ thị đã gấp $\Gamma_H$ và $\Gamma_J$ từ @alg:covr-fold. Cho $\Gamma$ là đồ thị có nhãn mà các đỉnh là các cặp $(u, v)$, với $u$ là một đỉnh của $\Gamma_H$ và $v$ là một đỉnh của $\Gamma_J$. Nó có một mũi tên mang nhãn $x$ từ $(u, v)$ tới $(u', v')$ khi $\Gamma_H$ có một mũi tên mang nhãn $x$ từ $u$ tới $u'$ và $\Gamma_J$ có một mũi tên như vậy từ $v$ tới $v'$.

1. Hãy chứng tỏ rằng $\Gamma$ đã được gấp, và một từ rút gọn đọc ra một đường đi khép kín từ cặp gốc trong $\Gamma$ khi và chỉ khi nó nằm trong $H \cap J$.
2. Hãy suy ra rằng $H \cap J$ hữu hạn sinh (định lý Howson).
3. Hãy chứng tỏ rằng $H$ là một nhân tử tự do của một nhóm con chỉ số hữu hạn trong $F_k$, bằng cách thêm các mũi tên vào $\Gamma_H$ cho tới khi nó là một đồ thị phủ (định lý Marshall Hall).
:::

::: exercise exr:covr-hall-compute {level=2 compute=true}
Hãy dùng các hàm `HallCounts`, `TransitivePairs` và `CoverClasses` của gói Go `covers`. Hãy tính $s_n$ với $n \le 10$, và $t_n$ và $c_n$ với $n \le 5$. Hãy kiểm tra $t_n = (n - 1)! \, s_n$. Với $n = 2, 3, 4$, hãy so sánh $c_n$ với số nhóm con chỉ số $n$, và giải thích vì sao $c_n \le s_n$.
:::

::: exercise exr:covr-fold-compute {level=2 compute=true}
Hãy dùng hàm `Fold` của gói Go `covers`, với `A` và `B` thay cho $a^{-1}$ và $b^{-1}$. Hãy gấp các nhóm con $\langle a^2, b^2, a b \rangle$, $\langle a b a^{-1}, b \rangle$ và $\langle a^3, b, a b a^{-1}, a^2 b a^{-2} \rangle$ của $F_2$. Với mỗi nhóm con, hãy quyết định nó có chỉ số hữu hạn hay không, cho biết chỉ số khi có, và kiểm tra xem $a b a b$ có nằm trong nó không.
:::
