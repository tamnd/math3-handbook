---
title: Tập phi mâu thuẫn tối đại
source: content/F2-logic/04-propositional-completeness/03-psc-maximal.md
source_hash: "91272d2f"
translator: agent
reviewed_by: ""
---

Một phép gán quyết định mỗi công thức. Trong mục này ta tìm các tập công thức làm được điều tương tự: chúng phi mâu thuẫn, và chứa $\varphi$ hoặc $\neg \varphi$ với mỗi $\varphi$. Một tập như thế hành xử giống tập các công thức đúng dưới một phép gán, và bổ đề Lindenbaum nói rằng mỗi tập phi mâu thuẫn là một phần của một tập như thế.

## Tập phi mâu thuẫn tối đại

::: definition def:psc-maximal-consistent (Tập phi mâu thuẫn tối đại)
Một tập công thức $\Gamma$ là một **tập phi mâu thuẫn tối đại** nếu $\Gamma$ phi mâu thuẫn và, với mỗi công thức $\varphi \notin \Gamma$, tập $\Gamma \cup \{\varphi\}$ là mâu thuẫn.
:::

::: lean def:psc-maximal-consistent
:::

Vậy không thể thêm công thức nào vào $\Gamma$ mà không mất tính phi mâu thuẫn. Một ví dụ đến từ một phép gán. Cho $v$ là một phép gán, và cho $\Gamma_v$ là tập các công thức $\varphi$ với $\overline{v}(\varphi) = 1$. Khi đó $\Gamma_v$ phi mâu thuẫn theo @cor:psc-satisfiable-consistent, vì $v$ thỏa nó. Nếu $\varphi \notin \Gamma_v$ thì $\overline{v}(\neg \varphi) = 1$, nên $\neg \varphi \in \Gamma_v$, và $\Gamma_v \cup \{\varphi\}$ chứa $\varphi$ và $\neg \varphi$, hai công thức suy dẫn được $\bot$. Vậy $\Gamma_v$ là phi mâu thuẫn tối đại. Bổ đề chân trị của @sec:psc-completeness chỉ ra rằng mỗi tập phi mâu thuẫn tối đại đều có dạng này (@exr:psc-maximal-is-assignment).

::: proposition prop:psc-maximal-properties (Các tính chất của tập phi mâu thuẫn tối đại)
Cho $\Gamma$ là một tập phi mâu thuẫn tối đại. Với mọi công thức $\varphi$ và $\psi$:

1. nếu $\Gamma \vdash \varphi$ thì $\varphi \in \Gamma$;
2. $\bot \notin \Gamma$;
3. đúng một trong hai công thức $\varphi$ và $\neg \varphi$ nằm trong $\Gamma$;
4. $\varphi \wedge \psi \in \Gamma$ khi và chỉ khi $\varphi \in \Gamma$ và $\psi \in \Gamma$;
5. $\varphi \vee \psi \in \Gamma$ khi và chỉ khi $\varphi \in \Gamma$ hoặc $\psi \in \Gamma$;
6. $\varphi \to \psi \in \Gamma$ khi và chỉ khi $\varphi \notin \Gamma$ hoặc $\psi \in \Gamma$.
:::

::: proof
1. Giả sử $\Gamma \vdash \varphi$ và $\varphi \notin \Gamma$. Khi đó $\Gamma \cup \{\varphi\} \vdash \bot$ theo tính tối đại, và phép cắt (@prop:pnd-cut) cho $\Gamma \vdash \bot$, trái với tính phi mâu thuẫn.
2. Nếu $\bot \in \Gamma$ thì $\Gamma \vdash \bot$.
3. Không thể cả hai: $\varphi$ và $\neg \varphi$ suy dẫn được $\bot$ nhờ ${\to}\mathrm{E}$. Ít nhất một: nếu $\varphi \notin \Gamma$ thì $\Gamma \cup \{\varphi\}$ là mâu thuẫn, nên $\Gamma \vdash \neg \varphi$ theo phần 3 của @prop:psc-consistent-iff, và $\neg \varphi \in \Gamma$ theo phần 1.
4. Nếu $\varphi \wedge \psi \in \Gamma$ thì ${\wedge}\mathrm{E}$ cho $\Gamma \vdash \varphi$ và $\Gamma \vdash \psi$, và phần 1 đặt cả hai vào $\Gamma$. Ngược lại, ${\wedge}\mathrm{I}$ cho $\Gamma \vdash \varphi \wedge \psi$.
5. Nếu $\varphi \in \Gamma$ hoặc $\psi \in \Gamma$ thì ${\vee}\mathrm{I}$ cho $\Gamma \vdash \varphi \vee \psi$. Ngược lại, cho $\varphi \vee \psi \in \Gamma$, và giả sử $\varphi \notin \Gamma$ và $\psi \notin \Gamma$. Theo phần 3, $\neg \varphi \in \Gamma$ và $\neg \psi \in \Gamma$. Áp dụng ${\vee}\mathrm{E}$ cho $\varphi \vee \psi$: trong trường hợp $[\varphi]^1$, ${\to}\mathrm{E}$ với $\neg \varphi$ cho $\bot$, và trong trường hợp $[\psi]^2$, ${\to}\mathrm{E}$ với $\neg \psi$ cho $\bot$. Vậy $\Gamma \vdash \bot$, điều này sai.
6. Nếu $\psi \in \Gamma$ thì ${\to}\mathrm{I}$ không rút bỏ lá nào cho $\Gamma \vdash \varphi \to \psi$. Nếu $\varphi \notin \Gamma$ thì $\neg \varphi \in \Gamma$ theo phần 3. Từ $[\varphi]^1$ và $\neg \varphi$, ${\to}\mathrm{E}$ cho $\bot$, ${\bot}\mathrm{E}$ cho $\psi$, và ${\to}\mathrm{I}^1$ cho $\varphi \to \psi$. Ngược lại, nếu $\varphi \to \psi \in \Gamma$ và $\varphi \in \Gamma$ thì ${\to}\mathrm{E}$ cho $\Gamma \vdash \psi$, nên $\psi \in \Gamma$.
:::

::: lean prop:psc-maximal-properties
:::

Hãy so sánh các phần 3 tới 6 với các bảng chân trị. Đọc “$\varphi \in \Gamma$” là “$\varphi$ đúng”. Khi đó phần 3 là bảng của $\neg$, phần 4 là bảng của $\wedge$, phần 5 là bảng của $\vee$ và phần 6 là bảng của $\to$. Phần 5 là phần không còn đúng với các tập phi mâu thuẫn nói chung: $\{p \vee q\}$ chứa một phép tuyển nhưng không chứa vế nào của nó.

## Bổ đề Lindenbaum

Bây giờ ta mở rộng một tập phi mâu thuẫn thành một tập phi mâu thuẫn tối đại. Ý tưởng là đi qua mọi công thức lần lượt từng cái một, và thêm mỗi công thức khi nó giữ cho tập phi mâu thuẫn. Để làm điều này ta cần xếp các công thức thành một danh sách.

::: lemma lem:psc-formulas-countable (Các công thức là đếm được)
Tập mọi công thức là vô hạn đếm được. Vậy có một danh sách $\varphi_0, \varphi_1, \varphi_2, \dots$ trong đó mỗi công thức đều xuất hiện.
:::

::: proof
Gán cho mỗi ký hiệu một số tự nhiên: $\bot$, $\neg$, $\wedge$, $\vee$, $\to$, $\leftrightarrow$, $($ và $)$ nhận $0$ tới $7$, và biến $p_i$ nhận $8 + i$. Ánh xạ này từ các ký hiệu vào $\mathbb{N}$ là đơn ánh. Khi đó mỗi công thức, một xâu các ký hiệu, trở thành một danh sách hữu hạn các số tự nhiên, và các công thức khác nhau cho các danh sách khác nhau. Theo @prop:card-finite-sequences tập các danh sách này là đếm được, nên tập các công thức là đếm được. Nó vô hạn, vì nó chứa mỗi $p_i$.
:::

::: lean lem:psc-formulas-countable
:::

::: theorem thm:psc-lindenbaum (Bổ đề Lindenbaum)
Mỗi tập công thức phi mâu thuẫn đều nằm trong một tập phi mâu thuẫn tối đại.
:::

::: proof
Cho $\Gamma$ phi mâu thuẫn, và cho $\varphi_0, \varphi_1, \dots$ là danh sách của @lem:psc-formulas-countable. Định nghĩa các tập $\Gamma_n$ bằng đệ quy:
$$ \Gamma_0 = \Gamma, \qquad \Gamma_{n + 1} = \begin{cases} \Gamma_n \cup \{\varphi_n\} & \text{nếu } \Gamma_n \cup \{\varphi_n\} \text{ phi mâu thuẫn}, \\ \Gamma_n & \text{trong trường hợp còn lại}. \end{cases} $$
Cho $\Gamma^*$ là hợp của mọi $\Gamma_n$. Mỗi $\Gamma_n$ là phi mâu thuẫn, theo quy nạp trên $n$: $\Gamma_0$ phi mâu thuẫn, và $\Gamma_{n + 1}$ là $\Gamma_n$ hoặc một tập phi mâu thuẫn theo định nghĩa.

$\Gamma^*$ phi mâu thuẫn. Nếu không, một tập con hữu hạn $\Delta$ của $\Gamma^*$ suy dẫn được $\bot$, theo phần 4 của @prop:psc-consistent-iff. Mỗi công thức của $\Delta$ nằm trong một $\Gamma_n$ nào đó, và các tập $\Gamma_n$ lớn dần theo $n$. Vậy $\Delta \subseteq \Gamma_N$ với $n$ lớn nhất như thế, gọi nó là $N$. Khi đó $\Gamma_N \vdash \bot$ theo phép làm yếu, điều này sai.

$\Gamma^*$ là tối đại. Cho $\varphi \notin \Gamma^*$. Khi đó $\varphi = \varphi_n$ với một $n$ nào đó, và $\varphi_n \notin \Gamma_{n + 1}$. Vậy $\Gamma_n \cup \{\varphi_n\}$ là mâu thuẫn, và tập lớn hơn $\Gamma^* \cup \{\varphi\}$ cũng vậy, theo phép làm yếu.
:::

::: lean thm:psc-lindenbaum
:::

**Bổ đề Lindenbaum** là bước đi từ “phi mâu thuẫn” tới “quyết định mỗi công thức”. @fig:psc-lindenbaum theo dõi các bước đầu tiên của nó trên một ví dụ.

::: example ex:psc-lindenbaum-steps (Các bước đầu tiên)
Cho $\Gamma = \{p \vee q, \neg p\}$, và cho danh sách bắt đầu bằng $p$, $\neg p$, $q$, $\neg q$, $q \to p$, $r$. Để quyết định $\Gamma_n \cup \{\varphi_n\}$ có phi mâu thuẫn không, ta dùng @cor:psc-satisfiable-consistent cho “phi mâu thuẫn” và một phép suy dẫn của $\bot$ cho “mâu thuẫn”.

1. $\Gamma \cup \{p\}$ chứa $p$ và $\neg p$, nên nó là mâu thuẫn; $p$ bị bỏ qua.
2. $\neg p$ đã nằm trong tập, và tập vẫn phi mâu thuẫn.
3. $\Gamma \cup \{q\}$ được thỏa bởi $p = 0$, $q = 1$; $q$ được thêm vào.
4. $\neg q$ bị bỏ qua, vì tập chứa $q$.
5. $q \to p$ bị bỏ qua: cùng với $q$ nó cho $p$, và cùng với $\neg p$ nó cho $\bot$.
6. $r$ được thêm vào, vì $p = 0$, $q = 1$, $r = 1$ thỏa tập.

Sau các bước này tập chứa $q$ và $r$, và nó loại $p$. Các giá trị của phép gán của @sec:psc-completeness được cố định cho ba biến này: $v(p) = 0$, $v(q) = 1$, $v(r) = 1$.
:::

::: figure fig:psc-lindenbaum {fig=f2-psc-lindenbaum width=0.95}
Sáu bước đầu tiên của chứng minh bổ đề Lindenbaum cho $\Gamma = \{p \vee q, \neg p\}$. Mỗi cột là một công thức của danh sách. Một công thức được thêm vào được đánh dấu và gia nhập tập đang lớn dần bên dưới nó. Một công thức bị bỏ qua được gạch bỏ, với lý do ghi bên dưới. Các tập $\Gamma_0 \subseteq \Gamma_1 \subseteq \dots$ tạo thành thanh ở dưới cùng.
:::

Chứng minh định nghĩa $\Gamma^*$, nhưng không cho phương pháp nào để tính nó. Để quyết định $\Gamma_n \cup \{\varphi_n\}$ có phi mâu thuẫn không, ta cần biết có hay không một phép suy dẫn của $\bot$. Với $\Gamma$ hữu hạn, @cor:psc-decidable của mục sau chỉ ra rằng một bảng chân trị quyết định được điều này, và khi đó mỗi bước đều tính được. Với một $\Gamma$ vô hạn, không phép tính đơn lẻ nào có thể xem xét toàn bộ $\Gamma$. Điều này không ảnh hưởng tới tính đầy đủ: chứng minh chỉ cần $\Gamma^*$ tồn tại.

Chứng minh đã dùng danh sách mọi công thức, nên nó dùng việc có đếm được biến. @sec:psc-zorn chứng minh bổ đề cho một tập biến bất kỳ bằng bổ đề Zorn của A2. Chương 2 đã dựng một siêu lọc của một đại số Boole đếm được bằng một danh sách các quyết định theo cùng cách (@lem:bool-ultrafilter-exists).

::: check chk:psc-maximal
1. Cho $\Gamma$ phi mâu thuẫn tối đại với $p \in \Gamma$ và $q \notin \Gamma$. Những công thức nào trong $p \to q$, $q \to p$, $\neg q$, $p \wedge \neg q$ nằm trong $\Gamma$?
2. Một tập phi mâu thuẫn tối đại có thể hữu hạn không?
3. Trong @ex:psc-lindenbaum-steps, bước 7 làm gì với công thức $q \wedge r$?
:::
