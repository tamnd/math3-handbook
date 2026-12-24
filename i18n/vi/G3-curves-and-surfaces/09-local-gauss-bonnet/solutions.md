---
title: Lời giải
source: content/G3-curves-and-surfaces/09-local-gauss-bonnet/solutions.md
source_hash: "f68c3459"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lgb-angles
1. $\mathbf{x}_r = (\cos\theta, \sin\theta, 0)$ và $\mathbf{x}_\theta = (-r\sin\theta, r\cos\theta, 0)$, nên $E = 1$, $F = 0$, $G = r^2$, và pháp tuyến bản đồ là $(0, 0, 1)$. Khi đó $\mathbf{e}_1 = (\cos\theta, \sin\theta, 0)$ và $\mathbf{e}_2 = (-\sin\theta, \cos\theta, 0)$. Với $F = 0$, @eq:lgb-ab cho $a = -E_\theta/(2r) = 0$ và $b = G_r/(2r) = 1$.
2. Chạy đường tròn theo $r = r_0$, $\theta = s/r_0$. Tiếp tuyến của nó là $\mathbf{e}_2$, nên $\varphi = \pi/2$ là hằng, và @eq:lgb-kappa-g cho $\kappa_g = 0 + 0 + b\,\frac{d\theta}{ds} = 1/r_0$.
3. $(-\mathbf{w})' \cdot (\mathbf{N} \times (-\mathbf{w})) = \mathbf{w}' \cdot (\mathbf{N} \times \mathbf{w})$, vì hai dấu triệt tiêu nhau.
:::

::: answer chk:lgb-simple-regions
1. Tại mỗi góc tiếp tuyến rẽ phải một góc vuông, nên mỗi góc ngoài bằng $-\pi/2$. Các cạnh thẳng, nên vế trái của @eq:lgb-turning là $4 \cdot (-\pi/2) = -2\pi$. Một đường cong chạy theo chiều kim đồng hồ có chỉ số quay $-1$.
2. Xích đạo bao bán cầu bắc và bán cầu nam. Mỗi bán cầu chứa một cực, và bản đồ bỏ sót cả hai cực. Vậy không bán cầu nào là ảnh của một miền trong miền xác định của bản đồ.
3. Với các góc trong $\iota_i$, ta có $\theta_i = \pi - \iota_i$, nên các góc ngoài là $\frac{\pi}{2}$, $\frac{\pi}{2}$ và $\frac{2\pi}{3}$. Tổng của chúng là $\frac{5\pi}{3}$, và các cạnh phải bù phần $\frac{\pi}{3}$ còn lại bằng độ cong trắc địa của chúng và độ cong của miền.
:::

::: answer chk:lgb-theorem
1. Với $K = 1$, @eq:lgb-gauss-bonnet cho $\pi + A = 2\pi$, nên $A = \pi$.
2. $\oint \kappa_g\,ds = \frac1r \cdot 2\pi r = 2\pi$, mặt phẳng có $K = 0$, và không có đỉnh nào. Tổng bằng $2\pi$.
3. $\oint \kappa_g\,ds = 2\pi - \iint_R K\,dA$, và $\iint_R K\,dA \le 0$.
:::

::: answer chk:lgb-triangles
1. Số dư là $\frac{\pi}{2} + \frac{\pi}{3} + \frac{\pi}{3} - \pi = \frac{\pi}{6}$, và đây là diện tích.
2. Không. Hai góc vuông cho tổng lớn hơn $\pi$, vì góc thứ ba dương. Nhưng @thm:lgb-angle-sum cho tổng bằng $\pi + \iint K\,dA < \pi$.
3. Theo @thm:lgb-angle-sum với $n = 4$, $2\pi = 2\pi + \iint K\,dA$, nên độ cong toàn phần bằng $0$.
:::

::: answer chk:lgb-holonomy
1. Chỏm cầu $z \ge \frac12$ nằm ở phía bắc vĩ tuyến $v_0 = \pi/6$, và diện tích của nó là $2\pi(1 - \frac12) = \pi$. Vậy góc holonomy là $\pi$: vectơ trở về bị đảo ngược.
2. Mặt trụ có $K = 0$, và một trường song song dọc theo đường tròn giữ một góc không đổi với đường tròn, vốn là một đường trắc địa. Vậy vectơ không quay. @thm:lgb-holonomy không áp dụng được, vì đường tròn không bao một miền đơn; dù vậy ở đây kết quả vẫn là $0$.
3. $23.93/\lvert\sin v_0\rvert = 47.86$ cho $\lvert\sin v_0\rvert = \frac12$, tức là tại các vĩ độ $30^\circ$ bắc và nam.
:::

::: answer chk:lgb-consequences
1. Không. Theo @thm:lgb-angle-sum tổng là $\pi + \iint K\,dA$, và tích phân âm, vì $K < 0$ trên tam giác, vốn có diện tích dương.
2. Đường tròn eo đi vòng quanh hyperboloid, và nó không phải là biên của một miền đơn. Hyperboloid không phải là một đĩa bên trong đường tròn.
3. Theo @prop:lgb-small-loop, $K(\mathbf{p}) \approx -0.003/0.01 = -0.3$.
:::

## Bài tập

::: solution exr:lgb-three-right-angles
1. Lấy các đỉnh $(0, 0, 1)$, $(1, 0, 0)$ và $(0, 1, 0)$. Các cạnh nằm trong các mặt phẳng tọa độ, vốn cắt nhau theo góc vuông, nên cả ba góc đều bằng $\pi/2$. Số dư là $\pi/2$, và tam giác là một phần tám mặt cầu, có diện tích $4\pi/8 = \pi/2$.
2. Theo @thm:lgb-girard diện tích là $r^2(\frac{3\pi}{2} - \pi) = \pi r^2/2$, và mặt cầu có diện tích $4\pi r^2$.
3. Không. Theo @thm:lgb-angle-sum tổng các góc là $\pi + \iint K\,dA \le \pi$, nhưng ba góc vuông cộng lại bằng $\frac{3\pi}{2}$.
:::

::: solution exr:lgb-disc
1. Các cạnh có $\kappa_g = 0$, mỗi góc có góc ngoài $\pi/2$, và $K = 0$. Tổng là $4 \cdot \frac{\pi}{2} = 2\pi$.
2. Chạy đường kính từ $(-r, 0)$ đến $(r, 0)$ rồi chạy nửa đường tròn quay về. Đường kính có $\kappa_g = 0$. Nửa đường tròn có $\kappa_g = 1/r$ và độ dài $\pi r$, cho $\pi$. Tại $(r, 0)$ tiếp tuyến quay từ $(1, 0)$ sang $(0, 1)$, và tại $(-r, 0)$ từ $(0, -1)$ sang $(1, 0)$, nên cả hai góc ngoài đều bằng $\pi/2$. Tổng là $\pi + \pi = 2\pi$.
:::

::: solution exr:lgb-cap-holonomy
1. Chỏm cầu có diện tích $2\pi r^2(1 - \cos(\rho/r))$ và $K = 1/r^2$, nên góc holonomy là $2\pi(1 - \cos(\rho/r))$, theo modulo $2\pi$.
2. Thương bằng $1/r^2$ với mọi $\rho$. Đây là $K$ tại mọi điểm, như @prop:lgb-small-loop nói trong giới hạn.
3. Vì $0 < 1 - \cos(\rho/r) < 2$, góc là một bội của $2\pi$ chỉ khi $\cos(\rho/r) = 0$, tức là với $\rho = \pi r/2$: chỏm cầu là một bán cầu, và biên của nó là một đường tròn lớn.
:::

::: solution exr:lgb-spherical-area
1. Mỗi tam giác có diện tích $4\pi/4 = \pi$, nên tổng các góc của nó là $2\pi$. Các phép đối xứng của tứ diện hoán vị các đỉnh của một tam giác theo mọi cách, nên ba góc của nó bằng nhau, và mỗi góc bằng $2\pi/3$.
2. Cho $A = (1, 1, 1)/\sqrt3$, $B = (1, -1, -1)/\sqrt3$, $C = (-1, 1, -1)/\sqrt3$. Khi đó $A \cdot B = A \cdot C = B \cdot C = -\frac13$. Các tiếp tuyến tại $A$ là $\mathbf{t}_B = B + \frac13 A$ và $\mathbf{t}_C = C + \frac13 A$, với $\mathbf{t}_B \cdot \mathbf{t}_C = -\frac13 - \frac29 + \frac19 = -\frac49$ và $\lVert \mathbf{t}_B \rVert^2 = \lVert \mathbf{t}_C \rVert^2 = 1 - \frac29 + \frac19 = \frac89$. Vậy côsin của góc là $-\frac12$, và góc bằng $2\pi/3$.
3. Mỗi tứ giác có diện tích $4\pi/6 = 2\pi/3$. Theo @thm:lgb-angle-sum với $n = 4$, tổng các góc là $2\pi + 2\pi/3$, và theo tính đối xứng mỗi góc bằng $2\pi/3$. Ba mặt của hình lập phương gặp nhau tại mỗi đỉnh, và $3 \cdot 2\pi/3 = 2\pi$, như nó phải thế.
:::

::: solution exr:lgb-pseudosphere-triangle
1. Một tâm $(c, 0)$ cách đều $A$ và $C$ thỏa mãn $c^2 + 2.25 = (1.5 - c)^2 + 6.25$, nên $c = 25/12$ và $R_1^2 = 949/144$, $R_1 \approx 2.5672$. Với $B$ và $C$, $c^2 + 16 = (1.5 - c)^2 + 6.25$ cho $c = -5/2$ và $R_2^2 = 89/4$, $R_2 \approx 4.7170$.
2. Tiếp tuyến của một nửa đường tròn vuông góc với bán kính của nó. Tại $A$ bán kính là $(-\frac{25}{12}, \frac32)$, nên tiếp tuyến của $AC$ chỉ dọc theo $(\frac32, \frac{25}{12})$, và góc của nó với hướng lên trên của $AB$ có tang bằng $\frac{3/2}{25/12} = \frac{18}{25}$: $35.75^\circ$. Tại $B$ bán kính là $(\frac52, 4)$ và tiếp tuyến của $BC$ chỉ dọc theo $(4, -\frac52)$; với hướng xuống dưới, tang của góc là $\frac85$: $57.99^\circ$. Tại $C$ góc giữa các đường tròn là góc giữa các bán kính $(-\frac{7}{12}, \frac52)$ và $(4, \frac52)$, với côsin $94/\sqrt{84461} \approx 0.3234$: $71.13^\circ$. Tổng là $164.88^\circ$.
3. Với $v_1(u) = \sqrt{R_1^2 - (u - \frac{25}{12})^2}$ ở dưới và $v_2(u) = \sqrt{R_2^2 - (u + \frac52)^2}$ ở trên, tích phân trong là $1/v_1 - 1/v_2$, và
$$ A = \arcsin\frac{25}{\sqrt{949}} - \arcsin\frac{7}{\sqrt{949}} - \arcsin\frac{8}{\sqrt{89}} + \arcsin\frac{5}{\sqrt{89}} \approx 0.26394 . $$
Khi đó $\pi - A \approx 2.87765$, tức là $164.88^\circ$.
:::

::: solution exr:lgb-latitude-region
1. Pháp tuyến là $\mathbf{x}$, tiếp tuyến là $\mathbf{e}_1$ (hướng đông), và $\mathbf{N} \times \mathbf{e}_1 = \mathbf{e}_2$ chỉ về hướng bắc, vào trong chỏm cầu. Vậy chỏm cầu nằm bên trái. Biên có $\kappa_g = \tan v_0$ và độ dài $2\pi\cos v_0$, nên $\oint \kappa_g\,ds = 2\pi\sin v_0$. Chỏm cầu có $K = 1$ và diện tích $2\pi(1 - \sin v_0)$. Tổng bằng $2\pi$.
2. Đường cong đảo chiều $\boldsymbol{\beta}(s) = \boldsymbol{\alpha}(-s)$ có $\boldsymbol{\beta}' = -\boldsymbol{\alpha}'$ và $\boldsymbol{\beta}'' = \boldsymbol{\alpha}''$, nên độ cong trắc địa $\boldsymbol{\beta}'' \cdot (\mathbf{N} \times \boldsymbol{\beta}')$ của nó là $-\tan v_0$. Chỏm cầu nam nằm bên trái nó, có diện tích $2\pi(1 + \sin v_0)$. Tổng là $-2\pi\sin v_0 + 2\pi(1 + \sin v_0) = 2\pi$.
3. Bản đồ chiếu nổi từ cực nam (@prop:rsf-stereographic), trong đó chỏm cầu là một đĩa quanh gốc tọa độ. Với chỏm cầu nam, dùng bản đồ từ cực bắc.
:::

::: solution exr:lgb-paris
1. $\sin 48.85^\circ \approx 0.7530$. Trong một ngày thiên văn mặt phẳng quay một góc $360^\circ \cdot 0.7530 \approx 271.1^\circ$, theo chiều kim đồng hồ, tức là $11.33^\circ$ mỗi giờ. Một vòng trọn mất $23.93/0.7530 \approx 31.8$ giờ.
2. Chu kỳ là $2\pi\sqrt{67/9.81} \approx 16.42$ s. Trong một lần dao động mặt phẳng quay một góc $11.33^\circ \cdot 16.42/3600 \approx 0.052^\circ$, khoảng $3$ phút cung.
3. $360^\circ \lvert\sin v_0\rvert = 90^\circ$ cho $\lvert\sin v_0\rvert = \frac14$, nên $v_0 \approx \pm 14.48^\circ$.
:::

::: solution exr:lgb-angle-derivative
Gợi ý. Lấy đạo hàm: $\mathbf{w}' = \varphi'(-\sin\varphi\,\mathbf{v} + \cos\varphi\,\mathbf{u}) + \cos\varphi\,\mathbf{v}' + \sin\varphi\,\mathbf{u}'$. Vì $\mathbf{v}$ và $\mathbf{u}$ là các vectơ đơn vị, $\mathbf{v}' \cdot \mathbf{v} = \mathbf{u}' \cdot \mathbf{u} = 0$, và vì $\mathbf{u} \cdot \mathbf{v} = 0$, $\mathbf{u}' \cdot \mathbf{v} = -\mathbf{v}' \cdot \mathbf{u}$. Khi đó tích vô hướng với $\cos\varphi\,\mathbf{u} - \sin\varphi\,\mathbf{v}$ là $\varphi' + (\cos^2\varphi + \sin^2\varphi)\,\mathbf{v}' \cdot \mathbf{u}$, và $\mathbf{v}' \cdot \mathbf{u} = [D\mathbf{v}/dt]$ theo @eq:lgb-algebraic.
:::

::: solution exr:lgb-cylinder-geodesics
Gợi ý. Bản đồ là một phép đẳng cự địa phương từ mặt phẳng, nên ảnh của các đường thẳng $u = 0$ và $v = cu$ là các đường trắc địa. Tại $t = 2\pi$ đường xoắn ốc ở $\mathbf{x}(2\pi, 2\pi c) = \mathbf{x}(0, 2\pi c)$. Tại cả hai điểm góc giữa chúng là góc giữa $(0, 1)$ và $(1, c)$, tức là $\arctan(1/c)$. Một miền đơn được bao bởi hai cung sẽ có $K = 0$, $\kappa_g = 0$ và hai đỉnh, nên @thm:lgb-gauss-bonnet sẽ cho $\theta_1 + \theta_2 = 2\pi$. Nhưng mỗi góc ngoài nhỏ hơn $\pi$. Đường cong đóng tạo bởi hai cung đi một vòng quanh mặt trụ, và không phía nào của nó là một miền compact, nên không có miền đơn nào và @prop:lgb-no-digon không nói gì.
:::

::: solution exr:lgb-annulus
Gợi ý. 1. Theo @exr:lgb-latitude-region, $\oint \kappa_g\,ds$ bằng $2\pi\sin v_1$ trên đường tròn dưới và $-2\pi\sin v_2$ trên đường tròn trên. Đới có diện tích $2\pi(\sin v_2 - \sin v_1)$. Tổng bằng $0$. 2. Mỗi đường cắt được chạy một lần theo mỗi chiều, nên các tích phân của $\kappa_g$ dọc theo các đường cắt triệt tiêu nhau. Tại mỗi đầu trong bốn đầu của các đường cắt, các góc trong của $R_1$ và $R_2$ cộng lại bằng $\pi$, nên các góc ngoài của chúng cộng lại bằng $2\pi - \pi = \pi$. Cộng hai định lý lại cho $4\pi = \oint_{\partial Z} \kappa_g\,ds + \iint_Z K\,dA + 4\pi$. Chương 10 ghép điều này với định lý cho một đĩa thành một công thức với đặc trưng Euler.
:::

::: solution exr:lgb-holonomy-per-area
Gợi ý. 1. Ở đây $a = \sin v$ và $b = 0$, nên $\psi' = -u'\sin v$. Trên cạnh dưới $u$ chạy từ $u_0$ đến $u_1$ tại $v = v_0$, góp thêm $-(u_1 - u_0)\sin v_0$. Trên cạnh trên $u$ chạy ngược lại tại $v = v_1$, góp thêm $(u_1 - u_0)\sin v_1$. Các cạnh thẳng đứng có $u' = 0$. Hệ khung là như nhau tại điểm đầu và điểm cuối. 2. Diện tích là $(u_1 - u_0)\big(2(v_1 - v_0) + \sin v_1 - \sin v_0\big)$, và thương $(\sin v_1 - \sin v_0)/\big(2(v_1 - v_0) + \sin v_1 - \sin v_0\big)$ dần tới $\cos v_0/(2 + \cos v_0) = K$. 3. $v_0 = 1$, $v_1 = \pi - 1$: độ cong dương của phần ngoài triệt tiêu độ cong âm của phần trong.
:::

::: solution exr:lgb-gauss1827
Nguồn: các Mục 20 và 26 đến 29 của [@gauss1827]. 1. Theo @thm:gcv-area-ratio diện tích có dấu của ảnh của một miền nhỏ qua $\mathbf{N}$ xấp xỉ $K$ nhân diện tích của nó, và cộng lại trên một phép chia mịn cho $\iint K\,dA$. 2. Với $n = 3$, @thm:lgb-angle-sum nói rằng tổng các góc trừ $\pi$ bằng $\iint_T K\,dA$, chính là phát biểu của Gauss, vì các đường ngắn nhất là đường trắc địa. 3. Trên mặt cầu số dư là diện tích chia cho $r^2$, và một tam giác có các cạnh dài khoảng $\ell$ có diện tích cỡ $\ell^2$. Một tam giác đều có các cạnh dài $100$ km có diện tích $\frac{\sqrt3}{4}\,100^2 \approx 4330$ km$^2$, nên số dư là $4330/6371^2 \approx 1.067 \cdot 10^{-4}$, khoảng $22''$.
:::

::: solution exr:lgb-bonnet1848
Nguồn: [@bonnet1848]. 1. Một phần có hình học của một đĩa và biên trơn là một miền đơn không có đỉnh, và độ cong toàn phần là $\iint K\,dA$. 2. Tại một góc có góc ngoài $\theta$, thay góc bằng một cung nhỏ dọc theo đó tiếp tuyến quay một góc $\theta$. Cung góp thêm khoảng $\theta$ vào $\oint \kappa_g\,ds$, và thay đổi về diện tích dần tới $0$. Trong giới hạn công thức của Bonnet trở thành @eq:lgb-gauss-bonnet có các đỉnh, và với một tam giác trắc địa nó cho @thm:lgb-angle-sum. 3. Với đới của @exr:lgb-annulus tổng bằng $0$, không phải $2\pi$.
:::

::: solution exr:lgb-foucault1851
Nguồn: [@foucault1851]. 1. Với $v_0 = \pi/2$, $\sin v_0 = 1$: mặt phẳng quay so với mặt đất một góc $2\pi$ trong mỗi vòng quay của Trái Đất. 2. Theo @prop:lgb-foucault trường song song quay so với $\mathbf{e}_1$ một góc $2\pi\sin v_0$ trong mỗi vòng, và $2\pi$ là góc quay của Trái Đất. 3. Cho $\omega$ là vận tốc góc của Trái Đất dọc theo trục của nó. Tại vĩ độ $v_0$ phần thẳng đứng là $\omega\sin v_0$ và phần nằm ngang là $\omega\cos v_0$ dọc theo kinh tuyến. Phần nằm ngang làm nghiêng mặt đất quanh một trục nằm ngang và không làm nó quay quanh phương thẳng đứng; phần thẳng đứng làm mặt đất quay bên dưới mặt phẳng dao động với tốc độ $\omega\sin v_0$.
:::

::: solution exr:lgb-torus-holonomy-compute
1. Với mảnh $t \mapsto (2\pi t, v_0)$ các góc là $-3.012320$, $0.996067$, $0.569901$ và $-0.886683$, chính là $-2\pi\sin v_0$ rút gọn về $(-\pi, \pi]$. Như trong @exr:lgb-holonomy-per-area, tích phân $\psi' = -u'\sin v$ quanh biên của $[0, 2\pi] \times [v_0, \pi]$: các cạnh thẳng đứng đi qua cùng một kinh tuyến theo hai chiều ngược nhau, và cạnh $v = \pi$ góp thêm $0$. Kết quả $2\pi(\sin\pi - \sin v_0)$ là tích phân của $\cos v$ trên hình chữ nhật, độ cong toàn phần của dải giữa $v = v_0$ và $v = \pi$.
2. Cả ba đều bằng $0$: kinh tuyến có $u' = 0$, và $\sin v = 0$ trên hai xích đạo.
3. Các thương xấp xỉ $0.28799$, $0.29109$ và $0.29186$, với các sai số $-4.13 \cdot 10^{-3}$, $-1.03 \cdot 10^{-3}$ và $-2.6 \cdot 10^{-4}$ so với $K \approx 0.29212$. Mỗi lần chia đôi $\rho$ chia sai số cho $4$.
:::

::: solution exr:lgb-lean
Các góc trong của một tam giác cộng lại bằng $\pi$, và ba góc ngoài bằng $\pi$ trừ các góc này. Với $p_3 = C$ và sự kiện $B \ne A$, bổ đề `angle_add_angle_add_angle_eq_pi` của Mathlib cho $\angle A B C + \angle B C A + \angle C A B = \pi$. Đây là ba góc của mục tiêu, nên `linarith` hoàn tất.

```lean
open EuclideanGeometry in
example (A B C : EuclideanSpace ℝ (Fin 2)) (hAB : A ≠ B) (hBC : B ≠ C) (hCA : C ≠ A) :
    (Real.pi - ∠ C A B) + (Real.pi - ∠ A B C) + (Real.pi - ∠ B C A) = 2 * Real.pi := by
  have h := angle_add_angle_add_angle_eq_pi C hAB.symm
  linarith
```
:::
