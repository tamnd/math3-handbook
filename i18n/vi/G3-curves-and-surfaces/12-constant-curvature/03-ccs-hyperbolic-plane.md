---
title: "Mặt phẳng hyperbolic"
source: content/G3-curves-and-surfaces/12-constant-curvature/03-ccs-hyperbolic-plane.md
source_hash: "5e7526ce"
translator: agent
reviewed_by: ""
---

Theo định lý Minding, mọi mặt có $K = -1$ trông giống nhau gần mỗi điểm. Mục này cho một mô hình chung cho tất cả chúng. Nó là một mặt trừu tượng theo nghĩa của @def:egr-abstract-metric: một tập của mặt phẳng với một dạng cơ bản thứ nhất, nhưng không có ánh xạ nào vào không gian.

## Mô hình nửa mặt phẳng

::: definition def:ccs-hyperbolic-plane (Mặt phẳng hyperbolic)
**Mặt phẳng hyperbolic** $\mathbb{H}$ là mặt trừu tượng trên nửa mặt phẳng mở $\{ (u, v) : v > 0 \}$ với
$$ E = G = \frac{1}{v^2} , \qquad F = 0 , \qquad ds^2 = \frac{du^2 + dv^2}{v^2} . $$ {#eq:ccs-hyperbolic-metric}
:::

::: lean def:ccs-hyperbolic-plane
:::

Một đường cong $\boldsymbol{\alpha}(t) = (u(t), v(t))$, $a \le t \le b$, có độ dài $\int_a^b \sqrt{u'^2 + v'^2}\,/\,v\;dt$. Độ dài của nó là độ dài Euclid với trọng số $1/v$, nên độ dài tăng không bị chặn gần trục $u$. Một miền $R$ có diện tích $\iint_R du\,dv/v^2$. Tại mỗi điểm mêtric là một bội của mêtric Euclid, nên góc giữa hai đường cong trong $\mathbb{H}$ là góc Euclid của chúng. Ta viết một điểm là $z = u + iv$ khi số phức làm một công thức ngắn hơn.

::: theorem thm:ccs-hyperbolic-curvature (Độ cong và các phép đẳng cự của mặt phẳng hyperbolic)
Mặt phẳng hyperbolic có độ cong Gauss $K = -1$ tại mỗi điểm. Các ánh xạ sau từ $\mathbb{H}$ lên chính nó là các phép đẳng cự: các phép tịnh tiến $z \mapsto z + b$ với $b \in \mathbb{R}$, các phép vị tự $z \mapsto cz$ với $c > 0$, phép đối xứng $u + iv \mapsto -u + iv$, và phép nghịch đảo $z \mapsto z/\lvert z \rvert^2$ qua đường tròn đơn vị.
:::

::: proof
Các tọa độ là đẳng nhiệt với $\lambda = 1/v^2$. Theo @thm:egr-isothermal,
$$ K = -\frac{\Delta \log\lambda}{2\lambda} = -\frac{v^2}{2}\,\frac{\partial^2}{\partial v^2}(-2\log v) = -\frac{v^2}{2} \cdot \frac{2}{v^2} = -1 . $$
Mỗi ánh xạ là một vi phôi từ $\mathbb{H}$ lên chính nó, nên theo @thm:ffm-isometry-criterion chỉ cần chứng tỏ rằng nó bảo toàn $\lvert dz \rvert / v$. Một phép tịnh tiến và phép đối xứng bảo toàn $\lvert dz \rvert$ và $v$. Một phép vị tự nhân cả hai với $c$. Phép nghịch đảo là $w = z/\lvert z \rvert^2 = 1/\bar z$, nên $\lvert dw \rvert = \lvert dz \rvert/\lvert z \rvert^2$ và $\operatorname{Im} w = v/\lvert z \rvert^2$, và tỉ số là $\lvert dz \rvert/v$.
:::

::: lean thm:ccs-hyperbolic-curvature
:::

## Đường trắc địa

Các ký hiệu Christoffel của $E = G = \lambda$, $F = 0$ là $\Gamma^1_{11} = -\Gamma^1_{22} = \Gamma^2_{12} = \lambda_u/2\lambda$ và $\Gamma^2_{22} = -\Gamma^2_{11} = \Gamma^1_{12} = \lambda_v/2\lambda$. Với $\lambda = v^{-2}$ điều này cho $\Gamma^2_{11} = 1/v$, $\Gamma^1_{12} = \Gamma^2_{22} = -1/v$, và các ký hiệu còn lại bằng $0$. Vậy các phương trình đường trắc địa là
$$ u'' - \frac{2u'v'}{v} = 0 , \qquad v'' + \frac{u'^2 - v'^2}{v} = 0 . $$ {#eq:ccs-hyperbolic-geodesics}

::: theorem thm:ccs-hyperbolic-geodesics (Các đường trắc địa của mặt phẳng hyperbolic) {lean="none: Lean chỉ kiểm tra rằng các đường cong trên các nửa đường tròn thỏa các phương trình trắc địa với tốc độ đơn vị, chứ không chứng minh rằng mỗi đường trắc địa chạy dọc theo một nửa đường thẳng đứng hoặc một nửa đường tròn, cũng không chứng minh rằng qua mỗi điểm theo mỗi hướng có đúng một trong các đường cong này"}
Các đường trắc địa tốc độ đơn vị của $\mathbb{H}$ chạy dọc theo các nửa đường thẳng đứng $u = a$ và dọc theo các nửa đường tròn $(u - a)^2 + v^2 = r^2$, $v > 0$. Qua mỗi điểm theo mỗi hướng có đúng một trong các đường cong này, và đường trắc địa tốc độ đơn vị trên nó được xác định với mọi $t \in \mathbb{R}$.
:::

::: proof
Cho $(u, v)$ là một đường trắc địa tốc độ đơn vị, nên $u'^2 + v'^2 = v^2$. Phương trình thứ nhất của @eq:ccs-hyperbolic-geodesics nói rằng $(u'/v^2)' = (u'' - 2u'v'/v)/v^2 = 0$. Vậy $u' = cv^2$ với một hằng số $c$.

Nếu $c = 0$, thì $u$ là hằng, $v' = \pm v$ và $v = v_0 e^{\pm t}$. Đường trắc địa chạy dọc theo một nửa đường thẳng đứng và được xác định với mọi $t$.

Nếu $c \ne 0$, đặt $a = u + v'/(cv)$. Theo phương trình thứ hai, $vv'' - v'^2 = -u'^2 = -c^2v^4$, nên
$$ a' = u' + \frac{vv'' - v'^2}{cv^2} = cv^2 - \frac{c^2v^4}{cv^2} = 0 . $$
Vậy $a$ là một hằng số, $u - a = -v'/(cv)$, và
$$ (u - a)^2 + v^2 = \frac{v'^2 + c^2v^4}{c^2v^2} = \frac{v'^2 + u'^2}{c^2v^2} = \frac{1}{c^2} . $$
Đường trắc địa chạy dọc theo nửa đường tròn tâm $(a, 0)$ và bán kính $r = 1/\lvert c \rvert$, và $u$ đơn điệu vì $u' \ne 0$.

Qua một điểm $q$ theo hướng thẳng đứng có một nửa đường thẳng đứng. Theo mọi hướng khác, đường thẳng qua $q$ vuông góc với hướng đó gặp trục $u$ tại một điểm $(a, 0)$. Nửa đường tròn có tâm này đi qua $q$ là đường cong duy nhất trong các đường cong trên có tiếp tuyến này tại $q$. Đường trắc địa với các giá trị ban đầu này (@thm:geo-existence) chạy dọc theo một trong các đường cong, nên nó chạy dọc theo đường cong này. Theo góc $\phi$ của $u = a + r\cos\phi$, $v = r\sin\phi$, phần tử độ dài là $d\phi/\sin\phi$, tích phân của nó phân kỳ tại $\phi = 0$ và tại $\phi = \pi$. Vậy một đường trắc địa trên một nửa đường tròn cần thời gian vô hạn để tới một trong hai đầu, và nó được xác định với mọi $t$.
:::

@fig:ccs-half-plane cho thấy các đường trắc địa qua một điểm. Hai điểm bất kỳ của $\mathbb{H}$ nằm trên đúng một đường trắc địa. Qua một điểm nằm ngoài một đường trắc địa $\gamma$ có vô số đường trắc địa không gặp $\gamma$. Vậy tiên đề song song của Euclid không đúng trong $\mathbb{H}$, còn các tiên đề khác của hình học phẳng vẫn đúng. Đây là mô hình của một hình học phi Euclid mà Beltrami tìm ra vào năm 1868 [@beltrami1868]. Khoảng cách giữa các điểm $(0, v_1)$ và $(0, v_2)$ là $\lvert \log(v_2/v_1) \rvert$ (@exr:ccs-distance).

## Tam giác

Một [tam giác trắc địa]{.idx} trong $\mathbb{H}$ là một miền đơn được bao bởi ba cung trắc địa, với ba góc trong $\alpha$, $\beta$, $\gamma$ tại các đỉnh của nó.

::: proposition prop:ccs-hyperbolic-area (Diện tích của một tam giác hyperbolic)
Một tam giác trắc địa $T$ trong $\mathbb{H}$ với các góc $\alpha$, $\beta$, $\gamma$ có diện tích $\pi - (\alpha + \beta + \gamma)$. Đặc biệt $\alpha + \beta + \gamma < \pi$, và diện tích của mỗi tam giác nhỏ hơn $\pi$.
:::

::: proof
Nửa mặt phẳng là một bản đồ, và $T$ là một miền đơn trong đó. Theo @thm:lgb-angle-sum, $\alpha + \beta + \gamma = \pi + \iint_T K\,dA = \pi - \operatorname{area}(T)$.
:::

::: lean prop:ccs-hyperbolic-area
:::

::: figure fig:ccs-half-plane {fig=g3-ccs-half-plane width=1.0}
Trái: các đường trắc địa của $\mathbb{H}$ qua điểm $(0, 1)$, theo các hướng cách nhau $15^\circ$. Phải: một tam giác trắc địa với các góc $\alpha$, $\beta$, $\gamma$, và miền phía trên nửa đường tròn $u^2 + v^2 = 1$ giữa các đường thẳng $u = \pm 1$, có diện tích $\pi$.
:::

Diện tích tiến tới $\pi$ khi ba đỉnh tiến tới trục $u$, nơi các góc tiến tới $0$. Với miền $\lvert u \rvert < 1$, $v > \sqrt{1 - u^2}$ của @fig:ccs-half-plane, mà các cạnh chỉ gặp nhau tại trục $u$ và tại vô cực,
$$ \int_{-1}^{1} \int_{\sqrt{1 - u^2}}^{\infty} \frac{dv}{v^2}\, du = \int_{-1}^{1} \frac{du}{\sqrt{1 - u^2}} = \pi . $$
Vậy một tam giác của mặt phẳng hyperbolic có thể có cạnh lớn, nhưng không bao giờ có diện tích lớn.

## Mặt giả cầu trong nửa mặt phẳng

Cho $\mathbf{x}(s, \theta)$ là bản đồ của mặt giả cầu từ @prop:ccs-pseudosphere, với $ds^2 + e^{-2s}d\theta^2$, và đặt $v = e^s$ và $u = \theta$. Khi đó $ds = dv/v$ và $e^{-2s}d\theta^2 = du^2/v^2$, nên mêtric trở thành @eq:ccs-hyperbolic-metric.

::: example ex:ccs-pseudosphere-map (Mặt giả cầu là thương của một phần của mặt phẳng hyperbolic)
Ánh xạ $\Phi(u, v) = \mathbf{x}(\log v, u)$ từ miền $v > 1$ của $\mathbb{H}$ lên mặt giả cầu là một phép đẳng cự địa phương, và $\Phi(u + 2\pi, v) = \Phi(u, v)$. Nó biến dải $0 \le u < 2\pi$, $v > 1$ một đối một lên mặt giả cầu. Các đường thẳng đứng đi tới các kinh tuyến, các đường nằm ngang $v = \text{const}$ tới các vĩ tuyến, và đường $v = 1$ tới cạnh.
:::

Vậy các đường trắc địa của mặt giả cầu là ảnh của các phần của các đường trắc địa của $\mathbb{H}$ trong $v > 1$. Một nửa đường tròn bán kính $r > 1$ cho một đường trắc địa rời cạnh, leo lên tới vĩ tuyến $s = \log r$ rồi trở về cạnh. @fig:ccs-pseudosphere-map cho thấy dải, một tam giác và ảnh của chúng. Chỉ các kinh tuyến leo lên mãi mãi.

::: figure fig:ccs-pseudosphere-map {fig=g3-ccs-pseudosphere-map width=1.0}
Trái: dải $0 \le u \le 2\pi$, $1 \le v \le 5$ của nửa mặt phẳng với các đường tọa độ của nó và một tam giác trắc địa. Phải: ảnh của chúng trên mặt giả cầu qua $\Phi$. Tam giác có cùng các góc và cùng diện tích trong cả hai hình.
:::

::: check chk:ccs-hyperbolic-plane
1. Tìm độ dài hyperbolic của đoạn nằm ngang từ $(0, 1)$ tới $(a, 1)$.
2. Tìm đường trắc địa qua $(0, 1)$ và $(2, 1)$.
3. Một tam giác trắc địa trong $\mathbb{H}$ có các góc $\pi/2$, $\pi/4$ và $\pi/6$. Tìm diện tích của nó.
:::
