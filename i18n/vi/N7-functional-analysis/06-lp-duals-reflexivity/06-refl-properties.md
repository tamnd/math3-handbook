---
title: Không gian con, không gian thương và đối ngẫu
source: content/N7-functional-analysis/06-lp-duals-reflexivity/06-refl-properties.md
source_hash: "528b0d6e"
translator: agent
reviewed_by: ""
---

Các không gian phản xạ mới đến từ các không gian cũ. Mục này chỉ ra rằng tính phản xạ truyền sang các không gian con đóng, các không gian đẳng cấu, các đối ngẫu và các không gian thương. Theo chiều ngược lại, một không gian chứa một bản sao của $c_0$ hoặc của $\ell^1$ thì không phản xạ.

::: theorem thm:refl-subspace (Không gian con đóng)
Cho $X$ là một không gian phản xạ, và cho $M$ là một không gian con đóng của $X$. Khi đó $M$ phản xạ.
:::

::: lean thm:refl-subspace
:::

@exr:refl-subspace chứng minh định lý này bằng @thm:hahn-norming.

## Các không gian đẳng cấu

::: proposition prop:refl-isomorphic (Các không gian đẳng cấu)
Cho $X$ là một không gian phản xạ, và cho $T \colon X \to Y$ là một đẳng cấu không gian định chuẩn (@def:bsp-isomorphism). Khi đó $Y$ phản xạ.
:::

::: proof
Gọi $J_X$ và $J_Y$ là các phép nhúng chính tắc, và cho $\Psi \in Y^{**}$. Với $f \in X^*$, phiếm hàm $f \circ T^{-1}$ bị chặn trên $Y$. Vậy $\Phi(f) = \Psi(f \circ T^{-1})$ xác định một $\Phi \in X^{**}$, và $\Phi = J_X x$ với một $x \in X$ nào đó. Với $g \in Y^*$, ta có
$$ \Psi(g) = \Psi \big( (g \circ T) \circ T^{-1} \big) = \Phi(g \circ T) = g(T x) . $$
Vậy $\Psi = J_Y (T x)$.
:::

::: lean prop:refl-isomorphic
:::

Vậy tính phản xạ không phụ thuộc vào việc chọn một chuẩn tương đương. Các không gian $c_0$ và $\ell^1$ không đẳng cấu với bất kỳ không gian phản xạ nào, và không có chuẩn tương đương nào làm chúng phản xạ. @exr:refl-strict-not-enough cho $c_0$ một chuẩn tương đương lồi ngặt. Không gian vẫn không phản xạ, nên định lý Milman-Pettis cần tính lồi đều.

Cùng với @thm:refl-subspace, một không gian Banach có một không gian con đóng đẳng cấu với $c_0$ hoặc với $\ell^1$ thì không phản xạ. Chẳng hạn, gọi $v_k$ là hàm liên tục trên $[0, 1]$ bằng $1$ tại trung điểm của $[\frac1{k+1}, \frac1k]$, bằng $0$ ngoài khoảng này, và tuyến tính trên hai nửa của nó. Ánh xạ $x \mapsto \sum_k x_k v_k$ bảo toàn chuẩn từ $c_0$ vào $C[0, 1]$, vì giá của các $v_k$ chỉ gặp nhau tại các đầu mút, nơi mỗi $v_k$ bằng $0$. Vậy $C[0, 1]$ chứa một bản sao đẳng cự của $c_0$, và điều này chứng minh lại rằng $C[0, 1]$ không phản xạ.

## Hàm có đạo hàm thuộc $L^p$

Hai kết quả trên cho các không gian phản xạ không phải là không gian $L^p$. Trong ví dụ tiếp theo, @eq:refl-sobolev-iso kiểm soát đồng thời chuẩn của một hàm và chuẩn của đạo hàm của nó.

::: example ex:refl-sobolev (Hàm có đạo hàm thuộc $L^p$)
Cho $1 \le p < \infty$, và gọi $W^{1,p}$ là không gian các hàm liên tục tuyệt đối $f$ trên $[0, 1]$ với $f' \in L^p[0, 1]$, cùng chuẩn $\lVert f \rVert_p + \lVert f' \rVert_p$. Ta chỉ ra rằng $W^{1,p}$ phản xạ với $1 < p < \infty$, và không phản xạ với $p = 1$.

Gọi $T f$ là hàm trên $[0, 2]$ bằng $f$ trên $[0, 1]$ và bằng $f'(t - 1)$ trên $(1, 2]$. Khi đó $\lVert T f \rVert_p^p = \lVert f \rVert_p^p + \lVert f' \rVert_p^p$. Vì $a + b \le 2^{1 - 1/p} (a^p + b^p)^{1/p}$ với $a, b \ge 0$,
$$ 2^{1/p - 1} \big( \lVert f \rVert_p + \lVert f' \rVert_p \big) \le \lVert T f \rVert_p \le \lVert f \rVert_p + \lVert f' \rVert_p . $$ {#eq:refl-sobolev-iso}
Vậy $T$ là một đẳng cấu từ $W^{1,p}$ lên ảnh của nó trong $L^p[0, 2]$.

Ảnh này đóng. Cho $T f_n \to h$ trong $L^p[0, 2]$, và đặt $g(t) = h(t + 1)$ với $t \in [0, 1]$. Khi đó $f_n \to h$ và $f_n' \to g$ trong $L^p[0, 1]$, và do đó trong $L^1[0, 1]$, theo bất đẳng thức Hölder. Theo @thm:ldiff-ftc, $f_n(x) = f_n(0) + \int_0^x f_n'$. Lấy tích phân theo $x \in [0, 1]$, ta thấy các số $f_n(0)$ hội tụ tới một $c$ nào đó. Vậy $f_n$ hội tụ đều tới $f(x) = c + \int_0^x g$, một hàm liên tục tuyệt đối với $f' = g$. Do đó $h = T f$ hầu khắp nơi.

Với $1 < p < \infty$, không gian $L^p[0, 2]$ phản xạ (@prop:refl-ellp). Theo @thm:refl-subspace, ảnh của $T$ phản xạ, và theo @prop:refl-isomorphic, $W^{1,p}$ cũng vậy.

Với $p = 1$, đặt $(V g)(x) = \int_0^x g$. Khi đó $V$ ánh xạ $L^1[0, 1]$ vào $W^{1,1}$, với $(V g)' = g$ và $\lVert V g \rVert_1 \le \lVert g \rVert_1$. Vậy $\lVert g \rVert_1 \le \lVert V g \rVert \le 2 \lVert g \rVert_1$, và ảnh của $V$ đầy đủ, nên đóng. Nếu $W^{1,1}$ phản xạ thì ảnh này phản xạ, và khi đó $L^1[0, 1]$ cũng phản xạ, trái với @thm:refl-not-reflexive.
:::

## Đối ngẫu

::: theorem thm:refl-dual-reflexive (Một không gian và đối ngẫu của nó)
Cho $X$ là một không gian Banach. Khi đó $X$ phản xạ khi và chỉ khi $X^*$ phản xạ.
:::

::: proof
Cho $X$ phản xạ, và cho $\xi \in X^{***}$. Khi đó $f = \xi \circ J$ là một phiếm hàm bị chặn trên $X$. Mỗi $\Phi \in X^{**}$ bằng $J x$ với một $x$ nào đó, nên
$$ \xi(\Phi) = \xi(J x) = f(x) = (J x)(f) = \Phi(f) . $$
Do đó $\xi$ là ảnh của $f$ qua phép nhúng chính tắc của $X^*$, và $X^*$ phản xạ.

Ngược lại, cho $X^*$ phản xạ, và giả sử $J(X) \ne X^{**}$. Không gian con $J(X)$ đóng, vì $X$ đầy đủ. Theo @prop:hahn-distance, có một $\xi \in X^{***}$ với $\xi = 0$ trên $J(X)$ và $\xi \ne 0$. Vì $X^*$ phản xạ, $\xi(\Phi) = \Phi(f)$ với một $f \in X^*$ nào đó và mọi $\Phi \in X^{**}$. Với mỗi $x \in X$, $0 = \xi(J x) = f(x)$. Vậy $f = 0$ và $\xi = 0$, mâu thuẫn.
:::

::: lean thm:refl-dual-reflexive
:::

Đối ngẫu của $\ell^1$ là $\ell^\infty$, và $\ell^1$ không phản xạ. Theo định lý trên và @prop:refl-isomorphic, $\ell^\infty$ không phản xạ. Tương tự, $L^\infty[0, 1]$, vốn đẳng cự với $L^1[0, 1]^*$ theo @thm:refl-l1-dual, không phản xạ. Điều này hoàn tất danh sách các không gian trong phần mở đầu. Với $\ell^\infty$ còn có một chứng minh thứ hai: nó chứa $c_0$ như một không gian con đóng.

## Không gian thương

::: corollary cor:refl-quotient (Không gian thương)
Cho $X$ là một không gian phản xạ, và cho $M$ là một không gian con đóng. Khi đó $X/M$ phản xạ.
:::

::: proof
Gọi $\pi \colon X \to X/M$ là ánh xạ thương. Với $g \in (X/M)^*$, phiếm hàm $g \circ \pi$ nằm trong linh hóa tử $M^0$, và $\lVert g \circ \pi \rVert \le \lVert g \rVert$, vì $\lVert \pi x \rVert \le \lVert x \rVert$. Nếu $\lVert \pi x \rVert < 1$, thì $\lVert x - m \rVert < 1$ với một $m \in M$ nào đó, và $|g(\pi x)| = |(g \circ \pi)(x - m)| \le \lVert g \circ \pi \rVert$. Vậy $\lVert g \rVert = \lVert g \circ \pi \rVert$. Mỗi $f \in M^0$ bằng $g \circ \pi$ với $g(\pi x) = f(x)$, và $g$ bị chặn theo cùng ước lượng đó. Vậy $g \mapsto g \circ \pi$ là một đẳng cấu đẳng cự từ $(X/M)^*$ lên $M^0$.

Linh hóa tử $M^0$ là một không gian con đóng của $X^*$. Đối ngẫu $X^*$ phản xạ theo @thm:refl-dual-reflexive, nên $M^0$ phản xạ theo @thm:refl-subspace. Theo @prop:refl-isomorphic, $(X/M)^*$ phản xạ. Không gian $X/M$ đầy đủ (@thm:bsp-quotient-banach), nên $X/M$ phản xạ theo @thm:refl-dual-reflexive.
:::

::: lean cor:refl-quotient
:::

::: check chk:refl-properties
1. Không gian $c$ các dãy hội tụ có phản xạ không? Hãy dùng một không gian con đóng.
2. Cho $X = \ell^2 \times \ell^1$ với chuẩn $\lVert x \rVert_2 + \lVert y \rVert_1$. $X$ có phản xạ không?
3. Cho $X$ phản xạ, và cho $T \colon X \to Y$ là một ánh xạ tuyến tính bị chặn lên một không gian Banach $Y$. Chứng minh rằng $Y$ phản xạ. Hãy dùng định lý toán tử ngược bị chặn (@thm:omap-bounded-inverse).
:::
