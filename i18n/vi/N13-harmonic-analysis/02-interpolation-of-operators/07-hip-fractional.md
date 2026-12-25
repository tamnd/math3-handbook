---
title: "Tích phân phân thứ"
source: content/N13-harmonic-analysis/02-interpolation-of-operators/07-hip-fractional.md
source_hash: "704d4391"
translator: agent
reviewed_by: ""
---

Cho $0 < a < n$. Ta nghiên cứu toán tử
$$ T_a f(x) = \int_{\mathbb{R}^n} \frac{f(y)}{|x - y|^{n - a}} \, dy . $$ {#eq:hip-fractional}
Với $n = 3$ và $a = 2$, sai khác một hằng số, đây là điện thế của mật độ điện tích $f$. Nhân $|x|^{a - n}$ thuộc $L^{n/(n-a)}$ yếu và không thuộc $L^r$ nào, nên không áp dụng được bất đẳng thức Young. Với những $p$ và $q$ nào thì $T_a$ bị chặn từ $L^p$ đến $L^q$? Phép đổi tỉ lệ chỉ để lại một ứng viên.

::: example ex:hip-scaling (Hàm bướu sau phép đổi tỉ lệ)
Cho $f \ge 0$ là một hàm bướu, liên tục với giá compact và khác $0$, và cho $f_\lambda(x) = f(\lambda x)$ với $\lambda > 0$. Phép thế $y \mapsto y / \lambda$ cho $T_a f_\lambda(x) = \lambda^{-a} (T_a f)(\lambda x)$. Vậy
$$ \frac{\lVert T_a f_\lambda \rVert_q}{\lVert f_\lambda \rVert_p} = \lambda^{-a - \frac nq + \frac np} \, \frac{\lVert T_a f \rVert_q}{\lVert f \rVert_p} . $$
Nếu số mũ của $\lambda$ khác $0$, thì tỉ số không bị chặn. Vậy một cận chỉ có thể đúng nếu $\frac1q = \frac1p - \frac an$.
:::

Chứng minh của Hedberg cho cận này so sánh $T_a f$ với hàm cực đại tại mỗi điểm.

::: lemma lem:hip-hedberg (Bất đẳng thức Hedberg) {lean="none: Mathlib has the maximal function but no fractional integrals"}
Cho $0 < a < n$, $1 \le p < \frac na$ và $f \in L^p(\mathbb{R}^n)$. Khi đó với mỗi $x \in \mathbb{R}^n$
$$ \int_{\mathbb{R}^n} \frac{|f(y)|}{|x - y|^{n - a}} \, dy \le C \, \lVert f \rVert_p^{\frac{ap}{n}} \, Mf(x)^{1 - \frac{ap}{n}} , \qquad C = \frac{n \omega_n}{a} + B , $$ {#eq:hip-hedberg}
ở đó $B = \big( \frac{n \omega_n}{(n - a) p' - n} \big)^{1/p'}$ với $p > 1$ và $B = 1$ với $p = 1$.
:::

::: proof
Ta cắt tích phân tại một bán kính $r$. Hàm cực đại chặn phần gần, và chuẩn của $f$ chặn phần xa (@fig:hip-hedberg).

*Phần gần.* Với $y \ne 0$ ta có $|y|^{a-n} = (n - a) \int_{|y|}^\infty s^{a - n - 1} \, ds$. Theo định lý Tonelli
$$ \int_{B_r(0)} |f(x - y)| \, |y|^{a - n} \, dy = (n - a) \int_0^\infty s^{a - n - 1} \int_{\{|y| < \min(r, s)\}} |f(x - y)| \, dy \, ds . $$
Tích phân bên trong không quá $\omega_n \min(r, s)^n \, Mf(x)$. Vậy phần gần không quá
$$ (n - a) \, \omega_n \, Mf(x) \Big( \int_0^r s^{a-1} \, ds + r^n \int_r^\infty s^{a-n-1} \, ds \Big) = \frac{n \omega_n}{a} \, r^a \, Mf(x) . $$

*Phần xa.* Với $p = 1$ nó không quá $r^{a-n} \lVert f \rVert_1$. Với $p > 1$ ta dùng bất đẳng thức Hölder và tọa độ cực. Điều kiện $p < \frac na$ nói rằng $(n - a) p' > n$, nên
$$ \int_{\{|y| \ge r\}} |f(x - y)| \, |y|^{a-n} \, dy \le \lVert f \rVert_p \Big( n \omega_n \int_r^\infty s^{(a - n) p' + n - 1} \, ds \Big)^{1/p'} = B \, r^{a - \frac np} \lVert f \rVert_p . $$

*Bán kính.* Nếu $Mf(x) = 0$, thì $f = 0$ hầu khắp nơi, và nếu $Mf(x) = \infty$, thì không có gì để chứng minh. Trong trường hợp còn lại, chọn $r$ với $r^{n/p} = \lVert f \rVert_p / Mf(x)$. Khi đó $r^a Mf(x)$ và $r^{a - n/p} \lVert f \rVert_p$ đều bằng $\lVert f \rVert_p^{ap/n} Mf(x)^{1 - ap/n}$.
:::

::: figure fig:hip-hedberg {fig=n13-hip-hedberg width=0.75}
Hai cận của chứng minh với $n = 1$, $a = \frac12$, $p = \frac43$, $f = 1_{[-1, 1]}$ và $x = 0$. Phần gần không quá $4 r^{1/2}$, và phần xa không quá $2 r^{-1/4}$. Tổng nhỏ nhất tại $r = 4^{-4/3} = 0.157$. Ở đó nó là $4.762$. Tích phân là $4$.
:::

::: theorem thm:hip-hls (Bất đẳng thức Hardy-Littlewood-Sobolev) {lean="none: Mathlib has the Gagliardo-Nirenberg-Sobolev inequality but no fractional integrals"}
Cho $0 < a < n$, $1 \le p < \frac na$ và $\frac1q = \frac1p - \frac an$. Với $f \in L^p(\mathbb{R}^n)$ tích phân trong @eq:hip-fractional hội tụ tuyệt đối với hầu khắp $x$. Các cận sau đúng với một hằng số $C$ chỉ phụ thuộc vào $n$, $a$ và $p$.

1. Nếu $p > 1$, thì $\lVert T_a f \rVert_q \le C \lVert f \rVert_p$.
2. Nếu $p = 1$, thì $q = \frac{n}{n - a}$ và $\lVert T_a f \rVert_{q,\infty} \le C \lVert f \rVert_1$.
:::

::: proof
Hàm cực đại $Mf$ hữu hạn hầu khắp nơi, nên tích phân hội tụ ở đó theo @lem:hip-hedberg. Gọi $C_1$ là hằng số của bổ đề. Hệ thức giữa $p$ và $q$ nói rằng $1 - \frac{ap}{n} = \frac pq$.

1. Ta nâng @eq:hip-hedberg lên lũy thừa $q$ và lấy tích phân:
$$ \lVert T_a f \rVert_q \le C_1 \lVert f \rVert_p^{\frac{ap}{n}} \lVert Mf \rVert_p^{\frac pq} \le C_1 C_p^{\frac pq} \, \lVert f \rVert_p , $$
ở đó $C_p$ là hằng số của @prop:ldiff-maximal-lp.

2. Cho $\alpha > 0$ và $\lVert f \rVert_1 > 0$. Nếu $|T_a f(x)| > \alpha$, thì $Mf(x)^{1/q} > \alpha / (C_1 \lVert f \rVert_1^{a/n})$. Theo @thm:ldiff-maximal-inequality
$$ |\{ |T_a f| > \alpha \}| \le 3^n \lVert f \rVert_1 \Big( \frac{C_1 \lVert f \rVert_1^{a/n}}{\alpha} \Big)^q = 3^n \Big( \frac{C_1 \lVert f \rVert_1}{\alpha} \Big)^q , $$
vì $1 + \frac{aq}{n} = q$.
:::

Phần 1 là **bất đẳng thức Hardy-Littlewood-Sobolev**. @fig:hip-hls cho thấy các số mũ của nó trong biểu đồ kiểu. Tại $p = 1$ không có cận mạnh, và tại $p = \frac na$ hàm $T_a f$ có thể không bị chặn (@exr:hip-hls-ends).

::: figure fig:hip-hls {fig=n13-hip-hls width=0.62}
Các số mũ của @thm:hip-hls với $n = 3$ và $a = 2$: đoạn thẳng mở từ $(1, \frac13)$ đến $(\frac23, 0)$. Tại $(1, \frac13)$ chỉ có cận yếu đúng. Dấu chấm là $L^{6/5} \to L^6$.
:::

::: check chk:hip-fractional
1. Cho $n = 1$ và $a = \frac12$. Định lý cho một cận mạnh với những $p$ nào, và $q$ bằng bao nhiêu với $p = \frac32$?
2. Chứng minh dùng $p < \frac na$ ở chỗ nào?
3. Có $p$ nào mà với nó có một cận $\lVert T_a f \rVert_p \le C \lVert f \rVert_p$ không?
:::
