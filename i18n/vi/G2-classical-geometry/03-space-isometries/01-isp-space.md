---
title: Các phép đẳng cự của không gian
source: content/G2-classical-geometry/03-space-isometries/01-isp-space.md
source_hash: "b2dd9d73"
translator: agent
reviewed_by: ""
---

Hãy vặn một con vít bằng tua vít. Mỗi điểm của con vít vừa đi vòng quanh trục vừa di chuyển dọc theo trục, và con vít không đổi hình dạng. Chuyển động này không có bản tương ứng trong mặt phẳng. Trong mục này ta tìm mọi phép đẳng cự của không gian, và phép xoắn vít là một trong các loại mới.

Một [phép đẳng cự của không gian]{.idx} là một ánh xạ $f \colon \mathbb{R}^3 \to \mathbb{R}^3$ với $|f(x) f(y)| = |xy|$ cho mọi điểm $x$ và $y$, trong đó $|xy| = \lVert x - y \rVert$. Định nghĩa này là định nghĩa của @def:ipl-isometry với $\mathbb{R}^3$ thay cho $\mathbb{R}^2$. Ta viết $E^3$ cho $\mathbb{R}^3$ với khoảng cách này.

::: definition def:isp-orthogonal (Các nhóm trực giao của không gian)
$O(3)$ là nhóm các ma trận trực giao cỡ $3 \times 3$, và $SO(3)$ là nhóm con của nó gồm các ma trận có định thức $1$. $E(3)$ là nhóm các phép đẳng cự của không gian.
:::

::: lean def:isp-orthogonal
:::

Một ma trận trực giao $A$ có $A^{\mathsf{T}} A = I$, nên $(\det A)^2 = 1$ và $\det A = \pm 1$.

::: proposition prop:isp-affine (Các phép đẳng cự của không gian là afin)
Một ánh xạ $f \colon \mathbb{R}^3 \to \mathbb{R}^3$ là một phép đẳng cự khi và chỉ khi $f(x) = Ax + b$ với một ma trận $A$ thuộc $O(3)$ và một vectơ $b$. Cặp $(A, b)$ là duy nhất.
:::

::: proof
Một ánh xạ $x \mapsto Ax + b$ với $A$ trực giao giữ nguyên khoảng cách, vì $\lVert Ax - Ay \rVert = \lVert A(x - y) \rVert = \lVert x - y \rVert$.

Ngược lại, cho $f$ là một phép đẳng cự, đặt $b = f(0)$ và $g(x) = f(x) - b$. Khi đó $g$ là một phép đẳng cự với $g(0) = 0$, nên $\lVert g(x) \rVert = \lVert x \rVert$ với mỗi $x$. Từ
$$\lVert x - y \rVert^2 = \lVert x \rVert^2 - 2\, x \cdot y + \lVert y \rVert^2$$
và cùng đẳng thức đó cho $g(x)$ và $g(y)$ ta được $g(x) \cdot g(y) = x \cdot y$. Vậy $g(\mathbf{e}_1)$, $g(\mathbf{e}_2)$, $g(\mathbf{e}_3)$ trực chuẩn. Gọi $A$ là ma trận trực giao có các cột này, và đặt $h = A^{\mathsf{T}} g$. Khi đó $h$ giữ nguyên tích vô hướng và giữ cố định mỗi $\mathbf{e}_i$, nên $h(x) \cdot \mathbf{e}_i = h(x) \cdot h(\mathbf{e}_i) = x \cdot \mathbf{e}_i$ với mỗi $i$. Các tọa độ của $h(x)$ và $x$ trùng nhau, nên $h(x) = x$ và $f(x) = Ax + b$. Vectơ $b$ là $f(0)$, và các cột của $A$ là $f(\mathbf{e}_i) - b$, nên cặp này là duy nhất.
:::

::: lean prop:isp-affine
:::

Vậy quy tắc $(A, b)(A', b') = (AA', Ab' + b)$ của Chương 2 cũng đúng trong không gian, và $E(3)$ là tích nửa trực tiếp của các phép tịnh tiến và $O(3)$. Một phép đẳng cự là thuận khi $\det A = 1$ và nghịch khi $\det A = -1$, như trong @def:ipl-direct.

## Phép phản xạ qua mặt phẳng

Cho $\Pi$ là một mặt phẳng, $P$ là một điểm của $\Pi$ và $\mathbf{n}$ là một vectơ pháp tuyến đơn vị của $\Pi$. Phép phản xạ qua $\Pi$ là
$$\sigma_\Pi(x) = x - 2 \big( (x - P) \cdot \mathbf{n} \big) \mathbf{n}.$$
Phần tuyến tính của nó là ma trận Householder $I - 2 \mathbf{n} \mathbf{n}^{\mathsf{T}}$ của A1 (@def:householder-reflection), với định thức $-1$. Chứng minh của @prop:ipl-reflection-facts dùng được nguyên văn. Ánh xạ $\sigma_\Pi$ là một phép đẳng cự nghịch, nó giữ cố định đúng các điểm của $\Pi$, và $\sigma_\Pi \sigma_\Pi = \mathrm{id}$. Nếu $P \ne Q$, các điểm với $|xP| = |xQ|$ tạo thành một mặt phẳng, mặt phẳng trung trực của $PQ$, và phép phản xạ qua nó đổi chỗ $P$ và $Q$.

::: theorem thm:isp-four-reflections (Định lý bốn phép phản xạ) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Mỗi phép đẳng cự của không gian là tích của nhiều nhất bốn phép phản xạ qua các mặt phẳng.
:::

::: proof
Cho $f$ là một phép đẳng cự, và đặt $p_0 = 0$, $p_1 = \mathbf{e}_1$, $p_2 = \mathbf{e}_2$, $p_3 = \mathbf{e}_3$. Đặt $g_0 = f$. Lần lượt với $k = 0, 1, 2, 3$, nếu $g_k(p_k) = p_k$ thì đặt $r_k = \mathrm{id}$. Nếu không, gọi $r_k$ là phép phản xạ qua mặt phẳng trung trực của $g_k(p_k)$ và $p_k$. Đặt $g_{k+1} = r_k g_k$.

Ta chứng minh bằng quy nạp rằng $g_{k+1}$ giữ cố định $p_0, \ldots, p_k$. Giả sử $g_k$ giữ cố định $p_j$ với mỗi $j < k$. Khi đó $|p_j\, g_k(p_k)| = |g_k(p_j)\, g_k(p_k)| = |p_j p_k|$, nên $p_j$ cách đều $g_k(p_k)$ và $p_k$. Nó nằm trên gương của $r_k$, và $r_k$ giữ cố định nó. Ngoài ra $r_k$ đưa $g_k(p_k)$ đến $p_k$. Vậy $g_{k+1}$ giữ cố định $p_0, \ldots, p_k$.

Bây giờ $g_4 = r_3 r_2 r_1 r_0 f$ giữ cố định $0$ và ba vectơ cơ sở. Theo @prop:isp-affine nó là $x \mapsto Ax + b$ với $b = g_4(0) = 0$ và $A \mathbf{e}_i = \mathbf{e}_i$, nên nó là ánh xạ đồng nhất. Do đó $f = r_0 r_1 r_2 r_3$.
:::

Chứng minh cho thấy bốn phép phản xạ là đủ vì bốn điểm không cùng nằm trên một mặt phẳng xác định một phép đẳng cự. Hai phép đẳng cự trùng nhau trên bốn điểm như vậy thì bằng nhau, và chứng minh cũng như trên.

Tích của $k$ phép phản xạ có định thức $(-1)^k$. Vậy một phép đẳng cự thuận là tích của $0$, $2$ hoặc $4$ phép phản xạ, và một phép đẳng cự nghịch là tích của $1$ hoặc $3$ phép phản xạ. @sec:isp-rotations cho thấy một số phép đẳng cự thuận cần đủ cả bốn.

## Các loại phép đẳng cự

Cho $\ell$ là một đường thẳng với vectơ chỉ phương đơn vị $\mathbf{u}$, và cho $P$ là một điểm của $\ell$. [Phép quay quanh đường thẳng]{.idx} $\ell$ một góc $\theta$ giữ cố định mỗi điểm của $\ell$. Trong mỗi mặt phẳng vuông góc với $\ell$, nó quay các điểm một góc $\theta$ quanh giao điểm của mặt phẳng đó với $\ell$, ngược chiều kim đồng hồ khi nhìn từ đầu mút của $\mathbf{u}$. Trong một cơ sở trực chuẩn $\mathbf{v}, \mathbf{w}, \mathbf{u}$ với $\mathbf{v} \times \mathbf{w} = \mathbf{u}$, nó là $x \mapsto P + R_{\mathbf{u}, \theta}(x - P)$, trong đó ánh xạ tuyến tính $R_{\mathbf{u}, \theta}$ có ma trận
$$\begin{pmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{pmatrix}.$$
Ma trận này trực giao với định thức $1$, và ta cũng viết $R_{\mathbf{u}, \theta}$ cho ma trận của cùng ánh xạ đó trong cơ sở chính tắc. Phép quay một góc $\theta$ quanh $\mathbf{u}$ là phép quay một góc $-\theta$ quanh $-\mathbf{u}$.

::: definition def:isp-screw (Phép xoắn vít)
Một **phép xoắn vít** là một phép quay quanh một đường thẳng $\ell$ một góc $\theta \ne 0$, tiếp theo là một phép tịnh tiến theo một vectơ $\mathbf{t} \ne 0$ song song với $\ell$. Đường thẳng $\ell$ là trục của nó.
:::

::: lean def:isp-screw
:::

::: definition def:isp-rotary-reflection (Phép quay phản xạ)
Một **phép quay phản xạ** là một phép quay quanh một đường thẳng $\ell$ một góc $\theta \ne 0$, tiếp theo là phép phản xạ qua một mặt phẳng $\Pi$ vuông góc với $\ell$. Phép quay phản xạ với $\theta = \pi$ là **phép đối xứng tâm** qua điểm $C$ nơi $\ell$ cắt $\Pi$, tức là ánh xạ $x \mapsto 2C - x$.
:::

::: lean def:isp-rotary-reflection
:::

Trong định nghĩa thứ hai hai ánh xạ giao hoán với nhau, và phép quay với phép tịnh tiến trong định nghĩa thứ nhất cũng vậy. Với phép đối xứng tâm, lấy $C = 0$ và $\ell$ là trục $z$: phép quay một góc $\pi$ là $(x, y, z) \mapsto (-x, -y, z)$, và sau đó phép phản xạ qua mặt phẳng $xy$ cho $(-x, -y, -z)$.

Một [phép đối xứng trượt]{.idx sub="trong không gian"} của không gian là phép phản xạ qua một mặt phẳng $\Pi$ tiếp theo là một phép tịnh tiến theo một vectơ $\mathbf{t} \ne 0$ song song với $\Pi$. @fig:isp-screw cho thấy một phép xoắn vít và các lũy thừa của nó. Hình quay một góc $\theta$ và leo lên một đoạn $\mathbf{t}$ ở mỗi bước, nên các đỉnh của nó nằm trên các đường xoắn ốc quanh trục.

::: figure fig:isp-screw {fig=g2-isp-screw width=0.5}
Một tam giác và các ảnh của nó qua các lũy thừa $s, s^2, \ldots, s^6$ của một phép xoắn vít $s$. Ở đây $s$ quay một góc $\pi/3$ quanh trục thẳng đứng $\ell$ và leo lên một bước cố định. Đường cong màu xám là đường xoắn ốc của một đỉnh.
:::

@thm:isp-classification ở cuối mục sau cho thấy danh sách này là đầy đủ. Một phép đẳng cự thuận của không gian là ánh xạ đồng nhất, một phép tịnh tiến, một phép quay hoặc một phép xoắn vít. Một phép đẳng cự nghịch là một phép phản xạ, một phép đối xứng trượt hoặc một phép quay phản xạ.

::: check chk:isp-space
1. Tìm công thức của phép phản xạ qua mặt phẳng $x + y + z = 3$.
2. Ánh xạ $(x, y, z) \mapsto (y, x, z)$ là thuận hay nghịch? Gọi tên nó.
3. Tìm phép đối xứng tâm qua $C = (1, 2, 3)$, và viết nó thành một phép quay phản xạ.
:::
