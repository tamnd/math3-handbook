---
title: Sự tương đương
source: content/F3-set-theory/07-axiom-of-choice/04-cho-equivalence.md
source_hash: "3f58613f"
translator: agent
reviewed_by: ""
---

Mục 7.2 và Mục 7.3 đã chứng minh định lý sắp thứ tự tốt và bổ đề Zorn từ tiên đề chọn. Mục này chứng minh các chiều ngược lại, và thêm một mệnh đề thứ tư: hai tập bất kỳ so sánh được về lực lượng. Cả bốn chứng minh đều chạy trong ZF, không dùng tiên đề chọn ngoài mệnh đề đã được giả sử.

::: proposition prop:cho-comparability (Tính so sánh được cho các thứ tự tốt)
Trên ZF, giả sử với hai tập bất kỳ $A$ và $B$, có một đơn ánh từ $A$ vào $B$ hoặc có một đơn ánh từ $B$ vào $A$. Khi đó mỗi tập có một thứ tự tốt.
:::

::: proof
Cho $A$ là một tập, và cho $h(A)$ là số Hartogs của nó, từ @thm:crd-hartogs. Theo định nghĩa, không có đơn ánh nào từ $h(A)$ vào $A$. Theo giả thiết, có một đơn ánh từ $A$ vào $h(A)$. Cho $i \colon A \to h(A)$ là đơn ánh, và định nghĩa $a \prec b$ khi và chỉ khi $i(a) < i(b)$. Ánh xạ $i$ là một đẳng cấu từ $(A, \prec)$ lên một tập con của số thứ tự $h(A)$. Một tập con của một tập được sắp thứ tự tốt thì được sắp thứ tự tốt, nên $\prec$ là một thứ tự tốt trên $A$.
:::

::: lean prop:cho-comparability
:::

Chứng minh dùng định lý Hartogs, định lý này không cần tiên đề chọn. Hartogs làm việc trong các tiên đề của Zermelo không có tiên đề chọn, và bài báo của ông đưa ra chứng minh này [@hartogs1915].

::: theorem thm:cho-equivalence (Tiên đề chọn, sắp thứ tự tốt, bổ đề Zorn và tính so sánh được) {lean="none: Lean luôn có tiên đề chọn, nên một sự tương đương trên ZF không có dạng trong Lean, và mỗi mệnh đề là một định lý của Lean"}
Trên ZF, các mệnh đề sau tương đương.

1. Tiên đề chọn.
2. Định lý sắp thứ tự tốt: mỗi tập có một thứ tự tốt.
3. Bổ đề Zorn: mỗi tập sắp thứ tự bộ phận trong đó mỗi xích có một cận trên thì có một phần tử tối đại.
4. Tính so sánh được: với hai tập bất kỳ $A$ và $B$, có một đơn ánh từ $A$ vào $B$ hoặc có một đơn ánh từ $B$ vào $A$.
:::

::: proof
1 kéo theo 2 là @thm:cho-well-ordering, và 1 kéo theo 3 là @thm:cho-zorn.

2 kéo theo 1. Cho $\mathcal{F}$ là một tập gồm các tập khác rỗng, và cho $\prec$ là một thứ tự tốt trên $\bigcup \mathcal{F}$. Gọi $f(X)$ là phần tử nhỏ nhất của $X$ theo $\prec$. Khi đó $f$ là một hàm chọn, và tiên đề tách định nghĩa nó mà không cần tiên đề chọn.

3 kéo theo 1. Cho $\mathcal{F}$ là một tập gồm các tập khác rỗng. Cho $P$ là tập các hàm chọn bộ phận: các hàm $g$ với $\operatorname{dom} g \subseteq \mathcal{F}$ và $g(X) \in X$ với mỗi $X \in \operatorname{dom} g$. Sắp $P$ theo quan hệ bao hàm, như các tập cặp. Hàm rỗng thuộc $P$. Với một xích $C$ trong $P$, hai phần tử bất kỳ của $C$ trùng nhau ở chỗ cả hai cùng xác định, vì phần tử này chứa phần tử kia. Vậy $\bigcup C$ là một hàm, và nó thuộc $P$ và là một cận trên của $C$. Theo bổ đề Zorn, $P$ có một phần tử tối đại $g$. Nếu có $X \in \mathcal{F}$ không thuộc $\operatorname{dom} g$, hãy chọn một $x \in X$. Khi đó $g \cup \{(X, x)\}$ thuộc $P$ và lớn hơn $g$. Vậy $\operatorname{dom} g = \mathcal{F}$, và $g$ là một hàm chọn.

2 kéo theo 4. Cho $A$ và $B$ có các thứ tự tốt. Khi đó $|A|$ và $|B|$ là các số thứ tự, và một trong hai là tập con của số kia. Nếu $|A| \subseteq |B|$ thì $A \approx |A| \subseteq |B| \approx B$, nên có một đơn ánh từ $A$ vào $B$. Trong trường hợp còn lại, có một đơn ánh từ $B$ vào $A$.

4 kéo theo 2 là @prop:cho-comparability.

Vậy 1, 2 và 4 tương đương, và 3 tương đương với 1. Điều này chứng minh mọi mũi tên của @fig:cho-opening.
:::

Trong chứng minh 3 kéo theo 1, bước “chọn một $x \in X$” là một lần chọn từ một tập, và không cần tiên đề nào (Mục 7.1). Bổ đề Zorn thực hiện vô hạn lần chọn cùng một lúc.

::: pitfall
Sự tương đương đúng trên ZF, chứ không đúng trên một lý thuyết yếu hơn. Mỗi chứng minh ở trên dùng tiên đề thay thế hoặc tiên đề tập lũy thừa. Chứng minh của 1 kéo theo 2 dùng định lý Hartogs, định lý này dùng tiên đề thay thế để gom các kiểu thứ tự. Vậy định lý nói rằng: khi có mặt các tiên đề khác của ZF, mỗi mệnh đề trong bốn mệnh đề kéo theo các mệnh đề còn lại.
:::

::: check chk:cho-equivalence
1. Trong chứng minh 3 kéo theo 1, vì sao hợp của một xích các hàm chọn bộ phận là một hàm?
2. Mệnh đề nào của @thm:cho-equivalence là điều mà chứng minh của @prop:crd-compare trong Chương 6 cần đến, để so sánh lực lượng của hai tập bất kỳ?
3. Giả sử định lý sắp thứ tự tốt. Hãy đưa ra một hàm chọn cho các tập con khác rỗng của $\mathbb{R}$, theo một thứ tự tốt của $\mathbb{R}$.
:::
