---
title: "Hơn L² một chút"
source: content/N11-elliptic-equations/07-lp-estimates/08-ecz-meyers.md
source_hash: "ac56ff5a"
translator: agent
reviewed_by: ""
---

## Thu thêm mà không mất gì

Bây giờ giả sử các hệ số chỉ bị chặn và đo được, và cho $u \in H^1(U)$ là một nghiệm yếu của $-\operatorname{div}(A \nabla u) = f$. Đóng băng là vô ích: có thể $A$ không gần một hằng số trên bất cứ hình cầu nào. Định nghĩa cho ta $\nabla u \in L^2$, và chỉ có thế. Đến đây đã hết chưa?

Chưa. Hai bất đẳng thức của các Chương 2 và 4 kết hợp với nhau. Bất đẳng thức Caccioppoli chặn trung bình của $|\nabla u|^2$ trên một hình cầu theo trung bình của $|u - m|^2$ trên một hình cầu lớn hơn. Bất đẳng thức Sobolev-Poincaré chặn đại lượng này theo một trung bình của $|\nabla u|^s$ với một số mũ $s < 2$. Vậy trung bình với số mũ *lớn hơn* bị chặn theo trung bình với số mũ *nhỏ hơn*. Bất đẳng thức Hölder đi theo chiều kia, với mọi hàm. Vậy đây là một **bất đẳng thức Hölder ngược**. Ít hàm thỏa mãn nó trên mọi hình cầu, và các hàm đó tốt hơn vẻ ngoài của chúng.

::: example ex:ecz-reverse-power (Các lũy thừa)
Lấy $g(x) = |x|^{-a}$ trên $\mathbb{R}^n$ với $a > 0$, và cho $q > 1$. Nếu $aq < n$, thì với mọi hình cầu $B_r$ quanh $0$,
$$ \Big( \frac{1}{|B_r|} \int_{B_r} g^q \, dx \Big)^{1/q} = \Big( \frac{n}{n - aq} \Big)^{1/q} r^{-a} = \Big( \frac{n}{n - aq} \Big)^{1/q} \, \frac{n - a}{n} \cdot \frac{1}{|B_r|} \int_{B_r} g \, dx . $$ {#eq:ecz-reverse-power}
Với các hình cầu khác cũng có một cận như vậy (@exr:ecz-reverse-power). Hàm này không thuộc $L^{n/a}(B_1)$, nhưng nó thuộc $L^\sigma(B_1)$ với mọi số mũ $\sigma < \frac na$, và $q$ nhỏ hơn $\frac na$. Luôn còn chỗ để tăng $q$ một chút. Nếu số mũ $q$ tăng tới $\frac na$, thì hằng số tiến tới vô cực.
:::

**Bổ đề Gehring** nói rằng với một hàm tổng quát cũng còn chỗ như vậy.

::: lemma lem:ecz-gehring (Bổ đề Gehring)
Cho $q > 1$ và $M \ge 1$. Tồn tại $\varepsilon_0 > 0$ và $C$ chỉ phụ thuộc vào $n$, $q$ và $M$ với tính chất sau. Cho $g, h \in L^q(B_1)$ không âm, và giả sử với mỗi hình cầu $B_{2r}(x) \subset B_1$,
$$ \frac{1}{|B_r|} \int_{B_r(x)} g^q \, dy \le M \Big( \frac{1}{|B_{2r}|} \int_{B_{2r}(x)} g \, dy \Big)^q + \frac{1}{|B_{2r}|} \int_{B_{2r}(x)} h^q \, dy . $$ {#eq:ecz-reverse}
Khi đó với $0 < \varepsilon \le \varepsilon_0$,
$$ \lVert g \rVert_{L^{q+\varepsilon}(B_{1/2})} \le C \big( \lVert g \rVert_{L^q(B_1)} + \lVert h \rVert_{L^{q+\varepsilon}(B_1)} \big) . $$ {#eq:ecz-gehring}
:::

::: proof
Cho $\frac12 \le \rho < \sigma \le \frac34$ và đặt $R = \sigma - \rho$. Đặt $\lambda_0 = \big( \frac{20}{R} \big)^{n/q} \big( \frac{1}{|B_1|} \int_{B_1} g^q \, dx \big)^{1/q}$. Với $x \in B_\rho$ và $\frac{R}{20} \le r \le \frac R2$, trung bình của $g^q$ trên $B_r(x)$ không vượt quá $\lambda_0^q$. Ta ký hiệu $\{ g > \lambda \}$ là tập các điểm của $B_1$ mà tại đó $g > \lambda$.

*Bước 1: so sánh các tập mức.* Ta chứng tỏ rằng với $\lambda > \lambda_0$,
$$ \int_{B_\rho \cap \{ g > \lambda \}} g^q \, dx \le C \lambda^{q-1} \int_{B_\sigma \cap \{ g > \eta\lambda \}} g \, dx + C \int_{B_\sigma \cap \{ h > \lambda/8 \}} h^q \, dx , \qquad \eta = \frac{1}{4 M^{1/q}} . $$ {#eq:ecz-levels}
Cho $x \in B_\rho$ là một điểm Lebesgue của $g^q$ với $g(x) > \lambda$. Trung bình của $g^q$ trên $B_r(x)$ liên tục theo $r$, lớn hơn $\lambda^q$ khi $r$ nhỏ, và nhỏ hơn $\lambda^q$ khi $r = \frac{R}{20}$. Gọi $r_x$ là số $r \le \frac{R}{20}$ lớn nhất mà với nó trung bình này bằng $\lambda^q$. Với $r_x \le r \le \frac R2$, trung bình không vượt quá $\lambda^q$. Theo bổ đề Vitali (@thm:ldiff-vitali-lemma), tồn tại đếm được hình cầu rời nhau $B_{2 r_k}(x_k)$ thuộc loại này với $r_k = r_{x_k}$, sao cho các hình cầu $B_{10 r_k}(x_k)$ phủ hầu hết $B_\rho \cap \{ g > \lambda \}$. Vì $10 r_k \le \frac R2$,
$$ \int_{B_\rho \cap \{ g > \lambda \}} g^q \, dx \le \sum_k \int_{B_{10 r_k}(x_k)} g^q \, dx \le \sum_k |B_{10 r_k}| \, \lambda^q = 5^n \sum_k |B_{2 r_k}| \, \lambda^q . $$ {#eq:ecz-vitali-sum}
Đặt $D_k = B_{2 r_k}(x_k)$. Hình cầu này nằm trong $B_\sigma$. Trung bình của $g^q$ trên $B_{r_k}(x_k)$ là $\lambda^q$. Vậy @eq:ecz-reverse cho ta
$$ \lambda \le M^{1/q} \, \frac{1}{|D_k|} \int_{D_k} g \, dx + \Big( \frac{1}{|D_k|} \int_{D_k} h^q \, dx \Big)^{1/q} . $$
Nếu số hạng cuối không vượt quá $\frac\lambda4$, tách tích phân của $g$ ở mức $\eta\lambda$. Phần với $g \le \eta\lambda$ đóng góp không quá $M^{1/q} \eta \lambda = \frac\lambda4$. Vậy $\frac\lambda2 |D_k| \le M^{1/q} \int_{D_k \cap \{ g > \eta\lambda \}} g \, dx$. Nếu số hạng cuối lớn hơn $\frac\lambda4$, thì $\big( \frac\lambda4 \big)^q |D_k| \le \int_{D_k} h^q \, dx$, và phần với $h \le \frac\lambda8$ đóng góp không quá một nửa vế trái. Trong cả hai trường hợp,
$$ |D_k| \, \lambda^q \le C \lambda^{q-1} \int_{D_k \cap \{ g > \eta\lambda \}} g \, dx + C \int_{D_k \cap \{ h > \lambda/8 \}} h^q \, dx . $$
Các $D_k$ là những tập con rời nhau của $B_\sigma$. Lấy tổng theo $k$ và dùng @eq:ecz-vitali-sum.

*Bước 2: lấy tích phân theo các mức.* Cho $N > \lambda_0$ và $0 < \varepsilon \le 1$, và đặt $g_N = \min(g, N)$. Vì $g_N^\varepsilon \le \lambda_0^\varepsilon + \int_{\lambda_0}^{N} \varepsilon \lambda^{\varepsilon-1} \, 1_{\{ g > \lambda \}} \, d\lambda$,
$$ \int_{B_\rho} g^q g_N^\varepsilon \, dx \le \lambda_0^\varepsilon \int_{B_1} g^q \, dx + \varepsilon \int_{\lambda_0}^N \lambda^{\varepsilon-1} \int_{B_\rho \cap \{ g > \lambda \}} g^q \, dx \, d\lambda . $$
Thay @eq:ecz-levels vào và đổi thứ tự các tích phân. Phần chứa $g$ không vượt quá
$$ C \varepsilon \int_{B_\sigma} g \int_0^{\min(g/\eta, N)} \lambda^{q + \varepsilon - 2} \, d\lambda \, dx \le \frac{C \varepsilon}{q - 1} \int_{B_\sigma} g \, \Big( \frac{g_N}{\eta} \Big)^{q + \varepsilon - 1} dx \le C_1 \varepsilon \int_{B_\sigma} g^q g_N^\varepsilon \, dx . $$
Ở đây $C_1$ chỉ phụ thuộc vào $n$, $q$ và $M$. Phần chứa $h$ không vượt quá $C \int_{B_1} h^{q+\varepsilon} \, dx$.

*Bước 3: hấp thụ.* Đặt $\varepsilon_0 = \min \big( 1, \frac{1}{2 C_1} \big)$ và cho $\varepsilon \le \varepsilon_0$. Hàm $H(\rho) = \int_{B_\rho} g^q g_N^\varepsilon \, dx$ hữu hạn và thỏa mãn
$$ H(\rho) \le \frac12 H(\sigma) + C (\sigma - \rho)^{-n/q} \Big( \int_{B_1} g^q \, dx \Big)^{1 + \varepsilon/q} + C \int_{B_1} h^{q+\varepsilon} \, dx $$
khi $N$ đủ lớn. Ở đây ta đã dùng $\sigma - \rho < 1$ và $\varepsilon \le 1$, để số mũ không phụ thuộc vào $\varepsilon$. Nếu $N$ không đủ lớn với một cặp $\rho$, $\sigma$, tức là $N \le \lambda_0$, thì $g_N \le \lambda_0$ và bất đẳng thức đúng khi không có số hạng thứ nhất. Theo @lem:esc-absorb, $H(\frac12)$ bị chặn bởi hai số hạng cuối với $\sigma - \rho$ được thay bằng $1$. Cận này không phụ thuộc vào $N$. Cho $N \to \infty$ và lấy căn bậc $q + \varepsilon$.
:::

## Định lý Meyers

::: theorem thm:ecz-meyers (Định lý Meyers)
Tồn tại $p_0 > 2$ và $C$ chỉ phụ thuộc vào $n$, $a_0$ và $a_1$ với tính chất sau. Cho $A$ thỏa mãn @eq:ewk-elliptic trên một hình cầu $B_R = B_R(x_0)$, cho $2 \le p \le p_0$ và $f \in L^p(B_R)$, và cho $u \in H^1(B_R)$ là một nghiệm yếu của $-\operatorname{div}(A \nabla u) = f$ trong $B_R$. Khi đó $\nabla u \in L^p(B_{R/2})$ và
$$ \Big( \frac{1}{|B_{R/2}|} \int_{B_{R/2}} |\nabla u|^p \, dx \Big)^{1/p} \le C \Big( \frac{1}{|B_R|} \int_{B_R} |\nabla u|^2 \, dx \Big)^{1/2} + C R \, \Big( \frac{1}{|B_R|} \int_{B_R} |f|^p \, dx \Big)^{1/p} . $$ {#eq:ecz-meyers}
:::

Phần thu được $p_0 - 2$ trong **định lý Meyers** có thể nhỏ, nhưng nó không phụ thuộc vào $u$ hay vào hình thái của $A$.

::: proof
Đặt $\tilde u(x) = \frac1R u(x_0 + Rx)$ và $\tilde f(x) = R f(x_0 + Rx)$. Khi đó $\nabla \tilde u(x) = \nabla u(x_0 + Rx)$, và ta có thể giả sử rằng $B_R = B_1$.

Cho $B_{2r}(x) \subset B_1$, và gọi $m$ là trung bình của $u$ trên $B_{2r}(x)$. Theo @prop:edq-caccioppoli với các bán kính $r$ và $2r$,
$$ \int_{B_r(x)} |\nabla u|^2 \, dy \le \frac{C}{r^2} \int_{B_{2r}(x)} |u - m|^2 \, dy + r^2 \int_{B_{2r}(x)} f^2 \, dy . $$
Đặt $s = \frac{2n}{n+2}$. Khi đó $1 \le s < 2$, $s < n$ và $s^* = 2$. Theo @cor:esm-sobolev-poincare,
$$ \frac{C}{r^2} \int_{B_{2r}(x)} |u - m|^2 \, dy \le \frac{C}{r^2} \Big( \int_{B_{2r}(x)} |\nabla u|^s \, dy \Big)^{2/s} . $$
Chia cho $|B_r|$. Vì $\frac{2n}{s} = n + 2$, các lũy thừa của $r$ triệt tiêu nhau. Vì $r \le 1$, ta cũng có thể bỏ thừa số $r^2$, và ta có thể lấy $M \ge 1$. Vậy
$$ \frac{1}{|B_r|} \int_{B_r(x)} |\nabla u|^2 \, dy \le M \Big( \frac{1}{|B_{2r}|} \int_{B_{2r}(x)} |\nabla u|^s \, dy \Big)^{2/s} + \frac{2^n}{|B_{2r}|} \int_{B_{2r}(x)} f^2 \, dy . $$ {#eq:ecz-meyers-reverse}
Đây là @eq:ecz-reverse với $g = |\nabla u|^s$, $q = \frac2s > 1$ và $h = (2^n f^2)^{1/q}$. Theo @lem:ecz-gehring, $g \in L^{q+\varepsilon}(B_{1/2})$ với $\varepsilon \le \varepsilon_0$, nếu $h \in L^{q + \varepsilon}(B_1)$. Với $p = s(q + \varepsilon) = 2 + s\varepsilon$, đây là các điều kiện $\nabla u \in L^p$ và $f \in L^p$. Lấy lũy thừa $\frac1s$ của ước lượng @eq:ecz-gehring, ta được @eq:ecz-meyers, với $p_0 = 2 + s\varepsilon_0$. Với $p = 2$, ước lượng là hiển nhiên.
:::

Trong mặt phẳng, một phần thu được dù nhỏ đến đâu cũng là lớn. Không gian $W^{1,2}$ chứa những hàm không bị chặn, còn $W^{1,p}$ với $p > 2$ chỉ chứa các hàm liên tục.

::: corollary cor:ecz-plane (Tính liên tục trong mặt phẳng)
Cho $n = 2$, và cho $u$ là một nghiệm yếu như trong @thm:ecz-meyers với $f \in L^{p_0}(B_R)$. Sau khi thay đổi trên một tập có độ đo không, $u$ liên tục Hölder trên $\bar B_{R/2}$ với số mũ $\gamma = 1 - \frac{2}{p_0}$, chỉ phụ thuộc vào $a_0$ và $a_1$.
:::

::: proof
Theo @thm:ecz-meyers, $u \in W^{1,p_0}(B_{R/2})$. Bây giờ dùng @thm:esm-embedding với $k = 1$.
:::

Với $n \ge 3$, phần thu được là không đủ, vì $p_0$ không nhất thiết lớn hơn $n$. Đây là chủ đề của Chương 9.

## Phần thu được lớn đến đâu?

::: example ex:ecz-radial (Số mũ của một nghiệm kỳ dị)
Trong mặt phẳng, xét ma trận $A$ có trị riêng $a_1$ theo hướng của $x$ và trị riêng $a_0$ theo hướng trực giao với $x$. Trong tọa độ cực, phương trình $-\operatorname{div}(A \nabla u) = 0$ trở thành
$$ \frac{a_1}{r} \, \partial_r (r \, \partial_r u) + \frac{a_0}{r^2} \, \partial_{\theta\theta} u = 0 . $$
Hàm $u = r^\alpha \cos\theta$ thỏa mãn phương trình này khi $a_1 \alpha^2 = a_0$, tức là khi $\alpha = \sqrt{a_0 / a_1}$. Nó là một nghiệm yếu trong $B_1$ (@exr:ecz-corner-coefficients xét điểm $0$ trong một trường hợp tương tự). Gradient của nó có độ lớn $r^{\alpha - 1}$. Vậy
$$ \nabla u \in L^p(B_1) \iff (1 - \alpha) \, p < 2 \iff p < \frac{2}{1 - \sqrt{a_0/a_1}} . $$ {#eq:ecz-meyers-limit}
Với $a_0 = 1$ và $a_1 = 4$ ta được $u = r^{1/2} \cos\theta$, và ngưỡng là $p = 4$. Khi $\frac{a_1}{a_0} \to \infty$, ngưỡng tiến tới $2$. Khi $\frac{a_1}{a_0} \to 1$, nó tiến tới vô cực.
:::

@fig:ecz-gehring cho thấy ngưỡng này. Trong mặt phẳng không có hệ số nào xấu hơn: với một ma trận đối xứng, các nghiệm của $\operatorname{div}(A \nabla u) = 0$ có gradient thuộc $L^p$ trên các hình cầu nhỏ hơn với mọi $p$ nhỏ hơn số trong @eq:ecz-meyers-limit. Điều này suy ra từ định lý Astala về các ánh xạ tựa bảo giác [@astala1994], mà chúng tôi phát biểu nhưng không chứng minh. Với $n \ge 3$, người ta chưa biết số mũ tốt nhất.

::: figure fig:ecz-gehring {fig=n11-ecz-gehring width=0.95}
(a) Hai vế của bất đẳng thức Hölder ngược với $g = |x|^{-1/2}$ trong mặt phẳng: hằng số trong @eq:ecz-reverse-power theo $q$. Nó hữu hạn với $q < 4$, và phía trên mỗi $q$ như vậy vẫn còn chỗ để tăng. (b) Số mũ $2 / (1 - \sqrt{a_0/a_1})$ của @ex:ecz-radial theo tỉ số $a_1/a_0$, với điểm $(4, 4)$.
:::

::: check chk:ecz-meyers
1. Bất đẳng thức Hölder cho ta chiều nào của @eq:ecz-reverse với mọi $g$?
2. Hãy tính $s$ và $q$ trong chứng minh của @thm:ecz-meyers với $n = 2$ và $n = 3$.
3. Lấy $g = |x|^{-a}$ với $n = 2$ và $a = \frac12$. Hãy tính hằng số trong @eq:ecz-reverse-power với $q = 2$ và $q = 3$.
4. Với tỉ số $\frac{a_1}{a_0}$ nào thì ngưỡng trong @eq:ecz-meyers-limit bằng $3$?
:::
