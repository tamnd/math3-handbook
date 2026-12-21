---
title: Đường trắc địa và phương trình của chúng
source: content/G3-curves-and-surfaces/08-geodesics/03-geo-geodesics.md
source_hash: "e1c17aa0"
translator: agent
reviewed_by: ""
---

Một đường thẳng trong mặt phẳng, đi với tốc độ không đổi, có gia tốc bằng không. Trên một mặt ta chỉ đòi hỏi gia tốc không có phần tiếp xúc, để đường cong không rẽ khi nhìn từ mặt. Các đường cong này là các đường trắc địa. Ta viết phương trình của chúng trong một bản đồ, chứng minh rằng qua mỗi điểm theo mỗi hướng có đúng một đường trắc địa, và tìm các đường trắc địa của những mặt đơn giản nhất.

## Định nghĩa và phương trình

::: definition def:geo-geodesic (Đường trắc địa)
Một đường cong $\boldsymbol{\gamma} \colon I \to S$ trên một khoảng mở $I$ là một **đường trắc địa** nếu vận tốc của nó là một trường song song dọc theo nó, tức là nếu
$$ \frac{D\boldsymbol{\gamma}'}{dt} = \mathbf{0} \quad \text{với mọi } t \in I . $$ {#eq:geo-geodesic}
Trên một mặt trừu tượng với mêtric $E$, $F$, $G$ trên một tập mở $U$ (@def:egr-abstract-metric), một đường cong $(u(t), v(t))$ trong $U$ là một đường trắc địa nếu nó là nghiệm của các phương trình @eq:geo-equations dưới đây.
:::

::: lean def:geo-geodesic
:::

Theo @def:geo-covariant-derivative, một đường cong trên $S \subseteq \mathbb{R}^3$ là một đường trắc địa khi và chỉ khi gia tốc $\boldsymbol{\gamma}''$ của nó vuông góc với $S$ tại mọi $t$. Các đường cong hằng là các đường trắc địa với vận tốc $\mathbf{0}$. Trên một mặt phẳng, $D\boldsymbol{\gamma}'/dt = \boldsymbol{\gamma}''$, nên các đường trắc địa là các đường cong $\mathbf{p} + t\mathbf{w}$, tức là các đường thẳng đi với tốc độ không đổi. Xích đạo $(\cos t, \sin t, 0)$ của mặt cầu đơn vị là một đường trắc địa, vì gia tốc $-\boldsymbol{\gamma}$ của nó là pháp tuyến.

::: proposition prop:geo-constant-speed (Đường trắc địa có tốc độ không đổi)
Một đường trắc địa có tốc độ không đổi. Một đường cong chính quy trên một mặt định hướng là một đường trắc địa khi và chỉ khi nó có tốc độ không đổi và $\kappa_g = 0$ tại mọi điểm.
:::

::: proof
Theo @eq:geo-covariant-rules, $\langle \boldsymbol{\gamma}', \boldsymbol{\gamma}' \rangle' = 2\langle D\boldsymbol{\gamma}'/dt, \boldsymbol{\gamma}' \rangle = 0$ với một đường trắc địa. Với khẳng định thứ hai, cho $\boldsymbol{\gamma}$ có tốc độ không đổi $c > 0$, và cho $\boldsymbol{\alpha}(s) = \boldsymbol{\gamma}(s/c)$ là phép tham số hóa lại của nó theo độ dài cung. Khi đó $D\boldsymbol{\gamma}'/dt = c^2\,D\boldsymbol{\alpha}'/ds$ tại các điểm tương ứng, và theo @eq:geo-split đại lượng này bằng $c^2 \kappa_g\,\mathbf{N} \times \mathbf{T}$. Nó bằng không khi và chỉ khi $\kappa_g = 0$.
:::

::: lean prop:geo-constant-speed
:::

Điều kiện về tốc độ là cần thiết. Đường cong $(\cos t^3, \sin t^3, 0)$ chạy dọc theo xích đạo, nơi $\kappa_g = 0$, nhưng tốc độ $3t^2$ của nó không phải là hằng số, nên nó không phải là đường trắc địa. Một đường trắc địa là một đường cong có $\kappa_g = 0$ cùng với một tham số tỉ lệ với độ dài cung.

Theo @eq:geo-split, một đường cong có $\kappa \ne 0$ tại một điểm thì có $\kappa_g = 0$ tại đó khi và chỉ khi $\kappa\,\mathbf{n}$ vuông góc với $S$. Điều này cho một phép thử thường không cần tính toán.

::: proposition prop:geo-principal-normal (Phép thử bằng pháp tuyến chính)
Một đường cong $\boldsymbol{\gamma}$ trên $S$ có tốc độ không đổi là một đường trắc địa khi và chỉ khi, tại mỗi $t$ mà độ cong của nó khác không, pháp tuyến chính của nó là $\pm\mathbf{N}$.
:::

::: proof
Một đường cong có tốc độ không đổi $c > 0$ có $\boldsymbol{\gamma}'' = c^2\kappa\,\mathbf{n}$, vì phép tham số hóa lại của nó theo độ dài cung có gia tốc $\kappa\,\mathbf{n}$. Vậy $\boldsymbol{\gamma}''$ vuông góc với $S$ khi và chỉ khi $\kappa = 0$ hoặc $\mathbf{n} = \pm\mathbf{N}$. Với $c = 0$ đường cong là hằng và cả hai vế đều đúng.
:::

::: lean prop:geo-principal-normal
:::

Mỗi kinh tuyến của một [[surface-of-revolution|mặt tròn xoay]], với một tham số tỉ lệ với độ dài cung, là một đường trắc địa. Nó nằm trong một mặt phẳng $P$ đi qua trục, và phép đối xứng qua $P$ biến mặt thành chính nó và giữ cố định kinh tuyến. Vậy $\mathbf{N}$ và pháp tuyến chính đều nằm trong $P$ và trực giao với $\mathbf{T}$, nên $\mathbf{n} = \pm\mathbf{N}$. Mỗi đường tròn lớn của một mặt cầu có pháp tuyến chính hướng về tâm, theo phương $\mathbf{N}$.

::: proposition prop:geo-equations (Phương trình đường trắc địa)
Cho $\mathbf{x}$ là một bản đồ và $\boldsymbol{\gamma}(t) = \mathbf{x}(u(t), v(t))$. Khi đó $\boldsymbol{\gamma}$ là một đường trắc địa khi và chỉ khi
$$ \begin{aligned} u'' + \Gamma^1_{11}\,u'^2 + 2\Gamma^1_{12}\,u'v' + \Gamma^1_{22}\,v'^2 &= 0 , \\ v'' + \Gamma^2_{11}\,u'^2 + 2\Gamma^2_{12}\,u'v' + \Gamma^2_{22}\,v'^2 &= 0 , \end{aligned} $$ {#eq:geo-equations}
với các ký hiệu tại $(u(t), v(t))$. Đây là các **phương trình đường trắc địa**. Trong ký hiệu chỉ số, $(x^k)'' + \sum_{i, j} \Gamma^k_{ij}\,(x^i)'(x^j)' = 0$ với $k = 1, 2$.
:::

::: proof
Vận tốc là $\boldsymbol{\gamma}' = u'\,\mathbf{x}_u + v'\,\mathbf{x}_v$. Đặt $a = u'$ và $b = v'$ trong @eq:geo-covariant-chart.
:::

::: lean prop:geo-equations
:::

Hệ @eq:geo-equations có cấp hai và không tuyến tính. Trên một mặt trừu tượng nó là định nghĩa của đường trắc địa, và nhờ đó mọi phần của chương này chỉ dùng @eq:geo-equations cũng đúng cho các mặt trừu tượng.

Chỉ có $E$, $F$, $G$ xuất hiện trong phương trình, và @eq:geo-covariant-isometry cho ngay kết quả sau.

::: proposition prop:geo-isometry (Phép đẳng cự biến đường trắc địa thành đường trắc địa)
Cho $\boldsymbol{\varphi} \colon S \to \bar{S}$ là một phép đẳng cự địa phương và $\boldsymbol{\gamma}$ là một đường trắc địa của $S$. Khi đó $\boldsymbol{\varphi} \circ \boldsymbol{\gamma}$ là một đường trắc địa của $\bar{S}$.
:::

::: proof
Vận tốc của $\boldsymbol{\varphi} \circ \boldsymbol{\gamma}$ là $d\boldsymbol{\varphi}(\boldsymbol{\gamma}')$, và theo @eq:geo-covariant-isometry đạo hàm hiệp biến của nó là $d\boldsymbol{\varphi}(D\boldsymbol{\gamma}'/dt) = \mathbf{0}$.
:::

## Sự tồn tại và tính duy nhất

Cho $\mathbf{p} \in S$ và $\mathbf{w} \in T_{\mathbf{p}}S$. Ta tìm một đường trắc địa $\boldsymbol{\gamma}$ với $\boldsymbol{\gamma}(0) = \mathbf{p}$ và $\boldsymbol{\gamma}'(0) = \mathbf{w}$.

::: theorem thm:geo-existence (Đường trắc địa tồn tại và duy nhất)
Cho $S$ là một mặt chính quy hoặc một mặt trừu tượng.

1. Với mỗi $\mathbf{p} \in S$ và $\mathbf{w} \in T_{\mathbf{p}}S$ có $\varepsilon > 0$ và một đường trắc địa $\boldsymbol{\gamma} \colon (-\varepsilon, \varepsilon) \to S$ với $\boldsymbol{\gamma}(0) = \mathbf{p}$ và $\boldsymbol{\gamma}'(0) = \mathbf{w}$.
2. Hai đường trắc địa có cùng điểm và cùng vận tốc tại $t = 0$ thì trùng nhau trên phần giao của các khoảng của chúng. Vậy có một khoảng mở lớn nhất $I_{\mathbf{w}} \ni 0$ trên đó một đường trắc địa $\boldsymbol{\gamma}_{\mathbf{w}}$ như vậy được xác định.
3. Mỗi $\mathbf{p}$ có một lân cận $V$, và có $\delta > 0$ và $\varepsilon > 0$, sao cho $\boldsymbol{\gamma}_{\mathbf{w}}(t)$ được xác định với mọi $\mathbf{q} \in V$, $\mathbf{w} \in T_{\mathbf{q}}S$ với $\lVert \mathbf{w} \rVert < \delta$, và $\lvert t \rvert < \varepsilon$. Trong một bản đồ nó là một hàm trơn đồng thời của $t$, của điểm $\mathbf{q}$ và của $\mathbf{w}$.
4. Với mỗi số $\lambda$, $\boldsymbol{\gamma}_{\lambda\mathbf{w}}(t) = \boldsymbol{\gamma}_{\mathbf{w}}(\lambda t)$, ở nơi một trong hai vế được xác định.
:::

::: proof
Cho $\mathbf{x} \colon U \to S$ là một bản đồ tại $\mathbf{p}$. Với $X = (u, v, u', v')$, hệ @eq:geo-equations là $X' = \mathbf{f}(X)$, trong đó $\mathbf{f} \colon U \times \mathbb{R}^2 \to \mathbb{R}^4$ là trơn. Trên một hình cầu đóng $B$ trong $U \times \mathbb{R}^2$ đạo hàm của $\mathbf{f}$ bị chặn, nên theo bất đẳng thức giá trị trung bình $\mathbf{f}$ thỏa mãn một điều kiện Lipschitz trên $B$. Định lý Picard và Lindelöf (@thm:scv-picard-lindelof) cho một nghiệm duy nhất trên một khoảng quanh $0$ với mỗi giá trị ban đầu trong $B$. Một khoảng chung dùng được cho mọi giá trị ban đầu trong một hình cầu nhỏ hơn. Cho $r$ là bán kính của $B$, cho $M > 0$ là một cận của $\lVert \mathbf{f} \rVert$ trên $B$, và cho $B'$ là hình cầu mở cùng tâm có bán kính $r/2$. Với $X_0 \in B'$, hình cầu đóng bán kính $r/2$ quanh $X_0$ nằm trong $B$. Hệ không phụ thuộc vào $t$, nên chứng minh của @thm:picard-lindelof, với độ dài của vectơ như ở Chương 1, áp dụng được trên hình cầu này với $a = r/(2M)$ và $b = r/2$. Nó cho nghiệm trên $[-h, h]$ với $h = \min(a, b/M) = r/(2M)$, như nhau với mọi $X_0 \in B'$. Nghiệm là một hàm trơn của $t$ và của giá trị ban đầu. Điều này chứng minh phần 1 và phần 3, với tập mở $B'$ của các giá trị ban đầu.

Với phần 2, cho $\boldsymbol{\gamma}_1$ và $\boldsymbol{\gamma}_2$ là các đường trắc địa trên các khoảng $I_1$ và $I_2$ có cùng dữ kiện ban đầu. Cho $J$ là tập các $t \in I_1 \cap I_2$ với $\boldsymbol{\gamma}_1(t) = \boldsymbol{\gamma}_2(t)$ và $\boldsymbol{\gamma}_1'(t) = \boldsymbol{\gamma}_2'(t)$. Nó chứa $0$ và đóng trong $I_1 \cap I_2$. Nó mở theo phần duy nhất của @thm:scv-picard-lindelof, áp dụng trong một bản đồ tại $\boldsymbol{\gamma}_1(t_0)$ với mỗi $t_0 \in J$. Khoảng $I_1 \cap I_2$ liên thông, nên $J = I_1 \cap I_2$. Hợp của các khoảng của mọi đường trắc địa như vậy là $I_{\mathbf{w}}$, và các đường trắc địa ghép khớp với nhau trên đó.

Với phần 4, cho $\boldsymbol{\beta}(t) = \boldsymbol{\gamma}_{\mathbf{w}}(\lambda t)$. Trong một bản đồ các tọa độ của nó là $u(\lambda t)$ và $v(\lambda t)$, với các đạo hàm cấp một $\lambda u'$, $\lambda v'$ và các đạo hàm cấp hai $\lambda^2 u''$, $\lambda^2 v''$. Mỗi số hạng của @eq:geo-equations nhận thừa số $\lambda^2$, nên $\boldsymbol{\beta}$ là một đường trắc địa. Nó có $\boldsymbol{\beta}(0) = \mathbf{p}$ và $\boldsymbol{\beta}'(0) = \lambda\mathbf{w}$, nên theo phần 2 nó là $\boldsymbol{\gamma}_{\lambda\mathbf{w}}$.
:::

Phần 4 đổi tốc độ lấy thời gian. Một đường trắc địa xuất phát với tốc độ gấp đôi sẽ đi hết cùng một vết trong một nửa thời gian. Ta dùng điều này trong @sec:geo-exponential để định nghĩa ánh xạ mũ trên cả một hình cầu.

## Mặt cầu và mặt trụ

::: proposition prop:geo-sphere (Đường trắc địa của mặt cầu)
Cho $\mathbf{p}$ là một điểm của mặt cầu đơn vị và $\mathbf{w} \in T_{\mathbf{p}}S^2$ với $\mathbf{w} \ne \mathbf{0}$. Đường trắc địa với $\boldsymbol{\gamma}(0) = \mathbf{p}$ và $\boldsymbol{\gamma}'(0) = \mathbf{w}$ là
$$ \boldsymbol{\gamma}_{\mathbf{w}}(t) = \cos(\lVert \mathbf{w} \rVert t)\,\mathbf{p} + \sin(\lVert \mathbf{w} \rVert t)\,\frac{\mathbf{w}}{\lVert \mathbf{w} \rVert} , \qquad t \in \mathbb{R} . $$ {#eq:geo-sphere}
Vậy các đường trắc địa của mặt cầu là các đường tròn lớn, đi với tốc độ không đổi, và các đường cong hằng.
:::

::: proof
Các vectơ $\mathbf{p}$ và $\mathbf{w}/\lVert \mathbf{w} \rVert$ là trực chuẩn, nên đường cong nằm trên mặt cầu. Nó có đúng điểm và vận tốc tại $t = 0$, và $\boldsymbol{\gamma}'' = -\lVert \mathbf{w} \rVert^2\,\boldsymbol{\gamma}$ vuông góc với mặt cầu tại $\boldsymbol{\gamma}(t)$. Vậy nó là một đường trắc địa, và theo @thm:geo-existence nó là đường duy nhất. Vết của nó là đường tròn lớn trong mặt phẳng sinh bởi $\mathbf{p}$ và $\mathbf{w}$.
:::

::: lean prop:geo-sphere
:::

Qua hai điểm của mặt cầu không xuyên tâm đối có một đường tròn lớn. Nó cho hai cung trắc địa giữa hai điểm, một cung ngắn và một cung dài, và cả hai đều là đường trắc địa. Vậy một đường trắc địa không nhất thiết là đường cong ngắn nhất giữa hai đầu mút của nó. Qua hai điểm xuyên tâm đối có vô số đường tròn lớn.

::: proposition prop:geo-cylinder (Đường trắc địa của mặt trụ)
Các đường trắc địa của mặt trụ $x^2 + y^2 = 1$ là các đường cong
$$ \boldsymbol{\gamma}(t) = \big(\cos(u_0 + at), \sin(u_0 + at), z_0 + bt\big) $$
với các hằng số $u_0$, $z_0$, $a$, $b$. Với $a \ne 0 \ne b$ đây là một đường đinh ốc, với $b = 0$ là một đường tròn, và với $a = 0$ là một đường thẳng.
:::

::: proof
Ánh xạ $\boldsymbol{\varphi}(u, z) = (\cos u, \sin u, z)$ từ mặt phẳng lên mặt trụ có $E = G = 1$ và $F = 0$ trong tọa độ $(u, z)$, nên theo @thm:ffm-isometry-criterion nó là một phép đẳng cự địa phương. Các đường trắc địa của mặt phẳng là các đường thẳng $(u_0 + at, z_0 + bt)$, và theo @prop:geo-isometry ảnh của chúng là các đường trắc địa. Mỗi điểm của mặt trụ là $\boldsymbol{\varphi}(u_0, z_0)$ với một $(u_0, z_0)$ nào đó, và $d\boldsymbol{\varphi}$ biến $\mathbb{R}^2$ lên mặt phẳng tiếp xúc tại đó. Vậy với mỗi điểm và vận tốc ban đầu, một trong các đường cong trên có các dữ kiện ban đầu này, và theo @thm:geo-existence nó là đường trắc địa.
:::

Mặt trụ cho thấy đường trắc địa có thể khác đường thẳng đến mức nào. Qua hai điểm của mặt trụ không cùng nằm trên một đường sinh, có vô số đường trắc địa. Chúng là ảnh của các đoạn thẳng từ $(u_0, z_0)$ đến $(u_1 + 2\pi k, z_1)$ với $k \in \mathbb{Z}$, quấn quanh mặt trụ $k$ vòng.

::: check chk:geo-geodesics
1. Đường cong $\boldsymbol{\gamma}(t) = (\cos t^2, \sin t^2, 0)$ trên mặt cầu đơn vị có phải là một đường trắc địa không? Vết của nó có phải là vết của một đường trắc địa không?
2. Viết @eq:geo-equations cho mặt phẳng trong bản đồ cực của @ex:egr-polar. Đường thẳng $y = 1$, đi theo $(t, 1)$, là $r = \sqrt{1 + t^2}$, $\theta = \operatorname{arccot} t$ trong bản đồ này. Kiểm tra rằng nó thỏa mãn phương trình thứ nhất.
3. Những đường tròn $x^2 + y^2 = 1$, $z = c$ nào của mặt trụ là đường trắc địa?
:::
