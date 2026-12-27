---
title: "Một cận cho mọi ước lượng"
source: content/P7-mathematical-statistics/03-unbiased-estimation/07-unbi-van-trees.md
source_hash: "19be62f1"
translator: agent
reviewed_by: ""
---

Một ước lượng có độ chệch có thể có sai số bình phương trung bình nhỏ hơn cận Cramér-Rao cho các ước lượng không chệch, thậm chí tại mọi điểm. Với $n$ giá trị mũ có trung bình $\beta$, ước lượng $\frac{n}{n + 1} \bar X$ có sai số $\frac{\beta^2}{n + 1}$, còn cận là $\frac{\beta^2}{n}$. Với trung bình của sai số theo một phân phối tiên nghiệm, có một cận cho mọi ước lượng.

## Bất đẳng thức van Trees

Trong mục này $\theta$ là số thực, nên $k = 1$. Cho $w$ là một mật độ tiên nghiệm trên một đoạn compact $[\alpha, \beta]$. Giả sử $w$ liên tục tuyệt đối trên $[\alpha, \beta]$ với
$$ w(\alpha) = w(\beta) = 0 , \qquad J(w) = \int_{\{w > 0\}} \frac{w'(\theta)^2}{w(\theta)} \, d\theta < \infty . $$ {#eq:unbi-prior-information}
Số $J(w)$ được gọi là thông tin trong tiên nghiệm.

::: theorem thm:unbi-van-trees (Bất đẳng thức van Trees) {lean="none: Mathlib không có thông tin Fisher"}
Cho $\Theta \subseteq \mathbb{R}$ là một khoảng mở, và cho mô hình thỏa mãn các điều kiện thông tin. Cho $w$ là một mật độ tiên nghiệm trên $[\alpha, \beta] \subset \Theta$ thỏa mãn @eq:unbi-prior-information, và cho $\psi \colon \Theta \to \mathbb{R}$ khả vi liên tục. Khi đó với mọi thống kê $T \colon \mathcal{X} \to \mathbb{R}$, ta có
$$ \int_\alpha^\beta E_\theta (T - \psi(\theta))^2 \, w(\theta) \, d\theta \ge \frac{\Big( \int_\alpha^\beta \psi' \, w \, d\theta \Big)^2}{\int_\alpha^\beta I \, w \, d\theta + J(w)} . $$ {#eq:unbi-van-trees}
:::

::: proof
Mẫu số hữu hạn, vì $I$ liên tục trên $[\alpha, \beta]$. Nó dương, vì $J(w) > 0$: nếu $J(w) = 0$, thì $w' = 0$ hầu khắp nơi, cả trên $\{w = 0\}$, nơi $w$ đạt giá trị nhỏ nhất. Khi đó $w$ sẽ là hằng. Cho vế trái hữu hạn, vì nếu không thì chẳng có gì phải chứng minh.

*Lấy tích phân theo $\theta$.* Cố định $x \in \mathcal{X}_0$. Hàm $\theta \mapsto p_\theta(x) w(\theta)$ liên tục tuyệt đối trên $[\alpha, \beta]$ và bằng $0$ tại cả hai đầu mút. Điều này vẫn đúng sau khi nhân với $T(x) - \psi(\theta)$. Vậy tích phân của đạo hàm của tích bằng $0$ (@thm:ldiff-ftc):
$$ \int_\alpha^\beta ( T(x) - \psi(\theta) ) \, \frac{\partial}{\partial\theta} ( p_\theta(x) w(\theta) ) \, d\theta = \int_\alpha^\beta \psi'(\theta) \, p_\theta(x) \, w(\theta) \, d\theta . $$ {#eq:unbi-parts}

*Viết lại đạo hàm.* Tại một điểm có $w(\theta) = 0$, hàm $w \ge 0$ đạt giá trị nhỏ nhất. Vậy tại đó $w'(\theta) = 0$ nếu đạo hàm tồn tại. Do đó với hầu mọi $\theta$
$$ \frac{\partial}{\partial\theta} ( p_\theta(x) w(\theta) ) = D_\theta(x) \, p_\theta(x) \, w(\theta) , \qquad D_\theta(x) = s_\theta(x) + \frac{w'(\theta)}{w(\theta)} , $$
trong đó thương cuối cùng là $0$ nếu $w(\theta) = 0$.

*Lấy tích phân theo $x$.* Gọi $Q$ là phân phối đồng thời của $\theta$ và $X$, với mật độ $p_\theta(x) w(\theta)$. Vế trái của @eq:unbi-van-trees là trung bình của $(T - \psi)^2$ dưới $Q$. Vì $E_\theta s_\theta = 0$,
$$ \int D^2 \, dQ = \int_\alpha^\beta \Big( I(\theta) + \frac{w'(\theta)^2}{w(\theta)^2} \Big) w(\theta) \, d\theta = \int_\alpha^\beta I \, w \, d\theta + J(w) . $$ {#eq:unbi-total-information}
Vậy $T - \psi$ và $D$ có bình phương khả tích dưới $Q$, và tích của chúng khả tích. Hàm $\psi'$ bị chặn trên $[\alpha, \beta]$. Vậy ta có thể lấy tích phân của @eq:unbi-parts theo $x$ và đổi thứ tự (@thm:fub-fubini). Kết quả là $\int (T - \psi) D \, dQ = \int_\alpha^\beta \psi' \, w \, d\theta$. Bình phương của số này không quá $\int (T - \psi)^2 \, dQ \cdot \int D^2 \, dQ$, theo bất đẳng thức Cauchy-Schwarz.
:::

Đây là **bất đẳng thức van Trees** [@vantrees1968, p. 72]. Nó giống cận Cramér-Rao, nhưng thông tin và độ dốc được lấy trung bình, và tiên nghiệm thêm vào thông tin của chính nó. Với $n$ quan sát độc lập, thay $I$ bằng $nI$.

::: example ex:unbi-cosine (Tiên nghiệm cosin)
Với $m > 0$, đặt $w(\theta) = \frac1m \cos^2 \frac{\pi \theta}{2m}$ trên $[-m, m]$. Khi đó $w' = -\frac{\pi}{m^2} \cos \frac{\pi\theta}{2m} \sin \frac{\pi\theta}{2m}$, và
$$ J(w) = \int_{-m}^m \frac{\pi^2}{m^3} \sin^2 \frac{\pi\theta}{2m} \, d\theta = \frac{\pi^2}{m^2} . $$ {#eq:unbi-cosine}
Cho $X$ có phân phối $N(\theta, 1)$. Trung bình của một hàm không quá giá trị lớn nhất của nó, nên mọi ước lượng $T$ của $\theta$ thỏa mãn
$$ \sup_{\lvert \theta \rvert \le m} E_\theta (T - \theta)^2 \ge \frac{1}{1 + \pi^2/m^2} = \frac{m^2}{m^2 + \pi^2} . $$ {#eq:unbi-bounded-mean}

Với $m = 1, 3, 5, 10$, cận là $0.092$, $0.477$, $0.717$, $0.910$. Theo @sec:dcsn-computing, rủi ro lớn nhất của quy tắc tốt nhất dạng $cX$ là $\frac{m^2}{1 + m^2}$. Giá trị minimax nằm giữa hai số này. Với $m = 1$, giá trị minimax là $0.4496$ theo mục đó, nên ở đây cận yếu. Với $m$ lớn, cận này tốt (@fig:unbi-van-trees).
:::

::: figure fig:unbi-van-trees {fig=p7-unbi-van-trees width=1.0 panels=2}
Các tiên nghiệm và các cận cho một trung bình chuẩn $\theta$ với $\lvert \theta \rvert \le m$. (a) Tiên nghiệm cosin với $m = 1$ (màu nhấn), $m = 3$ (đen) và $m = 5$ (xám). (b) Cận @eq:unbi-bounded-mean theo $m$ (đen, với các chấm tại $m = 1, 3, 5, 10$), rủi ro lớn nhất của quy tắc tốt nhất dạng $cX$ (nét đứt), và rủi ro $1$ của $X$ (xám).
:::

## Cận ở gần một điểm

::: corollary cor:unbi-local (Một cận địa phương cho rủi ro lớn nhất) {lean="none: dựa trên bất đẳng thức van Trees"}
Cho $\Theta \subseteq \mathbb{R}$ là một khoảng mở, và cho mô hình của một quan sát thỏa mãn các điều kiện thông tin. Cho $\psi \colon \Theta \to \mathbb{R}$ khả vi liên tục, $\theta_0 \in \Theta$ và $c > 0$. Với mỗi $n$, cho $T_n$ là một thống kê thực bất kỳ của $n$ quan sát độc lập. Khi đó
$$ \liminf_{n \to \infty} \; \sup_{\lvert \theta - \theta_0 \rvert \le c/\sqrt n} n \, E_\theta (T_n - \psi(\theta))^2 \ge \frac{\psi'(\theta_0)^2}{I(\theta_0) + \pi^2/c^2} . $$ {#eq:unbi-local}
:::

::: proof
Gọi $w_n$ là tiên nghiệm cosin của @ex:unbi-cosine với $m = c/\sqrt n$, được dời đến tâm $\theta_0$. Với $n$ lớn, đoạn của nó nằm trong $\Theta$. Bây giờ $J(w_n) = n \pi^2/c^2$, và cận trên đúng ít nhất bằng trung bình theo $w_n$. Vậy theo @thm:unbi-van-trees với thông tin $nI$, nó ít nhất bằng
$$ \frac{n \, ( \int \psi' w_n \, d\theta )^2}{n \int I \, w_n \, d\theta + n \pi^2/c^2} . $$
Giản ước $n$. Vì $\psi'$ và $I$ liên tục tại $\theta_0$, các trung bình của chúng theo $w_n$ tiến đến $\psi'(\theta_0)$ và $I(\theta_0)$.
:::

Nếu $I(\theta_0) > 0$, vế phải tiến đến $\psi'(\theta_0)^2/I(\theta_0)$ khi $c \to \infty$. Vậy cận Cramér-Rao lại đúng cho mọi ước lượng, nếu ta xét rủi ro lớn nhất trong các khoảng nhỏ. Mục 12.7 có các ước lượng đạt được nó.

::: check chk:unbi-van-trees
1. Cho dữ liệu không nói lên điều gì, nên $I = 0$. Với $\psi(\theta) = \theta$, bạn được bất đẳng thức nào cho phương sai của một tiên nghiệm?
2. Chứng minh không dùng được ở chỗ nào với tiên nghiệm đều trên $[-m, m]$?
3. Cho $X_1, \ldots, X_n$ độc lập có phân phối $N(\theta, 1)$, $\lvert \theta \rvert \le m$. Với $m$ nào thì cận cho rủi ro lớn nhất ít nhất là $\frac{0.9}{n}$?
:::
