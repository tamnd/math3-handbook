---
title: "Nội suy"
source: content/F13-proof-theory/02-cuts-and-herbrand/07-focl-interpolation.md
source_hash: "bee2abb6"
translator: agent
reviewed_by: ""
---

Giả sử $A \to B$ hằng đúng logic, trong đó $A$ nói về $P$ và một thứ tự $\leq$, còn $B$ nói về $Q$ và cùng thứ tự đó. Khi đó $B$ không dùng được những gì $A$ nói về $P$. Ta chờ đợi rằng có một mệnh đề $C$ chỉ nói về thứ tự, được $A$ kéo theo và kéo theo $B$. Với logic mệnh đề, F7 đã tìm một $C$ như vậy trong một phép suy dẫn (@thm:cutel-interpolation). Ở đây ta làm như vậy khi có lượng từ.

Trong mục này, ngôn ngữ chỉ có các ký hiệu quan hệ và các biến: không có ký hiệu hàm, không có hằng và không có đẳng thức. Các dấu $\top$ và $\bot$ là các ký hiệu logic và có thể xuất hiện trong mỗi công thức.

::: theorem thm:focl-interpolation (Nội suy Craig) {lean="none: Mathlib chưa có định lý nội suy cho logic bậc nhất"}
Cho $A$ và $B$ là các công thức ở dạng chuẩn phủ định của một ngôn ngữ chỉ có các ký hiệu quan hệ, không có đẳng thức. Nếu $A \to B$ suy dẫn được thì có một công thức $C$ với các tính chất sau:

1. hai công thức $A \to C$ và $C \to B$ suy dẫn được;
2. mỗi ký hiệu quan hệ trong $C$ xuất hiện trong cả $A$ lẫn $B$, và mỗi biến tự do của $C$ tự do trong cả $A$ lẫn $B$.

Một chương trình tính $C$ từ một phép suy dẫn không có cắt của $\neg A, B$.
:::

Công thức $C$ là một *công thức nội suy*. Các dấu $\top$ và $\bot$ là cần thiết: nếu $A$ và $B$ không có ký hiệu quan hệ chung nào thì $C$ chỉ còn hai dấu này để dùng. Phương pháp là của Maehara. Nó tách mỗi dãy suy diễn của phép suy dẫn thành phần đến từ $\neg A$ và phần đến từ $B$, và dựng $C$ từ các tiên đề đi xuống.

::: lemma lem:focl-maehara (Tách một phép suy dẫn) {lean="none: Mathlib chưa có định lý nội suy cho logic bậc nhất"}
Giả sử $\Gamma \cup \Delta$ có một phép suy dẫn không có cắt trong một ngôn ngữ chỉ có các ký hiệu quan hệ, không có đẳng thức. Khi đó có một công thức $C$ sao cho $\Gamma, C$ và $\neg C, \Delta$ suy dẫn được, và mỗi ký hiệu quan hệ cũng như mỗi biến tự do của $C$ xuất hiện trong $\Gamma$ và trong $\Delta$, trong đó các biến xuất hiện tự do.
:::

::: proof
Ta dùng quy nạp theo phép suy dẫn. Nếu một công thức chính thuộc cả $\Gamma$ lẫn $\Delta$, ta coi nó là một công thức của $\Gamma$. Trong mỗi bước, ta áp dụng giả thiết quy nạp cho một tiền đề, với công thức phụ ở cùng phía với công thức chính. Phép làm yếu thêm các công thức mà quy tắc không giữ lại.

*Các tiên đề.* Theo hệ quả (c) của @lem:focl-axioms, có các trường hợp sau. Nếu $\Gamma$ chứa $\top$ hoặc một cặp $L, \neg L$, lấy $C = \bot$: khi đó $\Gamma, \bot$ và $\top, \Delta$ là các tiên đề. Nếu $\Delta$ chứa $\top$ hoặc một cặp như vậy, lấy $C = \top$. Nếu $L$ thuộc $\Gamma$ và $\neg L$ thuộc $\Delta$, lấy $C = \neg L$. Khi đó $\Gamma, \neg L$ và $L, \Delta$ là các tiên đề, và mọi ký hiệu của $L$ là chung.

*Và.* Nếu $A \wedge B$ thuộc $\Gamma$ thì các tiền đề cho $C_0$ với $\Gamma, A, C_0$ và $\neg C_0, \Delta$, và cho $C_1$ với $\Gamma, B, C_1$ và $\neg C_1, \Delta$. Lấy $C = C_0 \vee C_1$. Các bước cho $\vee$ dẫn tới $\Gamma, A, C$ và $\Gamma, B, C$, và quy tắc cho $\wedge$ dẫn tới $\Gamma, C$. Ở phía kia, quy tắc cho $\wedge$ dẫn tới $\neg C_0 \wedge \neg C_1, \Delta$. Nếu $A \wedge B$ thuộc $\Delta$, lấy $C = C_0 \wedge C_1$ theo cùng cách ấy.

*Hoặc, và với mọi.* Công thức $C$ của tiền đề giữ nguyên. Với $\forall x \, A$ thuộc $\Gamma$ và biến riêng $y$, ta có $\Gamma, A[y/x], C$. Biến $y$ không tự do trong $\Delta$, nên nó không tự do trong $C$, và ta được phép dùng quy tắc cho $\forall$. Với $\forall x \, A$ thuộc $\Delta$, lập luận giống như vậy.

*Tồn tại.* Hạng thức của bước này là một biến $z$. Giả sử $\exists x \, A$ thuộc $\Gamma$, với $\Gamma, A[z/x], C_0$ và $\neg C_0, \Delta$. Quy tắc cho $\exists$ dẫn tới $\Gamma, C_0$. Nếu $z$ tự do trong $\Gamma$ hoặc không tự do trong $C_0$, lấy $C = C_0$. Trong trường hợp còn lại, $z$ tự do trong $C_0$ và trong $\Delta$, nhưng không còn tự do ở bên trái. Lấy $C = \forall z \, C_0$. Quy tắc cho $\forall$ dẫn tới $\Gamma, \forall z \, C_0$, vì $z$ không tự do trong $\Gamma$. Quy tắc cho $\exists$ dẫn tới $\exists z \, \neg C_0, \Delta$. Nếu $\exists x \, A$ thuộc $\Delta$ và $z$ tự do trong $C_0$ nhưng không tự do trong $\Delta$, lấy $C = \exists z \, C_0$. Khi đó ta được $\Gamma, \exists z \, C_0$ bằng quy tắc cho $\exists$, và $\forall z \, \neg C_0, \Delta$ bằng quy tắc cho $\forall$.
:::

::: proof {of=thm:focl-interpolation}
Nếu $\neg A \vee B$ suy dẫn được thì $\neg A, B$ cũng suy dẫn được theo phép nghịch đảo, và nó có một phép suy dẫn không có cắt. @lem:focl-maehara với $\Gamma = \{\neg A\}$ và $\Delta = \{B\}$ cho $C$ sao cho $\neg A, C$ và $\neg C, B$ suy dẫn được. Các bước cho $\vee$ dẫn tới $A \to C$ và $C \to B$. Mỗi bước trong chứng minh của bổ đề là một phép tính.
:::

Vậy các lượng từ của công thức nội suy đến từ các bước cho $\exists$. Biến nào không còn ở bên trái thì nhận $\forall$, và biến nào không còn ở bên phải thì nhận $\exists$.

::: example ex:focl-order (Hai câu về một thứ tự)
Cho $A$ là $\exists x \, (P(x) \wedge \forall y \, x \leq y)$, câu này nói rằng có một phần tử nhỏ nhất có tính chất $P$. Cho $B$ là $\forall y \, \exists x \, (x \leq y \vee Q(y))$. Ở đây $\leq$ là một ký hiệu quan hệ không có tiên đề nào. Ở dạng một phía, ta suy dẫn $\neg A, B$ với $\neg A = \forall x \, (\neg P(x) \vee \exists y \, \neg (x \leq y))$. Ta đọc phép suy dẫn từ cuối đi lên, và đọc các công thức nội suy từ tiên đề đi xuống.

| Bước, từ cuối đi lên | Dãy suy diễn ở trên bước đó, phần bên trái và phần bên phải | $C$ cho dãy suy diễn này |
| --- | --- | --- |
| với mọi, với $b$, trong $B$ | $\neg A \ \mid\ \exists x \, (x \leq b \vee Q(b))$ | $\forall y \, \exists x \, x \leq y$ |
| với mọi, với $a$, trong $\neg A$ | $\neg P(a) \vee \exists y \, \neg (a \leq y) \ \mid\ \exists x \, (x \leq b \vee Q(b))$ | $\forall y \, \exists x \, x \leq y$ |
| hoặc | $\exists y \, \neg (a \leq y) \ \mid\ \exists x \, (x \leq b \vee Q(b))$ | $\forall y \, \exists x \, x \leq y$ |
| tồn tại, với $b$, ở bên trái | $\neg (a \leq b) \ \mid\ \exists x \, (x \leq b \vee Q(b))$ | $\exists x \, x \leq b$ |
| tồn tại, với $a$, ở bên phải | $\neg (a \leq b) \ \mid\ a \leq b \vee Q(b)$ | $a \leq b$ |
| hoặc | $\neg (a \leq b) \ \mid\ a \leq b$ | $a \leq b$ |

Trong dòng cuối, tiên đề có $L = \neg (a \leq b)$ ở bên trái, nên $C = \neg L$. Lên một dòng nữa, $a$ không còn tự do ở bên phải, và $C$ nhận $\exists x$. Trong bước tiếp theo, $b$ mất đi ở bên trái, và $C$ nhận $\forall y$. Công thức nội suy là $\forall y \, \exists x \, x \leq y$, “mỗi phần tử có một phần tử nào đó ở dưới nó hoặc bằng nó”. Bây giờ hãy đổi chỗ hai bước cho $\exists$. Khi đó $b$ mất đi trước, và cùng phương pháp ấy cho $\exists x \, \forall y \, x \leq y$, “có một phần tử nhỏ nhất”. Cả hai đều đúng, và công thức thứ hai kéo theo công thức thứ nhất. @fig:focl-interpolation cho thấy hai ngôn ngữ.
:::

::: figure fig:focl-interpolation {fig=f13-focl-interpolation width=1.0}
Các ngôn ngữ của hai câu trong @ex:focl-order. Công thức $A$ dùng $P$ và $\leq$, còn $B$ dùng $Q$ và $\leq$. Các công thức nội suy chỉ dùng phần chung. Một mũi tên là một phép kéo theo suy dẫn được.
:::

Khi có đẳng thức, @exr:focl-interpolation-equality lấy các luật của đẳng thức làm tiên đề. Craig đã chứng minh định lý có đẳng thức, cho một ngôn ngữ không có ký hiệu hàm [@craig1957]. Khi có đẳng thức, định lý cũng đúng cho các ngôn ngữ có ký hiệu hàm. Các ký hiệu này cần được xử lý cẩn thận, vì một hạng thức có một ký hiệu của một phía có thể đứng trong công thức nội suy và phải được thay bằng một biến có lượng từ. Lyndon đã chỉ ra rằng có thể phân biệt các dấu [@lyndon1959]: một ký hiệu quan hệ chỉ xuất hiện trong $C$ không kèm phủ định nếu nó xuất hiện như vậy trong cả $A$ lẫn $B$, và với các lần xuất hiện kèm phủ định thì cũng thế. Chứng minh ở trên cũng cho điều này, vì một literal chỉ đi vào $C$ trong trường hợp cuối cùng của các tiên đề.

::: check chk:focl-interpolation

1. Cho $A$ là $\forall x \, P(x)$ và cho $B$ là $\exists x \, P(x) \vee R$. Hãy suy dẫn $\neg A, B$ và tìm công thức nội suy.
2. Giả sử $A \to B$ suy dẫn được, và $A$ và $B$ không có ký hiệu quan hệ chung nào. Chứng minh có thể cho những công thức nội suy nào, và điều này nói gì về $\neg A$ và $B$?
3. Trường hợp nào trong chứng minh của @lem:focl-maehara sẽ thất bại nếu hạng thức $z$ có thể là $f(z')$ với $f$ chỉ có trong $\Gamma$?
:::
