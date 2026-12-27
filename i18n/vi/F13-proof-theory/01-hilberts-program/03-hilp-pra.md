---
title: "Những phương tiện hữu hạn"
source: content/F13-proof-theory/01-hilberts-program/03-hilp-pra.md
source_hash: "b44ef1e6"
translator: agent
reviewed_by: ""
---

Những phương pháp nào là hữu hạn? Hilbert đưa ra các ví dụ mà không đưa ra định nghĩa. Ông tính toán với các xâu ký hiệu, ông định nghĩa các hàm bằng đệ quy, và ông dùng quy nạp cho những mệnh đề mà ta kiểm tra được trong mỗi trường hợp. Chứng minh của @prop:hilp-toy-consistent cũng làm như vậy: nó định nghĩa số ký hiệu $S$ bằng đệ quy theo hạng thức, và dùng quy nạp cho một đẳng thức giữa các số đếm. Trong mục này ta gom các phương pháp đó vào một lý thuyết.

## Lý thuyết

Trước hết là các hàm. Một hàm đệ quy nguyên thủy được dựng từ vài hàm ban đầu bằng phép hợp và bằng đệ quy $h(x, 0) = f(x)$, $h(x, y + 1) = g(x, y, h(x, y))$ (@def:prec-primitive-recursive). Các bước dựng nên nó tạo thành một hạng thức hữu hạn, và ta gọi hạng thức này là một *định nghĩa* của hàm. Một hàm có nhiều định nghĩa. Lý thuyết có một ký hiệu hàm cho mỗi định nghĩa.

::: definition def:hilp-pra (Số học đệ quy nguyên thủy) {lean="none: Mathlib không có lý thuyết PRA"}
Ngôn ngữ của $\mathsf{PRA}$ có ký hiệu $=$, hằng $0$, ký hiệu hàm một ngôi $S$, và một ký hiệu hàm cho mỗi định nghĩa của một hàm đệ quy nguyên thủy, với cùng số đối số. **Số học đệ quy nguyên thủy** là lý thuyết $\mathsf{PRA}$ trong logic bậc nhất cổ điển với các tiên đề sau.

1. Ta có $S(x) \ne 0$, và $S(x) = S(y) \rightarrow x = y$.
2. Các *đẳng thức xác định* của mỗi ký hiệu hàm. Với các hàm ban đầu, đó là $\operatorname{zero}(x) = 0$, $\operatorname{succ}(x) = S(x)$ và $\operatorname{proj}^k_i(x_1, \dots, x_k) = x_i$. Với phép hợp $h$ của $g$ với $f_1, \dots, f_l$, đẳng thức là $h(\vec{x}) = g(f_1(\vec{x}), \dots, f_l(\vec{x}))$. Với đệ quy $h$ từ $f$ và $g$, có hai đẳng thức $h(\vec{x}, 0) = f(\vec{x})$ và $h(\vec{x}, S(y)) = g(\vec{x}, y, h(\vec{x}, y))$. Nếu đệ quy bắt đầu bằng một số $a$ thì hai đẳng thức là $h(0) = \bar{a}$ và $h(S(y)) = g(y, h(y))$.
3. *Quy nạp* cho các công thức không có lượng từ: với mỗi công thức $A(x)$ không có lượng từ, có thể chứa thêm các biến khác,
$$ A(0) \wedge \forall x \, \bigl( A(x) \rightarrow A(S(x)) \bigr) \rightarrow \forall x \, A(x) . $$ {#eq:hilp-pra-induction}
:::

Các biến tự do trong một tiên đề thay cho mọi số, nên hãy đọc mỗi tiên đề với lượng từ với mọi đặt ở phía trước. Ta viết $f$ cho ký hiệu của một định nghĩa của $f$, và các hàm quen thuộc giữ cách viết thông thường. Chẳng hạn, $x + y$ trong $\mathsf{PRA}$ là ký hiệu cho định nghĩa $\operatorname{Rec}(\operatorname{proj}^1_1, \operatorname{succ} \circ \operatorname{proj}^3_3)$ trong @prop:prec-arithmetic. Các đẳng thức xác định của nó, cùng với các đẳng thức xác định của các thành phần, cho
$$ x + 0 = x, \qquad x + S(y) = S(x + y) , $$ {#eq:hilp-pra-sum}
và đây là hai quy tắc cuối cùng của @sec:hilp-opening. Cũng theo cách ấy, ta được $x \cdot 0 = 0$ và $x \cdot S(y) = x \cdot y + x$, và các đẳng thức cho lũy thừa, cho số liền trước và cho hiệu $x \mathbin{\dot -} y$, phép trừ dừng lại ở 0.

@fig:hilp-pra cho thấy ba tầng. Tầng thứ nhất phát triển lên trên: một hàm mới được định nghĩa từ các hàm cũ hơn. Tầng thứ hai thêm các đẳng thức của mỗi hàm mới. Tầng thứ ba là một nguyên lý chung, đó là quy nạp, và nguyên lý này ở lại mức các trường hợp riêng lẻ, vì công thức $A(x)$ không có lượng từ.

::: figure fig:hilp-pra {fig=f13-hilp-pra width=0.95}
Ba tầng của $\mathsf{PRA}$. Tầng thấp nhất có các ký hiệu hàm, mỗi ký hiệu được định nghĩa từ những ký hiệu trước nó: tổng từ hàm kế tiếp, tích từ tổng, lũy thừa từ tích. Tầng giữa có hai đẳng thức của mỗi hàm. Tầng trên cùng có một quy tắc cho tất cả: từ $A(0)$ và bước từ $A(x)$ đến $A(S(x))$, quy tắc này đi tới $A(x)$ với mỗi $x$, cho một công thức $A$ không có lượng từ.
:::

Hãy so sánh với $\mathsf{PA}$ (@def:pa-peano-arithmetic). Lý thuyết $\mathsf{PA}$ chỉ có các ký hiệu hàm $S$, $+$ và $\cdot$, và có quy nạp cho mọi công thức. Một công thức có lượng từ như $\forall y \, \exists z \, B(x, y, z)$ nói về vô hạn số trong mỗi bước của một phép quy nạp. Lý thuyết $\mathsf{PRA}$ cấm điều này, và đổi lại có nhiều hàm hơn.

Trong dạng dùng ở đây, logic của $\mathsf{PRA}$ có các lượng từ, dù quy nạp không dùng chúng. Cách chọn này thuận tiện, vì ta muốn viết “có một chứng minh” thành một công thức của $\mathsf{PRA}$. Hilbert, Bernays và Skolem [@skolem1923; @hilbertbernays1968] ưa dùng một phép tính không có lượng từ, trong đó quy nạp là một quy tắc cho các công thức không có lượng từ. Hai dạng này chứng minh cùng các công thức không có lượng từ. Lý do là định lý Herbrand ở Mục 2.4, và ta không dùng kết quả này.

## Ba chứng minh

Ta chứng minh rằng phép cộng có tính giao hoán. Mỗi phép quy nạp dành cho một đẳng thức, và các biến khác được giữ cố định.

::: example ex:hilp-commutative (Phép cộng giao hoán trong $\mathsf{PRA}$)
*Phép quy nạp thứ nhất:* $0 + x = x$. Với $x = 0$, đẳng thức này là $0 + 0 = 0$, một trường hợp riêng của @eq:hilp-pra-sum. Giả sử $0 + x = x$. Khi đó $0 + S(x) = S(0 + x) = S(x)$.

*Phép quy nạp thứ hai, theo $x$ với $y$ cố định:* $S(y) + x = S(y + x)$. Với $x = 0$, cả hai vế là $S(y)$. Giả sử đẳng thức đúng với $x$. Khi đó
$$ S(y) + S(x) = S(S(y) + x) = S(S(y + x)) = S(y + S(x)) . $$
Bước đầu và bước cuối dùng @eq:hilp-pra-sum, còn bước ở giữa dùng giả thiết quy nạp.

*Phép quy nạp thứ ba, theo $x$ với $y$ cố định:* $y + x = x + y$. Với $x = 0$, ta có $y + 0 = y = 0 + y$ theo phép quy nạp thứ nhất. Giả sử $y + x = x + y$. Khi đó
$$ y + S(x) = S(y + x) = S(x + y) = S(x) + y , $$
trong đó bước cuối là phép quy nạp thứ hai với hai chữ đổi chỗ cho nhau.
:::

F2 chứng minh cùng luật này trong $\mathsf{PA}$ (@prop:pa-add-commutative). Trong $\mathsf{PA}$, ta được phép đặt lượng từ $\forall y$ vào công thức quy nạp. Trong $\mathsf{PRA}$, việc này không được phép, và cũng không cần thiết. Một số chứng minh dùng lượng từ như thế phải thay đổi. Nếu bước từ $x$ đến $S(x)$ cần giả thiết quy nạp cho một giá trị khác của $y$ thì công thức quy nạp phải có $\forall y$ ở phía trước, và $\mathsf{PRA}$ cần một ý tưởng mới. @exr:hilp-trichotomy có một trường hợp mà một đẳng thức được chọn khéo sửa được điều này.

Thứ tự không cần ký hiệu mới: $x < y$ là cách viết tắt của $y \mathbin{\dot -} x \ne 0$, và $x \le y$ là cách viết tắt của $x \mathbin{\dot -} y = 0$. Theo @exr:hilp-trichotomy, $\mathsf{PRA}$ chứng minh rằng đúng một trong ba trường hợp $x < y$, $x = y$ và $y < x$ xảy ra, và $x \le y$ có nghĩa là $x < y$ hoặc $x = y$. Các luật thông thường suy ra bằng những phép quy nạp tương tự, và từ đây ta dùng chúng.

## Công thức không có lượng từ là đẳng thức

Một công thức không có lượng từ có thể dài, với nhiều đẳng thức, với “và”, “hoặc” và “không”. Một hàm có thể mang toàn bộ giá trị chân lý của nó.

::: lemma lem:hilp-indicator (Các công thức không có lượng từ) {lean="none: Mathlib không có lý thuyết PRA"}
Với mỗi công thức $A(\vec{x})$ của $\mathsf{PRA}$ không có lượng từ, có một ký hiệu hàm $\chi_A$ sao cho $\mathsf{PRA}$ chứng minh
$$ \chi_A(\vec{x}) = 0 \vee \chi_A(\vec{x}) = \bar{1} \qquad \text{và} \qquad A(\vec{x}) \leftrightarrow \chi_A(\vec{x}) = \bar{1} . $$
:::

::: proof
Đặt $n(z) = 1 \mathbin{\dot -} z$. Bằng quy nạp, $\mathsf{PRA}$ chứng minh rằng $z = 0$ hoặc $z = S(\operatorname{pred}(z))$. Trong trường hợp thứ nhất $n(z) = \bar{1}$, và trong trường hợp thứ hai $n(z) = 0$. Vậy $n(z) = \bar{1}$ tương đương với $z = 0$.

Với một đẳng thức $t = u$, đặt $\chi_A = n\bigl( (t \mathbin{\dot -} u) + (u \mathbin{\dot -} t) \bigr)$. Một tổng chỉ bằng 0 khi cả hai số hạng bằng 0, vì $S(z)$ không bao giờ bằng 0. Theo @exr:hilp-trichotomy, cả hai hiệu bằng 0 khi và chỉ khi $t = u$. Với $\neg A$, ta lấy $n(\chi_A)$, và với $A \wedge B$, ta lấy $\chi_A \cdot \chi_B$. Các liên từ còn lại viết được bằng hai liên từ này. Các tương đương suy ra từ hai giá trị có thể có của $\chi_A$ và $\chi_B$.
:::

Vậy một công thức không có lượng từ dùng được như một đẳng thức. Điều tương tự đúng cho các lượng từ bị chặn: một hàm chạy qua mọi $y < z$ quyết định $\forall y < z \, A(\vec{x}, y)$, và $\mathsf{PRA}$ chứng minh rằng hàm ấy làm đúng việc này (@exr:hilp-least-number). Ta cũng được dùng các lượng từ như thế trong các phép quy nạp. Từ đó ta có dạng mạnh của quy nạp, trong đó bước quy nạp dùng mệnh đề cho mọi số nhỏ hơn. Trong $\mathsf{PRA}$, một công thức $\Sigma_1$ là một công thức $\exists \vec{y} \, A$ với $A$ không có lượng từ, và một công thức $\Pi_1$ là một công thức $\forall \vec{y} \, A$ thuộc loại này. Một mệnh đề thực viết được thành một câu $\Pi_1$ như vậy.

## Luận đề Tait

Các phương pháp của $\mathsf{PRA}$ không có lượng từ là hữu hạn luận theo nghĩa của @sec:hilp-program. Các hàm được tính bằng những vòng lặp có độ dài biết trước, và quy nạp dành cho những mệnh đề mà ta kiểm tra được. Chiều ngược lại có đúng không? Tait đưa ra các lập luận rằng nó đúng [@tait1981]: một hàm là hữu hạn luận khi và chỉ khi nó đệ quy nguyên thủy, và một chứng minh hữu hạn luận là một chứng minh mà ta viết được trong $\mathsf{PRA}$. Đây là *luận đề Tait*.

Đó là một luận đề chứ không phải một định lý, vì cùng lý do như luận đề Church-Turing (@def:murec-church-turing). Một vế của nó là một ý niệm chưa từng được định nghĩa chính xác, nên không có gì để chứng minh. Ta chỉ có thể so sánh định nghĩa với các ví dụ. Một số ví dụ chống lại luận đề này. Hilbert và các học trò của ông cũng đã dùng những phép đệ quy không phải là đệ quy nguyên thủy, và bài tổng quan của Zach thuật lại cuộc thảo luận [@zach2007]. Trong cuốn sách này, “hữu hạn luận” là một từ để nêu động cơ. Mọi định lý đều nói $\mathsf{PRA}$ và có ý nói tới lý thuyết của @def:hilp-pra.

::: pitfall pit:hilp-pra-functions (Có tên cho một hàm và chứng minh rằng hàm ấy toàn phần)
Hàm Ackermann tính được, và nó không đệ quy nguyên thủy (@thm:prec-ackermann-not-pr). Vì vậy $\mathsf{PRA}$ không có ký hiệu nào cho nó. Điều này không có nghĩa là $\mathsf{PRA}$ không nói được về hàm Ackermann: công thức “$z$ là mã của một tính toán giá trị tại $x, y$” không có lượng từ. Điều mà $\mathsf{PRA}$ không chứng minh được là một $z$ như vậy tồn tại với mọi $x$ và $y$. Chương 5 và 8 phát biểu chính xác điều này.
:::

::: check chk:hilp-pra

1. Ký hiệu của $x \cdot y$ cần những đẳng thức xác định nào, nếu bạn tính cả các đẳng thức của mọi thành phần của nó, trừ các hàm ban đầu?
2. Công thức $\forall y < x \; \neg (y \cdot y = \bar{2})$ có được phép làm công thức quy nạp hay không?
3. Vì sao một hàm có nhiều hơn một ký hiệu trong $\mathsf{PRA}$?
:::
