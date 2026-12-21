---
title: "Miền bẫy"
source: content/N4-ordinary-differential-equations/12-poincare-bendixson/05-pbt-trapping.md
source_hash: "434ff5a3"
translator: agent
reviewed_by: ""
---

Để dùng @thm:pbt-poincare-bendixson ta cần một nghiệm ở lại trong một tập compact và một lý do khiến tập giới hạn của nó không chứa điểm cân bằng nào. Cả hai đều đến từ một miền mà dòng đi vào và không thể rời khỏi.

::: definition def:pbt-trapping (Miền bẫy)
Một **miền bẫy** của @eq:pbt-system là một tập compact $K \subseteq W$ bất biến dương: $\varphi_t(\boldsymbol{\xi})$ tồn tại và nằm trong $K$ với mọi $\boldsymbol{\xi} \in K$ và $t \ge 0$.
:::

::: lean def:pbt-trapping
:::

Chỉ cần kiểm tra trên biên.

::: lemma lem:pbt-boundary (Kiểm tra trên biên)
Cho $K \subseteq W$ compact, và giả sử mỗi điểm $\mathbf{q}$ của biên của $K$ có một $\delta > 0$ với $\varphi_t(\mathbf{q}) \in K$ khi $0 \le t < \delta$. Khi đó $K$ là một miền bẫy.
:::

::: proof
Cho $\boldsymbol{\xi} \in K$, và cho $t^*$ là cận trên đúng của các thời điểm $s$ trong khoảng tồn tại sao cho $\varphi_t(\boldsymbol{\xi}) \in K$ với $0 \le t \le s$. Khi nghiệm còn ở trong tập compact $K$ thì nó không thể kết thúc, theo @thm:exu-blowup, nên nếu $t^* < \infty$ thì nghiệm tồn tại tại $t^*$, và $\mathbf{q} = \varphi_{t^*}(\boldsymbol{\xi}) \in K$ vì $K$ đóng. Nếu $\mathbf{q}$ là một điểm trong của $K$ thì do tính liên tục nghiệm ở lại trong $K$ thêm một chút. Nếu $\mathbf{q}$ nằm trên biên thì theo giả thiết nó ở lại trong $K$ với $t^* \le t < t^* + \delta$. Cả hai đều mâu thuẫn với cách chọn $t^*$, nên $t^* = \infty$.
:::

Giả thiết thỏa tại một điểm $\mathbf{q}$ trên một mảnh trơn của biên mà tại đó $\mathbf{f}(\mathbf{q})$ hướng ngặt vào trong $K$, và tại những điểm mà biên chính là một mảnh quỹ đạo. Tại các góc và tại những điểm mà $\mathbf{f}$ tiếp xúc với biên thì cần xem xét riêng.

## Một hình vành khăn

::: example ex:pbt-annulus (Một chu trình trong hình vành khăn)
Xét
$$ x' = x - y - x^3 , \qquad y' = x + y - y^3 . $$ {#eq:pbt-annulus}
Theo @eq:pbt-polar-rules,
$$ r r' = x^2 - x^4 + y^2 - y^4 = r^2 - r^4 c(\theta) , \qquad c(\theta) = \cos^4 \theta + \sin^4 \theta , $$
và $c(\theta) = 1 - \frac12 \sin^2 2\theta$ nằm trong $[\frac12, 1]$. Ngoài ra $r^2 \theta' = x y' - y x' = r^2 + x y (x^2 - y^2)$, nên
$$ \theta' = 1 + \tfrac14 r^2 \sin 4\theta \ge 1 - \tfrac14 r^2 . $$
Trên đường tròn $r = \frac12$ ta được $r' = \frac12 (1 - \frac14 c) > 0$, và trên đường tròn $r = \frac32$ ta được $r' = \frac32 (1 - \frac94 c) < 0$, vì $\frac94 c \ge \frac98$. Vậy trên cả hai đường tròn trường hướng ngặt vào trong hình vành khăn đóng $K = \{ \frac12 \le r \le \frac32 \}$, và $K$ là một miền bẫy theo @lem:pbt-boundary. Trong $K$ ta có $\theta' \ge 1 - \frac{9}{16} > 0$, nên $K$ không chứa điểm cân bằng nào. Với mọi $\boldsymbol{\xi} \in K$, tập giới hạn $\omega(\boldsymbol{\xi})$ nằm trong $K$, và @thm:pbt-poincare-bendixson chứng tỏ rằng nó là một quỹ đạo tuần hoàn.

Chỉ có một quỹ đạo như vậy. Tại điểm mà bán kính của một quỹ đạo tuần hoàn nhỏ nhất, $r' = 0$, nên $r^2 c(\theta) = 1$ và $r \ge 1$. Tại điểm mà nó lớn nhất, cũng có $r^2 c(\theta) = 1$, và $r \le \sqrt 2$. Vậy mọi quỹ đạo tuần hoàn trong $K$ nằm trong vành $D = \{ 0.9 < r < 1.5 \}$, ở đó divergence $2 - 3r^2$ âm. Theo @exr:phpl-dulac-annulus với hàm Dulac $B = 1$, vành $D$ chứa nhiều nhất một quỹ đạo đóng. Chu trình tính được có chu kỳ $6.8513$ và đạt tới $|x| = 1.1470$.
:::

## Các điểm cân bằng đẩy

Một miền bẫy có thể chứa điểm cân bằng, miễn là không tập giới hạn nào có thể chứa chúng.

::: theorem thm:pbt-trapping (Một chu trình trong một miền bẫy)
Cho $K$ là một miền bẫy chứa một điểm không phải điểm cân bằng, và cho mọi điểm cân bằng trong $K$ đều đẩy: cả hai trị riêng của ma trận Jacobi của nó đều có phần thực dương. Khi đó $K$ chứa một quỹ đạo tuần hoàn.
:::

::: proof
Cho $\boldsymbol{\xi} \in K$ là một điểm không phải điểm cân bằng. Nghiệm của nó ở lại trong $K$ với $t \ge 0$. Giả sử $\omega(\boldsymbol{\xi})$ chứa một điểm cân bằng $\mathbf{p}$, và cho $\delta$, $C$ và $\mu$ như trong @prop:lzn-repelling. Có các thời điểm $t_k \to \infty$ với $|\varphi_{t_k}(\boldsymbol{\xi}) - \mathbf{p}| < \delta$, và khi đó
$$ |\boldsymbol{\xi} - \mathbf{p}| = |\varphi_{-t_k}(\varphi_{t_k}(\boldsymbol{\xi})) - \mathbf{p}| \le C e^{-\mu t_k} \delta \to 0 . $$
Vậy $\boldsymbol{\xi} = \mathbf{p}$, mâu thuẫn. Do đó $\omega(\boldsymbol{\xi})$ không chứa điểm cân bằng nào, và nó là một quỹ đạo tuần hoàn trong $K$ theo @thm:pbt-poincare-bendixson.
:::

Trong mặt phẳng, cả hai trị riêng của một ma trận $2 \times 2$ có phần thực dương đúng khi vết và định thức của nó dương (@sec:lsys-planar). Định lý không nói gì về số quỹ đạo tuần hoàn; theo @thm:phpl-orbit-encloses mỗi quỹ đạo đó bao quanh một điểm cân bằng.

::: example ex:pbt-glycolysis (Dao động trong quá trình đường phân)
Mô hình của Sel'kov cho một bước của quá trình đường phân, sự phân giải đường trong tế bào, là
$$ x' = -x + a y + x^2 y , \qquad y' = b - a y - x^2 y , $$ {#eq:pbt-glycolysis}
trong đó $x$ và $y$ là nồng độ của hai chất hóa học, ADP và F6P, và $a, b > 0$. Hai đường đẳng khuynh không là $y = x / (a + x^2)$, nơi $x' = 0$, và $y = b / (a + x^2)$, nơi $y' = 0$. Cộng hai phương trình ta được $(x + y)' = b - x$, nên điểm cân bằng duy nhất là $\mathbf{p} = (b, b / (a + b^2))$. Ma trận Jacobi của nó là
$$ \begin{pmatrix} -1 + 2xy & a + x^2 \\ -2xy & -(a + x^2) \end{pmatrix} , $$
với định thức $a + b^2 > 0$ tại $\mathbf{p}$ và vết
$$ \tau = -\frac{b^4 + (2a - 1) b^2 + a + a^2}{a + b^2} . $$
Với $a = 0.08$ và $b = 0.6$, tử số là $0.1296 - 0.3024 + 0.0864 = -0.0864$, nên $\tau > 0$ và $\mathbf{p}$ đẩy.

Một miền bẫy là ngũ giác $K$ của @fig:pbt-glycolysis, giới hạn bởi năm đoạn thẳng.

- Trên cạnh $x = 0$, $0 \le y \le b/a$, ta có $x' = a y \ge 0$.
- Trên cạnh $y = 0$ ta có $y' = b > 0$.
- Trên cạnh $y = b/a$, $0 \le x \le b$, ta có $y' = -x^2 b / a \le 0$.
- Từ góc $(b, b/a)$ một cạnh có hệ số góc $-1$ chạy xuống tới đường đẳng khuynh không $y = x/(a + x^2)$. Trên cạnh đó $x \ge b$, nên $(x + y)' = b - x \le 0$.
- Từ đó một cạnh thẳng đứng chạy xuống tới trục $x$. Trên cạnh đó $y \le x / (a + x^2)$, nên $x' \le 0$.

Vậy tại mỗi điểm trường hướng vào trong $K$ hoặc dọc theo biên của nó. Những điểm mà trường tiếp xúc với biên cần sự xem xét riêng của @lem:pbt-boundary, và @exr:pbt-glycolysis-corners làm việc đó. Theo @thm:pbt-trapping, $K$ chứa một quỹ đạo tuần hoàn. Chu trình tính được có chu kỳ $9.6226$, với $x$ nằm giữa $0.245$ và $1.518$. Các nồng độ dao động, như chúng vẫn dao động trong tế bào nấm men.
:::

::: figure fig:pbt-glycolysis {fig=n4-pbt-glycolysis width=0.7}
Mô hình đường phân @eq:pbt-glycolysis với $a = 0.08$ và $b = 0.6$. Ngũ giác $K$ (màu xám) là một miền bẫy, các đường đẳng khuynh không là nét đứt, và điểm cân bằng $\mathbf{p}$ đẩy. Các nghiệm từ bên trong và bên ngoài dần tới chu trình (màu nhấn).
:::

## Chu trình van der Pol

Với hệ van der Pol không có đường tròn hay đa giác nào dùng làm miền bẫy được, vì dòng quay quanh gốc tọa độ và ma sát đổi dấu. Phương trình này là trường hợp $g(x) = \mu (x^2 - 1)$, $h(x) = x$ của **phương trình Liénard** $x'' + g(x) x' + h(x) = 0$, và phép đổi biến của Liénard cho một mặt phẳng tốt hơn. Đặt
$$ F(x) = \mu \Big( \frac{x^3}{3} - x \Big) , \qquad y = x' + F(x) . $$
Khi đó $y' = x'' + \mu (x^2 - 1) x' = -x$ với mỗi nghiệm của $x'' - \mu (1 - x^2) x' + x = 0$, nên
$$ x' = y - F(x) , \qquad y' = -x . $$ {#eq:pbt-lienard-plane}
Ánh xạ $(x, x') \mapsto (x, x' + F(x))$ là một vi phôi của mặt phẳng biến các quỹ đạo của @eq:pbt-van-der-pol thành các quỹ đạo của @eq:pbt-lienard-plane, nên các quỹ đạo tuần hoàn tương ứng với nhau. Hệ này đối xứng: vì $F$ lẻ nên $(x(t), y(t))$ là một nghiệm đúng khi $(-x(t), -y(t))$ là một nghiệm.

::: proposition prop:pbt-van-der-pol (Phương trình van der Pol có một chu trình)
Với mọi $\mu > 0$, hệ van der Pol @eq:pbt-van-der-pol có một quỹ đạo tuần hoàn.
:::

::: proof
Ta làm việc trong mặt phẳng của @eq:pbt-lienard-plane, với $E = \frac12 (x^2 + y^2)$, sao cho
$$ \frac{dE}{dt} = x (y - F(x)) - y x = -x F(x) , \qquad dE = F(x) \, dy . $$ {#eq:pbt-lienard-energy}
Dạng thứ hai đúng dọc theo các nghiệm trong $x > 0$, ở đó $y' = -x < 0$ và $y$ có thể dùng làm tham số.

*Nửa quỹ đạo.* Cho $\alpha > 0$. Nghiệm từ $(0, \alpha)$ đi sang phải, với $x' = \alpha > 0$. Khi còn ở trên đường cong $y = F(x)$ nó đi sang phải và xuống dưới. Vì ở đó $y \le \alpha$, $x$ vẫn nhỏ hơn nghiệm của $F(x) = \alpha$, và $y' = -x$ bị chặn xa $0$, nên nghiệm tới được đường cong. Nó cắt đường cong theo phương thẳng đứng rồi đi sang trái và xuống dưới ở bên dưới đường cong, cho tới khi tới trục $y$ tại một điểm $(0, -\beta)$ với $\beta > 0$. Gọi nửa quỹ đạo này là $\Gamma_\alpha^+$. Trên nó $x$ tăng tới giá trị lớn nhất rồi giảm, và $y$ giảm.

*Cân bằng năng lượng.* Dọc theo $\Gamma_\alpha^+$,
$$ \tfrac12 (\beta^2 - \alpha^2) = \Delta E . $$
Cho $b = 2\sqrt3$, với $F(b) = 6 \sqrt3 \mu$ và $b^2/2 = 6$, và cho $\alpha \ge 7 + 6\sqrt3 \mu$. Trên $[0, b]$ ta có $F \le F(b)$. Khi $y \ge \alpha - 6$ trên phần trên của $\Gamma_\alpha^+$ với $0 \le x \le b$, ta có $y - F(x) \ge 1$ và $|dy/dx| = x / (y - F(x)) \le x$, nên $y \ge \alpha - x^2/2 \ge \alpha - 6$. Vậy nửa quỹ đạo tới $x = b$ tại một điểm $(b, y_1)$ với $y_1 \ge \alpha - 6$, và nó quay lại $x = b$ tại một điểm $(b, y_2)$ với $y_2 < F(b)$. Tách $\Gamma_\alpha^+$ tại hai điểm này thành ba mảnh.

1. Trên mảnh thứ nhất, $dt = dx / (y - F)$ với $y - F \ge 1$, và $-x F(x) = \mu x^2 (1 - x^2/3)$ chỉ dương khi $0 < x < \sqrt 3$. Vậy
$$ \Delta E_1 \le \int_0^{\sqrt3} \mu x^2 \Big( 1 - \frac{x^2}{3} \Big) dx = \frac{2\sqrt3}{5} \mu . $$
2. Trên mảnh thứ hai $x \ge b$, nên $F(x) \ge F(b)$, và $y$ giảm từ $y_1$ xuống $y_2$. Theo @eq:pbt-lienard-energy,
$$ \Delta E_2 = -\int_{y_2}^{y_1} F \, dy \le -6\sqrt3 \mu \, (y_1 - y_2) \le -6\sqrt3 \mu \, (\alpha - 6 - 6\sqrt3 \mu) . $$
3. Trên mảnh thứ ba $0 \le x \le b$, và $-F(x) \le -F(1) = \frac23 \mu$, trong khi $y$ giảm từ $y_2 < 6\sqrt3\mu$ xuống $-\beta$. Vậy
$$ \Delta E_3 = \int_{-\beta}^{y_2} (-F) \, dy \le \tfrac23 \mu \, (6\sqrt3 \mu + \beta) . $$

Cộng lại, và viết $\frac23 \mu \beta = \frac23 \mu (\beta - \alpha) + \frac23 \mu \alpha$,
$$ (\beta - \alpha) \Big( \frac{\beta + \alpha}{2} - \frac{2\mu}{3} \Big) \le c - \Big( 6\sqrt3 - \frac23 \Big) \mu \alpha , $$ {#eq:pbt-lienard-balance}
trong đó $c = \frac{2\sqrt3}{5} \mu + 36\sqrt3 \mu + (108 + 4\sqrt3) \mu^2$ không phụ thuộc vào $\alpha$. Chọn $\alpha$ lớn đến mức vế phải âm và $\alpha > \frac23 \mu$. Nếu $\beta \ge \alpha$ thì vế trái sẽ không nhỏ hơn $0$. Vậy $\beta < \alpha$.

*Miền bẫy.* Do tính đối xứng, nghiệm từ $(0, -\alpha)$ chạy dọc theo ảnh đối xứng $\Gamma_\alpha^- = -\Gamma_\alpha^+$ tới $(0, \beta)$. Vì $y$ đơn điệu trên mỗi nửa quỹ đạo, $\Gamma_\alpha^+$ là đồ thị $x = X(y) > 0$, $-\beta < y < \alpha$, và $\Gamma_\alpha^-$ là đồ thị $x = -X(-y)$, $-\alpha < y < \beta$. Cho $X_+ = X$ trên $(-\beta, \alpha)$ và $X_+ = 0$ ở những nơi khác, và $X_-(y) = X_+(-y)$. Khi đó
$$ K = \{ (x, y) : -\alpha \le y \le \alpha , \ -X_-(y) \le x \le X_+(y) \} $$
là compact. Biên của nó gồm hai nửa quỹ đạo và hai đoạn $\{0\} \times [\beta, \alpha]$ và $\{0\} \times [-\alpha, -\beta]$, như @fig:pbt-trapping cho thấy. Một nghiệm trên một nửa quỹ đạo ở lại trên đó cho tới khi tới trục $y$. Trên đoạn phía trên trường là $(y, 0)$ với $y > 0$, và trên đoạn phía dưới nó là $(y, 0)$ với $y < 0$, và trong cả hai trường hợp nó hướng vào trong $K$. Theo @lem:pbt-boundary, $K$ là một miền bẫy.

*Điểm cân bằng.* Điểm cân bằng duy nhất của @eq:pbt-lienard-plane là $\mathbf{0}$, với ma trận Jacobi $\begin{pmatrix} \mu & 1 \\ -1 & 0 \end{pmatrix}$, có vết $\mu$ và định thức $1$ đều dương. Vậy nó đẩy, và @thm:pbt-trapping cho một quỹ đạo tuần hoàn trong $K$.
:::

::: figure fig:pbt-trapping {fig=n4-pbt-trapping width=0.7}
Miền bẫy $K$ (màu xám) trong chứng minh của @prop:pbt-van-der-pol với $\mu = 1$ trong mặt phẳng Liénard, với $\alpha = 4$. Nửa quỹ đạo từ $(0, 4)$ cắt đường bậc ba $y = F(x)$ (nét đứt) và tới trục $y$ tại $(0, -\beta)$ với $\beta < 4$; ảnh đối xứng của nó khép miền lại. Chu trình (màu nhấn) nằm bên trong. Các chặn thô của chứng minh ở đây cần $\alpha > 18.3$.
:::

Ánh xạ $\alpha \mapsto \beta$ cho một cách nhìn thứ hai về chứng minh. Với $\alpha$ nhỏ, nửa quỹ đạo ở lại trong dải $|x| < \sqrt 3$, ở đó $dE/dt = -x F(x) > 0$, nên $\beta > \alpha$. Với $\alpha$ lớn, chứng minh cho $\beta < \alpha$. Ánh xạ này liên tục, nên nó có một điểm bất động $\alpha^*$, và nửa quỹ đạo từ $(0, \alpha^*)$ cùng với ảnh đối xứng của nó là một quỹ đạo đóng. Chứng minh chỉ cho sự tồn tại. Tính duy nhất cần một nghiên cứu kỹ hơn về ánh xạ này, và @sec:pbt-poincare-map phát biểu kết quả.

::: check chk:pbt-trapping
1. Hình tròn đóng $r \le 2$ có phải là một miền bẫy của @eq:pbt-polar không? Nó có thỏa các giả thiết của @thm:pbt-trapping không?
2. Với hình vành khăn của @ex:pbt-annulus, vì sao @thm:pbt-poincare-bendixson áp dụng trực tiếp được, không cần @thm:pbt-trapping?
3. Trong mặt phẳng Liénard với $\mu = 1$, hãy tính $dE/dt$ tại điểm $(2, 0)$. Năng lượng có tăng không?
:::
