---
title: "Độ đo Radon"
source: content/N6-measure/12-riesz-representation/01-rmk-radon.md
source_hash: "06bbffc4"
translator: agent
reviewed_by: ""
---

Trong chương này $X$ là một [[hausdorff-space|không gian Hausdorff]] [[locally-compact|compact địa phương]] (@def:tcpt-locally-compact). Các ví dụ là $\mathbb{R}^n$, các tập con mở và các tập con đóng của $\mathbb{R}^n$, các không gian rời rạc, và các không gian Hausdorff compact. Một độ đo Borel trên $X$ là một độ đo trên $\sigma$-đại số $\mathcal{B}(X)$ các tập Borel, sinh bởi các tập mở của $X$.

@def:omeas-regular gọi một độ đo trên $\mathbb{R}^n$ là [[outer-regular-measure|chính quy ngoài]] trên một tập $E$ khi $\mu(E)$ là cận dưới đúng của $\mu(U)$ trên các tập mở $U \supseteq E$. Nó [[inner-regular-measure|chính quy trong]] trên $E$ khi $\mu(E)$ là cận trên đúng của $\mu(K)$ trên các tập compact $K \subseteq E$. Ta dùng cùng các từ này cho các độ đo Borel trên $X$. Độ đo Lebesgue trên $\mathbb{R}$ và độ đo Dirac $\delta_0$ hữu hạn trên các tập compact và có cả hai loại chính quy.

::: definition def:rmk-radon (Độ đo Radon)
Một độ đo Borel $\mu$ trên $X$ là một **độ đo Radon** nếu

1. $\mu(K) < \infty$ với mọi tập compact $K$,
2. $\mu$ chính quy ngoài trên mọi tập Borel, và
3. $\mu$ chính quy trong trên mọi tập mở.
:::

::: example ex:rmk-radon-examples (Các độ đo Radon)
1. Độ đo Lebesgue $m_n$ trên các tập Borel của $\mathbb{R}^n$. Một tập compact thì bị chặn, nên nó có độ đo hữu hạn. Tính chính quy ngoài là phần 2 của @thm:omeas-regularity, đúng trong $\mathbb{R}^n$ (@sec:omeas-rn). Với một tập mở $U$, phần 4 cho các tập đóng $F \subseteq U$ với $m_n(U \setminus F)$ nhỏ, và các tập compact $F \cap [-k, k]^n$ tăng tới $F$.
2. Độ đo Dirac $\delta_x$ tại một điểm $x \in X$, với $\delta_x(E) = 1$ khi $x \in E$ và $\delta_x(E) = 0$ trong trường hợp khác. Nếu $x \notin E$, tập $X \setminus \{x\}$ mở, vì các điểm là đóng trong một không gian Hausdorff, và nó chứa $E$ và có độ đo $0$. Nếu $x \in U$, tập compact $\{x\} \subseteq U$ có độ đo $1$.
3. Độ đo đếm trên $\mathbb{Z}$. Các tập compact là các tập hữu hạn. Mỗi tập là mở, và mỗi tập là hợp của các tập con hữu hạn của nó.
:::

::: proposition prop:rmk-counting-not-radon (Độ đo đếm trên đường thẳng)
Độ đo đếm trên $\mathbb{R}$ chính quy trong trên mọi tập, nhưng nó không hữu hạn trên các tập compact và không chính quy ngoài trên $\{0\}$.
:::

::: proof
Nó cho $[0, 1]$ độ đo $\infty$. Mọi tập mở chứa $0$ đều vô hạn, trong khi $\{0\}$ có độ đo $1$. Các tập hữu hạn là compact, và mỗi tập là hợp của các tập con hữu hạn của nó.
:::

Vậy ba điều kiện của @def:rmk-radon nói những điều khác nhau.

Định nghĩa chỉ đòi tính chính quy trong trên các tập mở. Đây là tính chính quy mà @sec:rmk-theorem có thể chứng minh cho mọi phiếm hàm dương. Trên một số không gian, một độ đo Radon không nhất thiết chính quy trong trên mọi tập Borel [@folland1999, Chapter 7]. Nhưng nó chính quy trong trên các tập có độ đo hữu hạn.

::: proposition prop:rmk-inner-finite (Tính chính quy trong trên các tập có độ đo hữu hạn)
Một độ đo Radon $\mu$ chính quy trong trên mọi tập Borel $E$ với $\mu(E) < \infty$.
:::

::: proof
Cho $\varepsilon > 0$. Tính chính quy ngoài cho một tập mở $U \supseteq E$ với $\mu(U) < \mu(E) + \varepsilon$. Tính chính quy trong trên $U$ cho một tập compact $F \subseteq U$ với $\mu(F) > \mu(U) - \varepsilon$. Vì $\mu(E) < \infty$, ta có $\mu(U \setminus E) = \mu(U) - \mu(E) < \varepsilon$, nên có một tập mở $V \supseteq U \setminus E$ với $\mu(V) < \varepsilon$. Tập $K = F \setminus V$ đóng trong $F$, nên nó compact theo @thm:tcpt-closed-subset, và $K \subseteq U \setminus (U \setminus E) = E$. Vì $F \subseteq K \cup V$,
$$ \mu(K) \ge \mu(F) - \mu(V) > \mu(U) - 2 \varepsilon \ge \mu(E) - 2 \varepsilon . $$
:::

::: check chk:rmk-radon
1. Cho $\mu = 2 \delta_0 + \delta_1$ trên $\mathbb{R}$. Tìm $\mu((0, 1])$ và một tập mở $U \supseteq (0, 1]$ với $\mu(U) = \mu((0, 1])$.
2. Vì sao độ đo đếm trên $\mathbb{Z}$ chính quy trong trên mọi tập?
3. Chứng minh của @prop:rmk-inner-finite dùng $\mu(E) < \infty$ ở đâu?
:::
