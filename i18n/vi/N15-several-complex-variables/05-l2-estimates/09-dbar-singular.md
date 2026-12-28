---
title: "Mọi trọng đa điều hòa dưới, và các nghiệm trơn"
source: content/N15-several-complex-variables/05-l2-estimates/09-dbar-singular.md
source_hash: "e6d8b412"
translator: agent
reviewed_by: ""
---

Cho đến đây trọng là hàm trơn. Để áp dụng, ta muốn có các trọng với cực điểm, chẳng hạn $\log \lvert z \rvert^2$, vì chúng buộc nghiệm phải bằng 0 tại một điểm.

## Các trọng không trơn

::: theorem thm:dbar-singular (Mọi trọng đa điều hòa dưới) {lean="none: thư viện không có định lý này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở giả lồi và $\varphi \in \operatorname{PSH}(\Omega)$. Cho $f$ là một dạng kiểu $(0, 1)$ có hệ số đo được trên $\Omega$ sao cho $I = \int_\Omega \lvert f \rvert^2 e^{-\varphi} \, d\lambda < \infty$ và $\bar\partial f = 0$ theo nghĩa phân bố. Khi đó tồn tại $u \in L^2_{\mathrm{loc}}(\Omega)$ sao cho $\bar\partial u = f$ theo nghĩa phân bố và
$$ \int_\Omega \frac{\lvert u \rvert^2 \, e^{-\varphi}}{(1 + \lvert z \rvert^2)^2} \, d\lambda \le \frac12 \int_\Omega \lvert f \rvert^2 e^{-\varphi} \, d\lambda . $$ {#eq:dbar-singular}
:::

Tại các điểm có $\varphi = -\infty$, ta đặt $e^{-\varphi} = \infty$ và $0 \cdot \infty = 0$. Trên mỗi tập compact, một hàm nửa liên tục trên thì bị chặn trên. Vậy trên các tập đó $e^{-\varphi}$ có một cận dưới dương, và $f$ có các hệ số thuộc $L^2_{\mathrm{loc}}(\Omega)$.

::: proof
*Các thành phần.* Nếu $\varphi = -\infty$ trên một thành phần của $\Omega$ thì $f = 0$ hầu khắp nơi trên thành phần đó, và ta lấy $u = 0$ trên đó. Hợp của các thành phần còn lại là giả lồi theo phần 1 của @prop:plsh-operations. Vậy ta có thể giả sử rằng trên mỗi thành phần, $\varphi$ không đồng nhất bằng $-\infty$.

*Trọng bổ sung.* Đặt $\sigma = \log(1 + \lvert z \rvert^2)$. Khi đó $\bar\partial_k \sigma = z_k / (1 + \lvert z \rvert^2)$ và
$$ L_\sigma(z; w) = \frac{(1 + \lvert z \rvert^2) \lvert w \rvert^2 - \lvert \langle w, z \rangle \rvert^2}{(1 + \lvert z \rvert^2)^2} \ge \frac{\lvert w \rvert^2}{(1 + \lvert z \rvert^2)^2} , $$ {#eq:dbar-sigma}
vì $\lvert \langle w, z \rangle \rvert^2 \le \lvert w \rvert^2 \lvert z \rvert^2$.

*Các trọng trơn trên các tập nhỏ hơn.* Gọi $p$ là hàm của @thm:plsh-exhaustion và đặt $\Omega_m = \{ p < m \}$. Tập này là giả lồi theo phần 5 của @prop:plsh-operations, và bao đóng của tập này trong $\Omega$ là compact. Gọi $\varphi_\varepsilon$ là hàm đã làm trơn trong phần 4 của @prop:plsh-calculus. Với $\varepsilon$ đủ nhỏ, hàm này trơn và đa điều hòa dưới trên một lân cận của $\{ p \le m \}$. Tại mỗi điểm, hàm này giảm dần về $\varphi$ khi $\varepsilon \to 0$. Với mỗi $m$, ta chọn $\varepsilon_m$ đủ nhỏ, sao cho $\varepsilon_1 > \varepsilon_2 > \ldots \to 0$, và áp dụng @thm:dbar-hormander trên $\Omega_m$ với trọng $\varphi_{\varepsilon_m} + 2 \sigma$. Theo @eq:dbar-sigma, dạng Levi của trọng này không nhỏ hơn $2 \lvert w \rvert^2 / (1 + \lvert z \rvert^2)^2$. Vậy @lem:dbar-levi-norm cho ta $\lvert f \rvert_{\varphi_{\varepsilon_m} + 2\sigma}^2 \le \frac12 (1 + \lvert z \rvert^2)^2 \lvert f \rvert^2$. Vì $e^{-2\sigma} = (1 + \lvert z \rvert^2)^{-2}$, tồn tại $u_m$ trên $\Omega_m$ sao cho $\bar\partial u_m = f$ và
$$ \int_{\Omega_m} \lvert u_m \rvert^2 e^{-\varphi_{\varepsilon_m} - 2\sigma} \, d\lambda \le \frac12 \int_{\Omega_m} \lvert f \rvert^2 e^{-\varphi_{\varepsilon_m}} \, d\lambda \le \frac{I}{2} . $$
Bước cuối cùng dùng $\varphi_{\varepsilon_m} \ge \varphi$.

*Giới hạn.* Cố định $b \in \mathbb{N}$ và $l \ge b$. Với $m \ge l$, ta có $\varphi_{\varepsilon_m} \le \varphi_{\varepsilon_l}$ trên $\Omega_b$. Vậy
$$ \int_{\Omega_b} \lvert u_m \rvert^2 e^{-\varphi_{\varepsilon_l} - 2\sigma} \, d\lambda \le \frac{I}{2} \qquad \text{với } m \ge l . $$ {#eq:dbar-fixed-weight}
Trên $\Omega_b$, trọng $\varphi_{\varepsilon_l} + 2\sigma$ bị chặn. Như trong bước 4 của chứng minh @thm:dbar-hormander, một dãy đường chéo hội tụ yếu trong $L^2(\Omega_b)$ với mọi $b$, và giới hạn $u$ của dãy này thỏa mãn $\bar\partial u = f$. Theo @cor:wtop-lower-semicontinuous, hàm $u$ thỏa mãn cận của @eq:dbar-fixed-weight với mỗi $l \ge b$. Bây giờ cho $l \to \infty$ với $b$ cố định: $e^{-\varphi_{\varepsilon_l}}$ tăng dần đến $e^{-\varphi}$, và ta dùng @thm:mct-monotone. Sau đó cho $b \to \infty$.
:::

@thm:dbar-higher cũng đúng nếu $\varphi - c \lvert z \rvert^2$ là đa điều hòa dưới và không trơn, với cùng chứng minh: làm trơn $v = \varphi - c \lvert z \rvert^2$, dùng các trọng $v_{\varepsilon_m} + c \lvert z \rvert^2$ trên $\Omega_m$, và bỏ $\sigma$ đi.

## Các nghiệm trơn

::: lemma lem:dbar-weyl (Các phân bố thỏa mãn $\bar\partial u = 0$) {lean="none: thư viện không có bổ đề này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở, và cho $u$ là một phân bố trên $\Omega$ thỏa mãn $\bar\partial_j u = 0$ với $j = 1, \ldots, n$. Khi đó tồn tại $h \in \mathcal{O}(\Omega)$ sao cho $\langle u, \beta \rangle = \int_\Omega h \beta \, d\lambda$ với mọi $\beta \in C^\infty_c(\Omega)$.
:::

::: proof
Cho $\kappa$ là một hàm làm trơn chỉ phụ thuộc vào $\lvert z \rvert$, và gọi $\Omega^\varepsilon$ là tập các điểm $z \in \Omega$ sao cho hình cầu đóng tâm $z$ bán kính $\varepsilon$ là tập con của $\Omega$. Với $z \in \Omega^\varepsilon$, ta đặt $u_\varepsilon(z) = \langle u, \kappa_\varepsilon(z - \cdot) \rangle$. Như trong chứng minh của @prop:lcvx-solve, hàm $u_\varepsilon$ trơn và các đạo hàm được chuyển sang hàm thử. Vậy
$$ \bar\partial_j u_\varepsilon(z) = \langle u, (\bar\partial_j \kappa_\varepsilon)(z - \cdot) \rangle = \langle \bar\partial_j u, \kappa_\varepsilon(z - \cdot) \rangle = 0 , $$
và $u_\varepsilon$ là hàm chỉnh hình.

*Một công thức.* Nếu $\beta$ có giá trong $\Omega^\varepsilon$ thì
$$ \int u_\varepsilon \, \beta \, d\lambda = \langle u, \kappa_\varepsilon * \beta \rangle . $$ {#eq:dbar-smear}
Các tổng Riemann của $\int \kappa_\varepsilon(z - \cdot) \beta(z) \, d\lambda(z)$ có giá trong một tập con compact chung của $\Omega$. Các tổng này hội tụ đều cùng với mọi đạo hàm, và $\kappa_\varepsilon$ là hàm chẵn.

*Tính độc lập với $\varepsilon$.* Cho $\beta$ có giá compact trong $\Omega^{\varepsilon + \delta}$. Ta dùng @eq:dbar-smear cho $u_\varepsilon$ và $\kappa_\delta * \beta$, rồi dùng lại sau khi đổi chỗ $\varepsilon$ và $\delta$:
$$ \int (\kappa_\delta * u_\varepsilon) \, \beta \, d\lambda = \langle u, \kappa_\varepsilon * \kappa_\delta * \beta \rangle = \int (\kappa_\varepsilon * u_\delta) \, \beta \, d\lambda . $$
Vậy $\kappa_\delta * u_\varepsilon = \kappa_\varepsilon * u_\delta$ trên $\Omega^{\varepsilon + \delta}$. Một hàm chỉnh hình thì không thay đổi: $\kappa_\delta * u_\varepsilon = u_\varepsilon$. Đây là chứng minh phần 1 của @prop:hsev-mean với thừa số $\kappa_\delta$ dưới dấu tích phân, là thừa số không đổi trên các đường tròn quanh tâm. Vậy $u_\varepsilon = u_\delta$ trên $\Omega^{\varepsilon + \delta}$. Gọi $h(z)$ là giá trị chung của mọi $u_\varepsilon(z)$ với $\varepsilon$ nhỏ hơn một nửa khoảng cách từ $z$ đến biên. Khi đó $h \in \mathcal{O}(\Omega)$. Khi $\varepsilon \to 0$, vế phải của @eq:dbar-smear dần đến $\langle u, \beta \rangle$ theo phần 2 của @thm:lcvx-mollifier-density.
:::

::: theorem thm:dbar-smooth (Các nghiệm trơn) {lean="none: thư viện không có định lý này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở, và cho $f$ là một dạng kiểu $(0, 1)$ có hệ số trong $C^\infty(\Omega)$ và thỏa mãn $\bar\partial f = 0$.

1. Mỗi phân bố $u$ trên $\Omega$ thỏa mãn $\bar\partial u = f$ đều là một hàm thuộc $C^\infty(\Omega)$.
2. Nếu $\Omega$ là giả lồi thì tồn tại $u \in C^\infty(\Omega)$ sao cho $\bar\partial u = f$.
3. Nếu $\Omega$ là giả lồi, $\varphi \in \operatorname{PSH}(\Omega)$ và $\int_\Omega \lvert f \rvert^2 e^{-\varphi} \, d\lambda < \infty$, thì tồn tại $u \in C^\infty(\Omega)$ sao cho $\bar\partial u = f$ và cận @eq:dbar-singular đúng.
:::

::: proof
*Phần 1.* Cho $P$ là một đa đĩa thỏa mãn $\overline P \subset \Omega$. Theo @cor:hart-polydisc, tồn tại $v \in C^\infty(P)$ sao cho $\bar\partial v = f$ trên $P$. Phân bố $u - v$ trên $P$ thỏa mãn giả thiết của @lem:dbar-weyl, nên $u = v + h$ với $h \in \mathcal{O}(P)$, và $u$ trơn trên $P$. Trên giao của hai đa đĩa, hai hàm trơn trùng nhau theo @prop:lcvx-function-determined.

*Phần 3.* Hàm $u$ của @thm:dbar-singular là trơn theo phần 1, sau khi thay đổi trên một tập có độ đo 0. Sự thay đổi này không làm thay đổi tích phân.

*Phần 2.* Gọi $p$ là hàm của @thm:plsh-exhaustion, và gọi $A_m$ là tích phân của $\lvert f \rvert^2$ trên $\{ m - 1 \le p < m \}$. Chọn một hàm lồi, tăng $\chi \in C^\infty(\mathbb{R})$ sao cho $\chi \ge 0$ và $\chi(t) \ge \log(2^m (1 + A_m))$ với $t \ge m - 1 \ge 0$. Khi đó $\int_\Omega \lvert f \rvert^2 e^{-\chi(p)} \, d\lambda \le \int_{\{ p < 0 \}} \lvert f \rvert^2 \, d\lambda + \sum_{m \ge 1} 2^{-m} < \infty$. Theo phần 3 của @prop:plsh-calculus, $\chi(p)$ là đa điều hòa dưới, và ta dùng phần 3 của định lý với $\varphi = \chi(p)$.
:::

## Giá trị tại một điểm

::: lemma lem:dbar-vanish (Một không điểm do trọng tạo ra) {lean="none: thư viện không có bổ đề này"}
Cho $U \subseteq \mathbb{C}^n$ là một lân cận của $a$, và cho $\varphi \colon U \to [-\infty, \infty)$ là một hàm đo được thỏa mãn $\int_V e^{-\varphi} \, d\lambda = \infty$ với mỗi lân cận $V \subseteq U$ của $a$. Cho $u$ là một hàm liên tục trên $U$ thỏa mãn $\int_U \lvert u \rvert^2 e^{-\varphi} \, d\lambda < \infty$. Khi đó $u(a) = 0$.

Hàm $\varphi = 2n \log \lvert z - a \rvert$ thỏa mãn giả thiết.
:::

::: proof
Nếu $u(a) \ne 0$ thì tồn tại một lân cận $V$ của $a$ sao cho $\lvert u \rvert \ge \frac12 \lvert u(a) \rvert$ trên $V$. Khi đó $\int_V e^{-\varphi} \, d\lambda \le 4 \lvert u(a) \rvert^{-2} \int_V \lvert u \rvert^2 e^{-\varphi} \, d\lambda < \infty$, mâu thuẫn.

Với $\varphi = 2n \log \lvert z - a \rvert$, ta có $e^{-\varphi} = \lvert z - a \rvert^{-2n}$. Trong tọa độ cực của $\mathbb{R}^{2n}$, theo @thm:cvar-polar, tích phân trên một hình cầu bán kính $r$ bằng $c \int_0^r \varrho^{-2n} \varrho^{2n-1} \, d\varrho = \infty$ với $c > 0$.
:::

::: example ex:dbar-pole (Một cực điểm tại 0)
Cho $\Omega = \Delta$, $\varphi = \log \lvert z \rvert^2$ và $f = \bar z \, d\bar z$. Khi đó $\int_\Delta \lvert f \rvert^2 e^{-\varphi} \, d\lambda = \int_\Delta 1 \, d\lambda = \pi$. Mọi nghiệm đều có dạng $\frac12 \bar z^2 + h$ với $h$ chỉnh hình. Hàm của @thm:dbar-singular có tích phân hữu hạn với thừa số $\lvert z \rvert^{-2}$, nên $h(0) = 0$. Trong @fig:dbar-pole, nghiệm $\frac12 \bar z^2 + \frac14$ không được phép.

Với $f = d\bar z$, vế phải của @eq:dbar-singular là $\frac12 \int_\Delta \lvert z \rvert^{-2} \, d\lambda = \infty$, và định lý không nói gì. Nhưng nghiệm $\bar z$ bằng 0 tại 0, và $\int_\Delta \lvert \bar z \rvert^2 e^{-\varphi} \, d\lambda = \pi$. Vậy vế phải hữu hạn là một điều kiện đủ, không phải là điều kiện cần.
:::

::: figure fig:dbar-pole {fig=n15-dbar-pole width=0.95 panels=2}
Trên trục thực. Bên trái: trọng $\log \lvert z \rvert^2$ và thừa số $e^{-\varphi} = \lvert z \rvert^{-2}$. Bên phải: các nghiệm $\frac12 \bar z^2$ và $\frac12 \bar z^2 + \frac14$ của $\bar\partial u = \bar z \, d\bar z$.
:::

Đây là cách xây dựng các hàm có giá trị cho trước. Cho $\chi$ là một hàm trơn có giá compact và bằng 1 ở gần $a$, và cho $\bar\partial u = \bar\partial \chi$ với một trọng có cực điểm tại $a$. Khi đó $F = \chi - u$ là hàm chỉnh hình và $F(a) = 1$. @exr:dbar-entire-value và Chương 6 dùng cách này.

## Khi không có tính giả lồi

::: example ex:dbar-shell (Định lý không đúng trên một vỏ cầu)
Cho $D = \{ (z, w) \in \mathbb{C}^2 : \frac12 < \lvert (z, w) \rvert < 1 \}$ và $N = \lvert z \rvert^2 + \lvert w \rvert^2$. Ta lấy dạng $f = (\bar z \, d\bar w - \bar w \, d\bar z) / N^2$ của @eq:hart-form. Dạng này trơn và đóng trên $D$, và $\lvert f \rvert^2 = N^{-3} < 64$. Vậy với $\varphi = \lvert z \rvert^2 + \lvert w \rvert^2$, vế phải của @eq:dbar-hormander hữu hạn.

Nhưng không có $u \in L^2_{\mathrm{loc}}(D)$ nào thỏa mãn $\bar\partial u = f$. Theo phần 1 của @thm:dbar-smooth, một hàm $u$ như vậy phải trơn. Theo @eq:hart-first, hàm $h = z u - \bar w / N$ chỉnh hình trên $D$. Theo @thm:hart-extension, hàm này thác triển được thành một hàm chỉnh hình trên hình cầu. Vậy $w \mapsto h(0, w)$ chỉnh hình với $\lvert w \rvert < 1$, và tích phân của hàm này trên đường tròn $\lvert w \rvert = \frac34$ bằng 0. Nhưng $h(0, w) = - \frac1w$ trên đường tròn này, và tích phân bằng $- 2\pi i$.
:::

Vậy các định lý cần một giả thiết về $\Omega$, và $D$ không giả lồi.

::: check chk:dbar-singular
1. Với những số thực $s$ nào thì $\varphi = s \log \lvert z \rvert^2$ trên $\Delta$ buộc $u(0) = 0$ đối với mỗi hàm liên tục $u$ thỏa mãn $\int_\Delta \lvert u \rvert^2 e^{-\varphi} \, d\lambda < \infty$?
2. Cho $\Omega = \mathbb{C}$, $\varphi = 0$ và $f = g \, d\bar z$ với $g \in C^\infty_c(\mathbb{C})$. @thm:dbar-smooth cho ta kết quả gì? Nghiệm có nhất thiết có giá compact không?
3. Trong chứng minh của @thm:dbar-singular, vì sao ta không thể dùng ngay @cor:wtop-lower-semicontinuous với trọng $\varphi$?
:::
