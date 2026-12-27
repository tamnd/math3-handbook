---
title: "Giả thuyết Lindelöf"
source: content/T3-analytic-number-theory/12-riemann-hypothesis/06-anrh-lindelof.md
source_hash: "f2d602ba"
translator: agent
reviewed_by: ""
---

Giả thuyết tiếp theo nói về độ lớn. Năm 1908, Lindelöf hỏi $\zeta(\frac12 + it)$ có thể tăng nhanh đến đâu [@lindelof1908]. Cận theo tính lồi cho số mũ $\frac14$, và @thm:anex-zeta-half cho $\frac16$.

::: definition def:anrh-lindelof (Giả thuyết Lindelöf)
[[lindelof-hypothesis|**Giả thuyết Lindelöf**]] nói rằng: với mọi $\varepsilon > 0$, ta có $\zeta(\tfrac12 + it) = O_\varepsilon(t^\varepsilon)$ khi $t \ge 1$.
:::

Để so sánh các đường thẳng khác nhau, ta định nghĩa số mũ tăng trưởng
$$ \mu_\zeta(\sigma) = \inf \{ A \in \mathbb{R} : \zeta(\sigma + it) = O(t^A) \text{ với } t \ge 1 \} . $$ {#eq:anrh-growth-exponent}
Giả thuyết Lindelöf nói rằng $\mu_\zeta(\frac12) = 0$.

::: proposition prop:anrh-growth-exponent (Số mũ tăng trưởng)
Hàm $\mu_\zeta$ lồi, liên tục và không bao giờ âm. Nó bằng $0$ với $\sigma \ge 1$ và bằng $\frac12 - \sigma$ với $\sigma \le 0$. Với mọi $\sigma$, ta có $\mu_\zeta(\sigma) = \frac12 - \sigma + \mu_\zeta(1 - \sigma)$.
:::

::: proof
Theo @cor:anzf-polynomial-growth, số mũ này hữu hạn. Với $\sigma > 1$, cả $\zeta$ và $\frac1\zeta$ đều bị chặn, nên $\mu_\zeta(\sigma) = 0$. Công thức cuối cùng là phương trình hàm cùng với @prop:anzf-factor-size.

Để chứng minh tính lồi, cho $\sigma_1 < \sigma_2$, và cho $A_j > \mu_\zeta(\sigma_j)$. Gọi $l$ là hàm tuyến tính với $l(\sigma_j) = A_j$. Trong nửa dải $\sigma_1 \le \sigma \le \sigma_2$, $t \ge 1$, ta xét
$$ g(s) = \zeta(s) \, e^{-l(s) \log(-is)} , \qquad -is = t - i\sigma , $$
với lôgarit chính. Phần ảo của $l(s)$ là $O(t)$, và phần ảo của $\log(-is)$ là $O(\frac1t)$. Vậy $\operatorname{Re}\big( l(s) \log(-is) \big) = l(\sigma) \log t + O(1)$, và $|g(s)|$ bằng $|\zeta(s)| \, t^{-l(\sigma)}$, sai khác một thừa số bị chặn. Do đó $g$ bị chặn trên biên, và nó tăng không nhanh hơn một đa thức. Theo @thm:anzf-phragmen-lindelof, nó bị chặn trong nửa dải. Điều này có nghĩa là $\mu_\zeta(\sigma) \le l(\sigma)$ giữa $\sigma_1$ và $\sigma_2$. Cho $A_j \to \mu_\zeta(\sigma_j)$.

Một hàm lồi hữu hạn trên $\mathbb{R}$ là liên tục, nên $\mu_\zeta(1) = 0$. Nếu $\mu_\zeta(\sigma_0) < 0$ với một $\sigma_0 < 1$ nào đó, thì tính lồi trên $[\sigma_0, 3]$ sẽ cho một giá trị âm tại 2. Các giá trị với $\sigma \le 0$ được suy ra từ công thức cuối cùng.
:::

Một cận tại $\sigma = \frac12$ cải thiện cận tại mọi $\sigma$ giữa 0 và 1 (@fig:anrh-growth): từ $\mu_\zeta(\frac12) \le \frac16$, ta được $\mu_\zeta(\sigma) \le \frac{1 - \sigma}{3}$ với $\frac12 \le \sigma \le 1$.

::: figure fig:anrh-growth {fig=t3-anrh-growth width=0.85}
Các cận trên cho số mũ tăng trưởng $\mu_\zeta(\sigma)$. Nét đứt ngắn: cận theo tính lồi. Nét đứt dài: từ số mũ $\frac16$ tại $\sigma = \frac12$. Nét liền: giả thuyết Lindelöf, $\max(0, \frac12 - \sigma)$. Chấm tại $\sigma = \frac12$ là số mũ $\frac{13}{84}$ của Bourgain.
:::

::: theorem thm:anrh-lindelof (Giả thuyết Riemann kéo theo giả thuyết Lindelöf)
Nếu giả thuyết Riemann đúng, thì $\mu_\zeta(\sigma) = \max(0, \frac12 - \sigma)$ với mọi $\sigma$. Nói riêng, giả thuyết Lindelöf đúng.
:::

::: proof
Theo @lem:anrh-log-zeta, ta có $\zeta(\sigma + it) = O_{\varepsilon,\sigma}(t^\varepsilon)$ với mỗi $\sigma > \frac12$. Vậy $\mu_\zeta(\sigma) = 0$ với $\sigma > \frac12$, và $\mu_\zeta(\frac12) = 0$ theo tính liên tục. Công thức trong @prop:anrh-growth-exponent cho các giá trị với $\sigma < \frac12$.
:::

Tính đến tháng 12 năm 2026, chiều ngược lại chưa có chứng minh nào đã được bình duyệt. Số mũ tốt nhất đã được chứng minh là $\frac{13}{84} = 0.1547\ldots$ [@bourgain2017]. Ba điều sau cho thấy vị trí của giả thuyết này.

- *Các không điểm.* Backlund chứng minh rằng giả thuyết Lindelöf tương đương với khẳng định sau: với mỗi $\delta > 0$, số các không điểm với $\beta_\rho \ge \frac12 + \delta$ và $T < \gamma_\rho \le T + 1$ là $o(\log T)$ khi $T \to \infty$ [@backlund1919]. Giả thuyết Riemann nói rằng số này bằng 0, và cận tầm thường là $O(\log T)$.
- *Các giá trị trung bình.* Nó cũng tương đương với $\int_1^T |\zeta(\frac12 + it)|^{2k} \, dt = O_{k,\varepsilon}(T^{1 + \varepsilon})$ với mọi $k \ge 1$ [@titchmarsh1986, Chương 13]. Với $k = 1$, đây là @thm:anls-zeta-mean-square.
- *Các số nguyên tố.* Ingham chứng minh rằng $\mu_\zeta(\frac12) \le c$ cho mọi $\theta > \frac{1 + 4c}{2 + 4c}$ trong @eq:anrh-hoheisel [@ingham1937]. Giá trị $c = \frac16$ cho $\frac58$, và $c = 0$ cho $\frac12$.

::: check chk:anrh-lindelof
1. Cận nào cho $\mu_\zeta(\frac14)$ được suy ra từ $\mu_\zeta(\frac12) \le \frac16$?
2. Vì sao chứng minh của @thm:anrh-lindelof không áp dụng trực tiếp @lem:anrh-log-zeta tại $\sigma = \frac12$?
:::
