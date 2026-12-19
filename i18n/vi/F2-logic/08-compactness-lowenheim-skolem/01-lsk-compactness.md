---
title: Tính compact
source: content/F2-logic/08-compactness-lowenheim-skolem/01-lsk-compactness.md
source_hash: "e6651345"
translator: agent
reviewed_by: ""
---

Chương 4 đã chứng minh định lý compact cho công thức mệnh đề (@thm:psc-compactness). Mục này chứng minh nó cho câu bậc nhất. Chứng minh vẫn như cũ: một phép suy dẫn là hữu hạn, và định lý đầy đủ biến mô hình thành phép suy dẫn. Trong chương này $\mathcal{L}$ là một ngôn ngữ có cỡ bất kỳ, trừ khi một phát biểu nói rằng nó đếm được.

## Định lý

Một tập $T$ gồm các câu của $\mathcal{L}$ là *thỏa được* khi nó có một mô hình. Nó là *khả thỏa hữu hạn* khi mỗi tập con hữu hạn của $T$ có một mô hình, như trong @def:psc-finitely-satisfiable. Một tập thỏa được thì khả thỏa hữu hạn, vì một mô hình của $T$ là mô hình của mỗi tập con của $T$.

::: theorem thm:lsk-compactness (Tính compact)
Cho $T$ là một tập câu của $\mathcal{L}$. Khi đó $T$ có một mô hình khi và chỉ khi mỗi tập con hữu hạn của $T$ có một mô hình.
:::

::: proof
Một chiều đã được chỉ ra ở trên. Với chiều kia, giả sử mỗi tập con hữu hạn của $T$ có một mô hình, và giả sử $T$ không có mô hình. Theo định lý tồn tại mô hình (@thm:henk-model-existence, và @prop:henk-any-language khi $\mathcal{L}$ không đếm được), $T$ mâu thuẫn. Vậy có một phép suy dẫn ra $\bot$ mà các giả thiết mở nằm trong $T$. Một phép suy dẫn là một cây hữu hạn, nên nó có hữu hạn giả thiết mở. Gọi $T_0$ là tập các giả thiết đó. Khi đó $T_0$ là một tập con hữu hạn của $T$ và $T_0 \vdash \bot$. Nhưng $T_0$ có một mô hình, nên nó phi mâu thuẫn theo @cor:fnd-consistent-if-model. Đây là một mâu thuẫn.
:::

::: lean thm:lsk-compactness
:::

Ta gọi @thm:lsk-compactness là **định lý compact của logic bậc nhất**. Nó không nói gì về phép suy dẫn, nhưng chứng minh của nó dùng phép suy dẫn. @sec:lsk-ultraproducts cho một chứng minh dựng mô hình một cách trực tiếp. Định lý có một dạng thứ hai, về hệ quả.

::: corollary cor:lsk-compactness-consequence (Tính compact cho hệ quả)
Cho $T$ là một tập câu và $\sigma$ là một câu. Nếu $T \models \sigma$, thì $T_0 \models \sigma$ với một tập con hữu hạn $T_0$ nào đó của $T$.
:::

::: proof
Nếu $T \models \sigma$, thì $T \cup \{\neg \sigma\}$ không có mô hình. Theo @thm:lsk-compactness, một tập con hữu hạn nào đó của $T \cup \{\neg \sigma\}$ không có mô hình. Tập con này chứa trong $T_0 \cup \{\neg \sigma\}$ với một $T_0 \subseteq T$ hữu hạn, nên $T_0 \cup \{\neg \sigma\}$ cũng không có mô hình. Nghĩa là $T_0 \models \sigma$.
:::

::: lean cor:lsk-compactness-consequence
:::

## Tính compact được dùng như thế nào

Phần lớn các ứng dụng của tính compact theo cùng một khuôn. Ta muốn một cấu trúc có một tính chất mà không danh sách hữu hạn câu nào ép được, như một miền vô hạn hay một phần tử lớn hơn mọi số. Ta viết ra một tập câu $T$, thường có thêm các ký hiệu hằng mới, mà các mô hình của nó là những cấu trúc ta muốn. Rồi ta kiểm tra rằng mỗi tập con hữu hạn của $T$ có một mô hình. Thường thì một tập con như vậy chỉ nhắc tới hữu hạn hằng mới, và một cấu trúc cũ diễn giải được chúng. Khi đó tính compact cho một mô hình của cả $T$.

::: example ex:lsk-infinite (Một lý thuyết có mô hình lớn tùy ý)
Cho $\mathcal{L} = \{E\}$ với một ký hiệu quan hệ hai ngôi $E$, và cho $T$ nói rằng $E$ là một quan hệ tương đương với mỗi lớp có hai phần tử:
$$ \forall x \, E(x, x), \quad \forall x \, \forall y \, (E(x, y) \to E(y, x)), \quad \forall x \, \forall y \, \forall z \, ((E(x, y) \wedge E(y, z)) \to E(x, z)), $$
$$ \forall x \, \exists y \, (E(x, y) \wedge \neg (x = y) \wedge \forall z \, (E(x, z) \to (z = x \vee z = y))) . $$
Các mô hình hữu hạn của $T$ có $2, 4, 6, \dots$ phần tử. Thêm các câu $\lambda_n$ của @prop:fol-at-least-n, các câu nói “có ít nhất $n$ phần tử”. Một tập con hữu hạn của $T \cup \{\lambda_n : n \geq 1\}$ chứa $\lambda_n$ với hữu hạn giá trị $n$, và một mô hình của $T$ có $2m$ phần tử, với $2m$ lớn hơn mọi $n$ đó, là một mô hình của tập con này. Vậy $T$ có một mô hình vô hạn. Ở đây ta biết một mô hình như vậy, $\mathbb{N} \times \{0, 1\}$ với $(n, i) \mathrel{E} (m, j)$ khi $n = m$, nhưng lập luận không cần đến nó.
:::

Ví dụ này là khuôn ở dạng đơn giản nhất. @sec:lsk-uses chứng minh phát biểu tổng quát và dùng cùng khuôn này ở ba chỗ nữa.

::: check chk:lsk-compactness
1. Cho $T = \{\lambda_1, \lambda_2, \lambda_3, \dots\} \cup \{\neg \lambda_{100}\}$. $T$ có khả thỏa hữu hạn không? Nó có mô hình không? Bước nào của chứng minh @thm:lsk-compactness sẽ tìm ra một tập con hữu hạn không có mô hình?
2. Cho $\mathcal{L} = \{c_0, c_1, c_2, \dots\}$ với đếm được ký hiệu hằng, và cho $T = \{\neg (c_i = c_j) : i < j\}$. Dùng tính compact để chỉ ra rằng $T$ có một mô hình, rồi cho một mô hình cụ thể.
3. Chỉ ra rằng chiều ngược của @cor:lsk-compactness-consequence đúng: nếu $T_0 \models \sigma$ với một $T_0 \subseteq T$ hữu hạn, thì $T \models \sigma$.
:::
