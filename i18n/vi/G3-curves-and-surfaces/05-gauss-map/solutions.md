---
title: "Lời giải"
source: content/G3-curves-and-surfaces/05-gauss-map/solutions.md
source_hash: "ca50aad4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gmap-gauss-map
1. Mặt phẳng là tập không điểm của $z - 2x + y$, với gradient $(-2, 1, 1)$. Vậy $\mathbf{N} = (-2, 1, 1)/\sqrt6$ tại mọi điểm, và ảnh của ánh xạ Gauss là đúng một điểm này.
2. Tại các điểm có $x^2 + y^2 = 3$, pháp tuyến $(-x, -y, 1)/\sqrt{1 + x^2 + y^2}$ có tọa độ $z$ bằng $1/2$. Vậy ảnh là đường tròn $z = 1/2$ của $S^2$, cách cực bắc một góc $60^\circ$.
:::

::: answer chk:gmap-shape-operator
1. Gradient của $h = 3x^2 - xy + y^2$ bằng $\mathbf{0}$ tại gốc tọa độ, nên @prop:gmap-height áp dụng được, và $B$ là ma trận Hesse. Vậy $e = 6$, $f = -1$, $g = 2$.
2. Bản đồ $r\,\mathbf{x}$ có cùng pháp tuyến đơn vị với $\mathbf{x}$ và các đạo hàm $r\,\mathbf{x}_\theta$, $r\,\mathbf{x}_\varphi$. Vậy $E = r^2\cos^2\varphi$, $F = 0$, $G = r^2$, và theo @ex:gmap-forms $e = -r\cos^2\varphi$, $f = 0$, $g = -r$. Đây là $B = -M/r$.
:::

::: answer chk:gmap-normal-curvature
1. Đường xoắn ốc có $\boldsymbol{\alpha}'' = (-r\cos t, -r\sin t, 0)$ và tốc độ $\sqrt{r^2 + c^2}$, và pháp tuyến hướng ra ngoài là $(\cos t, \sin t, 0)$. Vậy $k_n = \langle \boldsymbol{\alpha}'', \mathbf{N} \rangle/(r^2 + c^2) = -r/(r^2 + c^2)$.
2. Mặt cầu đơn vị có $k_n = \pm 1$ theo mọi phương, nên $2\lvert\cos\theta\rvert = 1$ và $\theta = 60^\circ$ hoặc $120^\circ$. Mặt phẳng mật tiếp chứa $\mathbf{n}$, và $\mathbf{n}$ lập với đường pháp tuyến góc $60^\circ$.
:::

::: answer chk:gmap-principal
1. $k_n = 3\cos^2 60^\circ + \sin^2 60^\circ = 3/4 + 3/4 = 3/2$. Phương trình $3\cos^2\theta + \sin^2\theta = 2$ cho $\cos^2\theta = 1/2$, nên các phương lập với $\mathbf{e}_1$ góc $\pm 45^\circ$.
2. Theo công thức Euler, $k_n(\theta) = m + a\cos 2\theta$ với $a = (k_1 - k_2)/2 \ge 0$. Nếu $a > 0$, hàm $\cos 2\theta$ nhận mỗi giá trị tại nhiều nhất hai giá trị của $\theta$ trong $[0, \pi)$, nên $k_n$ không thể bằng nhau theo ba phương khác nhau. Vậy $a = 0$ và $k_1 = k_2$.
:::

::: answer chk:gmap-lines
1. Theo @prop:gmap-asymptotic, $\tan^2\theta_0 = 3$, nên các phương tiệm cận lập với $\mathbf{e}_1$ góc $\pm 60^\circ$.
2. Theo @exr:gmap-graph, dấu của $k_1k_2$ là dấu của $h_{xx}h_{yy} - h_{xy}^2 = 2 \cdot 6y - 0 = 12y$. Vậy các điểm có $y > 0$ là eliptic và các điểm có $y < 0$ là hyperbolic. Trên đường thẳng $y = 0$, ma trận $B$ có phần tử $e = 2/w \ne 0$, nên các điểm này là parabolic, và không có điểm dẹt nào.
:::

::: answer chk:gmap-coordinates
1. Theo @ex:gmap-forms, $E = r^2$, $F = 0$, $G = 1$ và $e = -r$, $f = g = 0$. Vậy @eq:gmap-principal-equation là $r^2k^2 + rk = 0$, với các nghiệm $k = 0$ và $k = -1/r$.
2. Theo @eq:gmap-torus, vĩ tuyến có $-\cos v/(A + R\cos v)$ và kinh tuyến có $-1/R$. Chúng bằng nhau khi $R\cos v = A + R\cos v$, tức là $A = 0$. Vì $A > 0$, chúng không bao giờ bằng nhau, và mặt xuyến không có điểm rốn nào.
:::

## Bài tập

::: solution exr:gmap-cylinder
1. Pháp tuyến tại $(x, y, z)$ trực giao với các đường sinh và các đường tròn, nên nó là vectơ đơn vị $(x, y, 0)/r$, hướng ra ngoài. Ảnh của nó là tập các điểm $(\cos u, \sin u, 0)$, tức đường xích đạo.
2. Dọc theo đường tròn, pháp tuyến quay cùng với điểm: $d\mathbf{N}_{\mathbf{p}}((-y, x, 0)/r) = (-y, x, 0)/r^2$. Dọc theo đường sinh, pháp tuyến không đổi, nên $d\mathbf{N}_{\mathbf{p}}(0, 0, 1) = \mathbf{0}$. Ảnh của $d\mathbf{N}_{\mathbf{p}}$ là một đường thẳng, nên hạng của nó là $1$.
3. $W = -d\mathbf{N}$ có trị riêng $-1/r$ trên vĩ tuyến và $0$ trên đường sinh. Vậy $k_1 = 0$ dọc theo đường sinh, $k_2 = -1/r$ dọc theo vĩ tuyến, và theo công thức Euler $k_n = -\cos^2\theta/r$ tại phương lập với vĩ tuyến góc $\theta$.
:::

::: solution exr:gmap-graph
1. $\mathbf{x}_u = (1, 0, h_u)$ và $\mathbf{x}_v = (0, 1, h_v)$ cho $\mathbf{x}_u \times \mathbf{x}_v = (-h_u, -h_v, 1)$, với độ dài $w$. Các đạo hàm cấp hai $(0, 0, h_{uu})$, $(0, 0, h_{uv})$, $(0, 0, h_{vv})$ cho $e$, $f$, $g$ theo @eq:gmap-efg.
2. Theo @eq:gmap-det-trace, $k_1k_2 = (eg - f^2)/(EG - F^2)$. Ở đây $eg - f^2 = (h_{uu}h_{vv} - h_{uv}^2)/w^2$, và $EG - F^2 = \lVert \mathbf{x}_u \times \mathbf{x}_v \rVert^2 = w^2$ theo @eq:ffm-gram.
3. Ở nơi $\nabla h = \mathbf{0}$ ta có $w = 1$, nên $B$ là ma trận các đạo hàm cấp hai của $h$.
:::

::: solution exr:gmap-sphere-radius
1. Vectơ $\mathbf{p} - \mathbf{c}$ trực giao với $S$ tại $\mathbf{p}$ và có độ dài $r$, nên $\mathbf{N}(\mathbf{p}) = (\mathbf{p} - \mathbf{c})/r$. Đây là thu hẹp của một ánh xạ afin, nên $d\mathbf{N}_{\mathbf{p}} = \frac{1}{r}\,\mathrm{id}$ và $W_{\mathbf{p}} = -\frac{1}{r}\,\mathrm{id}$. Mọi vectơ đều là vectơ riêng với trị riêng $-1/r$.
2. Theo @eq:gmap-kn, $\kappa\cos\theta = -1/r$, nên $\kappa = 1/(r\lvert\cos\theta\rvert) \ge 1/r$. Một đường tròn trên $S$ có $\kappa = 1/r$ khi $\lvert\cos\theta\rvert = 1$, tức là khi mặt phẳng của nó chứa đường pháp tuyến, vốn đi qua $\mathbf{c}$. Đó là các đường tròn lớn.
:::

::: solution exr:gmap-torus-meridian
1. Kinh tuyến $u = u_0$ là đường tròn bán kính $R$ có tâm tại điểm $A(\cos u_0, \sin u_0, 0)$, nằm trong mặt phẳng chứa trục $z$ và điểm này. Pháp tuyến chính của nó hướng về tâm, nên $\mathbf{n} = -\mathbf{N}$ và $\theta = \pi$. Vậy $k_n = \kappa\cos\theta = -1/R$.
2. Vĩ tuyến $v = v_0$ là đường tròn bán kính $A + R\cos v_0$ có tâm tại điểm $(0, 0, R\sin v_0)$, và $\mathbf{n} = -(\cos u, \sin u, 0)$. Vậy $\cos\theta = \langle \mathbf{n}, \mathbf{N} \rangle = -\cos v_0$ và $k_n = -\cos v_0/(A + R\cos v_0)$. Đây là $e/E$ trong @eq:gmap-torus.
3. Độ cong pháp tuyến của vĩ tuyến bằng $0$ khi và chỉ khi $\cos v_0 = 0$. Vậy đường tròn trên cùng $v = \pi/2$ và đường tròn dưới cùng $v = -\pi/2$ là các đường tiệm cận.
:::

::: solution exr:gmap-hyperbolic-paraboloid
1. Tại gốc tọa độ $\nabla h = \mathbf{0}$ và ma trận Hesse là $\begin{pmatrix} 2 & 0 \\ 0 & -2 \end{pmatrix}$. Vậy $k_1 = 2$ dọc theo trục $x$ và $k_2 = -2$ dọc theo trục $y$, và theo @prop:gmap-asymptotic các phương tiệm cận là $(1, \pm 1, 0)/\sqrt2$.
2. Theo @exr:gmap-graph, $e = 2/w$, $f = 0$, $g = -2/w$. Vậy @eq:gmap-asymptotic-equation là $u'^2 - v'^2 = 0$, tức là $u' = v'$ hoặc $u' = -v'$. Các nghiệm là các đường cong có $u - v$ hoặc $u + v$ không đổi.
3. Trên đường cong $x - y = c$ ta có $z = (x - y)(x + y) = c(x + y)$. Với $y = t$, nó là $(t + c, \ t, \ c(2t + c))$, tuyến tính theo $t$, nên nó là một đường thẳng. Các đường cong $x + y = c$ cũng là đường thẳng theo cách tương tự. Qua mỗi điểm $(x_0, y_0, z_0)$ có đường thẳng với $c = x_0 - y_0$ và đường thẳng với $c = x_0 + y_0$.
:::

::: solution exr:gmap-all-parabolic
1. Theo @exr:gmap-graph, $e = h''/w \ne 0$ và $f = g = 0$. Vậy $eg - f^2 = 0$ và $B \ne 0$, nên mọi điểm đều là parabolic.
2. $\mathbf{x}_u = v(-\sin u, \cos u, 0)$ và $\mathbf{x}_v = (\cos u, \sin u, 1)$ cho $\mathbf{x}_u \times \mathbf{x}_v = v(\cos u, \sin u, -1)$, với độ dài $v\sqrt2$. Các đạo hàm cấp hai là $\mathbf{x}_{uu} = -v(\cos u, \sin u, 0)$, $\mathbf{x}_{uv} = (-\sin u, \cos u, 0)$ và $\mathbf{x}_{vv} = \mathbf{0}$. Vậy $e = -v/\sqrt2$ và $f = g = 0$, nên mọi điểm đều là parabolic.
3. Trong cả hai trường hợp, @eq:gmap-asymptotic-equation là $e\,u'^2 = 0$ với $e \ne 0$, nên $u$ không đổi. Các đường tiệm cận là các đường thẳng $v \mapsto (u_0, v, h(u_0))$ và các đường sinh $v \mapsto v(\cos u_0, \sin u_0, 1)$ của mặt nón.
:::

::: solution exr:gmap-meusnier-circle
1. Mặt phẳng không tiếp xúc với $S$, nên nó cắt $S$ theo một đường tròn đi qua $\mathbf{p}$ với tiếp tuyến $\mathbf{T}$. Mặt phẳng của đường tròn chứa $\mathbf{n}$, nên $\mathbf{n}$ lập góc $\theta$ với $\mathbf{N}$ hoặc với $-\mathbf{N}$. Theo @thm:gmap-meusnier và @exr:gmap-sphere-radius, $\kappa\lvert\cos\theta\rvert = \lvert k_n \rvert = 1$. Vậy bán kính là $1/\kappa = \cos\theta$.
2. Cho $\boldsymbol{\nu}$ là một pháp tuyến đơn vị của mặt phẳng. Mặt phẳng lập với $\mathbf{N}(\mathbf{p}) = \mathbf{p}$ góc $\theta$, nên $\lvert\langle \mathbf{p}, \boldsymbol{\nu} \rangle\rvert = \sin\theta$. Đây là khoảng cách từ tâm $\mathbf{0}$ đến mặt phẳng, và bán kính của đường tròn là $\sqrt{1 - \sin^2\theta} = \cos\theta$.
3. Đường tròn $t \mapsto (\cos\varphi\cos t, \cos\varphi\sin t, \sin\varphi)$ có bán kính $\cos\varphi$, nên $\kappa = 1/\cos\varphi$, và $\mathbf{n} = -(\cos t, \sin t, 0)$ hướng về trục $z$. Pháp tuyến của mặt cầu trùng với điểm đó, nên $\cos\theta = \langle \mathbf{n}, \mathbf{N} \rangle = -\cos\varphi$, và $\kappa\cos\theta = -1$.
:::

::: solution exr:gmap-revolution-lines
1. Theo @ex:gmap-revolution, $F = f = 0$, nên theo @sec:gmap-coordinates các đường tọa độ là các đường cong chính. Đó là các vĩ tuyến ($v$ không đổi) và các kinh tuyến ($u$ không đổi).
2. Một vĩ tuyến là đường tiệm cận ở nơi độ cong chính $e/E = -\psi'/\varphi$ của nó bằng $0$, tức là ở nơi $\psi' = 0$.
3. Một kinh tuyến là đường tiệm cận trên một khoảng khi và chỉ khi $g = \varphi''\psi' - \varphi'\psi'' = 0$ ở đó. Đây là đối của độ cong có dấu của đường cong sinh có tốc độ đơn vị, và một đường cong phẳng có độ cong $0$ trên một khoảng là một đoạn thẳng ở đó.
:::

::: solution exr:gmap-umbilical-proof
1. Tại mỗi điểm, $W = \lambda\,\mathrm{id}$ với một số $\lambda$, tức độ cong chính chung. Vậy $\mathbf{N}_u = -W(\mathbf{x}_u) = -\lambda\,\mathbf{x}_u$ và $\mathbf{N}_v = -\lambda\,\mathbf{x}_v$. Vì $\lambda = -\langle \mathbf{N}_u, \mathbf{x}_u \rangle/E$, nó là hàm trơn.
2. Ta được $\mathbf{N}_{uv} = -\lambda_v\,\mathbf{x}_u - \lambda\,\mathbf{x}_{uv}$ và $\mathbf{N}_{vu} = -\lambda_u\,\mathbf{x}_v - \lambda\,\mathbf{x}_{vu}$. Hai vế trái bằng nhau, nên $\lambda_v\,\mathbf{x}_u = \lambda_u\,\mathbf{x}_v$. Vì $\mathbf{x}_u$ và $\mathbf{x}_v$ độc lập tuyến tính, $\lambda_u = \lambda_v = 0$, và $\lambda$ không đổi trên tập liên thông $U$.
3. Nếu $\lambda = 0$ thì $\mathbf{N}$ là một hằng $\mathbf{N}_0$, và $\langle \mathbf{x}, \mathbf{N}_0 \rangle$ có các đạo hàm $\langle \mathbf{x}_u, \mathbf{N}_0 \rangle = \langle \mathbf{x}_v, \mathbf{N}_0 \rangle = 0$. Vậy nó không đổi, và $\mathbf{x}(U)$ nằm trong một mặt phẳng. Nếu $\lambda \ne 0$ thì $(\mathbf{x} + \mathbf{N}/\lambda)_u = \mathbf{x}_u - \mathbf{x}_u = \mathbf{0}$, và tương tự theo $v$. Vậy $\mathbf{x} + \mathbf{N}/\lambda$ là một điểm $\mathbf{c}$, và $\lVert \mathbf{x} - \mathbf{c} \rVert = 1/\lvert\lambda\rvert$.
4. Đổi pháp tuyến làm đổi dấu của $\lambda$ nhưng không đổi $\lvert\lambda\rvert$. Theo phần 2, $\lvert k_1 \rvert$ không đổi trên một lân cận của mỗi điểm, nên nó không đổi trên mặt liên thông $S$. Nếu nó bằng $0$, mặt phẳng qua $\mathbf{p}$ trực giao với $\mathbf{N}(\mathbf{p})$ là hằng địa phương theo phần 3, nên nó là cùng một mặt phẳng với mọi $\mathbf{p}$. Trong trường hợp còn lại, điểm $\mathbf{p} + \mathbf{N}(\mathbf{p})/k_1(\mathbf{p})$ không thay đổi khi đổi dấu $\mathbf{N}$, và nó là hằng địa phương theo phần 3. Vậy nó là một điểm $\mathbf{c}$, và $S$ nằm trên mặt cầu bán kính $1/\lvert k_1 \rvert$ tâm $\mathbf{c}$.
:::

::: solution exr:gmap-rodrigues-proof
1. Theo quy tắc dây chuyền, $(\mathbf{N} \circ \boldsymbol{\alpha})'(t) = d\mathbf{N}(\boldsymbol{\alpha}'(t)) = -W(\boldsymbol{\alpha}'(t))$. Vậy phương trình $(\mathbf{N} \circ \boldsymbol{\alpha})' = \lambda\boldsymbol{\alpha}'$ nói rằng $W(\boldsymbol{\alpha}') = -\lambda\boldsymbol{\alpha}'$. Điều này đúng khi và chỉ khi $\boldsymbol{\alpha}'(t)$ là một vectơ riêng của $W$, tức là một phương chính, với độ cong chính $-\lambda(t)$.
2. Theo phần 1, $(\mathbf{N} \circ \boldsymbol{\alpha})' = -k\boldsymbol{\alpha}'$. Vậy $(\boldsymbol{\alpha} + \mathbf{N}/k)' = \boldsymbol{\alpha}' - \boldsymbol{\alpha}' = \mathbf{0}$, và $\boldsymbol{\alpha} + \mathbf{N}/k$ là một điểm $\mathbf{c}$. Khi đó $\lVert \boldsymbol{\alpha} - \mathbf{c} \rVert = 1/\lvert k \rvert$.
3. Nếu $\boldsymbol{\alpha}' + s(\mathbf{N} \circ \boldsymbol{\alpha})' = \mathbf{0}$ thì $s \ne 0$ vì $\boldsymbol{\alpha}' \ne \mathbf{0}$, và $(\mathbf{N} \circ \boldsymbol{\alpha})' = -\boldsymbol{\alpha}'/s$, nên $\boldsymbol{\alpha}'$ là phương chính theo phần 1. Ngược lại, nếu $\boldsymbol{\alpha}'$ là phương chính với độ cong $k$ thì $k \ne 0$ vì $(\mathbf{N} \circ \boldsymbol{\alpha})' = -k\boldsymbol{\alpha}' \ne \mathbf{0}$, và $s = 1/k$ thỏa mãn. Theo công thức Taylor, hiệu của hai điểm là $h(\boldsymbol{\alpha}' + s(\mathbf{N} \circ \boldsymbol{\alpha})')(t) + O(h^2) = O(h^2)$. Điểm chung $\boldsymbol{\alpha}(t) + \mathbf{N}/k$ là tâm cong của thiết diện pháp tuyến.
:::

::: solution exr:gmap-joachimsthal
1. Dọc theo $\boldsymbol{\alpha}$, $\langle \mathbf{N}_1, \mathbf{N}_2 \rangle' = \langle \mathbf{N}_1', \mathbf{N}_2 \rangle + \langle \mathbf{N}_1, \mathbf{N}_2' \rangle$. Theo @thm:gmap-rodrigues, $\mathbf{N}_1' = \lambda_1\boldsymbol{\alpha}'$, và $\boldsymbol{\alpha}'$ tiếp xúc với $S_2$, nên số hạng thứ nhất bằng $0$. Nếu $\boldsymbol{\alpha}$ là một đường cong chính của $S_2$ thì cũng có $\mathbf{N}_2' = \lambda_2\boldsymbol{\alpha}'$, và số hạng thứ hai bằng $0$. Ngược lại, nếu tích trong không đổi thì $\langle \mathbf{N}_1, \mathbf{N}_2' \rangle = 0$. Ngoài ra $\langle \mathbf{N}_2, \mathbf{N}_2' \rangle = 0$, vì $\mathbf{N}_2$ có độ dài $1$. Vậy $\mathbf{N}_2'$ trực giao với $\mathbf{N}_1$ và $\mathbf{N}_2$, và $\boldsymbol{\alpha}'$ cũng vậy. Hai pháp tuyến độc lập, nên $\mathbf{N}_2'$ là một bội của $\boldsymbol{\alpha}'$, và @thm:gmap-rodrigues hoàn tất chứng minh.
2. Mỗi đường cong trên một mặt phẳng hay một mặt cầu là một đường cong chính của nó, theo @ex:gmap-forms. Vậy phần 1 áp dụng được với $S_1$ là mặt phẳng hay mặt cầu.
3. Một mặt phẳng nằm ngang cắt một mặt tròn xoay theo các vĩ tuyến. Nhờ tính đối xứng quay, góc giữa các pháp tuyến là như nhau tại mọi điểm của một vĩ tuyến. Ở nơi mặt phẳng cắt hoành, phần 2 chứng tỏ rằng vĩ tuyến là một đường cong chính.
:::

::: solution exr:gmap-ellipsoid-umbilics
1. Các đạo hàm của $F(\boldsymbol{\alpha}(t)) = 1$ là $\langle \nabla F, \boldsymbol{\alpha}' \rangle = 0$ và $\boldsymbol{\alpha}'^{\mathsf T} D^2F\,\boldsymbol{\alpha}' + \langle \nabla F, \boldsymbol{\alpha}'' \rangle = 0$, với $D^2F = 2\,\mathrm{diag}(1/a^2, 1/b^2, 1/c^2)$. Chia cho $\lVert \nabla F \rVert$. Theo @thm:gmap-meusnier, $\langle \boldsymbol{\alpha}''(0), \mathbf{N} \rangle = II_{\mathbf{p}}(\mathbf{w})$, nên $II_{\mathbf{p}}(\mathbf{w}) = -2Q(\mathbf{w})/\lVert \nabla F(\mathbf{p}) \rVert$.
2. Theo phần 1, $II_{\mathbf{p}}$ là một bội của $\lVert \mathbf{w} \rVert^2$ khi và chỉ khi $Q$ là một bội như thế. Thương $Q(\mathbf{w})/\lVert \mathbf{w} \rVert^2$ trên $\mathbb{R}^3$ nhận giá trị giữa $1/a^2$ và $1/c^2$. Mỗi mặt phẳng qua $\mathbf{0}$ cắt mặt phẳng $w_3 = 0$ và mặt phẳng $w_1 = 0$ theo các vectơ khác không. Trên mặt phẳng thứ nhất, thương không vượt quá $1/b^2$, và trên mặt phẳng thứ hai, thương không nhỏ hơn $1/b^2$. Nếu thương không đổi trên $T_{\mathbf{p}}S$, điều này buộc $\mu = 1/b^2$.
3. Ta có $Q(\mathbf{w}) - \lVert \mathbf{w} \rVert^2/b^2 = \gamma w_3^2 - \beta w_1^2$ với $\beta = 1/b^2 - 1/a^2 > 0$ và $\gamma = 1/c^2 - 1/b^2 > 0$. Nó là tích $(\sqrt\gamma\,w_3 - \sqrt\beta\,w_1)(\sqrt\gamma\,w_3 + \sqrt\beta\,w_1)$, nên nó triệt tiêu trên hợp của hai mặt phẳng chứa trục $y$. Một mặt phẳng tiếp xúc mà trên đó nó triệt tiêu là một trong hai mặt phẳng này, nên $\nabla F(\mathbf{p})/2 = (x/a^2, y/b^2, z/c^2)$ là một bội $t(\pm\sqrt\beta, 0, \sqrt\gamma)$. Vậy $y = 0$, $x = \pm a^2 t\sqrt\beta$ và $z = c^2 t\sqrt\gamma$. Phương trình của $S$ cho $t^2(a^2\beta + c^2\gamma) = 1$, với $a^2\beta + c^2\gamma = (a^2 - c^2)/b^2$. Khi đó $x^2 = a^4\beta b^2/(a^2 - c^2) = a^2(a^2 - b^2)/(a^2 - c^2)$, và tương tự $z^2 = c^2(b^2 - c^2)/(a^2 - c^2)$. Ngược lại, tại bốn điểm này $T_{\mathbf{p}}S$ là một trong hai mặt phẳng, và điểm đó là một điểm rốn.
:::

::: solution exr:gmap-euler1767
1. $k_n = \ell\cos^2\phi + 2m\cos\phi\sin\phi + n\sin^2\phi$. Với các công thức góc nhân đôi, biểu thức này là $L + M\cos 2\phi + N\sin 2\phi$ với $L = (\ell + n)/2$, $M = (\ell - n)/2$, $N = m$.
2. Viết $(M, N) = \rho(\cos 2\phi_0, \sin 2\phi_0)$ với $\rho > 0$. Khi đó $k_n = L + \rho\cos(2\phi - 2\phi_0)$, với giá trị lớn nhất tại $\phi_0$ và giá trị nhỏ nhất tại $\phi_0 + \pi/2$. Với công thức của Euler, đo $\phi$ từ thiết diện có độ cong lớn nhất. Khi đó $1/r = (f + g + (f - g)\cos 2\phi)/(2fg) = \cos^2\phi/g + \sin^2\phi/f$. Đây là @eq:gmap-euler với $k_1 = 1/g$ và $k_2 = 1/f$.
3. Các giá trị của $2\phi$ là $0^\circ$, $120^\circ$, $240^\circ$. Tổng của $\cos 2\phi$, của $\sin 2\phi$ và của $\cos 2\phi\sin 2\phi$ trên chúng bằng $0$, và tổng của $\cos^2 2\phi$ và của $\sin^2 2\phi$ bằng $3/2$. Vậy $L = (c_0 + c_1 + c_2)/3$, $M = (2c_0 - c_1 - c_2)/3$ và $N = (c_1 - c_2)/\sqrt3$.
:::

::: solution exr:gmap-meusnier1785
1. Mặt phẳng xiên chứa $\mathbf{T}$ và $\mathbf{n}$. Góc của nó với mặt phẳng tiếp xúc là góc giữa $\mathbf{n}$ và đường thẳng của $T_{\mathbf{p}}S$ trực giao với $\mathbf{T}$, tức $\pi/2 - \theta$ hoặc $\theta - \pi/2$. Vậy $\sin\omega = \lvert\cos\theta\rvert$. Theo @thm:gmap-meusnier, $\lvert k_n \rvert = \kappa\lvert\cos\theta\rvert$, tức là $1/R' = \sin\omega/R$, hay $R = R'\sin\omega$.
2. Mặt phẳng pháp tuyến theo phương của vĩ tuyến nằm ngang, và thiết diện có bán trục nhỏ $r$ dọc theo các đường nằm ngang của mặt phẳng xiên. Mặt phẳng xiên lập với mặt phẳng nằm ngang góc $\pi/2 - \omega$, nên bán trục lớn là $r/\cos(\pi/2 - \omega) = r/\sin\omega$. Điểm $\mathbf{p}$ là một đầu mút của trục lớn, vì tiếp tuyến tại đó song song với trục nhỏ. Một đường elip với các bán trục $\alpha > \beta$ có độ cong $\alpha/\beta^2$ tại đầu mút trục lớn, nên $R = \beta^2/\alpha = r\sin\omega$. Thiết diện pháp tuyến là đường tròn bán kính $R' = r$, và $R = R'\sin\omega$.
3. Đây là @thm:gmap-umbilical. Phát biểu bỏ sót mặt phẳng, nơi cả hai bán kính đều vô hạn.
:::

::: solution exr:gmap-dupin1813
1. Theo @prop:gmap-dupin, chỉ đồ cắt tia của $\mathbf{T}$ tại khoảng cách $1/\sqrt{\lvert k_n(\mathbf{T}) \rvert}$. Bình phương của nó là bán kính cong $1/\lvert k_n(\mathbf{T}) \rvert$ của thiết diện pháp tuyến.
2. Quan hệ liên hợp là đối xứng, vì $W$ tự liên hợp. Với các phương chính, $\langle W\mathbf{e}_1, \mathbf{e}_2 \rangle = k_1\langle \mathbf{e}_1, \mathbf{e}_2 \rangle = 0$. Một phương tiệm cận có $\langle W\mathbf{T}, \mathbf{T} \rangle = II(\mathbf{T}) = 0$.
3. Tại $\mathbf{p}$, dạng $\langle \mathbf{a}, \mathbf{b} \rangle_{II} = \langle W\mathbf{a}, \mathbf{b} \rangle$ là một tích trong, vì $k_1, k_2 > 0$. Các vectơ $\mathbf{w}_i/\sqrt{k_n(\mathbf{w}_i)}$ trực chuẩn đối với nó, và các vectơ $\mathbf{e}_i/\sqrt{k_i}$ cũng vậy. Ánh xạ $W^{-1}$ tự liên hợp đối với tích trong này, và $\langle W^{-1}\mathbf{a}, \mathbf{a} \rangle_{II} = \lVert \mathbf{a} \rVert^2$. Vết của $W^{-1}$ là tổng các $\langle W^{-1}\mathbf{a}_i, \mathbf{a}_i \rangle_{II}$ trên một cơ sở trực chuẩn bất kỳ $\mathbf{a}_1, \mathbf{a}_2$. Với hai cơ sở trên, điều này cho $1/k_n(\mathbf{w}_1) + 1/k_n(\mathbf{w}_2) = 1/k_1 + 1/k_2$.
:::

::: solution exr:gmap-ellipsoid-compute
1. Hiệu lớn nhất giữa $k_1k_2$ và $K$ trên lưới là $1.7 \cdot 10^{-7}$. Đây là sai số của các sai phân cấp hai với $h = 10^{-4}$, như @alg:gmap-principal dự đoán.
2. Giá trị nhỏ nhất $k_1 - k_2 \approx 0.0070$ đạt tại $u \approx 6.2753$, $v \approx 0.6519$, tức điểm $(2.3848, -0.0125, 0.6067)$. Điểm rốn $(3\sqrt{5/8}, 0, \sqrt{3/8}) \approx (2.3717, 0, 0.6124)$ có $v \approx 0.6591$ và $k_1 = k_2 = -0.375$. Lưới có bước $0.0157$ theo $u$ và $v$, nên nó không trúng điểm rốn, và $k_1 - k_2$ tăng tuyến tính theo khoảng cách tới điểm này.
3. Giá trị nhỏ nhất của $k_2$ là $-2.99767$ và giá trị lớn nhất của $k_1$ là $-0.111114$. Pháp tuyến bản đồ hướng ra ngoài, nên cả hai độ cong đều âm. Tại đầu mút $(\pm 3, 0, 0)$ của trục dài nhất, thiết diện pháp tuyến trong mặt phẳng $xz$ là đường elip với các bán trục $3$ và $1$, có độ cong $a/c^2 = 3$ tại đầu mút đó. Tại $(0, 0, \pm 1)$, cùng đường elip đó có độ cong $c/a^2 = 1/9$. Lưới đến gần các điểm này nhưng không chạm tới chúng.
:::

::: solution exr:gmap-lean
Với một ma trận đối xứng, biệt thức là $(a + c)^2 - 4(ac - b^2) = (a - c)^2 + 4b^2$, nên `nlinarith` đóng mục tiêu thứ nhất với các bình phương này. Với mục tiêu thứ hai, $\cos(\theta + \pi/2) = -\sin\theta$ và $\sin(\theta + \pi/2) = \cos\theta$, và phần còn lại là $(k_1 + k_2)(\sin^2\theta + \cos^2\theta - 1) = 0$.

```lean
example (a b c k₁ k₂ θ : ℝ) :
    0 ≤ (Matrix.trace !![a, b; b, c]) ^ 2 - 4 * Matrix.det !![a, b; b, c] ∧
      (k₁ * Real.cos θ ^ 2 + k₂ * Real.sin θ ^ 2)
        + (k₁ * Real.cos (θ + Real.pi / 2) ^ 2 + k₂ * Real.sin (θ + Real.pi / 2) ^ 2) = k₁ + k₂ := by
  constructor
  · simp only [Matrix.trace_fin_two_of, Matrix.det_fin_two_of]
    nlinarith [sq_nonneg (a - c), sq_nonneg b]
  · rw [Real.cos_add_pi_div_two, Real.sin_add_pi_div_two]
    linear_combination (k₁ + k₂) * Real.sin_sq_add_cos_sq θ
```
:::
