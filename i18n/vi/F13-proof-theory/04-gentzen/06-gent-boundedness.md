---
title: "PA(X) không chứng minh được điều gì"
source: content/F13-proof-theory/04-gentzen/06-gent-boundedness.md
source_hash: "4c6f8f71"
translator: agent
reviewed_by: ""
---

Giả sử $\mathsf{PA}(X)$ chứng minh rằng một thứ tự là thứ tự tốt. Khi đó có một phép suy dẫn không có cắt với một chiều cao $\alpha < \varepsilon_0$. Một phép suy dẫn với chiều cao nhỏ có thể chỉ ra rằng một thứ tự dài là thứ tự tốt không? Một phép suy dẫn không có cắt chỉ có thể đưa một số vào $X$ sau khi đã đưa mọi phần tử đứng trước số đó vào $X$, và mỗi bước như vậy tốn một phần chiều cao. Vì vậy ta chờ đợi rằng một chiều cao nhỏ chỉ đạt tới các số có vị trí nhỏ trong thứ tự này. Mục này phát biểu chính xác điều đó.

## Vị trí trong một thứ tự

Cho $y \sqsubset x$ là một công thức không có $X$ mà quan hệ của nó trên $\mathbb{N}$ bị chặn dưới tốt. *Vị trí* của một số là số thứ tự
$$ |n| = \sup \, \{ |m| + 1 : m \sqsubset n \} . $$ {#eq:gent-place}
Đây là một phép đệ quy dọc theo $\sqsubset$. Một số không có phần tử nào đứng trước có vị trí 0. *Kiểu* của $\sqsubset$ là số thứ tự nhỏ nhất lớn hơn mọi vị trí. Giả sử $\sqsubset$ là một thứ tự tốt trên một tập khác rỗng $D$ các số, và mọi số khác không có quan hệ nào. Khi đó $|n|$ là kiểu thứ tự của tập các phần tử đứng trước $n \in D$, và kiểu của $\sqsubset$ là kiểu thứ tự của $D$ (@def:wo-order-type). Đối với quan hệ $\prec_{\varepsilon_0}$ của @sec:gent-pax, vị trí của một mã là giá trị của nó, và kiểu là $\varepsilon_0$, theo @thm:onot-order-type.

Với một số thứ tự $\gamma$, đặt
$$ M_\gamma = \{ n \in \mathbb{N} : |n| < \gamma \} . $$ {#eq:gent-reach}
Nếu $\gamma \le \delta$ thì $M_\gamma \subseteq M_\delta$. @fig:gent-boundedness cho thấy một tập như vậy.

Những công thức nào dùng được việc một tập lớn lên? Một công thức ở dạng chuẩn phủ định là *dương theo $X$* nếu không có literal $\neg X(t)$ nào xuất hiện trong nó. Mọi công thức không có $X$ đều dương theo $X$. Nếu một công thức đóng dương theo $X$ và đúng trong $(\mathbb{N}, M)$, và nếu $M \subseteq M'$, thì nó đúng trong $(\mathbb{N}, M')$. Ta thấy điều này bằng quy nạp theo công thức. Nó đúng với các literal $X(n)$, một literal không có $X$ không phụ thuộc vào $M$, còn $\wedge$, $\vee$, $\forall$ và $\exists$ giữ tính chất này.

## Định lý về tính bị chặn

Ta viết $P$ thay cho $\mathrm{Prog}_\sqsubset(X)$. Theo @eq:gent-prog-nnf,
$$ \neg P = \exists x \, \bigl( F(x) \wedge \neg X(x) \bigr) \quad \text{với} \quad F(x) = \forall y \, \bigl( \neg (y \sqsubset x) \vee X(y) \bigr) . $$ {#eq:gent-not-prog}
Công thức $F(n)$ dương theo $X$, mặc dù $y \sqsubset x$ có thể là một công thức dài có lượng từ. Trong $(\mathbb{N}, M)$, nó nói rằng mọi phần tử đứng trước $n$ đều thuộc $M$. **Định lý về tính bị chặn** nói một phép suy dẫn không có cắt có thể đạt tới đâu.

::: theorem thm:gent-boundedness (Định lý về tính bị chặn) {lean="none: dự kiến có trong math3-lean cho một phép tính viết dưới dạng kiểu quy nạp"}
Cho $\Delta$ là một tập hữu hạn các công thức đóng dương theo $X$, và cho $s_1, \dots, s_k$ là các số có vị trí nhiều nhất là $\beta$. Nếu
$$ \vdash^{\alpha}_{0} \neg P, \; \neg X(s_1), \dots, \neg X(s_k), \; \Delta , $$ {#eq:gent-bounded-sequent}
thì có một công thức của $\Delta$ đúng trong $(\mathbb{N}, M_{\beta + 2^\alpha})$. Nếu $k = 0$, ta có thể lấy $\beta = 0$.
:::

::: proof
Ta dùng quy nạp theo $\alpha$, đồng thời cho mọi $\beta$, $\Delta$ và $s_1, \dots, s_k$. Gọi $\Sigma$ là tập các công thức $\neg X(s_i)$. Trong chứng minh này, “đúng đến $\gamma$” có nghĩa là đúng trong $(\mathbb{N}, M_\gamma)$. Theo nhận xét về các công thức dương, một công thức của $\Delta$ đúng đến một $\gamma \le \beta + 2^\alpha$ nào đó thì cũng đúng đến $\beta + 2^\alpha$. Ở đây không có phép cắt nào.

*Các tiên đề.* Nếu dãy suy diễn chứa một literal đúng không có $X$ thì literal này thuộc $\Delta$. Trong trường hợp còn lại, dãy chứa $X(n)$ và $\neg X(n)$. Các công thức của $\Delta$ đều dương và $\neg P$ không phải là literal, nên $\neg X(n)$ là một trong các $\neg X(s_i)$ và $X(n)$ thuộc $\Delta$. Ta có $|n| \le \beta < \beta + 2^\alpha$, vì $2^\alpha \ge 1$. Vậy $X(n)$ đúng đến $\beta + 2^\alpha$.

*Công thức chính thuộc $\Delta$.* Khi đó các công thức phụ cũng dương, và giả thiết quy nạp áp dụng được cho mỗi tiền đề. Ta viết chi tiết trường hợp quy tắc ω. Gọi $\forall y \, G(y)$ là công thức chính, và gọi $\alpha_n < \alpha$ là chiều cao của tiền đề số $n$. Theo giả thiết quy nạp, với mỗi $n$ có một công thức của $\Delta, G(n)$ đúng đến $\beta + 2^{\alpha_n}$, và vì vậy đúng đến $\beta + 2^\alpha$. Nếu một trong các công thức này thuộc $\Delta$ thì ta đã xong. Nếu không có công thức nào thuộc $\Delta$ thì $G(n)$ đúng đến $\beta + 2^\alpha$ với mỗi $n$, và $\forall y \, G(y)$, một công thức thuộc $\Delta$, cũng vậy. Các quy tắc cho $\wedge$, $\vee$ và $\exists$ cũng như thế, với ít tiền đề hơn. Nói riêng, một bước ở bên trong $y \sqsubset x$ hoặc phủ định của nó thuộc loại này. Các công thức không có $X$ đến từ thứ tự này ở lại trong $\Delta$, và với chúng, khẳng định chỉ nói rằng một trong số đó đúng trong $\mathbb{N}$.

*Công thức chính là $\neg P$.* Nhờ phép làm yếu, tiền đề là $\neg P, \Sigma, \Delta, F(s) \wedge \neg X(s)$ với một số $s$ nào đó, với một chiều cao $\alpha' < \alpha$. Ta dùng phép nghịch đảo cho $\wedge$ và được hai phép suy dẫn với chiều cao $\alpha'$. Phép suy dẫn thứ nhất là
$$ \vdash^{\alpha'}_{0} \neg P, \; \Sigma, \; \Delta, F(s) . $$
Công thức $F(s)$ dương. Theo giả thiết quy nạp, hoặc một công thức của $\Delta$ đúng đến $\beta + 2^{\alpha'}$, và khi đó ta đã xong, hoặc $F(s)$ đúng đến $\beta + 2^{\alpha'}$. Trong trường hợp thứ hai, mỗi $m \sqsubset s$ có vị trí $|m| < \beta + 2^{\alpha'}$. Vậy $|s| \le \beta'$ với $\beta' = \beta + 2^{\alpha'}$. Phép suy dẫn thứ hai là
$$ \vdash^{\alpha'}_{0} \neg P, \; \Sigma, \neg X(s), \; \Delta . $$
Mọi vị trí của các số trong $\Sigma, \neg X(s)$ đều nhiều nhất là $\beta'$. Theo giả thiết quy nạp với $\beta'$ ở chỗ của $\beta$, một công thức của $\Delta$ đúng đến
$$ \beta' + 2^{\alpha'} = \beta + 2^{\alpha'} + 2^{\alpha'} = \beta + 2^{\alpha' + 1} \le \beta + 2^\alpha . $$ {#eq:gent-two-halves}
:::

Dòng cuối cùng cho thấy hàm mũ đến từ đâu. Một bước cho $\neg P$ làm cho phần được đạt tới dài gấp đôi: nửa thứ nhất cho biết $s$ có thể nằm xa đến đâu, và nửa thứ hai bắt đầu từ đó.

::: figure fig:gent-boundedness {fig=f13-gent-boundedness width=0.95}
Phần mà một phép suy dẫn không có cắt đạt tới. Các số nằm trên một đường thẳng theo vị trí của chúng. Một phép suy dẫn với chiều cao $\alpha$ chỉ đạt tới các vị trí dưới $2^\alpha$. Một bước cho $\neg P$ có hai phần với chiều cao $\alpha'$. Phần thứ nhất đạt tới $2^{\alpha'}$, và phần thứ hai đi tiếp từ đó thêm một đoạn $2^{\alpha'}$ nữa.
:::

::: example ex:gent-small-reach (Các chiều cao nhỏ)
Cho $y \sqsubset x$ là literal $y < x$. Khi đó $|n| = n$. Để suy dẫn $\neg P, X(0)$, ta dùng $\neg P$ với $s = 0$. Phần thứ nhất là $F(0) = \forall y \, (\neg (y < \bar{0}) \vee X(y))$. Mỗi literal $\neg (\bar{m} < \bar{0})$ là một tiên đề, nên $F(0)$ có chiều cao 2. Phần thứ hai $\neg X(0), X(0)$ là một tiên đề. Một bước cho $\wedge$ và một bước cho $\exists$ cho ta chiều cao 4. Định lý nói rằng $0 = |0| < 2^4$. Nếu với mọi $m < n$ đã có các phép suy dẫn của $\neg P, X(m)$ với chiều cao nhiều nhất là $4n$ thì cũng những bước ấy cho ta $\neg P, X(n)$ với chiều cao $4n + 4$. Vậy $\neg P, X(n)$ có một phép suy dẫn với chiều cao $4(n + 1)$, và quả thật $n < 2^{4(n + 1)}$. Với $\alpha = 0$, định lý nói rằng một tiên đề $\neg P, X(n)$ có $|n| < 1$. Không có tiên đề nào như vậy, nên khẳng định đúng.
:::

Trong ví dụ này, chiều cao thật tăng theo cùng cỡ với vị trí, và cận $2^\alpha$ lớn hơn nhiều so với mức cần thiết. Điều này không gây hại. Ở dưới $\varepsilon_0$, thêm hay bớt một hàm mũ không thay đổi gì.

## Cận cho mọi thứ tự tốt chứng minh được

::: theorem thm:gent-ordinal (Các thứ tự tốt chứng minh được đều ngắn) {lean="none: Mathlib không có số học Peano cùng với các chứng minh của nó"}
Cho $y \sqsubset x$ là một công thức của $\mathcal{L}_A$ không có biến tự do nào khác. Nếu $\mathsf{PA}(X) \vdash \mathrm{TI}_\sqsubset(X)$ thì quan hệ $\sqsubset$ trên $\mathbb{N}$ bị chặn dưới tốt và kiểu của nó nhỏ hơn $\varepsilon_0$. Nói riêng, $\mathsf{PA}(X)$ không chứng minh $\mathrm{TI}(\varepsilon_0, X)$.
:::

::: proof
Định lý $\mathrm{TI}_\sqsubset(X)$ đúng trong mọi cấu trúc $(\mathbb{N}, M)$. Theo @prop:gent-ti-truth, quan hệ $\sqsubset$ bị chặn dưới tốt, nên mỗi số có một vị trí. Ở dạng chuẩn phủ định, định lý ấy là $\neg P \vee \forall x \, X(x)$. Theo @cor:gent-below-epsilon, có một $\alpha < \varepsilon_0$ với $\vdash^{\alpha}_{0} \neg P \vee \forall x \, X(x)$. Hai phép nghịch đảo (phần 4 và phần 3 của @lem:gent-inversion) cho ta
$$ \vdash^{\alpha}_{0} \neg P, X(n) \quad \text{với mỗi } n . $$
Theo @thm:gent-boundedness với $k = 0$, $\beta = 0$ và $\Delta = \{ X(n) \}$, công thức $X(n)$ đúng đến $2^\alpha$. Vậy $|n| < 2^\alpha$ với mọi $n$. Kiểu của $\sqsubset$ nhiều nhất là $2^\alpha$, và số này nhỏ hơn $\varepsilon_0$.

Nếu $\mathsf{PA}(X)$ chứng minh $\mathrm{TI}(\varepsilon_0, X)$ thì nó sẽ chứng minh $\mathrm{TI}_{\prec_{\varepsilon_0}}(X)$, theo @lem:gent-two-forms. Nhưng kiểu của $\prec_{\varepsilon_0}$ là $\varepsilon_0$.
:::

Chứng minh này chỉ dùng việc công thức $y \sqsubset x$ thật sự định nghĩa quan hệ ấy trong các số tự nhiên. Ta lấy công thức nào, và $\mathsf{PA}$ biết bao nhiêu về công thức đó, đều không quan trọng. Định lý nói rằng một thứ tự tốt chứng minh được thì ngắn. Nó không nói rằng một thứ tự tốt ngắn thì chứng minh được. Thứ tự kỳ lạ của @prop:onot-pathological có kiểu $\omega$, và $\mathsf{PA}(X)$ không chứng minh rằng nó là một thứ tự tốt.

## Một số thứ tự cho một lý thuyết

Bây giờ ta có thể đo một lý thuyết bằng các thứ tự tốt mà nó chứng minh được. Thứ tự cần được cho bởi một chương trình, và để đơn giản ta lấy các thứ tự đệ quy nguyên thủy. Cho $T$ là một lý thuyết chứa $\mathsf{PRA}$ (@def:hilp-contains-pra). Nếu một quan hệ $\sqsubset$ trên $\mathbb{N}$ là đệ quy nguyên thủy thì $\mathsf{PRA}$ có một ký hiệu hàm $\chi$ với $\chi(m, n) = 1$ nếu $m \sqsubset n$, và $\chi(m, n) = 0$ nếu không có $m \sqsubset n$. Trong $T$, ta lấy bản dịch của $\chi(y, x) = \bar{1}$ làm công thức $y \sqsubset x$. Công thức này định nghĩa đúng quan hệ ấy.

::: definition def:gent-proof-theoretic-ordinal (Số thứ tự chứng minh) {lean="none: Mathlib không có số học Peano cùng với các chứng minh của nó"}
Cho $T$ là một lý thuyết trong ngôn ngữ $\mathcal{L}_A(X)$ chứa các tiên đề của $\mathsf{PA}(X)$, và giả sử mọi định lý của $T$ đều đúng trong $(\mathbb{N}, M)$ với mỗi $M \subseteq \mathbb{N}$. **Số thứ tự chứng minh** của $T$ là cận trên nhỏ nhất của kiểu của mọi thứ tự tốt đệ quy nguyên thủy $\sqsubset$ trên các tập khác rỗng các số sao cho $T \vdash \mathrm{TI}_\sqsubset(X)$ với một ký hiệu hàm $\chi$ của $\sqsubset$.
:::

Theo @prop:gent-ti-truth và điều kiện đối với $T$, mỗi thứ tự với $T \vdash \mathrm{TI}_\sqsubset(X)$ thật sự bị chặn dưới tốt. Thứ tự kỳ lạ không gây hại ở đây: nếu $T$ chứng minh quy nạp siêu hạn cho nó thì nó chỉ thêm số thứ tự $\omega$ vào tập ấy. Số thứ tự của $\mathsf{PA}$ có nghĩa là số thứ tự của $\mathsf{PA}(X)$. @thm:gent-ordinal nói rằng số này nhiều nhất là $\varepsilon_0$, và mục tiếp theo chỉ ra rằng nó bằng $\varepsilon_0$.

Số thứ tự này đo cái gì? Cho $B$ là một câu không có $X$ đúng trong $\mathbb{N}$, và thêm nó làm một tiên đề vào $\mathsf{PA}(X)$. Theo @thm:gent-omega-complete, $B$ có một phép suy dẫn vô hạn với chiều cao hữu hạn. Vậy chứng minh của @thm:gent-embedding dùng được cho lý thuyết mới, và mọi định lý sau đó cũng vậy. Số thứ tự vẫn là $\varepsilon_0$. Điều này đúng với một câu $\Pi_1$ đúng như $\mathrm{Con}_{\mathsf{PA}}$ và với một câu đúng có dạng bất kỳ khác (@exr:gent-true-pi-one và @exr:gent-true-any). Lý thuyết mới chứng minh được nhiều hơn về các số, nhưng không chứng minh được nhiều hơn về các thứ tự tốt đối với các tập tùy ý. Vậy số thứ tự không cho biết một lý thuyết chứng minh những câu số học nào. Các hàm của Chương 5 cho một phép đo tinh hơn.

::: pitfall pit:gent-free-variable (Cần có biến tự do)
Khi không có $X$, không có định lý nào thuộc loại này. Đối với lý thuyết $\mathsf{PA}$ với mọi câu đúng của số học làm tiên đề, $\mathrm{TI}(\varepsilon_0, A)$ là một tiên đề với mỗi công thức $A(x)$ không có $X$ và không có biến tự do nào khác. Nhưng số thứ tự của lý thuyết này cùng với $X$ và quy nạp cho $X$ vẫn là $\varepsilon_0$. Câu $\mathrm{TI}(\varepsilon_0, A)$ chỉ cần các chiều cao hữu hạn, còn $\mathrm{TI}(\varepsilon_0, X)$ cần $\varepsilon_0$. Việc $\mathsf{PA}$ không chứng minh mọi câu $\mathrm{TI}(\varepsilon_0, A)$ có một chứng minh khác, trong @sec:gent-names.
:::

::: check chk:gent-boundedness

1. Tính vị trí của 5 đối với quan hệ $y \sqsubset x \leftrightarrow x = S(S(y))$, và kiểu của quan hệ này.
2. Vì sao $\neg P$ không được phép thuộc $\Delta$?
3. Trong trường hợp của $\neg P$, giả thiết quy nạp được dùng hai lần. Mỗi lần nó có $\beta$ nào?
4. Lý thuyết $\mathsf{PA}(X)$ chứng minh $\mathrm{TI}_<(X)$ cho thứ tự thông thường của các số. Điều này nói gì về số thứ tự của $\mathsf{PA}$?
:::
