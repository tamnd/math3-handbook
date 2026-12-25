---
title: Định lý Skolem-Noether
source: content/A6-modules/13-central-simple-algebras/03-csa-skolem-noether.md
source_hash: "8c092e10"
translator: agent
reviewed_by: ""
---

Với một phần tử khả nghịch $u$ của một đại số $A$, ánh xạ $x \mapsto uxu^{-1}$ là một tự đẳng cấu của $A$, gọi là một tự đẳng cấu trong. Trong một đại số đơn tâm, mọi tự đẳng cấu đều là tự đẳng cấu trong. Mục này chứng minh điều đó và tìm các tự đẳng cấu của $M_n(k)$ và của $\mathbb{H}$.

## Định lý

::: theorem thm:csa-skolem-noether (Định lý Skolem-Noether) {lean="none: định lý Skolem-Noether không có trong Mathlib"}
Cho $A$ là đơn tâm trên $k$, cho $B$ là một đại số đơn trên $k$ có số chiều hữu hạn, và cho $f, g : B \to A$ là các đồng cấu đại số. Tồn tại một phần tử khả nghịch $u \in A$ thỏa $g(b) = u f(b) u^{-1}$ với mọi $b \in B$. Đặc biệt, mọi tự đẳng cấu của $A$ trên $k$ đều là tự đẳng cấu trong.
:::

Skolem chứng minh nó năm 1927 [@skolem1927], và Noether đưa ra lại nó năm 1933 [@noether1933], bằng ngôn ngữ môđun mà chứng minh dưới đây sử dụng. Ta gọi nó là **định lý Skolem-Noether**.

::: proof
Đặt $R = B \otimes A^{\mathrm{op}}$. Ánh xạ $b \otimes a \mapsto a \otimes b$ là một đẳng cấu $R \cong A^{\mathrm{op}} \otimes B$, nên $R$ là đơn theo @thm:csa-tensor. Nó có số chiều hữu hạn.

Cho $M_f$ là không gian $A$ với tác động $(b \otimes a) \cdot x = f(b)\, x\, a$. Đây là một $R$-môđun trái: các ánh xạ $x \mapsto f(b)x$ và $x \mapsto xa$ giao hoán với nhau, và @lem:csa-commuting cho một đồng cấu $R \to \operatorname{End}_k(A)$, như trong chứng minh của @prop:csa-opposite. Định nghĩa $M_g$ theo cùng cách với $g$. Cả hai môđun có số chiều $\dim_k A$. Lập luận về môđun sau @eq:csa-dim-mnd chỉ dùng việc $R$ là đơn và có số chiều hữu hạn: $R \cong M_m(D')$ theo Wedderburn, và mỗi $R$-môđun là một tổng trực tiếp của các bản sao của môđun đơn duy nhất của nó. Vậy có một đẳng cấu $\varphi : M_f \to M_g$ giữa các $R$-môđun.

Tác động của $1 \otimes a$ cho $\varphi(xa) = \varphi(x)a$, nên $\varphi(x) = \varphi(1)x = ux$ với $u = \varphi(1)$. Tác động của $b \otimes 1$ cho $\varphi(f(b)x) = g(b)\varphi(x)$, và với $x = 1$ điều này nói rằng $uf(b) = g(b)u$. Vì $\varphi$ là toàn ánh, $ux = 1$ với một $x \in A$ nào đó. Khi đó $x \mapsto ux$ là một song ánh trên $A$, và $u(xu) = u = u \cdot 1$ cho $xu = 1$. Vậy $u$ là phần tử khả nghịch và $g(b) = uf(b)u^{-1}$. Với một tự đẳng cấu $g$ của $A$, lấy $B = A$ và $f = \mathrm{id}$.
:::

Định lý sai khi bỏ các giả thiết. Trong các đại số giao hoán $k \times k$ (không đơn, không phải đại số tâm) và $\mathbb{C}$ trên $\mathbb{R}$ (đơn, không phải đại số tâm), mọi tự đẳng cấu trong là ánh xạ đồng nhất. Vậy phép hoán đổi $(x, y) \mapsto (y, x)$ và $z \mapsto \bar z$ không phải là tự đẳng cấu trong.

## Các tự đẳng cấu của một vành ma trận

Theo @thm:csa-skolem-noether, mọi tự đẳng cấu của $M_n(k)$ trên $k$ có dạng $X \mapsto UXU^{-1}$ với một $U \in \mathrm{GL}_n(k)$ nào đó. Hai ma trận $U$, $U'$ cho cùng một tự đẳng cấu khi và chỉ khi $U^{-1}U'$ giao hoán với mọi ma trận, tức là khi $U' = cU$ với $c \in k^\times$. Vậy
$$ \operatorname{Aut}_k M_n(k) \cong \mathrm{GL}_n(k)/k^\times . $$

::: example ex:csa-swap (Một phép hoán đổi trong $M_2(k)$)
Giả sử $1 + 1 \neq 0$ trong $k$, và đặt
$$ I' = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}, \qquad J' = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix} . $$
Khi đó $I'^2 = J'^2 = 1$ và $J'I' = -I'J'$. Như trong @ex:csa-one-b, $i \mapsto I'$, $j \mapsto J'$ cho $(1, 1)_k \cong M_2(k)$. Vậy @lem:csa-quaternion-maps áp dụng cho cặp $J', I'$ cho ta một tự đẳng cấu $\sigma$ của vành đơn $M_2(k)$ hoán đổi $I'$ và $J'$. Định lý nói rằng $\sigma$ là một phép liên hợp. Thật vậy $U = I' + J'$ thỏa $UI' = 1 + J'I' = J'U$ và $UJ' = I'U$, với
$$ U = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}, \qquad \det U = -2 \neq 0 . $$
:::

Khi $B$ là một trường, định lý nói rằng các phần tử $x, y \in A$ có cùng đa thức tối tiểu bất khả quy $m$ là liên hợp với nhau, vì $k[x] \cong k[t]/(m) \cong k[y]$. Chẳng hạn, $jij^{-1} = -i$ trong $(a, b)_k$ (khi $a$ không là một bình phương trong $k$; một phép tính trực tiếp cho điều này trong mọi trường hợp).

## Các tự đẳng cấu của các quaternion

Đặt $P = \{ v \in \mathbb{H} : \bar v = -v \} = \mathbb{R}i + \mathbb{R}j + \mathbb{R}ij$, không gian các quaternion thuần ảo, được đồng nhất với $\mathbb{R}^3$ qua cơ sở $i, j, ij$. Trên $P$, chuẩn là bình phương của độ dài, và bảng của @fig:csa-quaternion-table với $a = b = -1$ cho, với $v, v' \in P$,
$$ vv' = -\langle v, v' \rangle + v \times v' , $$ {#eq:csa-pure-product}
trong đó $\langle\,,\rangle$ là tích vô hướng và $\times$ là tích có hướng của $\mathbb{R}^3$. Đặt $S^3 = \{ u \in \mathbb{H} : N(u) = 1 \}$, một nhóm với phép nhân, trong đó $u^{-1} = \bar u$.

::: proposition prop:csa-rotations (Các tự đẳng cấu của các quaternion là các phép quay) {lean="none: chứng minh cần tác động của các quaternion đơn vị lên các quaternion thuần ảo và công thức góc quay, mà Lean chưa có"}
Với $u \in S^3$, ánh xạ $c_u(v) = uv\bar u$ đưa $P$ vào $P$ và là một phép quay. Cho $w \in P$ với $N(w) = 1$, và đặt $u = \cos(\theta/2) + \sin(\theta/2)\, w$. Khi đó $c_u$ là phép quay một góc $\theta$ quanh trục $w$. Ánh xạ $u \mapsto c_u$ là một đồng cấu toàn ánh $S^3 \to \mathrm{SO}(3)$ với hạt nhân $\{\pm 1\}$, và
$$ \operatorname{Aut}_{\mathbb{R}} \mathbb{H} \cong S^3/\{\pm 1\} \cong \mathrm{SO}(3) . $$
:::

::: proof
**Công thức.** Chọn $w' \in P$ với $N(w') = 1$ và $\langle w, w' \rangle = 0$. Theo @eq:csa-pure-product, $w^2 = -1$, $w'w = -ww'$, và $w, w', ww' = w \times w'$ là một cơ sở trực chuẩn định hướng dương của $P$. Viết $c = \cos(\theta/2)$ và $s = \sin(\theta/2)$. Khi đó $u$ giao hoán với $w$, nên $c_u(w) = wu\bar u = w$. Tiếp theo $w'\bar u = w'(c - sw) = (c + sw)w' = uw'$, nên
$$ c_u(w') = u^2 w' = (c^2 - s^2 + 2cs\, w)\, w' = \cos\theta\; w' + \sin\theta\; ww' . $$
Ánh xạ $c_u$ là một tự đẳng cấu của $\mathbb{H}$, nên $c_u(ww') = c_u(w)c_u(w') = \cos\theta\; ww' - \sin\theta\; w'$. Trong cơ sở $w, w', ww'$, ma trận của $c_u$ là phép quay một góc $\theta$ quanh $w$.

**Đồng cấu.** Mỗi $u \in S^3$ có dạng $u_0 + v$ với $v \in P$ và $u_0^2 + N(v) = 1$. Nếu $v = 0$, thì $u = \pm 1$ và $c_u = \mathrm{id}$. Nếu không, lấy $w = v/\sqrt{N(v)}$ và $\theta \in (0, 2\pi)$ với $\cos(\theta/2) = u_0$. Vậy mỗi $c_u$ là một phép quay, và $c_{uu'} = c_u c_{u'}$. Nếu $c_u$ là ánh xạ đồng nhất, thì $u$ giao hoán với $i$ và $j$, nên $u \in \mathbb{R}$ theo @prop:csa-quaternion-simple, và $u = \pm 1$.

**Toàn ánh.** Cho $R \in \mathrm{SO}(3)$. Khi đó $\det(R - I) = \det(R - RR^{\mathsf{T}}) = \det R \det(I - R^{\mathsf{T}}) = \det(I - R) = -\det(R - I)$, bước cuối là do $R$ có cỡ lẻ $3$. Vậy $R$ có một vectơ đơn vị $w$ với $Rw = w$. Nó đưa mặt phẳng $w^\perp$ vào chính nó với định thức $1$, nên nó quay $w^\perp$ một góc $\theta$ nào đó. Khi đó $R = c_u$ với $u = \cos(\theta/2) + \sin(\theta/2)w$.

**Các tự đẳng cấu.** Theo @thm:csa-skolem-noether, một tự đẳng cấu của $\mathbb{H}$ có dạng $x \mapsto uxu^{-1}$ với một phần tử khả nghịch $u$. Thay $u$ bởi $u/\sqrt{N(u)}$ không làm thay đổi nó, nên có thể lấy $u \in S^3$ và $u^{-1} = \bar u$. Một tự đẳng cấu cố định $1$, nên nó được xác định bởi tác động của nó trên $P$.
:::

::: example ex:csa-rotation (Một phép quay cấp ba)
Đặt $u = \frac{1}{2}(1 + i + j + ij)$. Khi đó $N(u) = 1$, $u_0 = \frac{1}{2} = \cos(\pi/3)$ và $\sqrt{N(v)} = \frac{\sqrt 3}{2}$. Vậy $c_u$ là phép quay một góc $2\pi/3$ quanh $w = \frac{1}{\sqrt 3}(i + j + ij)$. Nó đưa $i \mapsto j \mapsto ij \mapsto i$. Chẳng hạn $ui = \frac{1}{2}(-1 + i + j - ij) = ju$, nên $c_u(i) = uiu^{-1} = j$. @fig:csa-rotation cho thấy phép quay này.
:::

::: figure fig:csa-rotation {fig=a6-csa-rotation width=0.8}
Quaternion đơn vị $u = \frac{1}{2}(1 + i + j + ij)$ tác động lên các quaternion thuần ảo bởi $v \mapsto uv\bar u$. Nó là phép quay một góc $2\pi/3$ quanh trục $w = \frac{1}{\sqrt 3}(i + j + ij)$. Các cung cho thấy $i \mapsto j \mapsto ij \mapsto i$ trên đường tròn đi qua ba đầu mút.
:::

::: check chk:csa-skolem-noether
1. Tìm một phần tử khả nghịch $u$ trong $\mathbb{H}$ thỏa $uiu^{-1} = j$.
2. Ánh xạ chuyển vị $X \mapsto X^{\mathsf{T}}$ có là một tự đẳng cấu của $M_2(k)$ không?
3. Phép quay $c_u$ ứng với $u = j$ là phép quay nào?
:::
