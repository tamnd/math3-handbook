---
title: "Kiểm định không chệch"
source: content/P7-mathematical-statistics/04-optimal-tests/04-umpt-unbiased.md
source_hash: "14315334"
translator: agent
reviewed_by: ""
---

Một kiểm định có mức $\alpha$ có thể có lực nhỏ hơn $\alpha$ tại một số điểm của giả thuyết đối. Khi đó kiểm định bác bỏ một giả thuyết sai ít thường xuyên hơn một giả thuyết đúng. Các kiểm định một phía có nhược điểm này ở phía ngược lại.

::: definition def:umpt-unbiased (Kiểm định không chệch)
Cho $\Theta_0$ và $\Theta_1$ là hai tập tham số rời nhau. Một kiểm định $\phi$ của $\Theta_0$ đối với $\Theta_1$ là một **kiểm định không chệch** có mức $\alpha$ nếu
$$ E_\theta \phi \le \alpha \ \text{ với mọi } \theta \in \Theta_0 \qquad \text{và} \qquad E_\theta \phi \ge \alpha \ \text{ với mọi } \theta \in \Theta_1 . $$
Kiểm định $\phi$ là một **kiểm định không chệch mạnh nhất đều** (uniformly most powerful unbiased test), viết tắt là kiểm định UMPU, nếu với mỗi $\theta \in \Theta_1$, nó có lực lớn nhất tại $\theta$ trong mọi kiểm định không chệch có mức $\alpha$.
:::

Một kiểm định UMP là không chệch, vì kiểm định hằng $\phi = \alpha$ là một trong các kiểm định được so sánh với nó. Vậy một kiểm định UMP là UMPU.

## Hai phía, một tham số

Mô hình vẫn là @eq:umpt-one-parameter. Cho $\theta_0$ là một điểm trong của $\Theta$. Ta cần độ dốc của một hàm lực tại điểm này.

::: lemma lem:umpt-power-slope (Độ dốc của hàm lực) {lean="none: Mathlib có đạo hàm của hàm sinh mômen, nhưng không có họ mũ"}
Với mỗi kiểm định $\phi$, hàm lực $\beta(\theta) = E_\theta \phi$ khả vi liên tục tại các điểm trong của $\Theta$, và
$$ \beta'(\theta) = E_\theta \, T \phi - E_\theta T \cdot E_\theta \phi . $$ {#eq:umpt-slope}
:::

::: proof
Nếu $\phi = 0$ hầu khắp nơi thì cả hai vế bằng $0$. Trong trường hợp còn lại, các hàm $e^{\theta T(x) - B(\theta)} \phi(x) h(x)$ với $e^{B(\theta)} = \int e^{\theta T} \phi h \, d\mu$ là các mật độ của một họ mũ với mọi $\theta \in \Theta$. Theo @thm:smod-cumulants, hàm $B$ trơn tại các điểm trong, và $B'(\theta)$ là kỳ vọng của $T$ dưới mật độ này, tức là $E_\theta T \phi / E_\theta \phi$. Tương tự, $A'(\theta) = E_\theta T$. Vì $\beta = e^{B - A}$, ta được $\beta' = \beta (B' - A')$. Đó là @eq:umpt-slope.
:::

::: theorem thm:umpt-two-sided (Các kiểm định hai phía không chệch tốt nhất) {lean="none: Mathlib không có kiểm định tối ưu"}
Trong mô hình @eq:umpt-one-parameter, cho $0 < \alpha < 1$.

1. Cho $\theta_0$ là một điểm trong của $\Theta$. Có một kiểm định $\phi^* = 1 - \psi(T)$, với $\psi = 1$ trên $(C_1, C_2)$ và $\psi = 0$ ở ngoài $[C_1, C_2]$, sao cho
$$ E_{\theta_0} \phi^* = \alpha , \qquad E_{\theta_0} \, T \phi^* = \alpha \, E_{\theta_0} T . $$ {#eq:umpt-two-sided}
Mỗi kiểm định như vậy là UMPU với mức $\alpha$ cho $\theta = \theta_0$ đối với $\theta \ne \theta_0$.
2. Cho $\theta_1 < \theta_2$ là hai điểm trong của $\Theta$. Có một kiểm định có cùng dạng với $E_{\theta_1} \phi^* = E_{\theta_2} \phi^* = \alpha$. Mỗi kiểm định như vậy là UMPU với mức $\alpha$ cho $\theta_1 \le \theta \le \theta_2$ đối với phần còn lại của $\Theta$.
:::

::: proof
*Phần 1.* Để chứng minh sự tồn tại, dùng @lem:umpt-constants dưới $\theta_0$ với $w = 1 - \alpha$ và $g(t) = t$. Kỳ vọng của $T$ tồn tại theo @thm:smod-cumulants. Bổ đề cho $\psi$ có $E_{\theta_0} \psi = 1 - \alpha$ và $E_{\theta_0} T \psi = (1 - \alpha) E_{\theta_0} T$, và $\phi^* = 1 - \psi(T)$ thỏa mãn @eq:umpt-two-sided.

Cho $\phi$ là một kiểm định không chệch. Hàm lực $\beta$ của nó liên tục, không vượt quá $\alpha$ tại $\theta_0$ và ít nhất bằng $\alpha$ tại mọi điểm khác. Vậy $\beta(\theta_0) = \alpha$, và $\beta$ đạt cực tiểu tại điểm trong $\theta_0$. Do đó $\beta'(\theta_0) = 0$, và theo @lem:umpt-power-slope, $\phi$ thỏa mãn hai phương trình @eq:umpt-two-sided.

Cho $\theta \ne \theta_0$ và đặt $b = \theta - \theta_0$. Các ngưỡng là hữu hạn: nếu $C_1 = -\infty$ thì $1 - \psi$ không giảm và khác hằng, và theo @eq:umpt-two-copies, hiệp phương sai của $T$ và $\phi^*$ dương, trái với @eq:umpt-two-sided. Trường hợp $C_2 = \infty$ cũng như vậy. Hàm $t \mapsto e^{b t}$ lồi ngặt. Gọi $l_1 + l_2 t$ là đường thẳng đi qua hai điểm của đồ thị ứng với $C_1$ và $C_2$, hoặc là tiếp tuyến tại $C$ nếu $C_1 = C_2 = C$. Khi đó $e^{b t}$ nằm phía trên đường thẳng này ở ngoài $[C_1, C_2]$ và nằm phía dưới đường thẳng này trên $(C_1, C_2)$. Sau khi nhân với $e^{\theta_0 t}$ và các thừa số khác, $\phi^*$ có dạng @eq:umpt-form với
$$ f_0 = p_\theta , \qquad f_1 = p_{\theta_0} , \qquad f_2 = T p_{\theta_0} . $$
Theo phần 1 của @thm:umpt-generalized, $\phi^*$ có lực lớn nhất tại $\theta$ trong mọi kiểm định thỏa mãn @eq:umpt-two-sided. Mọi kiểm định không chệch đều thuộc số này. Kiểm định hằng $\alpha$ cũng vậy, nên lực của $\phi^*$ tại $\theta$ ít nhất bằng $\alpha$, và $\phi^*$ là không chệch. Vì $\theta$ là một điểm bất kỳ ở một trong hai phía, $\phi^*$ là UMPU.

*Phần 2.* Cho $\psi(T)$ là một kiểm định như trong @thm:umpt-equivalence với $E_{\theta_1} \psi = E_{\theta_2} \psi = 1 - \alpha$, và đặt $\phi^* = 1 - \psi(T)$. Một kiểm định không chệch $\phi$ có $E_{\theta_1} \phi = E_{\theta_2} \phi = \alpha$ do tính liên tục. Vậy $1 - \phi$ có xác suất bác bỏ $1 - \alpha$ tại cả hai điểm. Theo phần 3 của định lý đó, $\psi$ có kỳ vọng nhỏ nhất trong các kiểm định như vậy tại mỗi điểm ở ngoài $[\theta_1, \theta_2]$, nên $\phi^*$ có lực lớn nhất tại các điểm này. So sánh với kiểm định hằng $\alpha$ cho thấy lực này ít nhất bằng $\alpha$. Trên $[\theta_1, \theta_2]$, kiểm định $\psi$ có kỳ vọng ít nhất bằng $1 - \alpha$ theo phần 2 của định lý đó. Vậy $\phi^*$ có mức $\alpha$.
:::

Nếu phân phối của $T$ dưới $\theta_0$ đối xứng quanh một điểm $m$ thì một kiểm định đối xứng có kích thước $\alpha$ thỏa mãn phương trình thứ hai mà không cần làm gì thêm. Hai biến $T - m$ và $-(T - m)$ có cùng phân phối, nên $E_{\theta_0} (T - m) \phi^* = 0$. Với $n$ giá trị chuẩn có phương sai $\sigma^2$ đã biết, kiểm định bác bỏ khi $\sqrt n \, \lvert \bar X - \theta_0 \rvert > z_{\alpha/2} \, \sigma$ không phải là UMP. Kiểm định này là UMPU.

## Hai đuôi bằng nhau không phải lúc nào cũng đúng

Nếu phân phối của $T$ không đối xứng, quy tắc thông thường đặt $\frac{\alpha}{2}$ vào mỗi đuôi cho một kiểm định chệch.

::: example ex:umpt-variance (Phương sai của một phân phối chuẩn)
Cho $S/\sigma^2$ có phân phối $\chi^2_r$, và kiểm định $\sigma = \sigma_0$ đối với $\sigma \ne \sigma_0$. Đây là một họ mũ với $T = S$ và tham số $-\frac{1}{2 \sigma^2}$. Lấy $\sigma_0 = 1$, và gọi $f_r$ là mật độ của $\chi^2_r$. Ta có $s f_r(s) = r f_{r + 2}(s)$. Vậy với các ngưỡng $C_1 < C_2$, các phương trình @eq:umpt-two-sided nói rằng
$$ P(C_1 < \chi^2_r < C_2) = P(C_1 < \chi^2_{r + 2} < C_2) = 1 - \alpha . $$ {#eq:umpt-variance-cuts}
Các hàm phân phối thỏa mãn $F_{r + 2} = F_r - 2 f_{r + 2}$, nên đẳng thức thứ nhất tương đương với $C_1^{r/2} e^{-C_1/2} = C_2^{r/2} e^{-C_2/2}$. Với $r = 9$ và $\alpha = 0.05$, hai phương pháp cho:

| Kiểm định | $C_1$ | $C_2$ | đuôi trái | đuôi phải |
| --- | --- | --- | --- | --- |
| hai đuôi bằng nhau | $2.700$ | $19.023$ | $0.0250$ | $0.0250$ |
| không chệch | $2.953$ | $20.305$ | $0.0339$ | $0.0161$ |

Lực phụ thuộc vào $\sigma^2/\sigma_0^2$:

| $\sigma^2/\sigma_0^2$ | $0.5$ | $0.9$ | $1$ | $1.1$ | $2$ |
| --- | --- | --- | --- | --- | --- |
| hai đuôi bằng nhau | $0.202$ | $0.048$ | $0.050$ | $0.062$ | $0.393$ |
| không chệch | $0.251$ | $0.055$ | $0.050$ | $0.055$ | $0.341$ |

Kiểm định có hai đuôi bằng nhau là chệch. Lực của nó giảm xuống $0.0473$ tại $\sigma^2 = 0.929 \, \sigma_0^2$ (@fig:umpt-biased-power). Với các phương sai lớn hơn, nó có lực lớn hơn kiểm định không chệch.
:::

::: figure fig:umpt-biased-power {fig=p7-umpt-biased-power width=0.8}
Lực của hai kiểm định của $\sigma^2 = \sigma_0^2$ với $9$ bậc tự do, ở gần giả thuyết. Kiểm định có hai đuôi bằng nhau (nét đứt) có lực nhỏ nhất $0.0473$ tại $0.929$ (chấm). Kiểm định không chệch (nét liền) có lực nhỏ nhất $0.05$ tại $1$. Đường mảnh là mức $0.05$.
:::

Tính không chệch là một điều kiện do ta chọn. Nếu một hướng của sai lầm quan trọng hơn, một kiểm định chệch hoặc một kiểm định một phía có thể là lựa chọn tốt hơn.

::: check chk:umpt-unbiased
1. Vì sao kiểm định hằng $\phi = \alpha$ cho thấy rằng một kiểm định UMP là không chệch?
2. Từ $s f_r(s) = r f_{r + 2}(s)$, hãy kiểm tra rằng điều kiện thứ hai của @eq:umpt-two-sided cho phương trình của $\chi^2_{r + 2}$.
3. Với $32$ lần tung một đồng xu và giả thuyết $p = \frac12$, các ngưỡng của kiểm định UMPU có kích thước $0.05$ là gì? Dùng tính đối xứng, $P(X \le 9) = 0.0100$ và $P(X = 10) = 0.0150$.
:::
