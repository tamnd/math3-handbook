---
title: Toán tử tự liên hợp
source: content/A2-advanced-linear-algebra/08-complex-inner-products/06-cip-self-adjoint.md
source_hash: "6e897beb"
translator: agent
reviewed_by: ""
---

Một số phức $z$ là số thực khi $\overline{z} = z$. Với các toán tử, toán tử liên hợp đóng vai trò của số liên hợp, nên các toán tử với $T^* = T$ hẳn phải hành xử giống các số thực. Quả thật như vậy: các trị riêng của chúng là số thực, và mọi toán tử tách thành một "phần thực" và một "phần ảo" làm từ các toán tử như thế. A1 đã chứng minh dạng thực cho các [[symmetric-matrix|ma trận đối xứng]] (@thm:symmetric-real-eigenvalues).

## Định nghĩa

::: definition def:cip-self-adjoint (Toán tử tự liên hợp)
Một toán tử $T$ trên một không gian tích trong phức hữu hạn chiều là **tự liên hợp** khi $T^* = T$, tức là khi $\langle Tu, v \rangle = \langle u, Tv \rangle$ với mọi $u$ và $v$. Một ma trận phức vuông $A$ với $A^* = A$ là một **ma trận Hermite**.
:::

::: lean def:cip-self-adjoint
:::

Theo @sec:cip-adjoint, một toán tử là tự liên hợp khi và chỉ khi ma trận của nó trong một cơ sở trực chuẩn là ma trận Hermite. Một ma trận Hermite có đường chéo thực, và $a_{jk} = \overline{a_{kj}}$. Ánh xạ $-iD$ của @ex:cip-derivative là tự liên hợp.

::: example ex:cip-hermitian-2 (Một ma trận Hermite cấp 2)
Cho $A = \begin{pmatrix} 2 & 1 - i \\ 1 + i & 3 \end{pmatrix}$. Đa thức đặc trưng là
$$ (2 - \lambda)(3 - \lambda) - (1 - i)(1 + i) = \lambda^2 - 5\lambda + 6 - 2 = (\lambda - 1)(\lambda - 4) , $$
nên các trị riêng là 1 và 4, cả hai đều thực. Các vectơ riêng $u = (i - 1, 1)$ và $v = (1 - i, 2)$ trực giao:
$$ \langle u, v \rangle = \overline{(i - 1)}\,(1 - i) + \overline{1} \cdot 2 = (-1 - i)(1 - i) + 2 = -2 + 2 = 0 . $$
:::

## Trị riêng thực

Phần 2 của định lý sau chỉ đúng trên $\mathbb{C}$.

::: theorem thm:cip-self-adjoint-real (Toán tử tự liên hợp là thực)
Cho $T$ là một toán tử trên một không gian tích trong phức hữu hạn chiều $V$.

1. Nếu $T$ tự liên hợp thì $\langle v, Tv \rangle$ là số thực với mọi $v$, mọi trị riêng của $T$ là số thực, và các vectơ riêng của $T$ ứng với các trị riêng khác nhau thì trực giao.
2. Nếu $\langle v, Tv \rangle$ là số thực với mọi $v$ thì $T$ tự liên hợp.
:::

::: proof
Phần 1. Với mọi $v$, $\overline{\langle v, Tv \rangle} = \langle Tv, v \rangle = \langle v, Tv \rangle$, nên $\langle v, Tv \rangle$ là số thực. Nếu $Tv = \lambda v$ với $v \neq 0$ thì $\langle v, Tv \rangle = \lambda\lVert v \rVert^2$. Số này và $\lVert v \rVert^2 > 0$ đều thực, nên $\lambda$ thực. Cho $Tu = \lambda u$ và $Tv = \mu v$ với $\lambda \neq \mu$, cả hai đều thực. Khi đó
$$ \lambda\langle u, v \rangle = \overline{\lambda}\langle u, v \rangle = \langle Tu, v \rangle = \langle u, Tv \rangle = \mu\langle u, v \rangle , $$
nên $(\lambda - \mu)\langle u, v \rangle = 0$, và $\langle u, v \rangle = 0$.

Phần 2. Với mỗi toán tử $S$ và mọi $u$ và $w$, đẳng thức phân cực cho toán tử đúng:
$$ \langle u, Sw \rangle = \frac14\sum_{k=0}^{3} i^k\,\langle x_k, Sx_k \rangle, \qquad x_k = i^ku + w . $$ {#eq:cip-operator-polarization}
Chứng minh giống như của @prop:cip-polarization: khai triển, nhân với $i^k$ rồi cộng lại. Bây giờ áp dụng @eq:cip-operator-polarization cho $S = T$ và cho $S = T^*$. Với mọi $x$, $\langle x, T^*x \rangle = \langle Tx, x \rangle = \overline{\langle x, Tx \rangle} = \langle x, Tx \rangle$, vì $\langle x, Tx \rangle$ là số thực. Vậy hai vế phải bằng nhau, và $\langle u, T^*w \rangle = \langle u, Tw \rangle$ với mọi $u$ và $w$. Do đó $T^* = T$.
:::

::: lean thm:cip-self-adjoint-real
:::

Tương tự, $\langle v, Tv \rangle = 0$ với mọi $v$ cho $T = 0$. Trên $\mathbb{R}$ cả hai điều này đều sai: phép quay một phần tư vòng $R$ của $\mathbb{R}^2$ có $\langle v, Rv \rangle = 0$ với mọi $v$.

Trong cơ học lượng tử một đại lượng đo được là một toán tử tự liên hợp $T$, và giá trị trung bình của nhiều phép đo trong trạng thái $v$ là $\langle v, Tv \rangle$. Phần 1 nói rằng số này là số thực, như một số đo được phải là thế [@vonneumann1932].

::: check chk:cip-self-adjoint
Ma trận nào trong các ma trận sau là ma trận Hermite? $\begin{pmatrix} 1 & i \\ i & 1 \end{pmatrix}$, $\begin{pmatrix} 0 & i \\ -i & 0 \end{pmatrix}$, $\begin{pmatrix} i & 0 \\ 0 & 1 \end{pmatrix}$.
:::

Chương 9 chỉ ra rằng một ma trận Hermite tương đương unita với một ma trận chéo thực, dạng phức của @thm:spectral-real của A1.

## Toán tử phản liên hợp

Một toán tử với $T^* = -T$ là [phản liên hợp]{.idx}, và một ma trận với $A^* = -A$ là [phản Hermite]{.idx}. $T$ phản liên hợp khi và chỉ khi $iT$ tự liên hợp, nên các trị riêng của nó nằm trên trục ảo. Đạo hàm $D$ của @ex:cip-derivative là phản liên hợp, với các trị riêng $ik$.

## Phân tích Descartes

Mọi số phức đều có dạng $z = x + iy$ với $x = (z + \overline{z})/2$ và $y = (z - \overline{z})/(2i)$ là số thực. Cùng các công thức đó dùng được cho toán tử. Cho $T$ là một toán tử bất kỳ và đặt
$$ A = \frac{T + T^*}{2}, \qquad B = \frac{T - T^*}{2i} . $$ {#eq:cip-cartesian}
Khi đó $T = A + iB$, và cả hai phần đều tự liên hợp. Cách tách này là duy nhất, vì $T = A + iB$ cho $T^* = A - iB$. Đây là [phân tích Descartes]{.idx} của $T$. Theo cùng cách đó, các toán tử unita đóng vai trò của đường tròn đơn vị.

Các trị riêng của $T$ không phải là tổng của các trị riêng của $A$ và $iB$, như @fig:cip-hermitian-spectrum cho thấy.

::: figure fig:cip-hermitian-spectrum {fig=a2-cip-hermitian-spectrum width=0.95}
Các trị riêng của một ma trận phức ngẫu nhiên $T$ cấp 6 và của hai phần của nó. Bên trái: sáu trị riêng của phần Hermite $A$ (chấm tô màu) nằm trên trục thực, và sáu trị riêng của phần phản Hermite $iB$ (vòng tròn rỗng) nằm trên trục ảo. Bên phải: các trị riêng của $T = A + iB$ nằm ngoài cả hai trục.
:::

## Miền giá trị số

Có một tập hợp mà hai phần này kiểm soát được. [Miền giá trị số]{.idx} của $T$ là tập $W(T)$ gồm các số $\langle v, Tv \rangle$ với $v$ là vectơ đơn vị. Vì $\langle v, Av \rangle$ và $\langle v, Bv \rangle$ là số thực theo @thm:cip-self-adjoint-real,
$$ \operatorname{Re}\langle v, Tv \rangle = \langle v, Av \rangle, \qquad \operatorname{Im}\langle v, Tv \rangle = \langle v, Bv \rangle . $$
Trên các vectơ đơn vị, $\langle v, Av \rangle$ là [[rayleigh-quotient|thương Rayleigh]] của A1, với giá trị nằm giữa các trị riêng cực biên $a_1 \le a_2$ của $A$. Vậy $W(T)$ nằm trong hình chữ nhật $[a_1, a_2] \times [b_1, b_2]$ dựng từ $A$ và $B$. Nó cũng chứa mọi trị riêng của $T$.

::: example ex:cip-cartesian (Một ma trận và hai phần của nó)
Cho $T = \begin{pmatrix} 1 + i & 2 \\ 0 & 2 - i \end{pmatrix}$, với các trị riêng $1 + i$ và $2 - i$. Khi đó
$$ A = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}, \qquad B = \begin{pmatrix} 1 & -i \\ i & -1 \end{pmatrix} . $$
Các trị riêng của $A$ là $(3 \mp \sqrt5)/2$, và của $B$ là $\mp\sqrt2$. @fig:cip-cartesian vẽ $W(T)$, một hình elip đặc nhận các trị riêng của $T$ làm tiêu điểm và tiếp xúc cả bốn cạnh của hình chữ nhật.
:::

::: figure fig:cip-cartesian {fig=a2-cip-cartesian width=0.8}
Miền giá trị số $W(T)$ (tô màu) của ma trận $T$ trong @ex:cip-cartesian. Nó là một hình elip nhận các trị riêng $\lambda_1 = 1 + i$ và $\lambda_2 = 2 - i$ của $T$ làm tiêu điểm. Hình chữ nhật nét đứt có các trị riêng $a_1$, $a_2$ của $A$ làm cạnh trái và cạnh phải, và các trị riêng $b_1$, $b_2$ của $B$ làm cạnh dưới và cạnh trên.
:::

Toeplitz [@toeplitz1918] và Hausdorff [@hausdorff1919] đã chứng minh rằng miền giá trị số của mọi toán tử là lồi. @exr:cip-numerical-range dẫn bạn đi qua chứng minh này.
