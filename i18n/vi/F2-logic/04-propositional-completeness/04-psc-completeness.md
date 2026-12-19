---
title: Định lý đầy đủ
source: content/F2-logic/04-propositional-completeness/04-psc-completeness.md
source_hash: "27c74112"
translator: agent
reviewed_by: ""
---

Bây giờ ta đọc ra một phép gán từ một tập phi mâu thuẫn tối đại, và chứng minh rằng nó làm đúng chính xác các công thức của tập đó. Cùng với bổ đề Lindenbaum, điều này chứng minh rằng mỗi tập phi mâu thuẫn đều thỏa được, và tính đầy đủ suy ra theo @prop:psc-completeness-form.

## Bổ đề chân trị

Cho $\Gamma^*$ là một tập phi mâu thuẫn tối đại. Định nghĩa phép gán $v$ trên mọi biến bởi
$$ v(p) = \begin{cases} 1 & \text{nếu } p \in \Gamma^*, \\ 0 & \text{nếu } p \notin \Gamma^*. \end{cases} $$
Định nghĩa chỉ nhìn vào các biến. Bổ đề tiếp theo nói rằng các công thức theo sau.

::: lemma lem:psc-truth-lemma (Bổ đề chân trị)
Cho $\Gamma^*$ là một tập phi mâu thuẫn tối đại và $v$ là phép gán ở trên. Với mỗi công thức $\varphi$: $\overline{v}(\varphi) = 1$ khi và chỉ khi $\varphi \in \Gamma^*$.
:::

::: proof
Bằng quy nạp theo công thức (@thm:plf-induction-formulas). Như trong @sec:psc-soundness, $\neg \psi$ thay cho $\psi \to \bot$ và $\psi \leftrightarrow \chi$ thay cho một phép hội của hai phép kéo theo, nên ta xét các biến, $\bot$, $\wedge$, $\vee$ và $\to$. Ta dùng các phần của @prop:psc-maximal-properties.

1. Với một biến $p$, khẳng định chính là định nghĩa của $v$.
2. $\overline{v}(\bot) = 0$, và $\bot \notin \Gamma^*$ theo phần 2.
3. $\overline{v}(\psi \wedge \chi) = 1$ khi và chỉ khi $\overline{v}(\psi) = 1$ và $\overline{v}(\chi) = 1$. Theo giả thiết quy nạp, điều này đúng khi và chỉ khi $\psi \in \Gamma^*$ và $\chi \in \Gamma^*$, và theo phần 4 điều đó đúng khi và chỉ khi $\psi \wedge \chi \in \Gamma^*$.
4. $\overline{v}(\psi \vee \chi) = 1$ khi và chỉ khi $\overline{v}(\psi) = 1$ hoặc $\overline{v}(\chi) = 1$, khi và chỉ khi $\psi \in \Gamma^*$ hoặc $\chi \in \Gamma^*$, khi và chỉ khi $\psi \vee \chi \in \Gamma^*$ theo phần 5.
5. $\overline{v}(\psi \to \chi) = 1$ khi và chỉ khi $\overline{v}(\psi) = 0$ hoặc $\overline{v}(\chi) = 1$, khi và chỉ khi $\psi \notin \Gamma^*$ hoặc $\chi \in \Gamma^*$, khi và chỉ khi $\psi \to \chi \in \Gamma^*$ theo phần 6.
:::

::: lean lem:psc-truth-lemma
:::

Bổ đề chân trị là nơi các phép suy dẫn và chân trị gặp nhau. Mỗi phần của @prop:psc-maximal-properties được chứng minh bằng các quy tắc của một phép nối, và mỗi trường hợp của phép quy nạp dùng bảng chân trị của cùng phép nối đó. @fig:psc-truth-lemma theo dõi phép quy nạp trên một công thức.

::: figure fig:psc-truth-lemma {fig=f2-psc-truth-lemma width=0.8}
Bổ đề chân trị trên cây cấu tạo của $(p \wedge \neg q) \to (q \vee r)$, với một tập phi mâu thuẫn tối đại $\Gamma^*$ có $p \in \Gamma^*$, $q \notin \Gamma^*$ và $r \notin \Gamma^*$. Các lá nhận giá trị từ $v$. Mỗi nút phía trên chúng nằm trong $\Gamma^*$ (được đánh dấu) đúng khi giá trị của nó là $1$, theo phần của @prop:psc-maximal-properties cho phép nối của nút. Gốc không nằm trong $\Gamma^*$, và giá trị của nó là $0$.
:::

## Tính đầy đủ

::: theorem thm:psc-completeness (Tính đầy đủ)
1. Mỗi tập công thức phi mâu thuẫn đều thỏa được.
2. Với mỗi tập công thức $\Gamma$ và mỗi công thức $\varphi$: nếu $\Gamma \models \varphi$ thì $\Gamma \vdash \varphi$.
:::

::: proof
1. Cho $\Gamma$ phi mâu thuẫn. Theo bổ đề Lindenbaum (@thm:psc-lindenbaum), $\Gamma \subseteq \Gamma^*$ với một tập phi mâu thuẫn tối đại $\Gamma^*$. Cho $v$ là phép gán được định nghĩa từ $\Gamma^*$. Theo @lem:psc-truth-lemma, $\overline{v}(\varphi) = 1$ với mỗi $\varphi \in \Gamma^*$, và nói riêng với mỗi $\varphi \in \Gamma$. Vậy $v$ thỏa $\Gamma$.
2. Điều này suy ra từ phần 1 theo @prop:psc-consistent-iff và @prop:psc-completeness-form.
:::

::: lean thm:psc-completeness
:::

**Định lý đầy đủ** cùng với định lý đúng đắn cho sự trùng nhau mà chương này đặt ra để chứng minh.

::: corollary cor:psc-strong-completeness (Tính đúng đắn và tính đầy đủ)
Với mỗi tập công thức $\Gamma$ và mỗi công thức $\varphi$, $\Gamma \vdash \varphi$ khi và chỉ khi $\Gamma \models \varphi$. Một tập công thức là phi mâu thuẫn khi và chỉ khi nó thỏa được. Nói riêng, $\vdash \varphi$ khi và chỉ khi $\varphi$ là một hằng đúng.
:::

::: proof
Khẳng định thứ nhất là @thm:psc-soundness cùng với phần 2 của @thm:psc-completeness. Khẳng định thứ hai là @cor:psc-satisfiable-consistent cùng với phần 1 của @thm:psc-completeness. Khẳng định cuối là trường hợp $\Gamma = \varnothing$, vì $\models \varphi$ nói rằng $\varphi$ là một hằng đúng.
:::

::: lean cor:psc-strong-completeness
:::

Trường hợp $\Gamma = \varnothing$ được gọi là *tính đầy đủ yếu*. Dạng cho mỗi tập $\Gamma$, kể cả tập vô hạn, là *tính đầy đủ mạnh*, và đó là dạng cho ta tính compact trong @sec:psc-compactness. Năm 1921 E. Post đã chứng minh rằng các công thức chứng minh được của một hệ tiên đề cho logic mệnh đề chính là các hằng đúng [@post1921].

Chứng minh tính đầy đủ không tạo ra một phép suy dẫn. Nó chỉ ra rằng nếu không có phép suy dẫn nào của $\varphi$ từ $\Gamma$ thì có một phản mô hình, và như vậy nó chỉ ra rằng một phép suy dẫn tồn tại mà không tìm ra nó. Với một hằng đúng $\varphi$ có $n$ biến, có thể tìm một phép suy dẫn bằng một cách dựng trực tiếp đi theo $2^n$ hàng của bảng (@exr:psc-rows). Cũng có một phương pháp thô luôn dùng được với một $\Gamma$ hữu hạn. Liệt kê mọi phép suy dẫn theo thứ tự kích thước, và kiểm tra từng cái bằng @alg:pnd-check cho tới khi có một cái suy dẫn $\varphi$ từ $\Gamma$. Theo tính đầy đủ, việc tìm kiếm kết thúc khi $\Gamma \models \varphi$.

## Quyết định tính suy dẫn được

::: corollary cor:psc-decidable (Tính suy dẫn được là quyết định được)
Có một thuật toán quyết định, với một tập hữu hạn $\Gamma$ các công thức và một công thức $\varphi$, liệu $\Gamma \vdash \varphi$ hay không.
:::

::: proof
Theo @cor:psc-strong-completeness, $\Gamma \vdash \varphi$ đúng khi và chỉ khi $\Gamma \models \varphi$. Bảng chân trị của các công thức của $\Gamma$ và $\varphi$ quyết định $\Gamma \models \varphi$ (@alg:plf-truth-table): kiểm tra hữu hạn hàng trên các biến của $\Gamma$ và $\varphi$.
:::

::: lean cor:psc-decidable
:::

Điều này trả lời một câu hỏi mà Chương 3 không thể trả lời từ các quy tắc. Việc tìm một phép suy dẫn có thể chạy mãi khi không có phép suy dẫn nào. Việc tìm một phản mô hình dừng sau $2^n$ hàng. Hai cuộc tìm kiếm cùng nhau quyết định câu hỏi, và tự bảng cũng làm được điều đó. Chương trình `Countermodel` của @sec:psc-soundness cho cùng câu trả lời nhanh hơn trên nhiều đầu vào. Theo cùng cách, tính phi mâu thuẫn của một tập hữu hạn là quyết định được: $\Gamma$ phi mâu thuẫn đúng khi phép hội các công thức của nó thỏa được.

Thời gian của bảng là mũ theo số biến. Chưa ai biết thuật toán nào quyết định tính suy dẫn được trong thời gian đa thức. Câu hỏi $\vdash \varphi$ hỏi $\varphi$ có là hằng đúng không, tức là $\neg \varphi$ có không thỏa được không. Đây là bài toán SAT của Chương 2 với câu trả lời đảo ngược.

::: check chk:psc-completeness
1. Cho $\Gamma^*$ chứa $p$, $\neg q$ và $r$. Nó có chứa $(p \to q) \vee r$ không? Trả lời bằng bổ đề chân trị, không dùng phép suy dẫn nào.
2. Trường hợp $\to$ của bổ đề chân trị dùng phần nào của @prop:psc-maximal-properties? Phần đó đã dùng các quy tắc nào của suy diễn tự nhiên?
3. Theo @cor:psc-strong-completeness, $p \to (q \to p)$ có suy dẫn được không? $(p \to q) \to p$ thì sao?
:::
