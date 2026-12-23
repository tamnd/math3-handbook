---
title: "Nghiệm trơn"
source: content/N9-partial-differential-equations/11-fourier-fundamental/06-pfs-regularity.md
source_hash: "d9c4f3d7"
translator: agent
reviewed_by: ""
---

## Khi mọi nghiệm đều trơn

Bổ đề Weyl (@thm:plp-weyl) nói rằng một hàm khả tích địa phương là nghiệm của $\Delta u = 0$ theo nghĩa yếu thì trơn. Phương trình sóng $u_{tt} = u_{xx}$ có nghiệm yếu $F(x - t)$ với mỗi hàm khả tích địa phương $F$, cùng với mọi bước nhảy của nó. Nghiệm cơ bản cho thấy sự khác nhau.

::: definition def:pfs-hypoelliptic (Toán tử hypoelliptic) {lean="none: Mathlib has distributions but no operator P(D) on distributions with constant coefficients and no notion of a smooth distribution"}
Toán tử $P(\partial)$ trên $\mathbb{R}^n$ là một **toán tử hypoelliptic** nếu điều sau đây đúng. Cho $U \subseteq \mathbb{R}^n$ mở và $u \in \mathcal{D}'(U)$. Nếu $P(\partial)u$ là một hàm trơn trên $U$ thì $u$ là một hàm trơn trên $U$.
:::

::: theorem thm:pfs-hypoelliptic (Một nghiệm cơ bản trơn làm cho mọi nghiệm trơn) {lean="none: Mathlib has no hypoelliptic operators and no convolution of distributions"}
Giả sử $P(\partial)$ có một nghiệm cơ bản $E$ là hàm trơn trên $\mathbb{R}^n \setminus \{ 0 \}$. Khi đó $P(\partial)$ là hypoelliptic.

Ngược lại, nếu $P(\partial)$ là hypoelliptic thì mỗi nghiệm cơ bản của nó trơn trên $\mathbb{R}^n \setminus \{ 0 \}$.
:::

::: proof
Chiều đảo là định nghĩa với $U = \mathbb{R}^n \setminus \{ 0 \}$, nơi $P(\partial)E = 0$.

Với khẳng định thứ nhất, cho $u \in \mathcal{D}'(U)$ và $P(\partial)u = f$ với $f \in C^\infty(U)$. Cố định $x_0 \in U$. Ta cắt $E$ để được một phân bố $Q$ ở gần $0$. Phân bố này là nghiệm của phương trình, sai khác một sai số trơn. Sau đó ta viết $u$ ở gần $x_0$ qua phân bố và sai số này.

*Bước 1: cắt $E$.* Chọn $\rho > 0$ sao cho hình cầu đóng bán kính $3\rho$ quanh $x_0$ nằm trong $U$. Cho $\theta \in C_c^\infty(\mathbb{R}^n)$ bằng $1$ khi $|x| \le \frac\rho2$ và bằng $0$ khi $|x| \ge \rho$, và đặt $Q = \theta E$. Theo quy tắc tích, $P(\partial)Q - \theta P(\partial)E$ là tổng các số hạng chứa một đạo hàm của $\theta$ có cấp ít nhất là $1$. Các đạo hàm này bằng $0$ khi $|x| < \frac\rho2$ và khi $|x| > \rho$, và $E$ trơn ở giữa. Vì $\theta\delta = \delta$,
$$ P(\partial)Q = \delta - R , \qquad R \in C_c^\infty(\mathbb{R}^n) , \quad R(x) = 0 \text{ với } |x| \ge \rho . $$ {#eq:pfs-parametrix}

*Bước 2: thử $u$.* Cho $\varphi$ là một hàm thử có giá nằm trong hình cầu mở $B(x_0, \rho)$. Đặt $\psi(y) = \langle Q, \varphi(y + \cdot) \rangle$ và $\varphi_R(y) = \int R(z) \varphi(y + z) \, dz$. Theo @lem:pfs-testing, $\psi$ trơn và $P(-\partial)\psi = \varphi - \varphi_R$. Giá của $\psi$ và của $\varphi_R$ nằm trong hình cầu đóng $B$ bán kính $2\rho$ quanh $x_0$. Vậy cả hai đều là hàm thử trên $U$, và $\langle u, \varphi \rangle = \langle u, P(-\partial)\psi \rangle + \langle u, \varphi_R \rangle = \langle f, \psi \rangle + \langle u, \varphi_R \rangle$.

*Bước 3: chuyển các phép toán ra khỏi $\varphi$.* Cho $\chi \in C_c^\infty(U)$ bằng $1$ trên một lân cận của $B$. Khi đó $f_1 = \chi f \in C_c^\infty(\mathbb{R}^n)$, và $u_1 = \chi u$ là một phân bố trên $\mathbb{R}^n$ có giá compact. Trong Bước 2, ta có thể thay $f$ bằng $f_1$ và $u$ bằng $u_1$. Cả $Q$ và $u_1$ có giá compact, nên chúng ôn hòa. Với $T$ ôn hòa và $g, \varphi \in C_c^\infty(\mathbb{R}^n)$, @prop:tdis-convolution-smooth nói rằng $T * g$ là một hàm trơn với $\int (T * g) \, \varphi \, dx = \langle T, \tilde g * \varphi \rangle$. Ở đây $\tilde g(z) = g(-z)$, nên $(\tilde g * \varphi)(y) = \int g(z) \varphi(y + z) \, dz$. Với $T = u_1$ và $g = R$, đây là $\langle u, \varphi_R \rangle = \int (u_1 * R) \varphi \, dx$. Với $T = Q$ và $g = f_1$, ta được
$$ \langle f, \psi \rangle = \int f_1(y) \langle Q, \varphi(y + \cdot) \rangle \, dy = \Big\langle Q, \int f_1(y) \varphi(y + \cdot) \, dy \Big\rangle = \int (Q * f_1) \, \varphi \, dx . $$
Phép đổi thứ tự ở giữa cũng là mệnh đề này, cho phân bố phản xạ của $Q$.

*Bước 4: kết thúc.* Trên hình cầu $B(x_0, \rho)$, ta đã tìm được $u = Q * f_1 + u_1 * R$. Cả hai số hạng đều là hàm trơn. Vì $x_0 \in U$ tùy ý, và các hàm này trùng nhau ở nơi các hình cầu của chúng giao nhau, $u$ là một hàm trơn trên $U$.
:::

Một phân bố $Q$ với @eq:pfs-parametrix được gọi là một *parametrix*. Nó nghịch đảo toán tử, sai khác một sai số trơn.

## Ba toán tử

*Toán tử Laplace.* Khi $n \ge 2$, hàm $\Phi$ trơn ngoài $0$. Vậy $\Delta$ là hypoelliptic. Nói riêng, một phân bố $u$ trên $U$ với $\Delta u = 0$ là một hàm điều hòa. Đây lại là bổ đề Weyl, bây giờ cho mọi phân bố.

*Toán tử nhiệt.* Hàm $E$ của @eq:pfs-heat trơn khi $t \ne 0$. Gần một điểm $(x_0, 0)$ với $x_0 \ne 0$, mỗi đạo hàm của $K_t(x)$ không vượt quá $Ct^{-N} e^{-|x|^2/(4t)}$ khi $t > 0$ nhỏ, với $C$ và $N$ nào đó. Chặn này dần tới $0$ khi $t \to 0$, đều với $|x| \ge \frac{|x_0|}{2}$. Vậy mọi đạo hàm của $E$ nối liên tục với $0$, và $E$ trơn ngoài gốc tọa độ. Mỗi phân bố là nghiệm của phương trình truyền nhiệt trên một tập mở của $\mathbb{R}^n \times \mathbb{R}$ là một hàm trơn trên tập đó.

*Toán tử sóng.* Giá của $W$ chứa mặt $|x| = t$, và $W$ không trơn tại đó. Theo chiều đảo trong @thm:pfs-hypoelliptic, $\Box$ không phải là hypoelliptic.

::: example ex:pfs-cauchy-riemann (Toán tử Cauchy-Riemann)
Cho $L = \partial_x + i\partial_y$ trên $\mathbb{R}^2$. Một hàm $u$ lớp $C^1$ thỏa mãn $Lu = 0$ khi và chỉ khi nó chỉnh hình theo $z = x + iy$. Ta có $L(\partial_x - i\partial_y) = \Delta$, và $\Delta\big( \frac{1}{2\pi} \log|z| \big) = \delta$ theo @thm:lcvx-fundamental-laplace. Vậy $E = (\partial_x - i\partial_y) \, \frac{1}{2\pi} \log|z| = \frac{x - iy}{2\pi(x^2 + y^2)} = \frac{1}{2\pi(x + iy)}$ thỏa mãn $LE = \delta$. Các đạo hàm này là đạo hàm của hàm số, như trong Chương 4, vì $\log|z|$ và các đạo hàm cấp một của nó khả tích địa phương. Hàm $E$ trơn ngoài $0$. Vậy $L$ là hypoelliptic, và mỗi phân bố thỏa mãn các phương trình Cauchy-Riemann là một hàm chỉnh hình. Toán tử vận chuyển $\partial_x + \partial_y$ có cùng cấp nhưng không phải là hypoelliptic: mỗi hàm của $x - y$ là một nghiệm.
:::

::: check chk:pfs-regularity
1. Toán tử $\frac{d^2}{dx^2} + 1$ có phải là hypoelliptic trên $\mathbb{R}$ không? Hãy xem $H(x) \sin x$.
2. Cho $n = 3$ và $k > 0$. Có phải mọi phân bố với $\Delta u + k^2 u = 0$ trên một tập mở đều là hàm trơn không?
3. Hàm $u = 1$ khi $t > 0$ và $u = 0$ khi $t < 0$ thỏa mãn $u_t = \Delta u$ với $t \ne 0$. Điều này có mâu thuẫn với định lý không?
:::
