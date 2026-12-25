---
title: Phép đẳng cự như ánh xạ afin
source: content/G2-classical-geometry/02-plane-isometries/03-ipl-affine.md
source_hash: "2e99e4b7"
translator: agent
reviewed_by: ""
---

Các ánh xạ $x \mapsto Ax + b$, với một ma trận $A$ và một vectơ $b$, là các ánh xạ afin của mặt phẳng; Chương 5 nghiên cứu chúng. Bây giờ ta chứng tỏ rằng mỗi phép đẳng cự là một ánh xạ như vậy, với một ma trận trực giao $A$.

::: theorem thm:ipl-affine (Phép đẳng cự là ánh xạ afin)
Một ánh xạ $f \colon \mathbb{R}^2 \to \mathbb{R}^2$ là một phép đẳng cự khi và chỉ khi $f(x) = Ax + b$ với một [[orthogonal-matrix|ma trận trực giao]] $A$ và một vectơ $b$. Cặp $(A, b)$ là duy nhất: $b = f(O)$, và các cột của $A$ là $f(1, 0) - b$ và $f(0, 1) - b$.
:::

::: proof
Nếu $A$ trực giao thì $\lVert (Ax + b) - (Ay + b) \rVert = \lVert A(x - y) \rVert = \lVert x - y \rVert$, nên $x \mapsto Ax + b$ là một phép đẳng cự.

Ngược lại, cho $f$ là một phép đẳng cự, cho $b = f(O)$ và $g(x) = f(x) - b$. Khi đó $g$ là một phép đẳng cự với $g(O) = O$, nên $\lVert g(x) \rVert = \lVert x \rVert$ với mỗi $x$. Từ
$$\lVert g(x) - g(y) \rVert^2 = \lVert g(x) \rVert^2 - 2\, g(x) \cdot g(y) + \lVert g(y) \rVert^2$$
và cùng phương trình đó khi không có $g$, ta được $g(x) \cdot g(y) = x \cdot y$. Cho $\mathbf{e}_1 = (1, 0)$ và $\mathbf{e}_2 = (0, 1)$. Các vectơ $g(\mathbf{e}_1)$ và $g(\mathbf{e}_2)$ trực chuẩn, nên ma trận $A$ có các cột này là trực giao. Các tọa độ của $g(x)$ trong cơ sở này là $g(x) \cdot g(\mathbf{e}_i) = x \cdot \mathbf{e}_i = x_i$. Vậy $g(x) = x_1 g(\mathbf{e}_1) + x_2 g(\mathbf{e}_2) = Ax$, và $f(x) = Ax + b$. Các công thức cho $b$ và cho các cột chứng tỏ rằng cặp này là duy nhất.
:::

::: lean thm:ipl-affine
:::

Trong chứng minh, tích vô hướng đã làm phần việc chính. Năm 1932, Stanisław Mazur và Stanisław Ulam chứng minh rằng một phép đẳng cự từ một không gian định chuẩn thực lên một không gian định chuẩn thực khác là afin, mà hoàn toàn không cần tích vô hướng [@mazurulam1932].

::: definition def:ipl-orthogonal-group (Các nhóm trực giao)
**Nhóm trực giao** $O(2)$ là tập các ma trận trực giao $2 \times 2$, với phép nhân ma trận. **Nhóm trực giao đặc biệt** $SO(2)$ là nhóm con của nó gồm các ma trận có định thức $1$.
:::

::: lean def:ipl-orthogonal-group
:::

Đây là các nhóm: tích của hai ma trận trực giao là trực giao, và nghịch đảo của $A$ là $A^{\mathsf{T}}$. Vì $\det(A^{\mathsf{T}} A) = 1$, định thức của một ma trận trực giao là $1$ hoặc $-1$. Với một góc $\varphi$, cho
$$S_\varphi = \begin{pmatrix} \cos 2\varphi & \sin 2\varphi \\ \sin 2\varphi & -\cos 2\varphi \end{pmatrix}.$$

::: proposition prop:ipl-o2 (Các phần tử của O(2))
Mỗi phần tử của $SO(2)$ là một ma trận quay $R_\theta$. Mỗi phần tử của $O(2)$ có định thức $-1$ là một ma trận $S_\varphi$, và $x \mapsto S_\varphi x$ là phép phản xạ qua đường thẳng đi qua $O$ có phương $(\cos\varphi, \sin\varphi)$.
:::

::: proof
Cột thứ nhất của một ma trận trực giao $A$ là một vectơ đơn vị $(\cos\theta, \sin\theta)$. Cột thứ hai là một vectơ đơn vị vuông góc với nó, nên nó là $(-\sin\theta, \cos\theta)$ hoặc $(\sin\theta, -\cos\theta)$. Trong trường hợp thứ nhất $A = R_\theta$ và $\det A = 1$. Trong trường hợp thứ hai $\det A = -1$ và $A = S_\varphi$ với $\varphi = \theta/2$. Cho $\mathbf{u} = (\cos\varphi, \sin\varphi)$ và $\mathbf{n} = (-\sin\varphi, \cos\varphi)$. Các công thức nhân đôi cho $S_\varphi \mathbf{u} = \mathbf{u}$ và $S_\varphi \mathbf{n} = -\mathbf{n}$. Phép phản xạ qua đường thẳng đi qua $O$ có phương $\mathbf{u}$ cũng tác động như vậy lên $\mathbf{u}$ và $\mathbf{n}$, nên hai ánh xạ tuyến tính trùng nhau.
:::

::: lean prop:ipl-o2
:::

::: definition def:ipl-euclidean-group (Nhóm Euclid)
**Nhóm Euclid** $E(2)$ là tập các phép đẳng cự của mặt phẳng, với phép hợp làm phép nhân.
:::

::: lean def:ipl-euclidean-group
:::

Theo @thm:ipl-three-reflections, mỗi phép đẳng cự có một nghịch đảo là một phép đẳng cự, nên $E(2)$ là một nhóm. Với @thm:ipl-affine, ta viết một phần tử của $E(2)$ dưới dạng một cặp $(A, b)$. Hợp của $x \mapsto A'x + b'$ rồi đến $x \mapsto Ax + b$ là $x \mapsto AA'x + (Ab' + b)$, nên
$$(A, b)(A', b') = (AA', Ab' + b).$$
Đây là quy tắc của [[semidirect-product|tích nửa trực tiếp]] trong A3.

::: proposition prop:ipl-semidirect (E(2) như một tích nửa trực tiếp) {lean="none: thư viện này chưa phát biểu kết quả này"}
Các phép tịnh tiến tạo thành một nhóm con chuẩn tắc $T$ của $E(2)$, đẳng cấu với $\mathbb{R}^2$. Các phép đẳng cự giữ nguyên $O$ tạo thành một nhóm con đẳng cấu với $O(2)$. Nhóm $E(2)$ là tích nửa trực tiếp $\mathbb{R}^2 \rtimes O(2)$, trong đó $A$ tác động lên $\mathbb{R}^2$ bởi $\mathbf{v} \mapsto A\mathbf{v}$.
:::

::: proof
Ánh xạ $(A, b) \mapsto A$ là một đồng cấu từ $E(2)$ lên $O(2)$, theo quy tắc nhân. Hạt nhân của nó là tập các cặp $(I, b)$, tức các phép tịnh tiến, nên $T$ chuẩn tắc. Các cặp $(A, 0)$ tạo thành một nhóm con chỉ gặp $T$ tại phần tử đơn vị. Mỗi cặp là một tích $(A, b) = (I, b)(A, 0)$. Theo @thm:sdp-internal-semidirect, $E(2)$ là tích nửa trực tiếp của $T$ với nhóm con này, với tác động $(A, 0)(I, \mathbf{v})(A, 0)^{-1} = (I, A\mathbf{v})$.
:::

Định thức của $A$ chia các phép đẳng cự thành hai loại.

::: definition def:ipl-direct (Phép đẳng cự thuận và nghịch)
Một phép đẳng cự $x \mapsto Ax + b$ là một **phép đẳng cự thuận** khi $\det A = 1$, và là một **phép đẳng cự nghịch** khi $\det A = -1$.
:::

::: lean def:ipl-direct
:::

Một phép tịnh tiến và một phép quay là thuận. Một phép phản xạ là nghịch: trong chứng minh của @prop:ipl-reflection-facts, phần tuyến tính của nó là một ma trận Householder $I - 2\mathbf{n}\mathbf{n}^{\mathsf{T}}$, có định thức $-1$. Một phép đẳng cự thuận giữ nguyên hướng của mỗi tam giác, và một phép đẳng cự nghịch đảo ngược nó, như trong @fig:ipl-opening.

::: corollary cor:ipl-orientation (Đếm các phép phản xạ) {lean="none: thư viện này chưa phát biểu kết quả này"}
Một tích của $k$ phép phản xạ là thuận khi $k$ chẵn và nghịch khi $k$ lẻ. Vậy không phép đẳng cự nào vừa là tích của một số chẵn vừa là tích của một số lẻ phép phản xạ.
:::

::: proof
Ánh xạ $(A, b) \mapsto \det A$ là một đồng cấu từ $E(2)$ lên $\{1, -1\}$, và nó biến mỗi phép phản xạ thành $-1$.
:::

Đặc biệt, một phép phản xạ không bao giờ là tích của hai phép phản xạ, và một phép quay không bao giờ là tích của một hay ba phép phản xạ.

::: check chk:ipl-affine
1. Viết phép quay $\rho_{P, \pi/2}$ quanh $P = (1, 2)$ dưới dạng $x \mapsto Ax + b$.
2. Ma trận có các hàng $(3/5, 4/5)$ và $(4/5, -3/5)$ có thuộc $SO(2)$ không? Nếu không, hãy tìm đường thẳng gương của nó.
3. Tính tích $(R_{\pi/2}, (1, 0))(I, (0, 1))$ trong $E(2)$.
:::
