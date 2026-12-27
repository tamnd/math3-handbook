---
title: "Một quy tắc có vô hạn tiền đề"
source: content/F13-proof-theory/04-gentzen/03-gent-omega-rule.md
source_hash: "1f59011a"
translator: agent
reviewed_by: ""
---

Bây giờ ta định nghĩa phép tính có quy tắc vô hạn. Phép tính này chỉ có các công thức đóng, và nó biết giá trị của mỗi hạng thức đóng. Ta làm việc trong lý thuyết tập hợp như trong F3, vì các phép suy dẫn là những đối tượng vô hạn. Mục 4.8 sẽ thay chúng bằng những tên hữu hạn.

## Công thức đóng và giá trị

Một hạng thức đóng $t$ của $\mathcal{L}_A(X)$ có một giá trị, là một số tự nhiên. Hai hạng thức $S(0) + S(0)$ và $S(S(0))$ khác nhau, nhưng trong số học ta không muốn phân biệt chúng. Vì vậy ta thay mỗi hạng thức đóng bằng số hạng số của nó. *Dạng giá trị* của một công thức đóng $A$ là công thức nhận được khi ta thay mỗi hạng thức đóng không phải là một phần của một hạng thức đóng lớn hơn bằng số hạng số của giá trị của nó. Chẳng hạn,
$$ \forall x \, \bigl( (\bar{1} + \bar{1}) \cdot x = x + x \bigr) \quad \text{có dạng giá trị} \quad \forall x \, ( \bar{2} \cdot x = x + x ) . $$
Một công thức và dạng giá trị của nó đúng trong cùng những cấu trúc $(\mathbb{N}, M)$, và chúng có cùng hạng. Dạng giá trị của $\neg A$ là phủ định của dạng giá trị của $A$.

Cho $A(x)$ là một công thức không có biến tự do nào khác. Ta viết $A(n)$ cho dạng giá trị của $A(\bar{n})$. Nếu $t$ là một hạng thức đóng có giá trị $n$ thì dạng giá trị của $A(t)$ là $A(n)$, vì giá trị của một hạng thức chỉ phụ thuộc vào giá trị của các thành phần của nó. Vậy các hạng thức có giá trị bằng nhau cho cùng một công thức, và ta không cần các quy tắc cho dấu bằng.

Trong phần còn lại của chương này, các công thức trong các phép suy dẫn vô hạn là các công thức đóng ở dạng giá trị. Các literal của chúng thuộc hai loại. Một literal không có $X$, chẳng hạn $\bar{2} = \bar{3}$ hay $\bar{0} < \bar{1}$ hay $\top$, thì đúng hoặc sai, và máy có thể thấy trường hợp nào xảy ra. Các literal $X(n)$ và $\neg X(n)$ thì không đúng cũng không sai, vì $X$ là một tập bất kỳ.

## Các quy tắc

::: definition def:gent-omega-rule (Phép tính vô hạn) {lean="none: dự kiến có trong math3-lean cho một phép tính viết dưới dạng kiểu quy nạp"}
Một *dãy suy diễn* là một tập hữu hạn $\Gamma$ gồm các công thức đóng của $\mathcal{L}_A(X)$ ở dạng chuẩn phủ định và ở dạng giá trị. *Phép tính vô hạn* có các quy tắc sau.

1. *Tiên đề.* Tập $\Gamma$ là một tiên đề nếu nó chứa một literal đúng không có $X$, hoặc nếu nó chứa $X(n)$ và $\neg X(n)$ với một $n$ nào đó.
2. *Và.* Từ $\Gamma, A$ và $\Gamma, B$ suy ra $\Gamma, A \wedge B$.
3. *Hoặc.* Từ $\Gamma, A$ suy ra $\Gamma, A \vee B$, và từ $\Gamma, B$ suy ra $\Gamma, A \vee B$.
4. **Quy tắc ω**. Từ $\Gamma, A(n)$ với mọi $n \in \mathbb{N}$ suy ra $\Gamma, \forall x \, A(x)$.
5. *Tồn tại.* Từ $\Gamma, A(n)$ với một số $n$ suy ra $\Gamma, \exists x \, A(x)$.
6. *Cắt.* Từ $\Gamma, C$ và $\Gamma, \neg C$ suy ra $\Gamma$.

Với một số thứ tự $\alpha$ và một số $\rho$, ta định nghĩa $\vdash^{\alpha}_{\rho} \Gamma$ bằng đệ quy theo $\alpha$. Quan hệ này đúng nếu $\Gamma$ là một tiên đề. Nó cũng đúng nếu $\Gamma$ là kết luận của một trong các quy tắc từ 2 đến 6 và mỗi tiền đề $\Gamma_i$ có một số thứ tự $\alpha_i < \alpha$ với $\vdash^{\alpha_i}_{\rho} \Gamma_i$. Nếu quy tắc này là một phép cắt thì công thức cắt phải có hạng nhỏ hơn $\rho$.
:::

Ta đọc $\vdash^{\alpha}_{\rho} \Gamma$ là “$\Gamma$ có một phép suy dẫn với chiều cao nhiều nhất là $\alpha$ và với hạng cắt nhiều nhất là $\rho$”. Các công thức chính, công thức phụ và công thức cắt được gọi tên như trong @def:focl-calculus. @fig:gent-omega-rule cho thấy một bước bằng quy tắc ω.

::: figure fig:gent-omega-rule {fig=f13-gent-omega-rule width=0.95}
Quy tắc ω. Một kết luận có vô hạn tiền đề, mỗi số một tiền đề. Ở đây tiền đề số $n$ có một phép suy dẫn với chiều cao $2n$. Không số hữu hạn nào lớn hơn mọi chiều cao này, và số thứ tự nhỏ nhất lớn hơn tất cả chúng là $\omega$.
:::

Một **phép suy dẫn vô hạn** là một cây thuộc về quan hệ này. Mỗi nút mang một dãy suy diễn, các lá là các tiên đề, và mỗi nút khác được suy ra từ các nút ngay trên nó bằng một quy tắc. Mỗi nút có một số thứ tự, và các số thứ tự của những nút ở trên nó thì nhỏ hơn. Vậy không nhánh nào đi lên mãi mãi, và cây này bị chặn dưới tốt. Từ $\vdash^{\alpha}_{\rho} \Gamma$, ta được một cây như vậy bằng đệ quy từ gốc. Ta có thể xếp các công thức thành một danh sách, và các trường hợp riêng của các quy tắc cũng vậy. Tại một nút với $\vdash^{\beta}_{\rho} \Delta$, hãy lấy trường hợp riêng đầu tiên trong danh sách chỉ ra điều này, và gán cho mỗi tiền đề số thứ tự nhỏ nhất có thể của nó. Danh sách thực hiện các lựa chọn, nên ta không cần tiên đề chọn. Định nghĩa của quan hệ này dùng đệ quy siêu hạn (@thm:tfr-recursion). Các chứng minh về nó là các phép quy nạp theo $\alpha$.

::: example ex:gent-left-identity (Công thức $\forall x \, (0 + x = x)$)
Trong $\mathsf{PA}$, câu này cần một phép quy nạp. Trong phép tính vô hạn, tiền đề số $n$ của quy tắc ω là $\bar{n} = \bar{n}$, vì $\bar{0} + \bar{n}$ có giá trị $n$. Đây là một literal đúng, nên mỗi tiền đề là một tiên đề. Ta được
$$ \vdash^{1}_{0} \forall x \, (0 + x = x) . $$
Phép suy dẫn này có vô hạn lá và có chiều cao 1. Nó không dùng phép quy nạp nào và không dùng phép cắt nào. Nó cũng không dùng các tiên đề Q4 và Q5, vì phép tính này tự mình tính toán với $+$.
:::

Một sinh thể hữu hạn không thể dùng quy tắc ω để tìm ra điều mới. Muốn kiểm tra một bước theo quy tắc này, ta phải kiểm tra vô hạn tiền đề. Phép tính vô hạn là một công cụ để nghiên cứu các chứng minh, không phải là một phương pháp để tạo ra chúng.

## Các tính chất đầu tiên

::: lemma lem:gent-inversion (Phép làm yếu và phép nghịch đảo) {lean="none: dự kiến có trong math3-lean cho một phép tính viết dưới dạng kiểu quy nạp"}
Cho $\alpha$ là một số thứ tự và $\rho$ là một số.

1. Nếu $\vdash^{\alpha}_{\rho} \Gamma$, $\Gamma \subseteq \Delta$, $\alpha \le \beta$ và $\rho \le \sigma$ thì $\vdash^{\beta}_{\sigma} \Delta$.
2. Nếu $\vdash^{\alpha}_{\rho} \Gamma, A \wedge B$ thì $\vdash^{\alpha}_{\rho} \Gamma, A$ và $\vdash^{\alpha}_{\rho} \Gamma, B$.
3. Nếu $\vdash^{\alpha}_{\rho} \Gamma, \forall x \, A(x)$ thì $\vdash^{\alpha}_{\rho} \Gamma, A(n)$ với mỗi $n$.
4. Nếu $\vdash^{\alpha}_{\rho} \Gamma, A \vee B$ thì $\vdash^{\alpha}_{\rho} \Gamma, A, B$.
5. Nếu $\vdash^{\alpha}_{\rho} \Gamma, L$ với một literal sai $L$ không có $X$ thì $\vdash^{\alpha}_{\rho} \Gamma$.
:::

::: proof
Mọi phần đều được chứng minh bằng quy nạp theo $\alpha$. Các chứng minh này đi theo chứng minh của @lem:focl-inversion, và ta không phải lo về biến riêng nào.

1. Một tiên đề vẫn là một tiên đề khi có thêm công thức. Trong một bước theo một quy tắc, ta thêm các công thức của $\Delta$ vào mỗi tiền đề, theo giả thiết quy nạp. Điều kiện $\alpha_i < \beta$ suy ra từ $\alpha_i < \alpha$.

2, 3 và 4. Ta viết chi tiết phần 3. Nếu $\Gamma, \forall x \, A(x)$ là một tiên đề thì các literal làm cho nó là một tiên đề thuộc $\Gamma$, nên $\Gamma, A(n)$ là một tiên đề. Tiếp theo, giả sử quy tắc cuối là quy tắc ω với công thức chính $\forall x \, A(x)$. Cùng với phép làm yếu, tiền đề số $n$ của nó cho ta $\vdash^{\alpha_n}_{\rho} \Gamma, \forall x \, A(x), A(n)$ với $\alpha_n < \alpha$. Theo giả thiết quy nạp, ta thay được $\forall x \, A(x)$ bằng $A(n)$, là công thức đã có sẵn ở đó. Vậy $\vdash^{\alpha_n}_{\rho} \Gamma, A(n)$, và phần 1 cho ta chiều cao $\alpha$. Trong trường hợp cuối cùng, công thức chính là một công thức khác, hoặc quy tắc là một phép cắt. Khi đó, theo giả thiết quy nạp, ta thay $\forall x \, A(x)$ bằng $A(n)$ trong mỗi tiền đề, rồi dùng cùng quy tắc ấy. Các chiều cao $\alpha_i$ không thay đổi. Với $A \wedge B$ và $A \vee B$, chứng minh cũng như vậy.

5. Không quy tắc nào có công thức chính là một literal, và $L$ không làm cho một dãy suy diễn trở thành tiên đề. Vì vậy ta bỏ $L$ khỏi mỗi tiền đề theo giả thiết quy nạp, rồi dùng cùng quy tắc ấy.
:::

Quy tắc ω có một lý do biện minh đơn giản.

::: proposition prop:gent-omega-sound (Các quy tắc giữ tính đúng) {lean="none: dự kiến có trong math3-lean cho một phép tính viết dưới dạng kiểu quy nạp"}
Nếu $\vdash^{\alpha}_{\rho} \Gamma$ thì với mỗi $M \subseteq \mathbb{N}$ có một công thức của $\Gamma$ đúng trong $(\mathbb{N}, M)$.
:::

::: proof
Ta cố định $M$ và dùng quy nạp theo $\alpha$. Một tiên đề có một literal đúng, vì một trong hai literal $X(n)$ và $\neg X(n)$ đúng. Với quy tắc ω, giả sử không công thức nào của $\Gamma$ đúng. Theo giả thiết quy nạp, mỗi tiền đề $\Gamma, A(n)$ có một công thức đúng, nên $A(n)$ đúng. Điều này xảy ra với mọi $n$, và vì vậy $\forall x \, A(x)$ đúng. Với quy tắc cho $\exists$, nếu $A(n)$ đúng thì $\exists x \, A(x)$ cũng đúng. Các quy tắc cho $\wedge$ và $\vee$ thì rõ ràng. Với một phép cắt, một trong hai công thức $C$ và $\neg C$ sai, nên tiền đề có công thức sai này có một công thức đúng thuộc $\Gamma$.
:::

Chẳng hạn, $0 = 1$ không có phép suy dẫn nào trong phép tính vô hạn. Nếu bây giờ ta chỉ ra rằng mỗi định lý của $\mathsf{PA}$ có một phép suy dẫn vô hạn thì $\mathsf{PA}$ phi mâu thuẫn. Mục tiếp theo làm việc này, và việc này không khó. Nhưng lập luận đó lại là kế hoạch thứ nhất của @sec:gent-opening, một chứng minh dùng tính đúng. Các phép suy dẫn vô hạn chỉ đáng với cái giá của chúng nếu ta xem xét chiều cao và các phép cắt của chúng.

## Điều mà chiều cao không cho biết

::: theorem thm:gent-omega-complete (Các câu đúng không có $X$) {lean="none: dự kiến có trong math3-lean cho một phép tính viết dưới dạng kiểu quy nạp"}
Cho $A$ là một công thức đóng không có $X$, ở dạng giá trị và đúng trong $\mathbb{N}$. Khi đó $\vdash^{\operatorname{rk}(A)}_{0} A$.
:::

::: proof
Ta dùng quy nạp theo hạng. Một literal đúng là một tiên đề. Nếu $B \wedge C$ đúng thì $B$ và $C$ đúng, và giả thiết quy nạp cùng với phép làm yếu cho ta các phép suy dẫn với chiều cao $\operatorname{rk}(B)$ và $\operatorname{rk}(C)$. Cả hai số này đều nhỏ hơn $\operatorname{rk}(B \wedge C)$. Nếu $B \vee C$ đúng, ta dùng quy tắc với một thành phần đúng. Nếu $\exists x \, B(x)$ đúng thì $B(n)$ đúng với một $n$ nào đó, và hạng của nó là $\operatorname{rk}(\exists x \, B(x)) - 1$. Nếu $\forall x \, B(x)$ đúng thì mỗi $B(n)$ đúng, và mỗi công thức này có một phép suy dẫn với chiều cao $\operatorname{rk}(B)$. Quy tắc ω cho ta điều cần chứng minh.
:::

Vậy phép tính vô hạn suy dẫn được mọi câu đúng của số học, bằng các phép suy dẫn không có cắt và với chiều cao *hữu hạn*. Hãy lấy một câu hỏi mở của lý thuyết số. Câu ấy hoặc phủ định của nó có một phép suy dẫn với chiều cao khoảng 5, và ta không biết đó là câu nào trong hai câu. Theo @thm:inc-first, không lý thuyết phi mâu thuẫn nào với một danh sách tiên đề tính được có thể làm điều này. Ở đây không có mâu thuẫn, vì các phép suy dẫn của định lý trên không được cho bởi một chương trình. Muốn tìm ra chúng, ta phải biết những câu nào đúng.

Đối với chiều cao, đây là một tin xấu. Nếu $A$ đúng và không có $X$ thì hạng của $A$ là đủ để làm chiều cao, và hạng chỉ đếm các lượng từ và các phép nối trên một đường dài nhất từ $A$ xuống tới một literal. Hạng không cho biết gì về độ khó của $A$. Khi có $X$ thì khác: tính đúng trong một cấu trúc không giúp được gì, và một phép suy dẫn phải dùng được cho mọi tập. Mục 4.6 chỉ ra rằng $\mathrm{TI}_\sqsubset(X)$ cần một chiều cao lớn nếu $\sqsubset$ dài. Đây là lý do thứ hai để có biến tập hợp.

::: pitfall pit:gent-omega-rule (Hai cách đọc cụm từ “với mỗi số”)
Trong $\mathsf{PA}$, có thể xảy ra trường hợp $A(\bar{0}), A(\bar{1}), A(\bar{2}), \dots$ đều là định lý, còn $\forall x \, A(x)$ không phải là định lý. Công thức “$x$ không phải là mã của một chứng minh của $\bot$ trong $\mathsf{PA}$” là một ví dụ, nếu $\mathsf{PA}$ phi mâu thuẫn. Vậy quy tắc ω không phải là một quy tắc của $\mathsf{PA}$, và $\mathsf{PA}$ không dùng được nó. Nó thuộc về phép tính mà ta dùng để nhìn $\mathsf{PA}$ từ bên ngoài.
:::

::: check chk:gent-omega-rule

1. Nêu một phép suy dẫn của $\forall x \, \exists y \, (x < y)$ trong phép tính vô hạn. Chiều cao của nó là bao nhiêu?
2. Dãy suy diễn $\forall x \, X(x), \; \exists x \, \neg X(x)$ có suy dẫn được khi không có cắt không? Nêu một chiều cao.
3. Vì sao phần 5 của @lem:gent-inversion chỉ nói về các literal không có $X$?
4. Giả sử với mỗi $n$, công thức $A(n)$ có một phép suy dẫn với chiều cao $n$ và không có phép suy dẫn nào với chiều cao nhỏ hơn. Theo quy tắc ω, chiều cao của $\forall x \, A(x)$ là bao nhiêu?
:::
