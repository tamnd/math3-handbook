---
title: "PA chứng minh rằng các hàm này là toàn phần"
source: content/F13-proof-theory/05-provably-total/05-ptot-lower.md
source_hash: "d3f1a7bf"
translator: agent
reviewed_by: ""
---

Số $F_{\omega^\omega}(5)$ là một số mà không máy nào sẽ in ra được. Liệu $\mathsf{PA}$ có chứng minh được rằng nó tồn tại, và rằng $F_{\omega^\omega}(n)$ tồn tại với mỗi $n$ không? Mục này chỉ ra rằng $\mathsf{PA}$ làm được điều đó, với mỗi $\alpha < \varepsilon_0$ ở chỗ của $\omega^\omega$. Trước hết ta cần một công thức nói rằng “$F_\alpha(n) = y$”.

## Đồ thị viết thành một công thức

Định nghĩa của $F_\alpha$ là một phép đệ quy dọc theo các số thứ tự, và một công thức số học không thể nhắc đến chính nó. Nhưng một công thức có thể nói về một phép tính hữu hạn. Các đường đi của mục trước là những phép tính như vậy, và các bước của chúng đơn giản.

Trong $\mathsf{PRA}$, các mã là các số, còn phần tử $a[n]$, tổng và lũy thừa là các ký hiệu hàm (@prop:onot-arithmetization). Quy tắc @eq:ptot-hardy-step biến một trạng thái $(a, n)$ thành trạng thái tiếp theo. Ta cho quy tắc này giữ nguyên các trạng thái $(0, n)$. Đây là một hàm đệ quy nguyên thủy trên các cặp, và phép lặp của nó cũng vậy. Do đó có các ký hiệu hàm $\operatorname{cd}$ và $\operatorname{nb}$ sao cho
$$ \bigl( \operatorname{cd}(a, n, i), \; \operatorname{nb}(a, n, i) \bigr) \quad \text{là trạng thái sau } i \text{ bước từ } (a, n) . $$ {#eq:ptot-states}
Chẳng hạn, trong đường đi của @ex:ptot-hardy-walk, $\operatorname{cd}(\omega^2, 1, 4) = \omega$ và $\operatorname{nb}(\omega^2, 1, 4) = 3$. Bây giờ ta viết
$$ \begin{aligned} H_a(n) = y \quad &\text{thay cho} \quad \exists i \, \bigl( \operatorname{cd}(a, n, i) = 0 \wedge \operatorname{nb}(a, n, i) = y \bigr) , \\ F_a(n) = y \quad &\text{thay cho} \quad H_{\hat{\omega}^a}(n) = y . \end{aligned} $$ {#eq:ptot-graph}
Ở đây $\hat{\omega}^a$ là mã của lũy thừa của $\omega$ với số mũ $a$. Đây là hai công thức, và $a$ là một biến trong chúng. Vậy một công thức nói về tất cả các hàm $F_a$ cùng một lúc. Theo phần 2 của @thm:ptot-hardy, công thức này đúng với các giá trị đúng của hàm và chỉ với các giá trị ấy.

Một lý thuyết không biết một công thức được viết ra để nói điều gì. Nó phải chứng minh rằng công thức ấy có các tính chất mà ta mong đợi.

::: lemma lem:ptot-graph ($\mathsf{PRA}$ biết gì về hệ thống phân cấp) {lean="none: Mathlib không có lý thuyết PRA"}
Lý thuyết $\mathsf{PRA}$ chứng minh các điều sau với mọi mã $a, b$ và mọi số $n, y, z$:

1. nếu $H_a(n) = y$ và $H_a(n) = z$ thì $y = z$;
2. ta có $H_0(n) = n$, và $H_{a + 1}(n) = y \leftrightarrow H_a(n + 1) = y$, và $H_a(n) = y \leftrightarrow H_{a[n]}(n) = y$ nếu $a$ là mã giới hạn;
3. nếu $b + a$ là tổng chuẩn thì $H_{b + a}(n) = y \leftrightarrow \exists z \, \bigl( H_a(n) = z \wedge H_b(z) = y \bigr)$;
4. ta có $F_0(n) = n + 1$, và $F_a(n) = y \leftrightarrow F_{a[n]}(n) = y$ nếu $a$ là mã giới hạn. Còn $F_{a + 1}(n) = y$ đúng khi và chỉ khi có các dãy $z_0, \dots, z_{n + 1}$ và $i_0, \dots, i_n$ với hai tính chất sau. Ta có $z_0 = n$ và $z_{n + 1} = y$. Với mỗi $j \le n$, đường đi từ $(\hat{\omega}^a, z_j)$ đến mã 0 sau đúng $i_j$ bước, và số lúc ấy là $z_{j + 1}$.
:::

::: proof

1. Khi đã đến mã 0, trạng thái không thay đổi nữa. Vậy nếu mã là 0 sau $i$ bước và sau $j$ bước, với $i \le j$, thì hai số bằng nhau, bằng quy nạp theo $j$.
2. Trạng thái sau $i + 1$ bước từ $(a, n)$ chính là trạng thái sau $i$ bước từ trạng thái tiếp theo của $(a, n)$. Đây là một phép quy nạp theo $i$. Ba khẳng định ứng với ba loại mã.
3. Một bước chỉ thay đổi số hạng cuối của một mã. Vậy chừng nào đường đi từ $(a, n)$ chưa đến 0, đường đi từ $(b + a, n)$ có cùng các số, và các mã của nó có $b$ đứng trước:
$$ \operatorname{cd}(b + a, n, i) = b + \operatorname{cd}(a, n, i) , \qquad \operatorname{nb}(b + a, n, i) = \operatorname{nb}(a, n, i) . $$
Đây là một phép quy nạp theo $i$. Khi đường đi thứ nhất đến $(0, z)$, đường đi thứ hai ở tại $(b, z)$ và đi tiếp từ đó.

4. Hai khẳng định đầu là phần 2 cho $\hat{\omega}^0 = 1$ và cho mã giới hạn $\hat{\omega}^a$. Với khẳng định thứ ba, đường đi từ $\hat{\omega}^{a + 1}$ chuyển sang tổng của $n + 1$ bản sao của $\hat{\omega}^a$. Áp dụng phần 3 lần lượt cho từng bản sao. Theo một chiều, một phép tìm kiếm bị chặn tìm ra các số $z_j$ và $i_j$ trong đường đi từ $(\hat{\omega}^{a + 1}, n)$. Theo chiều kia, ta chỉ ra bằng quy nạp theo $j$ rằng sau $1 + i_0 + \dots + i_{j - 1}$ bước, đường đi này ở tại $n + 1 - j$ bản sao của $\hat{\omega}^a$ với số $z_j$. Đây là một công thức không có lượng từ. Các số $i_j$ phải có mặt trong phát biểu, vì nói chung $\mathsf{PRA}$ không thể gom chúng lại từ $n + 1$ khẳng định riêng rẽ rằng chúng tồn tại.
:::

Mọi phép quy nạp ở đây đều dành cho các công thức không có lượng từ. Vậy $\mathsf{PRA}$ biết giá trị của các hàm phụ thuộc vào nhau như thế nào. Điều mà nó không biết là các giá trị ấy tồn tại.

## Sự tồn tại nhờ quy nạp siêu hạn

Gọi $D(a)$ là công thức
$$ D(a) \; = \; \forall n \, \exists i \; \operatorname{cd}(a, n, i) = 0 . $$ {#eq:ptot-ends}
Nói bằng lời, đường đi Hardy từ mã $a$ kết thúc, dù nó bắt đầu với số nào. Vậy $D(a)$ nói rằng $H_a$ là toàn phần, và $D(\hat{\omega}^a)$ nói rằng $F_a$ là toàn phần.

::: theorem thm:ptot-fast-total ($\mathsf{PA}$ chứng minh rằng $F_\alpha$ là toàn phần) {lean="none: Mathlib không có số học Peano cùng với các chứng minh của nó"}
Với mỗi mã $\alpha$ dưới $\varepsilon_0$, ta có $\mathsf{PA} \vdash D(\bar{\alpha})$ và $\mathsf{PA} \vdash D(\hat{\omega}^{\bar\alpha})$. Vậy $H_\alpha$ và $F_\alpha$ là toàn phần chứng minh được trong $\mathsf{PA}$.
:::

::: proof
*Công thức $D$ lũy tiến.* Ta lập luận trong $\mathsf{PA}$. Cho $a$ là một mã sao cho $D(b)$ đúng với mọi $b \prec a$. Ta chỉ ra $D(a)$, vậy cho trước $n$.

- Nếu $a = 0$ thì ta lấy $i = 0$.
- Nếu $a = b + 1$ thì trạng thái tiếp theo là $(b, n + 1)$. Theo $D(b)$ cho số $n + 1$, đường đi từ đó kết thúc sau $i$ bước, với một $i$ nào đó. Vậy đường đi từ $(a, n)$ kết thúc sau $i + 1$ bước.
- Nếu $a$ là mã giới hạn thì trạng thái tiếp theo là $(a[n], n)$ với $a[n] \prec a$. Theo $D(a[n])$ cho số $n$, đường đi cũng kết thúc.

Vậy $\mathsf{PA} \vdash \mathrm{Prog}(D)$ theo nghĩa của @def:onot-ti-schema.

*Phép quy nạp.* Cho $\beta$ là một mã. Theo @thm:gent-lower, $\mathsf{PA} \vdash \mathrm{TI}(\beta + 1, D)$. Kết hợp hai định lý này, ta được $D(x)$ với mọi $x \prec \beta + 1$, và do đó được $D(\bar{\beta})$. Lấy $\beta = \alpha$ và $\beta = \omega^\alpha$.

*Một chương trình.* Gọi $R(n, i)$ là công thức $\operatorname{cd}(\hat{\omega}^{\bar\alpha}, n, i) = 0$, và đặt $u(n, i) = \operatorname{nb}(\hat{\omega}^{\bar\alpha}, n, i)$. Chương trình $e$ của @lem:ptot-search đi theo đường đi cho đến khi mã là 0 rồi in ra số. Theo @thm:ptot-hardy, nó tính $F_\alpha$. Theo bổ đề ấy và phần đầu của chứng minh, $\mathsf{PA} \vdash \mathrm{Tot}(\bar{e})$. Với $H_\alpha$, hãy lấy $\bar\alpha$ ở chỗ của $\hat{\omega}^{\bar\alpha}$.
:::

Phần việc chính nằm ở đâu? Công thức $D(a)$ là một công thức chung cho mọi $\alpha$, và nó ngắn: một lượng từ $\forall$ và một lượng từ $\exists$. Việc $D$ lũy tiến chỉ cần vài dòng. Phần việc chính nằm ở $\mathrm{TI}(\beta + 1, D)$. Chứng minh của câu này trong Chương 4 thay $D$ bằng bước nhảy $D'$ của nó, rồi bằng $D''$, và cứ thế tiếp tục. Mỗi bước nhảy thêm lượng từ vào công thức quy nạp. Với một $\alpha$ có tháp lũy thừa cao hơn, ta cần nhiều bước nhảy hơn. Vậy với mỗi $\alpha$ có một chứng minh, và các chứng minh này không có một cận chung cho số lượng từ. Cách này không cho ta một chứng minh nào của $\forall a \, D(a)$, và trong @sec:ptot-classification ta sẽ thấy rằng không có chứng minh nào như vậy.

## Cũng điều ấy mà không dùng mã

Với $\alpha$ nhỏ, ta có thể viết các chứng minh này bằng tay. Chúng cho thấy bước nhảy làm gì.

::: example ex:ptot-omega-by-hand ($F_\omega$ là toàn phần)
Gọi $B(k)$ là công thức “$F_k$ là toàn phần”, tức là $\forall n \, \exists y \; F_k(n) = y$ với biến $k$ dành cho một mã hữu hạn. Ta lập luận trong $\mathsf{PA}$ và dùng @lem:ptot-graph.

Công thức $B(0)$ đúng, vì $F_0(n) = n + 1$. Giả sử $B(k)$, và cho trước $n$. Ta chỉ ra bằng quy nạp theo $j$ rằng dãy $z_0 = n$, $z_{j + 1} = F_k(z_j)$ tồn tại đến vị trí $j$, cùng với số bước giữa các phần tử của nó. Với $j = 0$, điều này đúng. Nếu $z_j$ tồn tại thì $B(k)$, áp dụng với đầu vào $z_j$, cho ta $z_{j + 1}$ và số bước. Với $j = n + 1$, ta được $F_{k + 1}(n)$ theo phần 4 của bổ đề. Vậy $B(k + 1)$ đúng.

Bằng quy nạp, $B(k)$ đúng với mọi $k$. Vì $\omega[n] = n + 1$, giá trị $F_\omega(n) = F_{n + 1}(n)$ tồn tại theo $B(n + 1)$. Vậy $\mathsf{PA}$ chứng minh rằng $F_\omega$ là toàn phần.
:::

Phép quy nạp bên ngoài dành cho công thức $B(k)$, và công thức này có hai lượng từ, $\forall$ đứng trước $\exists$. Bên trong bước quy nạp, $B(k)$ được dùng cho các đầu vào $z_0, z_1, \dots$ mà ta không biết trước. Một lý thuyết chỉ có quy nạp cho các công thức $\exists y \, \theta$ với $\theta$ bị chặn thì không làm được điều này, như ta sẽ thấy trong Chương 8.

Còn $F_{\omega \cdot 2}$ thì sao? Gọi $B(a)$ là công thức nói rằng $F_a$ là toàn phần, với $a$ là một mã bất kỳ. Chứng minh trên cho thấy rằng với mỗi mã $a$ là 0 hoặc là mã giới hạn,
$$ \text{nếu } B(a) , \text{ thì } B(a + k) \text{ với mọi } k , \text{ và do đó } B(a + \omega) . $$
Dùng điều này hai lần, ta được $B(\omega \cdot 2)$. Một phép quy nạp theo $k$ với câu này cho ta $B(\omega \cdot k)$ với mọi $k$, và do đó cho ta $B(\omega^2)$. Bây giờ hãy xét câu
$$ C(k) \; = \; \forall a \, \bigl( B(a) \rightarrow B(a + \omega^k) \bigr) , $$
trong đó $a$ chạy trên các mã sao cho $a + \omega^k$ là tổng chuẩn. Câu $C(0)$ là bước kế tiếp. Nếu $C(k)$ đúng thì $n + 1$ lần dùng nó dẫn từ $a$ đến $a + \omega^k \cdot (n + 1)$, và điều này cho ta $C(k + 1)$. Vậy mọi $C(k)$ đều đúng, và với $a = 0$, ta được $B(\omega^\omega)$.

Công thức $C(k)$ nói về mọi $a$ có tính chất $B$. Đây là bước nhảy của Gentzen @eq:gent-jump cho một công thức đơn giản hơn một chút. Một bước nhảy nâng cận từ $\omega$ lên $\omega^\omega$, và bước nhảy tiếp theo nâng cận lên $\omega^{\omega^\omega}$.

::: check chk:ptot-lower

1. Công thức “$F_a(n) = y$” có biến $a$. Vì sao vẫn không thể chứng minh $\forall a \, \forall n \, \exists y \; F_a(n) = y$ trong $\mathsf{PA}$ bằng lập luận của @thm:ptot-fast-total?
2. Trong chứng minh rằng $F_{\omega^2}$ là toàn phần, quy nạp siêu hạn được dùng cho công thức nào, và đến số thứ tự nào?
3. Phần 1 của @lem:ptot-graph nói rằng có nhiều nhất một giá trị. Phát biểu nào nói rằng có ít nhất một giá trị?
:::
