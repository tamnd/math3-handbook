---
title: Ma trận là ánh xạ của R^n
source: content/A1-linear-algebra/03-matrices/01-matrices-as-maps.md
source_hash: "5c34f64d"
translator: agent
reviewed_by: ""
---

Trong Chương 2, ma trận chứa các hệ số của một hệ. Ở đây ta đặt cho ma trận một tên riêng và cho nó một đời sống riêng.

::: definition def:matrix (Ma trận)
Cho $m$ và $n$ là các số nguyên dương. Một **ma trận** cỡ $m \times n$ là một bảng gồm $mn$ số thực xếp thành $m$ hàng và $n$ cột. Số nằm ở hàng $i$ và cột $j$ của ma trận $A$ là phần tử $a_{ij}$, và ta viết $A = [a_{ij}]$. Hai ma trận bằng nhau khi chúng cùng cỡ và có phần tử bằng nhau ở mọi vị trí. Tập hợp mọi ma trận cỡ $m \times n$ được ký hiệu là $\mathbb{R}^{m \times n}$.
:::

Trong Lean, một ma trận cỡ $m \times n$ là một hàm của vị trí hàng và vị trí cột, với kiểu `Matrix` của Mathlib:

::: lean def:matrix
:::

Một ma trận cỡ $n \times n$ là một [ma trận vuông]{.idx}. Cột $j$ của một ma trận cỡ $m \times n$ là một vectơ $\mathbf{a}_j$ thuộc $\mathbb{R}^m$, còn hàng $i$ là một danh sách $n$ số. Các ma trận cùng cỡ cộng với nhau theo từng phần tử, và nhân một số với ma trận là nhân số đó với từng phần tử, giống như với vectơ. Ma trận cỡ $m \times n$ có mọi phần tử bằng 0 là [ma trận không]{.idx} $0$.

## Ma trận di chuyển vectơ

[[matrix-vector-product|Tích ma trận với vectơ]] của Chương 2 là tổ hợp của các cột với hệ số là các thành phần của $\mathbf{x}$:

$$ A\mathbf{x} = x_1 \mathbf{a}_1 + x_2 \mathbf{a}_2 + \dots + x_n \mathbf{a}_n . $$

Như vậy một ma trận $A$ cỡ $m \times n$ đưa mỗi vectơ $\mathbf{x}$ thuộc $\mathbb{R}^n$ tới một vectơ $A\mathbf{x}$ thuộc $\mathbb{R}^m$. Ta gọi $\mathbf{x} \mapsto A\mathbf{x}$ là [ánh xạ của ma trận]{.idx}, và nói rằng $A$ tác động lên $\mathbb{R}^n$. Lấy $\mathbf{x} = \mathbf{e}_j$, vectơ đơn vị chính tắc có thành phần 1 ở vị trí $j$. Mọi hệ số đều bằng 0, trừ hệ số của $\mathbf{a}_j$, nên

$$ A\mathbf{e}_j = \mathbf{a}_j . $$ {#eq:columns-images}

Cột $j$ của $A$ là nơi $A$ đưa $\mathbf{e}_j$ tới. Chỉ một điều này cho phép bạn đọc một ma trận thành một hình vẽ và viết một hình vẽ thành một ma trận. @fig:columns-image minh họa điều đó với một ma trận cỡ $2 \times 2$.

::: figure fig:columns-image {fig=a1-columns-image width=0.95}
Các cột của $A = \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}$ là ảnh của $\mathbf{e}_1$ và $\mathbf{e}_2$. (a) Vectơ $\mathbf{x} = (1, 2)$ là $\mathbf{e}_1 + 2\mathbf{e}_2$ trên lưới ô vuông. (b) Ảnh của nó $A\mathbf{x} = (5, 5)$ là $\mathbf{a}_1 + 2\mathbf{a}_2$ trên lưới do các cột sinh ra.
:::

::: example ex:columns-image (Một điểm và ảnh của nó)
Cho $A = \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}$ và $\mathbf{x} = (1, 2)$. Khi đó $\mathbf{x} = 1\mathbf{e}_1 + 2\mathbf{e}_2$, và
$$ A\mathbf{x} = 1 \begin{bmatrix} 3 \\ 1 \end{bmatrix} + 2 \begin{bmatrix} 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 5 \\ 5 \end{bmatrix}. $$
Vectơ $\mathbf{x}$ là một bước dọc theo $\mathbf{e}_1$ và hai bước dọc theo $\mathbf{e}_2$. Ảnh của nó là một bước dọc theo $\mathbf{a}_1$ và hai bước dọc theo $\mathbf{a}_2$, như trong @fig:columns-image. Ánh xạ giữ nguyên các hệ số và thay đổi các mũi tên.
:::

Ánh xạ của ma trận bảo toàn tổng và bội: $A(\mathbf{x} + \mathbf{y}) = A\mathbf{x} + A\mathbf{y}$ và $A(c\mathbf{x}) = cA\mathbf{x}$, theo @prop:mulvec-linear. Điều này kéo theo ba hệ quả mà bạn thấy được trong @fig:matrices-opening. Gốc tọa độ đứng yên, vì $A\mathbf{0} = \mathbf{0}$. Đường thẳng $\mathbf{p} + t\mathbf{d}$ biến thành tập các điểm $A\mathbf{p} + tA\mathbf{d}$, đó là một đường thẳng hoặc, nếu $A\mathbf{d} = \mathbf{0}$, là một điểm. Các điểm cách đều nhau trên một đường thẳng, như $\mathbf{p}$, $\mathbf{p} + \mathbf{d}$, $\mathbf{p} + 2\mathbf{d}$, vẫn cách đều nhau. Vì vậy một lưới ô vuông biến thành một lưới hình bình hành, hoặc bị dẹt lại.

## Một bộ sưu tập các ánh xạ của mặt phẳng

Mỗi ánh xạ của mặt phẳng trong danh sách dưới đây đều bảo toàn tổng và bội. Theo @eq:columns-images, ma trận của nó có cột thứ nhất là ảnh của $\mathbf{e}_1$ và cột thứ hai là ảnh của $\mathbf{e}_2$. @fig:map-gallery cho thấy từng ánh xạ tác động lên một ngôi nhà.

1. [Phép quay]{.idx} góc $\theta$ xoay $\mathbf{e}_1$ thành $(\cos\theta, \sin\theta)$ và $\mathbf{e}_2$ thành $(-\sin\theta, \cos\theta)$.
2. [Phép đối xứng]{.idx} qua đường thẳng $y = x$ đổi chỗ $\mathbf{e}_1$ và $\mathbf{e}_2$.
3. [Phép trượt]{.idx} giữ nguyên $\mathbf{e}_1$ và đưa $\mathbf{e}_2$ tới $(1, 1)$. Các điểm trượt sang phải, và độ trượt tỉ lệ với độ cao của chúng.
4. Phép kéo giãn hệ số 2 dọc theo trục $x$ nhân đôi $\mathbf{e}_1$ và giữ nguyên $\mathbf{e}_2$.
5. [Phép chiếu]{.idx} lên trục $x$ giữ nguyên $\mathbf{e}_1$ và đưa $\mathbf{e}_2$ tới $\mathbf{0}$.

$$ R_\theta = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}, \quad \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}, \quad \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}, \quad \begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix}, \quad \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}. $$

::: figure fig:map-gallery {fig=a1-map-gallery width=1.0}
Năm ánh xạ của mặt phẳng tác động lên một ngôi nhà, vẽ màu xám trước khi biến đổi và có màu sau khi biến đổi. (a) Phép quay góc $90^\circ$. (b) Phép đối xứng qua đường thẳng $y = x$. (c) Phép trượt. (d) Phép kéo giãn hệ số 2 dọc theo trục $x$. (e) Phép chiếu lên trục $x$, ép dẹt ngôi nhà thành một đoạn thẳng.
:::

::: example ex:rotation-matrix (Phép quay góc 90 độ)
Với $\theta = 90^\circ$, $\cos\theta = 0$ và $\sin\theta = 1$, nên
$$ R_{90} = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}, \qquad R_{90}\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} -y \\ x \end{bmatrix}. $$
Điểm $(2, 1)$ đi tới $(-1, 2)$. Tích vô hướng $(2, 1) \cdot (-1, 2) = 0$, nên ảnh vuông góc với điểm ban đầu, và cả hai có độ dài $\sqrt5$.
:::

Phép chiếu làm mất thông tin: hai điểm $(3, 0)$ và $(3, 5)$ có cùng ảnh $(3, 0)$. Bốn ánh xạ còn lại không làm mất gì, và @sec:inverses chỉ ra cách hoàn tác chúng.

::: remark rem:every-linear-map
Danh sách này còn có thể kéo dài. Lấy một ánh xạ $T$ bất kỳ từ $\mathbb{R}^n$ vào $\mathbb{R}^m$ với $T(\mathbf{x} + \mathbf{y}) = T\mathbf{x} + T\mathbf{y}$ và $T(c\mathbf{x}) = cT\mathbf{x}$. Gọi $A$ là ma trận có các cột $T\mathbf{e}_1, \dots, T\mathbf{e}_n$. Khi đó $T\mathbf{x} = T(x_1\mathbf{e}_1 + \dots + x_n\mathbf{e}_n) = x_1 T\mathbf{e}_1 + \dots + x_n T\mathbf{e}_n = A\mathbf{x}$. Vậy mỗi ánh xạ như thế là ánh xạ của đúng một ma trận. Chương 6 gọi các ánh xạ này là ánh xạ tuyến tính và xây dựng tiếp trên sự kiện này.
:::

::: pitfall
Phép dời mọi điểm theo cùng một vectơ $\mathbf{b} \neq \mathbf{0}$, $\mathbf{x} \mapsto \mathbf{x} + \mathbf{b}$, không phải là ánh xạ của một ma trận. Nó di chuyển gốc tọa độ, còn ánh xạ của ma trận thì không bao giờ làm vậy. Đồ họa máy tính thêm một tọa độ thứ ba bằng 1 để biến những phép dời như thế thành ma trận, đó là ý tưởng của @exr:translation-trick.
:::

::: check chk:matrices-as-maps
1. Viết ma trận $A$ cỡ $2 \times 3$ với $a_{ij} = i + j$, rồi tính $A(1, 0, -1)$.
2. Tìm ma trận của ánh xạ mặt phẳng đưa $\mathbf{e}_1$ tới $(1, 2)$ và $\mathbf{e}_2$ tới $(0, -1)$.
3. Tìm ma trận của phép đối xứng qua trục $x$, và ảnh của $(3, 4)$.
:::
