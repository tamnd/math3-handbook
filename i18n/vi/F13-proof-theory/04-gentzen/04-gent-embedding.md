---
title: "Phép nhúng"
source: content/F13-proof-theory/04-gentzen/04-gent-embedding.md
source_hash: "b9c73433"
translator: agent
reviewed_by: ""
---

Bây giờ ta dịch các chứng minh trong $\mathsf{PA}(X)$ thành các phép suy dẫn vô hạn. Có hai phần. Phần logic vẫn hữu hạn: một phép suy dẫn trong phép tính của Chương 2 trở thành một phép suy dẫn vô hạn có cùng chiều cao. Các tiên đề quy nạp cần số thứ tự $\omega$. Cuối cùng, chiều cao là $\omega$ cộng với một số hữu hạn.

## Hai phép suy dẫn nhỏ

::: lemma lem:gent-identity (Mỗi công thức hoặc phủ định của nó) {lean="none: dự kiến có trong math3-lean cho một phép tính viết dưới dạng kiểu quy nạp"}
Với mỗi công thức đóng $A$ ở dạng giá trị và mỗi dãy suy diễn $\Gamma$, ta có $\vdash^{2 \operatorname{rk}(A)}_{0} \Gamma, A, \neg A$.
:::

::: proof
Nhờ phép làm yếu, ta có thể lấy $\Gamma$ rỗng. Với một literal không có $X$, một trong hai công thức $A$ và $\neg A$ đúng. Với $X(n)$, ta có loại tiên đề thứ hai. Cho $A = \forall x \, B(x)$ với $\operatorname{rk}(B) = r$. Giả thiết quy nạp cho ta $B(n), \neg B(n)$ với chiều cao $2r$, với mỗi $n$. Một bước cho $\exists$ cho ta $B(n), \exists x \, \neg B(x)$ với chiều cao $2r + 1$. Điều này đúng với mọi $n$, nên quy tắc ω cho ta $A, \neg A$ với chiều cao $2r + 2$. Trường hợp $\exists$ cũng như vậy, trong đó $A$ và $\neg A$ đổi chỗ cho nhau. Với $A = B_0 \wedge B_1$, ta dùng một bước cho $\vee$ rồi đến bước cho $\wedge$.
:::

::: lemma lem:gent-induction (Tiên đề quy nạp) {lean="none: dự kiến có trong math3-lean cho một phép tính viết dưới dạng kiểu quy nạp"}
Cho $A(x)$ là một công thức ở dạng giá trị, có hạng $r$ và không có biến tự do nào khác, và đặt $E = \exists x \, (A(x) \wedge \neg A(S(x)))$. Khi đó với mỗi $n$
$$ \vdash^{2r + 2n}_{0} \neg A(0), \; E, \; A(n) , \qquad \text{và vì vậy} \qquad \vdash^{\omega}_{0} \neg A(0), \; E, \; \forall x \, A(x) . $$ {#eq:gent-teeth}
Một tiên đề quy nạp mà bao đóng của nó có $k$ lượng từ ở phía trước có một phép suy dẫn không có cắt với chiều cao $\omega + 4 + k$.
:::

::: proof
Ta chứng minh khẳng định thứ nhất bằng quy nạp theo $n$. Với $n = 0$, đó là @lem:gent-identity. Giả sử ta có một phép suy dẫn của $\neg A(0), E, A(n)$ với chiều cao $2r + 2n$. Bổ đề ấy cho ta $\neg A(n + 1), A(n + 1)$ với chiều cao $2r$. Một bước cho $\wedge$ cho ta
$$ \neg A(0), \; E, \; A(n) \wedge \neg A(n + 1), \; A(n + 1) $$
với chiều cao $2r + 2n + 1$. Công thức mới là trường hợp riêng của $E$ ứng với số $n$. Vậy một bước cho $\exists$ đưa nó vào $E$, và chiều cao là $2r + 2n + 2$.

Mọi chiều cao này đều hữu hạn, và quy tắc ω cho ta khẳng định thứ hai. Theo @eq:gent-induction-nnf, chính tiên đề là $J = (\neg A(0) \vee E) \vee \forall x \, A(x)$. Hai bước cho $\vee$ thay $\neg A(0)$ và $E$ bằng $\neg A(0) \vee E$. Bước thứ ba thay công thức này bằng $J$, và bước thứ tư thay $\forall x \, A(x)$ bằng $J$. Vậy ta được $J$ với chiều cao $\omega + 4$.

Nếu $A$ có thêm các biến tự do $y_1, \dots, y_k$, ta đặt các số vào chỗ của chúng. Với mỗi cách chọn, ta có chiều cao $\omega + 4$, vì số này không phụ thuộc vào $A$. Sau đó $k$ bước theo quy tắc ω cho ta bao đóng với chiều cao $\omega + 4 + k$.
:::

::: example ex:gent-teeth (Bốn chiều cao đầu tiên)
Gọi $r$ là hạng của $A$. Các phép suy dẫn của $\neg A(0), E, A(n)$ với $n = 0, 1, 2, 3$ có các chiều cao
$$ 2r, \quad 2r + 2, \quad 2r + 4, \quad 2r + 6 . $$
Mỗi phép suy dẫn chứa phép suy dẫn đứng trước nó. Phép suy dẫn với $n = 3$ dùng $E$ với các số 2, 1 và 0, từ dưới lên trên. Nếu $A(x)$ là literal $X(x)$ thì $r = 0$ và các chiều cao là $0, 2, 4, 6$. Trong @fig:gent-induction, các phép suy dẫn treo vào quy tắc ω như các răng của một cái lược, và mỗi răng dài hơn răng đứng trước nó. Với một câu không có $X$, các chiều cao hữu hạn của @thm:gent-omega-complete nhỏ hơn, nhưng các phép suy dẫn ở đây không hỏi $A$ có đúng hay không.
:::

::: figure fig:gent-induction {fig=f13-gent-induction width=0.95}
Phép suy dẫn của tiên đề quy nạp cho $X(x)$ dưới dạng một cái lược. Răng số $n$ là một phép suy dẫn của $\neg X(0), E, X(n)$ với chiều cao $2n$. Quy tắc ω nối các răng lại ở chiều cao $\omega$. Từ mỗi răng đến răng tiếp theo có hai bước, một bước cho $\wedge$ và một bước cho $\exists$.
:::

Bổ đề này cho biết quy nạp là gì. Với mỗi $n$ cố định, quy nạp là một chuỗi hữu hạn gồm $n$ bước. Tiên đề nối các chuỗi có mọi độ dài lại với nhau, và một bước này tốn số thứ tự $\omega$.

## Từ phép suy dẫn hữu hạn đến phép suy dẫn vô hạn

::: lemma lem:gent-finite (Các phép suy dẫn hữu hạn) {lean="none: dự kiến có trong math3-lean cho một phép tính viết dưới dạng kiểu quy nạp"}
Giả sử $\vdash^{m}_{\rho} \Gamma$ trong phép tính của @def:focl-calculus cho ngôn ngữ $\mathcal{L}_A(X)$. Giả sử $\sigma$ đặt một số vào chỗ của mỗi biến tự do, và gọi $\Gamma\sigma$ là tập các dạng giá trị của những công thức đóng nhận được. Khi đó $\vdash^{m}_{\rho} \Gamma\sigma$ trong phép tính vô hạn.
:::

::: proof
Ta dùng quy nạp theo $m$.

*Các tiên đề.* Gọi $\Lambda$ là tập các literal của $\Gamma$. Tập này hằng đúng logic. Giả sử $\Gamma\sigma$ không phải là một tiên đề của phép tính vô hạn. Gọi $M$ là tập mọi $n$ sao cho $\neg X(n)$ thuộc $\Gamma\sigma$. Hãy xét cấu trúc $(\mathbb{N}, M)$ và gán cho các biến các giá trị của $\sigma$. Các literal không có $X$ trong $\Lambda$ sai. Một literal $\neg X(t)$ trong $\Lambda$ sai, vì giá trị của $t$ thuộc $M$. Với một literal $X(t)$ trong $\Lambda$, trong đó $t$ có giá trị $n$, literal $\neg X(n)$ không thuộc $\Gamma\sigma$. Vậy $n$ không thuộc $M$, và $X(t)$ sai. Mọi literal của $\Lambda$ đều sai trong một cấu trúc, và điều này mâu thuẫn với cách chọn $\Lambda$.

*Quy tắc cho* $\forall$. Tiền đề là $\Gamma, A[y/x]$, và $y$ không tự do trong kết luận $\Gamma, \forall x \, A$. Gọi $\sigma_n$ là $\sigma$ với $n$ ở chỗ của $y$. Theo giả thiết quy nạp cho $\sigma_n$, ta có $\Gamma\sigma, A(n)$, trong đó $A(n)$ có các số của $\sigma$ ở chỗ của các biến khác. Các chiều cao nhiều nhất là $m - 1$ với mọi $n$. Quy tắc ω cho ta điều cần chứng minh.

*Quy tắc cho* $\exists$. Tiền đề là $\Gamma, A[t/x]$. Gọi $n$ là giá trị của $t$ dưới $\sigma$. Dạng giá trị của $A[t/x]\sigma$ là $A(n)$, nên giả thiết quy nạp cho ta tiền đề của quy tắc cho $\exists$ với số $n$.

*Các quy tắc khác.* Các quy tắc này giữ nguyên, và hạng của một công thức cắt không thay đổi.
:::

@fig:gent-embedding cho thấy trường hợp của quy tắc cho $\forall$. Một phép suy dẫn hữu hạn với một biến tự do $y$ trở thành vô hạn phép suy dẫn có cùng một dạng.

::: figure fig:gent-embedding {fig=f13-gent-embedding width=1.0}
Một phép suy dẫn hữu hạn và hình ảnh vô hạn của nó. Ở bên trái, biến $y$ thay cho một số bất kỳ. Ở bên phải, với mỗi số $n$ có một bản sao của phần phép suy dẫn ở trên quy tắc cuối. Chiều cao ở hai bên bằng nhau.
:::

::: theorem thm:gent-embedding (Phép nhúng) {lean="none: dự kiến có trong math3-lean cho một phép tính viết dưới dạng kiểu quy nạp"}
Cho $A$ là một câu với $\mathsf{PA}(X) \vdash A$. Khi đó có các số tự nhiên $m$ và $\rho$ sao cho $\vdash^{\omega + m}_{\rho} A$, trong đó $A$ thay cho dạng giá trị của nó.
:::

::: proof
Theo @prop:gent-calculus, có các tiên đề $B_1, \dots, B_k$ của $\mathsf{PA}(X)$ và một phép suy dẫn của $\neg B_1, \dots, \neg B_k, A$ trong phép tính của Chương 2. Theo @lem:gent-finite, ta được cùng dãy suy diễn đó trong phép tính vô hạn, với một chiều cao hữu hạn. Mỗi $B_i$ cũng có một phép suy dẫn không có cắt. Các tiên đề của $\mathsf{Q}$ là các câu đúng không có $X$, nên chiều cao của chúng hữu hạn, theo @thm:gent-omega-complete. Các tiên đề quy nạp có các chiều cao $\omega + 4 + k_i$, theo @lem:gent-induction.

Bây giờ hãy cắt trên $B_1$, rồi trên $B_2$, và cứ thế tiếp tục. Gọi $c$ là số lớn nhất trong các số $4 + k_i$. Mọi phép suy dẫn đã cho đều có chiều cao nhiều nhất là $\omega + c$. Phép cắt thứ nhất cho ta $\neg B_2, \dots, \neg B_k, A$ với chiều cao $\omega + c + 1$, và sau $k$ phép cắt ta có $A$ với chiều cao $\omega + c + k$. Lấy $\rho$ là một số lớn hơn hạng của mọi $B_i$ và ít nhất bằng hạng cắt của phép suy dẫn thứ nhất.
:::

::: example ex:gent-embedding (Một định lý nhỏ)
Câu $\forall x \, (0 + x = x)$ có một chứng minh trong $\mathsf{PA}$ từ ba tiên đề: Q4, Q5 và tiên đề quy nạp $J$ cho $0 + x = x$. Một phép suy dẫn của $\neg J, \neg \mathrm{Q4}, \neg \mathrm{Q5}, \forall x \, (0 + x = x)$ trong phép tính của Chương 2 có chiều cao 7 và không có phép cắt nào. Trong $J$ không có biến tự do nào khác, nên chiều cao của nó là $\omega + 4$. Ba phép cắt cho ta chiều cao $\omega + 7$. Công thức $J$ có hạng 4, nên hạng cắt là 5.

Từ @ex:gent-left-identity, ta biết một phép suy dẫn với chiều cao 1. Phép nhúng không tìm một phép suy dẫn ngắn. Nó dịch chứng minh mà ta có.
:::

Phép nhúng đã chỉ ra rằng $\mathsf{PA}(X)$ phi mâu thuẫn, theo @prop:gent-omega-sound. Trong mục tiếp theo, ta được một chứng minh thứ hai, và chứng minh ấy sẽ không dùng việc các dòng của phép suy dẫn là đúng.

::: check chk:gent-embedding

1. Một chứng minh trong $\mathsf{PA}(X)$ dùng hai tiên đề quy nạp, với một và với ba lượng từ ở phía trước, và không dùng tiên đề nào của $\mathsf{Q}$. Nêu một cận cho chiều cao của phép suy dẫn vô hạn.
2. Trong @lem:gent-induction, vì sao chiều cao của quy tắc ω là $\omega$ mà không phải là $2r + \omega$ hay $\omega \cdot 2$? Tính $2r + \omega$.
3. Chứng minh của @lem:gent-finite dùng ở chỗ nào việc $y$ không tự do trong kết luận?
:::
