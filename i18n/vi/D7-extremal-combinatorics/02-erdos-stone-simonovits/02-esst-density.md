---
title: "Mật độ và trung bình"
source: content/D7-extremal-combinatorics/02-erdos-stone-simonovits/02-esst-density.md
source_hash: "c1301cdf"
translator: agent
reviewed_by: ""
---

Cho $k \ge 2$. Một đồ thị là một siêu đồ thị 2-đều, và không điều gì trong mục này dùng đến $k = 2$. Vì vậy từ đây ta làm việc với [[uniform-hypergraph|siêu đồ thị k-đều]]. Ta viết $\mathcal{G}$ cho siêu đồ thị chủ và $\mathcal{H}$ cho siêu đồ thị bị cấm, có $v(\mathcal{H})$ đỉnh và $e(\mathcal{H})$ cạnh.

Một *bản sao* của $\mathcal{H}$ trong $\mathcal{G}$ là một siêu đồ thị đẳng cấu với $\mathcal{H}$, có các đỉnh là đỉnh của $\mathcal{G}$ và các cạnh là cạnh của $\mathcal{G}$. Tập đỉnh của nó có thể chứa thêm các cạnh khác của $\mathcal{G}$, nên một bản sao không nhất thiết là cảm sinh. Nếu $\mathcal{G}$ có một bản sao của $\mathcal{H}$, ta nói rằng $\mathcal{G}$ chứa $\mathcal{H}$. Nếu không, ta nói rằng $\mathcal{G}$ *không chứa $\mathcal{H}$*.

::: definition def:esst-hypergraph-density (Mật độ Turán của siêu đồ thị)
Cho $k \ge 2$, và cho $\mathcal{H}$ là một siêu đồ thị $k$-đều có ít nhất một cạnh. Số $\operatorname{ex}(n, \mathcal{H})$ là số cạnh lớn nhất của một siêu đồ thị $k$-đều trên $n$ đỉnh không chứa $\mathcal{H}$. **Mật độ Turán của siêu đồ thị** $\mathcal{H}$ là
$$ \pi(\mathcal{H}) = \lim_{n \to \infty} \frac{\operatorname{ex}(n, \mathcal{H})}{\binom{n}{k}} . $$
Với một họ khác rỗng $\mathcal{F}$ gồm các siêu đồ thị $k$-đều, mỗi siêu đồ thị có ít nhất một cạnh, $\operatorname{ex}(n, \mathcal{F})$ và $\pi(\mathcal{F})$ được định nghĩa theo cùng cách. Khi đó ta xét các siêu đồ thị không chứa thành viên nào của $\mathcal{F}$.
:::

*Mật độ* của một siêu đồ thị $k$-đều trên $n \ge k$ đỉnh là số cạnh của nó chia cho $\binom{n}{k}$. Với $k = 2$ ta được lại @def:tur-turan-density. Giới hạn tồn tại vì cùng lý do như ở đó.

::: proposition prop:esst-density-exists (Thương không tăng)
Cho $\mathcal{F}$ là một họ khác rỗng gồm các siêu đồ thị $k$-đều, mỗi siêu đồ thị có ít nhất một cạnh. Với mọi $n \ge k$,
$$ \frac{\operatorname{ex}(n + 1, \mathcal{F})}{\binom{n+1}{k}} \le \frac{\operatorname{ex}(n, \mathcal{F})}{\binom{n}{k}} . $$
Vậy giới hạn $\pi(\mathcal{F})$ tồn tại, và $\pi(\mathcal{F}) \le \operatorname{ex}(n, \mathcal{F})/\binom{n}{k}$ với mọi $n \ge k$.
:::

::: proof
Cho $\mathcal{G}$ là một siêu đồ thị trên $n + 1$ đỉnh có $e = \operatorname{ex}(n + 1, \mathcal{F})$ cạnh và không chứa thành viên nào của $\mathcal{F}$. Lần lượt bỏ từng đỉnh. Ta được $n + 1$ siêu đồ thị trên $n$ đỉnh. Không siêu đồ thị nào trong số đó chứa một thành viên của $\mathcal{F}$, nên mỗi siêu đồ thị có nhiều nhất $\operatorname{ex}(n, \mathcal{F})$ cạnh. Một cạnh của $\mathcal{G}$ còn lại khi đỉnh bị bỏ không phải là một trong $k$ đỉnh của nó, nên nó còn lại $n + 1 - k$ lần. Vậy
$$ (n + 1 - k) \, e \le (n + 1) \operatorname{ex}(n, \mathcal{F}) . $$ {#eq:esst-average}
Vì $(n + 1 - k) \binom{n+1}{k} = (n + 1) \binom{n}{k}$, phép chia cho bất đẳng thức cần chứng minh. Một dãy số không tăng trong $[0, 1]$ có giới hạn, và giới hạn đó không vượt quá số hạng nào của dãy.
:::

Bước đi từ mọi tập $n$ đỉnh đến toàn bộ là một phép lấy trung bình. Mật độ của $\mathcal{G}$ là trung bình các mật độ của những siêu đồ thị con cảm sinh trên $n$ đỉnh của nó. Tổng quát hơn, cho $k \le m \le n$, và gọi $\mathcal{G}[M]$ là siêu đồ thị gồm các cạnh của $\mathcal{G}$ nằm trong một tập $M$ gồm $m$ đỉnh. Mỗi cạnh nằm trong $\binom{n-k}{m-k}$ tập trong số $\binom{n}{m}$ tập, nên
$$ \frac{e(\mathcal{G})}{\binom{n}{k}} = \frac{1}{\binom{n}{m}} \sum_{\lvert M \rvert = m} \frac{e(\mathcal{G}[M])}{\binom{m}{k}} . $$ {#eq:esst-mean}

::: example ex:esst-k4 (Các cận cho $K_4$ từ những trường hợp nhỏ)
Một đồ thị không chứa $K_4$ có nhiều nhất $t_3(5) = 8$ cạnh nếu nó có 5 đỉnh, và nhiều nhất $t_3(8) = 21$ cạnh nếu nó có 8 đỉnh. Vậy
$$ \pi(K_4) \le \frac{8}{10} = \frac{4}{5} \qquad \text{và} \qquad \pi(K_4) \le \frac{21}{28} = \frac{3}{4} . $$
Giá trị đúng là $\frac{2}{3}$. Các cận này không cần biết gì về các đồ thị lớn: một phép kiểm tra hữu hạn trên 8 đỉnh cho một khẳng định với mọi $n \ge 8$.
:::

@fig:esst-average cho thấy thương này giảm như thế nào với ba đồ thị. Với $K_3$ và $K_4$, nó giảm về một giới hạn dương. Với hình sao $K_{1,3}$, một đồ thị cực trị có mọi bậc bằng 2. Do đó $\operatorname{ex}(n, K_{1,3}) = n$ với $n \ge 3$, và thương $2/(n-1)$ giảm về 0.

::: figure fig:esst-average {fig=d7-esst-average width=1}
Thương $\operatorname{ex}(n, H)/\binom{n}{2}$ với $4 \le n \le 30$ và $H = K_4$, $K_3$ và hình sao $K_{1,3}$. Các giá trị là $t_3(n)$, $\lfloor n^2/4 \rfloor$ và $n$, chia cho $\binom{n}{2}$. Các đường nét đứt là các giới hạn $2/3$ và $1/2$. Giới hạn cho hình sao là $0$, tức là trục hoành.
:::

::: pitfall pit:esst-below-limit (Mật độ của một đồ thị cực trị nằm phía trên giới hạn)
Thương này giảm về $\pi(\mathcal{H})$ từ phía trên. Vậy $\operatorname{ex}(n, \mathcal{H}) \ge \pi(\mathcal{H}) \binom{n}{k}$ với mọi $n \ge k$, và không bao giờ nhỏ hơn. Chẳng hạn $\operatorname{ex}(8, K_4) = 21 > \frac{2}{3} \cdot 28 \approx 18.7$. Một siêu đồ thị có mật độ lớn hơn $\pi(\mathcal{H})$ một chút không nhất thiết chứa $\mathcal{H}$ khi $n$ nhỏ.
:::

## Siêu bão hòa

Theo định nghĩa, một siêu đồ thị có mật độ $\pi(\mathcal{H}) + \varepsilon$ và có $n$ lớn thì có một bản sao của $\mathcal{H}$. Thật ra nó có một tỉ lệ dương trong tất cả các bản sao có thể có. Hiệu ứng này được gọi là **siêu bão hòa**. Chứng minh có một ý tưởng: với một $m$ cố định, nhiều tập $m$ đỉnh có mật độ quá lớn, và mỗi tập như vậy cho một bản sao.

::: theorem thm:esst-supersaturation (Siêu bão hòa)
Cho $k \ge 2$, cho $\mathcal{H}$ là một siêu đồ thị $k$-đều có $v$ đỉnh và ít nhất một cạnh, và cho $\varepsilon > 0$. Có $\delta > 0$ và $n_0$, phụ thuộc vào $\mathcal{H}$ và $\varepsilon$, với tính chất sau. Mỗi siêu đồ thị $k$-đều $\mathcal{G}$ trên $n \ge n_0$ đỉnh có ít nhất $(\pi(\mathcal{H}) + \varepsilon) \binom{n}{k}$ cạnh đều có ít nhất $\delta n^v$ bản sao của $\mathcal{H}$.
:::

::: proof
Viết $\pi = \pi(\mathcal{H})$. Theo định nghĩa của giới hạn, có một $m \ge v$ với $\operatorname{ex}(m, \mathcal{H}) \le (\pi + \frac{\varepsilon}{2}) \binom{m}{k}$. Cố định $m$ nhỏ nhất như vậy, nên $m$ chỉ phụ thuộc vào $\mathcal{H}$ và $\varepsilon$. Cho $n \ge n_0 = m$.

*Nhiều tập dày.* Gọi một tập $M$ gồm $m$ đỉnh là *giàu* nếu $\mathcal{G}[M]$ có mật độ lớn hơn $\pi + \frac{\varepsilon}{2}$, và gọi $\alpha$ là tỉ lệ các tập giàu trong số các tập $m$ đỉnh. Một tập giàu có mật độ không quá 1, và mỗi tập khác có mật độ không quá $\pi + \frac{\varepsilon}{2}$. Theo @eq:esst-mean,
$$ \pi + \varepsilon \le \alpha \cdot 1 + (1 - \alpha) \left( \pi + \frac{\varepsilon}{2} \right) \le \alpha + \pi + \frac{\varepsilon}{2} . $$
Vậy $\alpha \ge \frac{\varepsilon}{2}$.

*Nhiều bản sao.* Một tập giàu $M$ có nhiều hơn $\operatorname{ex}(m, \mathcal{H})$ cạnh bên trong, nên $\mathcal{G}[M]$ chứa một bản sao của $\mathcal{H}$. Một bản sao có $v$ đỉnh, nên nó nằm trong đúng $\binom{n-v}{m-v}$ tập có kích thước $m$. Số bản sao ít nhất là
$$ \frac{\varepsilon}{2} \cdot \frac{\binom{n}{m}}{\binom{n-v}{m-v}} = \frac{\varepsilon}{2} \cdot \frac{\binom{n}{v}}{\binom{m}{v}} \ge \frac{\varepsilon}{2 \, v^v \binom{m}{v}} \, n^v , $$
vì $\binom{n}{m} \binom{m}{v} = \binom{n}{v} \binom{n-v}{m-v}$ và $\binom{n}{v} \ge (n/v)^v$ với $n \ge v$. Lấy $\delta = \varepsilon / (2 \, v^v \binom{m}{v})$.
:::

::: example ex:esst-rich (Các tập giàu trong một đồ thị có 8 đỉnh)
Đồ thị của @fig:esst-supersaturation có 8 đỉnh và 19 cạnh, nên mật độ của nó là $19/28 \approx 0.679$. Cho $\mathcal{H} = K_3$ và $m = 4$, với $\operatorname{ex}(4, K_3) = 4$. Một tập 4 đỉnh có 5 hoặc 6 cạnh thì chứa một tam giác. Theo @eq:esst-mean, số cạnh trung bình trong một tập 4 đỉnh là $6 \cdot 19/28 \approx 4.07$, nên có những tập 4 đỉnh có ít nhất 5 cạnh. Hình vẽ đếm các tập đó.
:::

::: figure fig:esst-supersaturation {fig=d7-esst-supersaturation width=1}
Các tập giàu gồm 4 đỉnh. (a) Một đồ thị có 8 đỉnh và 19 cạnh: đồ thị $K_{4,4}$ với các phần $\{1, 2, 3, 4\}$ và $\{5, 6, 7, 8\}$, cùng các cạnh $12$, $23$ và $56$. (b) Mỗi chấm ứng với một tập trong số 70 tập gồm 4 đỉnh, đặt ở cột ứng với số cạnh của tập đó. Trung bình là $57/14 \approx 4.07$. Các tập có 5 hoặc 6 cạnh được đánh dấu. Có 20 tập như vậy, và mỗi tập chứa một tam giác.
:::

Số $\delta$ của chứng minh rất nhỏ. Với tam giác, @prop:tur-triangle-count tốt hơn nhiều, và @exr:esst-delta-triangle so sánh hai kết quả. Về sau ta chỉ cần $\delta$ dương.

::: check chk:esst-density
1. Cho $\operatorname{ex}(7, \mathcal{H}) = 20$ với một siêu đồ thị 3-đều $\mathcal{H}$. Bạn được những cận nào cho $\operatorname{ex}(8, \mathcal{H})$ và cho $\pi(\mathcal{H})$?
2. Vì sao chứng minh của @thm:esst-supersaturation cần $m \ge v$?
3. Một đồ thị có $n$ đỉnh có mật độ $\pi(H) + \varepsilon$. Vì sao nó có nhiều nhất $c \, n^{v(H)}$ bản sao của $H$, với một hằng số $c$ chỉ phụ thuộc vào $H$?
:::
