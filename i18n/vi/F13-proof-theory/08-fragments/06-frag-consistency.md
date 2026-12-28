---
title: "Mỗi mức nhìn thấy mức ở dưới"
source: content/F13-proof-theory/08-fragments/06-frag-consistency.md
source_hash: "0aeca5b2"
translator: agent
reviewed_by: ""
---

Theo định lý bất toàn thứ hai, $\mathsf{I}\Sigma_1$ không chứng minh rằng $\mathsf{I}\Sigma_1$ phi mâu thuẫn. Lý thuyết $\mathsf{I}\Sigma_2$ có chứng minh được điều đó không? Một cách thử tự nhiên là: “Mọi tiên đề đều đúng, các quy tắc giữ được tính đúng, và $0 = 1$ thì sai.” Chỗ khó là từ “đúng”. Không công thức nào định nghĩa chân lý cho mọi câu (@thm:inc-tarski). Nhưng đối với các công thức có nhiều nhất $n$ khối lượng từ thì có một công thức chân lý. Và sau khi khử các phép cắt tự do, chỉ các công thức như vậy xuất hiện trong một chứng minh của $0 = 1$.

## Chân lý cho một lớp

Trong mục này, ta dùng ngôn ngữ $\mathcal{L}_A$, với các công thức bị chặn trong $\Sigma_n$ và $\Pi_n$ như ở @def:frag-classes. Phép tính của @def:frag-induction-rule cũng dùng được cho $\mathcal{L}_A$. Bây giờ các tiên đề số học của nó là các tiên đề của $\mathsf{Q}$. Trong @def:pa-robinson, hai tiên đề trong số đó có một lượng từ không bị chặn, và ta viết chúng bằng các công thức bị chặn:

- Q3 trở thành $\Gamma, \; t = 0, \; \exists y < t \; t = S(y)$;
- Q8 trở thành $\Gamma, \; \neg s < t, \; \exists z < t \; s + S(z) = t$ và $\Gamma, \; s + S(u) \ne t, \; s < t$.

Trong $\mathsf{I}\Sigma_0$, cách viết này nói cùng một điều, vì các số $y$ và $z$ của các tiên đề cũ nhỏ hơn $t$. Vậy mọi công thức chính của các tiên đề đều bị chặn. Gọi $\Phi_n$ là tập mọi công thức $\Sigma_n$ và $\Pi_n$ của $\mathcal{L}_A$, ở dạng chuẩn phủ định. Tập này đóng như @def:frag-free-cut đòi hỏi. Chứng minh của @thm:frag-free-cut chỉ dùng điều kiện là các công thức chính của các tiên đề và của các quy tắc quy nạp thuộc $\Phi$. Vậy định lý cũng đúng ở đây.

Một *phép gán* $s$ là một mã của một danh sách hữu hạn, gán một số cho mỗi biến mà ta cần. Mọi biến khác được coi là có giá trị 0. Cho $s[x := v]$ là $s$ với giá trị mới $v$ cho $x$, và cho $\operatorname{val}(t, s)$ là giá trị của hạng thức $t$. Các hạng thức chỉ được tạo từ $0, S, +, \cdot$, nên $\operatorname{val}$ là đệ quy nguyên thủy. Với một công thức bị chặn $\theta$, cho $\operatorname{Sat}_0(\theta, s)$ nói rằng $\theta$ đúng dưới $s$. Quan hệ này cũng đệ quy nguyên thủy: hãy đi qua các thành phần của $\theta$, và ở một lượng từ bị chặn, hãy thử mọi giá trị nhỏ hơn cận.

Ta nói rằng $\exists \vec{y} \, \forall \vec{z} \, \theta$ đúng bằng cách nào? Công thức này có thể có một nghìn biến, nhưng nó có hai khối. Vậy công thức chân lý cần hai lượng từ. Lượng từ thứ nhất đòi hỏi một danh sách giá trị cho $\vec{y}$, và lượng từ thứ hai chạy qua các danh sách giá trị cho $\vec{z}$:
$$ \mathrm{Tr}_{\Sigma_2}(a, s) \; = \; \exists p \, \forall q \; \; \operatorname{Sat}_0 \bigl( \text{phần bị chặn của } a, \; s[\vec{y} := p][\vec{z} := q] \bigr) . $$ {#eq:frag-truth-two}
Tổng quát, cho $\mathrm{Tr}_{\Sigma_n}(a, s)$ có $n$ lượng từ như vậy. Để tìm phần bị chặn của $a$, hãy bỏ các lượng từ từ bên trái cho đến khi còn lại một công thức bị chặn. Nếu một khối không có trong $a$ thì lượng từ của khối ấy không làm thay đổi gì. Với $a$ thuộc $\Pi_n$, cho $\mathrm{Tr}_{\Pi_n}(a, s)$ là $\neg \mathrm{Tr}_{\Sigma_n}(\neg a, s)$. F5 có cùng các công thức ấy cho các tập hợp số (@prop:ahier-truth). Ta cần nhiều hơn: một lý thuyết yếu phải chứng minh rằng chúng có các tính chất của chân lý.

::: lemma lem:frag-truth (Các công thức chân lý) {lean="none: Mathlib không có định nghĩa chân lý cho số học"}
Cho $n \ge 1$. Trong $\mathsf{I}\Sigma_1$, công thức $\mathrm{Tr}_{\Sigma_n}$ là $\Sigma_n$, và $\mathrm{Tr}_{\Pi_n}$ là $\Pi_n$. Đối với một công thức thuộc cả hai lớp, chúng tương đương. Ta viết $\mathrm{Tr}(a, s)$ cho công thức phù hợp với $a$. Lý thuyết $\mathsf{I}\Sigma_1$ chứng minh, cho mọi mã của các công thức thuộc $\Phi_n$ và mọi phép gán $s$:

1. công thức $\mathrm{Tr}$ cho giá trị đúng đắn đối với các literal, và $\mathrm{Tr}(\neg A, s) \leftrightarrow \neg \mathrm{Tr}(A, s)$;
2. với $A$ và $B$ bị chặn, $\mathrm{Tr}(A \wedge B, s) \leftrightarrow \mathrm{Tr}(A, s) \wedge \mathrm{Tr}(B, s)$, và tương tự cho $\vee$;
3. ta có $\mathrm{Tr}(\exists x \, A, s) \leftrightarrow \exists v \, \mathrm{Tr}(A, s[x := v])$, và tương tự cho $\forall$;
4. ta có $\mathrm{Tr}(A[t/x], s) \leftrightarrow \mathrm{Tr}(A, s[x := \operatorname{val}(t, s)])$, và $\mathrm{Tr}(A, s)$ chỉ phụ thuộc vào các giá trị của những biến tự do của $A$.

Với từng công thức riêng lẻ $A(x_1, \dots, x_k)$ thuộc $\Phi_n$, nó còn chứng minh

5. mệnh đề $\mathrm{Tr}(\ulcorner A \urcorner, s) \leftrightarrow A(s_1, \dots, s_k)$, trong đó $s_i$ là giá trị của $x_i$ trong $s$.
:::

::: proof
*Lớp.* Quan hệ $\operatorname{Sat}_0$ là đệ quy nguyên thủy, nên theo @thm:frag-pra-in-isigma, nó là $\Delta_1$ trong $\mathsf{I}\Sigma_1$. Nếu lượng từ cuối trong $n$ lượng từ là $\exists$, hãy viết nó thành một công thức $\Sigma_1$, còn nếu là $\forall$, hãy viết thành một công thức $\Pi_1$. Các lượng từ mới nhập vào khối cuối. Nếu một công thức có ít hơn $n$ khối thì một số lượng từ của $\mathrm{Tr}_{\Sigma_n}$ và $\mathrm{Tr}_{\Pi_n}$ không làm gì cả, và phần còn lại là như nhau.

*Các công thức bị chặn.* Đối với $\operatorname{Sat}_0$, các phần 1 và 2 là các đẳng thức của phép đệ quy định nghĩa nó. Phần 3 cũng vậy, trong đó $A$ có dạng $x < t \wedge B$ hoặc $\neg x < t \vee B$, và chỉ các giá trị $v$ nhỏ hơn giá trị của $t$ là quan trọng. Đối với phần 4, cố định $x$ và $t$. Hãy quy nạp theo $A$ cho mệnh đề nói rằng khẳng định đúng với mọi $s$. Mệnh đề này là $\Pi_1$. Ở một lượng từ cho $y$ trong $A$, áp dụng giả thiết quy nạp cho $s[y := v]$. Theo quy ước của ta về các biến bị ràng buộc, ta có thể giả sử rằng $y$ không có trong $t$, nên $\operatorname{val}(t, s)$ không thay đổi. Khẳng định về các biến tự do có cùng chứng minh.

*Các khối.* Phần 1 cho $\neg$ đúng theo định nghĩa. Trong phần 3, cho $\exists x$ là lượng từ đầu tiên của khối đầu tiên. Một danh sách giá trị cho khối này là một giá trị $v$ cùng với một danh sách cho phần còn lại. Vậy có thể tách $\exists p$ thành $\exists v \, \exists p'$, và đó là khẳng định cần chứng minh. Phần 4 suy ra từ trường hợp bị chặn, vì các danh sách $p, q, \dots$ gán giá trị cho các biến khác với $x$ và khác với các biến của $t$.

*Phần 5.* Đây là một phép quy nạp theo $A$ ở bên ngoài lý thuyết. Mỗi bước là một trong các phần 1 đến 3 cho mã của một công thức cố định.
:::

Mỗi phần trong các phần 1 đến 4 là một câu, với các lượng từ chạy qua các mã. Phần 5 là một lược đồ, với một định lý cho mỗi $A$. Sự khác nhau này sẽ quan trọng ở dưới.

## Một chứng minh của tính phi mâu thuẫn

::: theorem thm:frag-consistency (Mức kế tiếp chứng minh tính phi mâu thuẫn) {lean="none: Mathlib không có các mảnh của số học"}
Cho $n \ge 1$.

1. Lý thuyết $\mathsf{I}\Sigma_{n + 1}$ chứng minh tính phi mâu thuẫn của $\mathsf{I}\Sigma_n$, tức là câu $\mathrm{Con}_{\mathsf{I}\Sigma_n}$ được tạo từ một danh sách đệ quy nguyên thủy của các tiên đề.
2. Lý thuyết $\mathsf{I}\Sigma_n$ không chứng minh câu này. Vậy $\mathsf{I}\Sigma_{n + 1}$ mạnh hơn $\mathsf{I}\Sigma_n$, ngay cả đối với các câu $\Pi_1$.
3. Lý thuyết $\mathsf{PA}$ chứng minh $\mathrm{Con}_{\mathsf{I}\Sigma_n}$ với từng $n$. Nó không chứng minh một câu chung “với mọi $n$, $\mathsf{I}\Sigma_n$ phi mâu thuẫn”.
:::

@fig:frag-consistency cho thấy kế hoạch của chứng minh.

::: figure fig:frag-consistency {fig=f13-frag-consistency width=1.0}
Một mức nhìn thấy mức ở dưới như thế nào. Bên trái, một chứng minh của $0 = 1$ trong lý thuyết thấp hơn mất đi các phép cắt tự do của nó. Bên phải, lý thuyết cao hơn đọc kết quả từ trên xuống dưới bằng một công thức chân lý, và nó có phép quy nạp để làm việc này.
:::

Chứng minh của phần 1 có ba bước, và tất cả đều được thực hiện bên trong $\mathsf{I}\Sigma_{n + 1}$:

1. biến một chứng minh của $0 = 1$ thành một phép suy dẫn mà mọi công thức đều thuộc $\Phi_n$;
2. chỉ ra bằng quy nạp rằng mỗi phép suy dẫn như vậy có dãy suy diễn cuối đúng;
3. nhận thấy rằng $0 = 1$ không đúng.

::: proof

1. Ta lập luận trong $\mathsf{I}\Sigma_{n + 1}$. Giả sử $p$ là một chứng minh của $0 = 1$ trong $\mathsf{I}\Sigma_n$.

   *Bước 1.* Các chứng minh của @prop:focl-equivalent và @prop:frag-induction-rule biến $p$ thành một phép suy dẫn của dãy suy diễn $0 = 1$ trong phép tính của $\mathsf{I}\Sigma_n$. Theo @thm:frag-free-cut, có một phép suy dẫn không có phép cắt tự do. Các phép biến đổi này là đệ quy nguyên thủy, và $\mathsf{PRA}$ chứng minh rằng chúng làm đúng việc phải làm. Theo @thm:frag-pra-in-isigma, lý thuyết của ta chứa $\mathsf{PRA}$. Trong phép suy dẫn mới, mọi công thức đều thuộc $\Phi_n$, như trong phần 2 của định lý về các phép cắt tự do.

   *Bước 2.* Với một phép suy dẫn $d$ mà mọi công thức đều thuộc $\Phi_n$, cho $V(d)$ là mệnh đề
$$ \text{với mọi phép gán } s \text{ có một công thức } A \text{ trong dãy suy diễn cuối của } d \text{ với } \mathrm{Tr}(A, s) . $$ {#eq:frag-valid-end}
   Lớp của mệnh đề này là gì? Công thức $\mathrm{Tr}$ được tạo từ một công thức $\Sigma_n$ và một công thức $\Pi_n$, nên viết được nó thành một công thức $\Sigma_{n + 1}$ và cũng thành một công thức $\Pi_{n + 1}$. Dãy suy diễn cuối là một danh sách hữu hạn, nên “có một công thức trong đó” là một lượng từ bị chặn. Theo @lem:frag-bounded và @thm:frag-collection, lượng từ này không đưa ta ra khỏi $\Pi_{n + 1}$. Khi thêm “với mọi $s$” ở phía trước, $V(d)$ là $\Pi_{n + 1}$ trong $\mathsf{I}\Sigma_{n + 1}$. Theo @thm:frag-induction-least, ta có nguyên lý số nhỏ nhất cho phủ định của nó. Vậy nếu $V(d)$ sai với một $d$ nào đó, hãy lấy mã $d$ nhỏ nhất thuộc loại này. Các phép suy dẫn của các tiền đề của nó có mã nhỏ hơn, và $V$ đúng với chúng. Ta xét quy tắc cuối. Cho $s$ là một phép gán mà dưới nó không công thức nào của dãy suy diễn cuối là đúng.

   - *Các tiên đề logic.* Giả sử mọi literal của một dãy suy diễn như vậy đều sai dưới $s$. Khi đó mọi hạng thức với $t \sim u$ theo nghĩa của @lem:focl-axioms có giá trị bằng nhau, bằng quy nạp theo các bước xây dựng $\sim$. Vậy theo bổ đề ấy, dãy suy diễn có $\top$, hoặc một đẳng thức giữa hai giá trị bằng nhau, hoặc một literal và phủ định của nó với các giá trị bằng nhau. Theo phần 1 của @lem:frag-truth, một trong số đó đúng, mâu thuẫn. *Các tiên đề số học* đúng theo bổ đề và các luật của $\mathsf{Q}$.
   - *Các quy tắc cho $\wedge$ và $\vee$.* Công thức chính bị chặn, vì trong $\Phi_n$, một công thức với một ký hiệu ngoài cùng như vậy không có lượng từ nào ở phía trước. Hãy dùng phần 2.
   - *Quy tắc cho $\forall$.* Tiền đề có $A(y)$, và $y$ không tự do trong kết luận. Với mỗi số $v$, các công thức ngữ cảnh cũng sai dưới $s[y := v]$, theo phần 4. Vậy $A(y)$ đúng dưới phép gán ấy. Theo phần 3, công thức chính $\forall x \, A(x)$ đúng dưới $s$, mâu thuẫn.
   - *Quy tắc cho $\exists$.* Công thức $A(t)$ đúng dưới $s$. Theo các phần 4 và 3, công thức $\exists x \, A(x)$ cũng vậy.
   - *Phép cắt.* Cả $C$ và $\neg C$ sẽ đúng dưới $s$, trái với phần 1.
   - *Quy tắc quy nạp.* Tiền đề là $\Gamma, \neg A(y), A(S(y))$, và $\Gamma$ sai dưới $s[y := v]$ với mỗi $v$. Vậy $\mathrm{Tr}(A(y), s[y := v])$ kéo theo $\mathrm{Tr}(A(y), s[y := S(v)])$ với mỗi $v$, theo phần 4. Công thức $\neg A(0)$ sai dưới $s$, nên ta có $\mathrm{Tr}(A(y), s[y := 0])$. Bây giờ $A$ thuộc $\Sigma_n$, và $\mathrm{Tr}_{\Sigma_n}(A(y), s[y := v])$ là một công thức $\Sigma_n$ với biến $v$. Theo quy nạp $\Sigma_n$, nó đúng với mọi $v$, nói riêng với giá trị của $t$. Theo phần 4, $A(t)$ đúng dưới $s$, mâu thuẫn.

   *Bước 3.* Vậy $V(d)$ đúng với mọi $d$. Nhưng $0 = 1$ sai dưới mỗi phép gán. Do đó không có chứng minh $p$ nào như vậy.

2. Lý thuyết $\mathsf{I}\Sigma_n$ phi mâu thuẫn, vì các tiên đề của nó đúng đối với các số. Nó chứa $\mathsf{PRA}$, và các tiên đề của nó có một danh sách đệ quy nguyên thủy. Vậy @thm:hilp-second áp dụng được. Câu $\mathrm{Con}_{\mathsf{I}\Sigma_n}$ là một câu $\Pi_1$.

3. Khẳng định thứ nhất suy ra từ phần 1, vì $\mathsf{PA}$ chứa $\mathsf{I}\Sigma_{n + 1}$. Đối với khẳng định thứ hai, cho $p$ là một chứng minh của $0 = 1$ trong $\mathsf{PA}$. Từ $p$, ta tính được một $n$ sao cho mọi tiên đề quy nạp trong $p$ chứng minh được trong $\mathsf{I}\Sigma_n$, và một chứng minh của $0 = 1$ trong $\mathsf{I}\Sigma_n$. Lý thuyết $\mathsf{PRA}$ chứng minh điều này. Vậy câu ấy kéo theo $\mathrm{Con}_{\mathsf{PA}}$, và theo @thm:hilp-second, $\mathsf{PA}$ không chứng minh nó.
:::

Ở đâu ta cần nhiều hơn quy nạp $\Sigma_n$? Không phải trong trường hợp của quy tắc quy nạp: đó là một phép quy nạp của lý thuyết thấp hơn, được dịch bằng công thức chân lý. Ta cần nhiều hơn cho đường đi qua phép suy dẫn. Mệnh đề $V(d)$ có một lượng từ chạy qua mọi phép gán ở phía trước $\mathrm{Tr}$, và lượng từ này làm ta tốn thêm một mức.

Cũng chứng minh ấy dùng được cho $n = 0$, với $\operatorname{Sat}_0$ làm công thức chân lý. Khi đó $V(d)$ là $\Pi_1$. Vậy $\mathsf{I}\Sigma_1$ chứng minh tính phi mâu thuẫn của $\mathsf{I}\Sigma_0$.

## Hữu hạn tiên đề

Lý thuyết $\mathsf{I}\Sigma_n$ có một tiên đề quy nạp cho mỗi công thức $\Sigma_n$. Với một công thức chân lý, ta nói được tất cả các tiên đề ấy trong một câu.

::: proposition prop:frag-finite (Các hệ tiên đề hữu hạn) {lean="none: Mathlib không có các mảnh của số học"}
Với mỗi $n \ge 1$, có một tập hữu hạn các câu chứng minh cùng các công thức như $\mathsf{I}\Sigma_n$.
:::

::: proof
Cho $I$ là câu
$$ \begin{aligned} \forall a \, \forall x \, \forall s \; \Bigl( & \mathrm{Tr}_{\Sigma_n}(a, s[x := 0]) \wedge \forall v \bigl( \mathrm{Tr}_{\Sigma_n}(a, s[x := v]) \rightarrow \mathrm{Tr}_{\Sigma_n}(a, s[x := S(v)]) \bigr) \\ & \rightarrow \forall v \, \mathrm{Tr}_{\Sigma_n}(a, s[x := v]) \Bigr) . \end{aligned} $$ {#eq:frag-one-axiom}
Sai khác một phép tương đương trong $\mathsf{I}\Sigma_1$, đó là một tiên đề của $\mathsf{I}\Sigma_n$, với các tham số $a$, $x$ và $s$. Ta cần những điều gì để lấy lại tiên đề cho một công thức $A(x, \vec{z})$ thuộc $\Sigma_n$? Ta cần phần 5 của @lem:frag-truth cho $A$. Với mỗi $A$, đó là một định lý khác, nhưng các chứng minh của chúng có một kho chung. Chúng dùng

- các phần 1 đến 3 của bổ đề, là hữu hạn câu;
- tính chất là với mọi $\vec{z}$ có một phép gán có các giá trị này, và các luật của $s[x := v]$ và $\operatorname{val}$, cũng là hữu hạn câu;
- các điều đúng về mã của các công thức cố định, chẳng hạn “$\ulcorner A \wedge B \urcorner$ là phép hội của $\ulcorner A \urcorner$ và $\ulcorner B \urcorner$”. Đó là các câu $\Sigma_1$ đúng, và $\mathsf{Q}$ chứng minh chúng (@thm:ginc-sigma-one-complete).

Lý thuyết $\mathsf{I}\Sigma_1$ chứng minh các câu thuộc hai loại đầu, và các chứng minh này chỉ dùng hữu hạn tiên đề của $\mathsf{I}\Sigma_1$. Gọi $F$ là tập các tiên đề này cùng với các tiên đề của $\mathsf{Q}$. Khi đó $F$ chứng minh phần 5 cho mỗi $A$. Vậy $F$ và $I$ cùng nhau chứng minh tiên đề quy nạp cho mỗi $A$ thuộc $\Sigma_n$. Tất cả các câu này đều là định lý của $\mathsf{I}\Sigma_n$.
:::

::: corollary cor:frag-not-finite (Số học Peano không có hệ tiên đề hữu hạn) {lean="none: Mathlib không có các mảnh của số học"}
Không tập hữu hạn các câu nào chứng minh cùng các công thức như $\mathsf{PA}$. Nói riêng, $\mathsf{PA}$ không trùng với bất kỳ $\mathsf{I}\Sigma_n$ nào.
:::

::: proof
Giả sử tập hữu hạn $F$ có các định lý của $\mathsf{PA}$. Các chứng minh trong $\mathsf{PA}$ của các câu thuộc $F$ dùng hữu hạn tiên đề. Vậy có một $n \ge 1$ sao cho $\mathsf{I}\Sigma_n$ chứng minh toàn bộ $F$, và khi đó nó chứng minh mọi định lý của $\mathsf{PA}$. Theo phần 3 của định lý, nó chứng minh tính phi mâu thuẫn của chính nó. Điều này không thể xảy ra, theo phần 2.
:::

Vậy danh sách vô hạn các tiên đề trong $\mathsf{PA}$ không phải là một sự ngẫu nhiên của cách ta viết lý thuyết ấy. Một danh sách hữu hạn luôn thiếu một điều gì đó, và ta còn nói được điều đó là gì: tính phi mâu thuẫn của mảnh chứa danh sách ấy.

::: check chk:frag-consistency

1. Vì sao ta cần $\mathrm{Tr}_{\Sigma_n}$, chứ không chỉ cần chân lý cho các công thức bị chặn, để nói rằng một tiên đề quy nạp của $\mathsf{I}\Sigma_n$ đúng?
2. Trong bước 2 của chứng minh, trường hợp nào dùng quy nạp $\Sigma_n$, và phần nào của lập luận dùng nhiều hơn?
3. Chứng minh thất bại ở đâu nếu ta không khử các phép cắt tự do trước?
4. Một người bạn nói: “$\mathsf{PA}$ chứng minh rằng mỗi $\mathsf{I}\Sigma_n$ phi mâu thuẫn. Mỗi chứng minh trong $\mathsf{PA}$ là một chứng minh trong một $\mathsf{I}\Sigma_n$ nào đó. Vậy $\mathsf{PA}$ chứng minh rằng $\mathsf{PA}$ phi mâu thuẫn.” Lỗi sai ở đâu?
:::
