---
title: "Điều mà chứng minh không nói"
source: content/T8-diophantine-approximation/07-siegels-lemma/07-dsie-ineffective.md
source_hash: "ad220553"
translator: agent
reviewed_by: ""
---

Một **cận hữu hiệu** là một cận mà chứng minh đưa ra dưới dạng một số tính được từ dữ liệu, ở đây là $\alpha$ và $\varepsilon$. Các số $c(\alpha)$, $Q_0$ và $m_0$ là hữu hiệu. Nhưng @prop:dsie-two-solutions chặn các nghiệm khác bằng $q_1^{m_0}$, trong đó $q_1$ là mẫu số của một nghiệm lớn. Chứng minh không nói $q_1$ lớn đến mức nào, hay nó có tồn tại không. Vì vậy, không bước nào tính ra một số lớn hơn mọi mẫu số.

## Các phân số tốt nằm xa nhau

Số nghiệm là một chuyện khác. Hai phân số khác nhau với mẫu số nhỏ không thể gần nhau. Đây là **nguyên lý khoảng trống**.

::: lemma lem:dsie-gap (Nguyên lý khoảng trống) {lean="none: a short computation that we state for this chapter only"}
Cho $\alpha$ là số thực và $\tau > 2$. Cho $\frac pq \neq \frac{p'}{q'}$ là hai nghiệm tối giản của @eq:dsie-tau, với $q \leq q'$. Khi đó
$$ q' > \tfrac12q^{\tau-1} . $$ {#eq:dsie-gap}
:::

::: proof
Số nguyên $pq' - p'q$ khác $0$. Vậy
$$ \frac1{qq'} \leq \left\lvert\frac pq - \frac{p'}{q'}\right\rvert < \frac1{q^\tau} + \frac1{q'^\tau} \leq \frac2{q^\tau} . $$
Nhân với $\frac12q^\tau q'$.
:::

Vì $\tau - 1 > 1$, các số $\log q$ của những nghiệm lớn tăng ít nhất như một cấp số nhân. Do đó @fig:dsie-gaps dùng thang $\log\log q$.

::: figure fig:dsie-gaps {fig=t8-dsie-gaps width=0.85}
Các mẫu số $2 \leq q \leq 10^{12}$ của các nghiệm với $\tau = 2.2$ và $\alpha = \sqrt[3]{2}$, $\sqrt[3]{3}$, $\sqrt[3]{5}$, trên một đường thẳng với thang $\log\log q$. Với $q > 32$, một thanh đi từ $q$ đến $\frac12q^{\tau-1}$; các thanh đầu tiên ngắn đến mức bị các điểm của chúng che khuất. Theo @lem:dsie-gap, nghiệm tiếp theo nằm bên kia đầu thanh.
:::

::: corollary cor:dsie-count (Số nghiệm) {lean="none: rests on Thue's theorem"}
Cho $\alpha$, $\varepsilon \leq 1$, $Q_0$ và $m_0$ như trong @prop:dsie-two-solutions. Khi đó @eq:dsie-thue có nhiều nhất
$$ 2Q_0 + 1 + \frac{\log m_0}{\log\frac32} $$ {#eq:dsie-count}
nghiệm tối giản.
:::

::: proof
Với $q < Q_0$, số $p$ là một số nguyên trong một khoảng mở có độ dài $2q^{1-\tau} \leq 2$. Vậy có nhiều nhất hai nghiệm với mỗi $q$, và tổng cộng nhiều nhất $2Q_0$ nghiệm.

Bây giờ xét các nghiệm với $q \geq Q_0$. Ta có $\tau - 1 \geq \frac32 + \varepsilon$, và $Q_0^\varepsilon \geq 2$ theo @eq:dsie-q-zero. Vì vậy, với hai nghiệm trong số đó mà $q \leq q'$, nguyên lý khoảng trống cho $q' > q^{3/2}$. Gọi $q_1 < q_2 < \dots$ là các mẫu số của chúng. Khi đó $q_i \geq q_1^{(3/2)^{i-1}}$. Theo @prop:dsie-two-solutions, $q_i < q_1^{m_0}$ với $i \geq 2$. Do đó $(\frac32)^{i-1} < m_0$ với mỗi $i$ xuất hiện, và có nhiều nhất $1 + \log m_0/\log\frac32$ nghiệm như vậy.
:::

::: example ex:dsie-count (Căn bậc ba của 2 với số mũ 2.6)
Theo @ex:dsie-constants, $m_0 = 53$, nên có nhiều nhất $10$ nghiệm với $q \geq Q_0$. Nguyên lý khoảng trống cũng dùng được dưới $Q_0$. Với các nghiệm mà $4 \leq q < Q_0$, đặt $u_i = \log_2q_i - \frac53$. Khi đó $u_{i+1} > \frac85u_i$ và $u_1 \geq \frac13$, còn $\log_2Q_0 < 167490$. Vậy còn lại nhiều nhất $28$ nghiệm. Với $q \leq 3$, có hai nghiệm $\frac11$ và $\frac21$. Tổng cộng có nhiều nhất $40$ nghiệm. Ta biết ba nghiệm, $\frac11$, $\frac21$ và $\frac54$, và định lý của ta không loại trừ một nghiệm thứ tư có một nghìn chữ số. Một cận hữu hiệu thì loại trừ được: Bennett chứng minh $\lvert\sqrt[3]{2} - p/q\rvert > \frac14q^{-5/2}$ [@bennett1997]. Vì vậy, mỗi nghiệm có $q < 4^{10}$, và một phép tìm kiếm trong các phân số hội tụ chỉ thấy ba nghiệm này.
:::

## Những gì đã biết về độ lớn

Với $\sqrt[3]{2}$ và một số số khác, các phương pháp khác cho các cận hữu hiệu với số mũ nhỏ hơn bậc (Chương 10). Định lý Baker cho một số mũ hữu hiệu nhỏ hơn $n$ một chút với mỗi $\alpha$ có bậc $n \geq 3$. Xét một $\alpha$ tổng quát và mọi số mũ lớn hơn $\frac n2 + 1$, hoặc mọi số mũ lớn hơn $2$. Ta không biết cận hữu hiệu nào cho trường hợp này trong các tài liệu đã qua phản biện (ngày 24 tháng 12 năm 2026). Một bản thảo ngày 11 tháng 12 năm 2026 khẳng định một dạng hữu hiệu của giả thuyết Vojta về độ cao trên các trường số [@openai2026al]. Nó chưa qua phản biện. Việc nó cũng sẽ cho một hằng số tính được trong định lý Roth về xấp xỉ là nhận xét của quyển sách này, và không có gì trong sách dựa vào nó.

::: check chk:dsie-ineffective
1. Một người bạn nói: “Lấy $\varepsilon = \frac1{10}$, tính $Q_0$ và thử mọi $q < Q_0$. Khi đó bạn có mọi nghiệm.” Điều gì sai ở đây?
2. Cho $\tau = 3$ và cho $\frac pq$ là một nghiệm với $q = 1000$. Nghiệm tiếp theo có thể ở đâu?
3. Cận $1/c(\alpha)$ của $q^{\tau - n}$ từ định lý Liouville có hữu hiệu không?
:::
