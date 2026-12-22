---
title: Toán tử liên hợp
source: content/A2-advanced-linear-algebra/08-complex-inner-products/04-cip-adjoint.md
source_hash: "5063e423"
translator: agent
reviewed_by: ""
---

Với một ma trận phức $A$, công thức @eq:cip-move chuyển $A$ từ vị trí này sang vị trí kia của tích trong: $\langle Az, w \rangle = \langle z, A^*w \rangle$. Mục này làm điều tương tự cho một ánh xạ tuyến tính $T : V \to W$ giữa các không gian tích trong phức hữu hạn chiều. Toán tử liên hợp $T^*$ đi ngược từ $W$ về $V$, và trong các cơ sở trực chuẩn ma trận của nó là chuyển vị liên hợp. Phần còn lại của chương, và Chương 9, phân loại các toán tử theo cách $T$ và $T^*$ liên hệ với nhau.

## Sự tồn tại

Cố định $w$ trong $W$. Ánh xạ $v \mapsto \langle w, Tv \rangle$ là một phiếm hàm tuyến tính trên $V$, vì $T$ tuyến tính và vị trí thứ hai tuyến tính. Theo @thm:cip-riesz nó có một vectơ Riesz trong $V$. Ta gọi vectơ đó là $T^*w$.

::: theorem thm:cip-adjoint-exists (Sự tồn tại của toán tử liên hợp)
Cho $V$ và $W$ là các không gian tích trong phức hữu hạn chiều và cho $T : V \to W$ tuyến tính. Có đúng một ánh xạ $T^* : W \to V$ sao cho
$$ \langle T^*w, v \rangle = \langle w, Tv \rangle \quad \text{với mọi } v \text{ trong } V \text{ và } w \text{ trong } W . $$ {#eq:cip-adjoint}
Ánh xạ $T^*$ tuyến tính.
:::

::: proof
Với mỗi $w$, vectơ Riesz của $v \mapsto \langle w, Tv \rangle$ là vectơ duy nhất mà @eq:cip-adjoint cho phép làm $T^*w$. Vậy $T^*$ tồn tại và duy nhất. Về tính tuyến tính, lấy $w_1$, $w_2$ trong $W$ và một vô hướng $c$. Với mọi $v$,
$$ \langle T^*(w_1 + cw_2), v \rangle = \langle w_1 + cw_2, Tv \rangle = \langle w_1, Tv \rangle + \overline{c}\,\langle w_2, Tv \rangle = \langle T^*w_1 + cT^*w_2, v \rangle . $$
Hai phép liên hợp từ vị trí thứ nhất triệt tiêu nhau. Vậy $T^*(w_1 + cw_2) = T^*w_1 + cT^*w_2$.
:::

::: lean thm:cip-adjoint-exists
:::

::: definition def:cip-adjoint (Toán tử liên hợp)
Ánh xạ $T^*$ của @thm:cip-adjoint-exists là **toán tử liên hợp** của $T$.
:::

::: lean def:cip-adjoint
:::

Liên hợp của @eq:cip-adjoint cho cùng quy tắc với các vị trí đổi chỗ: $\langle v, T^*w \rangle = \langle Tv, w \rangle$.

## Ma trận của toán tử liên hợp

Cho $e_1, \dots, e_n$ là một cơ sở trực chuẩn của $V$ và $f_1, \dots, f_m$ là một cơ sở trực chuẩn của $W$. Theo @eq:cip-coordinates, tọa độ thứ $j$ của $Te_k$ là $\langle f_j, Te_k \rangle$, nên ma trận $A$ của $T$ có các phần tử $a_{jk} = \langle f_j, Te_k \rangle$. Tương tự, ma trận của $T^*$ có các phần tử
$$ \langle e_j, T^*f_k \rangle = \overline{\langle T^*f_k, e_j \rangle} = \overline{\langle f_k, Te_j \rangle} = \overline{a_{kj}} . $$
Vậy ma trận của $T^*$ là $A^*$, chuyển vị liên hợp của ma trận của $T$. Trên $\mathbb{C}^n$ với cơ sở chuẩn tắc, đây lại là @eq:cip-move.

::: pitfall pit:cip-adjoint-basis (Một cơ sở không trực chuẩn)
Quy tắc "toán tử liên hợp nghĩa là chuyển vị liên hợp" chỉ đúng trong các cơ sở trực chuẩn. Trên $\mathbb{C}^2$ lấy tích $\langle z, w \rangle = \overline{z_1}w_1 + 2\overline{z_2}w_2$ của @ex:cip-weighted. Cho $Te_1 = 0$ và $Te_2 = e_1$. Chuyển vị liên hợp gợi ý $T^*e_1 = e_2$, nhưng $\langle e_2, e_2 \rangle = 2 \neq 1 = \langle e_1, Te_2 \rangle$. Giá trị đúng là $T^*e_1 = \tfrac12 e_2$. Trước hết hãy đổi sang một cơ sở trực chuẩn, ở đây là $e_1$ và $e_2/\sqrt2$.
:::

## Các quy tắc

Toán tử liên hợp tuân theo các quy tắc của chuyển vị liên hợp:
$$ (S + T)^* = S^* + T^*, \quad (cT)^* = \overline{c}\,T^*, \quad (T^*)^* = T, \quad (ST)^* = T^*S^*, \quad I^* = I . $$ {#eq:cip-adjoint-rules}
Mỗi quy tắc suy ra từ tính duy nhất trong @thm:cip-adjoint-exists. Với $ST$, $\langle w, STu \rangle = \langle S^*w, Tu \rangle = \langle T^*S^*w, u \rangle$, nên $T^*S^*$ có tính chất định nghĩa $(ST)^*$. Nếu $T$ khả nghịch thì $T^*(T^{-1})^* = (T^{-1}T)^* = I^* = I$, nên $(T^{-1})^* = (T^*)^{-1}$.

::: check chk:cip-adjoint-scalar
Cho $T = 3iI$ trên $\mathbb{C}^n$. Tìm $T^*$, và tìm các vô hướng $c$ sao cho $(cI)^* = cI$.
:::

## Hạt nhân và ảnh

A1 đã chỉ ra rằng không gian không của một ma trận thực là phần bù trực giao của không gian hàng của nó. Toán tử liên hợp cho điều này với mọi ánh xạ tuyến tính $T : V \to W$. Một vectơ $w$ nằm trong $\ker T^*$ khi và chỉ khi $\langle T^*w, v \rangle = 0$ với mọi $v$, tức là $\langle w, Tv \rangle = 0$ với mọi $v$. Vậy
$$ \ker T^* = (\operatorname{range} T)^{\perp}, \qquad \operatorname{range} T^* = (\ker T)^{\perp} , $$ {#eq:cip-kernel-range}
và hai đẳng thức đó cũng đúng khi đổi chỗ $T$ và $T^*$. @exr:cip-kernel-range yêu cầu bạn chứng minh đẳng thức thứ hai từ đẳng thức thứ nhất. @fig:cip-adjoint-diagram vẽ bốn không gian con cho một ánh xạ thực hạng 1.

::: figure fig:cip-adjoint-diagram {fig=a2-cip-adjoint-diagram width=0.95}
Bốn không gian con của ánh xạ $T$ của $\mathbb{R}^2$ có ma trận $\frac15\begin{pmatrix} 2 & 4 \\ 1 & 2 \end{pmatrix}$ hạng 1. Trong $V$ đường thẳng $\ker T$ vuông góc với đường thẳng $\operatorname{range} T^*$, và trong $W$ đường thẳng $\operatorname{range} T$ vuông góc với $\ker T^*$. Vectơ $v = (1, 1)$ (tô màu) tách thành $v_0 + v_1$ với $v_0$ trong $\ker T$ và $v_1$ trong $\operatorname{range} T^*$, và $Tv = Tv_1 = (1.2, 0.6)$.
:::

Cùng với định lý hạng và số khuyết, đẳng thức thứ hai chỉ ra rằng $T$ và $T^*$ có cùng hạng.

## Một toán tử liên hợp trên các hàm

::: example ex:cip-derivative (Đạo hàm trên các đa thức lượng giác)
Cho $V$ là bao tuyến tính của các hàm $e_k(x) = e^{ikx}$ với $-N \le k \le N$, với tích trong @eq:cip-integral, và cho $D f = f'$. Vì $D e_k = ik\,e_k$, ánh xạ $D$ gửi $V$ vào $V$. Với $f$ và $g$ trong $V$, tích phân từng phần cho
$$ \langle Df, g \rangle = \frac{1}{2\pi}\Big[\overline{f(x)}\,g(x)\Big]_0^{2\pi} - \frac{1}{2\pi}\int_0^{2\pi} \overline{f(x)}\,g'(x)\,dx = -\langle f, Dg \rangle , $$
vì $f$ và $g$ có cùng giá trị tại 0 và $2\pi$. Vậy $D^* = -D$. Trong cơ sở $e_{-N}, \dots, e_N$ ma trận của $D$ là ma trận chéo với các phần tử $ik$, khớp với điều này. Ánh xạ $-iD$ có $(-iD)^* = i(-D) = -iD$, nên nó bằng toán tử liên hợp của chính nó. Trong cơ học lượng tử $-iD$ là toán tử động lượng, và @sec:cip-self-adjoint chỉ ra vì sao một toán tử như vậy có các trị riêng thực.
:::

## Toán tử liên hợp và ánh xạ đối ngẫu

Chương 3 đã định nghĩa ánh xạ đối ngẫu $T' : W^* \to V^*$ của một ánh xạ tuyến tính $T : V \to W$ bởi $T'(\psi) = \psi \circ T$ (@def:dual-map). Toán tử liên hợp là ánh xạ đối ngẫu nhìn qua biểu diễn Riesz. Nếu $\psi = \langle w, \cdot \rangle$ thì $T'(\psi)$ là $v \mapsto \langle w, Tv \rangle$, với vectơ Riesz $T^*w$. Trong các cơ sở đối ngẫu, ma trận của $T'$ là $A^{\mathsf T}$, và các liên hợp của $A^*$ đến từ hai ánh xạ Riesz, vốn tuyến tính liên hợp.
