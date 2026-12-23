---
title: Toán tử chuẩn tắc thực
source: content/A2-advanced-linear-algebra/09-spectral/04-spec-real-normal.md
source_hash: "c18d7b0b"
translator: agent
reviewed_by: ""
---

Trên một không gian tích trong thực toán tử liên hợp của một ma trận là chuyển vị của nó, và một ma trận thực $A$ là chuẩn tắc khi $A^{\mathsf T}A = AA^{\mathsf T}$. Các ma trận đối xứng, phản đối xứng và trực giao đều chuẩn tắc. Một ma trận chuẩn tắc thực có thể có trị riêng nằm ngoài trục thực, như phép quay một phần tư vòng. Khi đó không có cơ sở thực nào làm cho nó thành ma trận chéo, và dạng thực tốt nhất có các khối cấp 2.

## Dạng chuẩn thực

Một số phức $a + ib$ tác động lên mặt phẳng $\mathbb{R}^2 = \mathbb{C}$ bằng phép nhân. Trong cơ sở $1, i$ ma trận của ánh xạ này là
$$ \begin{pmatrix} a & -b \\ b & a \end{pmatrix} = r\begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}, \qquad a + ib = re^{i\theta} , $$ {#eq:spec-rotation-block}
một phép quay góc $\theta$ rồi đến một phép kéo giãn theo hệ số $r$. Các trị riêng của nó là $a \pm ib$. Các khối này là những viên gạch dựng nên các toán tử chuẩn tắc thực.

::: corollary cor:spec-real-normal-form (Dạng chuẩn thực) {lean="none: chứng minh cần phức hóa của một toán tử chuẩn tắc thực và các cặp trị riêng liên hợp của nó, và nó dài"}
Cho $T$ là một toán tử chuẩn tắc trên một không gian tích trong thực hữu hạn chiều $V$. Khi đó $V$ có một cơ sở trực chuẩn trong đó ma trận của $T$ là chéo khối. Mỗi khối hoặc là một trị riêng thực cấp 1 hoặc là một khối @eq:spec-rotation-block với $b > 0$, trong đó $a \pm ib$ là các trị riêng của $T$.
:::

::: proof
Ta dùng quy nạp theo $\dim V$. Cho $A$ là ma trận của $T$ trong một cơ sở trực chuẩn, nên $A$ thực và $A^{\mathsf T}A = AA^{\mathsf T}$. Xem như một ma trận phức, $A$ chuẩn tắc, và $A^* = A^{\mathsf T}$.

Trước hết giả sử $A$ có một trị riêng thực $\mu$. Nó có một vectơ riêng đơn vị thực $u$. Theo @prop:spec-normal-eigen, cũng có $A^{\mathsf T}u = \mu u$. Đặt $L = \operatorname{span}(u)$. Với $w$ trong $L^\perp$, $\langle u, Aw \rangle = \langle A^{\mathsf T}u, w \rangle = \mu\langle u, w \rangle = 0$, nên $L^\perp$ bất biến dưới $A$, và tương tự dưới $A^{\mathsf T}$. Vậy thu hẹp của $T$ lên $L^\perp$ là chuẩn tắc, và giả thiết quy nạp cho một cơ sở trực chuẩn của $L^\perp$ có dạng đúng. Thêm $u$ vào cơ sở đó.

Trường hợp còn lại, cho $\lambda = a + ib$ với $b > 0$ là một trị riêng của $A$. Vì $A$ thực, $\overline{\lambda} = a - ib$ cũng là một trị riêng. Lấy một vectơ riêng $z = x + iy$ ứng với $\overline{\lambda}$, với $x$ và $y$ thực. Khi đó $\overline{z} = x - iy$ là một vectơ riêng ứng với $\lambda$, và $\lambda \neq \overline{\lambda}$. Theo @prop:spec-normal-eigen, $\langle \overline{z}, z \rangle = 0$, tức là
$$ \sum_j z_j^2 = \lVert x \rVert^2 - \lVert y \rVert^2 + 2i\,\langle x, y \rangle = 0 . $$
Vậy $x \perp y$ và $\lVert x \rVert = \lVert y \rVert$, và ta có thể nhân $z$ với một hệ số để $x$ và $y$ là các vectơ đơn vị. Phần thực và phần ảo của $Az = (a - ib)(x + iy)$ cho $Ax = ax + by$ và $Ay = -bx + ay$. Vậy mặt phẳng $P = \operatorname{span}(x, y)$ bất biến, và trong cơ sở $x, y$ ma trận của $A$ trên $P$ là @eq:spec-rotation-block. Theo phần 2 của @prop:spec-normal-eigen, $A^{\mathsf T}z = \lambda z$, nên $P$ cũng bất biến dưới $A^{\mathsf T}$. Như trong trường hợp thứ nhất, $P^\perp$ bất biến dưới $A$ và $A^{\mathsf T}$. Áp dụng giả thiết quy nạp cho $P^\perp$.
:::

@fig:spec-real-block so sánh một khối chuẩn tắc với một ma trận có cùng các trị riêng nhưng không chuẩn tắc.

::: figure fig:spec-real-block {fig=a2-spec-real-block width=0.95}
Tám điểm của đường tròn đơn vị (màu đen) và ảnh của chúng (tô màu) qua hai ma trận thực có các trị riêng $1 \pm i$. Bên trái: khối chuẩn tắc $N$ quay mỗi điểm một góc 45 độ và kéo giãn nó theo hệ số $\sqrt2$, nên đường tròn biến thành một đường tròn. Bên phải: $M$ không chuẩn tắc, và đường tròn biến thành một hình elip.
:::

## Ba trường hợp đặc biệt

Dạng chuẩn thực phân loại các ma trận thực cổ điển theo các khối của chúng.

- Một ma trận đối xứng có các trị riêng thực, nên mọi khối của nó có cấp 1. Đây là định lý phổ của A1.
- Một ma trận phản đối xứng có các trị riêng thuần ảo. Các khối của nó là 0 và $\begin{pmatrix} 0 & -b \\ b & 0 \end{pmatrix}$.
- Một ma trận trực giao có các trị riêng có môđun 1. Các khối của nó là $1$, $-1$ và các phép quay góc $\theta$, với $a = \cos\theta$ và $b = \sin\theta$.

::: example ex:spec-cyclic (Một phép dịch vòng của $\mathbb{R}^3$)
Cho $C$ gửi $e_1 \mapsto e_2 \mapsto e_3 \mapsto e_1$. Nó là trực giao, và đa thức đặc trưng của nó là $\lambda^3 - 1$, với các nghiệm $1$, $e^{2\pi i/3}$ và $e^{-2\pi i/3}$. Vectơ $u = (1, 1, 1)/\sqrt3$ được giữ cố định. Mặt phẳng $x_1 + x_2 + x_3 = 0$ trực giao với $u$, nên nó bất biến, và $C$ quay nó một góc $2\pi/3$. Trong một cơ sở trực chuẩn $u, x, y$, với $x$ và $y$ trong mặt phẳng đó, $C$ có ma trận
$$ \begin{pmatrix} 1 & 0 & 0 \\ 0 & -1/2 & -\sqrt3/2 \\ 0 & \sqrt3/2 & -1/2 \end{pmatrix} . $$
Vậy $C$ là một phép quay 120 độ quanh đường thẳng của $u$.
:::

Mọi ma trận trực giao cỡ $3 \times 3$ có định thức 1 đều có trị riêng 1, nên nó là một phép quay quanh một trục (@exr:spec-rotation-axis). Đây là định lý Euler về phép quay.

::: check chk:spec-real-normal
Một ma trận chuẩn tắc thực cỡ $3 \times 3$ có các trị riêng $2$ và $1 \pm i$. Viết dạng chuẩn thực của nó. Ma trận này là đối xứng, phản đối xứng, trực giao, hay không phải loại nào trong số đó?
:::
