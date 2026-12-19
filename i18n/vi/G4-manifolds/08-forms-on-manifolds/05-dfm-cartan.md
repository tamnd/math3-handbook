---
title: Công thức Cartan
source: content/G4-manifolds/08-forms-on-manifolds/05-dfm-cartan.md
source_hash: "692ac84f"
translator: agent
reviewed_by: ""
---

Một phép quay mặt cầu đưa một ô nhỏ tới một ô có cùng diện tích. Dòng đẩy mỗi điểm đi lên dọc theo kinh tuyến của nó, về phía cực bắc, thì ép các ô lại. @fig:dfm-cartan cho thấy cả hai. Chương 7 đo những thay đổi như vậy bằng đạo hàm Lie: một trường tensor bất biến dưới một dòng khi và chỉ khi đạo hàm Lie của nó bằng $0$ (@thm:tlie-invariance). Với các dạng, đạo hàm Lie có một công thức theo $d$ và $i_X$, không chứa dòng nào. Mục này chứng minh công thức đó và dùng nó cho hai dòng trong hình.

::: figure fig:dfm-cartan {fig=g4-dfm-cartan width=1.0}
Hai dòng trên $S^2$ và dạng diện tích $\omega$. (a) Trường quay $X = -y \, \partial_x + x \, \partial_y$ mang ô có kinh độ trong $[-0.3, 0.2]$ và vĩ độ trong $[0.1, 0.6]$ tới ô quay đi một góc $1.2$. Hai ô có cùng diện tích, và $\mathcal{L}_X \omega = 0$. (b) Trường gradient $Y$ của độ cao $z$ đẩy mỗi điểm đi lên dọc theo kinh tuyến của nó. Dòng của nó mang ô có kinh độ trong $[0.4, 0.9]$ và vĩ độ trong $[-0.25, 0.25]$ trên xích đạo tới một ô gần cực bắc hơn tại thời điểm $t = 1.2$. Diện tích co lại: tại một điểm của xích đạo, hệ số là $\operatorname{sech}^2 t$, bằng $0.305$ tại $t = 1.2$, và $\mathcal{L}_Y \omega = -2z \, \omega$.
:::

## Đạo hàm Lie của một dạng

Cho $X$ là một trường vectơ trên $M$ với dòng $\theta$. Chương 7 đã định nghĩa đạo hàm Lie của một trường tensor hiệp biến $A$ bởi $(\mathcal{L}_X A)_p = \frac{d}{dt}\big|_{t=0} (\theta_t^* A)_p$ (@def:tlie-lie-derivative). Với một $k$-dạng $\omega$, mỗi $\theta_t^*\omega$ là một $k$-dạng theo @def:dfm-pullback. Các tensor thay phiên tại $p$ tạo thành một không gian con, và đạo hàm của một đường cong trong một không gian con vẫn nằm trong không gian con đó. Vậy $\mathcal{L}_X \omega$ lại là một $k$-dạng. Nó có ba quy tắc, với các dạng $\alpha \in \Omega^k(M)$ và $\beta$.

1. $\mathcal{L}_X f = Xf$ với một hàm $f$.
2. $\mathcal{L}_X(\alpha \wedge \beta) = \mathcal{L}_X \alpha \wedge \beta + \alpha \wedge \mathcal{L}_X \beta$.
3. $\mathcal{L}_X(d\alpha) = d(\mathcal{L}_X \alpha)$.

Quy tắc 1 là @eq:tlie-lie-function. Với quy tắc 2, $\theta_t^*(\alpha \wedge \beta) = \theta_t^*\alpha \wedge \theta_t^*\beta$ theo quy tắc 2 của @sec:dfm-pullback, và tích ngoài là song tuyến tính, nên đạo hàm theo $t$ tuân theo quy tắc tích. Với quy tắc 3, $\theta_t^*(d\alpha) = d(\theta_t^*\alpha)$ theo @thm:dfm-pullback-d. Trong một bản đồ, các thành phần của $\theta_t^*\alpha$ trơn theo $(t, x)$, nên đạo hàm theo $t$ tại $0$ giao hoán với các đạo hàm riêng theo $x$ tạo nên $d$. Chương 7 đã chứng minh quy tắc 3 cho các hàm, $\mathcal{L}_X(df) = d(Xf)$ (@prop:tlie-lie-d).

Các quy tắc này tính $\mathcal{L}_X$ trong một bản đồ. Theo quy tắc 3, $\mathcal{L}_X(dx^i) = d(Xx^i) = dX^i$. Theo các quy tắc 1 và 2,
$$ \mathcal{L}_X\big( f \, dx^{i_1} \wedge \dots \wedge dx^{i_k} \big) = (Xf) \, dx^{i_1} \wedge \dots \wedge dx^{i_k} + \sum_{r=1}^k f \, dx^{i_1} \wedge \dots \wedge dX^{i_r} \wedge \dots \wedge dx^{i_k} . $$ {#eq:dfm-lie-coordinates}
Đây là bước 3 của @alg:dfm-d.

## Công thức Cartan

Một toán tử thứ hai có cùng ba quy tắc được dựng từ $d$ và phép nhân trong.

::: theorem thm:dfm-cartan (Công thức Cartan)
Với một trường vectơ $X$ và một dạng $\omega$ trên $M$,
$$ \mathcal{L}_X \omega = d(i_X \omega) + i_X(d\omega) . $$ {#eq:dfm-cartan}
:::

Đẳng thức này là **công thức Cartan**. Trên một hàm $f$, nó trở thành $\mathcal{L}_X f = i_X(df) = df(X) = Xf$, vì $i_X f = 0$. Trên một $1$-dạng $\omega$, nó trở thành $(\mathcal{L}_X \omega)(Y) = Y(\omega(X)) + d\omega(X, Y)$. Cùng với @eq:dfm-invariant-formula, biểu thức này bằng $X(\omega(Y)) - \omega([X, Y])$, tức công thức @eq:tlie-lie-formula của Chương 7 với $k = 1$.

::: proof
Đặt $P = d \, i_X + i_X \, d$. Ta chỉ ra rằng $P$ có ba quy tắc của $\mathcal{L}_X$. Quy tắc 1 đúng theo phép tính ở trên. Với quy tắc 3, $d^2 = 0$ cho $P d\alpha = d \, i_X \, d\alpha = d P\alpha$. Với quy tắc 2, giả sử $\alpha$ có bậc $k$. Theo @eq:dfm-interior-antiderivation và tính chất 2 của @thm:dfm-exterior-derivative,
$$ d \, i_X(\alpha \wedge \beta) = d(i_X\alpha) \wedge \beta + (-1)^{k-1} i_X\alpha \wedge d\beta + (-1)^k d\alpha \wedge i_X\beta + \alpha \wedge d(i_X\beta) , $$
$$ i_X \, d(\alpha \wedge \beta) = i_X(d\alpha) \wedge \beta + (-1)^{k+1} d\alpha \wedge i_X\beta + (-1)^k i_X\alpha \wedge d\beta + \alpha \wedge i_X(d\beta) . $$
Trong tổng, các số hạng ở giữa triệt tiêu nhau từng cặp, và $P(\alpha \wedge \beta) = P\alpha \wedge \beta + \alpha \wedge P\beta$.

Cả $P$ và $\mathcal{L}_X$ đều có tính địa phương, vì $d$, $i_X$ và dòng gần $p$ chỉ thấy dạng gần $p$. Cố định $p$ trong một bản đồ $(U, (x^i))$, nơi $\omega = \sum_I \omega_I \, dx^I$, và lấy một hàm bướu $\psi$ bằng $1$ gần $p$ và có giá nằm trong $U$, như trong chứng minh của @thm:dfm-exterior-derivative. Gần $p$, $\omega$ bằng dạng toàn cục $\tilde{\omega} = \sum_I (\psi \omega_I) \, d(\psi x^{i_1}) \wedge \dots \wedge d(\psi x^{i_k})$, một tổng các số hạng có dạng dưới đây. Với một dạng $f \, dg^1 \wedge \dots \wedge dg^k$ với các hàm toàn cục $f$ và $g^j$, các quy tắc 1 đến 3 cho $P$ và $\mathcal{L}_X$ cùng một giá trị,
$$ (Xf) \, dg^1 \wedge \dots \wedge dg^k + \sum_{r=1}^{k} f \, dg^1 \wedge \dots \wedge d(Xg^r) \wedge \dots \wedge dg^k . $$
Vậy $P\tilde{\omega} = \mathcal{L}_X \tilde{\omega}$, và theo tính địa phương, $(P\omega)_p = (\mathcal{L}_X \omega)_p$. Vậy $P = \mathcal{L}_X$.
:::

Chứng minh cho thấy một khuôn mẫu. Một toán tử trên $\Omega(M)$ có tính địa phương, tuân theo một quy tắc tích và giao hoán với $d$ thì được xác định bởi các giá trị của nó trên các hàm. Công thức có ba ứng dụng. Nó tính $\mathcal{L}_X$ mà không cần dòng. Nó chỉ ra rằng $\mathcal{L}_X \omega$ khớp khi $\omega$ đóng. Và nó đưa các câu hỏi về dòng về các câu hỏi về $d$, như trong phần còn lại của mục này. Gói kiểm tra @eq:dfm-cartan trên $100$ dạng ngẫu nhiên có bậc từ $0$ đến $4$ trên $\mathbb{R}^4$ với các trường đa thức ngẫu nhiên. Ở đó $\mathcal{L}_X$ được tính từ @eq:dfm-lie-coordinates, nên phép thử so sánh hai phép tính độc lập. Cùng phép thử đó xác nhận quy tắc 3.

## Phép quay bảo toàn dạng diện tích

Cho $X = (-y, x, 0)$ là trường quay của $S^2$ (@ex:vff-sphere-rotation), và $\omega$ là dạng diện tích. Trên $\mathbb{R}^3$, @eq:dfm-interior-covectors cho
$$ i_X \Phi = -xz \, dx - yz \, dy + (x^2 + y^2) \, dz . $$
Trên các không gian tiếp xúc của $S^2$, $x \, dx + y \, dy + z \, dz = \frac12 d(x^2 + y^2 + z^2) = 0$. Vậy ở đó $-z(x \, dx + y \, dy) = z^2 \, dz$, và
$$ i_X \omega = (x^2 + y^2 + z^2) \, dz = dz . $$ {#eq:dfm-rotation-interior}
Khi đó công thức Cartan cho $\mathcal{L}_X \omega = d(dz) + i_X(d\omega) = 0$, vì $d\omega = 0$ trên một mặt. Theo @thm:tlie-invariance, các phép quay bảo toàn $\omega$, như trong hình (a) của @fig:dfm-cartan. Trong $\mathbb{R}^3$, điều tương tự đúng với $\Phi$, nhưng cả hai số hạng của công thức đều đóng góp. Số hạng thứ nhất là $d(i_X \Phi) = 3x \, dx \wedge dz + 3y \, dy \wedge dz$. Số hạng thứ hai là $i_X(d\Phi) = 3 \, i_X \mathrm{vol} = -3x \, dx \wedge dz - 3y \, dy \wedge dz$, theo @eq:dfm-d-phi. Chúng triệt tiêu nhau, và $\mathcal{L}_X \Phi = 0$, như gói xác nhận.

Trường gradient $Y = e_3 - z \, p$ của độ cao $z$ (@prop:tlie-gradient-height) hành xử khác. Giá trị của nó $\omega(Y, w) = \det(p, e_3 - zp, w) = \det(p, e_3, w) = (p \times e_3) \cdot w$, nên
$$ i_Y \omega = y \, dx - x \, dy , \qquad \mathcal{L}_Y \omega = d(y \, dx - x \, dy) = -2 \, dx \wedge dy = -2z \, \omega . $$ {#eq:dfm-gradient-lie}
Ở bước cuối, $dx \wedge dy(v, w) = e_3 \cdot (v \times w)$, và $v \times w = \omega(v, w) \, p$ với các vectơ tiếp xúc, nên $dx \wedge dy = z \, \omega$ trên $S^2$. Tốc độ $-2z$ âm trên nửa phía bắc, nơi dòng ép các ô lại. Một điểm xuất phát trên xích đạo có $z(t) = \tanh t$ dọc theo dòng. Diện tích gần nó co lại theo hệ số $\exp\big( -\int_0^t 2\tanh s \, ds \big) = \operatorname{sech}^2 t$, như hình (b) cho thấy.

## Các dòng bảo toàn thể tích

Trên $\mathbb{R}^n$, đặt $\mathrm{vol} = dx^1 \wedge \dots \wedge dx^n$. Với một trường vectơ $X$, @eq:dfm-interior-covectors cho
$$ i_X \mathrm{vol} = \sum_{i=1}^n (-1)^{i-1} X^i \, dx^1 \wedge \dots \wedge \widehat{dx^i} \wedge \dots \wedge dx^n . $$

::: proposition prop:dfm-divergence-free (Độ phân kỳ và thể tích)
Với một trường vectơ $X$ trên một tập mở của $\mathbb{R}^n$, $\mathcal{L}_X \mathrm{vol} = (\operatorname{div} X) \, \mathrm{vol}$. Vậy dòng của $X$ bảo toàn dạng thể tích khi và chỉ khi $\operatorname{div} X = 0$.
:::

::: proof
Theo công thức Cartan và $d \, \mathrm{vol} = 0$, $\mathcal{L}_X \mathrm{vol} = d(i_X \mathrm{vol})$. Trong $d\big( X^i \, dx^1 \wedge \dots \wedge \widehat{dx^i} \wedge \dots \wedge dx^n \big)$, chỉ có số hạng $\partial_i X^i \, dx^i$ của $dX^i$ còn lại. Đưa $dx^i$ về đúng vị trí của nó tốn $i - 1$ lần đổi chỗ, và điều này khử dấu $(-1)^{i-1}$. Vậy $d(i_X \mathrm{vol}) = \sum_i \partial_i X^i \, \mathrm{vol}$. Khẳng định thứ hai là @thm:tlie-invariance.
:::

Trên $\mathbb{R}^3$, $i_X \mathrm{vol}$ là dạng thông lượng $\Phi_X$, và mệnh đề này là công thức thứ ba của @prop:dfm-grad-curl-div. Trường $G = (yz, x^2 z, xy)$ có $\operatorname{div} G = 0$, và gói xác nhận $\mathcal{L}_G \mathrm{vol} = 0$ từ @eq:dfm-lie-coordinates. Với một trường đa thức ngẫu nhiên, nó xác nhận $\mathcal{L}_X \mathrm{vol} = (\operatorname{div} X) \, \mathrm{vol}$. Dòng của một trường không có độ phân kỳ đưa một miền tới một miền có cùng thể tích. N2 đã đọc $\operatorname{div} X$ như tốc độ mà dòng tỏa ra, và mệnh đề này làm cho cách đọc đó trở nên chính xác.

::: check chk:dfm-cartan
1. Dùng công thức Cartan để tính $\mathcal{L}_X(dx \wedge dy)$ trên $\mathbb{R}^2$ với $X = x \, \partial_x$. Kiểm tra kết quả với dòng $\theta_t(x, y) = (e^t x, y)$.
2. Dòng của $X = (x, -y, 0)$ có bảo toàn thể tích của $\mathbb{R}^3$ không? Còn dòng của $(x, y, z)$ thì sao?
3. Chỉ ra rằng $\mathcal{L}_X \omega$ khớp khi $\omega$ đóng.
:::
