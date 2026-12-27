---
title: "PA chứng minh được điều gì"
source: content/F13-proof-theory/04-gentzen/07-gent-jump.md
source_hash: "37e2ef14"
translator: agent
reviewed_by: ""
---

Lý thuyết $\mathsf{PA}$ chứng minh quy nạp siêu hạn đến $\omega$ cho mỗi công thức, vì đó là quy nạp thông thường (@ex:onot-ti-omega). Lý thuyết này có thể đi xa đến đâu? Hai phép quy nạp lồng nhau cho ta $\omega^2$, ba phép quy nạp cho ta $\omega^3$. Gentzen đã tìm ra một mẹo đi được xa hơn nhiều. Một phép quy nạp cho một công thức phức tạp hơn thay cho một phép quy nạp dài cho một công thức đơn giản, và mỗi lần dùng mẹo này nâng $\alpha$ lên thành $\omega^\alpha$.

## Các luật của mã

Trong mục này, ta làm việc trong $\mathsf{PA}(X)$. Các công thức $A$ là công thức của $\mathcal{L}_A(X)$ và có thể có thêm các biến tự do mà ta không viết ra. Các chữ Hy Lạp là biến cho các mã, và các lượng từ đối với chúng chạy trên các mã, như trong @def:onot-ti-schema. Các phép toán trên các mã đại diện cho bản dịch của các ký hiệu hàm tương ứng trong $\mathsf{PRA}$. Theo @prop:onot-arithmetization, $\mathsf{PRA}$ chứng minh các luật của thứ tự và của các phép toán, nên $\mathsf{PA}(X)$ chứng minh các bản dịch của những luật ấy. Từ đây ta dùng điều này mà không nhắc lại. Ta cần thêm ba điều thuộc loại này. Gọi $\omega^\xi \cdot n$ là mã có $n$ số hạng $\omega^\xi$.

::: lemma lem:gent-blocks (Tổng và khối) {lean="none: Mathlib không có lý thuyết PRA"}
Lý thuyết $\mathsf{PRA}$ chứng minh với mọi mã rằng:

1. nếu $\eta \preceq \zeta$ thì $\zeta = \eta + \delta$ với một mã $\delta$ nào đó;
2. nếu $\zeta \prec \eta + \gamma$ thì $\zeta \prec \eta$, hoặc $\zeta = \eta + \delta$ với một $\delta \prec \gamma$ nào đó;
3. nếu $\delta \prec \omega^\xi$ và $\delta \ne 0$ thì có $\xi' \prec \xi$ và một số $n$ với $\delta \prec \omega^{\xi'} \cdot n$.
:::

::: proof
*Phần 1.* Ta dùng quy nạp theo một cận cho số của $\eta$ và số của $\zeta$. Với $\eta = 0$, lấy $\delta = \zeta$. Gọi $\omega^a$ là số hạng đầu tiên của $\eta$ và $\eta_0$ là phần còn lại, gọi $\omega^b$ là số hạng đầu tiên của $\zeta$ và $\zeta_0$ là phần còn lại. Khi đó $a \preceq b$. Nếu $a \prec b$ thì mọi số mũ của $\eta$ đều nhỏ hơn $b$. Theo @eq:onot-ordinary-sum, $\zeta$ hấp thụ $\eta$, nên $\eta + \zeta = \zeta$, và ta lấy $\delta = \zeta$. Nếu $a = b$ thì $\eta_0 \preceq \zeta_0$, và giả thiết quy nạp cho ta $\zeta_0 = \eta_0 + \delta$. Không số mũ nào của $\zeta_0$ lớn hơn $a$. Vì vậy $\delta$ không hấp thụ số hạng $\omega^a$, và $\eta + \delta = \omega^a + (\eta_0 + \delta) = \zeta$. Trong mỗi trường hợp, $\delta$ là một phần ở cuối của $\zeta$. Vậy số của $\delta$ nhiều nhất là số của $\zeta$, và mọi lượng từ trong phép quy nạp đều bị chặn.

*Phần 2.* Nếu không có $\zeta \prec \eta$, ta lấy $\delta$ từ phần 1. Nếu $\gamma \preceq \delta$ thì $\eta + \gamma \preceq \eta + \delta = \zeta$, và điều này sai. Vậy $\delta \prec \gamma$.

*Phần 3.* Gọi $\xi'$ là số mũ đầu tiên của $\delta$, và lấy $n$ lớn hơn số các số hạng của $\delta$ một đơn vị. Từ $\delta \prec \omega^\xi$ ta được $\xi' \prec \xi$. Không số mũ nào của $\delta$ lớn hơn $\xi'$. Hãy so sánh $\delta$ với $\omega^{\xi'} \cdot n$ từ bên trái. Ở chỗ khác nhau đầu tiên, $\delta$ có một số mũ nhỏ hơn, hoặc $\delta$ đã hết.
:::

## Bước nhảy

Cách thông thường để chứng minh rằng $A$ đúng ở dưới $\eta + \omega^\xi$ là đi từng bước một từ $\eta$ đến đó. Ý tưởng ở đây là xem xét chính bước đi. Với những $\xi$ nào, ta luôn có thể đi thêm một đoạn dài $\omega^\xi$?

Với một công thức $A(x)$, đặt
$$ A'(\xi) \; = \; \forall \eta \, \bigl( \forall \zeta \prec \eta \; A(\zeta) \rightarrow \forall \zeta \prec \eta + \omega^\xi \; A(\zeta) \bigr) . $$ {#eq:gent-jump}
Ta gọi $A'$ là **bước nhảy Gentzen** của $A$. Công thức này nói: từ một chỗ $\eta$ bất kỳ, nếu $A$ đúng ở dưới $\eta$ thì $A$ đúng ở dưới $\eta + \omega^\xi$ (@fig:gent-jump).

::: figure fig:gent-jump {fig=f13-gent-jump width=1.0}
Công thức $A'(\xi)$ cho phép nhảy từ một $\eta$ bất kỳ đến $\eta + \omega^\xi$. Chứng minh của $A'(\xi)$ lấy một đích $\zeta$ ở dưới $\eta + \omega^\xi$. Có một $\xi'$ nhỏ hơn và một số $n$ sao cho $n$ bước nhảy với độ dài $\omega^{\xi'}$ vượt qua đích này.
:::

::: example ex:gent-jump-two (Bước nhảy với các số mũ nhỏ)
Công thức $A'(0)$ nói: nếu $A$ đúng với mọi mã ở dưới $\eta$ thì $A$ cũng đúng với $\eta$, vì $\omega^0 = 1$. Đó là $\mathrm{Prog}(A)$ nói theo cách khác. Công thức $A'(1)$ nói: nếu $A$ đúng ở dưới $\eta$ thì $A$ đúng ở dưới $\eta + \omega$, tức là đúng cả với $\eta, \eta + 1, \eta + 2, \dots$. Công thức $A'(2)$ nói: nếu $A$ đúng ở dưới $\eta$ thì $A$ đúng ở dưới $\eta + \omega^2$, tức là đúng với thêm vô hạn khối có độ dài $\omega$. Mã $\eta$ là tùy ý. Vì vậy ta có thể dùng $A'(1)$ một lần nữa ở chỗ $\eta + \omega$, và đó là cách mà $A'(1)$ dẫn đến $A'(2)$.
:::

::: lemma lem:gent-jump (Bước nhảy của Gentzen) {lean="none: Mathlib không có số học Peano cùng với các chứng minh của nó"}
Với mỗi công thức $A(x)$ của $\mathcal{L}_A(X)$, lý thuyết $\mathsf{PA}(X)$ chứng minh:

1. công thức $\mathrm{Prog}(A) \rightarrow \mathrm{Prog}(A')$;
2. công thức $\mathrm{TI}(\alpha, A') \rightarrow \mathrm{TI}(\omega^\alpha, A)$ với mọi mã $\alpha$.

Nếu $A$ không có $X$ thì $\mathsf{PA}$ chứng minh cả hai.
:::

::: proof
*Phần 1.* Giả sử $\mathrm{Prog}(A)$, và giả sử $A'(\xi')$ đúng với mọi $\xi' \prec \xi$. Ta phải chỉ ra $A'(\xi)$. Cho $\eta$ là một mã sao cho $A(\zeta)$ đúng với mọi $\zeta \prec \eta$. Vì $A$ lũy tiến, $A(\eta)$ cũng đúng. Bây giờ cho $\zeta \prec \eta + \omega^\xi$. Nếu $\zeta \prec \eta$ thì không phải làm gì. Trong trường hợp còn lại, $\zeta = \eta + \delta$ với $\delta \prec \omega^\xi$, theo @lem:gent-blocks. Nếu $\delta = 0$ thì $\zeta = \eta$. Với $\xi = 0$, đây là khả năng duy nhất, vì $\omega^0 = 1$.

Cho $\delta \ne 0$. Theo bổ đề ấy, có $\xi' \prec \xi$ và $n$ với $\delta \prec \omega^{\xi'} \cdot n$. Gọi $B(k)$ là công thức
$$ \forall \zeta \prec \eta + \omega^{\xi'} \cdot k \;\; A(\zeta) . $$
Công thức $B(0)$ đúng theo cách chọn $\eta$. Nếu $B(k)$ đúng, ta dùng $A'(\xi')$ cho chỗ $\eta + \omega^{\xi'} \cdot k$. Nó cho ta $B(k + 1)$, vì $(\eta + \omega^{\xi'} \cdot k) + \omega^{\xi'} = \eta + \omega^{\xi'} \cdot (k + 1)$. Theo quy nạp thông thường, $B(n)$ đúng. Vì $\eta + \delta \prec \eta + \omega^{\xi'} \cdot n$, ta được $A(\eta + \delta)$.

*Phần 2.* Giả sử $\mathrm{TI}(\alpha, A')$ và $\mathrm{Prog}(A)$. Theo phần 1, $A'$ lũy tiến, nên $A'(\xi)$ đúng với mọi $\xi \prec \alpha$. Vì $A'$ lũy tiến, $A'(\alpha)$ cũng đúng. Lấy $\eta = 0$. Không mã nào nhỏ hơn 0, nên $A'(\alpha)$ cho ta $A(\zeta)$ với mọi $\zeta \prec 0 + \omega^\alpha = \omega^\alpha$.
:::

Số mũ $\xi$ có thể là 0, là một số kế tiếp hoặc là một số giới hạn, và một lập luận chung bao quát cả hai trường hợp sau. Với $\xi = \xi_0 + 1$, giá trị lớn nhất có thể có của $\xi'$ là $\xi_0$, và bước nhảy với độ dài $\omega^{\xi_0 + 1}$ là một dãy các bước nhảy với độ dài $\omega^{\xi_0}$. Với một số giới hạn $\xi$, số mũ $\xi'$ phụ thuộc vào đích.

## Đến từng mã

::: theorem thm:gent-lower ($\mathsf{PA}$ chứng minh quy nạp siêu hạn ở dưới $\varepsilon_0$) {lean="none: Mathlib không có số học Peano cùng với các chứng minh của nó"}
Với mỗi mã $\alpha$ và mỗi công thức $A(x)$ của $\mathcal{L}_A(X)$, ta có $\mathsf{PA}(X) \vdash \mathrm{TI}(\alpha, A)$. Nếu $A$ không có $X$ thì $\mathsf{PA} \vdash \mathrm{TI}(\alpha, A)$.
:::

::: proof
Đặt $e_0 = \omega$ và $e_{k + 1} = \omega^{e_k}$. Ta chỉ ra bằng quy nạp theo $k$ rằng $\mathrm{TI}(e_k, A)$ là một định lý với mọi công thức $A$. Với $k = 0$, đó là @ex:onot-ti-omega. Nếu khẳng định đúng với $k$ thì nó đúng cho công thức $A'$. Vậy $\mathrm{TI}(e_k, A')$ là một định lý, và theo @lem:gent-jump, $\mathrm{TI}(e_{k + 1}, A)$ là một định lý.

Mỗi mã $\alpha$ nhỏ hơn một $e_k$ nào đó, vì $\varepsilon_0$ là cận trên nhỏ nhất của các $e_k$ (@prop:oar-epsilon-zero). Lý thuyết này chứng minh công thức đóng đúng $\alpha \prec e_k$, theo @lem:hilp-computes. Theo tính bắc cầu của thứ tự, $\mathrm{TI}(e_k, A)$ kéo theo $\mathrm{TI}(\alpha, A)$.
:::

Phép quy nạp theo $k$ trong chứng minh này là của ta, và nó không ở bên trong $\mathsf{PA}$. Với mỗi $k$, có một chứng minh trong $\mathsf{PA}$ của $\mathrm{TI}(e_k, A)$, và chứng minh ấy dùng quy nạp thông thường cho một công thức được tạo ra bằng $k$ bước nhảy. Các chứng minh này không có một dạng chung mà $\mathsf{PA}$ có thể phát biểu cho mọi $k$ trong một câu, vì các công thức $A, A', A'', \dots$ ngày càng phức tạp. Nếu $A$ là một công thức $\Pi_n$ với $n \ge 1$ thì $A'$ tương đương với một công thức $\Pi_{n + 1}$ (@exr:gent-jump-quantifiers).

::: example ex:gent-omega-square ($\mathrm{TI}(\omega^2, A)$ theo từng bước)
Nhờ bước nhảy, quy nạp siêu hạn đến $\omega^2$ cho $A$ suy ra được từ quy nạp siêu hạn đến 2 cho $A'$. Ta chỉ cần $A'(0)$, $A'(1)$ và $A'(2)$. Hãy viết chứng minh ấy trong $\mathsf{PA}(X)$ mà không dùng bổ đề tổng quát.

1. Giả sử $\mathrm{Prog}(A)$.
2. *$A'(0)$.* Nếu $A$ đúng ở dưới $\eta$ thì ta có $A(\eta)$ theo bước 1. Vậy $A$ đúng ở dưới $\eta + 1$.
3. *$A'(1)$.* Giả sử $A$ đúng ở dưới $\eta$. Bằng quy nạp thông thường theo $k$ và bước 2, $A$ đúng ở dưới $\eta + k$ với mỗi số $k$. Mỗi mã ở dưới $\eta + \omega$ thì ở dưới một $\eta + k$ nào đó.
4. *$A'(2)$.* Giả sử $A$ đúng ở dưới $\eta$. Bằng quy nạp thông thường theo $k$ và bước 3, $A$ đúng ở dưới $\eta + \omega \cdot k$ với mỗi $k$. Mỗi mã ở dưới $\eta + \omega^2$ thì ở dưới một $\eta + \omega \cdot k$ nào đó.
5. Lấy $\eta = 0$ trong bước 4. Khi đó $A$ đúng ở dưới $\omega^2$.

Ta dùng hai phép quy nạp, trong bước 3 và bước 4. Với $\omega^3$, thêm một bước cùng dạng là đủ. Với $\omega^\omega$, cách này không dùng được, vì ta sẽ cần vô hạn bước. Ở đó bổ đề tổng quát giúp ta: $\mathrm{TI}(\omega, A')$ là một phép quy nạp chung qua tất cả các bước này, và công thức $A'$ của nó có thêm một lượng từ.
:::

::: corollary cor:gent-ordinal-of-pa (Số thứ tự của số học Peano) {lean="none: Mathlib không có số học Peano cùng với các chứng minh của nó"}
Số thứ tự chứng minh của $\mathsf{PA}(X)$ là $\varepsilon_0$. Cận trên nhỏ nhất trong định nghĩa không đạt được.
:::

::: proof
Theo @thm:gent-ordinal, mỗi thứ tự trong định nghĩa có kiểu nhỏ hơn $\varepsilon_0$. Vậy số thứ tự này nhiều nhất là $\varepsilon_0$, và nếu nó là $\varepsilon_0$ thì nó không đạt được. Bây giờ cho $\alpha$ là một mã với $\alpha \ne 0$. Quan hệ $\prec_\alpha$ là đệ quy nguyên thủy. Nó là một thứ tự tốt trên các mã nhỏ hơn $\alpha$, và kiểu của nó là $\alpha$ theo @thm:onot-order-type. Lý thuyết $\mathsf{PA}(X)$ chứng minh $\mathrm{TI}(\alpha, B)$ cho công thức $B(x) = (x \prec \alpha \rightarrow X(x))$, theo @thm:gent-lower. Theo @lem:gent-two-forms, nó chứng minh $\mathrm{TI}_{\prec_\alpha}(X)$. Vậy mỗi số thứ tự $\alpha$ với $0 < \alpha < \varepsilon_0$ là một trong các kiểu ấy.
:::

Hai nửa khớp với nhau, không để lại khoảng trống nào. Cận trên đến từ phép khử cắt, trong đó mỗi đơn vị của hạng cắt tốn một hàm mũ. Cận dưới đến từ bước nhảy, trong đó mỗi hàm mũ tốn thêm một lượng từ trong công thức của phép quy nạp. Hai cái giá này là một. Theo @thm:gent-cut-elimination và @thm:gent-boundedness, một chứng minh của $\mathrm{TI}(e_k, X)$ cần các phép cắt có hạng tăng theo $k$. Chứng minh ở trên có các phép cắt ấy: đó là các phép cắt trên những công thức sinh ra từ $X$ qua $1, 2, \dots, k$ bước nhảy.

::: check chk:gent-jump

1. Diễn đạt $A'(1)$ và $\mathrm{TI}(1, A')$ bằng lời. Từ đó suy ra trường hợp nào của quy nạp siêu hạn cho $A$?
2. Cho $A(x)$ là công thức $x = x$. Những công thức nào trong các công thức $A'(\xi)$ là đúng?
3. Chứng minh của @thm:gent-lower dùng bao nhiêu bước nhảy cho $\alpha = \omega^{\omega^\omega} + 1$?
4. Phần 1 của @lem:gent-jump dùng quy nạp thông thường ở đâu, và cho công thức nào?
:::
