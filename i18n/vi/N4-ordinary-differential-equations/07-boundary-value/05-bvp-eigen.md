---
title: "Bài toán trị riêng y'' + λy = 0"
source: content/N4-ordinary-differential-equations/07-boundary-value/05-bvp-eigen.md
source_hash: "8e529323"
translator: agent
reviewed_by: ""
---

Một sợi dây độ dài $L$ với hai đầu cố định dao động theo các mode: các hình dạng $y(t)$ giữ nguyên dáng của chúng và chỉ thay đổi độ lớn theo thời gian. Mỗi mode là nghiệm của $y'' + \lambda y = 0$ với $y(0) = y(L) = 0$, trong đó $\lambda$ gắn với tần số. Một nghiệm khác không như vậy chỉ tồn tại với những $\lambda$ đặc biệt. Mục này tìm chúng với ba loại điều kiện.

## Trị riêng và hàm riêng

::: definition def:bvp-eigenvalue (Bài toán trị riêng)
Cho $L y = y'' + p y' + q y$ với các điều kiện thuần nhất $B_1 y = B_2 y = 0$ trên $[a, b]$. **Bài toán trị riêng** hỏi về các số $\lambda$ sao cho
$$ L y + \lambda y = 0 , \qquad B_1 y = B_2 y = 0 $$ {#eq:bvp-eigen-problem}
có một nghiệm $y \ne 0$. Một số $\lambda$ như vậy là một trị riêng của bài toán, và một hàm $y$ như vậy là một hàm riêng ứng với $\lambda$.
:::

::: lean def:bvp-eigenvalue
:::

Với $L y = y''$, bài toán là $-y'' = \lambda y$. Toán tử $y \mapsto -y''$ trên các hàm thỏa các điều kiện đóng vai trò của một ma trận, và định nghĩa là định nghĩa [[eigenvalue|trị riêng]] trong A1, với các hàm thay cho các vectơ. Theo @thm:bvp-alternative, $\lambda$ là một trị riêng khi và chỉ khi bài toán $L y + \lambda y = g$ với các điều kiện này rơi vào trường hợp thứ hai. Vậy các trị riêng là các giá trị của $\lambda$ mà với chúng nghiệm của bài toán biên không duy nhất.

::: proposition prop:bvp-dirichlet-eigen (Các trị riêng của $-y'' = \lambda y$)
Trên $[0, L]$, các trị riêng thực và các hàm riêng của $-y'' = \lambda y$ như sau.

1. Điều kiện Dirichlet $y(0) = y(L) = 0$: $\lambda_n = \big( \frac{n\pi}{L} \big)^2$ với $n \ge 1$, với các hàm riêng $\sin \frac{n\pi t}{L}$.
2. Điều kiện Neumann $y'(0) = y'(L) = 0$: $\lambda_n = \big( \frac{n\pi}{L} \big)^2$ với $n \ge 0$, với các hàm riêng $\cos \frac{n\pi t}{L}$.
3. Điều kiện tuần hoàn $y(0) = y(L)$, $y'(0) = y'(L)$: $\lambda_n = \big( \frac{2n\pi}{L} \big)^2$ với $n \ge 0$. Với $n = 0$ các hàm riêng là các hằng số, và với $n \ge 1$ chúng là mọi hàm $c_1 \cos \frac{2n\pi t}{L} + c_2 \sin \frac{2n\pi t}{L}$ với $(c_1, c_2) \ne (0, 0)$.

Trong mỗi trường hợp, các hàm riêng là duy nhất sai khác một thừa số hằng, trừ trường hợp tuần hoàn với $n \ge 1$, khi chúng tạo thành một không gian có số chiều $2$ bỏ đi hàm không.
:::

::: proof
Trước hết, $\lambda \ge 0$. Cho $y \ne 0$ là nghiệm của $-y'' = \lambda y$ với một trong ba điều kiện. Nhân với $y$ và lấy tích phân từng phần:
$$ \lambda \int_0^L y^2 \, dt = -\int_0^L y'' y \, dt = \int_0^L y'^2 \, dt - \big[ y' y \big]_0^L . $$
Số hạng biên bằng $0$ trong mỗi trường hợp: trong trường hợp thứ nhất $y$ triệt tiêu tại hai đầu, trong trường hợp thứ hai $y'$ triệt tiêu, và trong trường hợp thứ ba các giá trị tại $0$ và $L$ bằng nhau. Vậy $\lambda = \int y'^2 / \int y^2 \ge 0$. Nếu $\lambda = 0$, thì $y' = 0$ và $y$ là một hằng số, hằng số này thỏa các điều kiện Neumann và tuần hoàn nhưng không thỏa các điều kiện Dirichlet trừ khi nó bằng $0$.

Bây giờ cho $\lambda = \mu^2$ với $\mu > 0$, nên $y = c_1 \cos \mu t + c_2 \sin \mu t$ và $y' = \mu (-c_1 \sin \mu t + c_2 \cos \mu t)$. Với điều kiện Dirichlet, $y(0) = 0$ cho $c_1 = 0$, và $y(L) = c_2 \sin \mu L = 0$ với $c_2 \ne 0$ đòi hỏi $\mu L = n\pi$. Với điều kiện Neumann, $y'(0) = 0$ cho $c_2 = 0$, và $y'(L) = -c_1 \mu \sin \mu L = 0$ đòi hỏi $\mu L = n \pi$. Với điều kiện tuần hoàn, hai phương trình là
$$ c_1 (\cos \mu L - 1) + c_2 \sin \mu L = 0 , \qquad -c_1 \sin \mu L + c_2 (\cos \mu L - 1) = 0 . $$
Định thức của hệ này là $(\cos \mu L - 1)^2 + \sin^2 \mu L = 2 - 2 \cos \mu L$. Nó bằng $0$ khi và chỉ khi $\mu L = 2n\pi$, và khi đó cả bốn hệ số đều bằng $0$, nên mọi cặp $(c_1, c_2)$ đều là nghiệm.
:::

::: lean prop:bvp-dirichlet-eigen
:::

Cùng phép lấy tích phân từng phần đó với liên hợp phức $\bar y$ thay cho $y$ chỉ ra rằng không có trị riêng phức nào khác. Với bài toán Dirichlet, hàm riêng $\sin \frac{n\pi t}{L}$ có đúng $n - 1$ không điểm bên trong khoảng, như @fig:bvp-eigenfunctions cho thấy với $L = 1$. Chương 8 chứng minh cách đếm này cho các phương trình tổng quát bằng các phương pháp của Sturm. Với sợi dây, $\lambda_n = (n\pi / L)^2$ cho các tần số bằng $n$ lần tần số thấp nhất: các họa âm của một sợi dây là các bội nguyên của âm cơ bản, khác với các họa âm của mặt trống trong Chương 6.

::: figure fig:bvp-eigenfunctions {fig=n4-bvp-eigenfunctions width=1.0}
Các hàm riêng $\sin n\pi t$ của $-y'' = \lambda y$ trên $[0, 1]$ với $y(0) = y(1) = 0$, với $n = 1$ (nét liền), $2$ (nét đứt), $3$ (nét chấm) và $4$ (nét gạch chấm). Các trị riêng là $\pi^2$, $4\pi^2$, $9\pi^2$ và $16\pi^2$. Hàm thứ $n$ có $n - 1$ không điểm bên trong khoảng.
:::

## Tính trực giao

Các hàm riêng ứng với các trị riêng khác nhau thì trực giao. Cho $-y'' = \lambda y$ và $-z'' = \mu z$ với các điều kiện Dirichlet. Theo @eq:bvp-green-identity với $L y = y''$,
$$ (\lambda - \mu) \int_0^L y z \, dt = \int_0^L \big( -y'' z + y z'' \big) \, dt = 0 , $$
nên $\int_0^L y z \, dt = 0$ khi $\lambda \ne \mu$. Điều tương tự đúng với các điều kiện Neumann và tuần hoàn, nơi số hạng biên của @eq:bvp-lagrange cũng triệt tiêu. Với $L = 1$, điều này cho
$$ \int_0^1 \sin (n\pi t) \sin (m\pi t) \, dt = \begin{cases} 0 , & n \ne m , \\ \frac12 , & n = m , \end{cases} $$ {#eq:bvp-sine-orthogonal}
trong đó trường hợp $n = m$ suy ra từ $\sin^2 x = \frac12 (1 - \cos 2x)$. Các hàm $\sqrt{2} \sin n\pi t$ tạo thành một tập trực chuẩn đối với tích trong $\langle f, g \rangle = \int_0^1 f g \, dt$ của A2.

## Cái nhìn đầu tiên về chuỗi Fourier

Nếu một hàm $f$ trên $[0, 1]$ là một tổng $f(t) = \sum_{n \ge 1} b_n \sin n\pi t$ hội tụ đều, thì nhân với $\sin m\pi t$, lấy tích phân từng số hạng và dùng @eq:bvp-sine-orthogonal cho
$$ b_n = 2 \int_0^1 f(t) \sin n\pi t \, dt . $$ {#eq:bvp-sine-coefficient}
Đây là chuỗi Fourier sin của $f$, khai triển của $f$ theo các hàm riêng của bài toán Dirichlet. Bài toán Neumann cho chuỗi cosin, và bài toán tuần hoàn trên $[0, 2\pi]$ cho chuỗi đầy đủ $\frac{a_0}{2} + \sum_n (a_n \cos nt + b_n \sin nt)$.

::: example ex:bvp-sine-series (Chuỗi sin của parabol)
Cho $f(t) = t (1 - t)$. Lấy tích phân từng phần hai lần trong @eq:bvp-sine-coefficient cho
$$ b_n = \frac{4 \big( 1 - (-1)^n \big)}{n^3 \pi^3} , $$
bằng $\frac{8}{n^3 \pi^3}$ với $n$ lẻ và $0$ với $n$ chẵn. Vậy chuỗi là
$$ \frac{8}{\pi^3} \Big( \sin \pi t + \frac{\sin 3\pi t}{27} + \frac{\sin 5\pi t}{125} + \cdots \Big) . $$
Các số hạng của nó có độ lớn không quá $\frac{8}{\pi^3 n^3}$, nên nó hội tụ đều trên $[0, 1]$. Ngay số hạng đầu tiên $\frac{8}{\pi^3} \sin \pi t$ đã sai khác $f$ ít hơn $0.011$.
:::

Việc chuỗi hội tụ tới $f$, chứ không tới một hàm khác, là một phát biểu về tính đầy đủ: không có hàm liên tục khác không nào trực giao với mọi $\sin n\pi t$. Chương 8 chứng minh điều này cho các hàm riêng của mỗi bài toán Sturm-Liouville chính quy. @exr:bvp-fourier-tent dùng nó tại $t = \frac12$.

Các hàm riêng giải được các bài toán biên. Nếu $g = \sum_n g_n \sin n\pi t$, thì $-y'' = g$ với $y(0) = y(1) = 0$ có nghiệm $y = \sum_n \frac{g_n}{n^2 \pi^2} \sin n\pi t$, vì $-y''$ nhân số hạng thứ $n$ với $n^2 \pi^2$. Theo ngôn ngữ của @sec:bvp-green, toán tử $\mathcal{G}$ với nhân @eq:bvp-green-tent thỏa
$$ \int_0^1 G_0(t, s) \sin (n\pi s) \, ds = \frac{1}{n^2 \pi^2} \sin n\pi t . $$ {#eq:bvp-green-eigen}
Vậy $\sin n\pi t$ là một hàm riêng của toán tử compact đối xứng $\mathcal{G}$ với trị riêng $1 / \lambda_n$. Các trị riêng $\lambda_n$ tăng ra vô cùng, trong khi các trị riêng $1/\lambda_n$ của $\mathcal{G}$ dần tới $0$, như các trị riêng của một toán tử compact phải thế. Chương 8 suy ra sự tồn tại của trị riêng và tính đầy đủ của các hàm riêng từ toán tử này.

::: check chk:bvp-eigen
1. Tìm các trị riêng và hàm riêng của $-y'' = \lambda y$ trên $[0, 2]$ với $y(0) = y(2) = 0$.
2. Tìm các trị riêng và hàm riêng của $-y'' = \lambda y$ trên $[0, 1]$ với $y(0) = 0$ và $y'(1) = 0$.
3. Tính hệ số $b_1$ của chuỗi sin của $f = 1$ trên $[0, 1]$.
:::
