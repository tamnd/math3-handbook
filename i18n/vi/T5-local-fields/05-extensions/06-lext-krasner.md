---
title: "Bổ đề Krasner"
source: content/T5-local-fields/05-extensions/06-lext-krasner.md
source_hash: "86a27cc7"
translator: agent
reviewed_by: ""
---

Một hệ số của một đa thức trên $\mathbb{Q}_p$ chỉ được biết với một sai số nhỏ. Điều gì xảy ra với các nghiệm, và với trường mà một nghiệm sinh ra, nếu ta thay đổi các hệ số một chút? Đối với các nghiệm, câu trả lời là một ước lượng. Như trong Chương 3, $\lVert g \rVert$ là giá trị tuyệt đối lớn nhất của một hệ số của $g(x)$.

::: lemma lem:lext-continuity (Các nghiệm phụ thuộc liên tục vào các hệ số) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $M$ là một trường có giá trị tuyệt đối phi Archimedes. Cho $g, h \in M[x]$ là các đa thức bậc $n$ có hệ số cao nhất 1, và giả sử $h(x)$ là tích của các nhân tử bậc nhất trên $M$. Với mỗi nghiệm $\alpha \in M$ của $g(x)$ có một nghiệm $\beta$ của $h(x)$ thỏa mãn
$$ \lvert \alpha - \beta \rvert \leq \bigl( \lVert g - h \rVert \cdot \max(1, \lvert \alpha \rvert)^{n - 1} \bigr)^{1/n} . $$ {#eq:lext-continuity}
:::

::: proof
Viết $h(x) = \prod_i(x - \beta_i)$. Đa thức $g - h$ có bậc không vượt quá $n - 1$, nên
$$ \prod_{i = 1}^{n} \lvert \alpha - \beta_i \rvert = \lvert h(\alpha) \rvert = \lvert h(\alpha) - g(\alpha) \rvert \leq \lVert g - h \rVert \cdot \max(1, \lvert \alpha \rvert)^{n - 1} . $$
Ít nhất một trong $n$ thừa số ở vế trái không vượt quá căn bậc $n$ của vế phải.
:::

Số mũ $\frac1n$ là cần thiết. Với $g = x^n$ và $h = x^n - \pi$, nghiệm $0$ của $g(x)$ cách mỗi nghiệm của $h(x)$ một khoảng $\lvert \pi \rvert^{1/n}$.

Đối với các số thực, một thay đổi nhỏ từ $x^2$ sang $x^2 + \varepsilon$ làm trường của một nghiệm chuyển từ $\mathbb{R}$ sang $\mathbb{C}$. Đối với một đa thức có nghiệm bội, điều này cũng xảy ra trên $\mathbb{Q}_p$: các nghiệm của $x^2 - \varepsilon$ sinh ra những trường khác nhau với những $\varepsilon$ nhỏ khác nhau. Nếu các nghiệm đôi một khác nhau thì trường không đổi khi các hệ số thay đổi đủ ít. Lý do là định lý sau.

::: theorem thm:lext-krasner (Bổ đề Krasner)
Cho $K$ là một trường đầy đủ phi Archimedes, và cho $a, b \in \bar K$ với $a$ [[separable-element|tách được]] trên $K$. Giả sử
$$ \lvert b - a \rvert < \lvert a' - a \rvert \quad \text{với mọi phần tử liên hợp } a' \neq a \text{ của } a \text{ trên } K . $$ {#eq:lext-krasner}
Khi đó $K(a) \subseteq K(b)$.
:::

::: proof
Cho $a''$ là một phần tử liên hợp của $a$ trên $K(b)$. Có một đẳng cấu $\sigma \colon K(b, a) \to K(b, a'')$ trên $K(b)$ với $\sigma(a) = a''$. Nó bảo toàn giá trị tuyệt đối (@cor:lext-conjugates), nên
$$ \lvert b - a'' \rvert = \lvert \sigma(b - a) \rvert = \lvert b - a \rvert . $$
Khi đó $\lvert a'' - a \rvert \leq \max(\lvert a'' - b \rvert, \lvert b - a \rvert) = \lvert b - a \rvert$. Ngoài ra, $a''$ là một phần tử liên hợp của $a$ trên $K$. Theo @eq:lext-krasner, điều này chỉ có thể xảy ra khi $a'' = a$. Vậy $a$ không có phần tử liên hợp nào khác trên $K(b)$. Vì $a$ tách được trên $K(b)$ nên nó nằm trong $K(b)$.
:::

::: lean thm:lext-krasner
:::

**Bổ đề Krasner** nói rằng một điểm $b$ ở gần $a$ chứa đủ thông tin để tìm lại $a$: từ $b$ và các phần tử của $K$, ta có thể tính $a$ bằng các phép toán của trường. @fig:lext-krasner cho thấy đĩa này. Đó là đĩa lớn nhất có thể mà không chứa phần tử liên hợp nào khác.

::: figure fig:lext-krasner {fig=t5-lext-krasner width=0.9}
Các phần tử liên hợp $a$, $a'$, $a''$ của $a = \sqrt[3]2$ trên $\mathbb{Q}_2$. Hai phần tử bất kỳ trong số đó cách nhau $2^{-1/3}$. Đĩa mở tâm $a$ với bán kính này không chứa phần tử liên hợp nào khác. Với mỗi phần tử đại số $b$ trong đĩa này, trường $K(b)$ chứa $K(a)$. Phần tử $a$ là phần tử duy nhất trong ba phần tử mà $K(b)$ bắt buộc phải chứa.
:::

::: proposition prop:lext-near-polynomials (Các đa thức gần nhau cho cùng các trường) {lean="none: chứng minh cần tính liên tục của các nghiệm, mà thư viện này chưa phát biểu"}
Cho $K$ là một trường đầy đủ phi Archimedes, và cho $g \in K[x]$ là một đa thức bất khả quy, tách được, có hệ số cao nhất 1 và có bậc $n \geq 2$. Cho $a$ là một nghiệm của $g(x)$ trong $\bar K$, gọi $\rho$ là khoảng cách nhỏ nhất từ $a$ đến một nghiệm khác, và đặt $R = \max(1, \lvert a \rvert)$. Cho $h \in K[x]$ là một đa thức bậc $n$ có hệ số cao nhất 1 thỏa mãn
$$ \lVert g - h \rVert < \frac{\rho^n}{R^{n - 1}} . $$ {#eq:lext-krasner-bound}
Khi đó $h(x)$ bất khả quy và tách được, và nó có một nghiệm $b$ với $\lvert a - b \rvert < \rho$ và $K(b) = K(a)$.
:::

::: proof
Áp dụng @lem:lext-continuity trong $\bar K$, ta được một nghiệm $b$ của $h(x)$ với $\lvert a - b \rvert < \rho$. Theo bổ đề Krasner, $K(a) \subseteq K(b)$. Do đó
$$ n = [K(a) : K] \leq [K(b) : K] \leq n , $$
nên $K(a) = K(b)$, và $h(x)$ là đa thức tối tiểu của $b$. Mọi phần tử của mở rộng tách được $K(a)$ đều tách được, nên $h(x)$ tách được.
:::

Các số $\rho$ và $R$ không phụ thuộc vào cách chọn nghiệm $a$, vì các phần tử liên hợp có cùng độ lớn.

::: example ex:lext-near-cubic (Các trường gần $\sqrt[3]2$)
Xét $g(x) = x^3 - 2$ trên $\mathbb{Q}_2$. Các nghiệm là $a$, $a\zeta$ và $a\zeta^2$ với $\zeta^2 + \zeta + 1 = 0$. Phần tử $1 - \zeta$ khả nghịch, vì chuẩn của nó bằng $3$. Vậy $\rho = \lvert a \rvert = 2^{-1/3}$ và $R = 1$, và cận là $\rho^3 = \frac12$. Ta có thể thay đổi ba hệ số bằng các bội của $4$, và trường $\mathbb{Q}_2(\sqrt[3]2)$ không đổi. Chẳng hạn, $x^3 + 4x + 6$ có một nghiệm trong $\mathbb{Q}_2(\sqrt[3]2)$ sinh ra trường này.

Cận này là điều kiện đủ nhưng không phải là điều kiện cần. Trong @sec:lunr-tame, ta chứng tỏ rằng mọi đa thức bậc ba có đa giác Newton chỉ gồm một cạnh, với hệ số góc $-\frac13$, đều cho cùng một trường, ví dụ như $x^3 + 2x + 2$.
:::

::: corollary cor:lext-number-field (Các trường địa phương đến từ các trường số) {lean="none: chứng minh cần mệnh đề về các đa thức gần nhau, mà thư viện này chưa phát biểu"}
Cho $E$ là một mở rộng của $\mathbb{Q}_p$ có bậc hữu hạn $n$. Có một trường số $F \subseteq E$ có bậc $n$ trên $\mathbb{Q}$ và trù mật trong $E$. Vậy $E$ là bổ sung đầy đủ của $F$ tại một chỗ nằm trên $p$.
:::

::: proof
Với $n = 1$, ta lấy $F = \mathbb{Q}$. Cho $n \geq 2$, và viết $E = \mathbb{Q}_p(a)$ với đa thức tối tiểu $g(x)$ của $a$ (@thm:sepn-primitive-element). Vì $\mathbb{Q}$ trù mật trong $\mathbb{Q}_p$ nên có một đa thức $h \in \mathbb{Q}[x]$ bậc $n$ có hệ số cao nhất 1 thỏa mãn @eq:lext-krasner-bound. Nó có một nghiệm $b$ với $\mathbb{Q}_p(b) = E$, và nó bất khả quy trên $\mathbb{Q}_p$, nên cũng bất khả quy trên $\mathbb{Q}$. Do đó $F = \mathbb{Q}(b)$ có bậc $n$. Các phần tử $1, b, \dots, b^{n - 1}$ là một cơ sở của $E$ trên $\mathbb{Q}_p$, và $\mathbb{Q}$ trù mật trong $\mathbb{Q}_p$. Vậy $F = \bigoplus \mathbb{Q}b^i$ trù mật trong $E$, và ta áp dụng @cor:lcmp-recognize.
:::

Như vậy, mọi trường địa phương có đặc số $0$ đều là một bổ sung đầy đủ của một trường số (@thm:lcdv-classification).

::: check chk:lext-krasner
1. Cho $a = \sqrt3 \in \bar{\mathbb{Q}}_5$. Bổ đề Krasner áp dụng được với bán kính nào? Hãy nêu một phần tử $b \in \mathbb{Q}_5(\sqrt3)$, $b \neq a$, nằm trong đĩa này.
2. Cho $K = \mathbb{F}_p((t))$, $a^p = t$ và $b = 0$. Giả thiết nào của định lý không được thỏa mãn, và kết luận có đúng không?
3. Tính cận của @prop:lext-near-polynomials cho $x^2 - 5$ trên $\mathbb{Q}_2$. Hãy dùng $x^2 - 9$ để chứng tỏ rằng cận này là chặt trong trường hợp này.
:::
