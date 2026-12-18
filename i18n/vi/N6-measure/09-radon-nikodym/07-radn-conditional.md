---
title: Kỳ vọng có điều kiện
source: content/N6-measure/09-radon-nikodym/07-radn-conditional.md
source_hash: "30f89a91"
translator: agent
reviewed_by: ""
---

Cắt $[0, 1]$ thành bốn ô $[0, 0.2)$, $[0.2, 0.5)$, $[0.5, 0.7)$ và $[0.7, 1]$, và cho $\mathcal{G}$ là σ-đại số gồm các hợp của các ô. Một hàm là $\mathcal{G}$-đo được đúng khi nó là hằng trên mỗi ô. Thay $f(x) = 1 + \sin 2\pi x + x$ trên mỗi ô $C$ bởi giá trị trung bình $\frac{1}{m(C)} \int_C f \, dm$ của nó, như trong @fig:radn-conditional. Hàm mới $g$ là $\mathcal{G}$-đo được, và $\int_G g \, dm = \int_G f \, dm$ với mỗi $G \in \mathcal{G}$. Nó giữ lại những gì $\mathcal{G}$ nhìn thấy được của $f$.

::: figure fig:radn-conditional {fig=n6-radn-conditional width=0.95}
Hàm $f(x) = 1 + \sin 2\pi x + x$ trên $[0, 1]$, và các giá trị trung bình của nó trên bốn ô $[0, 0.2)$, $[0.2, 0.5)$, $[0.5, 0.7)$ và $[0.7, 1]$. Các giá trị trung bình xấp xỉ $1.650$, $2.044$, $1.050$ và $1.156$. Trên mỗi ô, diện tích giữa $f$ và giá trị trung bình của nó ở phía trên bằng diện tích ở phía dưới.
:::

Với một σ-đại số $\mathcal{G}$ tổng quát thì không có ô nào, nhưng tính chất của các giá trị trung bình vẫn có nghĩa. Cho $(X, \mathcal{A}, \mu)$ là một không gian độ đo, và $\mathcal{G} \subseteq \mathcal{A}$ là một σ-đại số sao cho $\mu$ là σ-hữu hạn trên $\mathcal{G}$: $X = \bigcup_n X_n$ với $X_n \in \mathcal{G}$ và $\mu(X_n) < \infty$.

::: definition def:radn-conditional (Kỳ vọng có điều kiện)
Cho $f$ khả tích đối với $\mu$. Một kỳ vọng có điều kiện của $f$ theo $\mathcal{G}$ là một hàm $\mathcal{G}$-đo được $g$, khả tích đối với $\mu$, với
$$ \int_G g \, d\mu = \int_G f \, d\mu \qquad (G \in \mathcal{G}) . $$ {#eq:radn-conditional}
Ta viết $g = \mathbb{E}[f \mid \mathcal{G}]$.
:::

Hàm $\mathbb{E}[f \mid \mathcal{G}]$ là **kỳ vọng có điều kiện theo một σ-đại số**, ở đây là $\mathcal{G}$. Nếu $\mathcal{G}$ được sinh bởi một phân hoạch đếm được thành các ô $Q_i$ với $0 < \mu(Q_i) < \infty$, thì
$$ \mathbb{E}[f \mid \mathcal{G}] = \sum_i \Big( \frac{1}{\mu(Q_i)} \int_{Q_i} f \, d\mu \Big) \mathbf{1}_{Q_i} . $$
Định lý của Radon và Nikodym cho nó trong trường hợp tổng quát.

::: theorem thm:radn-conditional-exists (Sự tồn tại của kỳ vọng có điều kiện)
Cho $\mu$ là σ-hữu hạn trên σ-đại số $\mathcal{G} \subseteq \mathcal{A}$, và cho $f$ khả tích đối với $\mu$. Khi đó $f$ có một kỳ vọng có điều kiện theo $\mathcal{G}$, và hai kỳ vọng có điều kiện như vậy bằng nhau $\mu$-hầu khắp nơi.
:::

::: proof
Cho $\mu_{\mathcal{G}}$ là thu hẹp của $\mu$ lên $\mathcal{G}$. Với $G \in \mathcal{G}$ đặt $\nu(G) = \int_G f \, d\mu$. Đây là một độ đo có dấu trên $\mathcal{G}$ (@ex:radn-signed-kinds), và $\nu \ll \mu_{\mathcal{G}}$. Theo @thm:radn-radon-nikodym trên $(X, \mathcal{G}, \mu_{\mathcal{G}})$, có một hàm $\mathcal{G}$-đo được $g$, khả tích đối với $\mu_{\mathcal{G}}$, với $\nu(G) = \int_G g \, d\mu_{\mathcal{G}}$. Với một hàm $\mathcal{G}$-đo được, các tích phân đối với $\mu_{\mathcal{G}}$ và đối với $\mu$ bằng nhau. Điều này rõ với các hàm đơn giản, và suy ra cho các hàm khác theo @thm:mct-monotone. Nên $g$ thỏa mãn @eq:radn-conditional.

Nếu $g$ và $g'$ cùng thỏa mãn nó, thì $G = \{g > g'\}$ thuộc $\mathcal{G}$ và $\int_G (g - g') \, d\mu = 0$. Theo @prop:lint-zero-ae, $\mu(G) = 0$. Tương tự, $\mu\{g' > g\} = 0$.
:::

Cùng lập luận với $G = \{g < 0\}$ chứng tỏ rằng $\mathbb{E}[f \mid \mathcal{G}] \ge 0$ hầu khắp nơi khi $f \ge 0$. Điều kiện trên $\mathcal{G}$ là cần thiết. Với $\mathcal{G} = \{\emptyset, \mathbb{R}\}$ và $\mu = m$, một hàm $\mathcal{G}$-đo được $g$ là một hằng số, và nó khả tích chỉ khi nó bằng $0$. Nên @eq:radn-conditional sai với mọi $f$ có $\int f \, dm \ne 0$.

::: proposition prop:radn-tower (Quy tắc tháp)
Cho $\mathcal{H} \subseteq \mathcal{G} \subseteq \mathcal{A}$ là các σ-đại số với $\mu$ σ-hữu hạn trên $\mathcal{H}$, và cho $f$ khả tích. Khi đó $\mathbb{E}\big[ \mathbb{E}[f \mid \mathcal{G}] \bigm| \mathcal{H} \big] = \mathbb{E}[f \mid \mathcal{H}]$ hầu khắp nơi. Nếu $f$ là $\mathcal{G}$-đo được, thì $\mathbb{E}[f \mid \mathcal{G}] = f$ hầu khắp nơi.
:::

::: proof
Các tập $X_n$ ứng với $\mathcal{H}$ nằm trong $\mathcal{G}$, nên $\mu$ cũng σ-hữu hạn trên $\mathcal{G}$. Với $H \in \mathcal{H}$, cũng có $H \in \mathcal{G}$, nên $\int_H \mathbb{E}[f \mid \mathcal{G}] \, d\mu = \int_H f \, d\mu = \int_H \mathbb{E}[f \mid \mathcal{H}] \, d\mu$. Vậy $\mathbb{E}[f \mid \mathcal{H}]$ thỏa mãn @eq:radn-conditional với hàm $\mathbb{E}[f \mid \mathcal{G}]$, và tính duy nhất trong @thm:radn-conditional-exists cho khẳng định thứ nhất. Nếu $f$ là $\mathcal{G}$-đo được, thì chính $f$ thỏa mãn @eq:radn-conditional.
:::

::: check chk:radn-conditional
1. Tìm $\mathbb{E}[f \mid \mathcal{G}]$ với $f(x) = x^2$ trên $[0, 1]$ với độ đo Lebesgue và $\mathcal{G}$ sinh bởi $[0, \frac12)$ và $[\frac12, 1]$.
2. $\mathbb{E}[f \mid \mathcal{A}]$ là gì? $\mathbb{E}[f \mid \{\emptyset, X\}]$ là gì khi $\mu$ là một xác suất?
3. Chứng minh rằng $\int \mathbb{E}[f \mid \mathcal{G}] \, d\mu = \int f \, d\mu$.
:::
