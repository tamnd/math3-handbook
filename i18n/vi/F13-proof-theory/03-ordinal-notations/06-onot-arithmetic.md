---
title: "PRA và các mã"
source: content/F13-proof-theory/03-ordinal-notations/06-onot-arithmetic.md
source_hash: "22077ca9"
translator: agent
reviewed_by: ""
---

Một mã là một đối tượng hữu hạn, nên nó có thể có một số, và một lý thuyết về các số có thể nói về nó. Trong mục này $\mathsf{PRA}$ học thứ tự và các phép toán. Nó chứng minh tất cả các luật mà ta đã dùng cho đến nay. Nó không chứng minh rằng thứ tự này là một thứ tự tốt, và ta viết ra hai cách để nói điều đó trong số học.

## Các số ứng với các mã

F5 mã hóa một dãy hữu hạn bằng một số: $\operatorname{code}() = 0$ và $\operatorname{code}(a_1, \dots, a_k) = \operatorname{cons}(a_1, \operatorname{code}(a_2, \dots, a_k))$, với $\operatorname{cons}(a, z) = 1 + \pi(a, z)$ và phép ghép cặp $\pi$ của @eq:rgm-pairing. Một biểu thức là danh sách các số mũ của nó, nên ta dùng phép mã hóa này lặp đi lặp lại, từ trong ra ngoài. *Số* của một biểu thức là
$$ \# 0 = 0, \qquad \#(\omega^{a_1} + \dots + \omega^{a_k}) = \operatorname{code}(\# a_1, \dots, \# a_k) . $$ {#eq:onot-number}
Vậy $\operatorname{cons}(a, u)$ là số của biểu thức có $\omega^a$ đứng đầu, rồi đến các số hạng của $u$. Mỗi số $x \ge 1$ bằng $\operatorname{cons}(a, u)$ với đúng một cặp, và cả $a$ lẫn $u$ đều nhỏ hơn $x$ (@eq:rgm-pairing và chứng minh của @prop:prec-coding). Vậy mỗi số là số của đúng một biểu thức. Các số đầu tiên là

| Số | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Biểu thức | $0$ | $1$ | $\omega$ | $2$ | $\omega^\omega$ | $\omega + 1$ | $1 + \omega$ | $\omega^2$ | $\omega^\omega + 1$ | $\omega \cdot 2$ | $3$ | $\omega^{\omega^\omega}$ |

Số 6 không ứng với mã nào, vì các số mũ của $1 + \omega$ tăng. Gọi $\operatorname{Code}(x)$ là khẳng định rằng $x$ là số của một mã.

## PRA chứng minh những gì

::: proposition prop:onot-arithmetization (Các mã trong $\mathsf{PRA}$) {lean="none: Mathlib không có lý thuyết PRA"}
Các quan hệ $\operatorname{Code}(x)$ và $x \prec y$, chuẩn $N(x)$, các tổng $x \oplus y$ và $x \mathbin{\hat{+}} y$, lũy thừa $\hat\omega^x$ và phần tử $x[n]$, tất cả đều xét trên các số của các mã, là đệ quy nguyên thủy. Với các định nghĩa thích hợp của chúng, $\mathsf{PRA}$ chứng minh:

1. với mọi $x$ và $y$, đúng một trong ba khả năng $x \prec y$, $x = y$ và $y \prec x$ xảy ra; nếu $x \prec y$ và $y \prec z$ thì $x \prec z$; và không bao giờ có $x \prec 0$;
2. với mọi mã $x, y, z$: $x \oplus y$ là một mã, $x \oplus y = y \oplus x$, $(x \oplus y) \oplus z = x \oplus (y \oplus z)$, $x \oplus 0 = x$, và nếu $y \prec z$ thì $x \oplus y \prec x \oplus z$;
3. các luật sau đây với mọi mã $x, y, z$ và mọi $n$. Trước hết, $\hat\omega^x$, $x \mathbin{\hat{+}} y$ và $x[n]$ là các mã. Với lũy thừa, ta có $x \prec \hat\omega^x$, và nếu $x \prec y$ thì $\hat\omega^x \prec \hat\omega^y$. Với tổng thông thường, ta có $(x \mathbin{\hat{+}} y) \mathbin{\hat{+}} z = x \mathbin{\hat{+}} (y \mathbin{\hat{+}} z)$, và nếu $y \prec z$ thì $x \mathbin{\hat{+}} y \prec x \mathbin{\hat{+}} z$. Nếu $x, y \prec \hat\omega^z$ thì $x \oplus y \prec \hat\omega^z$. Nếu $x \ne 0$ thì $x[n] \prec x$. Nếu $x$ là mã giới hạn, $y \prec x$ và $N(y) \le n$, thì $y \prec x[n]$.
:::

Trong phần thứ nhất, $x$ và $y$ là các số bất kỳ. Các dấu mũ chỉ để phân biệt các phép toán trên các mã với tổng của các số, và sau mục này ta bỏ chúng đi.

::: proof
*Các định nghĩa.* Mỗi hàm được định nghĩa bằng đệ quy từ các số nhỏ hơn. Thứ tự có các phương trình sau:
$$ \begin{aligned} & \text{không có } x \prec 0, \qquad 0 \prec \operatorname{cons}(b, v), \\ & \operatorname{cons}(a, u) \prec \operatorname{cons}(b, v) \; \leftrightarrow \; a \prec b \, \vee \, (a = b \wedge u \prec v) . \end{aligned} $$ {#eq:onot-order-pra}
Đây là thứ tự của @def:onot-code: các số mũ đầu tiên quyết định nếu chúng khác nhau, còn nếu chúng trùng nhau thì phần còn lại quyết định. Vế phải hỏi về các cặp $(a, b)$ và $(u, v)$. Cả hai cặp đều có các thành phần nhỏ hơn cặp ở vế trái, và $\pi$ tăng ngặt theo mỗi đối số. Vậy chân trị tại $\pi(x, y)$ được tính từ các chân trị tại những số nhỏ hơn. Đây là một phép đệ quy theo toàn bộ giá trị trước, và kết quả vẫn là đệ quy nguyên thủy (@prop:prec-course-of-values). Lịch sử của nó được dựng bằng một phép đệ quy thông thường, và $\mathsf{PRA}$ chứng minh bằng quy nạp theo độ dài của lịch sử rằng mỗi phần tử của lịch sử là đúng. Vậy $\mathsf{PRA}$ chứng minh @eq:onot-order-pra.

Các định nghĩa khác có cùng dạng. Ta có $\operatorname{Code}(0)$, còn $\operatorname{Code}(\operatorname{cons}(a, u))$ nói rằng $a$ và $u$ là các mã, và rằng $u = 0$ hoặc phần tử đầu tiên của $u$ không lớn hơn $a$. Tiếp theo, $\hat\omega^x = \operatorname{cons}(x, 0)$, $x \oplus 0 = 0 \oplus x = x$, và
$$ \operatorname{cons}(a, u) \oplus \operatorname{cons}(b, v) = \begin{cases} \operatorname{cons}(b, \operatorname{cons}(a, u) \oplus v) & \text{nếu } a \prec b, \\ \operatorname{cons}(a, u \oplus \operatorname{cons}(b, v)) & \text{trong các trường hợp còn lại.} \end{cases} $$ {#eq:onot-merge}
Chuẩn thỏa mãn $N(\operatorname{cons}(a, u)) = 1 + N(a) + N(u)$. Tổng thông thường được định nghĩa theo @eq:onot-ordinary-sum bằng đệ quy theo $x$, còn $x[n]$ được định nghĩa theo @def:onot-fundamental-sequence bằng đệ quy theo $x$ với $n$ cố định.

*Thứ tự.* Trong $\mathsf{PRA}$ ta được dùng quy nạp cho các công thức có lượng từ bị chặn, kể cả ở dạng mạnh (@lem:hilp-indicator và phần viết sau nó). Gọi $A(k)$ là khẳng định rằng với mọi $x, y \le k$, đúng một trong ba khả năng $x \prec y$, $x = y$, $y \prec x$ xảy ra. Ta chứng minh $A(k)$ từ $A(j)$ với mọi $j < k$. Nếu $x = 0$ hoặc $y = 0$, hãy dùng dòng thứ nhất của @eq:onot-order-pra. Bây giờ giả sử $x = \operatorname{cons}(a, u)$ và $y = \operatorname{cons}(b, v)$. Cả bốn thành phần đều nhỏ hơn $k$. Theo giả thiết quy nạp, đúng một trong ba khả năng $a \prec b$, $a = b$, $b \prec a$ xảy ra. Trong trường hợp thứ nhất chỉ có $x \prec y$, và trong trường hợp thứ ba chỉ có $y \prec x$. Trong trường hợp thứ hai, đúng một trong ba khả năng $u \prec v$, $u = v$, $v \prec u$ xảy ra, và $x$ với $y$ có cùng quan hệ như $u$ với $v$.

Gọi $B(k)$ là khẳng định rằng với mọi $x, y, z \le k$, nếu $x \prec y$ và $y \prec z$ thì $x \prec z$. Ở đây $y$ và $z$ khác $0$, và với $x = 0$ khẳng định là hiển nhiên. Gọi $a, b, c$ là các phần tử đầu tiên của $x, y, z$, và gọi $u, v, w$ là các phần còn lại. Khi đó $a \prec b$ hoặc $a = b$, và $b \prec c$ hoặc $b = c$. Nếu có ít nhất một dấu $\prec$ thì giả thiết quy nạp cho ta $a \prec c$, và do đó $x \prec z$. Nếu $a = b = c$ thì $u \prec v$ và $v \prec w$. Giả thiết quy nạp cho ta $u \prec w$, và ta lại có $x \prec z$.

*Tổng tự nhiên.* Ta đi theo @sec:onot-natural-sum. Gọi $m(x, e)$ là số lần $e$ xuất hiện làm phần tử của $x$: $m(0, e) = 0$, còn $m(\operatorname{cons}(a, u), e)$ là $m(u, e) + 1$ nếu $a = e$, và là $m(u, e)$ nếu không. Bằng quy nạp theo một cận cho tổng của các số $x$ và $y$, từ @eq:onot-merge ta được
$$ m(x \oplus y, e) = m(x, e) + m(y, e) . $$ {#eq:onot-count-pra}
Cũng phép quy nạp ấy chỉ ra rằng $x \oplus y$ là một mã nếu $x$ và $y$ là các mã: phần tử đầu tiên của $x \oplus y$ là một trong hai phần tử đầu tiên, và nó không nhỏ hơn phần tử kia. Tiếp theo, nếu $x = \operatorname{cons}(a, u)$ là một mã và $a \prec f$ thì $m(x, f) = 0$. Đây là một phép quy nạp theo $x$, vì $u = 0$, hoặc phần tử đầu tiên của $u$ không lớn hơn $a$ nên nó nhỏ hơn $f$.

Bây giờ ta xét @lem:onot-count. Với các mã $x$ và $y$, gọi $E(x, y)$ là khẳng định rằng có một $e \le y$ sao cho $m(x, e) < m(y, e)$ và $m(x, f) = m(y, f)$ với mọi $f \le x + y$ thỏa mãn $e \prec f$. Cận cho $f$ không làm mất gì, vì một phần tử của $x$ nhỏ hơn $x$. Ta khẳng định rằng $x \prec y$ kéo theo $E(x, y)$. Ta dùng quy nạp theo một cận cho $x$ và $y$. Với $x = 0$, lấy $e$ là phần tử đầu tiên của $y$. Với $x = \operatorname{cons}(a, u)$ và $y = \operatorname{cons}(b, v)$ có $a \prec b$, lấy $e = b$: cả $b$ lẫn mọi $f$ lớn hơn $b$ đều không xuất hiện trong $x$, và không có $f$ nào lớn hơn $b$ xuất hiện trong $y$. Với $a = b$ và $u \prec v$, lấy số $e$ ứng với $u$ và $v$. Thêm một phần tử $a$ ở cả hai bên thì không có gì thay đổi.

Ngược lại, $E(x, y)$ kéo theo $x \prec y$. Theo phần thứ nhất của mệnh đề, chỉ cần loại trừ $x = y$ và $y \prec x$. Nếu $x = y$ thì mọi số đếm bằng nhau. Nếu $y \prec x$ thì $E(y, x)$ đúng với một số $e'$ nào đó. Nếu $e = e'$ thì trong hai số đếm, số này nhỏ hơn số kia và ngược lại. Nếu $e \prec e'$ thì các số đếm tại $e'$ bằng nhau theo $E(x, y)$, và chúng khác nhau theo $E(y, x)$. Trường hợp $e' \prec e$ cũng như vậy.

Vậy hai mã có các số đếm bằng nhau thì bằng nhau, vì nếu không, một trong hai mã nhỏ hơn mã kia và có một số đếm khác nhau. Cùng với @eq:onot-count-pra, các luật trong phần 2 suy ra từ các luật của các số, như trong chứng minh của @prop:onot-natural-sum.

*Các phép toán khác.* Đây là những phép quy nạp ngắn cùng loại. Để chứng minh $x \prec \hat\omega^x$, ta viết $x = \operatorname{cons}(a, u)$. Theo giả thiết quy nạp, ta có $a \prec \operatorname{cons}(a, 0)$, và $\operatorname{cons}(a, 0)$ bằng $x$ hoặc nhỏ hơn $x$. Vậy $a \prec x$, và khi đó $\operatorname{cons}(a, u) \prec \operatorname{cons}(x, 0)$. Luật $\hat\omega^x \prec \hat\omega^y$ là một trường hợp của @eq:onot-order-pra. Cũng phương trình ấy cho thấy rằng một mã nhỏ hơn $\hat\omega^z$ khi và chỉ khi nó bằng $0$ hoặc phần tử đầu tiên của nó nhỏ hơn $z$, và điều này cho ta luật với $x, y \prec \hat\omega^z$. Các luật của $\hat{+}$ là những phép quy nạp theo $x$, theo các trường hợp của @eq:onot-ordinary-sum. Với các khẳng định cuối, tức là $x[n] \prec x$ và phần 2 của @lem:onot-norm-step, các chứng minh trong @sec:onot-fundamental là những phép quy nạp với $n$ cố định, và mọi mã trong đó bị chặn bởi $x$ và $y$. Vậy $\mathsf{PRA}$ thực hiện được các chứng minh này.
:::

Với hai mã cho trước, ta còn có nhiều hơn: nếu $a < b$ đúng thì $\mathsf{PRA}$ chứng minh công thức đóng $\overline{\# a} \prec \overline{\# b}$, theo @lem:hilp-computes. Còn mệnh đề trên nói về mọi mã cùng một lúc.

Phần 3 của @lem:onot-norm-step không có trong danh sách. Chứng minh của chúng tôi đã dùng việc các mã được sắp thứ tự tốt. Với một đường đi dùng một số cố định $n$ thì không cần điều này. Hãy đọc $\omega$ là số $n + 2$ trong mỗi mã. Khi đó mỗi mã có giá trị là một số, và mỗi bước với số $n$ làm cho giá trị này nhỏ đi. Lý thuyết $\mathsf{PRA}$ thực hiện được lập luận này. Phương pháp này không dùng được cho mọi dãy giảm các mã, chẳng hạn khi số ấy có thể thay đổi ở mỗi bước.

## Nói rằng thứ tự này là một thứ tự tốt

Định nghĩa của thứ tự tốt dùng mọi tập con. Không công thức nào của số học có lượng từ trên các tập con, nên một lý thuyết về các số chỉ có thể nói một điều yếu hơn. Có hai cách thường dùng. Cách thứ nhất là quy nạp dọc theo thứ tự này, mỗi lần cho một công thức.

::: definition def:onot-ti-schema (Quy nạp siêu hạn cho các công thức) {lean="none: Mathlib không có lý thuyết PRA"}
Cho $T$ là một lý thuyết chứa $\mathsf{PRA}$, và cho $A(x)$ là một công thức của $T$, có thể có thêm các biến tự do khác. Trong định nghĩa này, các lượng từ $\forall x$ và $\forall y$ chạy trên các mã, và một công thức của $\mathsf{PRA}$ đại diện cho bản dịch của nó sang $T$. Ta đặt
$$ \begin{aligned} \mathrm{Prog}(A) \; &= \; \forall x \, \bigl( \forall y \, (y \prec x \rightarrow A(y)) \rightarrow A(x) \bigr) , \\ \mathrm{TI}(\alpha, A) \; &= \; \mathrm{Prog}(A) \rightarrow \forall x \, (x \prec \alpha \rightarrow A(x)) . \end{aligned} $$ {#eq:onot-ti}
Nói bằng lời, $\mathrm{Prog}(A)$ nói rằng $A$ là *lũy tiến*: nó đúng với một mã nếu nó đúng với mọi mã nhỏ hơn. Với $\alpha = \varepsilon_0$, bỏ điều kiện $x \prec \alpha$. **Lược đồ quy nạp siêu hạn** đến $\alpha$ trong $T$ là tập tất cả các công thức $\mathrm{TI}(\alpha, A)$, mỗi công thức $A$ của $T$ cho một công thức như vậy.
:::

Mỗi câu trong số này đúng với các số tự nhiên. Nếu $A$ lũy tiến và không đúng với một mã nào đó, hãy lấy mã nhỏ nhất mà $A$ không đúng (@thm:onot-order-type). Khi đó $A$ đúng với mọi mã nhỏ hơn, và ta có mâu thuẫn. Câu hỏi là một lý thuyết chứng minh được những câu nào trong số này.

::: example ex:onot-ti-omega (Quy nạp siêu hạn đến $\omega$)
Lý thuyết $\mathsf{PRA}$ chứng minh $\mathrm{TI}(\omega, A)$ với mỗi công thức $A$ không có lượng từ. Đặt $c(0) = 0$ và $c(i + 1) = \operatorname{cons}(0, c(i))$. Vậy $c(i)$ là số của mã $i$, và $\mathsf{PRA}$ chứng minh rằng các mã $x \prec \omega$ là các giá trị $c(i)$, và rằng $c(j) \prec c(i)$ tương đương với $j < i$. Giả sử $\mathrm{Prog}(A)$. Gọi $B(i)$ là $\forall j < i \; A(c(j))$. Công thức này chỉ có một lượng từ bị chặn. Trước hết, $B(0)$ đúng. Nếu $B(i)$ đúng thì $A$ đúng với mọi mã nhỏ hơn $c(i)$, nên $A(c(i))$ đúng, và $B(i + 1)$ cũng đúng. Bằng quy nạp, $B(i)$ đúng với mọi $i$. Trong $\mathsf{PA}$, cùng chứng minh đó dùng được cho mọi công thức $A$, vì $\mathsf{PA}$ có quy nạp cho $B$.
:::

Cách thứ hai nói về các dãy. Nó xét những dãy được cho bởi một ký hiệu hàm.

::: definition def:onot-descent (Nguyên lý giảm) {lean="none: Mathlib không có lý thuyết PRA"}
Cho $f(\vec z, i)$ là một ký hiệu hàm của $\mathsf{PRA}$. *Nguyên lý giảm* cho $f$ là câu
$$ \forall \vec z \; \exists i \; \neg \bigl( \operatorname{Code}(f(\vec z, i)) \wedge \operatorname{Code}(f(\vec z, i + 1)) \wedge f(\vec z, i + 1) \prec f(\vec z, i) \bigr) . $$ {#eq:onot-descent}
:::

Vậy không có dãy $f(\vec z, 0), f(\vec z, 1), \dots$ nào là một dãy các mã giảm mãi mãi. Các câu này cũng đúng. Cách thứ nhất kéo theo cách thứ hai.

::: lemma lem:onot-ti-descent (Quy nạp cho ta nguyên lý giảm) {lean="none: Mathlib không có lý thuyết PRA"}
Cho $T$ là một lý thuyết chứa $\mathsf{PRA}$. Với mỗi $f$ có một công thức $D(x)$ sao cho $T$ với tiên đề $\mathrm{TI}(\varepsilon_0, D)$ chứng minh nguyên lý giảm cho $f$.
:::

::: proof
Viết $f(i)$ thay cho $f(\vec z, i)$, và gọi $G(j)$ là công thức đứng sau $\exists i$ trong @eq:onot-descent, với $j$ thay cho $i$: dãy không giảm tại $j$. Gọi $D(x)$ là $\forall i \, ( f(i) = x \rightarrow \exists j \ge i \; G(j) )$. Ta chỉ ra rằng $D$ lũy tiến. Cho $x$ là một mã, giả sử $D(y)$ đúng với mọi $y \prec x$, và giả sử $f(i) = x$. Nếu $G(i)$ đúng, lấy $j = i$. Nếu không, $f(i + 1)$ là một mã nhỏ hơn $x$. Vậy $D(f(i + 1))$ đúng, và nó cho ta một $j \ge i + 1$ có $G(j)$. Theo $\mathrm{TI}(\varepsilon_0, D)$, công thức $D$ đúng với mọi mã. Nếu $f(0)$ là một mã thì $D(f(0))$ cho ta một $j$ có $G(j)$. Nếu $f(0)$ không phải là mã thì $G(0)$ đúng.
:::

Bây giờ có ba mệnh đề về các mã, và ta không được lẫn lộn chúng.

- *Thứ tự này là một thứ tự tốt.* Đây là @thm:onot-order-type. Mệnh đề này nói về mọi tập các mã, và nó là một định lý của lý thuyết tập hợp.
- *Quy nạp siêu hạn cho các công thức của $T$.* Đây là một lược đồ. Một lý thuyết có thể chứng minh một số câu của lược đồ và không chứng minh các câu khác.
- *Nguyên lý giảm.* Nguyên lý này chỉ nói về các dãy có một định nghĩa đệ quy nguyên thủy, mỗi $f$ một câu.

Chương 4 chứng minh hai kết quả về chúng. Số học Peano chứng minh $\mathrm{TI}(\alpha, A)$ với mỗi mã $\alpha$ và mỗi công thức $A$. Nếu phi mâu thuẫn, nó không chứng minh được hết các câu $\mathrm{TI}(\varepsilon_0, A)$. Và có một hàm $f$ với tính chất sau: $\mathsf{PRA}$ cùng với nguyên lý giảm cho $f$ chứng minh rằng $\mathsf{PA}$ phi mâu thuẫn. Vậy theo @thm:hilp-second, nếu $\mathsf{PA}$ phi mâu thuẫn thì nó không chứng minh nguyên lý giảm này, và $\mathsf{PRA}$ cũng không.

::: check chk:onot-arithmetic

1. Biểu thức nào có số 12, nếu $12 = 1 + \pi(3, 1)$? Hãy dùng bảng.
2. Công thức $B(k)$ có những lượng từ bị chặn nào, và vì sao $\mathsf{PRA}$ cho phép chúng?
3. Công thức $D(x)$ trong chứng minh của @lem:onot-ti-descent có được phép dùng trong quy nạp của $\mathsf{PRA}$ không?
4. Giả sử $\mathsf{PA}$ chứng minh $\mathrm{TI}(\alpha, A)$ với mỗi $\alpha < \varepsilon_0$. Vì sao từ đó không suy ra rằng nó chứng minh $\mathrm{TI}(\varepsilon_0, A)$?
:::
