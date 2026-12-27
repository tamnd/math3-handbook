---
title: "Định lý Herbrand"
source: content/F13-proof-theory/02-cuts-and-herbrand/04-focl-herbrand.md
source_hash: "ff80341f"
translator: agent
reviewed_by: ""
---

Một phép suy dẫn không có cắt chứng minh $\exists x \, A$ bằng các bước cho $\exists$, và mỗi bước như vậy có một hạng thức. Mục này thu thập các hạng thức đó và chỉ ra rằng chúng là danh sách hữu hạn mà ta đã hỏi tới trong @sec:focl-opening.

## Các công thức không có lượng từ

Trước hết ta cần thấy rằng với các công thức không có lượng từ thì không có gì bị che giấu, và một chương trình quyết định được những công thức nào trong số đó hằng đúng logic.

::: lemma lem:focl-quantifier-free (Tính hằng đúng logic khi không có lượng từ) {lean="none: Mathlib chưa có phép tính này"}
Cho $\Gamma$ là một dãy suy diễn không có lượng từ. Hãy thay một công thức $A \vee B$ của $\Gamma$ bằng hai công thức $A, B$. Hãy thay một dãy suy diễn $\Gamma', A \wedge B$ bằng hai dãy suy diễn $\Gamma', A$ và $\Gamma', B$. Tiếp tục cho đến khi mọi công thức đều là literal. Quá trình này kết thúc, và $\Gamma$ hằng đúng logic khi và chỉ khi mỗi dãy suy diễn ở cuối quá trình là một tiên đề. Vì vậy một chương trình quyết định được $\Gamma$ có hằng đúng logic hay không.
:::

::: proof
Mỗi lần thay làm giảm số dấu $\wedge$ và $\vee$ trong một dãy suy diễn, nên quá trình kết thúc. Tập $\Gamma', A \vee B$ hằng đúng logic khi và chỉ khi $\Gamma', A, B$ hằng đúng logic, vì trong một cấu trúc, có một trong hai công thức $A, B$ đúng khi và chỉ khi $A \vee B$ đúng. Cũng như vậy, $\Gamma', A \wedge B$ hằng đúng logic khi và chỉ khi cả $\Gamma', A$ lẫn $\Gamma', B$ hằng đúng logic. Một dãy suy diễn gồm các literal hằng đúng logic khi và chỉ khi nó là một tiên đề, và @lem:focl-axioms nói cách kiểm tra điều này.
:::

Bổ đề tiếp theo làm phần việc chính của mục này. Một công thức có *dạng tiền tố* nếu mọi lượng từ của nó đứng ở phía trước (@def:fol-prenex). Phần đứng sau các lượng từ là *ma trận* của nó.

::: lemma lem:focl-instances (Chỉ cần các công thức phụ) {lean="none: Mathlib chưa có phép tính này"}
Cho một phép suy dẫn không có cắt của một tập $\Gamma$ gồm các công thức dạng tiền tố. Gọi $I$ là tập gồm các công thức của $\Gamma$ không có lượng từ và mọi công thức phụ không có lượng từ trong các bước cho $\forall$ và $\exists$. Khi đó $I$ hằng đúng logic.
:::

::: proof
Ta dùng quy nạp theo phép suy dẫn. Với một tiên đề, $I$ chứa các literal của $\Gamma$.

Nếu quy tắc cuối là quy tắc cho $\forall$ hoặc $\exists$, gọi $I'$ là tập tương ứng với phép suy dẫn của tiền đề. Tiền đề chỉ chứa các công thức của $\Gamma$ và công thức phụ. Nếu công thức phụ không có lượng từ thì nó thuộc $I$ theo định nghĩa. Vậy $I' \subseteq I$, và $I$ hằng đúng logic vì $I'$ hằng đúng logic.

Nếu quy tắc cuối là quy tắc cho $\wedge$ thì công thức chính $A \wedge B$ của nó có dạng tiền tố và không bắt đầu bằng một lượng từ, nên công thức ấy không có lượng từ và thuộc $I$. Theo giả thiết quy nạp, $I, A$ và $I, B$ hằng đúng logic. Lấy một cấu trúc và một phép gán mà không công thức nào của $I$ đúng. Khi đó $A$ và $B$ đúng, và do đó $A \wedge B$ đúng, một mâu thuẫn. Quy tắc cho $\vee$ được xét theo cùng cách ấy.
:::

## Định lý

Một câu $\forall \vec y \, B$ với $B$ không có lượng từ là một *câu phổ dụng*. Một *trường hợp riêng đóng* của $B$ là một công thức $B(\vec s\,)$ với các hạng thức $\vec s$ không có biến nào.

::: theorem thm:focl-herbrand (Định lý Herbrand) {lean="none: Mathlib chưa có định lý Herbrand"}
Giả sử ngôn ngữ có ít nhất một hằng. Cho $U$ là một tập các câu phổ dụng, và cho $\exists \vec x \, A$ là một câu với $A$ không có lượng từ. Các điều sau tương đương:

1. Ta có $U \vdash \exists \vec x \, A$.
2. Có các trường hợp riêng đóng $B_1, \dots, B_n$ của các ma trận của các câu thuộc $U$, và có các bộ $\vec t_1, \dots, \vec t_m$ gồm các hạng thức đóng với $m \geq 1$, sao cho công thức
$$ B_1 \wedge \dots \wedge B_n \ \to \ A(\vec t_1) \vee \dots \vee A(\vec t_m) $$
hằng đúng logic.

Ta đọc được các hạng thức từ mỗi phép suy dẫn không có cắt của $\exists \vec x \, A$ và các phủ định của những câu thuộc $U$ được dùng.
:::

::: proof
*Từ 1 tới 2.* Một phép suy dẫn trong suy diễn tự nhiên chỉ dùng hữu hạn câu của $U$. Theo @prop:focl-equivalent và @thm:focl-cut-elimination, có một phép suy dẫn không có cắt của dãy suy diễn $\Gamma$ gồm $\exists \vec x \, A$ và các công thức $\exists \vec y \, \neg B$ ứng với các câu $\forall \vec y \, B$ này. Mọi công thức của $\Gamma$ có dạng tiền tố và chỉ có lượng từ $\exists$. Theo tính chất công thức con, không có bước nào cho $\forall$, và mỗi công thức của phép suy dẫn bắt đầu bằng $\exists$ là $\exists \vec x \, A$ hoặc $\exists \vec y \, \neg B$ với các hạng thức thay cho một số biến đầu tiên. Vì vậy mỗi công thức phụ không có lượng từ trong một bước cho $\exists$ là một trường hợp riêng $A(\vec t\,)$ hoặc $\neg B(\vec s\,)$. Một công thức của $\Gamma$ không có lượng từ được coi là một trường hợp riêng của chính nó. Theo @lem:focl-instances, một tập hữu hạn gồm các trường hợp riêng như vậy hằng đúng logic.

Các hạng thức có thể có biến tự do. Ta đặt một hằng vào chỗ của mọi biến đó; tập vẫn hằng đúng logic. Nếu trong tập không có trường hợp riêng nào của $A$, ta thêm một trường hợp riêng, và ta làm được việc này vì ngôn ngữ có một hằng. Bây giờ tập gồm $\neg B_1, \dots, \neg B_n, A(\vec t_1), \dots, A(\vec t_m)$, và phép tuyển của các công thức trong tập là công thức trong 2.

*Từ 2 tới 1.* Từ $U$ ta suy dẫn $B_1, \dots, B_n$ bằng ${\forall}\mathrm{E}$. Công thức hằng đúng logic trong 2 suy dẫn được theo tính đầy đủ, và do đó $U \vdash A(\vec t_1) \vee \dots \vee A(\vec t_m)$. Mỗi $A(\vec t_i)$ cho $\exists \vec x \, A$ bằng ${\exists}\mathrm{I}$, và ${\vee}\mathrm{E}$ nối các trường hợp lại.
:::

Định lý này có tên là **định lý Herbrand**. Nó biến một câu hỏi về các lượng từ thành một câu hỏi về hữu hạn công thức không có lượng từ. Phép tuyển $A(\vec t_1) \vee \dots \vee A(\vec t_m)$ được gọi là một *tuyển Herbrand*. Nếu phép suy dẫn có chiều cao $h$ thì nó có ít hơn $2^h$ bước cho $\exists$, và do đó trong tuyển này có ít hơn $2^h$ trường hợp riêng, nếu ta không thêm trường hợp riêng nào bằng tay. Nếu ngôn ngữ không có hằng nào, ta thêm một hằng. Các cấu trúc không rỗng, nên sau khi thêm hằng, các câu của ngôn ngữ cũ suy dẫn được vẫn như trước.

::: example ex:focl-two-pairs (Câu hỏi mở đầu)
Cho $U$ gồm $\neg Q(s)$ và $Q(p(p(s, s), s))$; hai câu này không có lượng từ, và do đó chúng là các câu phổ dụng. Trong @sec:focl-opening ta đã chứng minh $\exists x \, \exists y \, E(x, y)$ từ $U$. Công thức
$$ \neg Q(s) \wedge Q(p(p(s, s), s)) \ \to \ E(s, s) \vee E(p(s, s), s) $$
hằng đúng logic, theo một bảng chân trị cho ba nguyên tử $Q(s)$, $Q(p(s, s))$ và $Q(p(p(s, s), s))$. Vậy nó có dạng của điểm 2 với $m = 2$. Hai cấu trúc của @sec:focl-opening chỉ ra rằng không thể có $m = 1$. Chứng minh bằng cách phân chia trường hợp đã để lại một phép tuyển với hai thành phần, vì mỗi chứng minh như vậy buộc phải thế.
:::

::: example ex:focl-successor (Một hạng thức là không đủ)
Phép suy dẫn trong @ex:focl-two-terms có hai bước cho $\exists$, với các hạng thức $c$ và $f(c)$. Vậy công thức
$$ (P(c) \to P(f(c))) \ \vee \ (P(f(c)) \to P(f(f(c)))) $$
hằng đúng logic. Nếu thành phần thứ nhất sai thì $P(f(c))$ sai, và thành phần thứ hai đúng. Không có hạng thức đóng $t$ nào một mình là đủ. Lấy cấu trúc có các phần tử là các hạng thức $c, f(c), f(f(c)), \dots$, mỗi hạng thức có giá trị là chính nó, và cho $P$ chỉ đúng với $t$. Khi đó $P(t) \to P(f(t))$ sai. @fig:focl-herbrand đánh dấu hai hạng thức trong phép suy dẫn.
:::

::: figure fig:focl-herbrand {fig=f13-focl-herbrand width=1.0}
Phép suy dẫn của @ex:focl-two-terms, trong đó $D$ là $\exists x \, (P(x) \to P(f(x)))$. Các hạng thức của hai bước cho $\exists$ được đánh dấu. Hai trường hợp riêng của $P(x) \to P(f(x))$ ứng với các hạng thức này tạo thành tuyển Herbrand.
:::

::: pitfall pit:focl-existential-axiom (Các tiên đề có lượng từ tồn tại)
Định lý cần các tiên đề phổ dụng. Từ $U = \{\exists x \, P(x)\}$ ta được $\exists x \, P(x)$ sau một bước. Nhưng dù ta chọn các hạng thức đóng nào, $P(t_1) \vee \dots \vee P(t_m)$ cũng không phải là một hệ quả của $U$: trong một cấu trúc có hai phần tử, $P$ có thể đúng với một phần tử mà không hạng thức đóng nào gọi tên. @sec:focl-skolem sẽ đặt tên cho một phần tử như vậy trước.
:::

## Tìm kiếm

Định lý cho một phương pháp tìm danh sách khi trong tay chưa có phép suy dẫn nào. Hãy liệt kê mọi hạng thức đóng, bắt đầu từ các hạng thức có độ sâu nhỏ. Với $k = 0, 1, 2, \dots$, lấy mọi trường hợp riêng của $A$, và của $\neg B$ với mỗi tiên đề $\forall \vec y \, B$, trong đó các hạng thức có độ sâu nhiều nhất là $k$. Sau đó dùng @lem:focl-quantifier-free để kiểm tra xem chúng có cùng nhau hằng đúng hay không. Nếu $\exists \vec x \, A$ suy ra được từ hữu hạn câu phổ dụng thì phép tìm kiếm kết thúc với một danh sách. Chương trình có trong @sec:focl-computing.

Nếu $\exists \vec x \, A$ không suy ra được, phép tìm kiếm chạy mãi mãi, trừ khi chỉ có hữu hạn hạng thức đóng. Vì vậy với một ngôn ngữ có hữu hạn hằng và không có ký hiệu hàm nào khác, phép tìm kiếm là một phương pháp quyết định. Nói chung thì không phải vậy, và @prop:focl-no-bound sẽ chỉ ra rằng không chương trình nào nói trước được độ sâu của các hạng thức phải lớn đến đâu.

::: check chk:focl-herbrand

1. Cho $c$ và $d$ là các hằng. Tìm một tuyển Herbrand cho $\exists x \, (P(x) \to P(c) \wedge P(d))$. Nó cần bao nhiêu thành phần?
2. Vì sao chứng minh của @thm:focl-herbrand cần phép suy dẫn không có cắt?
3. Chứng minh dùng việc có một hạng thức đóng ở chỗ nào?
4. Cho $U = \{\forall y \, R(y, f(y))\}$. Định lý cho những hạng thức nào đối với $\exists x \, R(c, x)$? Trường hợp riêng nào của tiên đề được dùng?
:::
