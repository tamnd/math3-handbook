---
title: Lời giải
source: content/G3-curves-and-surfaces/02-global-plane-curves/solutions.md
source_hash: "93e07edc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gpc-signed
1. Với $(t, t^2)$, $\boldsymbol{\gamma}' = (1, 2t)$ và $\boldsymbol{\gamma}'' = (0, 2)$, nên định thức bằng $2$ và tại $t = 0$, nơi tốc độ bằng $1$, $\kappa_s = 2$. Với $(t, -t^2)$ nó bằng $-2$: parabol thứ nhất rẽ trái, parabol thứ hai rẽ phải.
2. $\theta(s) = \arctan s$, nên $\mathbf{e}(\theta) = (1, s)/\sqrt{1 + s^2}$. Khi đó $\int_0^s du/\sqrt{1 + u^2} = \operatorname{arsinh} s$ và $\int_0^s u\,du/\sqrt{1 + u^2} = \sqrt{1 + s^2} - 1$. Với $x = \operatorname{arsinh} s$ ta được $s = \sinh x$ và $y = \cosh x - 1$.
3. Các giá trị $0.3 + 2\pi k$ với $k$ nguyên, vì hai hàm góc sai khác nhau một bội hằng của $2\pi$.
:::

::: answer chk:gpc-rotation-index
1. $\det(\boldsymbol{\gamma}', \boldsymbol{\gamma}'') = \det\big((-3\sin t, -\cos t), (-3\cos t, \sin t)\big) = -3$, nên $\kappa_s < 0$ ở mọi nơi và chỉ số âm theo @eq:gpc-index-integral. Đường cong là ảnh gương của $(3\cos t, \sin t)$ qua trục $x$, vốn có chỉ số $1$, nên chỉ số bằng $-1$.
2. $2\pi n = \int_0^{10} \kappa_s\,ds \le 5 < 2\pi$, nên $n < 1$, và $n$ là một số nguyên.
3. Với $u = 0$, đường cong là điểm hằng $\mathbf{0}$, với $\boldsymbol{\gamma}_0' = \mathbf{0}$, nên nó không chính quy.
:::

::: answer chk:gpc-turning-tangents
1. Đường hình số tám đi qua gốc tọa độ hai lần, tại $t = 0$ và $t = \pi$. Vậy $\boldsymbol{\beta}(s_2) = \boldsymbol{\beta}(s_1)$ tại một điểm của $\Delta$ nằm ngoài đường chéo, trường hợp thứ ba của @eq:gpc-secant chia cho $0$, và @lem:gpc-secant không còn đúng.
2. Theo @thm:gpc-hopf chỉ số bằng $\pm 1$, và theo @eq:gpc-index-integral nó có dấu của $\int \kappa_s\,ds > 0$.
3. Một hình vuông đi theo chiều kim đồng hồ rẽ phải một góc $\pi/2$ tại mỗi góc, nên mỗi $\varepsilon_i = -\pi/2$. Các cạnh không quay, và tổng bằng $4 \cdot (-\pi/2) = -2\pi$.
:::

::: answer chk:gpc-convex
1. Đường cong là đơn, và $\det(\boldsymbol{\gamma}', \boldsymbol{\gamma}'') = \det\big((-\sin t, 2\cos t), (-\cos t, -2\sin t)\big) = 2 > 0$, nên $\kappa_s > 0$ và đường cong là lồi.
2. Các đoạn thẳng có $\kappa_s = 0$. Mỗi nửa đường tròn có $\kappa_s = 1$ trên độ dài $\pi$. Tổng bằng $2\pi$, như @cor:gpc-plane-total dự đoán cho một đường cong lồi, mặc dù đường cong chỉ thuộc lớp $C^1$.
3. Theo @thm:gpc-fenchel, $2\pi \le \int_0^L \kappa\,ds \le L$.
:::

::: answer chk:gpc-isoperimetric
1. Hình chữ nhật có $A = 2$, $L = 6$ và $Q = 8\pi/36 = 2\pi/9 \approx 0.698$. Tam giác đều có $Q_3 = \pi/(3\tan(\pi/3)) = \pi/(3\sqrt3) \approx 0.605$.
2. $A \le L^2/4\pi = 10\,000/4\pi \approx 795.8$ m², đạt được bởi một đường tròn bán kính $50/\pi \approx 15.9$ m.
3. Các giá trị $x(0) = r$ và $x(s_1) = -r$ làm $\bar y$ liên tục, vì $\bar y = 0$ tại cả hai điểm chuyển, và chúng làm hai tích phân bằng $F(r) - F(-r) = \pi r^2/2$.
:::

::: answer chk:gpc-four-vertex
1. Giữa hai đỉnh kề nhau, $\kappa_s'$ liên tục và khác $0$, nên nó có một dấu. Sau một vòng quanh đường cong, dấu trở về như lúc đầu, nên số lần đổi dấu là chẵn.
2. Với $b > 1$ chỉ số bằng $1$, vì $\boldsymbol{\gamma}' = ie^{it}(b + e^{it})$ và $b + e^{it}$ nằm trong nửa mặt phẳng phải. Tử số của @eq:gpc-limacon-curvature có giá trị nhỏ nhất $b^2 - 3b + 2 = (b - 1)(b - 2)$ tại $t = \pi$. Vậy đường limaçon là một đường oval đúng khi $b > 2$.
3. Với $(t, t^4)$, $\kappa_s = 12t^2/(1 + 16t^6)^{3/2}$, với $d\kappa_s/dt = 24t(1 - 56t^6)/(1 + 16t^6)^{5/2}$. Các đỉnh nằm tại $t = 0$ và $t = \pm 56^{-1/6}$. Đường cong không đóng, nên định lý không nói gì về nó.
:::

::: answer chk:gpc-numeric
1. Tại mỗi đỉnh, $\mathbf{a}$ và $\mathbf{b}$ trực giao với $\det(\mathbf{a}, \mathbf{b}) = 1$, nên mỗi góc quay bằng $\pi/2$. Tổng bằng $2\pi$, và chương trình trả về $1$ và $1$.
2. Với $n = 2$, đa giác là đoạn thẳng từ $(1, 0)$ đến $(-1, 0)$ rồi quay lại. Tại mỗi đỉnh $\mathbf{b} = -\mathbf{a}$, nên góc quay bằng $\pi$, một điểm lùi, và $-\pi$ cũng dùng được. Tiếp tuyến thật quay một góc $\pi$ giữa hai điểm mẫu, và mẫu không mang thông tin nào về chiều quay.
3. Đa giác nội tiếp có diện tích $\frac{n}{2}ab\sin(2\pi/n) = \pi ab\big(1 - \frac{2\pi^2}{3n^2} + \dots\big)$, nên sai số giảm như $1/n^2$. Với $4000$ điểm, nó khoảng $2.6 \times 10^{-6}$.
:::

## Lời giải

::: solution exr:gpc-ellipse-vertices
Theo @eq:gpc-ellipse-curvature, giá trị lớn nhất là $a/b^2$, tại các đầu mút $(\pm a, 0)$ của trục dài, và giá trị nhỏ nhất là $b/a^2$, tại $(0, \pm b)$. Các đường tròn mật tiếp ở đó có bán kính $b^2/a$ và $a^2/b$. Tỉ số của hai giá trị là $a^3/b^3$, nên nó bằng $4$ khi $a/b = 4^{1/3} \approx 1.587$.
:::

::: solution exr:gpc-limacon-index
Theo ký hiệu phức, $\boldsymbol{\gamma} = be^{it} + \frac12(e^{2it} + 1)$, nên $\boldsymbol{\gamma}' = ie^{it}(b + e^{it})$. Với $b = 2$, thừa số $2 + e^{it}$ nằm trong hình tròn bán kính $1$ tâm $2$, và acgumen chính của nó liên tục với giá trị bằng nhau tại hai đầu. Thừa số $ie^{it}$ quay một vòng, nên chỉ số bằng $1$. Với $b = \frac12$, $\boldsymbol{\gamma}' = ie^{2it}(1 + \frac12 e^{-it})$ cho $2$, như trong @ex:gpc-index-examples.

Tiếp tuyến nằm ngang nơi $y' = 0$. Ở đây $y = b\sin t + \frac12\sin 2t$, nên $y' = 2\cos^2 t + b\cos t - 1$ và $\cos t = (-b \pm \sqrt{b^2 + 8})/4$. Với $b = 2$ chỉ có thể $\cos t = (\sqrt3 - 1)/2 \approx 0.366$, tại hai điểm $t \approx \pm 1.196$. Với $b = \frac12$ cả hai nghiệm $0.593$ và $-0.843$ đều có thể, tại bốn điểm $t \approx \pm 0.936$ và $t \approx \pm 2.574$.
:::

::: solution exr:gpc-rounded-triangle
1. Trên mỗi cạnh của $P$, đường cong $C_\rho$ là cạnh đó dời ra ngoài một khoảng $\rho$ theo pháp tuyến hướng ra ngoài của nó. Quanh mỗi góc, nó là một cung bán kính $\rho$ từ pháp tuyến của một cạnh đến pháp tuyến của cạnh tiếp theo. Vậy góc của cung là góc ngoài $\varepsilon_i$ của góc đó. Tại các chỗ nối, cả hai mảnh có tiếp tuyến trực giao với cùng một pháp tuyến, nên $C_\rho$ thuộc lớp $C^1$. Các cung có $\kappa_s = 1/\rho$ và độ dài $\rho\varepsilon_i$, nên độ cong toàn phần là $\sum \varepsilon_i = 2\pi$ theo @ex:gpc-polygon-angles. Mọi tiếp tuyến của $C_\rho$ là một đường thẳng $\mathbf{x} \cdot \mathbf{u} = c + \rho$, trong đó $P$ nằm trong nửa mặt phẳng $\mathbf{x} \cdot \mathbf{u} \le c$ và $\mathbf{u}$ là một pháp vectơ đơn vị của một cạnh hoặc một góc. Khi đó mọi điểm cách $P$ không quá $\rho$ đều thỏa mãn $\mathbf{x} \cdot \mathbf{u} \le c + \rho$, nên $C_\rho$ là lồi.
2. Các đoạn thẳng có tổng độ dài $p$ và các cung có tổng độ dài $\rho\sum\varepsilon_i = 2\pi\rho$. Miền gồm $P$, một hình chữ nhật bề rộng $\rho$ trên mỗi cạnh, với tổng diện tích $p\rho$, và một hình quạt góc $\varepsilon_i$ tại mỗi góc, với tổng diện tích $\frac12\rho^2\sum\varepsilon_i = \pi\rho^2$.
3. Với $p = 4$ và $a = 1$, $L^2 - 4\pi A = (4 + 2\pi\rho)^2 - 4\pi(1 + 4\rho + \pi\rho^2) = 16 - 4\pi > 0$, với mọi $\rho$.
:::

::: solution exr:gpc-reflection-sign
1. Cột thứ nhất của $Q$ là một vectơ đơn vị $\mathbf{e}(\alpha)$, và cột thứ hai là một vectơ đơn vị trực giao với nó, tức là $\pm J\mathbf{e}(\alpha)$. Vậy $Q$ là phép quay $R_\alpha$, với $\det Q = 1$, hoặc $R_\alpha S$ với $S = \operatorname{diag}(1, -1)$ và $\det Q = -1$. Các phép quay giao hoán với $J$, vốn cũng là một phép quay, và tính trực tiếp cho $SJ = -JS$. Vậy $QJ = (\det Q)\,JQ$.
2. $\tilde{\mathbf{T}} = Q\mathbf{T}$, và $\tilde{\mathbf{T}}' = Q\mathbf{T}' = \kappa_s QJ\mathbf{T} = (\det Q)\kappa_s\,JQ\mathbf{T} = (\det Q)\kappa_s\,J\tilde{\mathbf{T}}$.
3. Với $Q = R_\alpha S$, $Q\mathbf{e}(\theta) = \mathbf{e}(\alpha - \theta)$. Vậy nếu $\theta$ là một hàm góc của đường cong thì $\alpha - \theta$ là một hàm góc của ảnh gương của nó, và độ thay đổi của nó là $-(\theta(b) - \theta(a))$. Lập luận này chỉ cần lớp $C^1$.
:::

::: solution exr:gpc-rectangle-ratio
1. $A = ab$ và $L = 2(a + b)$, nên $Q = 4\pi ab/4(a + b)^2 = \pi ab/(a + b)^2$. Vì $4ab \le (a + b)^2$, với dấu bằng chỉ khi $a = b$, hình vuông có tỉ số lớn nhất, bằng $\pi/4$.
2. Một hình tròn là lồi, nên nếu đường cong nằm trong một hình tròn đóng bán kính $R$ thì miền mà nó bao cũng nằm trong hình tròn đó, và $A \le \pi R^2$. Mỗi điểm của đường cong được nối với một điểm cố định $\mathbf{p}$ của đường cong bởi một cung có độ dài không quá $L/2$, và dây cung không dài hơn cung. Vậy đường cong nằm trong hình tròn bán kính $L/2$ tâm $\mathbf{p}$.
:::

::: solution exr:gpc-closed-condition
1. Nếu $\boldsymbol{\beta}$ đóng với chu kỳ $L$ thì $\mathbf{e}(\theta(L)) = \mathbf{T}(L) = \mathbf{T}(0) = \mathbf{e}(\theta(0))$, nên $\int_0^L \kappa = \theta(L) - \theta(0) \in 2\pi\mathbb{Z}$.
2. Với $\kappa = 0$ tích phân bằng $0$, nhưng $\boldsymbol{\beta}(s) = \mathbf{p}_0 + s\,\mathbf{e}(\theta_0)$ là một đường thẳng.
3. Vì $\kappa$ có chu kỳ $L$, $\theta(s + L) - \theta(s) = \int_0^L \kappa$ với mọi $s$. Nếu giá trị này là $2\pi n$ thì $\mathbf{e}(\theta)$ có chu kỳ $L$, và $\boldsymbol{\beta}(s + L) - \boldsymbol{\beta}(s) = \int_s^{s+L} \mathbf{e}(\theta) = \int_0^L \mathbf{e}(\theta)$. Vậy $\boldsymbol{\beta}$ có chu kỳ $L$ khi và chỉ khi tích phân này bằng $\mathbf{0}$. Khi đó $\boldsymbol{\beta}' = \mathbf{e}(\theta)$ cũng có chu kỳ $L$. Chiều ngược lại là phần 1 cùng với $\boldsymbol{\beta}(L) = \boldsymbol{\beta}(0)$.
4. Với $\lvert c \rvert < 1$, $\kappa > 0$ và $\int_0^{2\pi} \kappa = 2\pi$. Nếu $\boldsymbol{\beta}$ đóng thì nó là một đường oval. Với $c \ne 0$, $\kappa' = -c\sin s$ chỉ triệt tiêu tại $s = 0$ và $s = \pi$, nên đường oval chỉ có hai đỉnh, trái với @thm:gpc-four-vertex.
:::

::: solution exr:gpc-parallel-curve
1. $\boldsymbol{\beta}_r' = \mathbf{T} - rJ\mathbf{T}' = \mathbf{T} - r\kappa_s J^2\mathbf{T} = (1 + r\kappa_s)\mathbf{T}$. Vì $\kappa_s > 0$, tốc độ $1 + r\kappa_s$ dương. Vectơ tiếp tuyến đơn vị là $\mathbf{T}$, nên hàm góc vẫn là $\theta$, và theo @prop:gpc-angle-derivative, với độ dài cung $\sigma$ của $\boldsymbol{\beta}_r$, độ cong có dấu là $d\theta/d\sigma = \kappa_s/(1 + r\kappa_s)$.
2. Độ dài là $\int_0^L (1 + r\kappa_s)\,ds = L + 2\pi r$, vì chỉ số bằng $1$.
3. $(\boldsymbol{\beta} + rJ\mathbf{T})' = (1 - r\kappa_s)\mathbf{T}$, bằng $\mathbf{0}$ nơi $\kappa_s = 1/r$. Vậy đường cong song song phía trong chính quy khi và chỉ khi $1/r$ không phải là một giá trị của $\kappa_s$, tức là $r < 1/\max\kappa_s$ hoặc $r > 1/\min\kappa_s$. Trong trường hợp thứ hai nó chạy ngược chiều.
:::

::: solution exr:gpc-curvature-bound
1. Theo @thm:gpc-fenchel, $2\pi \le \int_0^L \kappa \le L/R$.
2. Theo @eq:gpc-index-integral, $2\pi\lvert n \rvert = \lvert \int_0^L \kappa_s \rvert \le L/R$.
3. Đường tròn bán kính $R$ chạy $\lvert n \rvert$ lần có độ dài $2\pi R\lvert n \rvert$ và $\lvert \kappa_s \rvert = 1/R$.
:::

::: solution exr:gpc-epicycle-proof
1. $\boldsymbol{\gamma}' = ie^{it} + iak\,e^{ikt}$, nên $\lVert \boldsymbol{\gamma}' \rVert \ge \lvert 1 - a\lvert k \rvert \rvert > 0$.
2. Nếu $a\lvert k \rvert < 1$, viết $\boldsymbol{\gamma}' = ie^{it}\big(1 + ak\,e^{i(k-1)t}\big)$. Thừa số thứ hai nằm trong hình tròn bán kính $a\lvert k \rvert < 1$ tâm $1$, trong nửa mặt phẳng phải, nên acgumen chính của nó liên tục và trở về giá trị ban đầu. Góc của một tích là tổng các góc, nên chỉ số bằng chỉ số của $ie^{it}$, tức là $1$. Nếu $a\lvert k \rvert > 1$, viết $\boldsymbol{\gamma}' = iak\,e^{ikt}\big(1 + e^{i(1-k)t}/(ak)\big)$. Thừa số thứ hai lại nằm trong hình tròn bán kính $1/(a\lvert k \rvert) < 1$ tâm $1$, và $iak\,e^{ikt}$ có hàm góc $kt + c$. Vậy chỉ số bằng $k$.
3. Liên hợp phức của nó là $e^{it} + 0.4\,e^{-2it}$, với $k = -2$ và $a\lvert k \rvert = 0.8 < 1$, nên có chỉ số $1$. Phép liên hợp phức là phép đối xứng qua trục thực, nên theo @exr:gpc-reflection-sign đường cong có chỉ số $-1$.
:::

::: solution exr:gpc-hemisphere-sharp
1. Đường xích đạo $(\cos t, \sin t, 0)$ có độ dài $2\pi$. Với $\mathbf{m} = \pm\mathbf{e}_3$, mọi điểm của nó có $\mathbf{x} \cdot \mathbf{m} = 0$. Ngược lại, hình chiếu $\mathbf{m}'$ của $\mathbf{m}$ lên mặt phẳng $z = 0$ khác $\mathbf{0}$, và điểm $-\mathbf{m}'/\lVert \mathbf{m}' \rVert$ của đường xích đạo có $\mathbf{x} \cdot \mathbf{m} < 0$.
2. Nếu đường cong không nằm trong nửa mặt cầu mở nào thì với mọi vectơ đơn vị $\mathbf{m}$, nó có một điểm với $\mathbf{x} \cdot \mathbf{m} \le 0$ và, dùng $-\mathbf{m}$, một điểm với $\mathbf{x} \cdot \mathbf{m} \ge 0$. Theo định lý giá trị trung gian, nó gặp đường tròn lớn $\mathbf{x} \cdot \mathbf{m} = 0$. Ngược lại, một đường cong trong nửa mặt cầu $\mathbf{x} \cdot \mathbf{m} > 0$ không gặp đường tròn lớn này. Cận của độ dài là @lem:gpc-hemisphere.
3. Theo @eq:scv-kappa-tau-any, độ cong với một tham số bất kỳ là $\lVert \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' \rVert/\lVert \boldsymbol{\gamma}' \rVert^3$, và độ cong toàn phần là $\int_0^{2\pi} \kappa\,\lVert \boldsymbol{\gamma}' \rVert\,dt$. Một phép cầu phương với $4 \times 10^5$ điểm cho $6.462$ với $c = 0.1$, $8.950$ với $c = 0.6$ (@fig:gpc-indicatrix) và $10.107$ với $c = 1$. Tất cả đều vượt quá $2\pi \approx 6.283$, và giá trị dần tới $2\pi$ khi $c \to 0$, khi đường cong trở thành một đường tròn.
:::

::: solution exr:gpc-wirtinger
1. $\int_0^{2\pi} e^{i(l - k)s}\,ds$ bằng $2\pi$ khi $l = k$ và bằng $0$ trong các trường hợp khác. Khai triển $\overline{f}\,g$ và lấy tích phân từng số hạng.
2. $f' = \sum ik\,c_k e^{iks}$, nên theo phần 1, $\frac{1}{2\pi}\int \lvert f' \rvert^2 = \sum k^2\lvert c_k \rvert^2 \ge \sum \lvert c_k \rvert^2 = \frac{1}{2\pi}\int \lvert f \rvert^2$, vì $c_0 = 0$ và $k^2 \ge 1$ với $k \ne 0$. Dấu bằng xảy ra khi và chỉ khi $c_k = 0$ với $\lvert k \rvert \ge 2$.
3. Tích phân từng phần cùng với tính tuần hoàn cho $\frac{1}{2\pi}\int z' e^{-iks} = ik\,\frac{1}{2\pi}\int z\,e^{-iks} = ikc_k$. Vì $\lvert z' \rvert = 1$, công thức Parseval cho $1 = \sum k^2\lvert c_k \rvert^2$. Tiếp theo, $\overline{z}\,z' = (xx' + yy') + i(xy' - yx')$, nên theo @eq:gpc-area, $A = \frac12\int_0^{2\pi} \operatorname{Im}(\overline{z}\,z')\,ds$. Công thức Parseval cho cặp $z, z'$ cho $\frac{1}{2\pi}\int \overline{z}\,z' = \sum \overline{c_k}\,ikc_k = i\sum k\lvert c_k \rvert^2$, nên $A = \pi\sum k\lvert c_k \rvert^2$.
4. Với mọi số nguyên $k$, $k \le k^2$, với dấu bằng chỉ khi $k = 0$ và $k = 1$. Vậy $A \le \pi\sum k^2\lvert c_k \rvert^2 = \pi$. Dấu bằng buộc $c_k = 0$ với mọi $k$ khác, nên $z = c_0 + c_1e^{is}$, một đường tròn.
:::

::: solution exr:gpc-limacon-vertices
1. Với $\mathbf{e} = \mathbf{e}(t)$ và $\mathbf{e}' = J\mathbf{e}$: $\boldsymbol{\gamma}' = r'\mathbf{e} + rJ\mathbf{e}$ và $\boldsymbol{\gamma}'' = (r'' - r)\mathbf{e} + 2r'J\mathbf{e}$. Vì $\det(\mathbf{e}, J\mathbf{e}) = 1$, $\det(\boldsymbol{\gamma}', \boldsymbol{\gamma}'') = 2r'^2 - r(r'' - r)$, và $\lVert \boldsymbol{\gamma}' \rVert^2 = r'^2 + r^2$. Dùng @eq:gpc-signed-formula.
2. Với $r = b + \cos t$: $r^2 + r'^2 = b^2 + 1 + 2b\cos t = D$ và $r^2 + 2r'^2 - rr'' = b^2 + 2 + 3b\cos t = N$. Khi đó $d\kappa_s/dt = -\sin t\,\big(3bD^{-3/2} - 3bN D^{-5/2}\big) = 3b\sin t\,(N - D)D^{-5/2}$, và $N - D = 1 + b\cos t$.
3. Với $b > 2$, đường cong là một đường oval theo @chk:gpc-four-vertex. Các đỉnh của nó nằm tại $\sin t = 0$, tức các điểm $t = 0$ và $t = \pi$, và tại $\cos t = -1/b$, thêm hai điểm nữa. Tại mỗi điểm trong bốn điểm này, $d\kappa_s/dt$ đổi dấu. Với $1 < b < 2$, đường limaçon vẫn đơn, vì $r > 0$, nhưng $\kappa_s < 0$ gần $t = \pi$, nên nó không lồi. Nó vẫn có bốn đỉnh như trên, đúng như định lý của Kneser dự đoán.
:::

::: solution exr:gpc-rotation-compute
Với $2000$ điểm, chương trình trả về $1$, $1$ và $3$, và @exr:gpc-epicycle-proof với $k = 3$ dự đoán chỉ số $1$ khi $a < \frac13$ và $3$ khi $a > \frac13$. Với $100$ điểm và $a$ tăng theo bước $0.001$, chương trình chỉ sai với $a = 0.334$ và $a = 0.335$, khi nó trả về $1$ thay vì $3$. Với $a$ lớn hơn $\frac13$ một chút, đường cong có ba vòng nhỏ, gần các điểm mà $\boldsymbol{\gamma}'$ gần bằng $\mathbf{0}$. Các vòng này nhỏ hơn khoảng cách giữa hai điểm mẫu, nên đa giác không có vòng nào, và chỉ số thật của nó là $1$.
:::

::: solution exr:gpc-lean
Các tích phân là `integral_cos` và `integral_sin` của Mathlib, tiếp theo là các giá trị của $\sin$ và $\cos$ tại $0$ và $2\pi$:

```lean
open Real in
example : (∫ s in (0:ℝ)..2 * π, cos s) = 0 ∧ (∫ s in (0:ℝ)..2 * π, sin s) = 0 ∧
    (∫ s in (0:ℝ)..2 * π, (1:ℝ)) = 2 * π := by
  refine ⟨?_, ?_, ?_⟩
  · rw [integral_cos]; simp
  · rw [integral_sin]; simp
  · simp
```

Hai tích phân đầu là $\boldsymbol{\beta}(2\pi) - \boldsymbol{\beta}(0)$ trong @eq:gpc-rebuild với $\kappa = 1$ và $\theta_0 = 0$, nên đường cong khép lại. Tích phân thứ ba là độ cong toàn phần $\int_0^{2\pi} \kappa\,ds$, bằng $2\pi$, nên chỉ số bằng $1$.
:::

::: solution exr:gpc-hopf-paper
Trong Nr. 1, Hopf nâng một ánh xạ liên tục từ một tập hình sao đối với một điểm vào đường tròn. Ông nâng dọc theo mỗi tia xuất phát từ tâm và chứng minh tính liên tục từ tính liên tục đều, như trong chứng minh của ta cho @thm:gpc-lifting, vốn dùng các đoạn thẳng từ $\mathbf{p}_0$. Trong Nr. 2, ông lấy tam giác các cặp tham số, xuất phát tại một điểm của đường cong có tung độ nhỏ nhất và cho hướng của dây cung chạy dọc theo hai cạnh còn lại. Khi đó hướng dây cung quay một góc $\pi$ qua nửa trên của đường tròn và một góc $\pi$ qua nửa dưới, cho $\pm 2\pi$. Ông ghi công định lý cho Riemann, trong *Theorie der Abelschen Funktionen* năm 1857, và nêu tên G. N. Watson, năm 1916, cho phát biểu tường minh đầu tiên với các giả thiết thích hợp kèm chứng minh. Nr. 4 xử lý các góc và điểm lùi, như trong @thm:gpc-hopf-piecewise.
:::

::: solution exr:gpc-whitney-paper
Định lý 1: hai đường cong đóng chính quy có thể biến dạng thành nhau qua các đường cong đóng chính quy khi và chỉ khi chúng có cùng số quay. Whitney nói rằng W. C. Graustein gợi ý định lý và chứng minh của nó. Định lý 2 dành cho một đường cong chuẩn tắc, tức đường cong có hữu hạn điểm cắt, mỗi điểm là một điểm cắt đơn, xuất phát tại một điểm ở phía ngoài. Góc quay của nó là $2\pi(\mu + N^+ - N^-)$. Ở đây $\mu = \pm 1$ phụ thuộc vào hướng của đường cong tại điểm xuất phát, và $N^+$ và $N^-$ đếm các điểm cắt thuộc mỗi loại trong hai loại. Loại của một điểm cắt phụ thuộc vào thứ tự đi qua hai nhánh. Một đường cong đóng đơn không có điểm cắt, nên chỉ số của nó là $\mu = \pm 1$, chính là @thm:gpc-hopf. Đường hình số tám có một điểm cắt, và chỉ số $0$ của nó là $\mu \mp 1$. Đường limaçon có một điểm cắt, và chỉ số $2$ của nó là $1 + 1$.
:::

::: solution exr:gpc-hurwitz-paper
Nr. 2 dành cho các đường cong lồi. Hurwitz viết $L^2/4\pi - F$ thành một tổng các số hạng không âm theo các hệ số Fourier, cho bất đẳng thức, với dấu bằng chỉ khi mọi số hạng này triệt tiêu, tức là cho đường tròn. Nr. 6 bỏ giả thiết lồi. Với một đường cong đóng cầu trường được bất kỳ có tham số tỉ lệ với độ dài cung, ông khai triển $x$ và $y$ với các hệ số $a_k, b_k$ và $a'_k, b'_k$, và được $L^2 = 2\pi^2\sum k^2(a_k^2 + a_k'^2 + b_k^2 + b_k'^2)$ và $F = \pi\sum k(a_k b'_k - a'_k b_k)$. Vì $2\lvert a_k b'_k - a'_k b_k \rvert \le a_k^2 + a_k'^2 + b_k^2 + b_k'^2$ và $k \le k^2$, điều này cho $L^2 \ge 4\pi F$, như trong @exr:gpc-wirtinger. Dấu bằng buộc mọi hệ số với $k \ge 2$ triệt tiêu, chỉ còn lại một đường tròn. Nr. 1 cho định lý Parseval cho các hàm khả tích bị chặn mà chứng minh này cần.
:::

::: solution exr:gpc-four-vertex-survey
Cho $C$ là đường tròn nhỏ nhất chứa đường cong, có bán kính $R$. Nếu mọi điểm tiếp xúc nằm trong một nửa mở của $C$ thì một dịch chuyển nhỏ của $C$ ra xa chúng sẽ giải phóng đường cong, và khi đó một đường tròn nhỏ hơn sẽ chứa nó. Vậy tập tiếp xúc có ít nhất hai mảnh, hoặc nó là một cung của $C$. Tại một điểm tiếp xúc, đường cong chạm $C$ từ bên trong, nên độ cong của nó tại đó ít nhất là $1/R$. Giữa hai mảnh tiếp xúc kề nhau, đường cong chạy bên trong $C$, và độ cong của nó nhỏ hơn $1/R$ tại một điểm nào đó. Vậy $\kappa_s$ có một cực đại địa phương gần mỗi mảnh và một cực tiểu địa phương giữa hai mảnh kề nhau, và $n$ mảnh cho $2n$ đỉnh. Một lập luận bổ sung xử lý trường hợp một cung. Cả hai chứng minh đều so sánh đường cong với một hình đơn giản. Chứng minh của ta dùng một đường thẳng qua hai điểm mà $\kappa_s'$ đổi dấu và các tích phân của @lem:gpc-moment. Osserman dùng một đường tròn và việc so sánh độ cong tại các điểm tiếp xúc.
:::
