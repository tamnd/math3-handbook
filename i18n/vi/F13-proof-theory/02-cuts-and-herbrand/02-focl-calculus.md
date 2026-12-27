---
title: "Các dãy suy diễn một phía"
source: content/F13-proof-theory/02-cuts-and-herbrand/02-focl-calculus.md
source_hash: "8977c0e8"
translator: agent
reviewed_by: ""
---

Dãy suy diễn của Gentzen có hai vế, và phép tính của ông có một quy tắc ở bên trái và một quy tắc ở bên phải cho mỗi ký hiệu. Trong logic cổ điển, công việc này gấp đôi mức ta cần. Một dãy suy diễn $A_1, \dots, A_n \Rightarrow B_1, \dots, B_m$ nói cùng một điều như phép tuyển của $\neg A_1, \dots, \neg A_n, B_1, \dots, B_m$. Vì vậy ta có thể đặt mọi công thức ở một phía. Khi đó chỉ cần một quy tắc cho mỗi ký hiệu, nếu phủ định không phải là một ký hiệu mà là một phép toán.

## Phủ định là một phép toán

Như trong F2, một công thức được lập trên một ngôn ngữ bậc nhất, và dấu bằng là một ký hiệu logic. Các biến bị một lượng từ ràng buộc không có tên riêng: trong chương này, hai công thức chỉ khác nhau ở tên của các biến ràng buộc là cùng một công thức. Vì vậy $A[t/x]$ luôn có nghĩa. Nếu một biến của $t$ sắp bị ràng buộc, trước hết ta đổi tên biến ràng buộc trong $A$.

::: definition def:focl-negation-normal-form (Dạng chuẩn phủ định) {lean="none: Mathlib chưa có dạng chuẩn phủ định cho các công thức bậc nhất"}
Một *literal* là $\top$, $\bot$, một nguyên tử $P(\vec t\,)$ hoặc $t = u$, hoặc một trong hai công thức $\neg P(\vec t\,)$ và $t \neq u$. Các công thức ở **dạng chuẩn phủ định** được dựng từ các literal bằng $\wedge$, $\vee$, $\forall$ và $\exists$. *Phủ định* $\neg A$ của một công thức như vậy được định nghĩa bởi
$$ \begin{aligned} & \neg \top = \bot, \quad \neg \bot = \top, \quad \neg\neg P(\vec t\,) = P(\vec t\,), \quad \neg (t \neq u) = (t = u), \\ & \neg (A \wedge B) = \neg A \vee \neg B, \quad \neg (A \vee B) = \neg A \wedge \neg B, \quad \neg \forall x \, A = \exists x \, \neg A, \quad \neg \exists x \, A = \forall x \, \neg A. \end{aligned} $$
*Hạng* $\operatorname{rk}(A)$ là $0$ với một literal, là $\max(\operatorname{rk}(A), \operatorname{rk}(B)) + 1$ với $A \wedge B$ và $A \vee B$, và là $\operatorname{rk}(A) + 1$ với $\forall x \, A$ và $\exists x \, A$.
:::

Một [[negation-normal-form|công thức ở dạng chuẩn phủ định]] chỉ có dấu phủ định đứng ngay trước các nguyên tử. Chẳng hạn, $\neg \forall x \, (P(x) \wedge \neg Q(x))$ là công thức $\exists x \, (\neg P(x) \vee Q(x))$ có hạng 2. Bằng quy nạp theo $A$, ta được hai sự kiện: $\neg\neg A$ là cùng một công thức với $A$, và $\neg A$ có hạng bằng hạng của $A$. Mỗi lập luận về các phép cắt sẽ dùng cả hai sự kiện này. Ta viết $A \to B$ thay cho $\neg A \vee B$.

Một công thức $\varphi$ của F2, trong đó $\neg \varphi$ thay cho $\varphi \to \bot$, có một bản dịch $\varphi^*$ sang dạng chuẩn phủ định. Các nguyên tử và $\bot$ giữ nguyên, $(\varphi \to \bot)^*$ là $\neg \varphi^*$, còn $(\varphi \to \psi)^*$ là $\neg \varphi^* \vee \psi^*$ với $\psi \neq \bot$, và phép dịch đi vào bên trong $\wedge$, $\vee$, $\forall$ và $\exists$. Theo chiều ngược lại, ta đọc $\neg P(\vec t\,)$ là $P(\vec t\,) \to \bot$ và đọc $\top$ là $\bot \to \bot$. Với cách đọc này, $\varphi$ và $\varphi^*$ suy ra được từ nhau bằng suy diễn tự nhiên, và $\neg A$ và $A \to \bot$ cũng vậy. Các chứng minh là quy nạp theo công thức. Chúng dùng các luật De Morgan, luật phủ định kép, và @prop:fnd-quantifier-negation cho các lượng từ.

## Sáu quy tắc

::: definition def:focl-calculus (Phép tính dãy suy diễn một phía) {lean="none: dự kiến có trong math3-lean cho một phép tính viết dưới dạng kiểu quy nạp"}
Một *dãy suy diễn* là một tập hữu hạn $\Gamma$ gồm các công thức ở dạng chuẩn phủ định. Ta viết $\Gamma, A$ thay cho $\Gamma \cup \{A\}$; công thức $A$ có thể đã thuộc $\Gamma$. **Phép tính dãy suy diễn một phía** có các quy tắc sau.

1. *Tiên đề.* Tập $\Gamma$ là một tiên đề nếu các literal của $\Gamma$ cùng nhau hằng đúng: trong mỗi cấu trúc và dưới mỗi phép gán, có một literal trong số đó đúng.
2. *Và.* Từ $\Gamma, A$ và $\Gamma, B$ suy ra $\Gamma, A \wedge B$.
3. *Hoặc.* Từ $\Gamma, A$ suy ra $\Gamma, A \vee B$, và từ $\Gamma, B$ suy ra $\Gamma, A \vee B$.
4. *Với mọi.* Từ $\Gamma, A[y/x]$ suy ra $\Gamma, \forall x \, A$, nếu biến $y$ không tự do trong $\Gamma, \forall x \, A$.
5. *Tồn tại.* Từ $\Gamma, A[t/x]$ suy ra $\Gamma, \exists x \, A$, với mỗi hạng thức $t$.
6. *Cắt.* Từ $\Gamma, C$ và $\Gamma, \neg C$ suy ra $\Gamma$.

Một *phép suy dẫn* là một cây hữu hạn gồm các dãy suy diễn, trong đó mỗi bước là một trường hợp riêng của một quy tắc. Trong các quy tắc từ 2 đến 5, công thức mới của kết luận là *công thức chính*, và các công thức mà nó thay thế là các *công thức phụ*. Biến $y$ trong quy tắc 4 là *biến riêng*, và $C$ trong quy tắc 6 là *công thức cắt*.
:::

@fig:focl-rules cho thấy các quy tắc dưới dạng các cây nhỏ.

::: figure fig:focl-rules {fig=f13-focl-rules width=1.0}
Sáu quy tắc của phép tính. Các tiền đề đứng ở trên vạch ngang và kết luận đứng ở dưới. Tiên đề không có tiền đề nào, và quy tắc cho $\vee$ có hai dạng, mỗi dạng cho một thành phần.
:::

Một dãy suy diễn thay cho phép tuyển của các công thức trong nó, nên một dấu phẩy có nghĩa là “hoặc”. [[one-sided-sequent-calculus|Phép tính dãy suy diễn một phía]] không có quy tắc nào thêm một công thức và không có quy tắc nào gộp hai bản sao. Quy tắc thứ nhất sẽ là một bổ đề. Quy tắc thứ hai đã có sẵn trong định nghĩa, vì các dãy suy diễn là các tập. Với quy tắc cho $\exists$ khi $\Gamma$ chứa $\exists x \, A$, điều này cho bước
$$ \dfrac{\Gamma, \exists x \, A, A[t/x]}{\Gamma, \exists x \, A} $$
giữ lại công thức chính để sau này dùng với một hạng thức khác. Ta nói rằng công thức chính *được giữ lại*. Mọi quy tắc có công thức chính đều có thể giữ lại công thức đó.

::: example ex:focl-two-terms (Cùng một công thức được dùng hai lần)
Cho $D$ là câu $\exists x \, (P(x) \to P(f(x)))$, tức là $\exists x \, (\neg P(x) \vee P(f(x)))$. Sau đây là một phép suy dẫn của $D$, viết từ kết luận đi lên. Mỗi dòng là tiền đề của dòng ngay trước nó.

| Dòng | Dãy suy diễn | Quy tắc suy ra dòng này |
| --- | --- | --- |
| 1 | $D$ | tồn tại, với hạng thức $c$ |
| 2 | $D, \ \neg P(c) \vee P(f(c))$ | hoặc, thành phần thứ hai |
| 3 | $D, \ P(f(c))$ | tồn tại, với hạng thức $f(c)$ |
| 4 | $D, \ P(f(c)), \ \neg P(f(c)) \vee P(f(f(c)))$ | hoặc, phần thứ nhất |
| 5 | $D, \ P(f(c)), \ \neg P(f(c))$ | tiên đề |

Dòng 2 giữ lại $D$, và dòng 3 dùng lại nó. Trong dòng 5, các literal là $P(f(c))$ và $\neg P(f(c))$. Hai literal này cùng nhau hằng đúng, và $D$ không có vai trò gì trong tiên đề.
:::

## Kiểm tra được các tiên đề

Định nghĩa của tiên đề nói về mọi cấu trúc. Với các literal, đây là một câu hỏi về hữu hạn hạng thức.

::: lemma lem:focl-axioms (Các tập literal hằng đúng logic) {lean="none: Mathlib chưa có các tiên đề của phép tính ở dạng này"}
Cho $\Lambda$ là một tập hữu hạn các literal, và gọi $S$ là tập gồm mọi hạng thức trong $\Lambda$ và mọi hạng thức con của chúng. Gọi $\sim$ là quan hệ tương đương nhỏ nhất trên $S$ sao cho $t \sim u$ mỗi khi $t \neq u$ thuộc $\Lambda$, và $f(\vec t\,) \sim f(\vec u)$ mỗi khi cả hai hạng thức thuộc $S$ và $t_i \sim u_i$ với mỗi $i$. Khi đó $\Lambda$ hằng đúng logic khi và chỉ khi một trong các điều sau xảy ra:

1. literal $\top$ thuộc $\Lambda$;
2. tập $\Lambda$ chứa một đẳng thức $t = u$ với $t \sim u$;
3. tập $\Lambda$ chứa các literal $P(\vec t\,)$ và $\neg P(\vec u)$ sao cho $t_i \sim u_i$ với mỗi $i$.
:::

::: proof
Giả sử trong một cấu trúc nào đó và dưới một phép gán nào đó, mọi phần tử của $\Lambda$ đều sai. Khi đó $t$ và $u$ có cùng giá trị mỗi khi $t \neq u$ thuộc $\Lambda$. Quan hệ “có cùng giá trị” trên $S$ là một quan hệ tương đương, và các ký hiệu hàm bảo toàn quan hệ này. Vì vậy quan hệ “có cùng giá trị” chứa $\sim$. Do đó không điều kiện nào trong ba điều kiện xảy ra: một đẳng thức như trong 2 sẽ đúng, và trong hai literal như trong 3 sẽ có một literal đúng.

Bây giờ giả sử không điều kiện nào trong ba điều kiện xảy ra. Ta dựng một cấu trúc trong đó mọi phần tử của $\Lambda$ đều sai. Miền của nó gồm các lớp $[t]$ của $\sim$ và thêm một điểm $*$. Một ký hiệu hàm $f$ đưa $([t_1], \dots, [t_n])$ tới $[f(t_1, \dots, t_n)]$ nếu có thể làm như vậy với $f(t_1, \dots, t_n)$ thuộc $S$. Theo định nghĩa của $\sim$, kết quả không phụ thuộc vào cách chọn các $t_i$. Mọi giá trị khác của $f$ là $*$. Một hằng hoặc một biến thuộc $S$ có giá trị là lớp của nó, còn các hằng và các biến khác có giá trị $*$. Khi đó mỗi hạng thức $t$ thuộc $S$ có giá trị $[t]$. Cho $P$ đúng với các bộ $([u_1], \dots, [u_n])$ mà $\neg P(\vec u)$ thuộc $\Lambda$, và không đúng với bộ nào khác. Bây giờ ta kiểm tra các phần tử của $\Lambda$. Literal $t \neq u$ sai vì $[t] = [u]$. Literal $t = u$ sai vì 2 không xảy ra. Literal $\neg P(\vec u)$ sai theo cách chọn $P$, và $P(\vec t\,)$ sai vì 3 không xảy ra. Ngoài ra $\top$ không thuộc $\Lambda$, còn $\bot$ thì sai.
:::

Vậy một chương trình kiểm tra được một tiên đề: nó tính $\sim$ bằng phương pháp bao đóng tương đẳng (@alg:henk-congruence-closure). Ta ghi lại bốn hệ quả.

- (a) Nếu một tập literal hằng đúng logic thì mỗi tập lớn hơn cũng hằng đúng logic, và mỗi tập có được bằng cách thế các hạng thức cho các biến tự do cũng vậy.
- (b) Nếu $\Lambda, L$ và $\Lambda, \neg L$ hằng đúng logic với một literal $L$ thì $\Lambda$ hằng đúng logic.
- (c) Nếu cả $=$ lẫn $\neq$ đều không xuất hiện trong $\Lambda$ thì $\Lambda$ chỉ hằng đúng logic khi nó chứa $\top$ hoặc một cặp $P(\vec t\,), \neg P(\vec t\,)$.
- (d) Nếu $\Lambda$ có một đẳng thức $t = t$, hoặc có các literal $t \neq u$, $\neg L[t/x]$, $L[u/x]$, thì $\Lambda$ hằng đúng logic.

Để có (b), hãy lấy một cấu trúc và một phép gán. Một trong hai literal $L$ và $\neg L$ sai, nên có một phần tử của $\Lambda$ đúng. Hệ quả (b) là một phép cắt trên một literal, đã được thực hiện sẵn bên trong các tiên đề. Đây là lý do ta chọn định nghĩa rộng. Nếu chỉ có các tiên đề $\Gamma, P, \neg P$ và $\Gamma, t = t$ thì các luật khác của đẳng thức cũng cần có tiên đề, và khi đó không thể khử các phép cắt với những tiên đề ấy. Ở đây mọi phép cắt sẽ mất đi.

## Chiều cao và hạng cắt

::: definition def:focl-height (Chiều cao và hạng cắt) {lean="none: dự kiến có trong math3-lean cho một phép tính viết dưới dạng kiểu quy nạp"}
*Chiều cao* của một phép suy dẫn là $0$ nếu nó là một tiên đề, và trong các trường hợp còn lại là chiều cao lớn nhất của các phép suy dẫn của các tiền đề cộng thêm $1$. Ta viết
$$ \vdash^{a}_{\rho} \Gamma $$
nếu $\Gamma$ có một phép suy dẫn với chiều cao nhiều nhất là $a$ trong đó mỗi công thức cắt có hạng nhỏ hơn $\rho$. Số $\rho$ nhỏ nhất như vậy đối với một phép suy dẫn cho trước là **hạng cắt** (cut rank) của nó.
:::

Vậy $\vdash^{a}_{0} \Gamma$ nói rằng có một phép suy dẫn không có cắt với chiều cao nhiều nhất là $a$. Nếu $a \le b$ và $\rho \le \sigma$ thì từ $\vdash^{a}_{\rho} \Gamma$ ta được $\vdash^{b}_{\sigma} \Gamma$. Phép suy dẫn trong @ex:focl-two-terms có chiều cao 4 và [[cut-rank|hạng cắt]] 0. Các số $a$ và $\rho$ là các cận, nhờ đó các bổ đề được phát biểu ngắn gọn. Trong F7 một tiên đề có chiều cao 1. Ở đây nó có chiều cao 0, và lý do là các cận ở dưới.

::: lemma lem:focl-inversion (Làm yếu, phép thế, nghịch đảo) {lean="none: Mathlib chưa có phép tính này"}
Cho $a$ và $\rho$ là các số tự nhiên.

1. (Làm yếu) Nếu $\vdash^{a}_{\rho} \Gamma$ và $\Gamma \subseteq \Delta$ thì $\vdash^{a}_{\rho} \Delta$.
2. (Phép thế) Nếu $\vdash^{a}_{\rho} \Gamma$ và $\sigma$ thay các biến tự do bằng các hạng thức thì $\vdash^{a}_{\rho} \Gamma\sigma$.
3. Nếu $\vdash^{a}_{\rho} \Gamma, A \wedge B$ thì $\vdash^{a}_{\rho} \Gamma, A$ và $\vdash^{a}_{\rho} \Gamma, B$.
4. Nếu $\vdash^{a}_{\rho} \Gamma, \forall x \, A$ thì $\vdash^{a}_{\rho} \Gamma, A[t/x]$ với mỗi hạng thức $t$.
5. Nếu $\vdash^{a}_{\rho} \Gamma, A \vee B$ thì $\vdash^{a}_{\rho} \Gamma, A, B$.
:::

Các phần từ 3 đến 5 là *phép nghịch đảo*: chúng đi ngược một quy tắc, từ kết luận tới một tiền đề. Với $\vee$, việc này cần cả hai thành phần, còn với $\exists$ thì không có khẳng định nào như vậy, vì dãy suy diễn không cho ta biết hạng thức. @fig:focl-inversion cho thấy phần 3.

::: figure fig:focl-inversion {fig=f13-focl-inversion width=1.0}
Phép nghịch đảo cho $\wedge$. Bên trái là một phép suy dẫn của $A \wedge B, \neg A \vee \neg B$ với chiều cao 2, trong đó $A$ và $B$ là các literal. Ở giữa và bên phải là hai phép suy dẫn nhận được từ nó, mỗi phép suy dẫn cho một thành phần. Bước cho $\wedge$ đã mất đi, và không phép suy dẫn nào cao hơn phép suy dẫn ban đầu.
:::

::: proof
*Phần 1 và 2.* Ta chứng minh cả hai cùng một lúc: nếu $\vdash^{a}_{\rho} \Gamma$ và $\Gamma\sigma \subseteq \Delta$ thì $\vdash^{a}_{\rho} \Delta$. Ta dùng quy nạp theo $a$ và xét quy tắc cuối. Nếu $\Gamma$ là một tiên đề thì $\Delta$ là một tiên đề theo hệ quả (a).

Xét trường hợp quy tắc cuối là quy tắc cho $\forall$, với công thức chính $\forall x \, A$ thuộc $\Gamma$ và một tiền đề $\Gamma', A[y/x]$, trong đó $\Gamma' \subseteq \Gamma$. Chọn một biến $z$ không tự do trong $\Delta$. Gọi $\tau$ là phép thế đưa $y$ tới $z$ và trùng với $\sigma$ trên mọi biến khác. Vì $y$ không tự do trong $\Gamma$, ta có $\Gamma\tau = \Gamma\sigma \subseteq \Delta$, và $A[y/x]\tau$ là $(A\sigma)[z/x]$. Vậy $\tau$ đưa tiền đề vào trong $\Delta, (A\sigma)[z/x]$. Theo giả thiết quy nạp, dãy suy diễn này có một phép suy dẫn với chiều cao nhiều nhất là $a - 1$. Công thức $\forall x \, A\sigma$ thuộc $\Delta$, và $z$ không tự do trong $\Delta$, nên quy tắc cho $\forall$ dẫn tới $\Delta$.

Với các quy tắc khác, $\sigma$ đưa mỗi tiền đề $\Gamma', M$ với công thức phụ $M$ vào trong $\Delta, M\sigma$. Giả thiết quy nạp cho phép suy dẫn của các dãy suy diễn này, và cùng quy tắc đó suy ra $\Delta$. Một phép thế không thay đổi hạng nào, nên các công thức cắt giữ nguyên hạng.

*Phần 3.* Ta dùng quy nạp theo $a$. Ta có thể giả sử $A \wedge B$ không thuộc $\Gamma$; nếu nó thuộc $\Gamma$ thì $\Gamma, A$ chứa dãy suy diễn đã cho, và chỉ cần dùng phần 1. Nếu dãy suy diễn đã cho là một tiên đề thì các literal của nó thuộc $\Gamma$, và do đó $\Gamma, A$ là một tiên đề.

Nếu $A \wedge B$ là công thức chính của quy tắc cuối thì tiền đề có $A$ là tập con của $\Gamma, A \wedge B, A$, trong đó có thể quy tắc đã giữ lại công thức chính. Theo phần 1, ta có $\vdash^{a-1}_{\rho} \Gamma, A, A \wedge B$, và giả thiết quy nạp với ngữ cảnh $\Gamma, A$ dẫn tới $\vdash^{a-1}_{\rho} \Gamma, A$.

Trong trường hợp cuối cùng, một quy tắc khác suy ra $\Gamma, A \wedge B$. Mỗi tiền đề là tập con của $\Gamma, A \wedge B, M$, trong đó $M$ là công thức phụ của tiền đề ấy. Theo phần 1 và giả thiết quy nạp cho ngữ cảnh $\Gamma, M$, ta có $\vdash^{a-1}_{\rho} \Gamma, A, M$. Khi đó cùng quy tắc ấy suy ra $\Gamma, A$. Nếu đó là quy tắc cho $\forall$, trước hết ta dùng phần 2 để đổi biến riêng của nó thành một biến không tự do trong $\Gamma, A$. Chứng minh cho $B$ giống như vậy.

*Phần 4 và 5.* Phép quy nạp vẫn như trên, và chỉ trường hợp của công thức chính thay đổi. Với $\forall x \, A$, tiền đề là tập con của $\Gamma, \forall x \, A, A[y/x]$. Biến $y$ không tự do trong $\Gamma, \forall x \, A$. Ta thế $t$ cho $y$ và được $\vdash^{a-1}_{\rho} \Gamma, \forall x \, A, A[t/x]$, và giả thiết quy nạp bỏ $\forall x \, A$ đi. Với $A \vee B$, tiền đề có một trong hai công thức $A$ và $B$. Ta thêm công thức kia theo phần 1 và dùng giả thiết quy nạp cho ngữ cảnh $\Gamma, A, B$.
:::

::: lemma lem:focl-identity (Mỗi công thức hoặc phủ định của nó) {lean="none: Mathlib chưa có phép tính này"}
Với mỗi công thức $A$ và mỗi dãy suy diễn $\Gamma$, ta có $\vdash^{2 \operatorname{rk}(A)}_{0} \Gamma, A, \neg A$.
:::

::: proof
Theo phần 1 của @lem:focl-inversion, ta có thể bỏ $\Gamma$ đi. Ta dùng quy nạp theo $r = \operatorname{rk}(A)$. Với một literal, dãy suy diễn là một tiên đề. Vì $\neg\neg A = A$, khi $r > 0$ ta có thể giả sử $A$ là $A_0 \wedge A_1$ hoặc $\forall x \, B$.

Nếu $A$ là $A_0 \wedge A_1$ thì giả thiết quy nạp cho $A_i, \neg A_i$ với chiều cao nhiều nhất là $2(r-1)$, trong đó $i = 0, 1$. Quy tắc cho $\vee$ suy ra $A_i, \neg A_0 \vee \neg A_1$, và quy tắc cho $\wedge$ suy ra $A_0 \wedge A_1, \neg A_0 \vee \neg A_1$. Chiều cao nhiều nhất là $2(r-1) + 2 = 2r$.

Nếu $A$ là $\forall x \, B$, ta lấy một biến $y$ không tự do trong $A$. Giả thiết quy nạp cho $B[y/x], \neg B[y/x]$. Quy tắc cho $\exists$ với hạng thức $y$ suy ra $B[y/x], \exists x \, \neg B$. Quy tắc cho $\forall$ suy ra $\forall x \, B, \exists x \, \neg B$, vì $y$ không tự do trong kết luận.
:::

Bước cho $\exists$ phải đi trước: chỉ khi đó biến $y$ mới mất khỏi công thức thứ hai.

## Phép tính này và suy diễn tự nhiên

::: proposition prop:focl-equivalent (Mạnh như suy diễn tự nhiên) {lean="none: Mathlib không có phép tính nào trong hai phép tính này"}
Cho $\Gamma$ là một tập hữu hạn các công thức của F2 và cho $\varphi$ là một công thức. Khi đó $\Gamma \vdash \varphi$ trong suy diễn tự nhiên khi và chỉ khi dãy suy diễn gồm $\varphi^*$ và các công thức $\neg \psi^*$ với $\psi$ thuộc $\Gamma$ suy dẫn được trong phép tính một phía.
:::

::: proof
Ta viết $\neg\Gamma$ cho tập các công thức $\neg\psi^*$ với $\psi$ thuộc $\Gamma$, và ta bỏ các dấu sao.

*Từ suy diễn tự nhiên.* Ta dùng quy nạp theo phép suy dẫn, với $\Gamma$ là tập các giả thiết mở của nó. Cuối cùng, phép làm yếu thêm các công thức còn lại.

- Một giả thiết $\varphi$ cho $\neg\varphi, \varphi$, và @lem:focl-identity suy dẫn dãy suy diễn này.
- Các quy tắc đưa vào cho $\wedge$, $\vee$, $\forall$ và $\exists$ là các quy tắc của phép tính. Với ${\forall}\mathrm{I}$, biến không tự do trong giả thiết mở nào, nên nó không tự do trong $\neg\Gamma, \forall x \, \varphi$.
- Quy tắc ${\to}\mathrm{I}$ xuất phát từ $\neg\Gamma, \neg\varphi, \psi$. Một bước cho $\vee$ thay $\neg\varphi$ bằng $\neg\varphi \vee \psi$, và bước thứ hai thay $\psi$ bằng cùng công thức ấy. Quy tắc RAA xuất phát từ $\neg\Gamma, \varphi, \bot$. Một phép cắt trên $\bot$ với tiên đề $\neg\Gamma, \varphi, \top$ bỏ $\bot$ đi. Sau một phép làm yếu, ${\bot}\mathrm{E}$ đi theo cùng cách ấy từ $\neg\Gamma, \bot$ tới $\neg\Gamma, \varphi$. Quy tắc ${\to}\mathrm{I}$ cũng vậy khi $\psi$ là $\bot$, vì khi đó $(\varphi \to \psi)^*$ là $\neg\varphi$.
- Các quy tắc ${\wedge}\mathrm{E}$ và ${\forall}\mathrm{E}$ là phần 3 và 4 của @lem:focl-inversion.
- Với ${\to}\mathrm{E}$, phép nghịch đảo biến $\neg\Gamma, \neg\varphi \vee \psi$ thành $\neg\Gamma, \neg\varphi, \psi$. Một phép cắt trên $\varphi$ với $\neg\Gamma, \varphi$ cho $\neg\Gamma, \psi$. Khi $\psi = \bot$, ta dùng phép cắt ngay, và phép làm yếu thêm $\bot$.
- Với ${\vee}\mathrm{E}$, ta có $\neg\Gamma, \varphi_0 \vee \varphi_1$ và $\neg\Gamma, \neg\varphi_i, \psi$ với $i = 0, 1$. Quy tắc cho $\wedge$ dẫn tới $\neg\Gamma, \neg\varphi_0 \wedge \neg\varphi_1, \psi$, và một phép cắt trên $\varphi_0 \vee \varphi_1$ cho $\neg\Gamma, \psi$. Với ${\exists}\mathrm{E}$, quy tắc cho $\forall$ dẫn tới $\neg\Gamma, \forall x \, \neg\varphi, \psi$, và tiếp theo là một phép cắt trên $\exists x \, \varphi$. Các điều kiện về biến là như nhau.
- Kết luận $t = t$ của ${=}\mathrm{I}$ là một tiên đề. Với ${=}\mathrm{E}$, ta chỉ ra rằng $t \neq u, \neg A[t/x], A[u/x]$ suy dẫn được, bằng quy nạp theo $A$. Với một literal, đây là một tiên đề theo hệ quả (d). Các trường hợp khác làm như trong chứng minh của @lem:focl-identity, với $t \neq u$ trong ngữ cảnh. Sau đó hai phép cắt dẫn từ $\neg\Gamma, t = u$ và $\neg\Gamma, A[t/x]$ tới $\neg\Gamma, A[u/x]$.

*Sang suy diễn tự nhiên.* Với mỗi dãy suy diễn $\Delta$ suy dẫn được, ta chỉ ra rằng các giả thiết $\neg A$ với $A$ thuộc $\Delta$ dẫn tới $\bot$ trong suy diễn tự nhiên. Với $\Delta = \neg\Gamma, \varphi$, điều này cho một phép suy dẫn của $\bot$ từ $\Gamma$ và $\neg\varphi$, và RAA suy ra $\varphi$.

Chứng minh là một phép quy nạp theo phép suy dẫn của $\Delta$. Theo nhận xét sau @def:focl-negation-normal-form, ta có thể dùng $\neg A$ và $A \to \bot$ thay cho nhau. Vì vậy giả thiết quy nạp cho một tiền đề $\Delta', M$ nói rằng $M$ suy dẫn được từ các giả thiết cho $\Delta'$, nhờ RAA. Với các quy tắc cho $\wedge$, $\vee$, $\forall$ và $\exists$, ta suy ra công thức chính từ các công thức phụ bằng quy tắc đưa vào, rồi suy ra $\bot$ từ giả thiết $\neg A$ cho công thức chính $A$. Sau một phép cắt, ta có cả $C$ lẫn $\neg C$. Với một tiên đề, ta dùng @lem:focl-axioms. Từ các giả thiết $t = u$, với $t \neq u$ thuộc $\Delta$, các quy tắc cho đẳng thức suy dẫn $t = u$ với mọi $t \sim u$. Trong mỗi trường hợp trong ba trường hợp của bổ đề, ta suy ra một mâu thuẫn.
:::

::: corollary cor:focl-complete (Tính đầy đủ) {lean="none: Mathlib chưa có phép tính này"}
Một dãy suy diễn suy dẫn được khi và chỉ khi nó hằng đúng logic, nghĩa là trong mỗi cấu trúc và dưới mỗi phép gán, có một công thức của nó đúng.
:::

::: proof
Cho $\Gamma$ là dãy suy diễn $A_1, \dots, A_n$, và cho $\varphi$ là phép tuyển của các công thức trong $\Gamma$, đọc theo F2. Nếu $\Gamma$ suy dẫn được thì $\varphi^*$ cũng suy dẫn được, bằng các bước cho $\vee$. Theo @prop:focl-equivalent, ta có $\vdash \varphi$, và $\varphi$ hằng đúng logic theo tính đúng đắn (@thm:fnd-soundness). Nếu $\Gamma$ hằng đúng logic thì $\vdash \varphi$ theo tính đầy đủ (@prop:henk-any-language), và $\varphi^*$ suy dẫn được. Phần 5 của @lem:focl-inversion tách $\varphi^*$ thành $\Gamma$. Với dãy suy diễn rỗng, ta lấy $\varphi = \bot$: công thức này không hằng đúng logic, nên dãy suy diễn rỗng, từ đó phép làm yếu cho $\bot$, không suy dẫn được.
:::

Mục tiếp theo khử các phép cắt, và khi đó hệ quả này đúng cho phép tính không có cắt. @exr:focl-complete chứng minh điều đó một cách trực tiếp.

::: check chk:focl-calculus

1. Viết $\neg \exists x \, \forall y \, (R(x, y) \vee \neg P(y))$ ở dạng chuẩn phủ định. Hạng của công thức này là bao nhiêu?
2. Dãy suy diễn $P(c), \ c \neq d, \ \neg P(d)$ có phải là một tiên đề không? Còn $P(c), \ \neg P(d)$ thì sao?
3. Vì sao biến riêng $y$ không được tự do trong $\Gamma$? Hãy đưa ra một dãy suy diễn không hằng đúng logic mà quy tắc cho $\forall$ sẽ suy dẫn được nếu không có điều kiện này.
4. Vì sao phần 5 của @lem:focl-inversion có cả $A$ lẫn $B$ trong kết luận?
:::
