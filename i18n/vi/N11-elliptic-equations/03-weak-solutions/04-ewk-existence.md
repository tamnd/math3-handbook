---
title: "Sự tồn tại"
source: content/N11-elliptic-equations/03-weak-solutions/04-ewk-existence.md
source_hash: "5f1bd5ad"
translator: agent
reviewed_by: ""
---

## Ước lượng năng lượng

Định lý Lax-Milgram cần một dạng cưỡng bức. Lấy $v = u$ trong @eq:ewk-form. Phần chính cho $\int_U A \nabla u \cdot \nabla u \, dx \ge a_0 \lVert \nabla u \rVert^2$. Số hạng chứa $b$ có thể âm, nhưng nó nhỏ so với $\lVert \nabla u \rVert^2$ nếu bỏ qua một bội của $\lVert u \rVert^2$. Công cụ là bất đẳng thức
$$ st \le \frac{\varepsilon}{2} s^2 + \frac{1}{2\varepsilon} t^2 \qquad (s, t \ge 0, \ \varepsilon > 0) , $$ {#eq:ewk-young}
tức là $(\varepsilon s - t)^2 \ge 0$ viết dưới một dạng khác.

::: lemma lem:ewk-energy (Ước lượng năng lượng)
Đặt $\beta = \frac{1}{2a_0} \lVert b \rVert_{L^\infty(U)}^2 + \lVert c_- \rVert_{L^\infty(U)}$. Với mọi $u \in H^1(U)$
$$ a(u, u) + \beta \lVert u \rVert^2 \ge \frac{a_0}{2} \lVert \nabla u \rVert^2 . $$ {#eq:ewk-energy}
:::

::: proof
Theo @eq:ewk-young với $\varepsilon = a_0$, $s = |\nabla u|$ và $t = |b| |u|$,
$$ \Big| \int_U (b \cdot \nabla u) \, u \, dx \Big| \le \frac{a_0}{2} \lVert \nabla u \rVert^2 + \frac{1}{2a_0} \lVert b \rVert_{L^\infty(U)}^2 \lVert u \rVert^2 . $$
Ta cũng có $\int_U c u^2 \, dx \ge -\lVert c_- \rVert_{L^\infty(U)} \lVert u \rVert^2$. Cộng các bất đẳng thức này với $\int_U A \nabla u \cdot \nabla u \, dx \ge a_0 \lVert \nabla u \rVert^2$.
:::

Vậy dạng $a$ cưỡng bức trên $H_0^1(U)$ nếu ta cộng thêm một bội của $\lVert u \rVert^2$. Ta có thể cộng bội này vào toán tử.

::: theorem thm:ewk-existence (Sự tồn tại và tính duy nhất)
Cho $L$ eliptic đều với các hệ số bị chặn.

1. Cho $U$ là một tập mở khác rỗng bất kỳ và $\mu \ge \beta + \frac{a_0}{2}$, với $\beta$ lấy từ @lem:ewk-energy. Với mỗi $\ell \in H^{-1}(U)$ có đúng một nghiệm yếu $u \in H_0^1(U)$ của $Lu + \mu u = \ell$, và
$$ \lVert u \rVert_{H^1(U)} \le \frac{2}{a_0} \lVert \ell \rVert_{H^{-1}(U)} . $$ {#eq:ewk-estimate}
2. Cho $U$ bị chặn, $b = 0$ và $c \ge 0$. Với mỗi $\ell \in H^{-1}(U)$ có đúng một nghiệm yếu $u \in H_0^1(U)$ của $Lu = \ell$, và
$$ \lVert u \rVert_{H^1(U)} \le \frac{1}{a_0} \Big( 1 + \frac{d^2}{\pi^2} \Big) \lVert \ell \rVert_{H^{-1}(U)} . $$ {#eq:ewk-estimate-zero}
:::

::: proof
*Phần 1.* Dạng $a(u, v) + \mu \int_U uv \, dx$ ứng với $L + \mu$. Nó bị chặn theo @eq:ewk-bounded, và theo @eq:ewk-energy
$$ a(u, u) + \mu \lVert u \rVert^2 \ge \frac{a_0}{2} \lVert \nabla u \rVert^2 + \frac{a_0}{2} \lVert u \rVert^2 = \frac{a_0}{2} \lVert u \rVert_{H^1(U)}^2 . $$
@thm:hilb-lax-milgram trong không gian Hilbert $H_0^1(U)$ cho khẳng định.

*Phần 2.* Bây giờ $a(u, u) \ge a_0 \lVert \nabla u \rVert^2 \ge a_0 \big( 1 + \frac{d^2}{\pi^2} \big)^{-1} \lVert u \rVert_{H^1(U)}^2$ theo @eq:ewk-poincare. Lại dùng @thm:hilb-lax-milgram.
:::

Hãy xem định lý không đòi hỏi những gì. Biên của $U$ có thể là bất cứ tập nào. Các hệ số có thể có bước nhảy tại mọi điểm. Vế phải có thể là một điện tích mặt. Đổi lại, nghiệm chỉ thuộc $H^1$, và điều kiện biên nói rằng $u \in H_0^1(U)$, không hơn.

::: example ex:ewk-small-domain (Miền nhỏ không cần cộng thêm $\mu$)
Cho $L = -\Delta + c$ với một $c$ bị chặn, và cho $U$ nằm giữa hai mặt phẳng song song cách nhau một khoảng $d$. Khi đó
$$ a(u, u) \ge \lVert \nabla u \rVert^2 - \lVert c_- \rVert_{L^\infty(U)} \lVert u \rVert^2 \ge \Big( 1 - \frac{d^2}{\pi^2} \lVert c_- \rVert_{L^\infty(U)} \Big) \lVert \nabla u \rVert^2 . $$
Vậy dạng này cưỡng bức chừng nào $\lVert c_- \rVert_{L^\infty(U)} < \frac{\pi^2}{d^2}$. Với $U = (0, 1)$ và $c$ là hằng số, điều này có nghĩa là $c > -\pi^2$. Tại $c = -\pi^2$, sự tồn tại không còn đúng, như @ex:ewk-resonance cho thấy.
:::

Nếu $f \in L^2(U)$ và $\ell(v) = \int_U f v \, dx$, thì $\lVert \ell \rVert_{H^{-1}(U)} \le \lVert f \rVert$. Vậy ánh xạ $f \mapsto u$ bị chặn từ $L^2(U)$ vào $H_0^1(U)$. Một sai số nhỏ trong dữ liệu cho một sai số nhỏ trong nghiệm, đo bằng năng lượng.

::: pitfall pit:ewk-estimate-first (Ước lượng và nghiệm)
Bất đẳng thức $\lVert u \rVert_{H^1(U)} \le C \lVert \ell \rVert_{H^{-1}(U)}$ với mọi nghiệm chứng minh tính duy nhất, nhưng không chứng minh sự tồn tại. Một toán tử bị chặn mà có cận dưới thì là đơn ánh, và ảnh của nó đóng. Ảnh đó vẫn có thể là một không gian con thực sự. Dạng cưỡng bức cho nhiều hơn: nó cho cùng cận dưới đó đối với dạng liên hợp $a(v, u)$, và điều này lấp chỗ trống. Với $L$ tổng quát trên một tập bị chặn, tính compact làm việc này, trong mục sau.
:::

::: check chk:ewk-existence
1. Cho $U = (0, 1)$ và $Lu = -u'' + 3u'$. Hãy tìm $\beta$. Toán tử này có cần số hạng $\mu u$ của @thm:ewk-existence không? Trước hết hãy tính $a(u, u)$.
2. Cho $U = \mathbb{R}^n$ và $L = -\Delta$. Hãy chứng tỏ rằng không có hằng số $C$ nào thỏa mãn $\lVert u \rVert_{H^1} \le C \lVert Lu \rVert_{H^{-1}}$ với mọi $u \in C_c^\infty(\mathbb{R}^n)$. Vậy phần 2 của @thm:ewk-existence cần một điều kiện đối với $U$.
3. Cho $u_1, u_2$ là nghiệm của $Lu_i = f_i$ trong $H_0^1(U)$ với $b = 0$, $c \ge 0$. Hãy ước lượng $\lVert \nabla (u_1 - u_2) \rVert$ theo $\lVert f_1 - f_2 \rVert$.
:::
