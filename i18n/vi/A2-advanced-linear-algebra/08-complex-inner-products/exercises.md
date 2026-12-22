---
title: Bài tập
source: content/A2-advanced-linear-algebra/08-complex-inner-products/exercises.md
source_hash: "3514605b"
translator: agent
reviewed_by: ""
---

::: exercise exr:cip-inner-c2 {level=1}
Cho $z = (2 - i, 3i)$ và $w = (1 + i, 1)$ trong $\mathbb{C}^2$.

1. Tính $\langle z, w \rangle$, $\langle w, z \rangle$, $\lVert z \rVert$ và $\lVert w \rVert$, rồi kiểm tra bất đẳng thức Cauchy-Schwarz.
2. Tính $\langle iz, w \rangle$ và $\langle z, iw \rangle$, rồi so sánh với phần 1.
:::

::: exercise exr:cip-conjugate-transpose {level=1}
Cho $A = \begin{pmatrix} 1 & 2i & 0 \\ 3 & 1 - i & i \end{pmatrix}$. Tìm $A^*$, tính $AA^*$, và kiểm tra rằng $AA^*$ là ma trận Hermite.
:::

::: exercise exr:cip-unitary-check {level=1}
Ma trận nào trong các ma trận sau là unita? Dùng phép kiểm tra 6 của @thm:cip-unitary-equivalent.

1. $\frac12\begin{pmatrix} 1 + i & 1 - i \\ 1 - i & 1 + i \end{pmatrix}$
2. $\begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix}$
3. $\frac{1}{\sqrt2}\begin{pmatrix} 1 & 1 \\ i & -i \end{pmatrix}$
4. $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$

Với ma trận ở phần 2, tìm các trị riêng và kiểm tra rằng chúng nằm trên đường tròn đơn vị.
:::

::: exercise exr:cip-orthonormal-coords {level=1}
Chứng minh rằng $e_1 = (1, i)/\sqrt2$ và $e_2 = (i, 1)/\sqrt2$ lập thành một cơ sở trực chuẩn của $\mathbb{C}^2$. Tìm các tọa độ của $v = (3, 1 + i)$ bằng hai tích trong, kiểm tra đẳng thức Parseval @eq:cip-parseval, và dựng lại $v$ từ các tọa độ của nó.
:::

::: exercise exr:cip-adjoint-poly {level=2}
Cho $V$ là không gian các đa thức $a + bx$ với hệ số phức, với $\langle p, q \rangle = \int_0^1 \overline{p(x)}\,q(x)\,dx$, và cho $Dp = p'$.

1. Kiểm tra rằng $e_1 = 1$ và $e_2 = \sqrt3\,(2x - 1)$ lập thành một cơ sở trực chuẩn của $V$.
2. Tìm ma trận của $D$ trong cơ sở này, rồi ma trận của $D^*$, và đa thức $D^*1$.
3. Kiểm tra đáp số của bạn: $\langle D^*1, p \rangle = \langle 1, Dp \rangle$ với mọi $p$ trong $V$.
4. @ex:cip-derivative đã tìm được $D^* = -D$ trên các đa thức lượng giác. Giải thích vì sao điều này sai ở đây.
:::

::: exercise exr:cip-hermitian-skew {level=2}
1. Chứng minh rằng $A^*A$ và $AA^*$ là ma trận Hermite với mọi ma trận phức $A$, và $A - A^*$ là phản Hermite.
2. Tìm phân tích Descartes $T = A + iB$ của $T = \begin{pmatrix} i & 2 \\ 0 & 1 \end{pmatrix}$.
3. Chứng minh rằng các phần tử đường chéo của một ma trận phản Hermite nằm trên trục ảo.
:::

::: exercise exr:cip-dft-four {level=2 compute=true}
Tìm biến đổi Fourier rời rạc cấp 4 của mỗi vectơ sau, và giải thích mỗi đáp số bằng cơ sở Fourier $f_0, f_1, f_2, f_3$.

1. $(1, 0, 0, 0)$
2. $(0, 1, 0, 0)$
3. $(1, -1, 1, -1)$
4. $(1, i, -1, -i)$
:::

::: exercise exr:cip-riesz-functional {level=2}
1. Tìm vectơ Riesz $u$ của phiếm hàm $\varphi(z) = z_1 + (1 + i)z_2 - iz_3$ trên $\mathbb{C}^3$. Tìm giá trị lớn nhất của $|\varphi(z)|$ trên các vectơ đơn vị $z$, và một vectơ đơn vị tại đó giá trị này đạt được.
2. Trên không gian của @exr:cip-adjoint-poly, tìm vectơ Riesz của $\varphi(p) = p(1)$. Liên hệ nó với @ex:cip-riesz-poly qua phép đổi biến $x \mapsto 1 - x$.
:::

::: exercise exr:cip-gram-schmidt-c3 {level=2 compute=true}
Chạy @alg:cip-gram-schmidt bằng tay trên $a_1 = (1, 0, i)$, $a_2 = (i, 1, 0)$ và $a_3 = (0, 0, 1)$. Viết kết quả dưới dạng $A = QR$, kiểm tra $Q^*Q = I$, và kiểm tra các con số của bạn bằng hàm `GramSchmidt` của gói `cqr`.
:::

::: exercise exr:cip-parallelogram {level=2}
1. Chứng minh quy tắc hình bình hành $\lVert u + v \rVert^2 + \lVert u - v \rVert^2 = 2\lVert u \rVert^2 + 2\lVert v \rVert^2$ trong một không gian tích trong phức.
2. Trên $\mathbb{C}^2$ đặt $\lVert z \rVert_\infty = \max(|z_1|, |z_2|)$. Chứng minh rằng quy tắc hình bình hành sai với $u = (1, 0)$ và $v = (0, 1)$. Giải thích vì sao không có tích trong Hermite nào có $\lVert \cdot \rVert_\infty$ làm độ dài.
:::

::: exercise exr:cip-polarization-real {level=3 lean=true}
1. Trong một không gian tích trong thực, chứng minh $\langle u, v \rangle = \frac14\left(\lVert u + v \rVert^2 - \lVert u - v \rVert^2\right)$.
2. Trong một không gian tích trong phức, chứng minh rằng cùng vế phải đó bằng $\operatorname{Re}\langle u, v \rangle$, và $\operatorname{Im}\langle u, v \rangle = \operatorname{Re}\langle iu, v \rangle$.
3. Dùng phần 2 để đưa ra một chứng minh thứ hai cho @prop:cip-polarization.
:::

::: lean exr:cip-polarization-real
:::

::: exercise exr:cip-kernel-range {level=3 lean=true}
Cho $T : V \to W$ là một ánh xạ tuyến tính giữa các không gian tích trong phức hữu hạn chiều.

1. Chứng minh $\operatorname{range} T^* = (\ker T)^{\perp}$ từ phương trình thứ nhất của @eq:cip-kernel-range.
2. Chứng minh rằng $T$ đơn ánh khi và chỉ khi $T^*$ toàn ánh.
3. Chứng minh rằng $\ker T^*T = \ker T$, rồi suy ra $T^*T$ và $T$ có cùng hạng.
:::

::: lean exr:cip-kernel-range
:::

::: exercise exr:cip-gram-psd {level=3}
Cho $v_1, \dots, v_m$ là các vectơ của một không gian tích trong phức, và cho $G$ là ma trận cỡ $m \times m$ với các phần tử $G_{jk} = \langle v_j, v_k \rangle$, ma trận Gram của danh sách đó.

1. Chứng minh rằng $G$ là ma trận Hermite.
2. Chứng minh rằng $c^*Gc = \lVert c_1v_1 + \dots + c_mv_m \rVert^2$ với mọi $c$ trong $\mathbb{C}^m$, nên $c^*Gc \ge 0$.
3. Chứng minh rằng $G$ khả nghịch khi và chỉ khi $v_1, \dots, v_m$ độc lập tuyến tính.
4. Với $m = 2$, chứng minh rằng $\det G \ge 0$ chính là bất đẳng thức Cauchy-Schwarz.
:::

::: exercise exr:cip-unitary-hermitian {level=3}
1. Cho $P$ là phép chiếu trực giao lên một không gian con $U$ của $V$. Chứng minh rằng $P^* = P$ và $U_P = 2P - I$ vừa unita vừa tự liên hợp. Mô tả $U_P$ bằng lời.
2. Ngược lại, cho $S$ vừa unita vừa tự liên hợp. Chứng minh rằng $S^2 = I$, các trị riêng của $S$ nằm trong số $1$ và $-1$, và $P = (S + I)/2$ là một phép chiếu trực giao.
:::

::: exercise exr:cip-convolution {level=3 compute=true}
Với $x$ và $y$ trong $\mathbb{C}^N$, tích chập vòng là vectơ $x \ast y$ với các phần tử $(x \ast y)_j = \sum_{m=0}^{N-1} x_m\,y_{(j - m) \bmod N}$.

1. Cho $X$, $Y$ và $Z$ là các biến đổi Fourier rời rạc của $x$, $y$ và $x \ast y$. Chứng minh rằng $Z_k = \sqrt N\,X_kY_k$.
2. Một ma trận tuần hoàn $C$ có các phần tử $C_{jm} = c_{(j - m) \bmod N}$, nên $Cy = c \ast y$. Suy ra mỗi vectơ Fourier $f_k$ là một vectơ riêng của $C$, và tìm trị riêng tương ứng.
3. Kiểm tra phần 1 bằng Go với hàm `DFT` cho các vectơ ngẫu nhiên cấp 16.
:::

::: exercise exr:cip-numerical-range {level=4 source=toeplitz1918}
Chứng minh định lý của Toeplitz [@toeplitz1918] và Hausdorff [@hausdorff1919]: miền giá trị số $W(T)$ của một toán tử $T$ trên một không gian tích trong phức hữu hạn chiều là lồi. Lấy hai điểm $\alpha = \langle u, Tu \rangle$ và $\beta = \langle v, Tv \rangle$ của $W(T)$, với các vectơ đơn vị $u$ và $v$, và chứng minh rằng đoạn thẳng từ $\alpha$ đến $\beta$ nằm trong $W(T)$.
:::

::: exercise exr:cip-fft {level=4 compute=true source=cooley1965}
Cho $N$ chẵn, và cho $E$ và $O$ là các biến đổi Fourier rời rạc unita cấp $N/2$ của các vectơ $(x_0, x_2, \dots, x_{N-2})$ và $(x_1, x_3, \dots, x_{N-1})$.

1. Chứng minh rằng với $0 \le k < N/2$, với $\omega = e^{2\pi i/N}$,
$$ X_k = \frac{E_k + \omega^{-k}O_k}{\sqrt2}, \qquad X_{k + N/2} = \frac{E_k - \omega^{-k}O_k}{\sqrt2} . $$
2. Dùng phần 1 lặp đi lặp lại để tính biến đổi cấp $N = 2^p$ với khoảng $N\log_2 N$ phép nhân phức.
3. Viết phương pháp này bằng Go, kiểm tra nó với `DFT` cho $N$ tới 1024, và so sánh thời gian chạy.
:::

## Cùng trao đổi

- Giải thích cho một người bạn, bằng vectơ $(1, i)$, vì sao tích vô hướng của A1 không đo được độ dài phức.
- Thảo luận vì sao toán tử liên hợp cần một tích trong, còn ánh xạ đối ngẫu của Chương 3 thì không.
- Một dự án nhỏ: lấy biến đổi Fourier rời rạc của một đoạn âm thanh ngắn bằng gói `fourier`, giữ lại một phần mười số hệ số lớn nhất, rồi biến đổi ngược lại. Dùng @eq:cip-parseval để giải thích bạn mất gì.
