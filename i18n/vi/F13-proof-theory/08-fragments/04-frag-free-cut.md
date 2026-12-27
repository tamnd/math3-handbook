---
title: "Những phép cắt phải ở lại"
source: content/F13-proof-theory/08-fragments/04-frag-free-cut.md
source_hash: "1a79272d"
translator: agent
reviewed_by: ""
---

Một phép suy dẫn không có phép cắt nói sự thật về chính nó: nó chỉ chứa các phần của dãy suy diễn cuối của nó (@cor:focl-subformula). Ta muốn dùng điều này cho các định lý của $\mathsf{I}\Sigma_n$. Nhưng định lý của Chương 2 nói về logic thuần túy. Một chứng minh trong $\mathsf{I}\Sigma_n$ dùng các tiên đề, và ta chỉ có thể viết nó thành một phép suy dẫn của $\neg B_1, \dots, \neg B_r, A$, trong đó các tiên đề $B_i$ được dồn sang bên trái. Phủ định của các tiên đề quy nạp có thể là các công thức dài, và các phần của chúng nằm rải rác trong cả phép suy dẫn. Trong mục này, ta biến phép quy nạp thành một quy tắc. Khi đó khử được phần lớn các phép cắt, và ta có thể nói chính xác những phép cắt nào ở lại.

## Quy nạp dưới dạng một quy tắc

Từ đây $\mathsf{I}\Sigma_n$ có các ký hiệu của $\mathsf{PRA}$, như đã thỏa thuận ở cuối @sec:frag-isigma-one.

::: definition def:frag-induction-rule (Phép tính của $\mathsf{I}\Sigma_n$) {lean="none: Mathlib không có phép tính dãy suy diễn cho số học"}
Cho $n \ge 1$. Phép tính của $\mathsf{I}\Sigma_n$ có sáu quy tắc của @def:focl-calculus và thêm hai quy tắc.

- *Tiên đề số học.* Các dãy suy diễn $\Gamma, \neg \, S(t) = 0$ và $\Gamma, \neg \, S(t) = S(u), t = u$, và $\Gamma, s = t$ với mỗi trường hợp riêng $s = t$ của một đẳng thức xác định của $\mathsf{PRA}$.
- *Quy tắc quy nạp.* Từ $\Gamma, \neg A(y), A(S(y))$ suy ra $\Gamma, \neg A(0), A(t)$, với $A$ thuộc $\Sigma_n$ và với mỗi hạng thức $t$, nếu biến $y$ không tự do trong kết luận.

Biến $y$ là biến riêng của quy tắc, $\neg A(0)$ và $A(t)$ là các công thức chính của nó, và $\Gamma$ là các công thức ngữ cảnh của nó.
:::

Nói bằng lời, quy tắc này là: nếu $A(y)$ cho ta $A(S(y))$ đối với một số $y$ mà không gì khác nói đến, thì $A(0)$ cho ta $A(t)$.

::: proposition prop:frag-induction-rule (Quy tắc và lược đồ) {lean="none: Mathlib không có phép tính dãy suy diễn cho số học"}
Phép tính này suy dẫn được một dãy suy diễn $\Gamma$ khi và chỉ khi $\mathsf{I}\Sigma_n$ chứng minh phép tuyển của các công thức của $\Gamma$.
:::

::: proof
*Từ phép tính đến lý thuyết.* Đối với các tiên đề số học, khẳng định là rõ ràng. Đối với quy tắc quy nạp, hãy lập luận trong $\mathsf{I}\Sigma_n$ từ tiền đề của nó. Cố định các giá trị cho những biến tự do của kết luận, và giả sử mọi công thức của $\Gamma$ đều sai. Biến $y$ không xuất hiện trong $\Gamma$. Vậy tiền đề cho ta $A(y) \rightarrow A(S(y))$ với mỗi $y$. Nếu $A(0)$ đúng thì $A(t)$ đúng theo tiên đề quy nạp.

*Từ lý thuyết đến phép tính.* Ta suy dẫn tiên đề quy nạp cho $A$. Cho $B$ là công thức $\exists x \, ( A(x) \wedge \neg A(S(x)) )$, nói rằng bước quy nạp thất bại ở đâu đó. Theo @lem:focl-identity, có các phép suy dẫn của $\neg A(y), A(y)$ và của $\neg A(S(y)), A(S(y))$. Các quy tắc cho $\wedge$ và $\exists$ cho ta $B, \neg A(y), A(S(y))$. Quy tắc quy nạp với công thức ngữ cảnh $B$ và với một biến mới $z$ làm $t$ cho ta $B, \neg A(0), A(z)$. Từ đó, các quy tắc cho $\forall$ và $\vee$ tạo ra tiên đề. Bây giờ giả sử $\mathsf{I}\Sigma_n$ chứng minh phép tuyển của $\Gamma$. Theo @cor:focl-complete, có một phép suy dẫn của $\neg B_1, \dots, \neg B_r, \Gamma$ với một số tiên đề $B_i$ nào đó, và các phép cắt trên các $B_i$ loại bỏ chúng.
:::

Công thức ngữ cảnh $B$ là cần thiết. Nếu không có công thức ngữ cảnh, quy tắc sẽ đòi hỏi một chứng minh của bước $A(y) \rightarrow A(S(y))$ mà không có giả thiết nào. Những quy tắc như vậy có thể yếu hơn các tiên đề.

## Những phép cắt nào là tự do?

Vì sao không thể khử mọi phép cắt? Quy tắc quy nạp luôn để lại công thức $\neg A(0)$ trong kết luận của nó. Nếu dãy suy diễn cuối không chứa công thức này thì chỉ một phép cắt với một chứng minh của $A(0)$ mới bỏ nó đi được. Chứng minh của @lem:focl-reduction không giúp được gì cho phép cắt này. Chứng minh ấy đi lên cho đến khi gặp quy tắc đã tạo ra công thức, và ở đây đó là một phép quy nạp với một biến $t$. Ta không biết phải khai triển bao nhiêu bước.

Vậy các phép cắt trên các công thức quy nạp ở lại. Tin tốt là mọi phép cắt khác đều khử được. Để phát biểu điều này, ta cố định một lớp công thức mà trên đó các phép cắt được phép có mặt.

::: definition def:frag-free-cut (Phép cắt tự do) {lean="none: Mathlib không có phép tính dãy suy diễn cho số học"}
Cho $\Phi$ là một tập công thức ở dạng chuẩn phủ định chứa mọi literal. Giả sử tập này đóng đối với phép phủ định, đối với việc lấy công thức con theo nghĩa của Gentzen, và đối với phép thế hạng thức cho biến. Một phép cắt là *tự do* đối với $\Phi$, hay là một **phép cắt tự do** (free cut), nếu công thức cắt của nó không thuộc $\Phi$. *Hạng trên $\Phi$* của một công thức $C$ là $\operatorname{rk}_\Phi(C) = 0$ nếu $C$ thuộc $\Phi$. Trong trường hợp còn lại, hạng ấy bằng hạng lớn nhất trên $\Phi$ của các thành phần của $C$ cộng thêm một.
:::

Đối với phép tính của $\mathsf{I}\Sigma_n$, cho $\Phi_n$ là tập mọi công thức $\Sigma_n$ và $\Pi_n$. Các điều kiện đều đúng: một thành phần của $\exists y_1 \, \exists y_2 \, A$ là một công thức $\exists y_2 \, A[t/y_1]$ thuộc cùng lớp, và các công thức không có lượng từ thuộc $\Sigma_n$. Chẳng hạn, cho $L$ là $\forall x \, \exists y \, P(x, y)$ với $P$ không có lượng từ. Công thức $L$ không thuộc $\Phi_1$, và hạng của nó trên $\Phi_1$ là 1. Hạng thông thường $\operatorname{rk}(L)$ đếm cả những gì ở bên trong $P$.

::: theorem thm:frag-free-cut (Các phép cắt tự do khử được) {lean="none: Mathlib không có phép tính dãy suy diễn cho số học"}

1. Cho $\Phi$ như trong @def:frag-free-cut, và giả sử nó chứa các công thức chính của mọi tiên đề số học và của mọi quy tắc quy nạp. Giả sử $\Gamma$ có một phép suy dẫn với chiều cao nhiều nhất là $d$, trong đó mỗi công thức cắt có hạng trên $\Phi$ nhiều nhất là $\rho$. Khi đó $\Gamma$ có một phép suy dẫn với chiều cao nhiều nhất là $2_\rho(d)$ và không có phép cắt tự do. Nếu tính chất thuộc $\Phi$ là đệ quy nguyên thủy, như đối với $\Phi_n$, thì phép suy dẫn mới là một hàm đệ quy nguyên thủy của phép suy dẫn cũ, và $\mathsf{PRA}$ chứng minh rằng nó đúng như đã khẳng định.
2. Cho $n \ge 1$. Nếu $\mathsf{I}\Sigma_n$ chứng minh câu $\forall \vec{x} \, B(\vec{x})$ với $B$ thuộc $\Sigma_n$ thì câu này có một phép suy dẫn trong đó mỗi công thức thuộc $\Sigma_n$ hoặc $\Pi_n$, hoặc là một phần của câu $\Pi_{n + 1}$ này. Mọi công thức cắt đều thuộc $\Sigma_n$ hoặc $\Pi_n$.
3. Trong trường hợp này, dãy suy diễn $B(\vec{x})$, với các biến tự do, có một phép suy dẫn trong đó mọi công thức đều thuộc $\Sigma_n$ hoặc $\Pi_n$.
:::

Kế hoạch là đi lại qua chứng minh của @thm:focl-cut-elimination. Các bổ đề ở đó đi theo một công thức $C$ lên phía trên, đến các quy tắc đã tạo ra nó. Ta chỉ dùng chúng cho một $C$ không thuộc $\Phi$. Một công thức như vậy không bao giờ là công thức chính của một tiên đề số học hay của một quy tắc quy nạp. Vậy hai loại bước mới chỉ mang $C$ theo cùng với các công thức ngữ cảnh của chúng.

::: proof

1. *Phép thế và phép làm yếu.* Trong một phép suy dẫn, ta có thể đặt một hạng thức vào chỗ của một biến tự do, và ta có thể thêm các công thức vào mọi dãy suy diễn, với cùng chiều cao và cùng các hạng của những phép cắt. Trước hết hãy đặt tên mới cho mọi biến riêng. Khi đó mỗi bước vẫn là một bước cùng loại, kể cả đối với hai quy tắc mới.

   *Phép nghịch đảo.* Giả sử $\Gamma, C$ có một phép suy dẫn, và cho $C$ là $A \wedge B$ hoặc $\forall x \, A$ và không thuộc $\Phi$. Khi đó $\Gamma, A$ và $\Gamma, B$, hoặc $\Gamma, A[t/x]$ với mỗi $t$, có các phép suy dẫn với cùng các cận. Chứng minh là chứng minh của @lem:focl-inversion: hãy thay $C$ trong cả phép suy dẫn. Trong một tiên đề số học hay một quy tắc quy nạp, $C$ là một công thức ngữ cảnh, và ta có thể thay nó ở đó. Nếu $t$ chứa một biến riêng, trước hết hãy đổi tên biến riêng ấy.

   *Phép rút gọn.* Cho $\operatorname{rk}_\Phi(C) = \rho \ge 1$. Giả sử $\Gamma, C$ và $\Gamma, \neg C$ có các phép suy dẫn với chiều cao $a$ và $b$, trong đó mọi công thức cắt có hạng trên $\Phi$ nhỏ hơn $\rho$. Khi đó $\Gamma$ có một phép suy dẫn cùng loại với chiều cao nhiều nhất là $a + b$. Như trong chứng minh của @lem:focl-reduction, gọi $C$ là công thức có dạng một phép hội hoặc bắt đầu bằng $\forall$, và quy nạp theo $b$. Có hai trường hợp mới cho bước cuối của phép suy dẫn của $\Gamma, \neg C$.

   - Bước cuối là một tiên đề số học. Các công thức chính của nó thuộc $\Phi$, nên chúng có mặt trong $\Gamma$, và $\Gamma$ là một tiên đề.
   - Bước cuối là một quy tắc quy nạp với các công thức chính $\neg A(0)$ và $A(t)$. Chúng thuộc $\Phi$, nên chúng có mặt trong $\Gamma$. Mọi công thức của tiền đề có mặt trong $\Gamma, \neg C, \neg A(y), A(S(y))$. Hãy thêm $\neg A(y)$ và $A(S(y))$ vào phép suy dẫn của $\Gamma, C$. Giả thiết quy nạp cho ta $\Gamma, \neg A(y), A(S(y))$ với chiều cao nhiều nhất là $a + b - 1$. Cũng quy tắc quy nạp ấy suy ra $\Gamma$. Biến $y$ của nó không tự do trong $\Gamma$.

   Nếu $\neg C$ là công thức chính của một quy tắc cho $\vee$ hoặc $\exists$ thì phép cắt mới có công thức cắt là một thành phần của $C$. Hạng trên $\Phi$ của thành phần này nhỏ hơn $\rho$.

   *Mọi phép cắt tự do.* Bây giờ chứng minh của @thm:focl-cut-elimination dùng được nguyên văn, với hạng trên $\Phi$. Chứng minh ấy kết thúc khi mọi công thức cắt có hạng 0, và đó là các công thức thuộc $\Phi$. Mọi bước đều là các phép toán trên cây hữu hạn, như trong @rem:focl-primitive-recursive.

2. Theo @prop:frag-induction-rule, có một phép suy dẫn của câu này. Mọi công thức chính của các tiên đề số học và của các quy tắc quy nạp đều thuộc $\Phi_n$. Theo phần 1, có một phép suy dẫn không có phép cắt tự do. Hãy đi lên từ cuối. Trong các quy tắc cho các ký hiệu logic, một công thức mới trong một tiền đề là một phần của công thức chính. Trong một phép cắt hay một quy tắc quy nạp, công thức mới thuộc $\Phi_n$. Và các phần của những công thức thuộc $\Phi_n$ đều thuộc $\Phi_n$.

3. Nếu $\mathsf{I}\Sigma_n$ chứng minh câu này thì nó cũng chứng minh $B(\vec{x})$. Hãy dùng chứng minh của phần 2 cho dãy suy diễn $B(\vec{x})$, mà bản thân công thức này thuộc $\Phi_n$.
:::

::: example ex:frag-free-cut (Một phép cắt đi và một phép cắt ở lại)
Lại cho $L$ là $\forall x \, \exists y \, P(x, y)$, và ta hãy suy dẫn từ $L$ rằng $2^5$ tồn tại. Ta suy dẫn $L$ bằng quy tắc quy nạp: từ $\neg \exists y \, P(0, y), \exists y \, P(x, y)$ và một phép cắt với $\exists y \, P(0, y)$, ta được $\exists y \, P(x, y)$, và quy tắc cho $\forall$ cho ta $L$. Sau đó một phép cắt với $\neg L, \exists y \, P(\bar{5}, y)$ kết thúc chứng minh.

Phép cắt trên $L$ là tự do. Phép rút gọn đi lên ở phía của $\neg L$ và tìm ra số 5, là chỗ mà tại đó chứng minh dùng $L$. Vì vậy nó đặt $\bar{5}$ vào chỗ của $x$ trong phép suy dẫn của $L$. Phép cắt trên $\exists y \, P(0, y)$ không tự do, và nó ở lại. @fig:frag-free-cut cho thấy cả hai phép suy dẫn.
:::

::: figure fig:frag-free-cut {fig=f13-frag-free-cut width=1.0}
Phép suy dẫn của @ex:frag-free-cut trước và sau khi khử phép cắt tự do. Phép cắt trên công thức $L$ mất đi, và số 5 chuyển vào phép quy nạp. Phép cắt trên trường hợp đầu của phép quy nạp có mặt trong cả hai phép suy dẫn.
:::

## Cái giá của định lý

Hạng $\rho$ của một công thức trên $\Phi$ không có cận nào dùng được cho mọi chứng minh. Vậy cận $2_\rho(d)$ là một tháp mà chiều cao của nó phụ thuộc vào chứng minh. Với mỗi $\rho$ cố định, ta cần $\rho$ phép lấy lũy thừa, nhưng cho tất cả các chứng minh cùng một lúc, ta cần hàm $\rho \mapsto 2_\rho(d)$. Hàm này đệ quy nguyên thủy, nên $\mathsf{PRA}$ và $\mathsf{I}\Sigma_1$ chứng minh được định lý cho mọi phép suy dẫn cùng một lúc. @sec:frag-consistency dùng điều này. Một lý thuyết như $\mathsf{I}\Sigma_0$, trong đó ngay cả $2^x$ cũng không toàn phần, không thể đi theo chứng minh này.

::: pitfall pit:frag-free-cut (Tự do theo nghĩa nào?)
Ta gọi một phép cắt là tự do hay không theo lớp của công thức cắt. Nhiều cuốn sách lại nhìn vào nơi mà công thức cắt sinh ra, và gọi một phép cắt là tự do nếu công thức ấy không sinh ra từ một tiên đề, cũng không sinh ra từ một phép quy nạp. Khi đó ta còn khử được một số phép cắt trên các công thức $\Sigma_n$. Ta không cần điều này. Định nghĩa của ta có ưu điểm là chỉ nhìn một công thức, bạn đã thấy được phép cắt có được phép ở lại hay không.
:::

::: check chk:frag-free-cut

1. Trong các công thức cắt sau, những công thức nào là tự do đối với $\Phi_1$: $\exists y \, P(x, y)$, $\neg \exists y \, P(x, y)$, $\exists y \, P(0, y) \wedge \exists y \, P(\bar{1}, y)$?
2. Chứng minh của định lý dùng ở đâu điều kiện $\Phi$ đóng đối với việc lấy công thức con?
3. Quy tắc quy nạp với hạng thức đóng $t = \bar{2}$ có thể được thay bằng các phép cắt. Đó là những phép cắt nào?
:::
