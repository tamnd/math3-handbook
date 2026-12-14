---
title: Bài tập
source: content/A1-linear-algebra/10-orthogonality/exercises.md
source_hash: "8015269f"
translator: agent
reviewed_by: ""
---

::: exercise exr:orth-check-inner {level=1}
Phép nào sau đây là tích trong trên $\mathbb{R}^2$? Với mỗi phép không phải là tích trong, hãy nêu một quy tắc bị vi phạm và cho các vectơ minh họa điều đó.

1. $\langle \mathbf{x}, \mathbf{y} \rangle = 2x_1y_1 + x_2y_2$
2. $\langle \mathbf{x}, \mathbf{y} \rangle = x_1y_1 + x_2y_2 + 1$
3. $\langle \mathbf{x}, \mathbf{y} \rangle = x_1y_2 + x_2y_1$
4. $\langle \mathbf{x}, \mathbf{y} \rangle = x_1y_1 + x_1y_2 + x_2y_1 + 2x_2y_2$
:::

::: exercise exr:orth-project-lines {level=1}
Chiếu $\mathbf{b}$ lên đường thẳng đi qua $\mathbf{a}$, tìm sai số $\mathbf{e}$, và kiểm tra rằng $\mathbf{e} \cdot \mathbf{a} = 0$.

1. $\mathbf{b} = (1, 1)$ và $\mathbf{a} = (3, 4)$.
2. $\mathbf{b} = (1, 2, 2)$ và $\mathbf{a} = (1, 0, 1)$.
3. $\mathbf{b} = (1, 0, 0, 0)$ và $\mathbf{a} = (1, 1, 1, 1)$.
:::

::: exercise exr:orth-check-orthonormal {level=1}
Cho $\mathbf{q}_1 = \tfrac12(1, 1, 1, 1)$, $\mathbf{q}_2 = \tfrac12(1, 1, -1, -1)$, $\mathbf{q}_3 = \tfrac12(1, -1, 1, -1)$ và $\mathbf{q}_4 = \tfrac12(1, -1, -1, 1)$.

1. Chứng minh rằng chúng lập thành một cơ sở trực chuẩn của $\mathbb{R}^4$.
2. Tìm tọa độ của $\mathbf{v} = (1, 2, 3, 4)$ trong cơ sở này bằng bốn tích vô hướng, và kiểm tra @eq:orth-parseval.
:::

::: exercise exr:orth-gs-hand {level=1}
Áp dụng quá trình Gram-Schmidt cho $\mathbf{a}_1 = (1, 1, 1, 1)$ và $\mathbf{a}_2 = (1, 2, 3, 4)$. Viết kết quả dưới dạng $A = QR$, trong đó $A$ là ma trận cỡ $4 \times 2$ có các cột $\mathbf{a}_1$ và $\mathbf{a}_2$.
:::

::: exercise exr:orth-angle-functions {level=1}
Dùng tích trong $\langle f, g \rangle = \int_0^1 f g \, dx$.

1. Tìm độ dài của $x$ và $x^2$ và góc giữa chúng.
2. Tìm số $c$ để $x^2 - cx$ trực giao với $x$.
:::

::: exercise exr:orth-complement-compute {level=1}
Tìm một cơ sở của $W^{\perp}$.

1. $W$ là đường thẳng đi qua $(1, 2, 3)$ trong $\mathbb{R}^3$.
2. $W$ là bao tuyến tính của $(1, 0, 1, 0)$ và $(0, 1, 0, 1)$ trong $\mathbb{R}^4$.
3. $W$ là mặt phẳng $x + y + z = 0$ trong $\mathbb{R}^3$.
:::

::: exercise exr:orth-projection-matrix {level=2}
Cho $W$ là mặt phẳng trong $\mathbb{R}^3$ sinh bởi $(1, 0, 1)$ và $(1, 1, 0)$.

1. Tìm ma trận chiếu $P$ lên $W$ bằng @eq:orth-projection-matrix, và kiểm tra rằng $P^2 = P = P^{\mathsf T}$.
2. Tìm một vectơ pháp tuyến $\mathbf{n}$ của $W$ và kiểm tra rằng $I - P = \mathbf{n}\mathbf{n}^{\mathsf T}/(\mathbf{n}^{\mathsf T}\mathbf{n})$.
3. Chứng minh rằng mọi ma trận $P$ với $P^2 = P = P^{\mathsf T}$ là ma trận chiếu lên chính không gian cột $C(P)$ của nó: với mọi $\mathbf{b}$, $P\mathbf{b}$ thuộc $C(P)$ và $\mathbf{b} - P\mathbf{b}$ trực giao với $C(P)$.
:::

::: exercise exr:orth-qr-small {level=2}
Tìm phân tích $A = QR$ của @thm:qr với $A = \begin{bmatrix} 1 & 3 \\ 1 & 1 \\ 1 & 1 \\ 1 & 3 \end{bmatrix}$. Sau đó dùng $R\hat{\mathbf{x}} = Q^{\mathsf T}\mathbf{b}$ để tìm hình chiếu của $\mathbf{b} = (1, 2, 3, 4)$ lên $C(A)$.
:::

::: exercise exr:orth-four-subspaces {level=2}
Cho $A = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 4 & 1 \end{bmatrix}$. Tìm một cơ sở cho mỗi không gian trong bốn không gian con của $A$, và kiểm tra rằng $N(A) = C(A^{\mathsf T})^{\perp}$ và $N(A^{\mathsf T}) = C(A)^{\perp}$. Tách $\mathbf{x} = (1, 1, 1)$ thành $\mathbf{x}_r + \mathbf{x}_n$ với $\mathbf{x}_r$ thuộc không gian hàng và $\mathbf{x}_n$ thuộc không gian null, và kiểm tra rằng $A\mathbf{x} = A\mathbf{x}_r$.
:::

::: exercise exr:orth-parallelogram {level=2}
1. Chứng minh đẳng thức hình bình hành $\lVert \mathbf{u} + \mathbf{v} \rVert^2 + \lVert \mathbf{u} - \mathbf{v} \rVert^2 = 2\lVert \mathbf{u} \rVert^2 + 2\lVert \mathbf{v} \rVert^2$ trong mọi không gian tích trong. Đẳng thức này nói gì về các đường chéo của một hình bình hành?
2. Trên $\mathbb{R}^2$, đặt $\lVert \mathbf{x} \rVert_{\max} = \max(|x_1|, |x_2|)$. Chứng minh rằng không có tích trong nào thỏa mãn $\langle \mathbf{x}, \mathbf{x} \rangle = \lVert \mathbf{x} \rVert_{\max}^2$ với mọi $\mathbf{x}$.
:::

::: exercise exr:orth-reflector-three {level=2}
Cho $\mathbf{x} = (1, 2, 2)$.

1. Tìm vectơ $\mathbf{v}$ và số $\alpha$ mà `Reflector` trả về, và ma trận $H$ của @eq:orth-householder.
2. Kiểm tra rằng $H\mathbf{x} = \alpha\mathbf{e}_1$, rằng $H$ đối xứng và $H^2 = I$.
3. Tính $H(0, 3, 0)$ và kiểm tra rằng độ dài của nó bằng 3.
:::

::: exercise exr:orth-nearest-line {level=2}
Dùng $\langle f, g \rangle = \int_0^1 f g \, dx$. Tìm đa thức $a + bx$ gần $x^2$ nhất, bằng hệ phương trình chuẩn với cơ sở $1, x$. Kiểm tra rằng sai số trực giao với $1$ và với $x$, và tính khoảng cách.
:::

::: exercise exr:orth-complement-proof {level=3 lean=true}
Cho $W$ là một không gian con của không gian tích trong hữu hạn chiều $V$, với số chiều lần lượt là $k$ và $n$.

1. Cho $\mathbf{q}_1, \dots, \mathbf{q}_k$ là một cơ sở trực chuẩn của $W$, được bổ sung thành một cơ sở trực chuẩn $\mathbf{q}_1, \dots, \mathbf{q}_n$ của $V$ theo @cor:orth-basis-exists. Chứng minh rằng $W^{\perp} = \operatorname{span}(\mathbf{q}_{k+1}, \dots, \mathbf{q}_n)$. Suy ra ba khẳng định của @thm:complement với $V$ thay cho $\mathbb{R}^n$.
2. Cho $U$ là một không gian con thứ hai. Chứng minh rằng $(U + W)^{\perp} = U^{\perp} \cap W^{\perp}$ và $(U \cap W)^{\perp} = U^{\perp} + W^{\perp}$.
:::

::: exercise exr:orth-group {level=3 lean=true}
1. Chứng minh lại rằng tích của hai ma trận trực giao cỡ $n \times n$ là ma trận trực giao và $\det Q = \pm 1$ với mọi ma trận trực giao $Q$.
2. Chứng minh rằng một ma trận trực giao đồng thời là tam giác trên thì là ma trận đường chéo, với mỗi phần tử đường chéo bằng $1$ hoặc $-1$.
3. Dùng phần 2 để chứng minh theo cách thứ hai tính duy nhất trong @thm:qr với $A$ vuông: từ $Q_1R_1 = Q_2R_2$, hãy xét $Q_2^{\mathsf T}Q_1 = R_2R_1^{-1}$.
:::

::: exercise exr:orth-legendre {level=3}
Trên các đa thức bậc không quá 3, dùng $\langle p, q \rangle = \int_{-1}^{1} p q \, dx$.

1. Áp dụng quá trình Gram-Schmidt cho $1, x, x^2, x^3$, nhưng bỏ qua bước co giãn về độ dài 1. Chứng minh rằng bạn nhận được $1$, $x$, $x^2 - \tfrac13$ và $x^3 - \tfrac35 x$.
2. Co giãn mỗi đa thức sao cho giá trị của nó tại $x = 1$ bằng 1. Đó là các đa thức Legendre $P_0, \dots, P_3$.
3. Giải thích vì sao với tích trong này, mỗi lũy thừa lẻ của $x$ trực giao với mỗi lũy thừa chẵn, và điều đó giảm một nửa khối lượng tính toán ở phần 1 như thế nào.
:::

::: exercise exr:orth-reorthogonalize {level=3 compute=true}
Viết một hàm chạy Gram-Schmidt cổ điển với một lượt thứ hai: sau khi tính $\mathbf{v}_j$ như trong @alg:gram-schmidt, hãy trừ đi hình chiếu của nó lên $\mathbf{q}_1, \dots, \mathbf{q}_{j-1}$ thêm một lần nữa trước khi co giãn. Đo $\lVert Q^{\mathsf T}Q - I \rVert$ với các ma trận Hilbert cấp 6, 8, 10 và 12 cho Gram-Schmidt cổ điển, Gram-Schmidt cải biên và hàm của bạn. Giải thích kết quả bằng lập luận của @sec:householder.
:::

::: exercise exr:orth-householder-count {level=4 compute=true source=householder1958}
1. Đếm số phép nhân và phép cộng ở các bước 3 đến 5 của @alg:householder-qr với một ma trận cỡ $m \times n$, và chứng minh rằng tổng xấp xỉ $2mn^2 - \tfrac23 n^3$.
2. Đếm số phép tính của @alg:gram-schmidt theo cùng cách, rồi so sánh.
3. Thêm một bộ đếm vào các hàm Go `Householder` và `Modified`, chạy chúng trên các ma trận ngẫu nhiên với $m = 2n$ và $m = n$ cho một vài cỡ, và so sánh số đếm với các công thức của bạn. Bài báo của Householder so sánh phương pháp của ông với phép khử theo cùng cách này.
:::

::: exercise exr:orth-cartan-dieudonne {level=4 source=gallier2011}
Chứng minh rằng mọi ma trận trực giao $Q$ cỡ $n \times n$ là tích của không quá $n$ phép phản xạ Householder, trong đó tích của không phép phản xạ nào được hiểu là $I$. Suy ra $\det Q = 1$ khi và chỉ khi số phép phản xạ là chẵn. Đây là định lý Cartan-Dieudonné cho $\mathbb{R}^n$.
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao điểm của một mặt phẳng gần nhất với một điểm nằm phía trên nó là chân đường vuông góc. Dùng một tờ giấy làm mặt phẳng, một cây bút làm sai số, và định lý Pythagoras.
- Cùng một người bạn, hãy thảo luận xem hai hàm số trực giao nghĩa là gì. Vẽ $1$ và $x - \tfrac12$ trên $[0, 1]$ và chỉ ra chỗ các diện tích triệt tiêu nhau, rồi thử với $\sin x$ và $\cos x$ trên $[-\pi, \pi]$.
- Hãy giải thích vì sao một máy tính tính được $A = QR$ một cách chính xác sẽ không cần quan tâm nó dùng Gram-Schmidt hay phép phản xạ, và vì sao một máy tính thực thì cần quan tâm.
- Một dự án nhỏ: viết một chương trình chạy Gram-Schmidt trên các cột của một ma trận do bạn nhập vào, và in ra $Q$, $R$ và $\lVert Q^{\mathsf T}Q - I \rVert$. Thử nó trên các ma trận Hilbert của @sec:cost và trên một ma trận có các phần tử ngẫu nhiên, rồi cho người khác thấy sự khác biệt.
