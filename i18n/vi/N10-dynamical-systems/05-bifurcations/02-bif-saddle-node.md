---
title: Định lý yên-nút
source: content/N10-dynamical-systems/05-bifurcations/02-bif-saddle-node.md
source_hash: "00c8c392"
translator: agent
reviewed_by: ""
---

Rẽ nhánh yên-nút của N4 là cách điển hình để các điểm cân bằng xuất hiện và biến mất: hai điểm cân bằng tiến lại gần nhau, gặp nhau rồi biến mất. Với các ánh xạ, cùng sự kiện đó là một **rẽ nhánh gấp**: đồ thị của $f_\mu$ trở nên tiếp xúc với đường chéo, chạm vào nó, rồi rời khỏi nó (@fig:bif-fold-map). Mục này chứng minh phép thử cho các ánh xạ, tính các nhân tử của hai điểm bất động, và giải thích phép thử áp dụng thế nào trong số chiều cao hơn.

## Phép thử cho các ánh xạ

::: theorem thm:bif-saddle-node (Định lý yên-nút cho các ánh xạ)
Cho $f(x, \mu)$ là một họ $C^2$ các ánh xạ của một khoảng, với
$$ f(0, 0) = 0 , \qquad f_x(0, 0) = 1 , \qquad f_{xx}(0, 0) \ne 0 , \qquad f_\mu(0, 0) \ne 0 . $$ {#eq:bif-fold-test}
Khi đó có $\varepsilon, \delta > 0$ và một hàm $C^2$ $\rho$ trên $(-\delta, \delta)$ với
$$ \rho(0) = 0 , \qquad \rho'(0) = 0 , \qquad \rho''(0) = -\frac{f_{xx}(0, 0)}{f_\mu(0, 0)} , $$ {#eq:bif-fold-curve}
sao cho với $|x| < \delta$ và $|\mu| < \varepsilon$, điểm $x$ là một điểm bất động của $f_\mu$ khi và chỉ khi $\mu = \rho(x)$. Vậy ở một phía của $\mu = 0$, ánh xạ $f_\mu$ có hai điểm bất động gần $0$, và ở phía kia không có điểm nào. Nhân tử của điểm bất động $x$ là
$$ f_x(x, \rho(x)) = 1 + f_{xx}(0, 0) \, x + o(x) , $$ {#eq:bif-fold-multipliers}
nên với $x \ne 0$ nhỏ, một trong hai điểm bất động hút và điểm kia đẩy.
:::

::: proof
Các điểm bất động của $f_\mu$ là các không điểm của $G(x, \mu) = f(x, \mu) - x$. Ở đây $G(0, 0) = 0$, $G_x(0, 0) = 0$, $G_{xx}(0, 0) = f_{xx}(0, 0) \ne 0$ và $G_\mu(0, 0) = f_\mu(0, 0) \ne 0$. Đây là các điều kiện của @prop:foe-saddle-node cho phương trình $y' = f(r, y)$ với $f(r, y) = G(y, r)$, $r = \mu$ và $y = x$. Chứng minh của nó áp dụng @thm:bder-implicit-function để giải $G = 0$ theo $\mu = \rho(x)$, hàm này là $C^2$ vì $G$ cũng vậy, rồi lấy đạo hàm hai lần $G(x, \rho(x)) = 0$ để được @eq:bif-fold-curve. Vì $\rho''(0) \ne 0$, hàm $\rho$ có một cực trị chặt tại $0$. Nếu đó là một cực tiểu thì $\rho(x) = \mu$ có hai nghiệm gần $0$ với $\mu > 0$ nhỏ và không có nghiệm nào với $\mu < 0$; một cực đại cho điều ngược lại.

Với các nhân tử, $f_x$ là $C^1$, nên $f_x(x, \mu) = 1 + f_{xx}(0, 0)x + f_{x\mu}(0, 0)\mu + o(|x| + |\mu|)$. Trên đường cong $\mu = \rho(x) = O(x^2)$, điều này cho @eq:bif-fold-multipliers. Với $x \ne 0$ nhỏ, nhân tử nằm trong $(0, 1)$ ở một phía của $0$ và lớn hơn $1$ ở phía kia. Theo @thm:orb-attracting và @prop:orb-repelling, điểm bất động thứ nhất hút và điểm thứ hai đẩy.
:::

Phiên bản cho dòng chính là @prop:foe-saddle-node, với $f_x(0, 0) = 0$ thay cho $f_x(0, 0) = 1$: khi đó lại có $\rho''(0) = -f_{xx}/f_\mu$, và các trị riêng của hai điểm cân bằng là $f_{xx}(0, 0) \, x + o(x)$, trái dấu nhau. Trong mô hình $x' = \mu - x^2$ của @fig:bif-opening (a), đường cong chính xác là $\rho(x) = x^2$.

::: example ex:bif-exp-fold (Một rẽ nhánh gấp của $x \mapsto \mu e^x$)
Cho $f(x, \mu) = \mu e^x$ với $\mu > 0$. Một điểm bất động thỏa $\mu e^x = x$, tức là $\mu = x e^{-x}$. Vậy đường cong các điểm bất động là đồ thị của $\rho(x) = x e^{-x}$, trên toàn đường thẳng chứ không chỉ gần điểm gấp. Đạo hàm $(1 - x)e^{-x}$ của nó triệt tiêu tại $x = 1$, nơi $\mu = 1/e$. Tại $(1, 1/e)$ ta có $f = 1$, $f_x = \mu e^x = 1$, $f_{xx} = 1$ và $f_\mu = e^x = e$. Vậy @eq:bif-fold-test đúng, sau khi dời điểm tới $(1, 1/e)$, và @eq:bif-fold-curve dự đoán $\rho''(1) = -1/e$. Thật vậy, $\rho''(x) = (x - 2)e^{-x}$ cho $-1/e$ tại $x = 1$.

Với $0 < \mu < 1/e$ có hai điểm bất động $x_- < 1 < x_+$, và với $\mu > 1/e$ không có điểm nào. Tại một điểm bất động, nhân tử là $\mu e^x = x$, nên ở đây @eq:bif-fold-multipliers là chính xác: $x_-$ hút, vì $0 < x_- < 1$, và $x_+$ đẩy. Với $\mu = 0.3$, các điểm bất động là $x_- = 0.4894$ và $x_+ = 1.7813$. Với $\mu > 1/e$, đồ thị nằm trên đường chéo, và mọi quỹ đạo tăng tới $\infty$ (@fig:bif-fold-map).
:::

::: figure fig:bif-fold-map {fig=n10-bif-fold-map width=0.62}
Các đồ thị của $x \mapsto \mu e^x$ và đường chéo, với $\mu = 0.3$ (hai điểm bất động, điểm hút tô đặc và điểm đẩy để rỗng), $\mu = 1/e$ (tiếp xúc tại $x = 1$) và $\mu = 0.39$ (không có điểm bất động). Đồ thị mạng nhện của quỹ đạo của $0$ với $\mu = 0.39$ đi chậm qua khe hẹp gần $x = 1$, với $11$ bước trong $[0.5, 1.5]$.
:::

Với $\mu$ vượt qua điểm gấp một chút, một quỹ đạo vẫn đi chậm qua khe hẹp giữa đồ thị và đường chéo. Gần $(1, 1/e)$, đặt $x = 1 + u$ và $\mu = 1/e + \nu$. Khi đó $f(x) - x = e\nu + \frac12 u^2 + O(|\nu u| + |u|^3)$, nên mỗi bước dịch $u$ khoảng $e\nu + \frac12 u^2$. Dòng $u' = e\nu + \frac12 u^2$ đi hết toàn đường thẳng trong thời gian
$$ \int_{-\infty}^{\infty} \frac{du}{e\nu + \frac12 u^2} = \pi \sqrt{\frac{2}{e\nu}} , $$
đại lượng này tăng như $\nu^{-1/2}$ khi $\nu \to 0$. Với $\mu = 0.39$, quỹ đạo của $0$ mất $11$ bước trong $[0.5, 1.5]$, và dòng cần thời gian $11.1$ để đi qua $[-\frac12, \frac12]$. Cùng căn bậc hai đó trở lại trong chu kỳ của @prop:bif-snic-period.

## Số chiều cao hơn

Cho $f(x, \mu)$ là một họ ánh xạ của $\mathbb{R}^n$ với một điểm bất động $0$ của $f_0$, tại đó $D_x f_0(0)$ có một trị riêng đơn $1$ và không có trị riêng nào khác trên đường tròn đơn vị. Khi đó rẽ nhánh gấp xảy ra theo hướng của vectơ riêng, và các hướng khác chỉ hút hoặc đẩy. Để làm điều này chính xác, ta thêm tham số như một biến. Ánh xạ $F(x, \mu) = (f(x, \mu), \mu)$ của $\mathbb{R}^{n + 1}$ có điểm bất động $(0, 0)$, và đạo hàm của nó tại đó có trị riêng $1$ hai lần, một lần dọc theo vectơ riêng và một lần theo hướng của $\mu$. Theo định lý đa tạp tâm (@thm:stm-center-manifold, cùng nhận xét sau nó rằng định lý đúng cho các ánh xạ), có một mặt bất biến địa phương có số chiều $2$ đi qua $(0, 0)$, tiếp xúc với các hướng này. Trên mặt đó, $\mu$ không đổi dọc theo các quỹ đạo, nên nó là một họ đường cong, mỗi đường cong ứng với một $\mu$, và $F$ thu hẹp thành một họ một chiều $x_c \mapsto g(x_c, \mu)$ trên chúng. Mọi điểm bất động gần $0$ nằm trên đa tạp tâm, vì mọi quỹ đạo bị chặn gần $0$ đều nằm trên đó [@kuznetsov2004, Section 5.1]. Vậy @thm:bif-saddle-node áp dụng cho $g$ mô tả mọi điểm bất động của $f_\mu$ gần $0$. Các đạo hàm của $g$ suy ra từ các đạo hàm của $f$ bằng phương pháp chuỗi lũy thừa của @eq:stm-center-equation, áp dụng cho phương trình bất biến của ánh xạ.

::: example ex:bif-henon-fold (Rẽ nhánh gấp của ánh xạ Hénon)
Với ánh xạ Hénon $(x, y) \mapsto (1 - ax^2 + y, \, bx)$ với $0 < b < 1$, một điểm bất động có $y = bx$ và $ax^2 + (1 - b)x - 1 = 0$. Với $a \ne 0$, các nghiệm là thực khi $(1 - b)^2 + 4a \ge 0$, nên có hai điểm bất động với $a > a_0 = -(1 - b)^2/4$ và $a \ne 0$, và không có điểm nào với $a < a_0$. Tại $a = a_0$, nghiệm kép là $x_0 = 2/(1 - b)$, và ma trận Jacobi
$$ \begin{pmatrix} -2ax & 1 \\ b & 0 \end{pmatrix} $$
có đa thức đặc trưng $\lambda^2 + 2ax\lambda - b$. Tại $(x_0, a_0)$, nó là $\lambda^2 - (1 - b)\lambda - b = (\lambda - 1)(\lambda + b)$. Vậy các nhân tử là $1$ và $-b$, và rẽ nhánh gấp xảy ra dọc theo vectơ riêng của $1$, trong khi hướng của $-b$ co lại. Với $b = 0.3$, điểm gấp ở $a_0 = -0.1225$.
:::

::: check chk:bif-saddle-node
1. Chứng tỏ rằng $x \mapsto x + \mu - x^2$ thỏa @eq:bif-fold-test tại $(0, 0)$, và tìm chính xác $\rho$.
2. Với $x \mapsto \mu e^x$ và $\mu = 0.2$, điểm bất động nào hút, và nhân tử của nó bằng bao nhiêu?
3. Vì sao @thm:bif-saddle-node thất bại với $x \mapsto \mu x(1 - x)$ tại $(0, 1)$?
:::
