---
title: "Sóng"
source: content/N9-partial-differential-equations/11-fourier-fundamental/03-pfs-wave.md
source_hash: "378855d4"
translator: agent
reviewed_by: ""
---

## Ba nhân với cùng một biến đổi

Với toán tử sóng $\Box = \partial_t^2 - \Delta$ (tốc độ $1$), ta lấy biến đổi theo $x$. Nghiệm của $u_{tt} = \Delta u$ với $u = 0$ và $u_t = h$ tại $t = 0$ có $\hat u(\xi, t) = S_t(\xi) \hat h(\xi)$, với thừa số của @eq:fpde-wave-factors,
$$ S_t(\xi) = \frac{\sin(2\pi t|\xi|)}{2\pi|\xi|} \quad (\xi \ne 0) , \qquad S_t(0) = t . $$ {#eq:pfs-wave-factor}
Một cú đẩy tại điểm $0$ là $h = \delta$ với $\hat h = 1$. Vậy tác động của nó tại thời điểm $t$ là biến đổi ngược của $S_t$. Hàm $S_t$ không khả tích, ngay cả khi $n = 1$, nên ta không thể áp dụng công thức nghịch đảo và phải đoán biến đổi ngược. Các công thức của Chương 6 cho ta biết nên thử gì. Với $t > 0$, gọi $W_t$ là độ đo dương sau đây trên $\mathbb{R}^n$:

- khi $n = 1$, độ đo có mật độ $\frac12$ trên $(-t, t)$ và $0$ ở những chỗ khác;
- khi $n = 2$, độ đo có mật độ $\frac{1}{2\pi\sqrt{t^2 - |x|^2}}$ trên $|x| < t$ và $0$ ở những chỗ khác;
- khi $n = 3$, độ đo $\frac{1}{4\pi t} \, dS$ trên mặt cầu $|x| = t$, trong đó $dS$ là độ đo mặt của mặt cầu.

Các nhân này khác nhau (@fig:pfs-wave-kernels), mặc dù công thức của $S_t$ như nhau trong mọi số chiều. Ta định nghĩa $W$ trên $\mathbb{R}^n \times \mathbb{R}$ bởi
$$ \langle W, \varphi \rangle = \int_0^\infty \int_{\mathbb{R}^n} \varphi(x, t) \, dW_t(x) \, dt , \qquad \varphi \in C_c^\infty(\mathbb{R}^n \times \mathbb{R}) . $$ {#eq:pfs-wave-solution}

::: figure fig:pfs-wave-kernels {fig=n9-pfs-wave-kernels width=0.95}
Các nhân $W_1$ trong số chiều $1$, $2$ và $3$, theo khoảng cách đến gốc tọa độ. Khi $n = 1$, mật độ là $\frac12$. Khi $n = 2$, mật độ bằng $\frac{1}{2\pi} = 0.159$ tại gốc tọa độ và vô hạn ở mép. Khi $n = 3$ không có mật độ: khối lượng $1$ nằm trên mặt cầu đơn vị, và mũi tên biểu diễn nó. Cả ba nhân có khối lượng toàn phần $1$.
:::

::: theorem thm:pfs-wave (Các nhân sóng trong một, hai và ba chiều) {lean="none: Mathlib has no wave kernels as distributions and no surface measures on spheres with their Fourier transform"}
Cho $n \in \{ 1, 2, 3 \}$.

1. Với $t > 0$, độ đo $W_t$ có khối lượng toàn phần $t$, và $\int e^{-2\pi i x \cdot \xi} \, dW_t(x) = S_t(\xi)$ với mọi $\xi \in \mathbb{R}^n$.
2. Phiếm hàm $W$ là một phân bố, và $\Box W = \delta$ trên $\mathbb{R}^n \times \mathbb{R}$.
3. Giá của $W$ là nón đặc $\{ |x| \le t \}$ khi $n = 1$ và $n = 2$. Khi $n = 3$, giá chỉ là mặt $\{ |x| = t \}$, với $t \ge 0$.
:::

::: proof
Kế hoạch là tính biến đổi khi $n = 1$ và $n = 3$, rồi đi từ $\mathbb{R}^3$ xuống $\mathbb{R}^2$. Phần 2 là một phép tích phân từng phần theo $t$ với mỗi $\xi$.

*Bước 1: $n = 1$.* Ta có $\frac12 \int_{-t}^t e^{-2\pi i x\xi} \, dx = \frac{\sin 2\pi t\xi}{2\pi\xi}$ với $\xi \ne 0$. Hàm này chẵn theo $\xi$. Với $\xi = 0$, giá trị là $t$.

*Bước 2: $n = 3$.* Độ đo không thay đổi qua các phép quay, nên ta cho $\xi = |\xi| e_3$. Theo Archimedes, phần của mặt cầu $|x| = t$ nằm giữa hai độ cao $x_3$ có diện tích bằng $2\pi t$ nhân với hiệu của hai độ cao. Do đó
$$ \frac{1}{4\pi t} \int_{|x| = t} e^{-2\pi i x_3|\xi|} \, dS(x) = \frac{1}{4\pi t} \int_{-t}^t e^{-2\pi i s|\xi|} \, 2\pi t \, ds = \frac12 \int_{-t}^t e^{-2\pi i s|\xi|} \, ds = S_t(\xi) . $$
Khối lượng là giá trị tại $\xi = 0$, tức là $\frac{4\pi t^2}{4\pi t} = t$.

*Bước 3: $n = 2$.* Cho $\chi$ liên tục và bị chặn trên $\mathbb{R}^2$. Mặt cầu $|x| = t$ trong $\mathbb{R}^3$ gồm hai đồ thị $x_3 = \pm\sqrt{t^2 - x_1^2 - x_2^2}$ và một đường tròn có diện tích $0$. Phần tử diện tích của mỗi đồ thị là $\frac{t}{\sqrt{t^2 - x_1^2 - x_2^2}} \, dx_1 \, dx_2$. Vậy
$$ \frac{1}{4\pi t} \int_{|x| = t} \chi(x_1, x_2) \, dS(x) = \frac{2}{4\pi t} \int_{|y| < t} \chi(y) \, \frac{t}{\sqrt{t^2 - |y|^2}} \, dy = \int_{\mathbb{R}^2} \chi \, dW_t . $$
Đây là @eq:pwv-disc-mean viết bằng các chữ khác. Với $\chi(y) = e^{-2\pi i y \cdot \xi}$, vế trái là biến đổi của nhân trong $\mathbb{R}^3$ tại điểm $(\xi, 0)$. Theo Bước 2, vế này bằng $S_t(\xi)$, vì $|(\xi, 0)| = |\xi|$. Điều này chứng minh phần 1.

*Bước 4: $W$ là một phân bố.* Độ đo $W_t$ bằng $t$ nhân với ảnh của $W_1$ qua $x \mapsto tx$, nên $\int \varphi(x, t) \, dW_t(x) = t \int \varphi(tx, t) \, dW_1(x)$ liên tục theo $t$. Nếu $\varphi = 0$ khi $t \ge T$ thì $|\langle W, \varphi \rangle| \le \frac{T^2}{2} \sup|\varphi|$.

*Bước 5: biến đổi theo $x$.* Cho $\varphi \in C_c^\infty(\mathbb{R}^n \times \mathbb{R})$ và $\hat\varphi(\xi, t) = \int \varphi(x, t) e^{-2\pi i x \cdot \xi} \, dx$. Vì $\varphi$ trơn và bằng $0$ bên ngoài một tập compact, $\hat\varphi$ và các đạo hàm của nó theo $t$ không vượt quá $C_N (1 + |\xi|)^{-N}$ với mỗi $N$, đều theo $t$. Theo công thức nghịch đảo (@thm:ftr-inversion), $\varphi(x, t) = \int \hat\varphi(\xi, t) e^{2\pi i x \cdot \xi} \, d\xi$. Ta lấy tích phân theo $W_t$, dùng định lý Fubini, phần 1 và $S_t(-\xi) = S_t(\xi)$, và được $\int \varphi(x, t) \, dW_t(x) = \int S_t(\xi) \, \hat\varphi(\xi, t) \, d\xi$.

*Bước 6: phương trình.* Toán tử $\Box$ là chuyển vị của chính nó, và $\Box\varphi$ có biến đổi $\hat\varphi_{tt} + 4\pi^2|\xi|^2 \hat\varphi$. Theo Bước 5 và định lý Fubini, áp dụng được vì $|S_t| \le t$,
$$ \langle \Box W, \varphi \rangle = \langle W, \Box\varphi \rangle = \int_{\mathbb{R}^n} \int_0^\infty S_t \, \big( \hat\varphi_{tt} + 4\pi^2|\xi|^2 \hat\varphi \big) \, dt \, d\xi . $$
Cố định $\xi$. Ta lấy tích phân từng phần hai lần theo $t$. Các số hạng tại $t$ lớn bằng $0$. Vì $\partial_t^2 S_t = -4\pi^2|\xi|^2 S_t$, các tích phân triệt tiêu nhau, và tích phân bên trong là $-S_0 \hat\varphi_t(\xi, 0) + (\partial_t S_t)|_{t=0} \, \hat\varphi(\xi, 0)$. Ở đây $S_0 = 0$, và $\partial_t S_t = \cos(2\pi t|\xi|)$ bằng $1$ tại $t = 0$. Vậy $\langle \Box W, \varphi \rangle = \int \hat\varphi(\xi, 0) \, d\xi = \varphi(0, 0)$.

*Bước 7: giá.* Khi $n = 1$ và $n = 2$, mật độ dương trên nón mở $|x| < t$ và bằng $0$ bên ngoài bao đóng của nón này. Khi $n = 3$, một hàm thử bằng $0$ trên mặt cho $\langle W, \varphi \rangle = 0$. Một hàm thử $\varphi \ge 0$ với $\varphi(x, t) > 0$ tại một điểm của mặt có $t > 0$ cho một giá trị dương. Giá là tập đóng, nên nó chứa gốc tọa độ.
:::

Theo @fig:pfs-forward, tín hiệu có tốc độ không quá $1$. Nguyên lý Huygens đúng trong $\mathbb{R}^3$ nhưng không đúng trong $\mathbb{R}^2$, như trong @prop:pwv-huygens.

::: figure fig:pfs-forward {fig=n9-pfs-forward width=0.95}
Giá của $W$ trong không gian và thời gian. Khi $n = 1$ (a) và $n = 2$ (b), đó là nón đặc $|x| \le t$. Khi $n = 3$ (c), đó chỉ là mặt $|x| = t$, ở đây vẽ với hai trong ba biến không gian. Một người nghe tại $x$ nghe thấy cú đẩy từ thời điểm $|x|$ trở đi trong (a) và (b), và chỉ tại thời điểm $|x|$ trong (c).
:::

::: example ex:pfs-kirchhoff (Trở lại công thức Kirchhoff)
Cho $n = 3$ và $g, h \in \mathcal{S}(\mathbb{R}^3)$. Theo @thm:fpde-wave, nghiệm của $u_{tt} = \Delta u$ với $u = g$ và $u_t = h$ tại $t = 0$ có $\hat u = \partial_t S_t \, \hat g + S_t \, \hat h$. Hàm $S_t \hat h$ là biến đổi của hàm trơn $\int h(x - y) \, dW_t(y) = t \, M_h(x, t)$, trong đó $M_h(x, t)$ là trung bình của $h$ trên mặt cầu bán kính $t$ quanh $x$. Vậy $u = \partial_t(t M_g) + t M_h$, chính là @eq:pwv-kirchhoff. Với một nguồn $f \in C_c^\infty(\mathbb{R}^3 \times \mathbb{R})$, nghiệm $W * f$ là
$$ (W * f)(x, t) = \int_0^\infty \frac{1}{4\pi s} \int_{|y| = s} f(x - y, t - s) \, dS(y) \, ds = \int_{\mathbb{R}^3} \frac{f(x - y, t - |y|)}{4\pi|y|} \, dy , $$
một *thế trễ*. Nếu $f = 0$ khi $t < 0$ thì đây là @eq:pwv-retarded. Chương 6 đòi hỏi ít hơn: chỉ vài đạo hàm của dữ kiện.
:::

## Không có nghiệm nào khác mà không có quá khứ

::: proposition prop:pfs-forward (Tính duy nhất của nghiệm tiến) {lean="none: needs the uniqueness for the wave equation for distributions, which Mathlib does not have"}
Cho $n \in \{ 1, 2, 3 \}$.

1. Nếu $D \in \mathcal{D}'(\mathbb{R}^n \times \mathbb{R})$ thỏa mãn $\Box D = 0$, và $D = 0$ trên tập mở $\{ t < 0 \}$, thì $D = 0$.
2. Phân bố $W$ là nghiệm cơ bản tiến duy nhất của $\Box$ trên $\mathbb{R}^n \times \mathbb{R}$.
:::

::: proof
Cho $\varphi \in C_c^\infty(\mathbb{R}^n \times \mathbb{R})$ bằng $0$ trừ khi $|x| \le R$ và $|t| \le R$. Đặt $\psi(y, s) = \langle W, \varphi(y + \cdot, s + \cdot) \rangle$. Theo @lem:pfs-testing, $\psi$ trơn và $\Box\psi = \varphi$, và mỗi điểm của giá của nó có dạng $(y, s) = (a - x, b - t)$ với $|a| \le R$, $|b| \le R$ và $|x| \le t$. Nếu thêm vào đó $s \ge -1$ thì $t = b - s \le R + 1$. Vậy $|x| \le R + 1$ và $|y| \le 2R + 1$, và $-1 \le s \le R$. Do đó phần của $\operatorname{supp} \psi$ trong $s \ge -1$ là compact.

Cho $\chi \in C_c^\infty(\mathbb{R}^n \times \mathbb{R})$ bằng $1$ trên một lân cận của tập compact này. Hàm $(1 - \chi)\psi$ bằng $0$ khi $s > -1$. Vậy $\varphi - \Box(\chi\psi) = \Box\big( (1 - \chi)\psi \big)$ là một hàm thử có giá nằm trong $s \le -1$, nơi $D$ bằng $0$. Do đó
$$ \langle D, \varphi \rangle = \langle D, \Box(\chi\psi) \rangle = \langle \Box D, \chi\psi \rangle = 0 . $$
Với phần 2, hiệu của hai nghiệm cơ bản tiến là một $D$ như trong phần 1.
:::

Chứng minh đã dùng tốc độ hữu hạn: chỉ một phần bị chặn của quá khứ tác động lên một điểm. Với toán tử nhiệt, giá của $E$ là nửa không gian $t \ge 0$, tính compact không còn, và kết luận cũng vậy. Nghiệm *lùi*, tức là phản xạ của $W$ theo $t$, cũng là một nghiệm cơ bản của $\Box$.

::: check chk:pfs-wave
1. Trong những số chiều nào thì $W_t$ được cho bởi một hàm bị chặn?
2. Cho $n = 3$ và $f(x, t) = \varphi(x)$ với mọi $t \in \mathbb{R}$, trong đó $\varphi \in C_c^\infty(\mathbb{R}^3)$. Hãy tính thế trễ của $f$ như trong @ex:pfs-kirchhoff. Bạn tìm thấy thế vị nào?
3. Cho $D$ là hàm bằng $1$ khi $x > t$ và bằng $0$ khi $x \le t$ trên $\mathbb{R} \times \mathbb{R}$. Chứng minh rằng $\Box D = 0$. Vì sao điều này không mâu thuẫn với @prop:pfs-forward?
:::
