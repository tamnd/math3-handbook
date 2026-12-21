---
title: "Ánh xạ bảo giác và ánh xạ bảo toàn diện tích"
source: content/G3-curves-and-surfaces/04-first-fundamental-form/05-ffm-conformal.md
source_hash: "7ee26042"
translator: agent
reviewed_by: ""
---

Một bản đồ Trái Đất trên một tờ giấy phẳng không thể giữ nguyên mọi độ dài, như Chương 7 chứng minh. Nó có thể giữ nguyên các góc, và khi đó hình dạng của các hình nhỏ là đúng. Thay vào đó, nó có thể giữ nguyên diện tích, và khi đó kích thước của các quốc gia là đúng. Mục này nghiên cứu cả hai loại ánh xạ và chứng minh rằng một ánh xạ có cả hai tính chất thì giữ nguyên độ dài.

## Ánh xạ bảo giác

::: definition def:ffm-conformal (Ánh xạ bảo giác)
Cho $V \subseteq S$ là tập mở. Một vi phôi địa phương $\boldsymbol{\varphi} \colon V \to \bar S$ là một **ánh xạ bảo giác giữa các mặt** nếu có một hàm trơn $\lambda > 0$ trên $V$ sao cho
$$ \langle d\boldsymbol{\varphi}_{\mathbf{p}}(\mathbf{w}_1), \, d\boldsymbol{\varphi}_{\mathbf{p}}(\mathbf{w}_2) \rangle = \lambda(\mathbf{p})^2 \, \langle \mathbf{w}_1, \mathbf{w}_2 \rangle $$ {#eq:ffm-conformal}
với mọi $\mathbf{p} \in V$ và $\mathbf{w}_1, \mathbf{w}_2 \in T_{\mathbf{p}}S$. Số $\lambda(\mathbf{p})$ là [hệ số phóng]{.idx} tại $\mathbf{p}$.
:::

::: lean def:ffm-conformal
:::

Tại mỗi điểm, một ánh xạ bảo giác kéo giãn mọi vectơ tiếp xúc với cùng một hệ số $\lambda$. Hệ số $\lambda^2$ triệt tiêu trong @eq:ffm-angle, nên một ánh xạ bảo giác giữ nguyên góc giữa các đường cong. Ngược lại, một ánh xạ tuyến tính giữa các mặt phẳng giữ nguyên mọi góc là một bội của một phép đẳng cự tuyến tính (@exr:ffm-angle-linear). Vậy các ánh xạ bảo giác là các vi phôi địa phương giữ nguyên góc. Một phép đẳng cự địa phương là bảo giác với $\lambda = 1$.

::: theorem thm:ffm-conformal-criterion (Ánh xạ bảo giác trong bản đồ)
Cho $\mathbf{x} \colon U \to S$ và $\bar{\mathbf{x}} \colon U \to \bar S$ là các tham số hóa, và cho $\mu > 0$ là một hàm trơn trên $U$ với
$$ \bar E = \mu^2 E , \qquad \bar F = \mu^2 F , \qquad \bar G = \mu^2 G . $$
Khi đó $\boldsymbol{\varphi} = \bar{\mathbf{x}} \circ \mathbf{x}^{-1}$ là bảo giác với $\lambda = \mu \circ \mathbf{x}^{-1}$.
:::

::: proof
Chứng minh của @thm:ffm-isometry-criterion cho $\lVert d\boldsymbol{\varphi}(\mathbf{w}) \rVert^2 = \bar E a^2 + 2\bar F ab + \bar G b^2 = \mu^2 \lVert \mathbf{w} \rVert^2$ với $\mathbf{w} = a\,\mathbf{x}_u + b\,\mathbf{x}_v$. Phép phân cực biến đẳng thức này thành @eq:ffm-conformal.
:::

## Phép chiếu nổi và phép chiếu Mercator

::: proposition prop:ffm-stereographic-conformal (Phép chiếu nổi là bảo giác)
Phép chiếu nổi $\pi_{\mathbf{n}}$ của @eq:rsf-stereo là một ánh xạ bảo giác từ $S^2 \setminus \{ \mathbf{n} \}$ lên mặt phẳng $z = 0$, với hệ số phóng $\lambda(x, y, z) = 1/(1 - z)$.
:::

::: proof
Lấy bản đồ chiếu nổi $\mathbf{x}$ của @eq:rsf-stereo-inverse và bản đồ $\bar{\mathbf{x}}(u, v) = (u, v, 0)$ của mặt phẳng, cả hai trên $U = \mathbb{R}^2$. Khi đó $\bar{\mathbf{x}} \circ \mathbf{x}^{-1} = \pi_{\mathbf{n}}$. Với $r^2 = u^2 + v^2$, @eq:rsf-stereo-metric cho $E = G = 4/(1 + r^2)^2$ và $F = 0$, còn $\bar E = \bar G = 1$, $\bar F = 0$. Vậy @thm:ffm-conformal-criterion áp dụng được với $\mu = (1 + r^2)/2$. Tại điểm $\mathbf{x}(u, v)$ ta có $1 - z = 2/(1 + r^2)$, nên $\mu = 1/(1 - z)$.
:::

Hệ số phóng bằng $\frac12$ tại cực nam và tăng không bị chặn gần $\mathbf{n}$. Phép chiếu nổi cũng biến các đường tròn trên mặt cầu thành các đường tròn hoặc các đường thẳng (@exr:ffm-stereo-circles). @fig:ffm-stereographic-circles cho thấy một vài đường như vậy.

::: figure fig:ffm-stereographic-circles {fig=g3-ffm-stereographic-circles width=1.0}
Bên trái: ba đường tròn trên mặt cầu đơn vị, một đường đi qua cực bắc $\mathbf{n}$. Bên phải: ảnh của chúng qua $\pi_{\mathbf{n}}$, gồm hai đường tròn và một đường thẳng, với xích đạo là đường tròn đơn vị nét đứt.
:::

Độ cao $\psi(\varphi) = \ln\tan(\pi/4 + \varphi/2)$ của @prop:ffm-loxodrome là một vi phôi tăng từ $(-\pi/2, \pi/2)$ lên $\mathbb{R}$, với $\psi' = 1/\cos\varphi$. **Phép chiếu Mercator** là ánh xạ
$$ \mathbf{x}(\theta, \varphi) \mapsto (\theta, \ \psi(\varphi)) $$ {#eq:ffm-mercator}
từ mặt cầu bỏ đi nửa kinh tuyến $C$ của @eq:rsf-spherical lên dải $0 < \theta < 2\pi$ của mặt phẳng. Các kinh tuyến được ánh xạ thành các đường thẳng đứng và các vĩ tuyến thành các đường nằm ngang. @fig:ffm-opening cho thấy lưới kinh tuyến và vĩ tuyến trong cả hai hình.

::: proposition prop:ffm-mercator (Phép chiếu Mercator là bảo giác)
Phép chiếu Mercator là bảo giác với hệ số phóng $\lambda = 1/\cos\varphi$, và nó biến mỗi đường tà hành thành một đường thẳng.
:::

::: proof
Bản đồ $\bar{\mathbf{x}}(\theta, \varphi) = (\theta, \psi(\varphi), 0)$ của dải có $\bar{\mathbf{x}}_\theta = \mathbf{e}_1$ và $\bar{\mathbf{x}}_\varphi = \mathbf{e}_2/\cos\varphi$. Vậy $\bar E = 1$, $\bar F = 0$ và $\bar G = 1/\cos^2\varphi$. Theo @eq:ffm-sphere, đây là $\mu^2 E$, $\mu^2 F$ và $\mu^2 G$ với $\mu = 1/\cos\varphi$, và @thm:ffm-conformal-criterion áp dụng được. Theo @eq:ffm-loxodrome, một đường tà hành thỏa mãn $\theta = \theta_0 \pm \tan\beta\,\psi(\varphi)$, nên ảnh của nó là một phần của đường thẳng $X = \theta_0 \pm Y\tan\beta$ trong tọa độ $(X, Y)$ của mặt phẳng.
:::

Một người đi biển kẻ một đường thẳng trên bản đồ Mercator từ cảng đến đích và đọc góc của nó với phương thẳng đứng thì có được hướng la bàn cần giữ. Đó là lý do bản đồ năm 1569 trở thành bản đồ đi biển. Cái giá phải trả là hệ số phóng $1/\cos\varphi$: ở vĩ độ $60^\circ$, độ dài bị nhân đôi và diện tích bị nhân với $4$. @exr:ffm-mercator-formulas tính thêm các con số như vậy.

## Ánh xạ bảo toàn diện tích

::: definition def:ffm-equiareal (Ánh xạ bảo toàn diện tích)
Cho $V \subseteq S$ là tập mở. Một vi phôi địa phương $\boldsymbol{\varphi} \colon V \to \bar S$ là một **ánh xạ bảo toàn diện tích** nếu $A(\boldsymbol{\varphi}(R)) = A(R)$ với mọi miền $R$ như trong @def:ffm-area nằm trong một tập mở mà trên đó $\boldsymbol{\varphi}$ là đơn ánh.
:::

::: lean def:ffm-equiareal
:::

Với các bản đồ $\mathbf{x}$ và $\bar{\mathbf{x}} = \boldsymbol{\varphi} \circ \mathbf{x}$, ánh xạ là bảo toàn diện tích đúng khi
$$ \bar E \bar G - \bar F^2 = EG - F^2 \quad \text{trên } U . $$ {#eq:ffm-equiareal}
Nếu điều này đúng, @eq:ffm-area cho cùng một diện tích với $R = \mathbf{x}(Q)$ và $\boldsymbol{\varphi}(R) = \bar{\mathbf{x}}(Q)$. Nếu nó sai tại một điểm, hai hàm dưới dấu tích phân liên tục khác nhau trên một hình vuông nhỏ $Q$ quanh điểm đó, và do đó hai diện tích cũng khác nhau.

::: theorem thm:ffm-archimedes (Phép chiếu Archimedes bảo toàn diện tích)
Cho $Z = \{ x^2 + y^2 = 1, \ \lvert z \rvert < 1 \}$ là mặt trụ mở bao quanh mặt cầu đơn vị. Ánh xạ
$$ \boldsymbol{\varphi}(x, y, z) = \Big( \frac{x}{\sqrt{x^2 + y^2}}, \ \frac{y}{\sqrt{x^2 + y^2}}, \ z \Big) $$
từ mặt cầu bỏ đi hai cực lên $Z$ là bảo toàn diện tích. Nó không bảo giác.
:::

::: proof
Ánh xạ này đẩy mỗi điểm theo phương nằm ngang ra xa trục $z$ lên $Z$. Với bản đồ @eq:rsf-spherical, $\bar{\mathbf{x}} = \boldsymbol{\varphi} \circ \mathbf{x}$ là $\bar{\mathbf{x}}(\theta, \varphi) = (\cos\theta, \sin\theta, \sin\varphi)$. Các đạo hàm của nó là $(-\sin\theta, \cos\theta, 0)$ và $(0, 0, \cos\varphi)$, nên $\bar E = 1$, $\bar F = 0$ và $\bar G = \cos^2\varphi$. Theo @eq:ffm-sphere, cả hai bản đồ có $EG - F^2 = \cos^2\varphi$, và @eq:ffm-equiareal đúng. Một bản đồ thứ hai cùng loại phủ nửa kinh tuyến $C$. Ánh xạ không bảo giác, vì $\bar E / E = 1/\cos^2\varphi$ và $\bar G / G = \cos^2\varphi$ khác nhau ở ngoài xích đạo.
:::

Các vĩ tuyến dài ra theo hệ số $1/\cos\varphi$ và các kinh tuyến ngắn lại theo hệ số $\cos\varphi$, và hai hiệu ứng triệt tiêu nhau. @fig:ffm-archimedes cho thấy một đới của mặt cầu và ảnh của nó. Đới nằm giữa các độ cao $z_0 < z_1$ được ánh xạ thành một vành của mặt trụ có chiều cao $z_1 - z_0$ và diện tích $2\pi (z_1 - z_0)$. Điều này chứng minh quy tắc của @ex:ffm-cap, và với $z_0 = -1$ và $z_1 = 1$ nó cho $4\pi$ với toàn bộ mặt cầu. Archimedes đã chứng minh cả hai sự kiện này trong *Về mặt cầu và mặt trụ*. Khi được trải phẳng lên mặt phẳng theo @sec:ffm-isometries, ánh xạ này trở thành bản đồ thế giới bảo toàn diện tích của Lambert (@exr:ffm-lambert).

::: figure fig:ffm-archimedes {fig=g3-ffm-archimedes width=0.7}
Mặt cầu đơn vị nằm trong mặt trụ $Z$. Mỗi điểm được đẩy theo phương nằm ngang ra xa trục lên mặt trụ. Đới được tô của mặt cầu và vành có cùng chiều cao trên mặt trụ có cùng diện tích.
:::

## Cả hai cùng lúc

::: theorem thm:ffm-conformal-equiareal (Ánh xạ bảo giác và bảo toàn diện tích)
Một ánh xạ vừa bảo giác vừa bảo toàn diện tích là một phép đẳng cự địa phương.
:::

::: proof
Lấy các bản đồ $\mathbf{x}$ và $\bar{\mathbf{x}} = \boldsymbol{\varphi} \circ \mathbf{x}$. Theo @eq:ffm-push và @eq:ffm-conformal, $\bar E = \mu^2 E$, $\bar F = \mu^2 F$ và $\bar G = \mu^2 G$ với $\mu = \lambda \circ \mathbf{x}$. Vậy $\bar E \bar G - \bar F^2 = \mu^4 (EG - F^2)$. Theo @eq:ffm-equiareal, giá trị này bằng $EG - F^2$, một số dương. Vậy $\mu^4 = 1$ và $\mu = 1$, và @thm:ffm-isometry-criterion áp dụng được.
:::

Vậy không có ánh xạ nào từ một mảnh của mặt cầu lên mặt phẳng vừa bảo giác vừa bảo toàn diện tích, vì mặt cầu không đẳng cự địa phương với mặt phẳng. Mỗi bản đồ Trái Đất phải chọn hy sinh điều gì.

::: check chk:ffm-conformal
1. Chứng minh rằng ánh xạ $(u, v) \mapsto (2u, 2v)$ của mặt phẳng là bảo giác nhưng không bảo toàn diện tích.
2. Tìm hệ số phóng của phép chiếu Mercator tại vĩ độ $45^\circ$, và hệ số mà nó nhân diện tích tại đó.
:::
