---
title: "Bài tập"
source: content/G5-algebraic-topology/06-singular-homology/exercises.md
source_hash: "e9326704"
translator: agent
reviewed_by: ""
---

::: exercise exr:shom-dd-triangle {level=1}
Cho $X$ là phức đơn hình có thứ tự gồm mọi tập con khác rỗng của $\{ 0, 1, 2 \}$.

1. Hãy viết $\partial [0, 1, 2]$ và $\partial \partial [0, 1, 2]$ theo từng số hạng, và kiểm tra rằng mỗi đỉnh xuất hiện hai lần với dấu ngược nhau.
2. Hãy viết các ma trận $D_1$ và $D_2$ của $\partial_1$ và $\partial_2$ trong các cơ sở của @ex:shom-triangle, và kiểm tra rằng $D_1 D_2 = 0$.
3. Hãy tìm đồng điều của $X$, và giải thích câu trả lời bằng @cor:shom-contractible.
:::

::: exercise exr:shom-three-points {level=1}
Cho $X = \{ p, q, r \}$ với tôpô rời rạc.

1. Hãy mô tả mọi đơn hình kỳ dị $n$ chiều của $X$, và chứng tỏ rằng $C(X)$ là tổng trực tiếp của ba bản sao của phức của một điểm.
2. Hãy tìm $H_n(X)$ và $\tilde{H}_n(X)$ với mọi $n$.
3. Hãy tìm $H_0(\mathbb{Q})$, trong đó $\mathbb{Q}$ có tôpô con của $\mathbb{R}$.
:::

::: exercise exr:shom-triangle-boundary {level=1}
Biên của một tam giác là một đường tròn.

1. Hãy tính đồng điều đơn hình của phức có các đỉnh $0$, $1$, $2$ và các cạnh $[0, 1]$, $[0, 2]$, $[1, 2]$, bằng @alg:shom-homology.
2. Hãy tính nó cho phức Delta của đường tròn có một đỉnh và một cạnh.
3. Hãy tính nó cho phức Delta có hai đỉnh $u$, $w$ và hai cạnh, cả hai đều đi từ $u$ tới $w$. Hãy cho một phần tử sinh của $H^\Delta_1$ trong mỗi trường hợp.
:::

::: exercise exr:shom-euler-count {level=1}
Hãy tính $V - E + F$ cho khối hai mươi mặt và cho hình trụ $S^1 \times I$ được cắt thành $6$ tam giác với $6$ đỉnh. Hãy dùng các số Betti của $S^2$ và của $S^1$, cùng với @eq:shom-euler, để giải thích cả hai giá trị.
:::

::: exercise exr:shom-lean-triangle {level=1 lean=true}
Hãy chứng minh trong Lean rằng $D_1 D_2 = 0$ cho biên của tam giác $[0, 1, 2]$. Các hàng của `d1` là các đỉnh $0$, $1$, $2$ và các cột của nó là các cạnh $[0, 1]$, $[0, 2]$, $[1, 2]$. Cột `d2` là $\partial [0, 1, 2] = [1, 2] - [0, 2] + [0, 1]$.

```lean
import Mathlib.LinearAlgebra.Matrix.Notation

def d1 : Matrix (Fin 3) (Fin 3) ℤ := !![-1, -1, 0; 1, 0, -1; 0, 1, 1]

def d2 : Matrix (Fin 3) (Fin 1) ℤ := !![1; -1; 1]

example : d1 * d2 = 0 := by
  sorry
```
:::

::: lean exr:shom-lean-triangle
:::

::: exercise exr:shom-wedge {level=2}
Cho $S^1 \vee S^1$ cấu trúc phức Delta với một đỉnh $v$ và hai cạnh $a$ và $b$.

1. Hãy tính đồng điều đơn hình của nó.
2. Hãy cho nó một cấu trúc phức đơn hình, với ít đỉnh nhất có thể, và tính lại bằng @alg:shom-homology.
3. Hãy dùng @cor:shom-h1-examples để kiểm tra $H_1$. Những phần tử nào của $\pi_1$ nằm trong hạt nhân của đồng cấu Hurewicz?
:::

::: exercise exr:shom-klein-again {level=2}
Chai Klein cũng là hình vuông với từ $a a b b$ (@prop:cw-klein-rp2 chứng tỏ rằng nó là $\mathbb{R}P^2 \# \mathbb{R}P^2$).

1. Hãy chứng tỏ rằng việc cắt hình vuông theo một đường chéo không cho một phức Delta: một trong hai tam giác có ba mũi tên chạy vòng thành một chu trình. Thay vào đó, hãy cắt hình vuông thành bốn tam giác bằng cả hai đường chéo, với một đỉnh mới ở tâm, và đặt tâm ở cuối trong mỗi tam giác.
2. Hãy tính đồng điều đơn hình của nó, và so sánh với @prop:shom-klein.
3. Hãy tìm một chu trình $1$ chiều mà lớp của nó có cấp $2$, và vẽ nó trên hình vuông.
:::

::: exercise exr:shom-chain-homotopic {level=2}
Cho $C$ và $D$ là các phức xích.

1. Hãy chứng tỏ rằng đồng luân xích là một quan hệ tương đương trên các ánh xạ xích $C \to D$.
2. Hãy chứng tỏ rằng nếu $f \simeq f'$ bởi $s$ và $g \colon D \to E$ là một ánh xạ xích, thì $g f \simeq g f'$ bởi $g s$.
3. Cho $C$ là $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to 0$ ở các bậc $1$ và $0$. Hãy chứng tỏ rằng ánh xạ đồng nhất của $C$ không đồng luân xích với $0$, mặc dù cả hai cảm sinh cùng một ánh xạ trên $H_1(C) = 0$. Chúng cảm sinh những ánh xạ nào trên $H_0(C)$?
:::

::: exercise exr:shom-reduced-point {level=2}
1. Hãy viết phức xích tăng cường của một điểm, và chứng tỏ trực tiếp rằng nó khớp.
2. Hãy chứng tỏ rằng $\tilde{H}_n(X) = 0$ với mọi $n$ khi và chỉ khi $X$ liên thông đường và $H_n(X) = 0$ với mọi $n \ge 1$.
3. Cho $x_0 \in X$. Hãy chứng tỏ rằng $\tilde{H}_n(X)$ đẳng cấu với đồng điều của phức thương $C(X) / C(\{ x_0 \})$. Hãy dùng ánh xạ hằng $X \to \{ x_0 \}$, một phép co rút.
:::

::: exercise exr:shom-mobius {level=2}
Dải Möbius là hình vuông $[0, 1]^2$ với $(0, t) \sim (1, 1 - t)$.

1. Hãy cắt nó thành hai tam giác, và cho nó một cấu trúc phức Delta.
2. Hãy tính đồng điều đơn hình của nó.
3. Hãy so sánh với đồng điều của $S^1$ mà @thm:shom-homotopy-invariance và @cor:shom-h1-examples cho. Chu trình $1$ chiều nào chạy dọc mép của dải đồng điều với hai lần một phần tử sinh?
:::

::: exercise exr:shom-dunce-hat {level=2}
Mũ lừa là tam giác có ba cạnh được dán theo từ $a a a^{-1}$.

1. Hãy cắt tam giác thành các tam giác sao cho kết quả là một phức Delta. Hãy dùng ít tam giác nhất có thể.
2. Hãy tính đồng điều đơn hình của nó.
3. Hãy dùng @thm:shom-hurewicz và @prop:cw-presentation để kiểm tra $H_1$. Mũ lừa co rút được. Điều đó có phù hợp với câu trả lời của bạn không?
:::

::: exercise exr:shom-compute-snf {level=2 compute=true}
Hãy dùng các hàm `Boundary`, `SNF` và `Homology` của `examples/G5/homology/homology.go`.

1. Hãy tính đồng điều của mặt xuyến $7$ đỉnh của @fig:cw-triangulation, của mặt phẳng xạ ảnh $6$ đỉnh của @sec:shom-simplicial, và của biên của đơn hình $4$ chiều.
2. Hãy in các nhân tử bất biến của mỗi ma trận biên, và kiểm tra @eq:shom-euler trong mỗi trường hợp.
3. Hãy bỏ một tam giác khỏi mặt xuyến $7$ đỉnh và tính lại. Hãy giải thích vì sao $b_2$ giảm xuống $0$ trong khi $b_1$ vẫn bằng $2$.
:::

::: exercise exr:shom-prism-proof {level=3}
Bài tập này kiểm tra @thm:shom-homotopy-invariance bằng lăng trụ ở các bậc thấp.

1. Với $n = 1$, hãy viết $P \sigma$ dưới dạng hai đơn hình kỳ dị $2$ chiều, và liệt kê sáu cạnh của các biên của chúng cùng với dấu. Hãy kiểm tra rằng $\partial P \sigma + P \partial \sigma = g \circ \sigma - f \circ \sigma$.
2. Với $n = 2$, hãy viết $P \sigma$ dưới dạng ba đơn hình kỳ dị $3$ chiều, và kiểm tra cùng đẳng thức đó. Hãy vẽ mười hai mặt trên @fig:shom-prism.
3. Hãy suy ra @thm:shom-homotopy-invariance cho $H_1$ từ các phần 1 và 2 mà không dùng @prop:shom-prism.
:::

::: exercise exr:shom-hurewicz-proof {level=3}
Cho $X$ liên thông đường, và cho $\Phi$ và $\gamma_x$ như trong chứng minh của @thm:shom-hurewicz.

1. Hãy chứng tỏ rằng hạn chế của $\Phi$ lên $Z_1(X)$ cảm sinh một đồng cấu $\bar{\Phi} \colon H_1(X) \to \pi_1(X, x_0)^{\mathrm{ab}}$.
2. Hãy chứng tỏ rằng $\bar{\Phi} \circ \bar{h}$ là ánh xạ đồng nhất, trong đó $\bar{h}$ là ánh xạ mà $h$ cảm sinh trên abel hóa.
3. Hãy chứng tỏ rằng $\bar{h} \circ \bar{\Phi}$ là ánh xạ đồng nhất, bằng phép tính trong chứng minh rằng $h$ là toàn ánh.
4. Hãy chứng tỏ rằng $\bar{\Phi}$ không phụ thuộc vào việc chọn các đường $\gamma_x$.
:::

::: exercise exr:shom-torus-ranks {level=3}
Cho $X$ là mặt xuyến $7$ đỉnh của @fig:cw-triangulation, với các tam giác $\{ i, i+1, i+3 \}$ và $\{ i, i+2, i+3 \}$ theo modulo $7$.

1. Hãy chứng tỏ rằng $r_1 = 6$, vì khung $1$ chiều là một đồ thị liên thông có $7$ đỉnh.
2. Hãy chứng tỏ rằng các chu trình $2$ chiều tạo thành một nhóm hạng $1$: nếu một chu trình $2$ chiều có hệ số $m$ tại một tam giác, thì nó có hệ số $\pm m$ tại các tam giác kề. Hãy kết luận rằng $r_2 = 13$.
3. Hãy suy ra $b_1 = 2$, và chứng tỏ rằng $H_1$ không có xoắn bằng @thm:shom-simplicial-singular và @cor:shom-h1-examples.
:::

::: exercise exr:shom-genus-two {level=3}
Mặt $M_2$ là bát giác với từ $a_1 b_1 a_1^{-1} b_1^{-1} a_2 b_2 a_2^{-1} b_2^{-1}$.

1. Hãy cắt bát giác thành $6$ tam giác bằng các đường chéo xuất phát từ một góc. Hãy chứng tỏ rằng kết quả, với một đỉnh, $9$ cạnh và $6$ tam giác, là một phức Delta với một thứ tự thích hợp của các đỉnh của mỗi tam giác.
2. Hãy tính đồng điều đơn hình của nó.
3. Hãy kiểm tra rằng $\chi = -2$, và so sánh với bảng của @sec:shom-comparison.
:::

::: exercise exr:shom-poincare1900 {level=4 source=poincare1900}
Poincaré [@poincare1900] đã tính các số Betti từ các ma trận liên thuộc theo modulo các số nguyên tố, và tìm ra các hệ số xoắn khi các số đếm theo modulo những số nguyên tố khác nhau không khớp nhau. Cho $C$ là một phức xích với $C_n = \mathbb{Z}^{c_n}$, và cho $p$ là một số nguyên tố. Hãy rút gọn các ma trận biên theo modulo $p$, và gọi $b_n^{(p)}$ là số chiều của đồng điều trên trường $\mathbb{Z}/p$.

1. Hãy chứng tỏ rằng $b_n^{(p)} = b_n + t_n(p) + t_{n-1}(p)$, trong đó $t_n(p)$ là số hệ số xoắn của $H_n(C)$ chia hết cho $p$.
2. Hãy tìm $b_n^{(2)}$ và $b_n^{(3)}$ cho $\mathbb{R}P^2$ và cho chai Klein.
3. Hãy chứng tỏ rằng $\sum_n (-1)^n b_n^{(p)} = \sum_n (-1)^n b_n$ với mỗi số nguyên tố $p$.
4. Mặt phẳng xạ ảnh và một điểm có cùng các số Betti trên $\mathbb{Q}$. Số nguyên tố nào phân biệt được chúng?
:::

::: exercise exr:shom-noether1925 {level=4 source=noether1925}
Noether [@noether1925] chỉ ra rằng các số Betti và các hệ số xoắn là các bất biến của một nhóm, và rằng các nhóm mang nhiều thông tin hơn các số. Sau đây là ba ví dụ về thông tin bổ sung này.

1. Hãy chứng tỏ rằng ánh xạ $z \mapsto z^2$ của $S^1$ cảm sinh phép nhân với $2$ trên $H_1(S^1) \cong \mathbb{Z}$. Các số Betti của hai đường tròn có thấy được ánh xạ này không?
2. Cho $i \colon S^1 \to T^2$ là phép nhúng đường tròn $a$ của @fig:shom-torus-delta, và $q \colon T^2 \to S^1$ là phép chiếu lên đường tròn $a$. Hãy tính $i_*$ và $q_*$ trên $H_1$.
3. Cho $f \colon K \to S^1$ là một ánh xạ. Hãy chứng tỏ rằng $f_*$ bằng $0$ trên phần xoắn của $H_1(K)$. Hãy chứng tỏ rằng có một ánh xạ $K \to S^1$ với $f_*$ toàn ánh, bằng cách dùng cấu trúc phân thớ đường tròn của chai Klein.
4. Hãy giải thích vì sao một phát biểu như $H_1(X) \cong \pi_1(X, x_0)^{\mathrm{ab}}$ không thể diễn đạt chỉ bằng các số Betti và các hệ số xoắn.
:::
