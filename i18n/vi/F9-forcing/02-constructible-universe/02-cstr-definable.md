---
title: "Các tập con định nghĩa được"
source: content/F9-forcing/02-constructible-universe/02-cstr-definable.md
source_hash: "d3f91e07"
translator: agent
reviewed_by: ""
---

Cho $A$ là tập $\{0, \{1\}\}$. Công thức $y \in x$ sai với mọi $x, y \in A$, nên $0$ và $\{1\}$ trông giống nhau trong $(A, \in)$. Một công thức $\varphi(x)$ chọn ra cả hai hoặc không chọn ra phần tử nào. Nhưng nếu công thức còn được nói về phần tử $0$ thì $x = 0$ chọn ra $\{0\}$, và phủ định của nó chọn ra $\{\{1\}\}$. Vậy ta được hai tập con khi không có tham số, và cả bốn tập con khi có một tham số. F2 gọi các tập con như vậy là [[definable-set|định nghĩa được]] (@def:dfn-definable). Bây giờ ta gom chúng vào một tập.

Cho $A$ là một tập, cho $\varphi$ là mã của một công thức, và cho $a$ là một phép gán có giá trị trong $A$, xác định trên mọi biến tự do của $\varphi$, có thể trừ $x_0$. Ta viết $a[0 \mapsto b]$ cho phép gán $a$ với giá trị tại $x_0$ được đổi thành $b$. Đặt
$$ D(A, \varphi, a) = \{b \in A : (A, \in) \models \varphi[a[0 \mapsto b]]\} . $$ {#eq:cstr-d}

::: definition def:cstr-def (Tập lũy thừa định nghĩa được)
Cho $A$ là một tập. **Tập lũy thừa định nghĩa được** của $A$ là
$$ \operatorname{Def}(A) = \{D(A, \varphi, a) : \varphi \text{ là mã của một công thức, và } a \text{ là một phép gán như ở trên}\} . $$
Các phần tử của nó là các tập con của $A$ định nghĩa được trên $(A, \in)$ với tham số trong $A$.
:::

Đây là một định nghĩa duy nhất trong ZF, không phải một sơ đồ. Các công thức trong đó là các mã, tức là các tập trong $V_\omega$, và tính đúng trong $(A, \in)$ là một quan hệ giữa các tập, như trong Mục 1.5. Các biến của một công thức chạy trên $A$, không bao giờ chạy trên mọi tập. @fig:cstr-def-step cho thấy một bước.

::: figure fig:cstr-def-step {fig=f9-cstr-def-step width=0.95}
Một bước từ $A$ đến $\operatorname{Def}(A)$, với $A = V_3$. Công thức $x \in y$ với tham số $y = 2$ chọn ra hai phần tử của $A$. Tập con mà chúng tạo thành là một phần tử của $\operatorname{Def}(A)$.
:::

Với $A = \emptyset$ chỉ có một tập con, và $x_0 = x_0$ định nghĩa nó. Vậy $\operatorname{Def}(\emptyset) = \{\emptyset\}$. Mệnh đề tiếp theo gom những điều mà ta luôn dùng đến.

::: proposition prop:cstr-def-basic (Các tính chất đầu tiên)
Cho $A$ là một tập.

1. Ta có $\operatorname{Def}(A) \subseteq \mathcal{P}(A)$ và $A \in \operatorname{Def}(A)$.
2. Nếu $X, Y \in \operatorname{Def}(A)$ thì $X \cup Y$, $X \cap Y$ và $A \setminus X$ thuộc $\operatorname{Def}(A)$.
3. Mỗi tập con hữu hạn của $A$ thuộc $\operatorname{Def}(A)$.
4. Nếu $A$ bắc cầu thì $A \subseteq \operatorname{Def}(A)$, và $\operatorname{Def}(A)$ bắc cầu.
:::

::: proof
Phần 1 rõ ràng từ @eq:cstr-d, với công thức $x_0 = x_0$ cho $A$. Trong phần 2, trước hết ta đổi tên các biến tự do để hai công thức chỉ có chung $x_0$. Khi đó $\varphi \vee \psi$, $\varphi \wedge \psi$ và $\neg \varphi$ định nghĩa ba tập này. Trong phần 3, công thức $x_0 = x_1 \vee \dots \vee x_0 = x_n$ với các tham số $a_1, \dots, a_n$ định nghĩa $\{a_1, \dots, a_n\}$, và $x_0 \ne x_0$ định nghĩa $\emptyset$.

Với phần 4, cho $a \in A$. Vì $A$ bắc cầu, ta có $a = \{b \in A : b \in a\}$, và công thức $x_0 \in x_1$ với tham số $a$ định nghĩa tập này. Vậy $a \in \operatorname{Def}(A)$. Bây giờ nếu $X \in \operatorname{Def}(A)$ thì $X \subseteq A \subseteq \operatorname{Def}(A)$. Vậy $\operatorname{Def}(A)$ bắc cầu.
:::

Hợp của vô hạn tập trong $\operatorname{Def}(A)$ không nhất thiết thuộc $\operatorname{Def}(A)$. Mỗi tập con của $V_\omega$ là một hợp của các tập hữu hạn, và Mục 2.1 đã thấy rằng hầu hết các tập con này không định nghĩa được.

## Các tập hữu hạn

::: proposition prop:cstr-def-finite (Các tập hữu hạn)
Cho $A$ là một tập hữu hạn.

1. Ta có $\operatorname{Def}(A) = \mathcal{P}(A)$.
2. Nếu $A$ còn bắc cầu thì mỗi tập con của $A$ định nghĩa được trên $(A, \in)$ mà không cần tham số.
:::

::: proof
Phần 1 là phần 3 của @prop:cstr-def-basic. Với phần 2, giả sử $A$ khác rỗng. Bằng đệ quy theo $\in$, với mỗi $a \in A$ ta tìm được một công thức $\delta_a(v)$ không có tham số, đúng trong $A$ chỉ với $a$. Nó nói rằng các phần tử của $v$ là các tập thỏa $\delta_b$ với một $b \in a$ nào đó. Vì $A$ bắc cầu, một $v$ như vậy có cùng các phần tử như $a$, nên $v = a$. Mục 1.9 dùng cùng các công thức này. Với $X \subseteq A$, tuyển của các công thức $\delta_a(x_0)$ với $a \in X$ định nghĩa $X$. Với $X = \emptyset$, lấy $x_0 \ne x_0$.
:::

Tập $\{0, \{1\}\}$ ở đầu mục cho thấy rằng phần 2 cần một tập bắc cầu. Trong một tập bắc cầu $A$, hai phần tử khác nhau có các phần tử khác nhau trong $A$, và các công thức $\delta_a$ dùng điều này. Trong $\{0, \{1\}\}$ thiếu phần tử $1$ của $\{1\}$.

::: example ex:cstr-delta (Các công thức $\delta_a$ trong $V_3$)
Ta được $\delta_0(v)$: $\forall u\ u \notin v$. Tiếp theo, $\delta_1(v)$ là $\forall u\ (u \in v \leftrightarrow \delta_0(u))$, nên $v$ chứa tập rỗng và không chứa gì khác. Tương tự, $\delta_{\{1\}}(v)$ là $\forall u\ (u \in v \leftrightarrow \delta_1(u))$, và $\delta_2(v)$ là $\forall u\ (u \in v \leftrightarrow \delta_0(u) \vee \delta_1(u))$. Khi viết đầy đủ mọi phần, $\delta_2$ có bốn lượng từ. Công thức cho $2$ trong Mục 2.1 có hai lượng từ. Phương pháp tổng quát cho một công thức trong mỗi trường hợp, nhưng không phải công thức ngắn nhất.
:::

## Phép toán này là tuyệt đối

Trong Mục 2.5 ta so sánh phép dựng trong hai vũ trụ. Để làm điều đó, ta cần hai vũ trụ này cho cùng một kết quả ở mỗi bước. Tập lũy thừa không có tính chất này: một mô hình bắc cầu đếm được $M$ chỉ có đếm được tập con trong số các tập con của $\omega$. Tập lũy thừa định nghĩa được thì có.

::: proposition prop:cstr-def-absolute (Tập lũy thừa định nghĩa được là tuyệt đối)
Cho $M$ là một lớp bắc cầu trong đó các tiên đề của ZF, trừ tiên đề tập lũy thừa, đều đúng. Nếu $A \in M$ thì $\operatorname{Def}(A) \in M$, và $\operatorname{Def}^M(A) = \operatorname{Def}(A)$.
:::

::: proof
Cho $A \in M$, và đặt $S$ là tập mọi cặp $(\varphi, a)$ gồm một mã và một phép gán như trong @def:cstr-def. Ta dùng phần 4 của @prop:absm-recursive-notions. Tập các mã và tập các phép gán thuộc $M$, và chúng như nhau trong $M$ và trong $\mathbf{V}$. Quan hệ $(A, \in) \models \varphi[a]$ cũng vậy. Các biến tự do của một mã được cho bởi một phép đệ quy cùng loại trên các mã. Vậy $S \in M$, và $M$ đọc đúng định nghĩa của $S$.

Với $(\varphi, a) \in S$, tập $D(A, \varphi, a)$ thuộc $M$ theo tiên đề tách trong $M$. Công thức trong @eq:cstr-d có cùng giá trị chân lý trong $M$ và trong $\mathbf{V}$ với mỗi $b \in A$. Vậy $M$ tính ra cùng một tập $D(A, \varphi, a)$. Theo tiên đề thay thế trong $M$, áp dụng cho tập $S$, tập
$$ \{D(A, \varphi, a) : (\varphi, a) \in S\} $$
thuộc $M$. Đó là $\operatorname{Def}(A)$, và đó cũng là tập mà $M$ gọi là $\operatorname{Def}(A)$.
:::

Với $M = \mathbf{V}$, chứng minh này nói rằng $\operatorname{Def}(A)$ là một tập, và rằng để có điều đó ta không cần tiên đề tập lũy thừa. Chứng minh chỉ dùng hữu hạn tiên đề, như trong @rem:absm-finite-list.

::: remark rem:cstr-true-omega (Những công thức nào?)
Nếu một mô hình của lý thuyết tập hợp không bị chặn dưới tốt thì mô hình đó có thể có những số tự nhiên sai (Mục 1.7). Khi đó nó cũng có những “công thức” với số ký hiệu là một số tự nhiên sai, và $\operatorname{Def}(A)$ của nó có thể chứa những tập mà không công thức thật nào định nghĩa. Một $M$ bắc cầu như trong mệnh đề chứa $\omega$ thật và $V_\omega$ thật. Vậy các mã của nó là các mã của những công thức mà ta có thể viết ra.
:::

::: pitfall
Từ “định nghĩa được” trong $\operatorname{Def}(A)$ nghĩa là định nghĩa được trên tập $A$. Tập $D$ của Mục 2.1 được mô tả bằng một công thức của lý thuyết tập hợp nói về $V_\omega$, và nó không thuộc $\operatorname{Def}(V_\omega)$. Dùng tham số cũng không giúp được. Phép đệ quy cho $\delta_a$ trong chứng minh của @prop:cstr-def-finite cũng thực hiện được trong $V_\omega$. Mỗi $a \in V_\omega$ là tập duy nhất thỏa $\delta_a$, nên ta có thể viết $\delta_a$ thay cho tham số $a$. Khi đọc “định nghĩa được”, hãy hỏi: trên cấu trúc nào, và với những tham số nào.
:::

::: check chk:cstr-definable
1. Tìm $\operatorname{Def}(\{\emptyset\})$ và $\operatorname{Def}(\operatorname{Def}(\{\emptyset\}))$.
2. Viết $\delta_{\{1\}}$ với mọi phần được viết đầy đủ, cho tập $\{0, 1, \{1\}\}$. Công thức này có bao nhiêu lượng từ?
3. Cho $A$ vô hạn. Có phải mỗi tập con của $A$ có phần bù hữu hạn đều thuộc $\operatorname{Def}(A)$ không?
4. Chứng minh của @prop:cstr-def-absolute dùng tiên đề thay thế trong $M$ ở đâu?
:::
