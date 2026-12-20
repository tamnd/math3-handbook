---
title: Các dạng yếu và cái giá của tiên đề chọn
source: content/F3-set-theory/07-axiom-of-choice/06-cho-weak-forms.md
source_hash: "df487619"
translator: agent
reviewed_by: ""
---

Nhiều chứng minh trong giải tích thực hiện đếm được lần chọn, mỗi lần cho một số tự nhiên. Chúng không cần tiên đề chọn đầy đủ. Mục này đặt tên cho hai tiên đề yếu hơn, phát biểu mỗi tiên đề chứng minh được gì, và đưa ra các sự kiện về tính độc lập của tiên đề chọn.

::: definition def:cho-countable-choice (Tiên đề chọn đếm được)
**Tiên đề chọn đếm được**, $\mathsf{CC}$, nói rằng mỗi tập đếm được gồm các tập khác rỗng có một hàm chọn.
:::

::: lean def:cho-countable-choice
:::

::: definition def:cho-dependent-choice (Tiên đề chọn phụ thuộc)
**Tiên đề chọn phụ thuộc**, $\mathsf{DC}$, nói rằng: cho $R$ là một quan hệ trên một tập khác rỗng $A$ sao cho với mỗi $x \in A$ có $y \in A$ với $x \mathrel{R} y$. Khi đó có một dãy $(x_n)_{n \in \omega}$ trong $A$ với $x_n \mathrel{R} x_{n+1}$ cho mỗi $n$.
:::

::: lean def:cho-dependent-choice
:::

Trong tiên đề chọn phụ thuộc, mỗi lần chọn có thể phụ thuộc vào lần chọn trước, như trong một cuộc đi dọc theo $R$. Tiên đề chọn kéo theo $\mathsf{DC}$: lấy một hàm chọn $g$ cho các tập con khác rỗng của $A$, và định nghĩa $x_0 = g(A)$ và $x_{n+1} = g(\{y : x_n \mathrel{R} y\})$ bằng đệ quy trên $\omega$. Đến lượt mình, $\mathsf{DC}$ kéo theo $\mathsf{CC}$ (@exr:cho-dc-cc). @fig:cho-weak-forms cho thấy ba tiên đề và một mệnh đề mà mỗi tiên đề chứng minh được.

::: figure fig:cho-weak-forms {fig=f3-cho-weak-forms width=0.8}
Tiên đề chọn kéo theo tiên đề chọn phụ thuộc, và tiên đề chọn phụ thuộc kéo theo tiên đề chọn đếm được. Bên cạnh mỗi tiên đề là một mệnh đề mà nó chứng minh được: tiên đề đầy đủ cho các thứ tự tốt, bổ đề Zorn và các cơ sở; tiên đề chọn phụ thuộc cho phép kiểm tra tính bị chặn dưới tốt bằng dãy; tiên đề chọn đếm được cho các hợp đếm được.
:::

## Hợp đếm được

F1, Chương 10 đã chứng minh rằng một hợp đếm được các tập đếm được là đếm được (@prop:card-countable-union). Chứng minh chọn một phép liệt kê cho mỗi tập, và vì thế nó thực hiện đếm được lần chọn.

::: proposition prop:cho-countable-union (Hợp đếm được với tiên đề chọn đếm được)
Giả sử $\mathsf{CC}$. Cho $(A_n)_{n \in \omega}$ là các tập đếm được. Khi đó $\bigcup_n A_n$ đếm được.
:::

::: proof
Ta có thể bỏ đi các tập rỗng. Với mỗi $n$, tập $E_n$ các toàn ánh từ $\omega$ lên $A_n$ khác rỗng, vì $A_n$ đếm được và khác rỗng. Theo $\mathsf{CC}$, có một hàm chọn, nó cho một toàn ánh $f_n \in E_n$ với mỗi $n$. Ánh xạ $(n, k) \mapsto f_n(k)$ là một toàn ánh từ $\omega \times \omega$ lên hợp. Hợp thành với nghịch đảo của hàm ghép cặp Cantor (@alg:crd-cantor-pairing), nó cho một toàn ánh $s$ từ $\omega$ lên hợp. Khi đó $x \mapsto \min s^{-1}[\{x\}]$ là một đơn ánh từ hợp vào $\omega$, không cần thêm lần chọn nào.
:::

::: lean prop:cho-countable-union
:::

@fig:cho-countable-union cho thấy lưới của chứng minh. Đếm được phép liệt kê $f_n$ chính là đếm được lần chọn. Không có chúng, ZF không làm được chứng minh này: Chương 6 đã ghi nhận rằng ZF không chứng minh được mệnh đề này, nếu ZF phi mâu thuẫn [@jech2003].

::: figure fig:cho-countable-union {fig=f3-cho-countable-union width=0.6}
Chứng minh của @prop:cho-countable-union. Hàng $n$ liệt kê $A_n$ theo phép liệt kê $f_n$ mà tiên đề chọn đếm được chọn ra. Đường đi liệt kê hợp theo từng đường chéo, theo thứ tự của hàm ghép cặp Cantor.
:::

## Dãy giảm

Chương 4 đã chứng minh rằng một quan hệ bị chặn dưới tốt không có dãy giảm vô hạn nào, và nói rằng chiều ngược lại cần một nguyên lý chọn (@def:tfr-well-founded, @exr:tfr-descending). Nguyên lý đó là tiên đề chọn phụ thuộc.

::: proposition prop:cho-descending (Quan hệ bị chặn dưới tốt và dãy giảm)
Giả sử $\mathsf{DC}$. Một quan hệ $R$ trên một tập $A$ là bị chặn dưới tốt khi và chỉ khi không có dãy $(x_n)$ nào trong $A$ với $x_{n+1} \mathrel{R} x_n$ cho mỗi $n$.
:::

::: proof
Nếu $R$ bị chặn dưới tốt, tập các số hạng của một dãy như thế sẽ không có phần tử tối tiểu, nên không có dãy như thế. Ngược lại, giả sử $R$ không bị chặn dưới tốt. Khi đó có một $S \subseteq A$ khác rỗng không có phần tử tối tiểu: với mỗi $x \in S$ có $y \in S$ với $y \mathrel{R} x$. Áp dụng $\mathsf{DC}$ cho $S$ và quan hệ $x \mathrel{R'} y$ khi và chỉ khi $y \mathrel{R} x$. Nó cho một dãy với $x_{n+1} \mathrel{R} x_n$ cho mỗi $n$.
:::

::: lean prop:cho-descending
:::

## Tính độc lập của tiên đề chọn

Tiên đề chọn là một định lý của ZF, hay phủ định của nó là một định lý? Không phải cả hai, nếu ZF phi mâu thuẫn. Năm 1938, Gödel chỉ ra rằng ZF không bác bỏ được tiên đề chọn: nếu ZF phi mâu thuẫn thì ZFC cũng vậy [@godel1938]. Cohen phát minh ra forcing vào năm 1963, và dùng nó để chỉ ra rằng ZF cũng không chứng minh được tiên đề chọn, nếu ZF phi mâu thuẫn [@cohen1963]. F9 kể câu chuyện về forcing.

Tiên đề chọn có những hệ quả trông kỳ lạ. Với tiên đề chọn, năm 1924 Banach và Tarski đã chứng minh rằng một quả cầu đặc trong không gian có thể được cắt thành hữu hạn mảnh mà các chuyển động cứng ghép lại thành hai quả cầu cùng kích thước [@banachtarski1924]. Các mảnh này không phải là tập đo được, nên chúng không có thể tích, và kết quả không mâu thuẫn với độ đo thể tích. Nhiều định lý của đại số và giải tích dùng tiên đề chọn. Cuốn sách của Moore kể lịch sử của cuộc tranh luận [@moore1982].

::: check chk:cho-weak-forms
1. Mỗi chứng minh sau cần dạng nào của tiên đề chọn? Thứ nhất, việc chọn một điểm từ mỗi tập trong $n$ tập khác rỗng. Thứ hai, một dãy $x_n \in A_n$ cho các tập khác rỗng $A_n$. Thứ ba, một dãy $x_0 > x_1 > \dots$ trong một tập không có phần tử tối tiểu.
2. Cho $A_n = \{2n, 2n + 1\}$. Chứng minh rằng $\bigcup A_n$ đếm được có cần $\mathsf{CC}$ không?
3. Cho $A_n$ là tập hai căn bậc hai của $n + 2$ trong $\mathbb{R}$. Hãy đưa ra một hàm chọn cho họ $(A_n)$ mà không cần tiên đề nào.
:::
