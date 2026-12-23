---
title: "Lập luận Herbst"
source: content/P8-high-dimensional-probability/05-entropy-method/06-lsi-herbst.md
source_hash: "ad46f58a"
translator: agent
reviewed_by: ""
---

Gọi $F(\lambda) = \mathbb{E} e^{\lambda Z}$ là hàm sinh mômen của $Z$. Với $\lambda \ne 0$, entropy của $e^{\lambda Z}$ chỉ chứa $F$ và đạo hàm của $F$:
$$ \operatorname{Ent}(e^{\lambda Z}) = \lambda F'(\lambda) - F(\lambda) \log F(\lambda) = \lambda^2 F(\lambda) \, \frac{d}{d\lambda} \Big( \frac{\log F(\lambda)}{\lambda} \Big) . $$ {#eq:lsi-herbst-identity}
Vậy một cận cho entropy là một bất đẳng thức vi phân cho $\log F$, và ta có thể lấy tích phân bất đẳng thức đó. Đây là **lập luận Herbst**.

::: lemma lem:lsi-herbst (Từ entropy đến hàm sinh mômen) {lean="none: dự định"}
Cho $v \ge 0$, giả sử $F(\lambda) = \mathbb{E} e^{\lambda Z}$ hữu hạn với mọi $\lambda \in \mathbb{R}$, và giả sử
$$ \operatorname{Ent}(e^{\lambda Z}) \le \frac{\lambda^2 v}{2} \, \mathbb{E} e^{\lambda Z} \qquad \text{với mọi } \lambda > 0 . $$ {#eq:lsi-herbst-hypothesis}
Khi đó $\mathbb{E} e^{\lambda(Z - \mathbb{E}Z)} \le e^{\lambda^2 v/2}$ với $\lambda \ge 0$. Nếu $v > 0$ thì $\mathbb{P}(Z - \mathbb{E}Z \ge t) \le e^{-t^2/(2v)}$ với $t \ge 0$.
:::

::: proof
Đối với phân phối có mật độ $e^{\lambda Z} / F(\lambda)$, hàm sinh mômen của $Z$ là $s \mapsto F(\lambda + s)/F(\lambda)$. Theo @thm:mgf-moments, các đạo hàm của nó tại $s = 0$ cho $F'(\lambda) = \mathbb{E}[Z e^{\lambda Z}]$ và $F''(\lambda) = \mathbb{E}[Z^2 e^{\lambda Z}]$. Vậy @eq:lsi-herbst-identity đúng. Đặt $K(\lambda) = \frac1\lambda \log F(\lambda)$. Giả thiết nói rằng $K'(\lambda) \le \frac v2$ với $\lambda > 0$. Khi $\lambda \to 0$, $K(\lambda)$ tiến tới đạo hàm của $\log F$ tại $0$, và đạo hàm này là $\mathbb{E}Z$. Do đó $K(\lambda) \le \mathbb{E}Z + \frac{v\lambda}{2}$, và đây là cận cho hàm sinh mômen. Theo @thm:chernoff-bound, xác suất không vượt quá $e^{\lambda^2v/2 - \lambda t}$. Lấy $\lambda = t/v$.
:::

@fig:lsi-herbst cho thấy $K(\lambda)$ với ba hàm trong không gian Gauss, trong đó $Z$ được thay bằng $Z - \mathbb{E}Z$.

::: figure fig:lsi-herbst {fig=p8-lsi-herbst width=0.8 panels=1}
Hàm $K(\lambda) = \frac1\lambda \log \mathbb{E} e^{\lambda(Z - \mathbb{E}Z)}$ với ba hàm $1$-Lipschitz $Z$ của một vectơ Gauss. Nét đứt: một tọa độ, cho đúng cận $\frac\lambda2$. Nét liền: giá trị tuyệt đối của một tọa độ. Nét chấm: tọa độ lớn nhất trong $10$ tọa độ.
:::

::: theorem thm:lsi-herbst (Sự tập trung Gauss với hằng số tốt nhất) {lean="none: dựa trên thm:lsi-gauss"}
Cho $f : \mathbb{R}^n \to \mathbb{R}$ là $L$-Lipschitz với $L > 0$. Khi đó $\mathbb{E} e^{\lambda(f(g) - \mathbb{E}f(g))} \le e^{\lambda^2L^2/2}$ với mọi $\lambda \in \mathbb{R}$, và với $t \ge 0$
$$ \mathbb{P}\big( f(g) - \mathbb{E} f(g) \ge t \big) \le e^{-t^2/(2L^2)} . $$ {#eq:lsi-herbst}
Cận này cũng đúng với $\mathbb{P}(f(g) - \mathbb{E}f(g) \le -t)$.
:::

::: proof
Trước hết giả sử thêm rằng $f$ khả vi liên tục, nên $\lvert \nabla f \rvert \le L$. Ta có $\lvert f(x) \rvert \le \lvert f(0) \rvert + L \lvert x_1 \rvert + \cdots + L \lvert x_n \rvert$, nên $\mathbb{E} e^{\lambda f(g)}$ hữu hạn với mọi $\lambda$, và $e^{\lambda f(g)/2}$ bình phương khả tích. Áp dụng @thm:lsi-gauss cho hàm $e^{\lambda f/2}$. Gradient của hàm này là $\frac\lambda2 e^{\lambda f/2} \nabla f$, nên
$$ \operatorname{Ent}\big( e^{\lambda f(g)} \big) \le 2 \cdot \frac{\lambda^2}{4} \, \mathbb{E}\big[ \lvert \nabla f(g) \rvert^2 e^{\lambda f(g)} \big] \le \frac{\lambda^2 L^2}{2} \, \mathbb{E} e^{\lambda f(g)} . $$
@lem:lsi-herbst với $v = L^2$ cho cả hai cận khi $\lambda \ge 0$. Hàm $-f$ cho trường hợp dấu ngược lại.

Với một hàm $f$ bất kỳ, lấy các hàm trơn $f_\delta$ của @lem:cms-smoothing. Các hàm này là $L$-Lipschitz, và $\lvert f_\delta - f \rvert \le \delta L \sqrt n$ ở mọi nơi. Vậy khi $\delta \to 0$, cận cho hàm sinh mômen của $f_\delta(g)$ cho ta cận với $f(g)$. Cận đuôi suy ra như trong @lem:lsi-herbst.
:::

Số mũ của @thm:cms-gauss là $\frac{2}{\pi^2} t^2/L^2$, và $\frac{2}{\pi^2} = 0.203$. Hằng số $\frac12$ là hằng số tốt nhất. Với $f(x) = x_1$, cận cho hàm sinh mômen là một đẳng thức. Nếu các đuôi của một biến chuẩn tắc $g_1$ không vượt quá $e^{-at^2}$ với một $a > \frac12$ nào đó thì $\mathbb{E} e^{g_1^2/2}$ sẽ hữu hạn, nhưng thật ra nó vô hạn.

## Hiệu bị chặn

Phương pháp ta vừa dùng có ba phần: một bất đẳng thức cho entropy theo một tọa độ, @thm:lsi-tensorization, và lập luận Herbst. Nó được gọi là **phương pháp entropy**. Nó cũng dùng được cho các biến mà ta không thể lấy đạo hàm theo chúng.

::: theorem thm:lsi-bounded-differences (Bất đẳng thức hiệu bị chặn) {lean="none: dựa trên thm:lsi-tensorization"}
Cho $f$ là một hàm đo được. Giả sử $\lvert f(x) - f(y) \rvert \le c_i$ với mọi $x$, $y$ chỉ khác nhau ở tọa độ thứ $i$, trong đó $\sum c_i^2 > 0$. Khi đó với $t \ge 0$
$$ \mathbb{P}\big( f(X) - \mathbb{E} f(X) \ge t \big) \le \exp\Big( - \frac{2t^2}{\sum_{i=1}^n c_i^2} \Big) . $$ {#eq:lsi-bounded-differences}
:::

::: proof
Cho $U$ là một biến ngẫu nhiên nhận giá trị trong một khoảng có độ dài $\ell$, và đặt $\psi(\lambda) = \log \mathbb{E} e^{\lambda U}$. Theo @eq:lsi-herbst-identity
$$ \frac{\operatorname{Ent}(e^{\lambda U})}{\mathbb{E} e^{\lambda U}} = \lambda \psi'(\lambda) - \psi(\lambda) = \int_0^\lambda s \, \psi''(s) \, ds . $$
Theo các công thức cho $F'$ và $F''$ trong chứng minh của @lem:lsi-herbst, $\psi''(s)$ là phương sai của $U$ đối với phân phối có mật độ $e^{sU} / \mathbb{E}e^{sU}$. Phương sai này không vượt quá $\ell^2/4$, vì khoảng cách từ $U$ đến trung điểm của khoảng không vượt quá $\ell/2$. Vậy thương trên không vượt quá $\lambda^2 \ell^2 / 8$ với $\lambda > 0$.

Hàm $f$ bị chặn, vì $\lvert f(x) - f(y) \rvert \le \sum c_i$. Đặt $Z = f(X)$. Khi các $X_j$ với $j \ne i$ cố định, các giá trị của $Z$ nằm trong một khoảng có độ dài $c_i$. Vậy $\operatorname{Ent}^{(i)}(e^{\lambda Z}) \le \frac18 \lambda^2 c_i^2 \, \mathbb{E}^{(i)} e^{\lambda Z}$. Lấy kỳ vọng và lấy tổng theo $i$. Theo @thm:lsi-tensorization, giả thiết của @lem:lsi-herbst đúng với $v = \frac14 \sum c_i^2$.
:::

@prop:mart-azuma cho điều này với $\frac{t^2}{2 \sum c_i^2}$ trong số mũ, nhỏ hơn bốn lần. Với tổng của $n$ dấu ngẫu nhiên, $c_i = 2$ và số mũ là $\frac{t^2}{2n}$. Với $t = s \sqrt n$, số mũ này là $\frac{s^2}{2}$, tức là số mũ của phân phối chuẩn. Theo định lý giới hạn trung tâm, không có hằng số nào lớn hơn dùng được cho mọi $n$.

::: check chk:lsi-herbst
1. Với biến lớn nhất trong $n$ biến chuẩn tắc, @thm:lsi-herbst cho cận nào? Với những $t$ nào thì cận cho một đuôi nhỏ hơn $0.01$?
2. Vì sao trong @lem:lsi-herbst, chỉ biết @eq:lsi-herbst-hypothesis mà không biết $F$ hữu hạn thì chưa đủ?
:::
