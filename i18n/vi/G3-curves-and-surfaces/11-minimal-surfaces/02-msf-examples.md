---
title: "Các ví dụ"
source: content/G3-curves-and-surfaces/11-minimal-surfaces/02-msf-examples.md
source_hash: "c45cca5b"
translator: agent
reviewed_by: ""
---

Mục này tập hợp các mặt cực tiểu cổ điển: mặt phẳng, mặt dây xích, mặt đinh ốc, mặt Scherk và mặt Enneper. Nó chứng minh rằng mặt dây xích là mặt cực tiểu tròn xoay duy nhất ngoài mặt phẳng, và phát biểu định lý Catalan về các mặt kẻ cực tiểu.

## Mặt phẳng

Một mặt phẳng có $N$ không đổi, nên $dN_p = 0$ và $H = 0$ tại mọi điểm. Một mặt liên thông với $k_1 = k_2 = 0$ ở khắp nơi là một mảnh của một mặt phẳng theo @thm:gmap-umbilical. Vậy các mảnh mở liên thông của mặt phẳng là những mặt cực tiểu liên thông duy nhất mà mọi điểm đều là [[planar-point|điểm dẹt]].

## Mặt dây xích

**Mặt dây xích** là mặt tròn xoay sinh bởi đường dây xích $r = a\cosh(z/a)$ với $a > 0$ quay quanh trục $z$. Trong @ex:ffm-catenoid nó có $a = 1$ và bản đồ đẳng nhiệt $\mathbf{c}(u, v) = (\cosh v\cos u, \cosh v\sin u, v)$. Để thấy rằng nó là cực tiểu, và không có mặt nào khác thuộc loại này, ta tính $H$ cho một mặt tròn xoay có đường cong sinh là một đồ thị $r = \rho(z)$:
$$ \mathbf{x}(u, z) = \big( \rho(z)\cos u, \ \rho(z)\sin u, \ z \big) , \qquad \rho > 0 . $$ {#eq:msf-revolution}

::: lemma lem:msf-revolution-mean (Độ cong trung bình của một mặt tròn xoay)
Bản đồ @eq:msf-revolution có
$$ H = \frac{\rho\rho'' - 1 - \rho'^2}{2\rho \, (1 + \rho'^2)^{3/2}} $$
với pháp tuyến đơn vị $N = (\cos u, \sin u, -\rho')/\sqrt{1 + \rho'^2}$.
:::

::: proof
Ta có $\mathbf{x}_u = (-\rho\sin u, \rho\cos u, 0)$ và $\mathbf{x}_z = (\rho'\cos u, \rho'\sin u, 1)$. Vậy $E = \rho^2$, $F = 0$, $G = 1 + \rho'^2$, và $\mathbf{x}_u \times \mathbf{x}_z = \rho \, (\cos u, \sin u, -\rho')$ cho $N$. Với $w = \sqrt{1 + \rho'^2}$, các đạo hàm cấp hai $\mathbf{x}_{uu} = (-\rho\cos u, -\rho\sin u, 0)$, $\mathbf{x}_{uz} = (-\rho'\sin u, \rho'\cos u, 0)$ và $\mathbf{x}_{zz} = (\rho''\cos u, \rho''\sin u, 0)$ cho $e = -\rho/w$, $f = 0$ và $g = \rho''/w$. Theo @eq:msf-mean,
$$ H = \frac{eG + gE}{2EG} = \frac{-\rho w^2 + \rho''\rho^2}{2 w \rho^2 w^2} = \frac{\rho\rho'' - 1 - \rho'^2}{2\rho w^3} . $$
:::

::: lean lem:msf-revolution-mean
:::

Vậy đồ thị tròn xoay là cực tiểu khi và chỉ khi $\rho\rho'' = 1 + \rho'^2$. Đường dây xích $\rho = a\cosh((z - b)/a)$ là nghiệm của phương trình này, vì
$$ \rho\rho'' = a\cosh\frac{z - b}{a} \cdot \frac1a \cosh\frac{z - b}{a} = \cosh^2\frac{z - b}{a} = 1 + \sinh^2\frac{z - b}{a} = 1 + \rho'^2 . $$
Vậy mặt dây xích là cực tiểu. Một mảnh của nó được vẽ trong @fig:msf-catenoid.

::: figure fig:msf-catenoid {fig=g3-msf-catenoid width=1.0}
Trái: mặt dây xích $r = \cosh z$ với $\lvert z \rvert \le 1.2$, cùng các kinh tuyến và vĩ tuyến của nó. Phải: các mặt dây xích $r = a\cosh(z/a)$ đi qua hai vòng tròn bán kính $1$ ở các độ cao $\pm c$, với ba giá trị của $c$. Với $c$ dưới giá trị tới hạn $c^* \approx 0.6627$ có hai mặt dây xích, một mặt rộng và một mặt hẹp; với $c = c^*$ chúng gặp nhau, và với $c$ lớn hơn thì không có mặt nào.
:::

::: theorem thm:msf-catenoid (Mặt dây xích) {lean="none: thư viện này chỉ có việc mặt catenoid là cực tiểu, chưa có việc mặt tròn xoay cực tiểu là mặt phẳng hoặc catenoid"}
Một mặt cực tiểu tròn xoay liên thông là một mảnh của một mặt phẳng vuông góc với trục hoặc một mảnh của một mặt dây xích.
:::

::: proof
Cho đường cong sinh là một đường cong $(r(s), z(s))$ có tốc độ đơn vị với $r > 0$, với $s$ thuộc một khoảng mở $I$. Gọi $J$ là tập mở các $s \in I$ có $z'(s) \ne 0$.

**Bước 1: các mảnh nơi $z' \ne 0$.** Cho $(\alpha, \beta)$ là một khoảng của $J$. Ở đó $z$ đơn điệu ngặt, và đường cong sinh là một đồ thị $r = \rho(z)$. Theo @lem:msf-revolution-mean, $\rho'' = (1 + \rho'^2)/\rho$. Tại một điểm $z_0$, đặt $\rho_0 = \rho(z_0)$, $\rho_1 = \rho'(z_0)$, $a = \rho_0 / \sqrt{1 + \rho_1^2}$ và $b = z_0 - a\operatorname{arsinh}\rho_1$. Khi đó $a\cosh((z - b)/a)$ có giá trị $\rho_0$ và độ dốc $\rho_1$ tại $z_0$, và nó là nghiệm của cùng phương trình cấp hai. Theo @thm:scv-picard-lindelof hai nghiệm trùng nhau trên khoảng đó. Vậy ở đó đường cong sinh là một đường dây xích, và $\lvert z' \rvert = 1/\cosh((z - b)/a) = a/r$.

**Bước 2: $J$ đóng trong $I$.** Giả sử $\beta \in I$ là một đầu mút của một khoảng của $J$. Trên khoảng đó $\lvert z' \rvert = a/r$ theo Bước 1, và $r$ bị chặn gần $\beta$. Vậy $\lvert z'(\beta) \rvert = a/r(\beta) > 0$ theo tính liên tục, và $\beta \in J$. Điều này không thể xảy ra với một đầu mút của một khoảng của tập mở $J$.

**Bước 3.** Khoảng $I$ liên thông, nên $J = I$ hoặc $J = \emptyset$. Nếu $J = \emptyset$, thì $z$ không đổi, và mặt là một mảnh của một mặt phẳng vuông góc với trục. Nếu $J = I$, thì $z$ đơn điệu trên $I$, đường cong sinh là một đồ thị trên một khoảng, và Bước 1 tại một điểm $z_0$ cho thấy nó là một đường dây xích.
:::

## Mặt đinh ốc

**Mặt đinh ốc** là mặt quét bởi một đường thẳng nằm ngang quay quanh trục $z$ với tốc độ không đổi trong khi nó đi lên với tốc độ không đổi. Trong @ex:rsf-ruled nó là mặt kẻ $(v\cos u, v\sin u, cu)$ với $c \ne 0$, và @eq:ffm-family dùng trường hợp $c = 1$ trong bản đồ đẳng nhiệt $\mathbf{h}(u, v) = (\sinh v\sin u, -\sinh v\cos u, u)$. Mặt đinh ốc là cực tiểu: @exr:msf-helicoid tính $H = 0$ trong bản đồ kẻ, và @sec:msf-isothermal cho một chứng minh thứ hai. Hai vòng của nó được vẽ trong @fig:msf-helicoid.

::: figure fig:msf-helicoid {fig=g3-msf-helicoid width=0.55}
Mặt đinh ốc $(v\cos u, v\sin u, u/4)$ với $0 \le u \le 4\pi$ và $\lvert v \rvert \le 1.2$, cùng các đường kẻ và hai đường đinh ốc của nó. Mỗi đường kẻ cắt trục theo một góc vuông.
:::

Mặt đinh ốc là một [[ruled-surface|mặt kẻ]], và nó là mặt kẻ cực tiểu duy nhất ngoài mặt phẳng.

::: theorem thm:msf-catalan (Định lý Catalan)
Một mặt kẻ cực tiểu là một mảnh của một mặt phẳng hoặc một mảnh của một mặt đinh ốc.
:::

Ta không chứng minh định lý này. Catalan chứng minh nó năm 1842 [@catalan1842]; chứng minh viết $H = 0$ cho bản đồ @eq:rsf-ruled với một vectơ đơn vị $\mathbf{w}(t)$ và thấy rằng $\mathbf{w}$ quay với tốc độ không đổi trong một mặt phẳng cố định.

## Mặt Scherk

Năm 1835 Scherk tìm các nghiệm của @eq:msf-minimal-equation có dạng $h(x, y) = f(x) + g(y)$ [@scherk1835]. Khi đó $h_{xy} = 0$, và phương trình $(1 + g'^2) f'' + (1 + f'^2) g'' = 0$ tách biến: $f''/(1 + f'^2) = -g''/(1 + g'^2)$ là hằng số. Hằng số $1$ cho $\arctan f' = x$, nên $f = -\log\cos x$ và $g = \log\cos y$.

::: definition def:msf-scherk (Mặt Scherk)
**Mặt Scherk** là đồ thị của
$$ h(x, y) = \log\frac{\cos y}{\cos x} , \qquad \lvert x \rvert < \frac{\pi}{2} , \quad \lvert y \rvert < \frac{\pi}{2} . $$ {#eq:msf-scherk}
:::

::: lean def:msf-scherk
:::

Ở đây $h_x = \tan x$, $h_y = -\tan y$, $h_{xx} = 1/\cos^2 x$, $h_{yy} = -1/\cos^2 y$ và $h_{xy} = 0$. Vậy vế trái của @eq:msf-minimal-equation là
$$ \frac{1 + \tan^2 y}{\cos^2 x} - \frac{1 + \tan^2 x}{\cos^2 y} = \frac{1}{\cos^2 y\cos^2 x} - \frac{1}{\cos^2 x\cos^2 y} = 0 , $$
và mặt là cực tiểu. Độ cao tiến tới $+\infty$ trên các cạnh $x = \pm\pi/2$ và tới $-\infty$ trên các cạnh $y = \pm\pi/2$. Cùng công thức đó xác định một đồ thị trên mỗi ô của một bàn cờ nơi $\cos x\cos y > 0$. Các đồ thị này, cùng với các đường thẳng đứng trên các góc của các ô, tạo thành một mặt cực tiểu chính quy lặp lại theo hai hướng, như trong @fig:msf-scherk.

::: figure fig:msf-scherk {fig=g3-msf-scherk width=1.0}
Trái: mặt Scherk @eq:msf-scherk trên hình vuông, cắt ở các độ cao $\pm 2$. Hai đường chéo ở độ cao $0$ nằm trên nó. Phải: các đồ thị trên bốn ô của bàn cờ, nối với nhau dọc theo các đường thẳng đứng trên các góc.
:::

## Mặt Enneper

::: definition def:msf-enneper (Mặt Enneper)
**Mặt Enneper** là ảnh của ánh xạ
$$ \mathbf{x}(u, v) = \Big( u - \frac{u^3}{3} + uv^2, \ v - \frac{v^3}{3} + vu^2, \ u^2 - v^2 \Big) , \qquad (u, v) \in \mathbb{R}^2 , $$
của @eq:rsf-enneper.
:::

::: lean def:msf-enneper
:::

Các đạo hàm của nó là $\mathbf{x}_u = (1 - u^2 + v^2, \ 2uv, \ 2u)$ và $\mathbf{x}_v = (2uv, \ 1 - v^2 + u^2, \ -2v)$. Một phép tính ngắn cho $E = G = (1 + u^2 + v^2)^2$ và $F = 0$, nên bản đồ là đẳng nhiệt. Các đạo hàm cấp hai là
$$ \mathbf{x}_{uu} = (-2u, \ 2v, \ 2) , \qquad \mathbf{x}_{vv} = (2u, \ -2v, \ -2) = -\mathbf{x}_{uu} . $$
Vậy $g = -e$, và @eq:msf-mean cho $H = (e + g)/(2E) = 0$. Mặt Enneper là cực tiểu, nhưng nó không phải một mặt chính quy theo nghĩa của @def:rsf-regular-surface. Ánh xạ là một đối một trên đĩa $u^2 + v^2 < 3$, và bên ngoài đĩa này nó tự cắt. Một phần một đối một và một phần lớn hơn được vẽ trong @fig:msf-enneper.

::: figure fig:msf-enneper {fig=g3-msf-enneper width=1.0}
Trái: mặt Enneper với $u^2 + v^2 \le 1.5^2$, là một đối một. Phải: phần với $u^2 + v^2 \le 2.4^2$, nơi mặt đi xuyên qua chính nó dọc theo hai đường cong màu đen.
:::

::: check chk:msf-examples
1. Vì sao mặt trụ $x^2 + y^2 = 1$ không cực tiểu? Tìm $H$ của nó.
2. Với $a$ nào thì mặt dây xích $r = a\cosh(z/a)$ đi qua đường tròn $r = 2$, $z = 0$? Đi qua $r = 2$, $z = 1$?
3. Tìm $h(x, y) + h(y, x)$ cho hàm Scherk @eq:msf-scherk.
:::
