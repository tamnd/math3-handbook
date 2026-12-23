---
title: Rẽ nhánh Hopf
source: content/N10-dynamical-systems/05-bifurcations/04-bif-hopf.md
source_hash: "38a83942"
translator: agent
reviewed_by: ""
---

N4 đã phát biểu định lý rẽ nhánh Hopf (@thm:lzn-hopf) và để lại chứng minh và số $a$ cho tài liệu tham khảo. Với dạng chuẩn @eq:bif-hopf-polar, giờ ta có thể làm cả hai việc. Mục này cho một công thức của $a$ theo các hệ số Taylor, chứng minh định lý bằng một ánh xạ Poincaré trên một tia, và mô tả điều xảy ra khi $a > 0$.

## Hệ số Lyapunov thứ nhất

Cho $x' = F(x, y)$, $y' = G(x, y)$ là một trường vectơ phẳng có một điểm cân bằng tại $0$ với các trị riêng $\pm i\omega$, $\omega > 0$. Một phép đổi tọa độ tuyến tính đưa phần tuyến tính về dạng $x' = -\omega y$, $y' = \omega x$, một phép quay theo chiều dương; @alg:bif-lyapunov-coefficient chỉ ra một cách làm. Khi đó
$$ x' = -\omega y + f(x, y) , \qquad y' = \omega x + g(x, y) , $$ {#eq:bif-hopf-coordinates}
trong đó $f$ và $g$ cùng các đạo hàm cấp một của chúng triệt tiêu tại $0$.

::: definition def:bif-lyapunov-coefficient (Hệ số Lyapunov thứ nhất)
Với hệ @eq:bif-hopf-coordinates, khi mọi đạo hàm được lấy tại $0$, **hệ số Lyapunov thứ nhất** là
$$ a = \tfrac{1}{16} \big( f_{xxx} + f_{xyy} + g_{xxy} + g_{yyy} \big) + \tfrac{1}{16\omega} \big( f_{xy}(f_{xx} + f_{yy}) - g_{xy}(g_{xx} + g_{yy}) - f_{xx} g_{xx} + f_{yy} g_{yy} \big) . $$ {#eq:bif-lyapunov-coefficient}
:::

Đây là số $a = \operatorname{Re} c_1$ của dạng chuẩn @eq:bif-hopf-normal tại tham số tới hạn. Việc tìm phép đổi biến loại bỏ các số hạng bậc hai, rồi tìm hệ số bậc ba còn lại, dài nhưng trực tiếp; kết quả là @eq:bif-lyapunov-coefficient [@guckenheimer1983, Section 3.4]. Khi $f$ và $g$ không có số hạng bậc hai, ngoặc thứ hai triệt tiêu, và @exr:bif-hopf-average suy ra ngoặc thứ nhất bằng cách lấy trung bình $r'$ trên một vòng.

Giá trị của $a$ phụ thuộc vào tọa độ. Một phép đổi tuyến tính giữ dạng @eq:bif-hopf-coordinates là một phép quay theo sau bởi một phép co giãn $x \mapsto kx$, và phép co giãn nhân $a$ với $k^{-2}$. Vậy chỉ dấu của $a$ là một tính chất của hệ. Bán kính của quỹ đạo tuần hoàn, đại lượng có chứa $a$, được đo trong cùng hệ tọa độ đó.

::: example ex:bif-van-der-pol (Phương trình van der Pol)
Phương trình $x'' - (\mu - x^2) x' + x = 0$ là hệ $x' = y$, $y' = -x + (\mu - x^2) y$. Tại $0$, ma trận Jacobi $\left(\begin{smallmatrix} 0 & 1 \\ -1 & \mu \end{smallmatrix}\right)$ có các trị riêng $\frac{\mu}{2} \pm i\sqrt{1 - \mu^2/4}$, nên $\alpha(\mu) = \mu/2$ và $\omega(0) = 1$. Tại $\mu = 0$, phép quay đi sai chiều, và $v = -y$ đưa hệ về @eq:bif-hopf-coordinates: $x' = -v$, $v' = x - x^2 v$. Vậy $f = 0$ và $g = -x^2 v$, với $g_{xxv} = -2$ và mọi đạo hàm khác trong @eq:bif-lyapunov-coefficient bằng không. Do đó $a = -\frac18$. Theo @thm:bif-hopf dưới đây, một quỹ đạo tuần hoàn ổn định sinh ra khi $\mu$ đi qua $0$, với bán kính
$$ \sqrt{\frac{\alpha'(0) \mu}{|a|}} = \sqrt{\tfrac12 \cdot 8 \mu} = 2\sqrt\mu $$
ở bậc chính. @fig:bif-hopf-super so sánh điều này với các quỹ đạo tính bằng số.
:::

::: figure fig:bif-hopf-super {fig=n10-bif-hopf-super panels=3 width=1.0}
Phương trình van der Pol $x' = y$, $y' = -x + (\mu - x^2)y$. (a) Với $\mu = -0.1$, nghiệm xuất phát từ $(1, 0)$ xoắn vào điểm tiêu ổn định. (b) Với $\mu = 0.2$, các nghiệm xuất phát từ $(0.1, 0)$ và $(1.6, 0)$ tiến tới quỹ đạo tuần hoàn (màu nhấn). Nó cắt nửa dương của trục $x$ tại $0.8946$, gần với giá trị dự đoán $2\sqrt{0.2} = 0.8944$. (c) Biên độ, tức $x$ lớn nhất trên quỹ đạo tuần hoàn, theo $\mu$ (các chấm), và đường cong $2\sqrt\mu$.
:::

::: example ex:bif-brusselator (Brusselator)
Mô hình của Prigogine và Lefever cho một phản ứng hóa học dao động [@prigogine1968] là
$$ x' = A - (B + 1)x + x^2 y , \qquad y' = Bx - x^2 y , $$
với các hằng số $A, B > 0$. Điểm cân bằng duy nhất của nó là $(A, B/A)$, với ma trận Jacobi
$$ J = \begin{pmatrix} B - 1 & A^2 \\ -B & -A^2 \end{pmatrix} , \qquad \operatorname{tr} J = B - 1 - A^2 , \quad \det J = A^2 . $$
Với $B$ là tham số, các trị riêng là phức gần $B_c = 1 + A^2$, với $\alpha(B) = \frac12 (B - B_c)$ và $\omega(B_c) = A$. Trong các tọa độ $X = x - A$ và $Y = -A\big( (x - A) + (y - B/A) \big)$, hệ tại $B = B_c$ có dạng @eq:bif-hopf-coordinates với $\omega = A$, $g = 0$ và
$$ f = \Big( \frac1A - A \Big) X^2 - 2XY - X^3 - \frac1A X^2 Y . $$
Khi đó $f_{xx} = 2/A - 2A$, $f_{xy} = -2$, $f_{yy} = 0$, $f_{xxx} = -6$, $f_{xyy} = 0$, và
$$ a = \frac{-6}{16} + \frac{-2(2/A - 2A)}{16A} = -\frac{A^2 + 2}{8A^2} . $$
Vậy $a < 0$ với mọi $A$: khi $B$ tăng qua $1 + A^2$, điểm cân bằng mất tính ổn định và một dao động ổn định xuất hiện (@exr:bif-brusselator).
:::

::: algorithm alg:bif-lyapunov-coefficient (Hệ số Lyapunov thứ nhất)
1. đầu vào: một trường vectơ phẳng $V$ và một điểm cân bằng $p$ có ma trận Jacobi $J$ với vết $0$ và định thức $\omega^2 > 0$
2. gọi $v + iw$ là một vectơ riêng của $J$ ứng với $i\omega$; với $P$ là ma trận có các cột $w$ và $v$, các tọa độ $u$ cho bởi $x = p + Pu$ có phần tuyến tính $u' = (-\omega u_2, \omega u_1)$
3. viết trường theo các tọa độ $u$ dưới dạng $(-\omega u_2 + f, \; \omega u_1 + g)$
4. tính các đạo hàm của $f$ và $g$ cấp $2$ và $3$ tại $0$, bằng sai phân trung tâm với bước $h$
5. trả về $\omega$ và $a$ từ @eq:bif-lyapunov-coefficient
:::

```go file=examples/N10/continuation/continuation.go region=lyapunov
f := func(x, y float64) float64 { r, _ := U(x, y); return r + omega*y }
g := func(x, y float64) float64 { _, r := U(x, y); return r - omega*x }
a = Taylor(f, g).Coefficient(omega)
```

Bước 2 đúng vì $J(v + iw) = i\omega(v + iw)$ cho $Jv = -\omega w$ và $Jw = \omega v$, nên $J P = P \left(\begin{smallmatrix} 0 & -\omega \\ \omega & 0 \end{smallmatrix}\right)$. Vectơ riêng chỉ xác định sai khác một thừa số phức, và chương trình chuẩn hóa nó sao cho $|v|^2 + |w|^2 = 2$. Trong các tọa độ của chương trình, Brusselator với $A = 1$ có $a = -\frac14$ thay vì $-\frac38$, với cùng dấu. Phần kiểm thử của chương trình cũng đi theo trường một vòng từ $(r_0, 0)$ với $r_0 = 0.01$, và kiểm tra rằng độ dịch chuyển gần với $2\pi a r_0^3/\omega$, như @eq:bif-hopf-displacement dưới đây dự đoán.

## Định lý

::: theorem thm:bif-hopf (Rẽ nhánh Hopf)
Cho $V(x, \mu)$ là một họ $C^\infty$ các trường vectơ trên $\mathbb{R}^2$ với $V(0, \mu) = 0$. Giả sử $D_x V(0, \mu)$ có các trị riêng $\alpha(\mu) \pm i\omega(\mu)$ với $\alpha(0) = 0$, $\omega(0) > 0$ và $\alpha'(0) \ne 0$, và hệ số Lyapunov thứ nhất $a$ tại $\mu = 0$ khác $0$. Khi đó có một lân cận $U$ của $0$ và một $\mu_0 > 0$ sao cho với $0 < |\mu| < \mu_0$:

1. nếu $\alpha'(0)\mu / a < 0$, trường $V_\mu$ có đúng một quỹ đạo tuần hoàn trong $U$. Bán kính của nó, trong các tọa độ của @eq:bif-hopf-polar, là $\sqrt{-\alpha'(0)\mu/a} \, (1 + o(1))$, và chu kỳ của nó là $2\pi/\omega(0) + o(1)$. Nó hút các nghiệm lân cận nếu $a < 0$ và đẩy chúng nếu $a > 0$;
2. nếu $\alpha'(0)\mu / a > 0$, trường $V_\mu$ không có quỹ đạo tuần hoàn nào trong $U$.
:::

::: proof
Một phép đổi tọa độ tuyến tính phụ thuộc trơn vào $\mu$ đưa $D_x V(0, \mu)$ về dạng $\left(\begin{smallmatrix} \alpha & -\omega \\ \omega & \alpha \end{smallmatrix}\right)$. Theo @thm:bif-normal-form, một phép đổi tiếp theo $x = y + h_2(y) + h_3(y) + h_4(y)$, phụ thuộc trơn vào $\mu$, cho dạng cực @eq:bif-hopf-polar, và $a(0)$ là hệ số Lyapunov thứ nhất. Tọa độ cực suy biến tại $0$, nhưng $r' = \cos\theta \, x' + \sin\theta \, y'$ và $\theta' = (\cos\theta \, y' - \sin\theta \, x')/r$ là các hàm trơn của $(r, \theta, \mu)$, kể cả với $r \le 0$, vì $x'$ và $y'$ triệt tiêu tại $0$. Gần $r = 0$ ta có $\theta' > \omega(0)/2 > 0$, nên ta có thể dùng $\theta$ làm thời gian:
$$ \frac{dr}{d\theta} = R(r, \theta, \mu) = \frac{\alpha(\mu) r + a(\mu) r^3 + O(r^4)}{\omega(\mu) + O(r)} . $$
Cho $r(\theta; r_0, \mu)$ là nghiệm với $r(0) = r_0$, và $P(r_0, \mu) = r(2\pi; r_0, \mu)$. Đây là ánh xạ Poincaré của nửa dương trục $x$ (@thm:orb-poincare-map). Nó trơn, và $P(0, \mu) = 0$ vì $R(0, \theta, \mu) = 0$. Vậy **độ dịch chuyển**
$$ D(r_0, \mu) = \frac{P(r_0, \mu) - r_0}{r_0} = \int_0^1 P_r(s r_0, \mu) \, ds - 1 $$
cũng trơn, kể cả tại $r_0 = 0$.

Một quỹ đạo tuần hoàn trong một đĩa nhỏ quanh $0$ quấn một vòng quanh $0$, vì $\theta$ tăng, và nó gặp nửa dương của trục tại một điểm bất động của $P$. Ngược lại, một điểm bất động $r_0 > 0$ của $P$ cho một quỹ đạo tuần hoàn. Một điểm của trục quay trở lại sau vài vòng thì đã là một điểm bất động của $P$, vì $P$ tăng theo $r_0$. Thật vậy, các nghiệm khác nhau của phương trình vô hướng theo $r$ không thể cắt nhau. Vậy các quỹ đạo tuần hoàn gần $0$ tương ứng với các không điểm của $D$ với $r_0 > 0$.

Ta cần ba giá trị của $D$. Trên $r = 0$, phương trình tuyến tính $dr/d\theta = (\alpha/\omega) r$ cho $P_r(0, \mu) = e^{2\pi\alpha(\mu)/\omega(\mu)}$, nên
$$ D(0, \mu) = e^{2\pi\alpha(\mu)/\omega(\mu)} - 1 , \qquad D_\mu(0, 0) = \frac{2\pi\alpha'(0)}{\omega(0)} \ne 0 . $$
Với $\mu = 0$, $dr/d\theta = (a/\omega) r^3 + O(r^4)$, nên $r(\theta) = r_0 + O(r_0^3)$ và
$$ P(r_0, 0) = r_0 + \frac{2\pi a}{\omega} r_0^3 + O(r_0^4) , \qquad D(r_0, 0) = \frac{2\pi a}{\omega} r_0^2 + O(r_0^3) , $$ {#eq:bif-hopf-displacement}
với $a = a(0)$ và $\omega = \omega(0)$. Nói riêng, $D(0, 0) = D_r(0, 0) = 0$ và $D_{rr}(0, 0) = 4\pi a/\omega$.

Theo @thm:bder-implicit-function, gần $(0, 0)$ các không điểm của $D$ tạo thành một đường cong trơn $\mu = m(r_0)$ với $m(0) = 0$. Lấy đạo hàm hai lần $D(r_0, m(r_0)) = 0$ tại $r_0 = 0$ cho $m'(0) = -D_r/D_\mu = 0$ và
$$ m''(0) = -\frac{D_{rr}(0, 0)}{D_\mu(0, 0)} = -\frac{2a}{\alpha'(0)} . $$
Vậy $m(r_0) = k r_0^2 + O(r_0^3)$ với $k = -a/\alpha'(0) \ne 0$, và $m'(r_0) = 2k r_0 + O(r_0^2)$ có dấu của $k$ với $r_0 > 0$ nhỏ. Do đó $m$ đơn điệu ngặt trên $(0, \delta)$, với các giá trị cùng dấu với $k$. Với $\mu$ nhỏ cùng dấu với $k$, tức là với $\alpha'(0)\mu/a < 0$, có đúng một $r^* \in (0, \delta)$ với $m(r^*) = \mu$, và $r^{*2} = (\mu/k)(1 + o(1))$, đó là bán kính đã nêu. Với $\mu$ trái dấu thì không có. Điều này chứng minh các phần về sự tồn tại của 1 và 2.

Về tính ổn định, $P_r = 1 + D + r_0 D_r$, và $D(r^*, \mu) = 0$. Lấy đạo hàm một lần $D(r_0, m(r_0)) = 0$ cho $D_r = -D_\mu \, m'$, và $D_\mu(r^*, \mu) = D_\mu(0, 0) + o(1)$. Vậy
$$ P_r(r^*, \mu) = 1 - r^* D_\mu \, m'(r^*) = 1 + \frac{4\pi a}{\omega} r^{*2} (1 + o(1)) . $$
Nếu $a < 0$ thì giá trị này nằm trong $(0, 1)$, và $r^*$ là một điểm bất động hút của $P$ (@thm:orb-attracting): các nghiệm xuất phát gần quỹ đạo tuần hoàn tiến tới nó. Nếu $a > 0$ thì giá trị này lớn hơn $1$, và các nghiệm rời xa nó. Chu kỳ là $\int_0^{2\pi} d\theta/\theta'$ dọc theo quỹ đạo, và $\theta' = \omega(\mu) + O(r^*)$.
:::

Trong các tọa độ ban đầu, quỹ đạo tuần hoàn là ảnh của đường tròn bán kính $r^*$ qua một phép đổi biến bằng ánh xạ đồng nhất sai khác các số hạng bậc $2$. Vậy nó là một đường cong đóng cách một elip không quá $O(r^{*2})$.

## Trên tới hạn và dưới tới hạn

Hai dấu của $a$ cho hai bức tranh khác nhau. Lấy $\alpha'(0) > 0$, để điểm cân bằng hút với $\mu < 0$ và đẩy với $\mu > 0$.

- Nếu $a < 0$, rẽ nhánh là **trên tới hạn**. Quỹ đạo tuần hoàn ổn định tồn tại với $\mu > 0$, ở phía mà điểm cân bằng đã mất tính ổn định, và bán kính của nó tăng như $\sqrt\mu$. Một hệ đi qua $\mu = 0$ chuyển từ trạng thái nghỉ sang một dao động nhỏ, và trở lại khi $\mu$ giảm trở lại.
- Nếu $a > 0$, rẽ nhánh là **dưới tới hạn**. Một quỹ đạo tuần hoàn đẩy tồn tại với $\mu < 0$ và bao quanh điểm cân bằng ổn định. Nó co lại về điểm cân bằng khi $\mu \to 0$.

::: proposition prop:bif-subcritical (Rẽ nhánh Hopf dưới tới hạn)
Trong bối cảnh của @thm:bif-hopf, giả sử $\alpha'(0) > 0$ và $a > 0$, và làm việc trong các tọa độ của @eq:bif-hopf-polar. Có một $\delta > 0$ sao cho với $\mu > 0$ nhỏ, mọi nghiệm xuất phát trong đĩa $0 < r \le \delta$ đều rời khỏi nó. Với $\mu < 0$ nhỏ, các nghiệm xuất phát bên trong quỹ đạo tuần hoàn của @thm:bif-hopf dần tới $0$, và các nghiệm xuất phát giữa quỹ đạo và đường tròn $r = \delta$ rời khỏi đĩa.
:::

::: proof
Chọn $\delta$ sao cho $a(\mu) r^3 + O(r^4) \ge \frac{a}{2} r^3$ trong @eq:bif-hopf-polar với $0 < r \le \delta$ và mọi $\mu$ nhỏ, trong đó $a = a(0) > 0$. Với $\mu > 0$ ta có $\alpha(\mu) > 0$, nên $r' \ge \alpha r + \frac{a}{2} r^3 \ge \frac a2 r^3 > 0$ với $0 < r \le \delta$. Khi đó $r$ tăng, và nếu nó luôn không quá $\delta$ thì $r' \ge \frac a2 r(0)^3$ sẽ làm nó vượt mọi cận. Với $\mu < 0$, ánh xạ $P$ của chứng minh có đúng một điểm bất động $r^*$ trong $(0, \delta)$, và $P(r_0) < r_0$ với $r_0 < r^*$ vì $D(r_0, \mu) \to e^{2\pi\alpha/\omega} - 1 < 0$ khi $r_0 \to 0$. Vậy các điểm của trục bên trong quỹ đạo di chuyển đơn điệu tới một điểm bất động nhỏ hơn $r^*$, điểm đó chỉ có thể là $0$. Bên ngoài, $P(r_0) > r_0$, và cùng lập luận chỉ ra rằng quỹ đạo không thể ở lại trong đĩa.
:::

Vậy trong một rẽ nhánh dưới tới hạn, điểm cân bằng, ổn định với $\mu < 0$, có một miền hút mà kích thước co về $0$ khi $\mu \to 0$. Khi $\mu$ đi qua $0$, các nghiệm nhảy tới bất kỳ thứ gì hút chúng ở xa. Mô hình
$$ r' = \mu r + r^3 - r^5 , \qquad \theta' = 1 $$ {#eq:bif-subcritical-model}
có $a = 1$, và số hạng $-r^5$ cung cấp một tập hút ở xa. Các quỹ đạo tuần hoàn của nó là các đường tròn với $\mu + r^2 - r^4 = 0$, tức là $r^2 = \frac12 \big( 1 \pm \sqrt{1 + 4\mu} \big)$. Với $-\frac14 < \mu < 0$ có hai quỹ đạo: quỹ đạo nhỏ đẩy của @thm:bif-hopf và một quỹ đạo lớn hút. Chúng gặp nhau tại $\mu = -\frac14$, $r = 1/\sqrt2$, trong một rẽ nhánh gấp của các quỹ đạo tuần hoàn, và với $\mu < -\frac14$ không quỹ đạo nào tồn tại. Xuất phát từ trạng thái nghỉ với $\mu < 0$ và tăng $\mu$ qua $0$, hệ nhảy tới quỹ đạo lớn có bán kính khoảng $1$. Giảm $\mu$ trở lại, nó ở trên quỹ đạo lớn cho tới $\mu = -\frac14$, và chỉ khi đó mới rơi về trạng thái nghỉ. Đây là **hiện tượng trễ**: trên $(-\frac14, 0)$, trạng thái phụ thuộc vào lịch sử (@fig:bif-hopf-sub).

::: figure fig:bif-hopf-sub {fig=n10-bif-hopf-sub panels=2 width=1.0}
Mô hình @eq:bif-subcritical-model. (a) Với $\mu = -0.15$: điểm cân bằng ổn định, quỹ đạo tuần hoàn đẩy bán kính $0.4287$ (nét đứt) và quỹ đạo hút bán kính $0.9035$ (màu nhấn). Hai nghiệm xuất phát gần đường tròn nét đứt và rời khỏi nó về hai phía. (b) Bán kính của các quỹ đạo tuần hoàn theo $\mu$: nhánh hút (màu nhấn), nhánh đẩy (nét đứt) rời $r = 0$ tại $\mu = 0$, điểm gấp tại $\mu = -\frac14$, và vòng trễ (các mũi tên).
:::

::: check chk:bif-hopf
1. Tính hệ số Lyapunov thứ nhất của $x' = -y - x^3$, $y' = x - y^3$.
2. Với @eq:lzn-hopf-example, $\alpha(\mu) = \mu$ và $a = -1$. @thm:bif-hopf cho bán kính bằng bao nhiêu, và nó so với bán kính chính xác thế nào?
3. Trong @eq:bif-subcritical-model với $\mu = -0.1$, bán kính của hai quỹ đạo tuần hoàn là bao nhiêu, và một nghiệm xuất phát tại $r = 0.5$ tiến tới quỹ đạo nào?
:::
