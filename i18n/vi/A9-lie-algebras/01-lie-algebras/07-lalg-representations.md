---
title: "Biểu diễn và môđun"
source: content/A9-lie-algebras/01-lie-algebras/07-lalg-representations.md
source_hash: "aa76d78a"
translator: agent
reviewed_by: ""
---

## Biểu diễn

::: definition def:lalg-representation (Biểu diễn)
Một **biểu diễn của đại số Lie** $L$ trên một không gian vectơ $V$ là một đồng cấu đại số Lie $\rho : L \to \mathfrak{gl}(V)$.
:::

::: lean def:lalg-representation
:::

Vậy $\rho([x, y]) = \rho(x)\rho(y) - \rho(y)\rho(x)$ với mọi $x, y \in L$. Phép nhúng của $\mathfrak{sl}_n$, $\mathfrak{so}_n$ hoặc $\mathfrak{sp}_{2n}$ vào $\mathfrak{gl}_n$ hoặc $\mathfrak{gl}_{2n}$ là một biểu diễn, biểu diễn tự nhiên. Ánh xạ đồng nhất của $\mathfrak{gl}(V)$, trên $V$, cũng vậy. Ánh xạ không là biểu diễn tầm thường.

::: proposition prop:lalg-adjoint (Biểu diễn phụ hợp)
Với mọi đại số Lie $L$, ánh xạ $\operatorname{ad} : L \to \mathfrak{gl}(L)$, $x \mapsto \operatorname{ad} x$, là một biểu diễn, gọi là **biểu diễn phụ hợp**. Hạt nhân của nó là tâm $Z(L)$.
:::

::: proof
Ánh xạ này tuyến tính. Dạng @eq:lalg-jacobi-leibniz của đồng nhất thức Jacobi cho $[x, [y, z]] = [[x, y], z] + [y, [x, z]]$, và chuyển vế ta được
$$ (\operatorname{ad}[x, y])(z) = [x, [y, z]] - [y, [x, z]] = (\operatorname{ad} x \operatorname{ad} y - \operatorname{ad} y \operatorname{ad} x)(z) . $$
Vậy $\operatorname{ad}[x, y] = [\operatorname{ad} x, \operatorname{ad} y]$, và hạt nhân là $Z(L)$ theo định nghĩa.
:::

::: lean prop:lalg-adjoint
:::

::: example ex:lalg-adjoint-sl2 (Biểu diễn phụ hợp của $\mathfrak{sl}_2$)
Trong cơ sở $e, h, f$, theo @eq:lalg-sl2-table, $\operatorname{ad} e$ đưa $e, h, f$ đến $0, -2e, h$, và $\operatorname{ad} f$ đưa chúng đến $-h, 2f, 0$. Vậy
$$ \operatorname{ad} e = \begin{bmatrix} 0 & -2 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}, \qquad \operatorname{ad} h = \begin{bmatrix} 2 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & -2 \end{bmatrix}, \qquad \operatorname{ad} f = \begin{bmatrix} 0 & 0 & 0 \\ -1 & 0 & 0 \\ 0 & 2 & 0 \end{bmatrix} . $$ {#eq:lalg-ad-sl2}
Khi đó $\operatorname{ad} e \operatorname{ad} f - \operatorname{ad} f \operatorname{ad} e = \operatorname{diag}(2, 2, 0) - \operatorname{diag}(0, 2, 2) = \operatorname{ad} h$, như @prop:lalg-adjoint hứa hẹn cho $[e, f] = h$ (@fig:lalg-adjoint).
:::

::: figure fig:lalg-adjoint {fig=a9-lalg-adjoint width=0.95}
Các ma trận @eq:lalg-ad-sl2 phía trên tác động của chúng lên đường thẳng gồm $f$, $h$, $e$. Ở đây $\operatorname{ad} e$ đi một bước sang phải, $\operatorname{ad} f$ đi một bước sang trái, và $\operatorname{ad} h$ nhân với $-2$, $0$, $2$.
:::

Khi $Z(L) = 0$, biểu diễn phụ hợp là đơn ánh, nên $L$ là một đại số Lie các ma trận. Định lý Ado, phát biểu trong Chương 5, nói rằng điều này đúng với mọi đại số Lie hữu hạn chiều.

## Môđun

::: definition def:lalg-module (Môđun Lie)
Một **môđun Lie** trên một đại số Lie $L$ là một không gian vectơ $V$ với một ánh xạ song tuyến tính $L \times V \to V$, $(x, v) \mapsto x \cdot v$, sao cho $[x, y] \cdot v = x \cdot (y \cdot v) - y \cdot (x \cdot v)$ với mọi $x, y \in L$ và $v \in V$.
:::

::: lean def:lalg-module
:::

Ta cũng nói $L$-môđun, và ta viết $xv$ thay cho $x \cdot v$. Một biểu diễn $\rho$ trên $V$ và một môđun trên $V$ là cùng một thứ, với $xv = \rho(x)v$. Một môđun con của $V$ là một không gian con $W$ với $xW \subseteq W$ với mọi $x \in L$. Một đồng cấu môđun là một ánh xạ tuyến tính $\varphi : V \to W$ với $\varphi(xv) = x\varphi(v)$.

::: definition def:lalg-irreducible (Môđun Lie bất khả quy)
Một **môđun Lie bất khả quy** trên $L$ là một môđun Lie khác không $V$ mà các môđun con duy nhất là $0$ và $V$.
:::

::: lean def:lalg-irreducible
:::

Các môđun con của môđun phụ hợp là các không gian con $I$ với $[L, I] \subseteq I$, tức là các iđêan. Vậy môđun phụ hợp của một đại số Lie đơn, chẳng hạn $\mathfrak{sl}_2$ theo @thm:lalg-sl2-simple, là bất khả quy. Môđun tự nhiên $k^2$ của $\mathfrak{sl}_2$ bất khả quy trên mọi trường. Với $v = (a, b) \ne 0$ trong một môđun con $W$, $ev = (b, 0)$ và $fv = (0, a)$ nằm trong $W$, nên $W$ chứa $\mathbf{e}_1$ hoặc $\mathbf{e}_2$. Vì $f\mathbf{e}_1 = \mathbf{e}_2$ và $e\mathbf{e}_2 = \mathbf{e}_1$, $W = k^2$. Chương 2 tìm mọi môđun bất khả quy hữu hạn chiều của $\mathfrak{sl}_2$ trên $\mathbb{C}$, mỗi số chiều có một môđun.

## Môđun mới từ môđun cũ

::: proposition prop:lalg-new-modules (Các phép dựng môđun)
Cho $V$ và $W$ là các môđun trên một đại số Lie $L$. Mỗi không gian sau đây là một môđun trên $L$.

1. Một môđun con $U$ của $V$, và không gian thương $V/U$ với $x(v + U) = xv + U$.
2. Tổng trực tiếp $V \oplus W$ với $x(v, w) = (xv, xw)$.
3. Không gian đối ngẫu $V^*$ với $(x\varphi)(v) = -\varphi(xv)$.
4. Tích tensor $V \otimes W$ với $x(v \otimes w) = xv \otimes w + v \otimes xw$.
:::

::: proof
Trong phần 1, tác động trên $V/U$ xác định tốt vì $xU \subseteq U$. Quy tắc môđun đúng trong phần 1 và phần 2 vì nó đúng trong $V$ và trong $W$.

Với phần 3, tác động là song tuyến tính. Với $x, y \in L$ và $v \in V$, $(x(y\varphi))(v) = -(y\varphi)(xv) = \varphi(yxv)$. Vậy
$$ (x(y\varphi) - y(x\varphi))(v) = \varphi(yxv - xyv) = -\varphi([x, y]v) = ([x, y]\varphi)(v) . $$

Với phần 4, ánh xạ $(v, w) \mapsto xv \otimes w + v \otimes xw$ là song tuyến tính, nên @thm:tp-universal cho tác động của $x$ trên $V \otimes W$. Áp dụng $x$ sau $y$:
$$ x(y(v \otimes w)) = xyv \otimes w + yv \otimes xw + xv \otimes yw + v \otimes xyw . $$
Trong $x(y(v \otimes w)) - y(x(v \otimes w))$ hai số hạng giữa triệt tiêu, và phần còn lại là $[x, y]v \otimes w + v \otimes [x, y]w = [x, y](v \otimes w)$. Các tensor thuần sinh ra $V \otimes W$, nên quy tắc đúng trên toàn bộ không gian ấy.
:::

::: lean prop:lalg-new-modules
:::

Với $V = k^n$, trong cơ sở đối ngẫu, $x$ tác động lên $(k^n)^*$ bằng ma trận $-x^{\mathsf T}$ (@exr:lalg-dual-module).

Chương 10 dựng một đại số kết hợp $U(L)$ mà các môđun trái của nó, theo nghĩa của @def:lmod-left-module, là các môđun Lie trên $L$.

::: check chk:lalg-representations
1. Viết ra ma trận của $\operatorname{ad} x$ và $\operatorname{ad} y$ cho đại số với $[x, y] = y$, trong cơ sở $x, y$.
2. Môđun tầm thường có số chiều $2$ có bất khả quy không?
3. Cho $L$ tác động lên $V \otimes W$ bằng $x(v \otimes w) = xv \otimes xw$. Phần nào của quy tắc môđun sai?
:::
