---
title: Lý thuyết và tính phi mâu thuẫn
source: content/F2-logic/06-first-order-deduction/06-fnd-theories.md
source_hash: "4d8a1592"
translator: agent
reviewed_by: ""
---

Trong toán học ta suy dẫn từ các tiên đề. Các tiên đề của nhóm trong @sec:fnd-practice, các tiên đề của thứ tự trong Chương 5 và các tiên đề của số học trong Chương 10 đều là các câu. Một chứng minh từ chúng là một phép suy dẫn có các giả thiết mở là tiên đề.

::: definition def:fnd-consistent-theory (Lý thuyết, lý thuyết phi mâu thuẫn)
Cho $\mathcal{L}$ là một ngôn ngữ bậc nhất. Một *lý thuyết* trong $\mathcal{L}$ là một tập $T$ các câu của $\mathcal{L}$, và các phần tử của nó là các *tiên đề* của $T$. Một câu $\sigma$ là một *định lý* của $T$ khi $T \vdash \sigma$. Một **lý thuyết phi mâu thuẫn** là một lý thuyết $T$ với $T \nvdash \bot$.
:::

::: lean def:fnd-consistent-theory
:::

Một lý thuyết có thể vô hạn, nhưng một phép suy dẫn chỉ dùng hữu hạn tiên đề, nên $T \vdash \varphi$ đúng khi và chỉ khi $T_0 \vdash \varphi$ với một $T_0 \subseteq T$ hữu hạn, như trong @prop:pnd-finite-assumptions. Các sự kiện của @prop:psc-consistent-iff đúng cho các lý thuyết với cùng chứng minh, vì các chứng minh đó chỉ dùng các quy tắc của Chương 3. Vậy $T$ mâu thuẫn khi và chỉ khi nó suy dẫn ra mọi công thức, $T \nvdash \sigma$ khi và chỉ khi $T \cup \{\neg \sigma\}$ phi mâu thuẫn, và $T$ phi mâu thuẫn khi và chỉ khi mỗi tập con hữu hạn của $T$ phi mâu thuẫn.

Vì các tiên đề là các câu, không tiên đề nào chặn một bước ${\forall}\mathrm{I}$. Điều này cho cách đọc thông thường của một định lý có biến tự do, như $x \cdot e = x$, như một mệnh đề về mọi $x$.

::: proposition prop:fnd-closure (Biến tự do trong định lý)
Cho $T$ là một lý thuyết, $\varphi$ là một công thức và $x$ là một biến. Khi đó $T \vdash \varphi$ khi và chỉ khi $T \vdash \forall x \, \varphi$.
:::

::: proof
Nếu $T \vdash \varphi$ bằng một phép suy dẫn $D$, thì các giả thiết mở của $D$ là các tiên đề, và $x$ không tự do trong chúng, nên ${\forall}\mathrm{I}$ cho $\forall x \, \varphi$. Ngược lại, ${\forall}\mathrm{E}$ với hạng thức $x$ cho $\varphi$ từ $\forall x \, \varphi$.
:::

::: lean prop:fnd-closure
:::

## Có mô hình thì phi mâu thuẫn

Để chỉ ra rằng một lý thuyết mâu thuẫn, ta đưa ra một phép suy dẫn của $\bot$. Để chỉ ra rằng nó phi mâu thuẫn, ta phải loại trừ mọi phép suy dẫn, và tính đúng đắn đưa việc này về một cấu trúc.

::: corollary cor:fnd-consistent-if-model (Một lý thuyết có mô hình thì phi mâu thuẫn)
Nếu một lý thuyết $T$ có một mô hình, thì $T$ phi mâu thuẫn.
:::

::: proof
Cho $\mathfrak{A} \models T$. Nếu $T \vdash \bot$, thì $T \models \bot$ theo @thm:fnd-soundness, nên $\mathfrak{A} \models \bot$, điều này sai.
:::

::: lean cor:fnd-consistent-if-model
:::

Các tiên đề G1, G2 và G3 của @sec:fnd-practice tạo thành một lý thuyết phi mâu thuẫn: các số nguyên với phép cộng và hằng $0$ cho $e$ là một mô hình. Cùng phương pháp đó chỉ ra rằng một câu độc lập với một lý thuyết. Câu $\forall x \, \forall y \, (x \cdot y = y \cdot x)$ không phải là một định lý của G1, G2 và G3. Sáu hoán vị của $\{1, 2, 3\}$, với phép hợp thành cho $\cdot$ và ánh xạ đồng nhất cho $e$, là một mô hình của các tiên đề, và có hai hoán vị trong đó không giao hoán. Phủ định của câu này cũng không phải là một định lý, vì các số nguyên là một mô hình trong đó nó sai. Một lý thuyết không suy dẫn ra cả $\sigma$ lẫn $\neg \sigma$ với một câu $\sigma$ nào đó được gọi là *không đầy đủ*, và lý thuyết nhóm không đầy đủ theo nghĩa này.

Định lý đầy đủ của Gödel trong Chương 7 cho chiều ngược lại của @cor:fnd-consistent-if-model: mỗi lý thuyết phi mâu thuẫn đều có một mô hình. Chương 11 cho thấy giới hạn của phương pháp. Với các tiên đề của số học, mỗi chứng minh tính phi mâu thuẫn đều phải dùng nhiều hơn chính các tiên đề.

## Định lý suy diễn

Trong toán học ta chứng minh “nếu $\sigma$, thì $\varphi$” từ các tiên đề bằng cách thêm $\sigma$ làm một giả thiết mới. Quy tắc ${\to}\mathrm{I}$ biến điều này thành một định lý.

::: theorem thm:fnd-deduction (Định lý suy diễn)
Cho $T$ là một lý thuyết, $\sigma$ là một câu và $\varphi$ là một công thức. Khi đó $T \cup \{\sigma\} \vdash \varphi$ khi và chỉ khi $T \vdash \sigma \to \varphi$.
:::

::: proof
Đây là @prop:pnd-move-assumption cho các suy diễn bậc nhất, mà @sec:fnd-equality đã chuyển sang. Từ một phép suy dẫn của $\varphi$ với các giả thiết mở trong $T \cup \{\sigma\}$, một bước ${\to}\mathrm{I}$ rút bỏ các lá $\sigma$ cho $\sigma \to \varphi$, và ${\to}\mathrm{I}$ không có điều kiện nào. Ngược lại, ${\to}\mathrm{E}$ với một giả thiết $\sigma$ cho $\varphi$ từ $\sigma \to \varphi$.
:::

::: lean thm:fnd-deduction
:::

Trong hệ tính toán này chứng minh dùng được cho mỗi công thức $\sigma$, không chỉ cho các câu. Một giả thiết có một biến tự do $x$ vẫn là một mệnh đề về một giá trị của $x$, vì điều kiện biến riêng chặn ${\forall}\mathrm{I}$ trên $x$ ở phía dưới nó. Một số sách đọc một tiên đề có biến tự do là bao đóng phổ dụng của nó, như trong nhận xét sau @def:fol-model, và cho phép một phép suy dẫn suy ra $\forall x \, \varphi$ từ $\varphi$ trong mọi trường hợp. Các hệ Hilbert với quy tắc tổng quát hóa của @exr:fnd-hilbert thuộc loại này. Khi đó $P(x)$ “suy dẫn ra” $\forall x \, P(x)$, nhưng $P(x) \to \forall x \, P(x)$ không hằng đúng logic, và định lý suy diễn không đúng với giả thiết $P(x)$ (@exr:fnd-deduction-free). Khi các tiên đề là các câu, hai cách đọc trùng nhau, và đây là lý do các lý thuyết là các tập câu.

::: check chk:fnd-theories
1. Chỉ ra rằng lý thuyết $\{\forall x \, P(x), \exists x \, \neg P(x)\}$ mâu thuẫn bằng một phép suy dẫn của $\bot$.
2. Lý thuyết $\{\exists x \, \exists y \, \neg (x = y)\}$ có phi mâu thuẫn không? Nó có suy dẫn ra $\forall x \, \forall y \, (x = y)$ không?
3. Dùng @thm:fnd-deduction và RAA để chỉ ra rằng $T \vdash \sigma$ khi và chỉ khi $T \cup \{\neg \sigma\}$ mâu thuẫn, với mỗi câu $\sigma$.
:::
