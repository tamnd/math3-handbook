---
title: "Các nhân có công thức tường minh"
source: content/N15-several-complex-variables/11-bergman-kernel/03-berg-examples.md
source_hash: "516e5eb6"
translator: agent
reviewed_by: ""
---

Đối với hầu hết các miền, không ai viết ra được một hệ trực chuẩn. Đối với một miền Reinhardt, các đơn thức trực giao với nhau, và nhân là một chuỗi lũy thừa.

::: proposition prop:berg-reinhardt (Các đơn thức trên một miền Reinhardt) {lean="none: thư viện không có mệnh đề này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một miền Reinhardt, và gọi $\Lambda$ là tập tất cả các $\nu \in \mathbb{Z}^n$ sao cho $z^\nu$ chỉnh hình trên $\Omega$ và thuộc $L^2(\Omega)$. Khi đó các đơn thức $z^\nu$ với $\nu \in \Lambda$ trực giao với nhau, và sau khi chia cho chuẩn của chúng, chúng lập thành một hệ trực chuẩn đầy đủ của $A^2(\Omega)$. Vậy
$$ K_\Omega(z, w) = \sum_{\nu \in \Lambda} \frac{z^\nu \, \overline{w}^{\, \nu}}{\lVert z^\nu \rVert^2} . $$ {#eq:berg-monomials}
:::

::: proof
Cho $f \in A^2(\Omega)$ có chuỗi Laurent $f = \sum_\nu c_\nu z^\nu$ của @thm:hart-laurent. Tập các điểm có một $z_j = 0$ nào đó có độ đo 0. Trong tọa độ cực $z_j = \rho_j e^{i\theta_j}$ đối với từng biến, ta có
$$ \int_\Omega h \, d\lambda = \int_{\lvert \Omega \rvert^*} \Bigl( \int_{[0, 2\pi]^n} h(\rho_1 e^{i\theta_1}, \ldots, \rho_n e^{i\theta_n}) \, d\theta \Bigr) \rho_1 \cdots \rho_n \, d\rho $$ {#eq:berg-polar}
với $h \ge 0$ và với $h$ khả tích. Với mỗi $\rho \in \lvert \Omega \rvert^*$ cố định, chuỗi Laurent hội tụ đều trên hình xuyến $T_\rho$. Vậy ta có thể lấy tích phân từng số hạng:
$$ \int \lvert f \rvert^2 \, d\theta = (2\pi)^n \sum_\nu \lvert c_\nu \rvert^2 \rho^{2\nu} , \qquad \int \overline{z^\nu} f \, d\theta = (2\pi)^n c_\nu \, \rho^{2\nu} . $$
Cùng với @eq:berg-polar, công thức thứ nhất cho ta $\lVert f \rVert^2 = \sum_\nu \lvert c_\nu \rvert^2 \lVert z^\nu \rVert^2$. Vậy $c_\nu \ne 0$ chỉ khi $\nu \in \Lambda$. Nếu $\Omega$ có một điểm với $z_j = 0$ thì không có số $\nu_j$ âm nào xuất hiện, theo phần 2 của @thm:hart-laurent. Công thức thứ hai cho ta $(z^\nu, f) = c_\nu \lVert z^\nu \rVert^2$ với $\nu \in \Lambda$. Với $f = z^\mu$, đây là tính trực giao. Hai công thức này gộp lại chính là phần 3 của @thm:hilb-parseval, nên hệ này đầy đủ.
:::

## Hình cầu và đa đĩa

::: proposition prop:berg-ball (Hình cầu và đa đĩa) {lean="none: thư viện không có mệnh đề này"}
Cho $n \ge 1$. Với $\alpha \in \mathbb{N}_0^n$, ta có $\lVert z^\alpha \rVert^2 = \frac{\pi^n \alpha!}{(\lvert \alpha \rvert + n)!}$ trên hình cầu đơn vị $B_n$, và
$$ K_{B_n}(z, w) = \frac{n!}{\pi^n} \, \frac{1}{(1 - \langle z, w \rangle)^{n+1}} , \qquad K_{\Delta^n}(z, w) = \prod_{j=1}^n \frac{1}{\pi (1 - z_j \bar w_j)^2} . $$ {#eq:berg-ball}
:::

::: proof
*Các chuẩn trên hình cầu.* Với $n = 1$, đây là @eq:berg-disc-norm. Cho $n \ge 2$, $z = (z', z_n)$ và $\alpha = (\alpha', a)$. Với $z_n$ cố định, điểm $z'$ chạy khắp hình cầu bán kính $\sqrt{1 - \lvert z_n \rvert^2}$ trong $\mathbb{C}^{n-1}$. Đặt $b = \lvert \alpha' \rvert + n - 1$. Bằng một phép vị tự và bằng quy nạp, ta được
$$ \lVert z^\alpha \rVert^2 = \int_\Delta \lvert z_n \rvert^{2a} (1 - \lvert z_n \rvert^2)^b \, d\lambda \cdot \frac{\pi^{n-1} \alpha'!}{b!} = \pi \int_0^1 x^a (1 - x)^b \, dx \cdot \frac{\pi^{n-1} \alpha'!}{b!} . $$
Tích phân từng phần $b$ lần cho ta $\int_0^1 x^a (1-x)^b \, dx = \frac{a! \, b!}{(a + b + 1)!}$. Đây là khẳng định cần chứng minh, vì $a + b + 1 = \lvert \alpha \rvert + n$.

*Tổng.* Đặt $t = \langle z, w \rangle$, khi đó $\lvert t \rvert < 1$. Theo công thức khai triển đa thức, $\sum_{\lvert \alpha \rvert = m} \frac{m!}{\alpha!} z^\alpha \bar w^\alpha = t^m$. Vậy @eq:berg-monomials trở thành
$$ \frac{1}{\pi^n} \sum_{m=0}^\infty \frac{(m + n)!}{m!} \, t^m = \frac{n!}{\pi^n} \sum_{m=0}^\infty \binom{m+n}{n} t^m = \frac{n!}{\pi^n (1 - t)^{n+1}} . $$

*Đa đĩa.* Ở đây $\lVert z^\alpha \rVert^2 = \prod_j \frac{\pi}{\alpha_j + 1}$, và chuỗi là tích của $n$ chuỗi @eq:berg-disc-kernel.
:::

Trong cả hai trường hợp, nhân tại $0$ là nghịch đảo của thể tích. Tại điểm $(\frac12, 0)$ của $\mathbb{C}^2$, ta được
$$ K_{B_2} = \frac{2}{\pi^2 (3/4)^3} = 0.4803 , \qquad K_{\Delta^2} = \frac{1}{\pi^2 (3/4)^2} = 0.1801 . $$ {#eq:berg-half}
@fig:berg-levels cho thấy các giá trị của $K_\Omega(z, z)$ trên hai miền này. Trên hình cầu, mỗi tập mức là một mặt cầu, và nhân dần tới vô cùng tại toàn bộ biên. Trên song đĩa, các tập mức có phương trình $(1 - \lvert z \rvert^2)(1 - \lvert w \rvert^2) = c$, và chúng tiến lại gần góc.

::: figure fig:berg-levels {fig=n15-berg-levels width=0.95 panels=2}
Các tập mức của $K_\Omega((z, w), (z, w))$ trong mặt phẳng của $\lvert z \rvert$ và $\lvert w \rvert$, ứng với các giá trị $2^k / \pi^2$ với $k = 2, \ldots, 7$. Bên trái: hình cầu. Bên phải: song đĩa.
:::

## Một ellipsoid

::: example ex:berg-ellipsoid (Nhân của miền $\lvert z \rvert^2 + \lvert w \rvert^4 < 1$)
Cho $E = \{ \lvert z \rvert^2 + \lvert w \rvert^4 < 1 \} \subset \mathbb{C}^2$. Trước hết ta lấy tích phân theo $z$, rồi đặt $t = \lvert w \rvert^4$:
$$ \lVert z^a w^b \rVert^2 = \frac{\pi}{a+1} \int_{\Delta} \lvert w \rvert^{2b} (1 - \lvert w \rvert^4)^{a+1} \, d\lambda(w) = \frac{\pi^2}{2(a+1)} \int_0^1 t^{\frac{b-1}{2}} (1 - t)^{a+1} \, dt . $$ {#eq:berg-ellipsoid-norm}
Với $c = \frac{b+3}{2}$ và tích phân beta (@prop:gz-beta-gamma), số này là $\frac{\pi^2 \, a! \, \Gamma(c)}{(b+1) \, \Gamma(a + 1 + c)}$. Với $a = b = 0$, đó là thể tích $\frac23 \pi^2 = 6.580$. Ta tính tổng @eq:berg-monomials cho hai điểm $(z, w)$ và $(z', w')$ với $x = z \overline{z'}$ và $y = w \overline{w'}$, trước hết theo $a$. Theo chuỗi nhị thức, $\sum_a \frac{\Gamma(a + 1 + c)}{a! \, \Gamma(c)} x^a = c \, (1 - x)^{-c-1}$. Đặt $s = \sqrt{1 - x}$, là căn có phần thực dương, và $q = y / s$. Khi đó
$$ K_E = \frac{1}{2\pi^2 s^5} \sum_{b=0}^\infty (b+1)(b+3) \, q^b = \frac{1}{2\pi^2 s^5} \cdot \frac{3 - q}{(1 - q)^3} = \frac{3 s - y}{2 \pi^2 s^3 (s - y)^3} . $$ {#eq:berg-ellipsoid}
Ở đây $\lvert q \rvert < 1$, vì $\lvert w \rvert^4 \lvert w' \rvert^4 < (1 - \lvert z \rvert^2)(1 - \lvert z' \rvert^2) \le \lvert 1 - x \rvert^2 = \lvert s \rvert^4$.

Trên đường chéo, $K_E$ bằng $0.1520$ tại tâm, bằng $0.3120$ khi $\lvert z \rvert^2 = \frac14$, $w = 0$, và bằng $0.3302$ khi $z = 0$, $\lvert w \rvert^2 = \frac14$.
:::

## Các miền có lỗ

::: example ex:berg-annulus (Một hình vành khăn)
Cho $0 < r < 1$ và $A = \{ r < \lvert z \rvert < 1 \}$. Mọi lũy thừa $z^k$ với $k \in \mathbb{Z}$ đều thuộc $A^2(A)$. Với $k \ne -1$, ta có $\lVert z^k \rVert^2 = \pi \frac{1 - r^{2k+2}}{k+1}$, và trường hợp ngoại lệ là
$$ \lVert z^{-1} \rVert^2 = 2\pi \int_r^1 \frac{d\varrho}{\varrho} = 2\pi \log \frac1r . $$
Đặt $t = z \bar w$ và gom các lũy thừa $k - 1$ và $-k - 1$ với $k \ge 1$. Ta được
$$ \pi t \, K_A(z, w) = \frac{1}{2 \log(1/r)} + \sum_{k=1}^\infty \frac{k}{1 - r^{2k}} \Bigl( t^k + \Bigl( \frac{r^2}{t} \Bigr)^{k} \Bigr) . $$ {#eq:berg-annulus}
@fig:berg-annulus cho thấy các giá trị trên đường chéo với $r = 0.1$. Khi $\lvert z \rvert = 0.8$, các giá trị đối với hình vành khăn và đối với đĩa là $2.575$ và $2.456$. Ở gần lỗ, nhân của hình vành khăn lớn hơn nhiều: khi $\lvert z \rvert = 0.15$, nhân này bằng $23.8$, còn nhân của đĩa bằng $0.33$.
:::

::: figure fig:berg-annulus {fig=n15-berg-annulus width=0.75}
Nhân $K(z, z)$ theo $\lvert z \rvert$ đối với hình vành khăn $0.1 < \lvert z \rvert < 1$ (đường liền) và đối với đĩa (đường nét đứt).
:::

Nếu ta chỉ bỏ đi tâm của đĩa thì nhân không thay đổi. Một hàm chỉnh hình bình phương khả tích trên $\Delta \setminus \{0\}$ không có lũy thừa âm nào trong chuỗi Laurent, vì $\int \lvert z \rvert^{-2k} \, d\lambda = \infty$ với $k \ge 1$ (@exr:berg-punctured).

::: example ex:berg-triangle (Tam giác Hartogs)
Cho $T = \{ (z, w) : \lvert z \rvert < \lvert w \rvert < 1 \}$. Ánh xạ $F(z, w) = (z / w, w)$ song chỉnh hình từ $T$ lên $\Delta \times (\Delta \setminus \{0\})$, với $\det F' = \frac1w$. Theo @prop:berg-reinhardt và nhận xét vừa rồi, nhân của ảnh là nhân của song đĩa. Vậy @thm:berg-transform cho ta
$$ K_T\bigl( (z, w), (z', w') \bigr) = \frac{1}{w \overline{w'}} \cdot \frac{1}{\pi^2 \bigl( 1 - \frac{z \overline{z'}}{w \overline{w'}} \bigr)^2 (1 - w \overline{w'})^2} = \frac{w \overline{w'}}{\pi^2 (w \overline{w'} - z \overline{z'})^2 (1 - w \overline{w'})^2} . $$ {#eq:berg-triangle}
Trên đường chéo với $z = 0$, giá trị này là $\frac{1}{\pi^2 \lvert w \rvert^2 (1 - \lvert w \rvert^2)^2}$.
:::

## Không điểm

Trên hình cầu, đa đĩa và ellipsoid $E$, nhân không có không điểm. Theo @thm:berg-transform, tính chất này không thay đổi qua các ánh xạ song chỉnh hình. Vậy mỗi miền đơn liên $D \ne \mathbb{C}$ trong mặt phẳng có nhân khác 0 tại mọi điểm, vì miền đó là một bản sao của $\Delta$ (@thm:rmt-riemann-mapping).

Hình vành khăn thì khác. Với $r = \frac{1}{10}$ và $w = -z$, số $t = -\lvert z \rvert^2$ âm, và vế phải của @eq:berg-annulus là số thực. Vế phải này bằng $0.050$ khi $\lvert z \rvert^2 = 0.1$, và dần đến $-0.053$ khi $\lvert z \rvert \to 1$. Vậy $K_A(z, -z) = 0$ tại một $z$ nào đó, ở gần $\lvert z \rvert = 0.568$. @exr:berg-annulus-zeros chứng minh điều này cho mọi $r \le \frac1{10}$. Một không điểm của nhân có nghĩa là các hàm $K_z$ và $K_{-z}$ trực giao trong $A^2(A)$.

::: check chk:berg-examples
1. Tính $K_{B_2}$ tại cặp điểm $(\frac12, 0)$ và $(0, \frac12)$, và tại cặp điểm $(\frac12, 0)$ và $(\frac i2, 0)$.
2. Vì sao $z^{-1}$ không thuộc $A^2(\Delta \setminus \{0\})$, mặc dù hàm này, dưới dạng $w^{-1}$, thuộc $A^2(T)$ trên tam giác Hartogs $T$?
3. Trên những miền nào trong các miền $B_2$, $\Delta^2$, $E$, $T$ thì $K_\Omega(z, z)$ bị chặn ở gần một điểm biên nào đó?
:::
