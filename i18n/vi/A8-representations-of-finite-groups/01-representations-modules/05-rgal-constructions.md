---
title: "Các phép dựng"
source: content/A8-representations-of-finite-groups/01-representations-modules/05-rgal-constructions.md
source_hash: "4b2fb74c"
translator: agent
reviewed_by: ""
---

Các phép dựng của đại số tuyến tính tạo ra biểu diễn mới từ các biểu diễn đã có. Cho $(V, \rho)$ và $(W, \sigma)$ là các biểu diễn của $G$ trên $k$. Tổng trực tiếp $V \oplus W$ của @sec:rgal-modules là phép dựng đầu tiên.

## Biểu diễn đối ngẫu

::: definition def:rgal-dual (Biểu diễn đối ngẫu)
**Biểu diễn đối ngẫu** của $V$ là không gian đối ngẫu $V^{*} = \operatorname{Hom}(V, k)$ với $(\rho^{*}(g)\alpha)(v) = \alpha(\rho(g^{-1})v)$.
:::

::: lean def:rgal-dual
:::

Phần tử nghịch đảo cần có để giữ đúng thứ tự của tích: $\rho^{*}(g)\rho^{*}(h)\alpha$ biến $v$ thành $\alpha(\rho(h^{-1})\rho(g^{-1})v) = \alpha(\rho((gh)^{-1})v)$, nên $\rho^{*}(g)\rho^{*}(h) = \rho^{*}(gh)$. Là một không gian vectơ, $V^{*}$ chính là môđun đối ngẫu của A6, @def:hadj-dual-module, trên trường $k$. Trong cơ sở đối ngẫu $e_1^{*}, \dots, e_n^{*}$, ma trận của $\rho^{*}(g)$ là $\rho(g^{-1})^{\mathsf{T}}$. Thật vậy, $(\rho^{*}(g)e_j^{*})(e_i) = e_j^{*}(\rho(g^{-1})e_i)$ là phần tử ở vị trí $(j, i)$ của $\rho(g^{-1})$.

Biểu diễn $g \mapsto \omega$ của $C_3$ có đối ngẫu là $g \mapsto \omega^{-1} = \omega^2$, và đối ngẫu này không tương đương với nó (@fig:rgal-dual). Mặt phẳng thực của phép quay một góc $120^\circ$ bằng đối ngẫu của nó, vì một ma trận quay $R$ có $(R^{-1})^{\mathsf{T}} = R$.

::: figure fig:rgal-dual {fig=a8-rgal-dual width=0.95}
Một biểu diễn của $C_3$ và đối ngẫu của nó. Bên trái, phần tử sinh tác động trên $\mathbb{C}$ bằng $\omega$, và các mũi tên chạy ngược chiều kim đồng hồ qua $1, \omega, \omega^2$. Bên phải, nó tác động bằng $\omega^2 = \omega^{-1}$, và các mũi tên chạy theo chiều kim đồng hồ.
:::

## Tích tensor

::: definition def:rgal-tensor (Tích tensor của các biểu diễn)
**Tích tensor của các biểu diễn** $V$ và $W$ là $V \otimes W$ với $g(v \otimes w) = \rho(g)v \otimes \sigma(g)w$. Trong các cơ sở, ma trận của $g$ là tích Kronecker $\rho(g) \otimes \sigma(g)$ (A2, @def:tp-kronecker).
:::

::: lean def:rgal-tensor
:::

Đây là một biểu diễn, vì $(A \otimes B)(C \otimes D) = AC \otimes BD$. Bậc của nó là $\dim V \cdot \dim W$, và vết của nó tại $g$ là $\operatorname{tr}\rho(g) \cdot \operatorname{tr}\sigma(g)$, vì các khối trên đường chéo của $A \otimes B$ là $a_{ii}B$. Chẳng hạn, tích tensor của biểu diễn dấu của $S_3$ với mặt phẳng của tam giác có các ma trận $\operatorname{sgn}(g)\rho(g)$.

## Ánh xạ tuyến tính

**Biểu diễn trên không gian Hom** $\operatorname{Hom}(V, W)$ là $(gf)(v) = \sigma(g)f(\rho(g^{-1})v)$, tức là $gf = \sigma(g) f \rho(g)^{-1}$. Đây là một biểu diễn nhờ cùng phép tính như với biểu diễn đối ngẫu, vốn là trường hợp $W = k$ với tác động tầm thường.

::: proposition prop:rgal-dual-tensor-hom (Hom là một tích tensor)
Ánh xạ $\Phi: V^{*} \otimes W \to \operatorname{Hom}(V, W)$ với $\Phi(\alpha \otimes w)(v) = \alpha(v)w$ là một phép tương đương của các biểu diễn.
:::

::: proof
Theo A2, @thm:tp-hom, $\Phi$ là một đẳng cấu tuyến tính. Còn phải chỉ ra rằng nó là một ánh xạ đan xen, và chỉ cần kiểm tra điều này trên các tensor $\alpha \otimes w$, vì chúng sinh ra $V^{*} \otimes W$. Với $v \in V$,
$$ \Phi\bigl(g(\alpha \otimes w)\bigr)(v) = \alpha(\rho(g^{-1})v)\,\sigma(g)w = \sigma(g)\bigl(\Phi(\alpha \otimes w)(\rho(g^{-1})v)\bigr) = \bigl(g\Phi(\alpha \otimes w)\bigr)(v). $$
:::

::: lean prop:rgal-dual-tensor-hom
:::

## Hai bình phương

Trên $V \otimes V$, phép đổi chỗ $\tau(u \otimes v) = v \otimes u$ giao hoán với mọi $\rho(g) \otimes \rho(g)$. Vì vậy $\mathrm{Sym} = \ker(\tau - 1)$ và $\mathrm{Alt} = \ker(\tau + 1)$ là các biểu diễn con, theo @prop:rgal-kernel-image, và nếu $1 + 1 \ne 0$ trong $k$ thì $V \otimes V = \mathrm{Sym} \oplus \mathrm{Alt}$ (A2, @prop:wedge-tensor-square, và @exr:rgal-tensor-square). Với mặt phẳng $V$ của tam giác, $\mathrm{Alt}$ là đường thẳng của $e_1 \otimes e_2 - e_2 \otimes e_1$, và $g$ tác động trên nó bằng $\det\rho(g)$. Giá trị này bằng $1$ trên các phép quay và bằng $-1$ trên các phép phản xạ, nên $\mathrm{Alt}$ là biểu diễn dấu. Các vết của $V \otimes V$ tại $1$, $r$ và $s_1$ là $4 = 3 + 1$, $1 = 0 + 1$ và $0 = 1 + (-1)$, chia giữa $\mathrm{Sym}$ và $\mathrm{Alt}$.

## Thu hẹp và nâng

Nếu $H$ là một nhóm con của $G$ thì $\rho$ thu hẹp trên $H$ là một biểu diễn $\operatorname{Res}^G_H V$ của $H$. Nếu $N$ là một nhóm con chuẩn tắc và $\bar\rho$ là một biểu diễn của $G/N$ thì $\rho(g) = \bar\rho(gN)$ là một biểu diễn của $G$, gọi là phép nâng của $\bar\rho$, với $N$ nằm trong hạt nhân của nó. Chẳng hạn, $S_4$ hoán vị ba cách chia $\{1, 2, 3, 4\}$ thành hai cặp. Đây là một đồng cấu lên $S_3$, vì $(1\ 2)$ đổi chỗ hai trong các cách chia và $(1\ 2\ 3)$ hoán vị chúng theo một vòng. Hạt nhân của nó chứa nhóm con $V_4 = \{1, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$, và hạt nhân có cấp $24/6 = 4$, nên nó là $V_4$. Mặt phẳng của tam giác nâng lên thành một biểu diễn bậc $2$ của $S_4$ (@exr:rgal-lift-s4).

::: check chk:rgal-constructions
1. Viết ma trận của biểu diễn đối ngẫu của biểu diễn $g \mapsto \operatorname{diag}(i, -i)$ của $C_4$.
2. Tìm bậc và vết tại $r$ của $V \otimes V \otimes V$ với $V$ là mặt phẳng của tam giác.
3. Chứng minh rằng ánh xạ đồng nhất của $V$ là một phần tử bất biến của $\operatorname{Hom}(V, V)$.
:::
