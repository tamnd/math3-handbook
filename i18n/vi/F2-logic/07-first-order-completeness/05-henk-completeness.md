---
title: Định lý đầy đủ
source: content/F2-logic/07-first-order-completeness/05-henk-completeness.md
source_hash: "e4c23311"
translator: agent
reviewed_by: ""
---

Giờ ta có một lý thuyết Henkin phi mâu thuẫn tối đại $T^{*}$ và mô hình hạng thức của nó. Bước cuối cùng chỉ ra rằng mô hình hạng thức làm đúng chính xác các câu của $T^{*}$. Khi đó ba bước trước cho ta định lý.

## Bổ đề chân trị

::: theorem thm:henk-truth-lemma (Bổ đề chân trị)
Cho $T^{*}$ là một lý thuyết Henkin phi mâu thuẫn tối đại trong một ngôn ngữ $\mathcal{L}'$ có ít nhất một ký hiệu hằng, và cho $\mathfrak{A} = \mathfrak{A}_{T^{*}}$ là mô hình hạng thức của nó. Với mỗi câu $\sigma$ của $\mathcal{L}'$,
$$ \mathfrak{A} \models \sigma \quad \text{khi và chỉ khi} \quad \sigma \in T^{*} . $$
:::

::: proof
Bằng quy nạp theo số $k$ các phép nối và lượng từ trong $\sigma$. Ta giả sử khẳng định đúng với mọi câu có ít hơn $k$ phép nối và lượng từ, và ta dùng các phần của @prop:henk-maximal-properties. Phép quy nạp là theo $k$ chứ không theo cách tạo thành $\sigma$, vì trường hợp lượng từ dùng các câu $\varphi[t/x]$. Các câu này không phải là phần của $\sigma$, nhưng chúng có ít phép nối và lượng từ hơn $\exists x \, \varphi$ và $\forall x \, \varphi$.

1. Câu nguyên tử. $\mathfrak{A} \not\models \bot$, và $\bot \notin T^{*}$ theo phần 2. Cho $\sigma$ là $t = u$ hoặc $R(t_1, \dots, t_n)$. Theo phần 3 của @prop:henk-well-defined, $\mathfrak{A} \models \sigma$ khi và chỉ khi $T^{*} \vdash \sigma$, và theo phần 1 điều này đúng khi và chỉ khi $\sigma \in T^{*}$.
2. $\neg \sigma$. $\mathfrak{A} \models \neg \sigma$ khi và chỉ khi $\mathfrak{A} \not\models \sigma$, khi và chỉ khi $\sigma \notin T^{*}$, khi và chỉ khi $\neg \sigma \in T^{*}$, theo phần 3.
3. $\sigma \wedge \tau$, $\sigma \vee \tau$ và $\sigma \to \tau$. Như trong @lem:psc-truth-lemma, theo các phần 4, 5 và 6 và các mệnh đề của sự thỏa mãn cho ba phép nối. Câu $\sigma \leftrightarrow \tau$ và câu $(\sigma \to \tau) \wedge (\tau \to \sigma)$ suy dẫn ra nhau theo các quy tắc của Chương 3 và có cùng chân trị. Vậy theo phần 1, trường hợp $\leftrightarrow$ suy ra từ các trường hợp $\wedge$ và $\to$.
4. $\exists x \, \varphi$. Mỗi phần tử của $\mathfrak{A}$ là một lớp $[t] = t^{\mathfrak{A}}$ với một hạng thức đóng $t$, theo phần 2 của @prop:henk-well-defined. Một hạng thức đóng thế được cho $x$, nên theo bổ đề thế (@thm:fol-substitution), $\mathfrak{A} \models \varphi[t/x]$ khi và chỉ khi $\varphi$ đúng trong $\mathfrak{A}$ khi $x$ có giá trị $[t]$. Do đó $\mathfrak{A} \models \exists x \, \varphi$ khi và chỉ khi $\mathfrak{A} \models \varphi[t/x]$ với một hạng thức đóng $t$ nào đó. Theo giả thiết quy nạp, điều này đúng khi và chỉ khi $\varphi[t/x] \in T^{*}$ với một hạng thức đóng $t$ nào đó, và theo phần 7, khi và chỉ khi $\exists x \, \varphi \in T^{*}$.
5. $\forall x \, \varphi$. Tương tự, $\mathfrak{A} \models \forall x \, \varphi$ khi và chỉ khi $\mathfrak{A} \models \varphi[t/x]$ với mỗi hạng thức đóng $t$, khi và chỉ khi $\varphi[t/x] \in T^{*}$ với mỗi hạng thức đóng $t$, khi và chỉ khi $\forall x \, \varphi \in T^{*}$, theo phần 8.
:::

Trường hợp $\exists$ là chỗ các nhân chứng làm việc của chúng, như @fig:henk-truth-lemma cho thấy. Không có chúng thì phần 7 sai, và lý thuyết có thể chứa $\exists x \, \varphi$ trong khi không phần tử nào của mô hình hạng thức thỏa $\varphi$. Trường hợp $\forall$ dùng sự kiện mỗi phần tử của mô hình hạng thức đều được một hạng thức đóng gọi tên. Một cấu trúc có một phần tử mà không hạng thức đóng nào gọi tên có thể làm mỗi $\varphi[t/x]$ đúng mà $\forall x \, \varphi$ sai.

::: figure fig:henk-truth-lemma {fig=f2-henk-truth-lemma width=0.9}
Trường hợp $\exists x \, \varphi$ trong bổ đề chân trị, từ trái sang phải. Câu $\exists x \, \varphi$ nằm trong $T^{*}$. Tiên đề nhân chứng của nó cho $\varphi[c/x] \in T^{*}$. Giả thiết quy nạp cho $\mathfrak{A} \models \varphi[c/x]$. Bổ đề thế cho biết phần tử $[c]$ thỏa $\varphi$, nên $\mathfrak{A} \models \exists x \, \varphi$. Đường quay về từ phải sang trái dùng ${\exists}\mathrm{I}$ thay cho tiên đề nhân chứng.
:::

## Định lý

::: theorem thm:henk-model-existence (Sự tồn tại mô hình)
Cho $\mathcal{L}$ là một ngôn ngữ đếm được. Mỗi lý thuyết phi mâu thuẫn trong $\mathcal{L}$ đều có một mô hình.
:::

::: proof
Cho $T$ phi mâu thuẫn. Theo @thm:henk-lindenbaum, $T \subseteq T^{*}$ với một lý thuyết Henkin phi mâu thuẫn tối đại $T^{*}$ trong $\mathcal{L}^{+}$. Ngôn ngữ $\mathcal{L}^{+}$ có các ký hiệu hằng, chẳng hạn nhân chứng của $\exists x \, (x = x)$. Cho $\mathfrak{A}$ là mô hình hạng thức của $T^{*}$. Theo @thm:henk-truth-lemma, $\mathfrak{A} \models \sigma$ với mỗi $\sigma \in T^{*}$, và nói riêng với mỗi $\sigma \in T$. Cấu trúc $\mathfrak{A}$ là một cấu trúc cho $\mathcal{L}^{+}$. Thu hẹp $\mathfrak{A}_0$ của nó về $\mathcal{L}$ quên đi các nhân chứng (@sec:fol-structures). Các mệnh đề của sự thỏa mãn cho một công thức của $\mathcal{L}$ chỉ dùng các ký hiệu của $\mathcal{L}$, nên bằng quy nạp theo công thức, $\mathfrak{A}_0$ và $\mathfrak{A}$ thỏa cùng các công thức của $\mathcal{L}$ dưới mỗi phép gán. Vậy $\mathfrak{A}_0$ là một mô hình của $T$.
:::

Đây là **định lý tồn tại mô hình**: một lý thuyết phi mâu thuẫn có một mô hình. Nó là dạng (B) của @sec:henk-statement, và dạng (A) suy ra từ nó như đã chỉ ra ở đó.

::: theorem thm:henk-completeness (Định lý đầy đủ của Gödel)
Cho $\mathcal{L}$ là một ngôn ngữ đếm được, $T$ là một lý thuyết trong $\mathcal{L}$ và $\varphi$ là một công thức của $\mathcal{L}$. Nếu $T \models \varphi$, thì $T \vdash \varphi$.
:::

::: proof
Với một câu $\varphi$, giả sử $T \nvdash \varphi$. Khi đó $T \cup \{\neg \varphi\}$ phi mâu thuẫn, và theo @thm:henk-model-existence nó có một mô hình $\mathfrak{B}$. Khi đó $\mathfrak{B} \models T$ và $\mathfrak{B} \not\models \varphi$, nên $T \not\models \varphi$. Với một công thức có biến tự do, dùng bao đóng phổ dụng của nó, như trong @sec:henk-statement.
:::

Đây là **định lý đầy đủ của Gödel**. Cùng với tính đúng đắn, nó cho hệ quả tiếp theo, dạng bậc nhất của @cor:psc-strong-completeness.

::: corollary cor:henk-strong-completeness (Tính đúng đắn và tính đầy đủ)
Cho $\mathcal{L}$ đếm được. Với mỗi lý thuyết $T$ và mỗi công thức $\varphi$ của $\mathcal{L}$, $T \vdash \varphi$ khi và chỉ khi $T \models \varphi$. Một lý thuyết phi mâu thuẫn khi và chỉ khi nó có một mô hình. Nói riêng, $\vdash \varphi$ khi và chỉ khi $\varphi$ hằng đúng logic.
:::

::: proof
Khẳng định thứ nhất là @thm:fnd-soundness cùng với @thm:henk-completeness. Khẳng định thứ hai là @cor:fnd-consistent-if-model cùng với @thm:henk-model-existence. Khẳng định cuối là trường hợp $T = \varnothing$.
:::

Quan hệ $T \models \varphi$ nói về mọi cấu trúc, với mọi kích thước, và không có cách nào xem xét hết chúng. Quan hệ $T \vdash \varphi$ nói về các cây hữu hạn gồm các ký hiệu. Hệ quả nói rằng hai quan hệ này là một. Vậy mỗi sự kiện về hệ quả đều có một chứng minh có thể viết ra và được một chương trình kiểm tra, như bộ kiểm tra của Chương 6.

## Kích thước của mô hình

Chứng minh cho ta nhiều hơn một mô hình. Nó cho một mô hình được dựng từ các ký hiệu, và số ký hiệu chặn kích thước của mô hình.

::: corollary cor:henk-countable-model (Mô hình đếm được)
Cho $\mathcal{L}$ đếm được. Mỗi lý thuyết phi mâu thuẫn trong $\mathcal{L}$ đều có một mô hình có miền đếm được.
:::

::: proof
Miền của mô hình $\mathfrak{A}_0$ trong chứng minh của @thm:henk-model-existence là thương của tập các hạng thức đóng của $\mathcal{L}^{+}$. Các hạng thức đóng là các xâu ký hiệu của $\mathcal{L}^{+}$, nên chúng tạo thành một tập đếm được, theo chứng minh của @lem:henk-formulas-countable. Ánh xạ $t \mapsto [t]$ là toàn ánh lên miền, nên miền đếm được theo @cor:card-image-countable.
:::

Hệ quả này có một hệ quả bất ngờ. Cho $\mathfrak{R}$ là trường số thực với thứ tự của nó, trong ngôn ngữ $\{0, 1, +, \cdot, <\}$, và cho $T$ là tập mọi câu đúng trong $\mathfrak{R}$. Khi đó $T$ phi mâu thuẫn, vì nó có một mô hình, và do đó nó có một mô hình có miền đếm được. Mô hình đó thỏa mỗi câu bậc nhất mà $\mathbb{R}$ thỏa, nhưng nó không phải là $\mathbb{R}$, vì $\mathbb{R}$ không đếm được (F1, Chương 10). Vậy các câu bậc nhất đúng trong $\mathbb{R}$ không xác định $\mathbb{R}$ sai khác một đẳng cấu: một cấu trúc có kích thước khác thỏa tất cả các câu đó. Chương 8 phát triển điều này, thành định lý của Löwenheim và Skolem.

Mô hình cũng có thể hữu hạn. Với $T = \{\forall x \, \forall y \, (x = y)\}$, mỗi mô hình có một phần tử, và mô hình hạng thức có một lớp. Với một lý thuyết chỉ có các mô hình vô hạn, hệ quả cho một mô hình vô hạn đếm được.

::: check chk:henk-completeness
1. Trong chứng minh của @thm:henk-truth-lemma, trường hợp $\forall x \, \varphi$ dùng phần 8 của @prop:henk-maximal-properties. Phần 8 dùng phần nào trong chứng minh của nó?
2. Cho $T$ phi mâu thuẫn trong một ngôn ngữ đếm được không có ký hiệu hằng nào. Chứng minh của @thm:henk-model-existence lấy các hạng thức đóng từ đâu?
3. Một câu $\sigma$ của một ngôn ngữ đếm được đúng trong mỗi cấu trúc đếm được. Hãy dùng @cor:henk-countable-model để chỉ ra rằng $\sigma$ hằng đúng logic.
:::
