---
title: Toán tử chuẩn tắc
source: content/A2-advanced-linear-algebra/09-spectral/02-spec-normal.md
source_hash: "c2d3f1b2"
translator: agent
reviewed_by: ""
---

Giả sử một toán tử $T$ có một cơ sở trực chuẩn gồm các vectơ riêng. Ma trận $D$ của nó trong cơ sở này là ma trận chéo, và ma trận của $T^*$ là chuyển vị liên hợp $\overline{D}$, cũng là ma trận chéo. Hai ma trận chéo giao hoán với nhau, nên $T^*T = TT^*$. Điều kiện cần này cho lớp toán tử của chương này.

## Định nghĩa

::: definition def:spec-normal (Toán tử chuẩn tắc)
Một toán tử $T$ trên một không gian tích trong hữu hạn chiều là một **toán tử chuẩn tắc** khi $T^*T = TT^*$. Một ma trận phức vuông $A$ với $A^*A = AA^*$ là một **ma trận chuẩn tắc**.
:::

::: lean def:spec-normal
:::

Phần lớn các toán tử của Chương 8 là chuẩn tắc:

- một toán tử tự liên hợp, vì $T^*T = T^2 = TT^*$;
- một toán tử phản liên hợp, vì $T^*T = -T^2 = TT^*$;
- một toán tử unita, vì $U^*U = I = UU^*$;
- mỗi đa thức $p(T)$ của một toán tử chuẩn tắc $T$ (@exr:spec-normal-poly).

Nhưng toán tử chuẩn tắc không nhất thiết thuộc các loại này. Ma trận $\begin{pmatrix} 1 & -1 \\ 1 & 1 \end{pmatrix}$ là chuẩn tắc. Nó không tự liên hợp cũng không phản liên hợp, và nó không unita, vì nó kéo giãn mỗi vectơ theo hệ số $\sqrt2$. Ma trận $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ không chuẩn tắc: $A^*A = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$ nhưng $AA^* = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$.

Phân tích Descartes $T = A + iB$ của @eq:cip-cartesian cho một cách nhìn thứ hai. Một phép tính ngắn cho $T^*T - TT^* = 2i(AB - BA)$. Vậy $T$ chuẩn tắc khi và chỉ khi hai phần tự liên hợp của nó giao hoán (@exr:spec-normal-parts). Theo ngôn ngữ số phức, $z = x + iy$ có các phần giao hoán vì mọi số đều giao hoán. Với toán tử điều này chỉ đúng cho các toán tử chuẩn tắc.

## Phép kiểm tra bằng chuẩn

::: proposition prop:spec-normal-norm (Phép kiểm tra bằng chuẩn)
Một toán tử $T$ trên một không gian tích trong phức hữu hạn chiều là chuẩn tắc khi và chỉ khi $\lVert Tv \rVert = \lVert T^*v \rVert$ với mọi vectơ $v$.
:::

::: proof
Với mọi $v$,
$$ \lVert Tv \rVert^2 - \lVert T^*v \rVert^2 = \langle Tv, Tv \rangle - \langle T^*v, T^*v \rangle = \langle v, (T^*T - TT^*)v \rangle . $$
Toán tử $S = T^*T - TT^*$ là tự liên hợp. Nếu $T$ chuẩn tắc thì $S = 0$, và hai chuẩn bằng nhau. Ngược lại, nếu hai chuẩn bằng nhau thì $\langle v, Sv \rangle = 0$ với mọi $v$, và do đó $S = 0$ theo nhận xét sau @thm:cip-self-adjoint-real.
:::

::: lean prop:spec-normal-norm
:::

Phép kiểm tra này có ba hệ quả nhanh cho một toán tử chuẩn tắc $T$.

::: proposition prop:spec-normal-eigen (Vectơ riêng của một toán tử chuẩn tắc)
Cho $T$ chuẩn tắc. Khi đó:

1. $\ker T = \ker T^*$;
2. nếu $Tv = \lambda v$ thì $T^*v = \overline{\lambda}v$;
3. các vectơ riêng của $T$ ứng với các trị riêng khác nhau thì trực giao.
:::

::: proof
Phần 1 suy ra từ phép kiểm tra bằng chuẩn: $Tv = 0$ khi và chỉ khi $T^*v = 0$. Với phần 2, toán tử $T - \lambda I$ là chuẩn tắc, vì toán tử liên hợp của nó là $T^* - \overline{\lambda}I$, và hai toán tử này giao hoán. Áp dụng phần 1 cho nó: $(T - \lambda I)v = 0$ cho $(T^* - \overline{\lambda}I)v = 0$. Với phần 3, cho $Tu = \lambda u$ và $Tv = \mu v$ với $\lambda \neq \mu$. Theo phần 2, $T^*u = \overline{\lambda}u$, nên
$$ \lambda\langle u, v \rangle = \langle \overline{\lambda}u, v \rangle = \langle T^*u, v \rangle = \langle u, Tv \rangle = \mu\langle u, v \rangle . $$
Do đó $(\lambda - \mu)\langle u, v \rangle = 0$, và $\langle u, v \rangle = 0$.
:::

::: lean prop:spec-normal-eigen
:::

Phần 3 nói rằng một toán tử chuẩn tắc tách các không gian riêng của nó theo các góc vuông. Ma trận $M$ của @fig:spec-opening không thỏa điều này: các vectơ riêng $(1, 0)$ và $(1, 1)$ của nó không trực giao, nên $M$ không chuẩn tắc.

::: pitfall pit:spec-normal-sum (Tổng và tích của các toán tử chuẩn tắc)
Các toán tử chuẩn tắc không lập thành một không gian con, và chúng không đóng với phép nhân. Cả $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ và $\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ đều chuẩn tắc, nhưng tổng của chúng $\begin{pmatrix} 0 & 2 \\ 0 & 0 \end{pmatrix}$ thì không. Tổng và tích của các toán tử chuẩn tắc là chuẩn tắc khi các toán tử đó giao hoán với nhau (@sec:spec-commuting).
:::

::: check chk:spec-normal
Ma trận $\begin{pmatrix} 1 & i \\ i & 1 \end{pmatrix}$ có chuẩn tắc không? Nó có tự liên hợp không?
:::
