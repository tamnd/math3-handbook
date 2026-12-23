---
title: "Phép chiếu Riesz và tính ổn định"
source: content/N12-spectral-theory/07-perturbation-theory/05-krel-riesz.md
source_hash: "c8e6d2e2"
translator: agent
reviewed_by: ""
---

Cho $A$ đóng. Theo @thm:ubd-resolvent-analytic, $\rho(A)$ mở và $R(z) = (z - A)^{-1}$ giải tích trên đó, với đồng nhất thức giải thức $R(z) - R(w) = (w - z) R(z) R(w)$ và các giá trị giao hoán với nhau. Tích phân chu tuyến của các hàm liên tục có giá trị toán tử là giới hạn theo chuẩn của các tổng Riemann, với $\langle x, (\oint F) y \rangle = \oint \langle x, F y \rangle$, nên định lý Cauchy (@thm:cint-general) áp dụng được cho chúng.

::: definition def:krel-riesz-projection (Phép chiếu Riesz)
Cho $\Gamma$ là một đường tròn $|z - z_0| = r$ trong $\rho(A)$, định hướng ngược chiều kim đồng hồ. **Phép chiếu Riesz** của $A$ ứng với $\Gamma$ là
$$ P_\Gamma = \frac{1}{2\pi i} \oint_\Gamma R(z) \, dz . $$ {#eq:krel-riesz}
:::

Với một ma trận, số hạng $(z - \lambda)^{-1}$ của $R(z)$ chọn ra các trị riêng $\lambda$ nằm bên trong $\Gamma$, như trong công thức tích phân Cauchy. @fig:krel-riesz cho thấy một đường tròn quanh một trị riêng cô lập.

::: proposition prop:krel-riesz-projection (Các tính chất của phép chiếu Riesz)
Cho $\Gamma$ và $P = P_\Gamma$ như trong @def:krel-riesz-projection, gọi $D$ là đĩa mở bên trong $\Gamma$, và đặt $\sigma_{in} = \sigma(A) \cap D$ và $\sigma_{out} = \sigma(A) \setminus D$.

1. $P^2 = P$, và $P$ giao hoán với mọi $R(w)$. $P$ ánh xạ $D(A)$ vào $D(A)$ với $A P x = P A x$, và $\operatorname{ran} P \subset D(A)$.
2. Với $\mathcal{H}_1 = \operatorname{ran} P$ và $\mathcal{H}_2 = \ker P$, $A$ là tổng trực tiếp của toán tử bị chặn $A_1 = A|_{\mathcal{H}_1}$ và toán tử đóng $A_2 = A|_{D(A) \cap \mathcal{H}_2}$, và $\sigma(A_1) = \sigma_{in}$, $\sigma(A_2) = \sigma_{out}$. Nếu $\sigma_{in} = \emptyset$ thì $P = 0$.
3. Nếu $A$ tự liên hợp thì $P = E(D \cap \mathbb{R})$, một phép chiếu trực giao. Nếu $\sigma_{in} = \{ \lambda \}$ thì $P$ là phép chiếu lên $\ker(A - \lambda)$.
:::

::: proof
$\Gamma$ compact và $\sigma(A)$ đóng, nên một hình vành khăn $r - \delta \le |z - z_0| \le r + \delta$ nào đó nằm trong $\rho(A)$. Theo định lý Cauchy trong hình vành khăn này, các đường tròn có bán kính giữa $r - \delta$ và $r + \delta$ đều cho cùng một $P$.

*Phần 1.* Gọi $\Gamma'$ là đường tròn bán kính $r' = r + \delta$. Theo đồng nhất thức giải thức và định lý Fubini (@thm:fub-fubini),
$$ P^2 = \frac{1}{(2\pi i)^2} \oint_\Gamma \oint_{\Gamma'} \frac{R(z) - R(w)}{w - z} \, dw \, dz = \frac{1}{2\pi i} \oint_\Gamma R(z) \, dz - \frac{1}{2\pi i} \oint_{\Gamma'} R(w) \Big( \frac{1}{2\pi i} \oint_\Gamma \frac{dz}{w - z} \Big) dw , $$
vì $\frac{1}{2\pi i} \oint_{\Gamma'} \frac{dw}{w - z} = 1$ với $z$ nằm bên trong $\Gamma'$. Với $w$ trên $\Gamma'$, tức là nằm ngoài $\Gamma$, tích phân bên trong bằng $0$, nên $P^2 = P$. Mỗi $R(z)$ giao hoán với $R(w)$, nên $P R(w) = R(w) P$. Với $x \in D(A)$ và $w \in \rho(A)$, viết $x = R(w) y$; khi đó $P x = R(w) P y \in D(A)$ và $(w - A) P x = P y = P (w - A) x$, nên $A P x = P A x$. Cuối cùng, $A R(z) = z R(z) - I$ liên tục theo $z$. Vì $A$ đóng, ta đưa được $A$ vào dưới dấu tích phân, và $A P = \frac{1}{2\pi i} \oint_\Gamma z R(z) \, dz$ bị chặn, nên $\operatorname{ran} P \subset D(A)$.

*Phần 2.* Theo phần 1, $\mathcal{H} = \mathcal{H}_1 \oplus \mathcal{H}_2$ là một tổng trực tiếp của các không gian con đóng, cả hai bất biến dưới $A$ và mọi $R(w)$, và $A_1$ bị chặn. Với $w \notin \Gamma$, đặt
$$ S(w) = \frac{1}{2\pi i} \oint_\Gamma \frac{R(z)}{w - z} \, dz . $$
Vì $(w - A) R(z) = (w - z) R(z) + I$, và $\frac{1}{2\pi i} \oint_\Gamma \frac{dz}{w - z}$ bằng $0$ với $w$ nằm ngoài $\Gamma$ và bằng $-1$ với $w$ nằm trong, ta được $(w - A) S(w) = P$ với $w$ nằm ngoài và $(w - A) S(w) = P - I$ với $w$ nằm trong, và $S(w)$ giao hoán với $A$ như trong phần 1. Vậy thu hẹp của $S(w)$ lên $\mathcal{H}_1$ là nghịch đảo của $w - A_1$ với $w$ nằm ngoài $\Gamma$, và thu hẹp của $-S(w)$ lên $\mathcal{H}_2$ là nghịch đảo của $w - A_2$ với $w$ nằm trong. Dịch $\Gamma$ trong hình vành khăn, ta xét được cả các điểm của $\Gamma$. Vậy $\sigma(A_1) \subset D$ và $\sigma(A_2) \cap D = \emptyset$. Vì $w - A$ khả nghịch đúng khi $w - A_1$ và $w - A_2$ đều khả nghịch, $\sigma(A) = \sigma(A_1) \cup \sigma(A_2)$, từ đó $\sigma(A_1) = \sigma_{in}$ và $\sigma(A_2) = \sigma_{out}$. Nếu $\sigma_{in} = \emptyset$ thì $R$ giải tích trên một lân cận của đĩa đóng, và $P = 0$ theo định lý Cauchy.

*Phần 3.* Theo @prop:spub-integral, $\langle x, R(z) x \rangle = \int (z - t)^{-1} \, d\mu_x(t)$, và $|z - t| \ge \operatorname{dist}(\Gamma, \sigma(A)) > 0$ với $z \in \Gamma$ và $t \in \sigma(A)$, là nơi $\mu_x$ tập trung. Theo định lý Fubini và công thức tích phân Cauchy (@thm:cif-integral-formula),
$$ \langle x, P x \rangle = \int \frac{1}{2\pi i} \oint_\Gamma \frac{dz}{z - t} \, d\mu_x(t) = \int \chi_D(t) \, d\mu_x(t) = \langle x, E(D \cap \mathbb{R}) x \rangle . $$
Theo đẳng thức phân cực, $P = E(D \cap \mathbb{R})$. Nếu $\sigma_{in} = \{ \lambda \}$ thì $E(D \cap \mathbb{R}) = E(\{ \lambda \})$, là phép chiếu lên $\ker(A - \lambda)$ theo @prop:spub-spectrum-support.
:::

::: figure fig:krel-riesz {fig=n12-krel-riesz width=0.95}
(a) Một toán tử tự liên hợp với phổ $\{ -1 \} \cup [1, 3]$ và đường tròn $\Gamma$ bán kính $\frac12$ quanh trị riêng cô lập $-1$. Ở đây $P_\Gamma$ chiếu lên không gian riêng của $-1$. (b) Các trị riêng của $A + \beta K$ theo $\beta$, với $A = \operatorname{diag}(-1, 1, 1.5, 2, 2.5, 3)$ và ma trận đối xứng $K$ cỡ $6 \times 6$ có mọi phần tử bằng $\frac16$, nên $\lVert K \rVert = 1$. Dải tô màu là phần thực của đĩa bên trong $\Gamma$. Mỗi trị riêng dịch chuyển không quá $\lVert \beta K \rVert = \beta$, nên với $\beta < \frac12$ dải này chứa đúng một trị riêng.
:::

## Tính ổn định của các trị riêng cô lập

Cho $A$ đóng với $i \in \rho(A)$, và đặt $W(z) = I + (z - i) R(i)$. Vì $(z - A) R(i) = W(z)$ trên $\mathcal{H}$ và $R(i)$ giao hoán với $W(z)$, ta kiểm tra được rằng $z \in \rho(A)$ khi và chỉ khi $W(z)$ khả nghịch, và khi đó
$$ R(z) = R(i) \, W(z)^{-1} . $$ {#eq:krel-resolvent-at-i}

::: theorem thm:krel-stability (Tính ổn định của các trị riêng cô lập)
Cho $A_n$ và $A$ tự liên hợp với $\lVert (A_n - i)^{-1} - (A - i)^{-1} \rVert \to 0$. Cho $\lambda$ là một điểm cô lập của $\sigma(A)$, đồng thời là một trị riêng có bội $m < \infty$, và cho $\varepsilon > 0$ với $\sigma(A) \cap [\lambda - \varepsilon, \lambda + \varepsilon] = \{ \lambda \}$. Khi đó, với mọi $n$ đủ lớn, $\sigma(A_n) \cap (\lambda - \varepsilon, \lambda + \varepsilon)$ gồm các trị riêng có tổng các bội bằng $m$, và các trị riêng này dần tới $\lambda$.
:::

::: proof
Gọi $\Gamma$ là đường tròn $|z - \lambda| = \varepsilon$, nằm trong $\rho(A)$, và gọi $R_n$ và $W_n$ là các hàm tương ứng với $A_n$. Trên tập compact $\Gamma$, $W(z)$ khả nghịch và liên tục, nên $\lVert W(z)^{-1} \rVert \le M$. Vì $\lVert W_n(z) - W(z) \rVert \le |z - i| \lVert R_n(i) - R(i) \rVert \to 0$ đều trên $\Gamma$, chuỗi Neumann cho thấy $W_n(z)$ khả nghịch với $n$ đủ lớn, với $W_n(z)^{-1} \to W(z)^{-1}$ đều trên $\Gamma$. Theo @eq:krel-resolvent-at-i, $\Gamma \subset \rho(A_n)$ và $R_n(z) \to R(z)$ đều trên $\Gamma$. Vậy các phép chiếu Riesz thỏa $\lVert P_n - P \rVert \to 0$.

Nếu hai phép chiếu $P_n$ và $P$ có $\lVert P_n - P \rVert < 1$ thì các ảnh của chúng có cùng số chiều. Thật vậy, nếu $\dim \operatorname{ran} P_n > \dim \operatorname{ran} P$ thì thu hẹp của $P$ lên $\operatorname{ran} P_n$ có hạt nhân khác $0$, và một vectơ đơn vị $x$ trong đó có $\lVert (P_n - P) x \rVert = \lVert x \rVert = 1$; trường hợp còn lại cũng như vậy khi đổi vai trò. Theo phần 3 của @prop:krel-riesz-projection, $\dim \operatorname{ran} P = m$, nên $\dim \operatorname{ran} P_n = m$ với $n$ đủ lớn. Theo phần 2, $\sigma(A_n) \cap (\lambda - \varepsilon, \lambda + \varepsilon)$ là phổ của $A_n$ trên không gian $m$ chiều $\operatorname{ran} P_n$, nên nó gồm các trị riêng có tổng các bội bằng $m$. Lấy $\varepsilon$ nhỏ hơn, ta thấy chúng dần tới $\lambda$.
:::

::: check chk:krel-riesz
1. Cho $A = \operatorname{diag}(1, 2, 5)$ và $\Gamma$ là đường tròn $|z - 1| = 2$. Tính $P_\Gamma$ từ @eq:krel-riesz.
2. Cho $A_n = A + \frac1n K$ với $K$ bị chặn và đối xứng. Chứng minh rằng $\lVert (A_n - i)^{-1} - (A - i)^{-1} \rVert \le \frac1n \lVert K \rVert$.
:::
