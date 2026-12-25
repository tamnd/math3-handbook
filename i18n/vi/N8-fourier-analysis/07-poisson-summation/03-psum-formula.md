---
title: "Công thức tổng Poisson"
source: content/N8-fourier-analysis/07-poisson-summation/03-psum-formula.md
source_hash: "e575987a"
translator: agent
reviewed_by: ""
---

Tuần hoàn hóa $f_{\mathrm{per}}$ có các hệ số $\hat f(k)$. Nếu chuỗi Fourier của nó hội tụ tới nó tại mọi điểm, thì ta có thể tính cả hai tại $x = 0$.

::: theorem thm:psum-poisson (Công thức tổng Poisson)
Cho $f$ liên tục trên $\mathbb{R}$, và cho $C, \delta > 0$ sao cho với mọi $x$ và $\xi$ thực
$$ |f(x)| \le \frac{C}{(1 + |x|)^{1 + \delta}} \quad \text{và} \quad |\hat f(\xi)| \le \frac{C}{(1 + |\xi|)^{1 + \delta}} . $$ {#eq:psum-decay}
Khi đó với mọi $x \in \mathbb{R}$
$$ \sum_{n \in \mathbb{Z}} f(x + n) = \sum_{k \in \mathbb{Z}} \hat f(k) \, e^{2\pi i k x} , $$ {#eq:psum-poisson}
và cả hai chuỗi hội tụ tuyệt đối. Nói riêng,
$$ \sum_{n \in \mathbb{Z}} f(n) = \sum_{k \in \mathbb{Z}} \hat f(k) . $$ {#eq:psum-poisson-zero}
Điều này đúng với mọi $f \in \mathcal{S}(\mathbb{R})$.
:::

::: proof
Cận thứ nhất làm cho $f$ khả tích. Theo @prop:psum-periodization-coefficients vế trái của @eq:psum-poisson hội tụ tuyệt đối tới một hàm liên tục $f_{\mathrm{per}}$, với các hệ số $\hat f(k)$. Theo cận thứ hai $\sum_k |\hat f(k)| < \infty$. Vậy @thm:fser-absolute-convergence áp dụng được cho hàm liên tục $f_{\mathrm{per}}$: chuỗi Fourier của nó hội tụ đều tới nó. Đây là @eq:psum-poisson, và $x = 0$ cho @eq:psum-poisson-zero.

Nếu $f \in \mathcal{S}(\mathbb{R})$, thì $\hat f \in \mathcal{S}(\mathbb{R})$ theo @thm:ftr-schwartz-invariant, và cả hai hàm thỏa mãn @eq:psum-decay với $\delta = 1$.
:::

::: lean thm:psum-poisson
:::

Đẳng thức @eq:psum-poisson là **công thức tổng Poisson**. Trường hợp hàm Gauss là sự kiện mà N5 đã phát biểu cho hàm theta của nó, và Mục 7.4 trở lại với nó.

::: proposition prop:psum-coth (Một tổng của Mục 3.4) {lean="none: Mathlib has the series of the cotangent but not this sum in terms of coth"}
$$ \sum_{n \in \mathbb{Z}} \frac{1}{1 + n^2} = \pi \coth \pi = 3.1533481\ldots $$ {#eq:psum-coth}
Vậy hằng số $C_1$ của @thm:ltwo-sobolev-embedding với $s = 1$ là $(\pi \coth \pi)^{1/2} = 1.7757669\ldots$
:::

::: proof
Hàm $f(x) = \frac{1}{1 + x^2}$ liên tục với $f(x) \le \frac{2}{(1 + |x|)^2}$, và $\hat f(\xi) = \pi e^{-2\pi|\xi|}$ theo @ex:ftr-four. Vậy @eq:psum-poisson-zero áp dụng được, và chuỗi hình học $\sum_k \pi e^{-2\pi|k|}$ đã được tính tổng trong Mục 7.1. Mục 3.4 có $C_1^2 = \sum_n \frac{1}{1 + n^2}$.
:::

## Một hàm mà công thức sai

Không có sự giảm @eq:psum-decay thì công thức có thể sai, ngay cả khi $f$ liên tục, khả tích và cả hai chuỗi hội tụ tuyệt đối.

::: example ex:psum-failure (Cả hai tổng hội tụ, và chúng khác nhau)
Chọn các điểm $x_j \in (0, 1)$, $j \in \mathbb{Z}$, tăng từ $0$ đến $1$: cho $x_j = 2^{j-1}$ với $j \le 0$ và $x_j = 1 - 2^{-j-1}$ với $j \ge 0$. Cho $T_j$ là hàm lều trên $[0, 1]$ với $T_j(x_j) = 1$, triệt tiêu bên ngoài $(x_{j-1}, x_{j+1})$ và tuyến tính giữa các điểm kề nhau. Trên $(0, 1)$ các hàm lều có tổng bằng $1$. Đặt hàm lều thứ $j$ lên khoảng $[j, j + 1]$: cho $f(x) = T_j(x - j)$ với $j \le x \le j + 1$. Mỗi $T_j$ triệt tiêu gần $0$ và gần $1$, nên $f$ liên tục trên $\mathbb{R}$, với $f(n) = 0$ cho mọi số nguyên $n$. Ngoài ra $f \ge 0$ và $\int f = \sum_j \int_0^1 T_j = 1$. Với $0 < x < 1$, $f_{\mathrm{per}}(x) = \sum_j T_j(x) = 1$. Theo @prop:psum-periodization-coefficients, $\hat f(0) = 1$ và $\hat f(k) = 0$ với $k \ne 0$. Vậy $\sum_n f(n) = 0$ và $\sum_k \hat f(k) = 1$. Các bướu của $f$ có chiều cao $1$ dù chúng ở xa đến đâu, nên cận thứ nhất của @eq:psum-decay không đúng.
:::

@exr:psum-poisson-variation đưa ra một điều kiện đủ khác, với một giả thiết về $f'$ thay cho cận của $\hat f$.

## Công thức hình thang

Cho $f$ thỏa mãn @eq:psum-decay và cho $h > 0$. Hàm $g(x) = h f(hx)$ cũng thỏa mãn các cận như vậy, và $\hat g(\xi) = \hat f(\xi/h)$ theo @prop:ftr-rules. Vậy
$$ h \sum_{n \in \mathbb{Z}} f(nh) = \sum_{k \in \mathbb{Z}} \hat f\Big( \frac kh \Big) = \int_{-\infty}^{\infty} f(x) \, dx + \sum_{k \ne 0} \hat f\Big( \frac kh \Big) . $$ {#eq:psum-trapezoid}
Vế trái là tổng hình thang với bước $h$ trên cả đường thẳng. Sai số của nó là một tổng các giá trị của $\hat f$ tại $\pm\frac1h, \pm\frac2h, \dots$, và nó nhỏ khi $\hat f$ giảm nhanh. Với $f(x) = e^{-\pi x^2}$ sai số là $2 e^{-\pi/h^2} + 2 e^{-4\pi/h^2} + \cdots$: với $h = \frac12$ nó là $7.0 \cdot 10^{-6}$, và với $h = \frac14$ nó là $3 \cdot 10^{-22}$. Đây là độ chính xác mà các Mục 5.4 và 5.7 đã quan sát. Để có biến đổi tại $\xi$, áp dụng @eq:psum-trapezoid cho $f(x) e^{-2\pi i x\xi}$, với các số hạng sai số là $\hat f(\xi + \frac kh)$.

Với $f(x) = e^{-|x|}$ sai số là $\sum_{k \ne 0} \frac{2h^2}{h^2 + 4\pi^2 k^2}$, gần bằng $\frac{4h^2}{4\pi^2} \cdot \frac{\pi^2}{6} = \frac{h^2}{6}$, như trong @exr:ftr-trapezoid. Góc nhọn tại $0$ làm cho $\hat f$ chỉ giảm như $\xi^{-2}$.

## Các dàn trong $\mathbb{R}^n$

Với một ma trận thực khả nghịch cỡ $n \times n$ là $A$, tập $L = A\mathbb{Z}^n$ gồm các tổ hợp nguyên của các cột của $A$ là một [[period-lattice|dàn]] trong $\mathbb{R}^n$. Ô $A[0, 1)^n$ của nó có thể tích $\operatorname{vol}(L) = |\det A|$. Nếu $A\mathbb{Z}^n = B\mathbb{Z}^n$, thì $A^{-1}B$ và nghịch đảo $B^{-1}A$ của nó có các phần tử nguyên. Định thức của chúng là các số nguyên có tích $1$, nên $|\det A| = |\det B|$, và $\operatorname{vol}(L)$ chỉ phụ thuộc vào $L$.

::: definition def:psum-lattice-dual (Dàn đối ngẫu)
Cho $L$ là một dàn trong $\mathbb{R}^n$. Dàn gọi là **dàn đối ngẫu** của $L$ là
$$ L^* = \{ w \in \mathbb{R}^n : w \cdot v \in \mathbb{Z} \text{ với mọi } v \in L \} . $$ {#eq:psum-lattice-dual}
:::

::: lean def:psum-lattice-dual
:::

Với $L = A\mathbb{Z}^n$ điều kiện đặt lên $w$ là $w \cdot Am = (A^{\mathsf T} w) \cdot m \in \mathbb{Z}$ với mọi $m \in \mathbb{Z}^n$. Điều này nói rằng $A^{\mathsf T} w \in \mathbb{Z}^n$. Vậy
$$ L^* = A^{-\mathsf T} \mathbb{Z}^n, \qquad \operatorname{vol}(L^*) = \frac{1}{\operatorname{vol}(L)}, \qquad (L^*)^* = L . $$ {#eq:psum-dual-matrix}
Các vectơ $w \in L^*$ là các tần số mà sóng $e^{2\pi i w \cdot x}$ không đổi dưới mọi phép tịnh tiến trong $L$.

::: example ex:psum-hexagonal (Dàn lục giác)
Cho $L$ được sinh bởi $(1, 0)$ và $(\frac12, \frac{\sqrt3}{2})$, nên $\operatorname{vol}(L) = \frac{\sqrt3}{2} = 0.8660$. Các cột của $A^{-\mathsf T}$ là $(1, -\frac{1}{\sqrt3})$ và $(0, \frac{2}{\sqrt3})$. Cả hai có độ dài $\frac{2}{\sqrt3} = 1.1547$, và góc giữa chúng là $120^\circ$. Vậy $L^*$ lại là dàn lục giác, lớn hơn theo hệ số $\frac{2}{\sqrt3}$ và quay đi $30^\circ$. @fig:psum-lattice vẽ cả hai.
:::

::: figure fig:psum-lattice {fig=n8-psum-lattice width=0.9}
(a) Dàn lục giác $L$ với một ô có diện tích $0.8660$. (b) Đối ngẫu $L^*$ của nó với một ô có diện tích $1.1547$. Các vectơ ngắn nhất của $L^*$ vuông góc với các hàng của $L$, và độ dài $1.1547$ của chúng là nghịch đảo của khoảng cách $0.8660$ giữa các hàng.
:::

::: theorem thm:psum-lattice (Công thức tổng Poisson cho một dàn) {lean="none: Mathlib has Poisson summation on the line only, not for a lattice in Rn"}
Cho $L$ là một dàn trong $\mathbb{R}^n$. Cho $f$ liên tục trên $\mathbb{R}^n$ với $|f(x)| \le C (1 + |x|)^{-n-\delta}$ và $|\hat f(\xi)| \le C (1 + |\xi|)^{-n-\delta}$ với các $C, \delta > 0$ nào đó. Khi đó với mọi $x \in \mathbb{R}^n$
$$ \sum_{v \in L} f(x + v) = \frac{1}{\operatorname{vol}(L)} \sum_{w \in L^*} \hat f(w) \, e^{2\pi i w \cdot x} , $$ {#eq:psum-lattice}
và cả hai chuỗi hội tụ tuyệt đối. Điều này đúng với mọi $f \in \mathcal{S}(\mathbb{R}^n)$.
:::

::: proof
Trước hết cho $L = \mathbb{Z}^n$. Số các $m \in \mathbb{Z}^n$ với $\max_j |m_j| = r$ không quá một hằng số nhân với $r^{n-1}$, nên $\sum_m (1 + |m|)^{-n-\delta} < \infty$. Như trong @prop:psum-periodization-coefficients, $F(x) = \sum_{m \in \mathbb{Z}^n} f(x + m)$ hội tụ đều trên $[0, 1]^n$ tới một hàm liên tục có chu kỳ $1$ theo mỗi biến, và các hệ số của nó là $\int_{[0, 1]^n} F(x) e^{-2\pi i k \cdot x} \, dx = \hat f(k)$ với $k \in \mathbb{Z}^n$. Chuỗi $G(x) = \sum_k \hat f(k) e^{2\pi i k \cdot x}$ cũng hội tụ đều, theo cận của $\hat f$. Lấy tích phân từng số hạng cho thấy $G$ có cùng các hệ số. Vậy $D = F - G$ liên tục và tuần hoàn, và mọi hệ số của nó bằng $0$. Ta chứng tỏ rằng $D = 0$ bằng quy nạp theo $n$. Với $n = 1$ đây là @thm:fser-uniqueness. Với $n > 1$ viết $x = (x_1, x')$ và cố định $k' \in \mathbb{Z}^{n-1}$. Hàm $x_1 \mapsto \int_{[0, 1]^{n-1}} D(x_1, x') e^{-2\pi i k' \cdot x'} \, dx'$ liên tục và tuần hoàn, và theo định lý Fubini các hệ số của nó là các hệ số của $D$, nên chúng bằng $0$. Theo trường hợp $n = 1$ nó bằng $0$ với mọi $x_1$. Vậy với mỗi $x_1$ cố định mọi hệ số của $D(x_1, \cdot)$ bằng $0$, và $D(x_1, \cdot) = 0$ theo giả thiết quy nạp.

Bây giờ cho $L = A\mathbb{Z}^n$ và $g(y) = f(Ay)$. Theo @prop:ftr-rules, $\hat g(\eta) = |\det A|^{-1} \hat f(A^{-\mathsf T} \eta)$. Vì $|y| \le \lVert A^{-1} \rVert \, |Ay|$, và tương tự với $A^{-\mathsf T}$, các hàm $g$ và $\hat g$ thỏa mãn các cận cùng dạng. Trường hợp thứ nhất, tại $y = A^{-1}x$, cho
$$ \sum_{m \in \mathbb{Z}^n} f(x + Am) = \frac{1}{|\det A|} \sum_{k \in \mathbb{Z}^n} \hat f(A^{-\mathsf T} k) \, e^{2\pi i k \cdot A^{-1} x} . $$
Ở đây $k \cdot A^{-1}x = (A^{-\mathsf T} k) \cdot x$, và $w = A^{-\mathsf T} k$ chạy khắp $L^*$.
:::

Số hạng $w = 0$ ở vế phải là $\int f$ chia cho thể tích của một ô.

::: check chk:psum-formula
1. Cho $f(x) = e^{-\pi x^2}$ và $L = 2\mathbb{Z}$. Viết cả hai vế của @eq:psum-lattice tại $x = 0$, và tính chúng đến năm chữ số thập phân.
2. Lấy $x = \frac12$ trong @eq:psum-poisson. Tổng nào của $f$ được cho bởi $\sum_k (-1)^k \hat f(k)$?
3. Trong @ex:psum-failure chuỗi $\sum_k \hat f(k) e^{2\pi i k x}$ hội tụ với mọi $x$. Với những $x$ nào thì @eq:psum-poisson đúng?
:::
