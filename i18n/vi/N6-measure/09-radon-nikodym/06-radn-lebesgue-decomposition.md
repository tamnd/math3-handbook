---
title: Phân tích Lebesgue
source: content/N6-measure/09-radon-nikodym/06-radn-lebesgue-decomposition.md
source_hash: "3d10d8a9"
translator: agent
reviewed_by: ""
---

Một độ đo không nhất thiết liên tục tuyệt đối đối với $\mu$, cũng không nhất thiết kỳ dị với nó. Độ đo $\delta_0 + m$ trên $\mathbb{R}$ không liên tục tuyệt đối, cũng không kỳ dị đối với $m$, nhưng nó là tổng của một phần liên tục tuyệt đối và một phần kỳ dị. Điều này luôn xảy ra.

::: theorem thm:radn-lebesgue-decomposition (Phân tích Lebesgue)
Cho $\mu$ và $\nu$ là các độ đo σ-hữu hạn trên $(X, \mathcal{A})$. Có duy nhất các độ đo $\nu_a$ và $\nu_s$ với
$$ \nu = \nu_a + \nu_s , \qquad \nu_a \ll \mu , \qquad \nu_s \perp \mu . $$
:::

::: proof
Đặt $\rho = \mu + \nu$, một độ đo σ-hữu hạn. Vì $\mu \ll \rho$, @thm:radn-radon-nikodym cho $u = \frac{d\mu}{d\rho} \ge 0$. Đặt $S = \{u = 0\}$, và đặt $\nu_s(A) = \nu(A \cap S)$ và $\nu_a(A) = \nu(A \setminus S)$. Khi đó $\mu(S) = \int_S u \, d\rho = 0$ và $\nu_s(X \setminus S) = 0$, nên $\nu_s \perp \mu$. Nếu $\mu(A) = 0$, thì $\int_A u \, d\rho = 0$, nên $u = 0$ $\rho$-hầu khắp nơi trên $A$ (@prop:lint-zero-ae). Vì $u > 0$ trên $A \setminus S$, tập này là tập không đối với $\rho$, do đó là tập không đối với $\nu$, và $\nu_a(A) = 0$. Vậy $\nu_a \ll \mu$.

Về tính duy nhất, cho $\nu = \lambda_a + \lambda_s$ là một tổng khác như vậy, với $\mu(S') = 0$ và $\lambda_s(X \setminus S') = 0$. Đặt $T = S \cup S'$, nên $\mu(T) = 0$. Với $A \in \mathcal{A}$, $\nu_a(A \cap T) = \lambda_a(A \cap T) = 0$ và $\nu_s(A \setminus T) = \lambda_s(A \setminus T) = 0$. Nên $\nu_s(A) = \nu(A \cap T) = \lambda_s(A)$ và $\nu_a(A) = \nu(A \setminus T) = \lambda_a(A)$.
:::

Cặp $(\nu_a, \nu_s)$ là **phân tích Lebesgue** của $\nu$ đối với $\mu$. Theo @thm:radn-radon-nikodym, $\nu_a = g \cdot \mu$ với một $g \ge 0$ nào đó, nên
$$ \nu(A) = \int_A g \, d\mu + \nu_s(A) . $$ {#eq:radn-lebesgue-decomposition}

Trên đường thẳng, với $\mu = m$, phần kỳ dị tách thêm một lần nữa. Một **độ đo kỳ dị liên tục** trên $\mathbb{R}$ là một độ đo Borel $\lambda$ với $\lambda \perp m$ và $\lambda(\{x\}) = 0$ với mọi điểm $x$. Nếu nó hữu hạn trên các tập bị chặn, hàm phân phối của nó liên tục. Độ đo Cantor là một ví dụ (@ex:radn-lebesgue-dirac-cantor).

::: proposition prop:radn-line-decomposition (Ba phần của một độ đo trên đường thẳng)
Cho $\nu$ là một độ đo Borel trên $\mathbb{R}$, hữu hạn trên các tập bị chặn. Khi đó $\nu = \nu_{ac} + \nu_{sc} + \nu_d$, trong đó $\nu_{ac} \ll m$, $\nu_{sc}$ kỳ dị liên tục, và $\nu_d = \sum_{x \in D} \nu(\{x\}) \delta_x$ với tập đếm được $D = \{x : \nu(\{x\}) > 0\}$. Ba phần này là duy nhất.
:::

::: proof
Độ đo $\nu$ là σ-hữu hạn, vì $\nu([-k, k]) < \infty$. Tập $D \cap [-k, k]$ có nhiều nhất $j \nu([-k, k])$ điểm có khối lượng ít nhất là $\frac1j$, nên $D$ đếm được. Lấy phân tích Lebesgue $\nu = \nu_a + \nu_s$ đối với $m$, và đặt $\nu_{ac} = \nu_a$. Vì $\nu_a$ không gán khối lượng nào cho các điểm, các nguyên tử của $\nu_s$ là các nguyên tử của $\nu$. Nên $\nu_d(A) = \nu_s(A \cap D)$, và $\nu_{sc}(A) = \nu_s(A \setminus D)$ là kỳ dị liên tục. Về tính duy nhất, $\nu_{sc} + \nu_d \perp m$, nên $\nu_{ac} = \nu_a$ theo @thm:radn-lebesgue-decomposition, và $\nu_d$ được xác định bởi khối lượng của các điểm.
:::

@fig:radn-decomposition vẽ ba phần của một độ đo xác suất trên $[0, 1]$ qua các hàm phân phối của chúng. Các bước nhảy của $F$ cho $\nu_d$, cầu thang Cantor cho $\nu_{sc}$, và phần trơn còn lại cho $\nu_{ac}$.

::: figure fig:radn-decomposition {fig=n6-radn-decomposition width=0.95}
Hàm phân phối $F(x) = 0.4 x^2 + 0.35 c(x) + 0.15 \cdot \mathbf{1}_{[0.5, 1]}(x) + 0.1 \cdot \mathbf{1}_{[0.8, 1]}(x)$ trên $[0, 1]$, với $c$ là hàm Cantor, và ba phần của nó. Phần liên tục tuyệt đối có mật độ $0.8 x$. Phần kỳ dị liên tục là $0.35 \mu_c$. Phần nguyên tử có khối lượng $0.15$ tại $0.5$ và $0.1$ tại $0.8$.
:::

::: check chk:radn-lebesgue-decomposition
1. Tìm phân tích Lebesgue của $\nu = \delta_0 + \delta_1$ đối với $\mu = \delta_0 + m$.
2. Với độ đo của @fig:radn-decomposition, tìm $\nu_{ac}([0, \frac12])$, $\nu_{sc}([0, \frac12])$ và $\nu_d([0, \frac12])$.
3. Trong chứng minh của định lý, vì sao mọi tập không đối với $\rho$ cũng là tập không đối với $\nu$?
:::
