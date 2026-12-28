---
title: "Lời giải"
source: content/F13-proof-theory/08-fragments/solutions.md
source_hash: "a7821a92"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:frag-opening

1. Còn. Trong bước quy nạp, $y$ giữ nguyên, nên giả thiết quy nạp được dùng cho cùng một $y$. Cái giá phải trả là một lượng từ $\forall y$ không có cận trong công thức quy nạp. Khi đó chứng minh dùng một tiên đề mạnh hơn mà không cần thiết.
2. Tại các vị trí 1, 3, 5, 7 và 9. Vị trí cuối cùng cho ta $A(2, 4) = A(1, 9) = 11$.
3. Các lượng từ của một định lý không phải là các lượng từ của công thức quy nạp. Hãy cố định $x$ làm tham số, chứng minh $y + x = x + y$ bằng quy nạp theo $y$, và đến cuối mới đặt hai $\forall$ ở phía trước.
:::

::: answer chk:frag-principles

1. Theo dạng của nó, công thức $\exists y \, (x = y + y)$ thuộc $\Sigma_1$, và do đó thuộc $\Sigma_n$ và $\Pi_n$ với mọi $n \ge 2$. Công thức có cận thuộc mọi lớp. Hai công thức này tương đương, nên công thức thứ nhất cũng là $\Pi_1$ trong $\mathsf{I}\Sigma_0$.
2. Trong bước 1, công thức là $\forall y < x \, \neg A(y)$ với $\neg A$ thuộc $\Pi_n$. Một $\forall$ bị chặn đứng trước một công thức $\Pi_n$ vẫn cho ta $\Pi_n$. Trong bước 4, $\neg A$ thuộc $\Sigma_n$, và ở đây lượng từ ấy phải chuyển ra sau $\exists$.
3. Nếu $A(x)$ sai với một $x \le a$ nào đó thì không có $\vec{y}$ nào với $\theta(x, \vec{y})$. Khi đó giả thiết của tiên đề thu thập cho $\theta$ không đúng, và tiên đề không nói gì cả.
:::

::: answer chk:frag-isigma-one

1. Ta có $1562 = 7 \cdot 223 + 1 = 13 \cdot 120 + 2 = 19 \cdot 82 + 4$. Các số dư là 1, 2 và 4.
2. Việc mọi số cho đến $n$ đều là ước của $d$ được dùng trong bước 3: từ $d = e \cdot g$ ta được nghịch đảo của $m_i$ theo môđun $m_j$. Việc $d$ lớn được dùng trong bước 4: giá trị $y$ nhỏ hơn số chia $m_k$, nên nó bằng số dư của chính nó.
3. Số $d$ cũ được chọn cho các giá trị cũ và độ dài cũ. Giá trị mới có thể lớn hơn số chia tại vị trí của nó. Vậy ta cần một $d$ mới, và cùng với nó là một $c$ mới.
:::

::: answer chk:frag-free-cut

1. Chỉ công thức cuối cùng. Hai công thức đầu thuộc $\Sigma_1$ và thuộc $\Pi_1$, và do đó thuộc $\Phi_1$. Phép hội bắt đầu bằng $\wedge$ và có các lượng từ ở bên trong, nên theo dạng của nó, nó không thuộc lớp nào trong hai lớp, mặc dù nó tương đương với một công thức $\Sigma_1$.
2. Phép rút gọn một phép cắt với một công thức ở ngoài $\Phi$ có thể tạo ra các phép cắt với các thành phần của công thức ấy. Nếu một thành phần thuộc $\Phi$ thì mọi thành phần của nó cũng thuộc $\Phi$, và hạng trên $\Phi$ giảm xuống 0. Tính chất này cũng được dùng ở cuối: mọi công thức ở phía trên một công thức của $\Phi$ đều thuộc $\Phi$.
3. Khi thay $y$ bằng 0 và bằng $\bar{1}$, tiền đề cho ta $\Gamma, \neg A(0), A(\bar{1})$ và $\Gamma, \neg A(\bar{1}), A(\bar{2})$. Một phép cắt trên $A(\bar{1})$ cho ta $\Gamma, \neg A(0), A(\bar{2})$.
:::

::: answer chk:frag-parsons

1. Ta có $h(3, 5) = 40$, qua $5, 10, 20, 40$. Bổ đề nói về dãy suy diễn ở dòng 4: công thức $\neg P(0, 5)$ đúng, nên phép tuyển đúng, và bổ đề không khẳng định gì về 40.
2. Nếu $g_j$ là một nhân chứng thì công thức $B(g)$ của công thức cắt có thể sai. Khi đó tiền đề thứ hai đã đúng nhờ $\neg B(g)$, và $h_j(\dots, g)$ có thể là một số bất kỳ. Vậy ta không thể luôn lấy số này.
3. Cho công thức $y \le t \rightarrow B(y, h(y, v))$, với biến $y$. Công thức này không có lượng từ.
4. Ở các phép kiểm thử. Ta không quyết định được $\forall w \, B(y, v, w)$, nên ta không chọn được giữa hai nhân chứng, và phép quy nạp ở cuối sẽ có một lượng từ.
:::

::: answer chk:frag-consistency

1. Công thức của một tiên đề quy nạp có thể là một công thức $\Sigma_n$ bất kỳ. Chứng minh nói về tất cả các công thức ấy cùng một lúc, qua các mã của chúng. Để làm vậy, chứng minh cần một công thức nói rằng một công thức $\Sigma_n$ được mã hóa là đúng.
2. Trường hợp của quy tắc quy nạp dùng quy nạp $\Sigma_n$, cho $\mathrm{Tr}_{\Sigma_n}$. Phép quy nạp theo $d$ là cho $V(d)$, một công thức $\Pi_{n + 1}$. Phép quy nạp này cần $\mathsf{I}\Sigma_{n + 1}$.
3. Khi đó các công thức có nhiều lượng từ xuất hiện làm công thức cắt. Không một công thức chân lý $\mathrm{Tr}$ nào bao quát được tất cả các công thức ấy, và ta không viết ra được $V(d)$.
4. Câu thứ nhất có nghĩa là: với mỗi $n$ có một chứng minh trong $\mathsf{PA}$. Ta thấy điều này từ bên ngoài, và các chứng minh ấy khác nhau. Lý thuyết $\mathsf{PA}$ không chứng minh một câu duy nhất “với mọi $n$, $\mathsf{I}\Sigma_n$ phi mâu thuẫn”, mà kết luận lại cần câu ấy.
:::

::: answer chk:frag-functions

1. Lý thuyết $\mathsf{I}\Sigma_3$, vì $e_1 = \omega^\omega < \omega^{\omega + 1} < e_2$.
2. Ta có $t_0 = \omega \cdot 3$, $t_1 = \omega^3$, $t_2 = 2^{\omega^3} = \omega^{\omega^2}$ và $t_3 = \omega^{\omega^{\omega^2}}$.
3. Ở một phép cắt có hai phần với chiều cao $\gamma$, phép rút gọn cho ta tổng tự nhiên. Với $\gamma = 1$, ta sẽ có $2^1 \oplus 2^1 = 4 = 2^2$. Số này không nhỏ hơn $2^2$, nên các số thứ tự sẽ không giảm khi đi từ $\mathsf{E} h$ với $o(h) = 2$ đến phần của nó.
4. Khi đó $c = n + 2$, ta cần $n + 1$ ký hiệu $\mathsf{E}$ và được chiều cao $t_{n + 1}$. Cận là $\alpha < e_n$, thừa một phép lấy lũy thừa.
:::

::: answer chk:frag-outlook

1. Mệnh đề nói rằng các phương pháp hữu hạn luận là các phương pháp của $\mathsf{PRA}$. Từ “hữu hạn luận” không được định nghĩa chính xác, mà một định lý chỉ có thể nói về các khái niệm chính xác.
2. Lý thuyết ấy chứng minh một phép kéo theo. Để có tính phi mâu thuẫn của $\mathsf{I}\Sigma_1$, nó sẽ cần $\mathrm{Con}_{\mathsf{PRA}}$, và $\mathsf{PRA}$ không chứng minh câu này.
3. Không. Tính toàn phần là một câu $\Pi_2$. Khi đó, theo @thm:frag-paris-friedman với $n = 1$, $\mathsf{I}\Sigma_1$ cũng sẽ chứng minh câu ấy, trái với @ex:frag-ackermann.
:::

::: answer chk:frag-computing

1. Công thức $\forall z \, B$ có $s = 2, p = 1$. Với $\exists y$, ta được $s = 2, p = 3$. Lượng từ $\forall$ bị chặn giữ nguyên cả hai số và cần $c = 2$, vì $0 < 2 \le 3$.
2. Phép kiểm thử xem 64 cặp, còn khẳng định là cho mọi số. Một chứng minh trong $\mathsf{PRA}$ dùng các đẳng thức của phép chia đôi và một phép quy nạp.
3. Ta sẽ suy dẫn được các dãy suy diễn sai. Lấy $y = 0$ làm công thức ngữ cảnh và $z = 0$ làm $A(z)$. Tiền đề $y = 0, \neg (y = 0), S(y) = 0$ đúng với mọi $y$. Với $t = \bar{1}$, quy tắc sẽ cho ta $y = 0, \neg (0 = 0), \bar{1} = 0$. Dãy suy diễn này sai với $y = 1$.
:::

## Bài tập

::: solution exr:frag-six-classes

1. Lớp $\Sigma_1$, và $\Pi_2$. Với cận $y \le x$, công thức thậm chí bị chặn, nhưng đó là một điều riêng của công thức này chứ không phải một quy tắc.
2. Lớp $\Pi_2$, và $\Sigma_3$.
3. Lớp $\Sigma_2$, và $\Pi_3$, vì phép phủ định đổi chỗ các lớp.
4. Lớp $\Sigma_2$ và $\Pi_2$. Công thức này là $\forall y \, \neg \theta \vee \exists z \, \eta$, và ta có thể đưa lượng từ nào ra trước cũng được.
5. Lớp $\Pi_1$, nhờ phép thu thập cho $\Sigma_1$, và $\Sigma_2$ khi không có phép thu thập.
6. Lớp $\Pi_1$, và $\Sigma_2$. Không cần phép thu thập.
:::

::: solution exr:frag-zero-plus
*Đẳng thức $0 + x = x$, quy nạp theo $x$.* Đẳng thức $0 + 0 = 0$ là đẳng thức thứ nhất. Nếu $0 + x = x$ thì $0 + S(x) = S(0 + x) = S(x)$.

*Đẳng thức $S(y) + x = S(y + x)$, quy nạp theo $x$ với tham số $y$.* Với $x = 0$, cả hai vế là $S(y)$. Nếu đẳng thức đúng với $x$ thì
$$ S(y) + S(x) = S(S(y) + x) = S(S(y + x)) = S(y + S(x)) . $$
Cả hai công thức quy nạp đều là đẳng thức.
:::

::: solution exr:frag-power-three
Một công thức như vậy là
$$ \exists c \, \exists d \, \bigl( \beta(c, d, 0) = 1 \wedge \forall i < x \; \beta(c, d, S(i)) = \beta(c, d, i) + \beta(c, d, i) + \beta(c, d, i) \wedge \beta(c, d, x) = y \bigr) $$
Với $d = 6$, các số chia là 7, 13 và 19. Ta có $484 = 7 \cdot 69 + 1 = 13 \cdot 37 + 3 = 19 \cdot 25 + 9$, nên dãy bắt đầu bằng 1, 3, 9.
:::

::: solution exr:frag-omega-three
Ta so sánh với $e_0 = \omega$, $e_1 = \omega^\omega$, $e_2 = \omega^{\omega^\omega}$ và $e_3$, và dùng @thm:frag-classification. Hàm $F_{\omega \cdot 3}$ có trong $\mathsf{I}\Sigma_2$ và không có trong $\mathsf{I}\Sigma_1$, vì $\omega \le \omega \cdot 3 < \omega^\omega$. Hàm $F_7$ có trong $\mathsf{I}\Sigma_1$. Hàm $F_{\omega^5 + 7}$ có trong $\mathsf{I}\Sigma_2$ và không sớm hơn. Chỉ số $\omega^{\omega^\omega}$ là $e_2$, nên $F_{\omega^{\omega^\omega}}$ cần $\mathsf{I}\Sigma_4$.
:::

::: solution exr:frag-least-pi
Gọi công thức này là $D(x)$. Nó là $\Sigma_1$, vì phần đứng sau $\exists w$ bị chặn. Công thức $D(0)$ đúng với $w = 0$. Giả sử $D(x)$ đúng với $w$. Khi đó $\neg A(y)$ đúng với mỗi $y < x$. Nếu $A(x)$ đúng thì $x$ sẽ là số nhỏ nhất với $A$. Vậy $A(x)$ sai, và có một $z$ với $\neg \theta(x, z)$. Số lớn hơn trong hai số $w$ và $z$ dùng được cho $S(x)$. Theo quy nạp, $D(S(a))$ đúng. Vậy $\neg A(a)$ đúng, mâu thuẫn.

Cận $w$ được mang theo trong phép quy nạp. Như vậy việc thu thập được làm bằng tay.
:::

::: solution exr:frag-two-bounds

1. Phần $\exists u \le b \, \exists y \, \theta$ tương đương với $\exists y \, \exists u \le b \, \theta$. Công thức đứng sau $\exists y$ bị chặn. Theo phép thu thập cho $\Sigma_1$, cả công thức tương đương với
$$ \exists w \; \forall x \le a \; \exists y \le w \; \exists u \le b \; \theta(x, u, y) . $$

2. Ta có thể chọn $u \le 2$ lớn nhất có thể. Các nhân chứng nhỏ nhất là $y = 0$ cho $x = 0$, $y = 0$ cho $x = 1$ với $u = 1$, $y = 2$ cho $x = 2$ và $y = 7$ cho $x = 3$. Vậy $w = 7$.
:::

::: solution exr:frag-pigeonhole-map
Theo @lem:frag-coding, có $c, d$ với $\theta(x, \beta(c, d, x))$ cho mọi $x \le a$. Cho $\mathrm{Inj}(c, d, m)$ nói rằng $\beta(c, d, x) < m$ với mọi $x \le m$, và $\beta(c, d, x) \ne \beta(c, d, x')$ với mọi $x < x' \le m$. Công thức này bị chặn. Ta chứng minh $\forall c \, \forall d \; \neg \mathrm{Inj}(c, d, m)$ bằng quy nạp theo $m$. Đó là một công thức $\Pi_1$, và $\mathsf{I}\Sigma_1$ chứng minh quy nạp $\Pi_1$ theo @thm:frag-induction-least.

Với $m = 0$, giá trị tại vị trí 0 sẽ nhỏ hơn 0. Bây giờ giả sử $\mathrm{Inj}(c, d, S(m))$ đúng. Gọi $v \le m$ là giá trị tại vị trí cuối $S(m)$. Ta đổi các giá trị tại các vị trí $x \le m$: giữ mỗi giá trị khác $m$, và thay giá trị $m$ bằng $v$. Nếu $v = m$ thì giá trị $m$ không xuất hiện tại các vị trí $x \le m$, và không có gì thay đổi. Nếu $v < m$ thì giá trị $v$ chỉ được dùng tại vị trí cuối, nên các giá trị mới vẫn khác nhau. Trong cả hai trường hợp, các giá trị này nhỏ hơn $m$. Theo @lem:frag-coding, dãy mới có một mã $c', d'$. Vậy $\mathrm{Inj}(c', d', m)$ đúng, trái với giả thiết quy nạp.

Với $m = a$, ta suy ra rằng $c, d$ không cho ta một đơn ánh. Vậy có hai số có cùng một giá trị.
:::

::: solution exr:frag-power-total

1. Công thức $\exists y \, P(x, y)$ là $\Sigma_1$ sau khi ta gộp ba lượng từ ở phía trước. Với $x = 0$, hãy mã hóa dãy có một phần tử duy nhất là 1. Cho $c, d$ là các mã cho $x$, với giá trị $y$. Ta áp dụng @lem:frag-coding cho công thức $\Sigma_1$
$$ \bigl( i \le x \wedge z = \beta(c, d, i) \bigr) \vee \bigl( i = S(x) \wedge z = y + y \bigr) $$
với $i \le S(x)$. Bổ đề cho ta $c', d'$ với dãy có cùng các phần tử cho đến $x$ rồi đến $y + y$. Vậy $P(S(x), y + y)$ đúng.

2. Có. Hàm $T$ là đệ quy nguyên thủy, nên đây là @cor:frag-primitive-recursive. Trực tiếp: theo phần 1, hàm $2^z$ được định nghĩa trong $\mathsf{I}\Sigma_1$, và @lem:frag-recursion áp dụng được với $h(i, z) = 2^z$. Phép quy nạp là cho công thức “có một mã của dãy $T(0), \dots, T(x)$”, một công thức $\Sigma_1$. Hàm tháp này tăng nhanh hơn $2^x$ rất nhiều, nhưng nó không cần thêm lượng từ nào.
:::

::: solution exr:frag-power-parity
Cho $R(y)$ nói rằng $y$ có số dư 1 khi chia cho 3. Công thức này bị chặn. Lý thuyết $\mathsf{I}\Sigma_1$ chứng minh rằng có đúng một $y$ với $P(x, y)$. Vậy
$$ \exists y \, \bigl( P(x, y) \wedge R(y) \bigr) \; \leftrightarrow \; \forall y \, \bigl( P(x, y) \rightarrow R(y) \bigr) . $$
Vế trái là $\Sigma_1$ và vế phải là $\Pi_1$. Vậy $E$ là $\Delta_1$ trong $\mathsf{I}\Sigma_1$.

Cho $R'(y)$ nói rằng số dư là 2, và cho $E'(x)$ là $\exists y \, ( P(x, y) \wedge R'(y) )$. Ta quy nạp theo $x$ cho công thức “$x$ chẵn và $E(x)$, hoặc $x$ lẻ và $E'(x)$”. Công thức này là $\Sigma_1$. Công thức $E(0)$ đúng, vì $2^0 = 1$. Nếu $y$ có số dư 1 thì $y + y$ có số dư 2. Nếu $y$ có số dư 2 thì $y + y$ có cùng số dư như 4, tức là 1. Đó là bước quy nạp. Vì $y$ là duy nhất, $E(x)$ và $E'(x)$ không cùng đúng. Vậy $E(x)$ chỉ đúng với $x$ chẵn.
:::

::: solution exr:frag-one-cut
Ta viết $\lfloor x / 2 \rfloor$ cho thương khi chia cho 2. Với dãy suy diễn thứ nhất, lấy $g_v(x) = g_u(x) = \lfloor x / 2 \rfloor$: nếu $x$ chẵn thì $g_v$ là một nhân chứng, và nếu $x$ lẻ thì $g_u$ là một nhân chứng. Với dãy suy diễn thứ hai, lấy $h_w(x, v) = v \cdot S(x)$, vì $v + v = x$ kéo theo $v \cdot S(x) + v \cdot S(x) = x \cdot S(x)$.

Kết luận là $\exists u \, ( S(u + u) = x ), \exists w \, ( w + w = x \cdot S(x) )$. Công thức với $u$ chỉ xuất hiện trong tiền đề thứ nhất, nên $f_u(x) = \lfloor x / 2 \rfloor$. Công thức với $w$ chỉ xuất hiện trong tiền đề thứ hai, nên $f_w(x) = \lfloor x / 2 \rfloor \cdot S(x)$.

Với $x = 6$, ta được $f_u = 3$, không phải là nhân chứng, và $f_w = 21$, là một nhân chứng vì $21 + 21 = 42 = 6 \cdot 7$. Với $x = 5$, ta được $f_u = 2$, là một nhân chứng vì $S(2 + 2) = 5$, và $f_w = 12$, không phải là nhân chứng vì $24 \ne 30$. Với mỗi $x$, ít nhất một trong hai số dùng được.
:::

::: solution exr:frag-own-consistency
Hãy dùng định lý bất toàn thứ hai dưới dạng @thm:hilp-second. Ta cần ba điều. Lý thuyết $\mathsf{I}\Sigma_1$ có một danh sách tiên đề đệ quy nguyên thủy, vì ta quyết định được một câu có phải là một tiên đề quy nạp cho một công thức $\Sigma_1$ hay không. Lý thuyết này chứa $\mathsf{PRA}$, theo @thm:frag-pra-in-isigma. Và nó phi mâu thuẫn, vì mọi tiên đề của nó đúng trong $\mathbb{N}$.

Trong chứng minh của @thm:frag-consistency với $n = 1$, ta khử được các phép cắt tự do trong $\mathsf{I}\Sigma_1$, và công thức chân lý có sẵn ở đó. Phép quy nạp theo $d$ thì thất bại. Công thức $V(d)$ là $\Pi_2$, còn $\mathsf{I}\Sigma_1$ chỉ có phép quy nạp cho $\Sigma_1$ và $\Pi_1$.
:::

::: solution exr:frag-pa-no-fragment
Cho $n \ge 1$. Theo @thm:frag-consistency, $\mathsf{I}\Sigma_{n + 1}$, và do đó $\mathsf{PA}$, chứng minh $\mathrm{Con}_{\mathsf{I}\Sigma_n}$, còn $\mathsf{I}\Sigma_n$ thì không. Với $n = 0$, lấy cùng câu như với $n = 1$, vì $\mathsf{I}\Sigma_0$ chứng minh ít hơn $\mathsf{I}\Sigma_1$. Câu này là $\Pi_1$. Một danh sách biến $\forall \vec{y}$ đứng trước một công thức bị chặn có thể được thay bằng $\forall x \, \forall \vec{y} \le x$. Vậy câu trả lời là “có”: định lý ấy có thể có dạng $\forall x \, \theta(x)$.
:::

::: solution exr:frag-boolean-least
Theo @prop:frag-signs, ta có thể dùng các ký hiệu cho các hàm đệ quy nguyên thủy. Gọi $\operatorname{bit}(s, x)$ là chữ số của $s$ ứng với $2^x$.

1. Cho $Q(s)$ là $\forall x \le a \, ( \operatorname{bit}(s, x) = 1 \rightarrow A(x) )$. Công thức này là $\Sigma_n$ trong $\mathsf{I}\Sigma_n$, theo @lem:frag-bounded và phần 1 của @thm:frag-collection. Ta có $Q(0)$. Ta tìm số $s < 2^{a + 1}$ lớn nhất với $Q(s)$. Theo @thm:frag-induction-least, có một số $z \le 2^{a + 1}$ nhỏ nhất với $z \ge 1$ và $Q(2^{a + 1} - z)$. Khi đó $s = 2^{a + 1} - z$ là số lớn nhất cần tìm. Nếu $x \le a$ thỏa mãn $A(x)$ và chữ số tại $x$ là 0 thì $s + 2^x$ lớn hơn, số này nhỏ hơn $2^{a + 1}$, và $Q$ đúng với nó. Đây là một mâu thuẫn. Vậy $s$ có tính chất đã nêu.
2. Giả sử $B(a)$ đúng. Lấy các số $s_1, \dots, s_k$ cho $A_1, \dots, A_k$ và $a$. Với $x \le a$, thay $A_i(x)$ trong $B$ bằng $\operatorname{bit}(s_i, x) = 1$. Kết quả $B^*(x)$ không có lượng từ, và nó tương đương với $B(x)$ với mọi $x \le a$. Công thức $B^*(a)$ đúng. Vậy có một $x$ nhỏ nhất với $B^*(x)$, nhờ phép quy nạp cho một công thức không có lượng từ. Số này nhiều nhất bằng $a$, và nó là số nhỏ nhất với $B(x)$.
:::

::: solution exr:frag-finite-extension
Cho $n \ge 1$ sao cho $\sigma$ thuộc $\Sigma_n$. Ta lập luận trong $\mathsf{I}\Sigma_{n + 1} + \sigma$. Giả sử $\mathsf{I}\Sigma_n + \sigma$ chứng minh $0 = 1$. Khi đó $\mathsf{I}\Sigma_n$ chứng minh $\neg \sigma$, một công thức thuộc $\Pi_n$. Theo phần 1 của @thm:frag-free-cut, có một phép suy dẫn của $\neg \sigma$ không có phép cắt tự do đối với $\Phi_n$. Mọi công thức của nó thuộc $\Phi_n$, vì mỗi công thức là một thành phần của $\neg \sigma$, của một công thức cắt hoặc của một công thức chính của một tiên đề hay một phép quy nạp. Theo bước 2 trong chứng minh của @thm:frag-consistency, $V(d)$ đúng với phép suy dẫn $d$ này. Vậy $\mathrm{Tr}(\neg \sigma)$ đúng, và theo phần 5 của @lem:frag-truth, $\neg \sigma$ đúng. Điều này mâu thuẫn với tiên đề $\sigma$. Vậy $\mathsf{I}\Sigma_n + \sigma$ phi mâu thuẫn.

Bây giờ giả sử một danh sách hữu hạn $F$ các tiên đề cho ta cùng các định lý như $\mathsf{PA} + \sigma$. Chứng minh của các câu trong $F$ dùng hữu hạn tiên đề quy nạp. Vậy có một $n \ge 1$ với $\sigma$ thuộc $\Sigma_n$ sao cho $\mathsf{I}\Sigma_n + \sigma$ chứng minh toàn bộ $F$. Khi đó lý thuyết này chứng minh mọi định lý của $\mathsf{PA} + \sigma$, và trong số đó có tính phi mâu thuẫn của chính nó, theo phần thứ nhất. Theo @thm:hilp-second, lý thuyết này sẽ mâu thuẫn. Nhưng các tiên đề của nó đúng trong $\mathbb{N}$.
:::

::: solution exr:frag-pi-one-gap
Câu $\mathrm{Con}_{\mathsf{I}\Sigma_1}$, theo @thm:frag-consistency với $n = 1$. Lý thuyết $\mathsf{B}\Sigma_2$ không chứng minh câu này: câu ấy cũng là $\Pi_3$, nên theo @thm:frag-paris-friedman, $\mathsf{I}\Sigma_1$ sẽ chứng minh nó.

Tính toàn phần của hàm Ackermann cũng cho thấy một sự khác nhau, nhưng đó là một câu $\Pi_2$. Mỗi câu $\Pi_1$ có dạng $\forall x \, \theta(x)$ chỉ nói rằng một phép kiểm thử luôn cho kết quả đúng, và trong câu ấy không có hàm nào để có thể tăng. Vậy sự tăng phân biệt các lý thuyết bằng các câu $\Pi_2$, còn tính phi mâu thuẫn phân biệt chúng ngay bằng các câu $\Pi_1$.
:::

::: solution exr:frag-pra-no-induction

1. Nếu $g$ là một ký hiệu có hai đối số thì $g(f_1(a), f_2(a))$ là $f(a)$ với hàm $f(x) = g(f_1(x), f_2(x))$. Với số đối số khác cũng vậy, và các hằng là giá trị của các hàm hằng. Các đẳng thức xác định của $\mathsf{PRA}$ là các công thức không có lượng từ, đúng trong $N$ với mọi phần tử, nên chúng đúng trong $M$. Cho $A(y, \vec{z})$ là một công thức không có lượng từ, và giả sử với $\vec{z}$ và $b$ nào đó trong $M$, ta có $A(0, \vec{z})$ và không có $A(b, \vec{z})$. Có một hàm đệ quy nguyên thủy $m(b, \vec{z})$ cho ta số $y < b$ nhỏ nhất với $A(y, \vec{z})$ và không có $A(S(y), \vec{z})$. Điều này đúng trong $\mathbb{N}$, và do đó đúng trong $N$. Số $m(b, \vec{z})$ thuộc $M$, và tại đó bước quy nạp thất bại. Vậy phép quy nạp cho $A$ đúng trong $M$.
2. Một phép tính chứa giá trị của nó, và một mã không nhỏ hơn các số trong nó. Với một $e$ cố định, hàm $f_e$ được dựng từ các hàm ban đầu bằng hữu hạn phép hợp và phép đệ quy. Một mã của phép tính của $f_e$ được dựng theo cùng các bước ấy, nên nó là một hàm đệ quy nguyên thủy của $x$.
3. Cho $k$ là một số hạng số. Số lớn nhất trong các số $t_0(a), \dots, t_k(a)$ thuộc $M$, và nó dùng được làm $w$. Bây giờ giả sử $C(a)$ đúng với một $w$ nào đó trong $M$. Khi đó $w = g(a)$ với một ký hiệu $g$ nào đó. Hàm $g(x) + 1$ là đệ quy nguyên thủy, nên nó là $f_e$ với một số $e$, và $e \le a$. Vậy $T(e, a, w)$ đúng, và theo phần 2, ta được $g(a) + 1 = f_e(a) \le w = g(a)$, mâu thuẫn.
4. Trong ngôn ngữ của $\mathsf{PRA}$, phần $\forall e \le k \, T(e, a, w)$ là một đẳng thức, nên $C(k)$ là $\Sigma_1$, với tham số $a$. Công thức $C(0)$ đúng. Lập luận trong phần 3 dùng được cho mỗi $k$ lớn hơn mọi số hạng số. Vậy trong $M$, $C(k)$ đúng khi và chỉ khi $k$ là một số hạng số, và khi đó $C(k)$ kéo theo $C(S(k))$. Nhưng $C(a)$ sai. Vậy phép quy nạp cho $C$ sai trong $M$, và $\mathsf{PRA}$ không chứng minh nó. Định lý Parsons nói về các câu $\Pi_2$. Tiên đề quy nạp cho $C$, với $\forall$ cho tham số của nó, có nhiều lần đổi lượng từ hơn.
:::

::: solution exr:frag-third-program
Với $x = 0$, thương là $w = 0$. Gọi $v$ là thương ứng với $y$. Nếu $S(y) < 3 \cdot S(v)$ thì $v$ cũng là thương ứng với $S(y)$. Nếu không có bất đẳng thức này thì $S(y) = 3 v + 3$, và $S(v)$ là thương. Vậy $g(y, v) = v$ trong trường hợp thứ nhất và $g(y, v) = S(v)$ trong trường hợp thứ hai. Hàm cần tìm là $h(0) = 0$ và $h(S(y)) = g(y, h(y))$.

Phép suy dẫn là hàm `Third` trong `examples/F13/fragments/proofs.go`. Hai lá là hai trường hợp, mỗi lá có một quy tắc $\exists$, và phép cắt là trên công thức $S(y) < 3 \cdot S(v)$. Tại phép cắt này, chương trình kiểm thử xem nhân chứng thứ nhất có dùng được không, và nếu không dùng được thì lấy nhân chứng kia. Các nhân chứng cho $x = 0, \dots, 7$ là 0, 0, 0, 1, 1, 1, 2, 2, và với $x = 100$, ta được 33. Phép kiểm thử của gói so sánh mọi $x < 200$ với $\lfloor x / 3 \rfloor$.
:::

::: solution exr:frag-lean-least
Chứng minh này là bước 1 của @thm:frag-induction-least. Giả sử không có số nhỏ nhất. Khi đó vị từ “không có $y$ nào nhỏ hơn $x$ thỏa mãn $A$” được chứng minh bằng quy nạp.

```lean
import Mathlib.Data.Nat.Basic
import Mathlib.Data.Set.Basic

theorem least_of_induction (Γ : Set (ℕ → Prop))
    (neg : ∀ P ∈ Γ, (fun x => ¬ P x) ∈ Γ)
    (below : ∀ P ∈ Γ, (fun x => ∀ y < x, P y) ∈ Γ)
    (ind : ∀ P ∈ Γ, P 0 → (∀ x, P x → P (x + 1)) → ∀ x, P x)
    {A : ℕ → Prop} (hA : A ∈ Γ) (h : ∃ x, A x) :
    ∃ x, A x ∧ ∀ y < x, ¬ A y := by
  by_contra no
  obtain ⟨a, ha⟩ := h
  have all := ind _ (below _ (neg A hA))
    (fun y hy => absurd hy (Nat.not_lt_zero y))
    (fun x hx y hy => by
      rcases Nat.lt_succ_iff_lt_or_eq.mp hy with hlt | rfl
      · exact hx y hlt
      · exact fun hy => no ⟨y, hy, hx⟩)
  exact all (a + 1) a (Nat.lt_succ_self a) ha
```

Với $\Sigma_1$, tính đóng đối với phép phủ định không còn đúng: phủ định của một công thức $\Sigma_1$ là $\Pi_1$. Khi đó vị từ trong chứng minh là $\Pi_1$, và ta cần quy nạp $\Pi_1$. Theo @thm:frag-induction-least, quy nạp $\Pi_1$ suy ra được từ quy nạp $\Sigma_1$, bằng cách đi xuống từ chỗ mà khẳng định sai.
:::
