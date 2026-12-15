---
title: Lời giải
source: content/A2-advanced-linear-algebra/08-complex-inner-products/solutions.md
source_hash: "8ceba457"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cip-first-slot
Một vô hướng rời khỏi vị trí thứ nhất thì bị lấy liên hợp, nên $\langle iu, v \rangle = \overline{i}(2 + i) = -i(2 + i) = 1 - 2i$. Ở vị trí thứ hai nó rời ra mà không đổi: $\langle u, iv \rangle = i(2 + i) = -1 + 2i$. Theo tính đối xứng liên hợp $\langle v, u \rangle = 2 - i$.
:::

::: answer chk:cip-coordinates
$\langle e_1, v \rangle = \frac{1}{\sqrt2}(\overline{1} \cdot 1 + \overline{i} \cdot 0) = \frac{1}{\sqrt2}$, và tương tự $\langle e_2, v \rangle = \frac{1}{\sqrt2}$.
:::

::: answer chk:cip-riesz-c3
Theo @thm:cip-riesz với cơ sở chuẩn tắc, $u = (\overline{2}, \overline{0}, \overline{-i}) = (2, 0, i)$.
:::

::: answer chk:cip-adjoint-scalar
Theo @eq:cip-adjoint-rules, $(3iI)^* = \overline{3i}\,I^* = -3iI$. Tổng quát $(cI)^* = \overline{c}\,I$, nên $(cI)^* = cI$ đúng khi và chỉ khi $c$ là số thực.
:::

::: answer chk:cip-unitary
Có. Các cột là $(1, i)/\sqrt2$ và $(i, 1)/\sqrt2$. Mỗi cột có độ dài 1, và tích trong của chúng là $\frac12(i - i) = 0$. Các trị riêng của nó là $(1 \pm i)/\sqrt2 = e^{\pm i\pi/4}$, nằm trên đường tròn đơn vị.
:::

::: answer chk:cip-self-adjoint
Chỉ ma trận thứ hai. Ở ma trận thứ nhất, hai phần tử đối xứng qua đường chéo là $i$ và $i$, không phải là liên hợp của nhau. Ở ma trận thứ ba, phần tử đường chéo $i$ không phải số thực.
:::

::: answer chk:cip-dft-constant
Vectơ hằng là $\sqrt N\,f_0$, nên các tọa độ của nó trong cơ sở Fourier là $X = (\sqrt N, 0, \dots, 0)$. Một tín hiệu hằng chỉ chứa sóng có tần số 0. Để kiểm tra, $\lVert X \rVert^2 = N = \lVert x \rVert^2$.
:::

## Bài tập

::: solution exr:cip-inner-c2
1. $\langle z, w \rangle = (2 + i)(1 + i) + (-3i) \cdot 1 = (1 + 3i) - 3i = 1$, và $\langle w, z \rangle = \overline{1} = 1$. Tiếp theo $\lVert z \rVert^2 = 5 + 9 = 14$ và $\lVert w \rVert^2 = 2 + 1 = 3$. Cauchy-Schwarz nói rằng $1 \le \sqrt{14}\sqrt3 = \sqrt{42} \approx 6.48$.
2. $\langle iz, w \rangle = \overline{i}\langle z, w \rangle = -i$ và $\langle z, iw \rangle = i\langle z, w \rangle = i$. Hai số này khác nhau, dù $iz$ và $iw$ đến từ cùng một vô hướng.
:::

::: solution exr:cip-conjugate-transpose
$$ A^* = \begin{pmatrix} 1 & 3 \\ -2i & 1 + i \\ 0 & -i \end{pmatrix}, \qquad AA^* = \begin{pmatrix} 5 & 1 + 2i \\ 1 - 2i & 12 \end{pmatrix} . $$
Các phần tử đường chéo là số thực và hai phần tử đối xứng qua đường chéo là liên hợp của nhau, nên $AA^*$ là ma trận Hermite.
:::

::: solution exr:cip-unitary-check
1. Unita. Mỗi cột có bình phương độ dài $\frac14(2 + 2) = 1$, và tích trong của hai cột là $\frac14\left((1 - i)^2 + (1 + i)^2\right) = 0$.
2. Unita. Các cột $(0, i)$ và $(i, 0)$ là vectơ đơn vị với tích trong bằng 0.
3. Unita. Các cột $(1, i)/\sqrt2$ và $(1, -i)/\sqrt2$ có tích trong $\frac12(1 - 1) = 0$.
4. Không unita. Cột thứ hai $(1, 1)$ có độ dài $\sqrt2$.

Ma trận ở phần 2 có đa thức đặc trưng $\lambda^2 - i^2 = \lambda^2 + 1$, nên các trị riêng của nó là $i$ và $-i$, cả hai đều có môđun 1.
:::

::: solution exr:cip-orthonormal-coords
Mỗi vectơ có độ dài 1, và $\langle e_1, e_2 \rangle = \frac12(i - i) = 0$. Các tọa độ là
$$ \langle e_1, v \rangle = \tfrac{1}{\sqrt2}\left(3 - i(1 + i)\right) = \tfrac{4 - i}{\sqrt2}, \qquad \langle e_2, v \rangle = \tfrac{1}{\sqrt2}\left(-3i + 1 + i\right) = \tfrac{1 - 2i}{\sqrt2} . $$
Parseval: $\frac{17}{2} + \frac52 = 11 = 9 + 2 = \lVert v \rVert^2$.
:::

::: solution exr:cip-adjoint-poly
1. $\lVert e_1 \rVert^2 = 1$, $\lVert e_2 \rVert^2 = 3\int_0^1 (2x - 1)^2\,dx = 3 \cdot \frac13 = 1$, và $\langle e_1, e_2 \rangle = \sqrt3\int_0^1 (2x - 1)\,dx = 0$.
2. $De_1 = 0$ và $De_2 = 2\sqrt3 = 2\sqrt3\,e_1$. Vậy $D$ có ma trận $\begin{pmatrix} 0 & 2\sqrt3 \\ 0 & 0 \end{pmatrix}$, và $D^*$ có ma trận là chuyển vị liên hợp của nó, $\begin{pmatrix} 0 & 0 \\ 2\sqrt3 & 0 \end{pmatrix}$. Do đó $D^*1 = 2\sqrt3\,e_2 = 12x - 6$.
3. Với $p = a + bx$, $\langle 1, Dp \rangle = \int_0^1 b\,dx = b$, và $\langle 12x - 6, p \rangle = \int_0^1 (12x - 6)(a + bx)\,dx = 6a + 4b - 6a - 3b = b$.
4. Tích phân từng phần để lại số hạng $\overline{p(1)}q(1) - \overline{p(0)}q(0)$, bằng 0 với các hàm tuần hoàn nhưng không bằng 0 ở đây. Thật vậy $-D1 = 0$ trong khi $D^*1 \neq 0$.
:::

::: solution exr:cip-hermitian-skew
1. Theo @eq:cip-adjoint-rules, $(A^*A)^* = A^*(A^*)^* = A^*A$, và tương tự $(AA^*)^* = AA^*$. Ngoài ra $(A - A^*)^* = A^* - A = -(A - A^*)$.
2. $T^* = \begin{pmatrix} -i & 0 \\ 2 & 1 \end{pmatrix}$, nên $A = \frac12(T + T^*) = \begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix}$ và $B = \frac{1}{2i}(T - T^*) = \begin{pmatrix} 1 & -i \\ i & 0 \end{pmatrix}$. Kiểm tra: $A + iB = \begin{pmatrix} i & 2 \\ 0 & 1 \end{pmatrix}$.
3. $A^* = -A$ cho $\overline{a_{kk}} = -a_{kk}$, nên $2\operatorname{Re} a_{kk} = a_{kk} + \overline{a_{kk}} = 0$.
:::

::: solution exr:cip-dft-four
Với $N = 4$ cơ sở Fourier là $f_0 = \frac12(1, 1, 1, 1)$, $f_1 = \frac12(1, i, -1, -i)$, $f_2 = \frac12(1, -1, 1, -1)$ và $f_3 = \frac12(1, -i, -1, i)$.

1. $X = \frac12(1, 1, 1, 1)$. Mỗi $f_k$ có phần tử đầu tiên là $\frac12$, nên vectơ này chứa mọi sóng như nhau.
2. $X_k = \frac12(-i)^k$, nên $X = \frac12(1, -i, -1, i)$. Dịch tín hiệu đi một bước thì $X_k$ được nhân với $\omega^{-k} = (-i)^k$.
3. Vectơ này là $2f_2$, nên $X = (0, 0, 2, 0)$.
4. Vectơ này là $2f_1$, nên $X = (0, 2, 0, 0)$.

Trong mỗi trường hợp $\lVert X \rVert = \lVert x \rVert$. Hàm `DFT` của gói `fourier` cho cùng các con số.
:::

::: solution exr:cip-riesz-functional
1. $u = (1, 1 - i, i)$, liên hợp của các hệ số. Theo Cauchy-Schwarz $|\varphi(z)| = |\langle u, z \rangle| \le \lVert u \rVert = \sqrt{1 + 2 + 1} = 2$ với $z$ đơn vị, dấu bằng xảy ra tại $z = u/2$.
2. Các điều kiện là $\langle u, 1 \rangle = 1$ và $\langle u, x \rangle = 1$. Với $u = a + bx$ chúng trở thành $a + \frac{b}{2} = 1$ và $\frac{a}{2} + \frac{b}{3} = 1$, nên $a = -2$, $b = 6$, và $u = 6x - 2$. Phép đổi biến $t = 1 - x$ biến $p(1)$ thành $q(0)$ với $q(x) = p(1 - x)$, và biến $4 - 6x$ thành $4 - 6(1 - t) = 6t - 2$.
:::

::: solution exr:cip-gram-schmidt-c3
$q_1 = (1, 0, i)/\sqrt2$. Khi đó $r_{12} = \langle q_1, a_2 \rangle = i/\sqrt2$ và $w_2 = a_2 - r_{12}q_1 = (\frac{i}{2}, 1, \frac12)$, có độ dài $\sqrt{3/2}$, nên $q_2 = (i, 2, 1)/\sqrt6$. Tiếp theo $r_{13} = \langle q_1, a_3 \rangle = -i/\sqrt2$ và $r_{23} = \langle q_2, a_3 \rangle = 1/\sqrt6$, nên $w_3 = (0, 0, 1) + \frac{i}{2}(1, 0, i) - \frac16(i, 2, 1) = \frac13(i, -1, 1)$, có độ dài $1/\sqrt3$, và $q_3 = (i, -1, 1)/\sqrt3$. Vậy
$$ Q = \begin{pmatrix} 1/\sqrt2 & i/\sqrt6 & i/\sqrt3 \\ 0 & 2/\sqrt6 & -1/\sqrt3 \\ i/\sqrt2 & 1/\sqrt6 & 1/\sqrt3 \end{pmatrix}, \qquad R = \begin{pmatrix} \sqrt2 & i/\sqrt2 & -i/\sqrt2 \\ 0 & \sqrt{3/2} & 1/\sqrt6 \\ 0 & 0 & 1/\sqrt3 \end{pmatrix} . $$
:::

::: solution exr:cip-parallelogram
1. Theo @eq:cip-expand, $\lVert u \pm v \rVert^2 = \lVert u \rVert^2 \pm 2\operatorname{Re}\langle u, v \rangle + \lVert v \rVert^2$. Cộng hai phương trình lại.
2. $\lVert u + v \rVert_\infty = \lVert u - v \rVert_\infty = 1$, nên vế trái bằng 2, trong khi vế phải bằng $2 + 2 = 4$. Theo phần 1, không có tích trong Hermite nào cho độ dài này.
:::

::: hint exr:cip-polarization-real
1. Khai triển $\lVert u \pm v \rVert^2 = \lVert u \rVert^2 \pm 2\langle u, v \rangle + \lVert v \rVert^2$ rồi trừ.
2. Trên $\mathbb{C}$ cùng phép trừ đó để lại $4\operatorname{Re}\langle u, v \rangle$ theo @eq:cip-expand. Ngoài ra $\langle iu, v \rangle = -i\langle u, v \rangle$, và $\operatorname{Re}(-ia) = \operatorname{Im} a$.
3. $\langle u, v \rangle = \operatorname{Re}\langle u, v \rangle + i\operatorname{Re}\langle iu, v \rangle$. Áp dụng phần 2 cho cả hai phần thực và so sánh với bốn số hạng của @prop:cip-polarization.
:::

::: hint exr:cip-kernel-range
1. Áp dụng phương trình thứ nhất cho $T^*$, với $(T^*)^* = T$: $\ker T = (\operatorname{range} T^*)^{\perp}$. Lấy phần bù trực giao và dùng $(U^{\perp})^{\perp} = U$ trong trường hợp hữu hạn chiều.
2. $\ker T = \{0\}$ khi và chỉ khi $(\ker T)^{\perp} = V$.
3. Nếu $T^*Tv = 0$ thì $0 = \langle v, T^*Tv \rangle = \langle Tv, Tv \rangle$. Sau đó dùng định lý hạng và số khuyết cho $T$ và cho $T^*T$, hai ánh xạ có cùng miền xác định.
:::

::: hint exr:cip-gram-psd
1. $G_{kj} = \langle v_k, v_j \rangle = \overline{\langle v_j, v_k \rangle}$.
2. $c^*Gc = \sum_{j,k} \overline{c_j}\,\langle v_j, v_k \rangle\,c_k = \langle \sum_j c_jv_j, \sum_k c_kv_k \rangle$ theo các quy tắc của hai vị trí.
3. Nếu $Gc = 0$ thì $c^*Gc = 0$, nên $\sum c_jv_j = 0$. Nếu $\sum c_kv_k = 0$ thì $(Gc)_j = \langle v_j, \sum_k c_kv_k \rangle = 0$.
4. $\det G = \lVert v_1 \rVert^2\lVert v_2 \rVert^2 - |\langle v_1, v_2 \rangle|^2$.
:::

::: hint exr:cip-unitary-hermitian
1. Vì $v - Pv$ trực giao với $U$, $\langle Pu, v \rangle = \langle Pu, Pv \rangle = \langle u, Pv \rangle$. Với $P^2 = P$, $U_P^*U_P = (2P - I)^2 = 4P - 4P + I = I$. Ánh xạ $U_P$ giữ nguyên mỗi vectơ của $U$ và gửi mỗi vectơ của $U^{\perp}$ tới vectơ đối của nó: nó là phép phản xạ qua $U$.
2. $S^2 = S^*S = I$, và $Sv = \lambda v$ cho $\lambda^2 = 1$. Khi đó $P^2 = \frac14(S^2 + 2S + I) = P$ và $P^* = P$, nên $\langle Pu, v - Pv \rangle = \langle u, Pv - P^2v \rangle = 0$: vectơ $v - Pv$ trực giao với ảnh của $P$.
:::

::: hint exr:cip-convolution
1. Trong $\sqrt N\,Z_k = \sum_j \omega^{-jk}\sum_m x_my_{j-m}$, đặt $l = j - m$ theo môđun $N$ và dùng $\omega^{-jk} = \omega^{-mk}\omega^{-lk}$. Tổng kép tách thành $\sqrt N X_k$ nhân với $\sqrt N Y_k$.
2. $(Cf_k)_j = \frac{1}{\sqrt N}\sum_l c_l\,\omega^{(j - l)k} = \left(\sum_l c_l\omega^{-lk}\right) f_k(j)$. Vậy $f_k$ là một vectơ riêng với trị riêng $\sum_l c_l\omega^{-lk}$, bằng $\sqrt N$ nhân với biến đổi của $c$ tại $k$. Nói cách khác, $U^*CU$ là ma trận chéo.
3. So sánh hai vế với sai số trong khoảng $10^{-12}$.
:::

::: hint exr:cip-numerical-range
Cho $M$ là bao tuyến tính của $u$ và $v$, và cho $S$ là thu hẹp của $PT$ lên $M$, với $P$ là phép chiếu trực giao lên $M$. Khi đó $W(S)$ nằm trong $W(T)$ và chứa $\alpha$ và $\beta$, nên chỉ cần xét trường hợp số chiều 2. Chọn một cơ sở trực chuẩn của $M$ có vectơ đầu tiên là một vectơ riêng của $S$. Khi đó $S$ có ma trận $\begin{pmatrix} \lambda_1 & c \\ 0 & \lambda_2 \end{pmatrix}$. Vì $W(aS + bI) = aW(S) + b$, bạn có thể dời $\lambda_1$ về 0 và $\lambda_2$ về 1, hoặc về 0 khi $\lambda_1 = \lambda_2$. Với $x = (\cos t, e^{is}\sin t)$ hãy tính $\langle x, Sx \rangle$, và chứng minh rằng các giá trị lấp đầy một hình elip với tiêu điểm $\lambda_1$ và $\lambda_2$ và trục nhỏ $|c|$, như trong @fig:cip-cartesian. Một hình elip đặc là lồi. Đây là con đường của Toeplitz [@toeplitz1918] và Hausdorff [@hausdorff1919].
:::

::: hint exr:cip-fft
1. Tách $X_k = \frac{1}{\sqrt N}\sum_j \omega^{-jk}x_j$ thành các số hạng với $j = 2m$ và $j = 2m + 1$. Dùng $\omega^2 = e^{2\pi i/(N/2)}$, và $\omega^{-(k + N/2)} = -\omega^{-k}$, với $\sqrt{N} = \sqrt2\sqrt{N/2}$.
2. Nếu $M(N)$ đếm số phép nhân thì $M(N) = 2M(N/2) + N/2$, nên $M(2^p) = \frac{p}{2}2^p$.
3. Gói `fourier` thực hiện phép tách mà không có các hệ số $1/\sqrt2$ và nhân với $1/\sqrt N$ một lần ở cuối:

```go file=examples/A2/fourier/fourier.go region=fft
n := len(x)
if n == 1 {
    return []complex128{x[0]}
}
if n%2 != 0 {
    panic("fourier: FFT needs a power of 2")
}
even, odd := make([]complex128, n/2), make([]complex128, n/2)
for j := 0; j < n/2; j++ {
    even[j], odd[j] = x[2*j], x[2*j+1]
}
e, o := fft(even), fft(odd)
y := make([]complex128, n)
for k := 0; k < n/2; k++ {
    t := cmplx.Rect(1, -2*math.Pi*float64(k)/float64(n)) * o[k]
    y[k], y[k+n/2] = e[k]+t, e[k]-t
}
return y
```

Số đếm $N^2$ so với $\frac12N\log_2 N$ dự đoán mức lợi gần 200 lần với $N = 1024$.
:::
