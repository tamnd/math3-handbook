---
title: Đường trắc địa trên mặt tròn xoay
source: content/G3-curves-and-surfaces/08-geodesics/04-geo-clairaut.md
source_hash: "51fe02bf"
translator: agent
reviewed_by: ""
---

Hiếm khi giải được phương trình đường trắc địa dưới dạng đóng. Trên một mặt tròn xoay, các phép quay quanh trục là các phép đẳng cự, và tính đối xứng này cho một đại lượng không đổi dọc theo mỗi đường trắc địa. Nó đưa hệ cấp hai về một phương trình cấp một, mà ta có thể tích phân.

Trong mục này $\mathbf{x}(u, v) = (\varphi(v)\cos u, \varphi(v)\sin u, \psi(v))$ là một mặt tròn xoay với $\varphi > 0$, nên $r = \varphi(v)$ là khoảng cách đến trục. Ta không giả thiết đường cong sinh có tốc độ đơn vị. Khi đó $E = \varphi^2$, $F = 0$ và $G = \varphi'^2 + \psi'^2$, một hàm chỉ của $v$, và @eq:egr-christoffel-orthogonal cho
$$ \Gamma^1_{12} = \frac{\varphi'}{\varphi} , \qquad \Gamma^2_{11} = -\frac{\varphi\varphi'}{G} , \qquad \Gamma^2_{22} = \frac{G'}{2G} , $$ {#eq:geo-revolution-symbols}
còn ba ký hiệu kia bằng không. Với $G = 1$ đây là các ký hiệu của @ex:egr-revolution.

## Hệ thức Clairaut

Cho $\boldsymbol{\gamma}(t) = \mathbf{x}(u(t), v(t))$ là một đường cong có tốc độ đơn vị, và cho $\theta \in [0, \pi]$ là góc giữa $\boldsymbol{\gamma}'$ và vĩ tuyến qua $\boldsymbol{\gamma}(t)$, tức là giữa $\boldsymbol{\gamma}'$ và $\mathbf{x}_u$. Vì $\langle \boldsymbol{\gamma}', \mathbf{x}_u \rangle = Eu' = \varphi^2 u'$ và $\lVert \mathbf{x}_u \rVert = \varphi$,
$$ \cos\theta = \varphi\,u' , \qquad r\cos\theta = \varphi^2 u' . $$ {#eq:geo-clairaut-angle}

::: theorem thm:geo-clairaut (Hệ thức Clairaut)
Cho $\boldsymbol{\gamma}$ là một đường trắc địa có tốc độ đơn vị trên mặt tròn xoay. Khi đó
$$ r\cos\theta = \varphi^2 u' = c $$ {#eq:geo-clairaut-integral}
là hằng số dọc theo $\boldsymbol{\gamma}$. Đây là **hệ thức Clairaut**. Ngược lại, một đường cong có tốc độ đơn vị mà $\varphi^2 u'$ là hằng số, và không là một vĩ tuyến trên bất kỳ khoảng nào của $t$, là một đường trắc địa.
:::

::: proof
Với @eq:geo-revolution-symbols, phương trình thứ nhất của @eq:geo-equations là $u'' + 2(\varphi'/\varphi)\,u'v' = 0$. Nhân nó với $\varphi^2$. Vì $(\varphi^2)' = 2\varphi\varphi' v'$, nó trở thành $(\varphi^2 u')' = 0$. Vậy phương trình thứ nhất đúng khi và chỉ khi $\varphi^2 u'$ là hằng số, và theo @eq:geo-clairaut-angle đại lượng này là $r\cos\theta$.

Với chiều ngược lại, phương trình thứ nhất đúng, và ta phải chứng minh phương trình thứ hai. Đường cong có tốc độ đơn vị, nên $\varphi^2 u'^2 + G\,v'^2 = 1$. Đạo hàm của đẳng thức này là
$$ 2\varphi\varphi' v'\,u'^2 + 2\varphi^2 u'u'' + G' v'^3 + 2G\,v'v'' = 0 . $$
Theo phương trình thứ nhất, $\varphi^2 u'' = -2\varphi\varphi'\,u'v'$, nên số hạng thứ hai là $-4\varphi\varphi'\,u'^2 v'$, và
$$ 2G\,v' \Big( v'' - \frac{\varphi\varphi'}{G}\,u'^2 + \frac{G'}{2G}\,v'^2 \Big) = 0 . $$
Biểu thức trong ngoặc là vế trái của phương trình thứ hai. Vậy phương trình thứ hai đúng ở nơi $v' \ne 0$. Nếu $v' = 0$ trên một khoảng thì trên đó đường cong là một vĩ tuyến. Nếu không, các điểm có $v' \ne 0$ là trù mật, và do tính liên tục phương trình thứ hai đúng ở mọi nơi.
:::

::: lean thm:geo-clairaut
:::

Một kinh tuyến có $u' = 0$, nên $c = 0$. Một vĩ tuyến $v = v_0$ có tốc độ đơn vị có $\theta = 0$ và $c = \varphi(v_0)$, là hằng số, nhưng nó chỉ là đường trắc địa khi $\varphi'(v_0) = 0$, như @eq:geo-kg-lines đã chỉ ra. Đó là lý do chiều ngược lại loại trừ các vĩ tuyến. Trên mặt trụ $r = 1$, và hệ thức Clairaut nói rằng $\theta$ là hằng số: các đường trắc địa là các đường đinh ốc của @prop:geo-cylinder.

@fig:geo-clairaut cho thấy một đường trắc địa của một mặt thắt hẹp ở giữa. Khi nó leo vào phần hẹp, $r$ giảm, nên $\cos\theta$ tăng và đường trắc địa rẽ dần về phía các vĩ tuyến.

::: figure fig:geo-clairaut {fig=g3-geo-clairaut width=1.0}
Trái: một đường trắc địa của mặt tròn xoay với $\varphi(v) = 1 + 0.35\sin(1.5v)$ và $\psi(v) = v$, từ $v = -2$ đến $v = 2$, cùng góc $\theta$ giữa đường trắc địa và vĩ tuyến tại một điểm. Phải: dọc theo đường trắc địa, như các hàm của độ dài cung $s$, bán kính $r$, cosin của $\theta$, và tích $r\cos\theta$ của chúng, luôn không đổi. Máy tính đã giải @eq:geo-equations bằng phương pháp Runge-Kutta của @alg:geo-integrate và kiểm tra rằng tốc độ luôn bằng $1$ và $r\cos\theta$ luôn không đổi, với sai số $10^{-9}$.
:::

## Đường trắc địa từ hằng số

Hệ thức Clairaut cho ta biết một đường trắc địa có thể đi đến đâu. Vì $\lvert \cos\theta \rvert \le 1$, một đường trắc địa với hằng số $c$ nằm trong miền $r \ge \lvert c \rvert$, và ở nơi $r = \lvert c \rvert$ nó tiếp xúc với vĩ tuyến. Từ $\varphi^2 u' = c$ và $\varphi^2 u'^2 + G\,v'^2 = 1$ ta được
$$ u' = \frac{c}{\varphi^2} , \qquad v'^2 = \frac{\varphi^2 - c^2}{G\,\varphi^2} . $$ {#eq:geo-clairaut-speeds}
Vậy $v$ đơn điệu trên mỗi khoảng mà $r > \lvert c \rvert$, và ở đó vết là đồ thị của một hàm $u(v)$ với
$$ \frac{du}{dv} = \pm \frac{c\,\sqrt{G}}{\varphi\,\sqrt{\varphi^2 - c^2}} . $$ {#eq:geo-clairaut-quadrature}
Tại một điểm mà $\varphi(v_1) = \lvert c \rvert \ne 0$ và $\varphi'(v_1) \ne 0$ ta có $v' = 0$, và phương trình thứ hai của @eq:geo-equations cho
$$ v'' = \frac{\varphi\varphi'}{G}\,u'^2 = \frac{c^2\,\varphi'}{\varphi^3\,G} \ne 0 . $$ {#eq:geo-turning}
Vậy $v$ có một cực tiểu hoặc cực đại chặt tại đó, và đường trắc địa chạm vào vĩ tuyến $r = \lvert c \rvert$ rồi quay lại. Dấu của $v''$ là dấu của $\varphi'$, nên đường trắc địa quay lại về phía phần rộng hơn của mặt.

## Mặt xuyến

Trên mặt xuyến với $\varphi(v) = A + R\cos v$ và $\psi(v) = R\sin v$, trong đó $A > R > 0$, bán kính $r$ chạy từ $A - R$ trên xích đạo trong đến $A + R$ trên xích đạo ngoài. Hệ thức Clairaut phân loại các đường trắc địa theo hằng số $c$ của chúng. Cho $c \ge 0$, sau một phép đối xứng nếu cần.

Nếu $c = 0$, đường trắc địa là một đường tròn kinh tuyến. Nếu $c < A - R$, thì $r > c$ ở mọi nơi, và theo @eq:geo-clairaut-speeds $v'^2 \ge ((A - R)^2 - c^2)/(R^2(A + R)^2) > 0$. Vậy $v$ đơn điệu với tốc độ bị chặn dưới, và đường trắc địa quấn quanh ống hết vòng này đến vòng khác, qua lỗ và vòng ra bên ngoài. Nếu $A - R < c < A + R$, đường trắc địa nằm trong phần ngoài nơi $r \ge c$, giữa hai vĩ tuyến có $\varphi(v) = c$. Tại các vĩ tuyến này $\varphi' = -R\sin v \ne 0$, nên theo @eq:geo-turning nó quay lại tại mỗi vĩ tuyến. Nó dao động giữa chúng và không bao giờ đến xích đạo trong. Nếu $c = A + R$, đường trắc địa là xích đạo ngoài. Nếu $c = A - R$, đường trắc địa là xích đạo trong hoặc không bao giờ đến đó: một đường trắc địa chạm vào xích đạo trong sẽ tiếp xúc với nó tại đó, và do tính duy nhất nó sẽ là xích đạo.

@fig:geo-opening, ở đầu chương, cho thấy cả hai loại trên mặt xuyến với $A = 2$ và $R = 0.8$, xuất phát từ một điểm theo mười hai hướng. Các đường xuất phát gần hướng của vĩ tuyến có $c$ gần $r$ và dao động trên phần ngoài. Các đường xuất phát gần hướng của kinh tuyến có $c$ nhỏ và quấn qua lỗ.

::: check chk:geo-clairaut
1. Một đường trắc địa của mặt cầu đơn vị có hằng số Clairaut $c = 1/2$. Vĩ độ cao nhất mà nó đạt tới là bao nhiêu? Nó là đường tròn lớn nào?
2. Vì sao hệ thức Clairaut cho ngay các đường trắc địa của mặt trụ?
3. Trên mặt xuyến với $A = 2$ và $R = 0.8$, một đường trắc địa xuất phát trên xích đạo ngoài với góc $\theta$ so với nó. Với những $\theta$ nào thì nó đến được xích đạo trong?
:::
