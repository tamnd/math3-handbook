---
title: Bài tập
source: content/A2-advanced-linear-algebra/03-duality/exercises.md
source_hash: "a5f87875"
translator: agent
reviewed_by: ""
---

::: exercise exr:dual-basis-r2 {level=1}
Tìm cơ sở đối ngẫu của cơ sở $b_1 = (1, 2)$, $b_2 = (3, 4)$ của $\mathbb{R}^2$. Kiểm tra bốn giá trị $\varphi_i(b_j)$, và dùng cơ sở đối ngẫu để tìm tọa độ của $(5, 6)$.
:::

::: exercise exr:dual-basis-r3 {level=1}
Tìm cơ sở đối ngẫu của cơ sở $(1, 0, 0)$, $(1, 1, 0)$, $(1, 1, 1)$ của $\mathbb{R}^3$. Sau đó viết phiếm hàm $\varphi(x, y, z) = x + y + z$ trong cơ sở đối ngẫu này.
:::

::: exercise exr:dual-annihilator-compute {level=1}
1. Tìm một cơ sở của linh hóa tử của đường thẳng sinh bởi $(1, 2, 3)$ trong $\mathbb{R}^3$.
2. Tìm một cơ sở của linh hóa tử của mặt phẳng $x + y + z = 0$ trong $\mathbb{R}^3$.
3. Kiểm tra @eq:dual-annihilator-dimension trong cả hai trường hợp.
:::

::: exercise exr:dual-functionals-polys {level=1}
Ánh xạ nào sau đây từ $\mathcal{P}_2$ vào $\mathbb{R}$ là phiếm hàm tuyến tính? Với mỗi ánh xạ là phiếm hàm, hãy viết hàng của nó trong cơ sở $1, x, x^2$.

1. $p \mapsto p(2)$.
2. $p \mapsto p(0)^2$.
3. $p \mapsto p'(1)$.
4. $p \mapsto \int_0^1 x \, p(x) \, dx$.
5. $p \mapsto \deg p$, với $p \neq 0$, và $0 \mapsto 0$.
:::

::: exercise exr:dual-derivative {level=2}
Cho $D$ là phép lấy đạo hàm trên $\mathcal{P}_3$, và cho $\varphi_0, \dots, \varphi_3$ là cơ sở đối ngẫu của $1, x, x^2, x^3$, sao cho $\varphi_k$ đọc ra hệ số của $x^k$.

1. Viết $D'(\operatorname{ev}_1)$ trong cơ sở $\varphi_0, \dots, \varphi_3$.
2. Tìm ma trận của $D'$ trong cơ sở $\varphi_0, \dots, \varphi_3$, và kiểm tra rằng nó là chuyển vị của ma trận của $D$.
3. Tìm $\ker D'$ và hạng của $D'$, và kiểm tra @eq:dual-kernel.
:::

::: exercise exr:dual-lagrange-nodes {level=2}
Lấy các nút $-1, 0, 1$ trong $\mathbb{R}$.

1. Viết ra cơ sở Lagrange $l_{-1}, l_0, l_1$ của $\mathcal{P}_2$ ứng với các nút này.
2. Tìm đa thức bậc không quá 2 nhận các giá trị 2, 1, 4 tại các nút.
3. Viết phiếm hàm $p \mapsto p'(0)$ trên $\mathcal{P}_2$ thành tổ hợp của $\operatorname{ev}_{-1}$, $\operatorname{ev}_0$ và $\operatorname{ev}_1$.
:::

::: exercise exr:dual-onto-injective {level=2}
Cho $T \colon V \to W$ là tuyến tính, với $V$ và $W$ hữu hạn chiều. Chứng minh rằng $T'$ là toàn ánh đúng khi $T$ là đơn ánh. Dùng @thm:dual-map-rank.
:::

::: exercise exr:dual-rules {level=2}
Cho $V$ và $W$ là các không gian vectơ.

1. Chứng minh rằng $(S + T)' = S' + T'$ và $(cT)' = c T'$ với các ánh xạ tuyến tính $S, T \colon V \to W$ và các vô hướng $c$.
2. Suy ra rằng $T \mapsto T'$ là một ánh xạ tuyến tính từ $\operatorname{Hom}(V, W)$ vào $\operatorname{Hom}(W^{*}, V^{*})$.
3. Chứng minh rằng ánh xạ này là đơn ánh, và nó là một đẳng cấu khi $V$ và $W$ hữu hạn chiều.
:::

::: exercise exr:dual-quadrature-compute {level=2 compute=true}
Dùng `examples/A2/dual` hoặc chương trình của riêng bạn, bằng số học hữu tỉ chính xác, với các nút $0, 1, 2, 3$ trên khoảng $[0, 3]$.

1. Tìm các trọng số của công thức $\int_0^3 p = \sum_i w_i p(i)$ chính xác trên $\mathcal{P}_3$.
2. Kiểm tra rằng công thức chính xác trên $x^3$, và tính sai số trên $x^4$.
:::

::: exercise exr:dual-lean {level=2 lean=true}
Trong Lean với Mathlib, `Module.Dual K V` là không gian đối ngẫu, và `b.dualBasis` là cơ sở đối ngẫu của một cơ sở `b`. Ánh xạ đối ngẫu của một ánh xạ tuyến tính `f` là `f.dualMap`, và linh hóa tử của một không gian con `U` là `U.dualAnnihilator`. Phát biểu và chứng minh các điều sau, với một trường `K` và các không gian `V`, `W` trên nó.

1. Với một cơ sở `b` được đánh chỉ số bởi một kiểu hữu hạn, `b.dualBasis i (b j)` bằng `1` khi `j = i` và bằng `0` trong các trường hợp khác.
2. `f.dualMap ψ v = ψ (f v)`.
3. Nếu `V` hữu hạn chiều thì `finrank K U + finrank K U.dualAnnihilator = finrank K V`.
:::

::: lean exr:dual-lean
:::

::: exercise exr:dual-annihilator-basis-proof {level=3}
Cho $V$ có số chiều $n$. Mở rộng một cơ sở $b_1, \dots, b_k$ của một không gian con $W$ thành một cơ sở $b_1, \dots, b_n$ của $V$, với cơ sở đối ngẫu $\varphi_1, \dots, \varphi_n$. Chứng minh rằng $\varphi_{k+1}, \dots, \varphi_n$ là một cơ sở của $W^0$. Điều này cho một chứng minh thứ hai của @eq:dual-annihilator-dimension.
:::

::: exercise exr:dual-trace-form {level=3}
Chứng minh rằng mỗi phiếm hàm trên không gian $F^{n \times n}$ các ma trận cỡ $n \times n$ có dạng $X \mapsto \operatorname{tr}(AX)$ với đúng một ma trận $A$. Dùng điều này để cho một chứng minh thứ hai của @prop:dual-trace-unique.
:::

::: exercise exr:dual-gauss-two-point {level=3}
Tìm một công thức $\int_{-1}^{1} p = w_0 \, p(-s) + w_1 \, p(s)$ với $0 < s \le 1$.

1. Chứng minh rằng với mỗi $s$, công thức chính xác trên $\mathcal{P}_1$ đúng khi $w_0 = w_1 = 1$.
2. Chứng minh rằng khi đó nó chính xác trên $\mathcal{P}_3$ đúng khi $s = 1/\sqrt{3}$.
3. Chứng minh rằng không có công thức hai nút nào chính xác trên $\mathcal{P}_4$. Dùng đa thức $(x - t_0)^2 (x - t_1)^2$.
:::

::: exercise exr:dual-intersection-annihilator {level=3}
Cho $W_1$ và $W_2$ là các không gian con của một không gian $V$ hữu hạn chiều. Chứng minh công thức thứ hai của @prop:dual-annihilator-match, $(W_1 \cap W_2)^0 = W_1^0 + W_2^0$. Chứng minh bao hàm $\supseteq$ trước, rồi so sánh số chiều.
:::

::: exercise exr:dual-span-criterion {level=3}
Cho $\varphi, \varphi_1, \dots, \varphi_m$ là các phiếm hàm trên một không gian vectơ $V$ có số chiều bất kỳ. Chứng minh rằng $\varphi$ là tổ hợp của $\varphi_1, \dots, \varphi_m$ đúng khi $\varphi$ bằng không trên $\ker \varphi_1 \cap \dots \cap \ker \varphi_m$. Dùng ánh xạ $\Phi \colon V \to F^m$, $\Phi(v) = (\varphi_1(v), \dots, \varphi_m(v))$.
:::

::: exercise exr:dual-erdos-kaplansky {level=4 source=roman2008}
Cho $V$ là một không gian vectơ vô hạn chiều với một cơ sở $B$.

1. Chứng minh rằng phép thu hẹp lên $B$ là một đẳng cấu từ $V^{*}$ lên không gian $F^B$ gồm mọi hàm từ $B$ vào $F$.
2. Chứng minh rằng $|V| = \max(|F|, \dim V)$ với mọi không gian vectơ vô hạn chiều $V$.
3. Cho $B$ đếm được. Với mỗi $a$ trong $F$, cho $u_a$ là dãy $(1, a, a^2, \dots)$ trong $F^B$. Chứng minh rằng các $u_a$ độc lập, và suy ra $\dim V^{*} = |F|^{\aleph_0}$. Nói riêng, $\dim V^{*} > \dim V$.
:::

::: exercise exr:dual-trace-form-field {level=4 source=lang2002}
Cho $K = \mathbb{Q}(\sqrt 2)$, một không gian vectơ số chiều 2 trên $\mathbb{Q}$ với cơ sở $1, \sqrt 2$. Với $c$ trong $K$, cho $\operatorname{Tr}(c)$ là vết của ánh xạ $\mathbb{Q}$-tuyến tính $x \mapsto cx$ trên $K$.

1. Chứng minh rằng $\operatorname{Tr}(a + b\sqrt 2) = 2a$.
2. Chứng minh rằng mỗi phiếm hàm $\mathbb{Q}$-tuyến tính trên $K$ có dạng $x \mapsto \operatorname{Tr}(cx)$ với đúng một $c$ trong $K$. Tìm $c$ cho phiếm hàm $a + b\sqrt 2 \mapsto b$.
3. Cho $F = \mathbb{F}_2(t)$ và $K = F(s)$ với $s^2 = t$. Chứng minh rằng ở đây $\operatorname{Tr}$ bằng không trên toàn bộ $K$, nên khẳng định của phần 2 không còn đúng.
:::
