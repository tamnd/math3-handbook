---
title: "Khử được các phép cắt"
source: content/F13-proof-theory/02-cuts-and-herbrand/03-focl-elimination.md
source_hash: "bfe513f6"
translator: agent
reviewed_by: ""
---

Một phép cắt là một bổ đề trong một chứng minh. Một tiền đề chứng minh $C$, tiền đề kia dùng $C$, và kết luận không cho thấy $C$. Vì vậy các hạng thức mà chứng minh dùng có thể ẩn sau bổ đề. Trong mục này ta khử các phép cắt, bắt đầu từ những phép cắt có hạng lớn nhất, và tính xem việc này tốn bao nhiêu.

## Khử một phép cắt bằng tay

::: example ex:focl-one-cut (Một bổ đề được dùng hai lần)
Từ $\forall x \, (P(x) \wedge Q(x))$ ta chứng minh $P(c) \wedge P(d)$ nhờ bổ đề $C = \forall x \, P(x)$. Ở dạng một phía, ta suy dẫn dãy suy diễn $H, G$, trong đó
$$ H = \exists x \, (\neg P(x) \vee \neg Q(x)), \qquad G = P(c) \wedge P(d). $$
Tiền đề bên trái của phép cắt chứng minh bổ đề, và tiền đề bên phải dùng bổ đề đó:

| Dòng | Dãy suy diễn | Quy tắc | Chiều cao |
| --- | --- | --- | --- |
| 1 | $P(y), \ \neg P(y) \vee \neg Q(y)$ | hoặc, từ tiên đề $P(y), \neg P(y)$ | 1 |
| 2 | $H, \ P(y)$ | tồn tại, với hạng thức $y$ | 2 |
| 3 | $H, \ \forall x \, P(x)$ | với mọi, với biến riêng $y$ | 3 |
| 4 | $P(c), \ \exists x \, \neg P(x)$ | tồn tại, từ tiên đề $P(c), \neg P(c)$ | 1 |
| 5 | $P(d), \ \exists x \, \neg P(x)$ | tồn tại, từ tiên đề $P(d), \neg P(d)$ | 1 |
| 6 | $G, \ \exists x \, \neg P(x)$ | và, từ các dòng 4 và 5 | 2 |
| 7 | $H, \ G$ | cắt trên $\forall x \, P(x)$, từ các dòng 3 và 6 | 4 |

Dòng 3 và dòng 6 nhận thêm công thức còn thiếu, $G$ hoặc $H$, nhờ phép làm yếu. Công thức cắt có hạng 1.

Để khử phép cắt này, ta đi lên ở phía bên phải. Các bước ở đó lập $\exists x \, \neg P(x)$ từ $\neg P(c)$ và từ $\neg P(d)$. Vậy bổ đề chỉ được dùng cho $c$ và cho $d$. Theo phép nghịch đảo, dòng 3 cho $H, P(c)$ và $H, P(d)$ với chiều cao 2, trong đó $c$ hoặc $d$ thay cho $y$. Bây giờ một phép cắt trên $P(c)$ với tiên đề $P(c), \neg P(c)$ và một phép cắt trên $P(d)$ với $P(d), \neg P(d)$ thế chỗ của hai bước cho $\exists$. Tiếp theo là bước cho $\wedge$. Phép suy dẫn này, ở dưới trong @fig:focl-reduction, vẫn có chiều cao 4, nhưng các công thức cắt của nó là các literal.

Hai phép cắt trên các literal không làm gì cả: mỗi kết luận, chẳng hạn $H, P(c)$, đã là tiền đề thứ nhất. Khi bỏ hai phép cắt này, chiều cao là 3. Kết quả suy dẫn $H, P(c)$ và $H, P(d)$, mỗi dãy với một bước riêng cho $\exists$, rồi nối hai dãy bằng quy tắc cho $\wedge$. Các hạng thức $c$ và $d$ trước đây bị bổ đề che giấu, và bây giờ chúng là các hạng thức của các bước cho $\exists$.
:::

::: figure fig:focl-reduction {fig=f13-focl-reduction width=1.0}
Phép suy dẫn của @ex:focl-one-cut trước và sau bước đầu tiên. Trước bước này, có một phép cắt trên $\forall x \, P(x)$ ở cuối. Sau bước này, có hai phép cắt, trên $P(c)$ và $P(d)$, và chúng đứng ở trên bước cho $\wedge$. Các dấu chấm thay cho các phép suy dẫn với chiều cao 2 mà phép nghịch đảo cho ta.
:::

## Bổ đề rút gọn

Trong trường hợp tổng quát, ta cũng đi lên ở phía mà công thức cắt là một phép tuyển hoặc bắt đầu bằng $\exists$. Ở phía này, phép suy dẫn cho biết nó dùng thành phần nào hoặc trường hợp riêng nào. Phía kia đáp ứng được mỗi lần dùng như vậy bằng phép nghịch đảo.

::: lemma lem:focl-reduction (Rút gọn) {lean="none: dự kiến có trong math3-lean cho một phép tính viết dưới dạng kiểu quy nạp"}
Cho $C$ là một công thức với $\operatorname{rk}(C) = \rho$. Nếu $\vdash^{a}_{\rho} \Gamma, C$ và $\vdash^{b}_{\rho} \Gamma, \neg C$ thì $\vdash^{a+b}_{\rho} \Gamma$.
:::

::: proof
*Trường hợp $\rho = 0$.* Khi đó $C$ là một literal, và không phép suy dẫn nào trong hai phép suy dẫn có phép cắt. Ta dùng quy nạp theo $a + b$, đồng thời cho mọi $\Gamma$. Nếu cả hai dãy suy diễn là tiên đề thì các literal của $\Gamma$ cùng với $C$ hằng đúng logic, và các literal của $\Gamma$ cùng với $\neg C$ cũng vậy. Theo hệ quả (b) của @lem:focl-axioms, $\Gamma$ là một tiên đề. Nếu không phải cả hai là tiên đề thì một trong hai dãy được suy ra bằng một quy tắc. Giả sử đó là $\Gamma, C$; trường hợp kia giống như vậy. Công thức chính của quy tắc không phải là một literal, nên nó không phải là $C$ và nó thuộc $\Gamma$. Mỗi tiền đề là tập con của $\Gamma, M, C$, trong đó $M$ là công thức phụ của tiền đề ấy. Theo phép làm yếu,
$$ \vdash^{a-1}_{0} \Gamma, M, C \quad \text{và} \quad \vdash^{b}_{0} \Gamma, M, \neg C. $$
Giả thiết quy nạp cho $\vdash^{a+b-1}_{0} \Gamma, M$. Ta làm như vậy với mỗi tiền đề, và khi đó cùng quy tắc ấy suy ra $\Gamma$ với chiều cao nhiều nhất là $a + b$. Nếu đó là quy tắc cho $\forall$ thì biến riêng của nó không tự do trong $\Gamma, C$, nên điều kiện cũng đúng với $\Gamma$.

*Trường hợp $\rho > 0$.* Khẳng định không thay đổi nếu ta đổi chỗ $C$ với $\neg C$ và $a$ với $b$. Vì vậy ta có thể giả sử $C$ là một phép hội hoặc bắt đầu bằng $\forall$. Khi đó $\neg C$ là một phép tuyển hoặc bắt đầu bằng $\exists$. Ta dùng quy nạp theo $b$, đồng thời cho mọi $\Gamma$, và xét quy tắc cuối trong phép suy dẫn của $\Gamma, \neg C$.

1. Nếu $\Gamma, \neg C$ là một tiên đề thì các literal của nó thuộc $\Gamma$. Vậy $\Gamma$ là một tiên đề.
2. Xét trường hợp quy tắc là một phép cắt, hoặc là một quy tắc có công thức chính khác $\neg C$. Mỗi tiền đề là tập con của $\Gamma, M, \neg C$, trong đó $M$ là công thức phụ của tiền đề ấy, hoặc $M$ là một trong hai công thức cắt. Ta có $\vdash^{b-1}_{\rho} \Gamma, M, \neg C$ và, theo phép làm yếu, $\vdash^{a}_{\rho} \Gamma, M, C$. Giả thiết quy nạp cho $\vdash^{a+b-1}_{\rho} \Gamma, M$. Cùng quy tắc ấy suy ra $\Gamma$ với chiều cao nhiều nhất là $a + b$. Một phép cắt giữ nguyên công thức cắt của nó, và hạng của công thức này nhỏ hơn $\rho$.
3. Xét trường hợp $\neg C$ là công thức chính. Công thức phụ của nó có dạng $\neg B$. Ở đây $B$ là một trong hai thành phần của $C$ nếu $C$ là một phép hội, và $B = A[t/x]$ với một hạng thức $t$ nào đó nếu $C = \forall x \, A$. Trong mỗi trường hợp, ta có $\operatorname{rk}(B) < \rho$. Tiền đề là tập con của $\Gamma, \neg B, \neg C$. Như trong trường hợp 2, giả thiết quy nạp với ngữ cảnh $\Gamma, \neg B$ dẫn tới
$$ \vdash^{a+b-1}_{\rho} \Gamma, \neg B. $$
Phép nghịch đảo (@lem:focl-inversion, phần 3 hoặc 4) của phép suy dẫn kia cho $\vdash^{a}_{\rho} \Gamma, B$. Một phép cắt trên $B$ suy ra $\Gamma$. Chiều cao của nó nhiều nhất là $\max(a, a + b - 1) + 1 = a + b$, vì $b \geq 1$.
:::

Trong bước 3, phép cắt cũ đi lên tiền đề, và một phép cắt mới trên công thức nhỏ hơn $B$ đứng ở dưới nó. Phép cắt cũ biến mất khi nó lên tới các tiên đề. Ở đây ta thấy ích lợi của quy tắc cho $\vee$ với một thành phần. Với một tiền đề chung $\Gamma, A, B$, bước 3 sẽ cần hai phép cắt, mỗi phép cắt cho một thành phần, và cận sẽ lớn hơn $a + b$.

## Mọi phép cắt

::: theorem thm:focl-cut-elimination (Khử cắt) {lean="none: Mathlib chưa có khử cắt cho logic bậc nhất"}
Cho $d$ và $\rho$ là các số tự nhiên.

1. Nếu $\vdash^{d}_{\rho+1} \Gamma$ thì $\vdash^{2^d}_{\rho} \Gamma$.
2. Nếu $\vdash^{d}_{\rho} \Gamma$ thì $\vdash^{2_\rho(d)}_{0} \Gamma$, trong đó $2_0(d) = d$ và $2_{k+1}(d) = 2^{2_k(d)}$.
:::

::: proof
*Phần 1.* Ta dùng quy nạp theo $d$. Nếu $\Gamma$ là một tiên đề thì không cần làm gì. Trong trường hợp còn lại, ta có $d \geq 1$, và các tiền đề của quy tắc cuối có các phép suy dẫn với chiều cao nhiều nhất là $d - 1$. Theo giả thiết quy nạp, chúng có các phép suy dẫn với chiều cao nhiều nhất là $2^{d-1}$ và với các công thức cắt có hạng nhỏ hơn $\rho$.

Nếu quy tắc cuối không phải là một phép cắt trên một công thức có hạng $\rho$ thì ta dùng lại quy tắc ấy. Chiều cao nhiều nhất là $2^{d-1} + 1 \leq 2^{d}$.

Nếu quy tắc cuối là một phép cắt trên $C$ với $\operatorname{rk}(C) = \rho$ thì @lem:focl-reduction cho $\Gamma$ với chiều cao nhiều nhất là $2^{d-1} + 2^{d-1} = 2^d$ và với các công thức cắt có hạng nhỏ hơn $\rho$.

*Phần 2.* Ta dùng quy nạp theo $\rho$. Với $\rho = 0$ thì không có gì để chứng minh. Nếu $\vdash^{d}_{\rho+1} \Gamma$ thì $\vdash^{2^d}_{\rho} \Gamma$ theo phần 1, và giả thiết quy nạp cho chiều cao nhiều nhất là $2_\rho(2^d) = 2_{\rho+1}(d)$ khi không có cắt.
:::

Ta viết $2_k$ thay cho $2_k(1)$. Các giá trị đầu tiên là
$$ 2_0 = 1, \quad 2_1 = 2, \quad 2_2 = 4, \quad 2_3 = 16, \quad 2_4 = 65536, $$
và $2_5 = 2^{65536}$ có 19729 chữ số thập phân. Vậy $2_\rho(d)$ là một tháp gồm $\rho$ số $2$ với $d$ ở trên đỉnh. Chỉ hạng lớn nhất quyết định độ cao của tháp, còn số phép cắt thì không. @fig:focl-growth cho thấy một ví dụ.

::: figure fig:focl-growth {fig=f13-focl-growth width=1.0}
Cận của @thm:focl-cut-elimination cho một phép suy dẫn với chiều cao 4 và hạng cắt 3. Mỗi bước khử các phép cắt có hạng lớn nhất và đưa cận cũ lên số mũ. Thang chia của hình đếm số lần phải lấy lôgarit, vì không thang thông thường nào đủ chỗ cho cả bốn số.
:::

::: pitfall pit:focl-height-size (Chiều cao không phải là kích thước)
Định lý chặn chiều cao. Mỗi bước có nhiều nhất hai tiền đề, nên một phép suy dẫn với chiều cao $h$ có nhiều nhất $2^{h+1} - 1$ dãy suy diễn. Số dãy suy diễn có thể nhỏ hơn nhiều, và nó còn có thể giảm đi trong khi các phép cắt được khử. @sec:focl-lower-bound có một bảng với một ví dụ.
:::

Cùng với @cor:focl-complete, định lý nói rằng mỗi dãy suy diễn hằng đúng logic có một phép suy dẫn không có cắt.

## Một phép suy dẫn không có cắt trông như thế nào

Các *công thức con* của một công thức, theo nghĩa của Gentzen, là chính công thức đó và các công thức con của các thành phần của nó. Các thành phần của $A \wedge B$ và $A \vee B$ là $A$ và $B$. Các thành phần của $\forall x \, A$ và $\exists x \, A$ là mọi trường hợp riêng $A[t/x]$, nên có thể có vô hạn thành phần.

::: corollary cor:focl-subformula (Tính chất công thức con) {lean="none: Mathlib chưa có phép tính này"}
Trong một phép suy dẫn không có cắt của $\Gamma$, mỗi công thức là một công thức con của một công thức thuộc $\Gamma$. Nói riêng:

1. một ký hiệu quan hệ, hoặc dấu $=$, không xuất hiện trong $\Gamma$ thì không xuất hiện trong phép suy dẫn;
2. nếu $\Gamma$ không có lượng từ thì phép suy dẫn cũng không có lượng từ;
3. dãy suy diễn rỗng không suy dẫn được.
:::

::: proof
Trong các quy tắc từ 2 đến 5, mỗi công thức phụ là một công thức con của công thức chính, và các công thức khác của một tiền đề thuộc kết luận. Vậy mỗi công thức của một tiền đề là một công thức con của một công thức thuộc kết luận. Một phép quy nạp từ gốc đi lên cho khẳng định thứ nhất, vì một công thức con của một công thức con là một công thức con. Từ đó suy ra ngay điểm 1 và 2. Với điểm 3, theo @thm:focl-cut-elimination, một phép suy dẫn của dãy suy diễn rỗng sẽ trở thành một phép suy dẫn không có cắt. Nhưng tập rỗng không phải là một tiên đề, và mỗi quy tắc khác quy tắc cắt đều có một công thức chính trong kết luận.
:::

Các ký hiệu hàm không có trong danh sách của điểm 1. Một bước cho $\exists$ có thể dùng một hạng thức với một ký hiệu mà dãy suy diễn cuối không có, chẳng hạn trong $\exists x \, (P(x) \vee \neg P(x))$ với hạng thức $g(c)$. Điều này không gây hại: ta có thể thay mỗi hạng thức lớn nhất bắt đầu bằng một ký hiệu mới bằng cùng một biến, và phép suy dẫn vẫn đúng. (Trước hết hãy đổi tên các biến riêng để không biến nào trong số đó là biến này.)

::: remark rem:focl-primitive-recursive (Các phương tiện hữu hạn)
Điểm 3 là một chứng minh rằng logic bậc nhất phi mâu thuẫn, và nó chỉ nói về các cây hữu hạn. Ta không dùng mô hình nào. Ngay cả các tiên đề cũng được tìm ra bằng một phép tính, và hệ quả (b) của @lem:focl-axioms chỉ cần các cấu trúc hữu hạn trong chứng minh của bổ đề. Toàn bộ chứng minh là một chương trình: nó biến đổi các phép suy dẫn bằng các hàm đệ quy nguyên thủy, và @sec:focl-computing viết ra chương trình đó. Cận $2_\rho(d)$ là một hàm đệ quy nguyên thủy của $\rho$ và $d$. Vì vậy định lý chứng minh được trong số học đệ quy nguyên thủy, lý thuyết về các phương tiện hữu hạn của Chương 1. Số các hàm mũ tăng theo $\rho$, và Chương 8 sẽ trở lại điều này.
:::

::: check chk:focl-elimination

1. Một phép suy dẫn có chiều cao 3, và các công thức cắt của nó có hạng 0 và 2. @thm:focl-cut-elimination cho cận nào đối với chiều cao khi không có cắt?
2. Trong trường hợp 2 của chứng minh của @lem:focl-reduction, quy tắc cuối có thể là một phép cắt. Vì sao không cần khử phép cắt này?
3. Vì sao chứng minh của @lem:focl-reduction đi lên ở phía của phép tuyển hoặc của $\exists$, mà không đi lên ở phía kia?
4. Một phép suy dẫn của $P(c) \vee \neg P(c)$ chứa công thức $\forall x \, Q(x)$. Bạn nói được gì về phép suy dẫn này?
:::
