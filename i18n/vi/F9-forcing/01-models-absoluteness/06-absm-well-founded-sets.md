---
title: "Các tập bị chặn dưới tốt"
source: content/F9-forcing/01-models-absoluteness/06-absm-well-founded-sets.md
source_hash: "a80e256d"
translator: agent
reviewed_by: ""
---

Bây giờ ta dùng phương pháp của Mục 1.2 để chỉ ra rằng tiên đề chính quy không thể dẫn đến mâu thuẫn, nếu các tiên đề khác không dẫn đến mâu thuẫn. Trong mục này ta làm việc trong ZF không có tiên đề chính quy. Ta không dùng tiên đề chọn, trừ khi nói rõ.

## Các tập nằm ngoài các tầng

Không có tiên đề chính quy thì có thể có một tập $x$ với $x = \{x\}$. Phần tử duy nhất của nó là chính $x$. Ta thử tìm hạng của nó. Hạng $\operatorname{rank}(x)$ là số thứ tự nhỏ nhất lớn hơn hạng của mỗi phần tử, nên nó sẽ phải lớn hơn $\operatorname{rank}(x)$. Vậy $x$ không có hạng, và nó không thuộc tầng $V_\alpha$ nào. Các tiên đề không bác bỏ việc có một $x$ như vậy. Một chứng minh có hướng dẫn nằm ở @exr:absm-quine-atom.

Các tầng $V_\alpha$ được định nghĩa bằng đệ quy trên các số thứ tự (@def:cum-stage). F3 định nghĩa số thứ tự là một tập bắc cầu được sắp thứ tự tốt bởi $\in$. Vậy lý thuyết về các số thứ tự, phép đệ quy trên chúng và các tầng không cần tiên đề chính quy. Các sự kiện về các tầng và về hạng trong @prop:cum-stage-transitive và @prop:cum-rank-properties cũng vậy, với các tập thuộc một tầng nào đó.

::: definition def:absm-wf (Lớp các tập bị chặn dưới tốt)
Đặt $\mathrm{WF}$ là lớp mọi tập $x$ sao cho $x \in V_\alpha$ với một số thứ tự $\alpha$ nào đó. Các phần tử của $\mathrm{WF}$ là các *tập bị chặn dưới tốt*.
:::

Tiên đề chính quy nói rằng $\mathrm{WF}$ là tất cả: từ tiên đề này, F3 chứng minh $\mathbf{V} = \mathrm{WF}$ (@thm:cum-foundation-hierarchy).

::: lemma lem:absm-wf (Các phần tử và các tập con của $\mathrm{WF}$)
1. Lớp $\mathrm{WF}$ là bắc cầu, và nó chứa mọi số thứ tự.
2. Nếu một tập $x$ là một tập con của $\mathrm{WF}$ thì $x \in \mathrm{WF}$.
3. Một tập $x$ thuộc $\mathrm{WF}$ khi và chỉ khi quan hệ $\in$ bị chặn dưới tốt trên $\{x\} \cup \operatorname{TC}(x)$.
:::

::: proof
*Phần 1.* Mỗi $V_\alpha$ là bắc cầu, nên hợp của chúng cũng bắc cầu. Hạng của $\alpha$ là $\alpha$, nên $\alpha \in V_{\alpha + 1}$.

*Phần 2.* Theo tiên đề thay thế, $\{\operatorname{rank}(y) + 1 : y \in x\}$ là một tập các số thứ tự. Đặt $\alpha$ là cận trên nhỏ nhất của nó. Khi đó $\operatorname{rank}(y) < \alpha$ với mỗi $y \in x$. Vậy $x \subseteq V_\alpha$ và $x \in V_{\alpha + 1}$.

*Phần 3.* Cho $x \in \mathrm{WF}$. Khi đó $\{x\} \cup \operatorname{TC}(x) \subseteq \mathrm{WF}$ theo phần 1. Một tập con khác rỗng $X$ của nó có một phần tử $y$ có hạng nhỏ nhất. Không $z \in X$ nào là phần tử của $y$, vì nếu có thì hạng của nó nhỏ hơn. Vậy $y$ là $\in$-tối tiểu trong $X$. Ngược lại, giả sử $\in$ bị chặn dưới tốt trên $\{x\} \cup \operatorname{TC}(x)$, và đặt $X$ là tập các phần tử của tập này không thuộc $\mathrm{WF}$. Nếu $X$ khác rỗng thì nó có một phần tử $\in$-tối tiểu $y$. Mỗi phần tử của $y$ thuộc $\operatorname{TC}(x)$ và không thuộc $X$, nên nó thuộc $\mathrm{WF}$. Theo phần 2, $y \in \mathrm{WF}$, và đây là một mâu thuẫn. Vậy $X$ rỗng, và $x \in \mathrm{WF}$.
:::

Phần 3 giải thích tên gọi. Với một tập $x = \{x\}$, quan hệ $\in$ trên $\{x\}$ không bị chặn dưới tốt. Nếu $a = \{b\}$ và $b = \{a\}$ với $a \ne b$ thì $\{a, b\}$ không có phần tử tối tiểu nào.

## Mọi tiên đề đều đúng trong WF

::: theorem thm:absm-wf (Mô hình $\mathrm{WF}$)
ZF không có tiên đề chính quy chứng minh được mỗi tiên đề của ZF, tương đối hóa về $\mathrm{WF}$. Nếu ta thêm tiên đề chọn vào lý thuyết này thì nó cũng chứng minh được tiên đề chọn trong $\mathrm{WF}$.
:::

Đây là một sơ đồ, theo nghĩa thứ nhất của Mục 1.2: lớp $\mathrm{WF}$ không phải là một tập.

::: proof
Lớp $\mathrm{WF}$ là bắc cầu, nên ta dùng các phép thử của @prop:absm-axiom-tests. Các phần 2 đến 6 và phần 8 của mệnh đề đó, tiên đề ngoại diên trong phần 1, và câu thứ nhất của phần 7 không dùng tiên đề chính quy trong $\mathbf{V}$. Đây là những phần mà ta dùng. Trong mỗi trường hợp, tập mà ta cần là một tập con của $\mathrm{WF}$, nên nó là một phần tử của $\mathrm{WF}$ theo phần 2 của @lem:absm-wf.

*Ngoại diên* đúng, vì $\mathrm{WF}$ là bắc cầu.

*Chính quy.* Cho $x \in \mathrm{WF}$ khác rỗng, và cho $y \in x$ có hạng nhỏ nhất. Nếu $z \in y$ thì $\operatorname{rank}(z) < \operatorname{rank}(y)$, nên $z \notin x$. Vậy $y \cap x = \emptyset$.

*Tách.* Một tập con của một tập $A \in \mathrm{WF}$ là một tập con của $\mathrm{WF}$.

*Cặp và hợp.* Nếu $a, b, A \in \mathrm{WF}$ thì $\{a, b\}$ và $\bigcup A$ là các tập con của $\mathrm{WF}$.

*Tập lũy thừa.* Cho $A \in \mathrm{WF}$. Mỗi $x \subseteq A$ là một tập con của $\mathrm{WF}$, nên nó thuộc $\mathrm{WF}$. Vậy $\mathcal{P}(A)$ là một tập con của $\mathrm{WF}$.

*Thay thế.* Cho $A \in \mathrm{WF}$, và giả sử với mỗi $x \in A$, công thức $\psi^{\mathrm{WF}}$ cho đúng một $y \in \mathrm{WF}$. Theo các tiên đề thay thế và tách trong $\mathbf{V}$, tập $B$ gồm các $y$ này tồn tại. Nó là một tập con của $\mathrm{WF}$.

*Vô hạn.* Ta có $\omega \in \mathrm{WF}$, vì $\mathrm{WF}$ chứa mọi số thứ tự.

*Chọn.* Cho $A \in \mathrm{WF}$ là một tập gồm các tập khác rỗng, và cho $f$ là một hàm chọn cho $A$. Các phần tử của nó là các cặp $(X, f(X))$ với $X \in \mathrm{WF}$ và $f(X) \in \mathrm{WF}$. Dùng hai lần bước cho tiên đề cặp, ta thấy các cặp này thuộc $\mathrm{WF}$. Vậy $f \subseteq \mathrm{WF}$.
:::

::: corollary cor:absm-foundation-consistent (Tiên đề chính quy là vô hại)
Nếu ZF không có tiên đề chính quy là phi mâu thuẫn thì ZF phi mâu thuẫn. Nếu ZFC không có tiên đề chính quy là phi mâu thuẫn thì ZFC phi mâu thuẫn.
:::

::: proof
Ta áp dụng @thm:absm-relative-consistency. Với khẳng định thứ nhất, $S$ là ZF, $T$ là ZF không có tiên đề chính quy, và $N$ là $\mathrm{WF}$. Lý thuyết $T$ chứng minh được rằng $\mathrm{WF}$ khác rỗng, vì $\emptyset \in V_1$. Theo @thm:absm-wf, $T$ chứng minh được mỗi tiên đề của $S$ trong $\mathrm{WF}$. Khẳng định thứ hai được chứng minh như vậy, với tiên đề chọn được thêm vào cả hai lý thuyết.
:::

Trong Chương 2 và 3, lớp $\mathbf{L}$ thay cho $\mathrm{WF}$. Từ mục sau trở đi ta lại giả thiết tiên đề chính quy, như F3, và khi đó $\mathbf{V} = \mathrm{WF}$.

::: check chk:absm-well-founded-sets
1. Cho $a = \{b\}$ và $b = \{a\}$ với $a \ne b$. Trong các tập $a$, $\{a, 1\}$, $\emptyset$ và $a \cap b$, những tập nào thuộc $\mathrm{WF}$?
2. Ngoài bước cho tiên đề thay thế, chứng minh của @thm:absm-wf dùng tiên đề thay thế trong $\mathbf{V}$ ở đâu?
3. Vì sao trong hệ quả trên không thể dùng một tập $V_\alpha$ thay cho $\mathrm{WF}$?
:::
