---
title: Bài tập
source: content/N10-dynamical-systems/05-bifurcations/exercises.md
source_hash: "51f7f810"
translator: agent
reviewed_by: ""
---

::: exercise exr:bif-fold-flow {level=1}
Cho $x' = \mu - \cosh x$.

1. Tìm các điểm cân bằng với mỗi $\mu$ và tính ổn định của chúng.
2. Kiểm tra các điều kiện của @prop:foe-saddle-node tại $(x, \mu) = (0, 1)$.
3. Vẽ biểu đồ rẽ nhánh trong mặt phẳng $(\mu, x)$.
:::

::: exercise exr:bif-transcritical-flow {level=1}
Cho $x' = x(\mu - x)(1 + x)$.

1. Tìm các điểm cân bằng gần $0$ với $\mu$ nhỏ, và các trị riêng của chúng.
2. Kiểm tra các điều kiện @eq:bif-transcritical-test tại $(0, 0)$, và so sánh nhánh $q(\mu)$ cùng độ dốc của nó với @prop:bif-transcritical.
3. Điểm cân bằng nào hút với $\mu < 0$, và điểm nào hút với $\mu > 0$?
:::

::: exercise exr:bif-logistic-multiplier {level=1}
Với ánh xạ logistic $f_\mu(x) = \mu x(1 - x)$ và $\mu > 0$:

1. Tìm các nhân tử của các điểm bất động $0$ và $p_\mu = 1 - 1/\mu$.
2. Với $\mu$ nào thì mỗi điểm bất động hút?
3. Tại những giá trị nào của $\mu$ thì một nhân tử bằng $1$ hoặc $-1$, và rẽ nhánh nào của chương này xảy ra ở đó?
:::

::: exercise exr:bif-brusselator {level=1}
Với Brusselator của @ex:bif-brusselator:

1. Kiểm tra rằng $(A, B/A)$ là điểm cân bằng duy nhất, và tính vết và định thức của $J$ tại đó.
2. Chứng tỏ rằng các trị riêng đi qua trục ảo tại $B = 1 + A^2$, với $\alpha'(B_c) = \frac12$ và $\omega = A$.
3. Dùng $a = -(A^2 + 2)/(8A^2)$, tìm bán kính mà @thm:bif-hopf dự đoán trong các tọa độ $(X, Y)$ với $A = 1$ và $B = 2.03$.
:::

::: exercise exr:bif-normal-form-cubic {level=2}
1. Cho $f(x) = x + ax^2 + bx^3 + O(x^4)$. Chứng tỏ rằng phép đổi biến $x = y + cy^2$ cho $g(y) = y + ay^2 + by^3 + O(y^4)$ với mọi $c$, nên không thể thay đổi các hệ số bậc $2$ và $3$ theo cách này.
2. Với họ $x \mapsto x + \mu + x^2 + x^3$, chứng tỏ rằng các điểm bất động gần $0$ là các nghiệm của $\mu = -x^2(1 + x)$.
3. Đặt $y = x\sqrt{1 + x}$ với $x > -1$. Chứng tỏ rằng các điểm bất động trở thành $\mu = -y^2$, các điểm bất động của dạng chuẩn $y \mapsto y + \mu + y^2$, và $y$ tăng theo $x$ gần $0$.
:::

::: exercise exr:bif-lyapunov-system {level=2}
Tính hệ số Lyapunov thứ nhất @eq:bif-lyapunov-coefficient của:

1. $x' = -y + x^2$, $y' = x + x^2$;
2. $u' = y$, $y' = -u - u^2 + uy$, sau khi đưa nó về dạng @eq:bif-hopf-coordinates.

Với hệ thứ nhất, @alg:bif-lyapunov-coefficient cho $a = -0.25$, và trong các tọa độ của hàm `Normal` của nó, độ dịch chuyển sau một vòng từ $(0.01, 0)$ vào khoảng $-1.56 \cdot 10^{-6}$. So sánh điều này với @eq:bif-hopf-displacement.
:::

::: exercise exr:bif-flip-cubic {level=2}
Cho $f(x, \mu) = -(1 + \mu)x + x^3$.

1. Tính $\lambda(\mu)$ và $c$ trong @eq:bif-flip-coefficient. Ở phía nào của $\mu = 0$ thì @thm:bif-flip dự đoán một chu trình chu kỳ $2$, và chu trình đó có hút không?
2. Tìm chính xác chu trình, bằng cách giải $f(x) = -x$.
3. Chứng tỏ rằng nhân tử của nó là $(2\mu - 1)^2$, và so sánh với @eq:bif-flip-multiplier. Với $\mu > 0$ nào thì chu trình hút?
:::

::: exercise exr:bif-snic-integral {level=2}
Cho $\theta' = \mu - \sin^3\theta$ trên đường tròn.

1. Chứng tỏ rằng có các điểm cân bằng với $|\mu| \le 1$ và không có điểm nào với $\mu > 1$, và hai điểm cân bằng gặp nhau tại $\theta = \pi/2$ khi $\mu = 1$.
2. Khai triển $\sin^3\theta$ gần $\theta = \pi/2$ tới cấp hai.
3. Dùng lập luận sau @prop:bif-snic-period, tìm hằng số $C$ với $T(\mu)\sqrt{\mu - 1} \to C$ khi $\mu \to 1^+$.
:::

::: exercise exr:bif-henon-flip {level=2}
Với ánh xạ Hénon $(x, y) \mapsto (1 - ax^2 + y, \, bx)$ với $0 < b < 1$ và $a > 0$, xét điểm bất động có $x > 0$ (@ex:bif-henon-fold).

1. Chứng tỏ rằng đa thức đặc trưng của ma trận Jacobi tại một điểm bất động $(x, bx)$ là $\lambda^2 + 2ax\lambda - b$.
2. Chứng tỏ rằng $-1$ là một nhân tử khi và chỉ khi $x = (1 - b)/(2a)$, và điều này xảy ra tại $a_1 = \frac34 (1 - b)^2$.
3. Tìm $a_1$, điểm bất động và nhân tử thứ hai với $b = 0.3$.
:::

::: exercise exr:bif-delayed-logistic {level=2}
Với ánh xạ logistic có trễ $(x, y) \mapsto (y, \mu y(1 - x))$ của @ex:bif-delayed-logistic:

1. Tìm các nhân tử tại điểm bất động $(0, 0)$. Với $\mu > 0$ nào thì nó hút?
2. Chứng tỏ rằng các nhân tử tại $(p, p)$ là thực với $1 < \mu \le \frac54$ và nằm trong $(0, 1)$ ở đó.
3. Tìm argument của các nhân tử tại $\mu = 2$ và môđun của chúng tại $\mu = 2.1$.
:::

::: exercise exr:bif-subcritical-radii {level=2}
Với mô hình @eq:bif-subcritical-model:

1. Tìm bán kính của các quỹ đạo tuần hoàn với $-\frac14 < \mu < 0$ và với $\mu > 0$.
2. Quyết định tính ổn định của mỗi quỹ đạo, từ dấu của đạo hàm của $\mu r + r^3 - r^5$ theo $r$.
3. Chứng tỏ rằng đạo hàm này triệt tiêu tại điểm gấp $\mu = -\frac14$, $r = 1/\sqrt2$.
:::

::: exercise exr:bif-ns-model {level=2}
Cho $f_\mu(z) = e^{i\theta_0} z (1 + \mu - |z|^2)$ trên $\mathbb{C}$, với $\theta_0$ cố định.

1. Viết $f_\mu$ trong tọa độ cực.
2. Chứng tỏ rằng với $0 < \mu \le \frac12$, đường tròn $|z| = \sqrt\mu$ là bất biến và quỹ đạo của mọi $z$ với $0 < |z| < 1$ dần tới nó. Chứng tỏ rằng với $-1 < \mu \le 0$, các quỹ đạo với $0 < |z| < \sqrt{1 + \mu}$ dần tới $0$.
3. Số quay của $f_\mu$ trên đường tròn là bao nhiêu? Khi nào nó có các quỹ đạo tuần hoàn trên đó?
:::

::: exercise exr:bif-pitchfork-theorem {level=3}
Cho $f(x, \mu)$ là một họ $C^5$ trên $\mathbb{R}$ với $f(-x, \mu) = -f(x, \mu)$, và giả sử $f_x(0, 0) = 0$, $f_{x\mu}(0, 0) \ne 0$ và $f_{xxx}(0, 0) \ne 0$.

1. Chứng tỏ rằng $h(x, \mu) = f(x, \mu)/x$ thác triển thành một hàm $C^4$, chẵn theo $x$, với $h(0, 0) = 0$, $h_\mu(0, 0) = f_{x\mu}(0, 0)$ và $h_{xx}(0, 0) = \frac13 f_{xxx}(0, 0)$.
2. Chứng tỏ rằng gần $(0, 0)$, các điểm cân bằng của $x' = f(x, \mu)$ khác $0$ nằm trên một đường cong $\mu = m(x)$ với
$$ m(x) = -\frac{f_{xxx}(0, 0)}{6 f_{x\mu}(0, 0)} x^2 + O(x^4) . $$
3. Suy ra rằng với $\mu$ ở một phía của $0$ có hai điểm cân bằng $\pm x(\mu)$ ngoài $0$, với $x(\mu)^2 = -6 f_{x\mu} \mu / f_{xxx} \, (1 + o(1))$, và không có điểm nào ở phía kia. Chứng tỏ rằng chúng hút nếu $f_{xxx}(0, 0) < 0$.
4. Áp dụng điều này cho $x' = \mu \sin x - x^3$.
:::

::: exercise exr:bif-hopf-average {level=3}
Cho $x' = -\omega y + f(x, y)$, $y' = \omega x + g(x, y)$, trong đó $f$ và $g$ là các đa thức bậc ba thuần nhất, $f = f_{30}x^3 + f_{21}x^2 y + f_{12}xy^2 + f_{03}y^3$ và tương tự với $g$.

1. Chứng tỏ rằng trong tọa độ cực $r' = r^3 \Phi(\theta)$ và $\theta' = \omega + r^2 \Psi(\theta)$, với $\Phi(\theta) = \cos\theta \, f(\cos\theta, \sin\theta) + \sin\theta \, g(\cos\theta, \sin\theta)$.
2. Chứng tỏ rằng ánh xạ Poincaré của nửa dương trục $x$ là $P(r_0) = r_0 + \frac{r_0^3}{\omega} \int_0^{2\pi} \Phi(\theta) \, d\theta + O(r_0^5)$.
3. Tính giá trị trung bình của $\Phi$, và chứng tỏ rằng nó bằng $\frac18 (3f_{30} + f_{12} + g_{21} + 3g_{03})$, đó là @eq:bif-lyapunov-coefficient với hệ này.
:::

::: exercise exr:bif-transcritical-maps {level=3}
1. Cho $f(x, \mu)$ là một họ $C^2$ các ánh xạ của $\mathbb{R}$ với $f(0, \mu) = 0$, $f_x(0, 0) = 1$, $f_{x\mu}(0, 0) \ne 0$ và $f_{xx}(0, 0) \ne 0$. Dùng @prop:bif-transcritical, mô tả các điểm bất động gần $0$ với $\mu$ nhỏ và các nhân tử của chúng.
2. Áp dụng điều này cho $f(x, \mu) = x e^{\mu - x}$. Tìm chính xác điểm bất động thứ hai, và nhân tử của nó.
3. Điểm bất động nào hút với $\mu > 0$ nhỏ?
:::

::: exercise exr:bif-homoclinic-period {level=3}
Cho $u' = \lambda_+ u$, $v' = \lambda_- v$ với $\lambda_- < 0 < \lambda_+$ là điểm yên ngựa tuyến tính.

1. Tìm thời gian mà nghiệm xuất phát từ $(\delta, 1)$ với $0 < \delta < 1$ cần để đạt tới đường thẳng $u = 1$, và giá trị của $v$ tại đó.
2. Một quỹ đạo tuần hoàn gần một vòng lặp đồng luân đi vào hình vuông $[0, 1]^2$ tại $(\delta, 1)$ với $\delta$ tỉ lệ với $\mu_c - \mu$, và ở bên ngoài hình vuông một thời gian bị chặn. Suy ra rằng chu kỳ của nó là $-\ln(\mu_c - \mu)/\lambda_+ + O(1)$.
3. So sánh với các chu kỳ trong @ex:bif-homoclinic.
:::

::: exercise exr:bif-hopf-paper {level=4 source=marsden1976}
Bài báo năm 1942 của Hopf được dịch trong cuốn sách của Marsden và McCracken, kèm theo bình luận. Đọc bản dịch, và phát biểu định lý của Hopf cho một họ trường vectơ trên $\mathbb{R}^n$ trong đó một cặp trị riêng đi qua trục ảo và các trị riêng khác ở lại trong nửa mặt phẳng trái. Giải thích đa tạp tâm của @thm:stm-center-manifold quy nó về @thm:bif-hopf như thế nào, và Hopf đã giả thiết điều gì thay cho $a \ne 0$.
:::

::: exercise exr:bif-ns-proof {level=4 source=kuznetsov2004}
Theo [@kuznetsov2004, Sections 4.6 and 4.7], chứng minh @thm:bif-neimark-sacker trong trường hợp trên tới hạn. Trước hết chứng tỏ rằng dạng chuẩn đã cắt cụt có một đường tròn bất biến hút. Sau đó chứng tỏ rằng một đường cong bất biến đóng tồn tại tiếp qua các số hạng bậc $4$, như điểm bất động của một ánh xạ co trên một không gian các đường cong $r = R(\varphi)$.
:::

::: exercise exr:bif-continuation {level=2 compute=true}
Dùng @alg:bif-continuation cho các điểm bất động của họ bậc hai $x \mapsto \mu - x^2$, xuất phát tại $(x, \mu) = (0, 0)$ và đi theo cả hai hướng.

1. Tìm bằng tay điểm gấp và điểm lật trên nhánh $\mu = x^2 + x$.
2. Chạy chương trình, và so sánh các sự kiện nó báo cáo với các giá trị của bạn.
3. Tiếp nối tới $\mu = 1$, và tìm các nhân tử của hai điểm bất động tại đó.
:::

::: exercise exr:bif-lean {level=2 lean=true}
Chứng minh trong Lean rằng với $\mu \ne 0$, các điểm bất động của $x \mapsto \mu x(1 - x)$ trong $\mathbb{R}$ là $0$ và $1 - 1/\mu$: phát biểu rằng $\mu x(1 - x) = x$ đúng khi và chỉ khi $x = 0$ hoặc $x = 1 - 1/\mu$, và chứng minh nó bằng `field_simp` và `ring`.
:::
