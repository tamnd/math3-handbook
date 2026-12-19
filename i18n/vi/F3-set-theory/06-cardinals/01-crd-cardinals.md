---
title: Số thứ tự đầu và bản số
source: content/F3-set-theory/06-cardinals/01-crd-cardinals.md
source_hash: "afaa2d80"
translator: agent
reviewed_by: ""
---

F1, Chương 10 so sánh kích thước của các tập mà không đặt tên cho các kích thước. Hai tập cùng lực lượng khi có một song ánh nối chúng (@def:equinumerous), và $A \preceq B$ khi $A$ đơn ánh vào $B$ (@def:card-at-most). Mục này chọn một tập trong mỗi lớp các tập sắp thứ tự tốt được cùng lực lượng, một số thứ tự, và gọi nó là bản số của lớp đó.

## Điều F1 đã chứng minh

Ba sự kiện của F1 chuyển sang ZF mà không thay đổi, vì các chứng minh của chúng dựng các ánh xạ từ những ánh xạ đã cho.

1. Quan hệ cùng lực lượng có tính phản xạ, đối xứng và bắc cầu.
2. Nếu $A \preceq B$ và $B \preceq A$, thì $A$ và $B$ cùng lực lượng. Đây là định lý Schröder-Bernstein, @thm:schroeder-bernstein.
3. Không tập nào cùng lực lượng với tập lũy thừa của nó, và $A \preceq \mathcal{P}(A)$. Vậy $A \prec \mathcal{P}(A)$. Đây là định lý Cantor, @thm:cantor-power-set.

Quan hệ $A \approx B$ không phải là một quan hệ trên một tập, vì mỗi lớp các tập khác rỗng cùng lực lượng là một lớp thực sự. Để đặt tên cho một kích thước, ta muốn một tập trong mỗi lớp. Các số thứ tự của Chương 3 cho điều đó với mỗi tập có một thứ tự tốt.

## Số thứ tự đầu

Mỗi số thứ tự vô hạn cùng lực lượng với nhiều số thứ tự lớn hơn. Ánh xạ gửi $\omega$ tới $0$ và mỗi $n < \omega$ tới $n + 1$ là một song ánh từ $\omega + 1$ lên $\omega$. Theo cùng cách, $\omega \cdot 2$ và $\omega^2$ là đếm được. Các số thứ tự không cùng lực lượng với một số thứ tự nhỏ hơn là những số ta muốn.

::: definition def:crd-initial-ordinal (Số thứ tự đầu)
Một số thứ tự $\kappa$ là một **số thứ tự đầu** khi không số thứ tự $\alpha < \kappa$ nào cùng lực lượng với $\kappa$.
:::

::: lean def:crd-initial-ordinal
:::

Mỗi số tự nhiên $n$ là một số thứ tự đầu, vì một tập hữu hạn không cùng lực lượng với một tập con thực sự của chính nó, theo nguyên lý chuồng bồ câu của F1. Số thứ tự $\omega$ là một số thứ tự đầu, vì mỗi $n < \omega$ là hữu hạn còn $\omega$ thì không. Số thứ tự $\omega + 1$ không phải, theo song ánh ở trên.

::: proposition prop:crd-initial-limit (Các số thứ tự đầu vô hạn là giới hạn)
Mỗi số thứ tự đầu vô hạn là một số thứ tự giới hạn.
:::

::: proof
Cho $\alpha$ là một số thứ tự vô hạn. Khi đó $\omega \subseteq \alpha$. Ánh xạ $f$ trên $\alpha + 1$ với $f(\alpha) = 0$, $f(n) = n + 1$ với $n < \omega$, và $f(\beta) = \beta$ với $\omega \le \beta < \alpha$ là một song ánh từ $\alpha + 1$ lên $\alpha$. Vậy số thứ tự kế tiếp $\alpha + 1$ cùng lực lượng với số thứ tự nhỏ hơn $\alpha$, và nó không phải là số thứ tự đầu. Một số thứ tự vô hạn không bằng $0$, nên theo @prop:wo-three-kinds một số thứ tự đầu vô hạn là một giới hạn.
:::

::: lean prop:crd-initial-limit
:::

Chiều ngược lại sai: $\omega \cdot 2$ là một số thứ tự giới hạn, và nó đếm được.

## Bản số của một tập

::: proposition prop:crd-unique-initial (Một số thứ tự đầu cho mỗi kích thước)
Cho $A$ là một tập có một thứ tự tốt. Khi đó có đúng một số thứ tự đầu cùng lực lượng với $A$. Đó là số thứ tự nhỏ nhất cùng lực lượng với $A$.
:::

::: proof
Một thứ tự tốt trên $A$ có một kiểu thứ tự $\alpha$, theo @thm:wo-ordinal-type, và đẳng cấu là một song ánh từ $A$ lên $\alpha$. Vậy lớp các số thứ tự cùng lực lượng với $A$ khác rỗng, và nó có một phần tử nhỏ nhất $\kappa$, vì các số thứ tự được sắp thứ tự tốt. Nếu có $\beta < \kappa$ cùng lực lượng với $\kappa$, thì nó sẽ cùng lực lượng với $A$, trái với cách chọn $\kappa$. Vậy $\kappa$ là một số thứ tự đầu.

Cho $\kappa < \kappa'$ là hai số thứ tự đầu cùng lực lượng với $A$. Khi đó $\kappa$ và $\kappa'$ cùng lực lượng, và $\kappa'$ không phải là số thứ tự đầu. Vậy chỉ có một số như thế.
:::

::: lean prop:crd-unique-initial
:::

::: definition def:crd-cardinal (Bản số)
Một **bản số** là một số thứ tự đầu. Với một tập $A$ có một thứ tự tốt, bản số của $A$, viết là $|A|$, là số thứ tự nhỏ nhất cùng lực lượng với $A$.
:::

::: lean def:crd-cardinal
:::

Trong ZF không có tiên đề chọn, một số tập có thể không có thứ tự tốt nào, và khi đó $|A|$ không có nghĩa theo nghĩa của ta. Chương 7 chứng minh rằng tiên đề chọn cho mỗi tập một thứ tự tốt. Từ @sec:crd-exponentiation trở đi ta dùng tiên đề chọn, để mỗi tập có một bản số. Trước đó, mỗi tập nhận một bản số là một tập có một thứ tự tốt mà ta có thể gọi tên.

Với các tập hữu hạn, $|A|$ là số phần tử của F1, vì $|A| = n$ đúng khi $A$ cùng lực lượng với $n = \{0, 1, \dots, n - 1\}$. Như một bản số, $\omega$ được viết là $\aleph_0$, lực lượng của mỗi tập vô hạn đếm được. Trong chương này $\kappa$, $\lambda$ và $\mu$ chỉ các bản số. Khi một bản số là vô hạn, $\kappa$ và $\aleph_\alpha$ gọi tên cùng một tập với $\omega_\alpha$, và cách chọn chữ cho biết ta nhìn nó như thế nào.

::: proposition prop:crd-compare (Bản số so sánh kích thước)
Cho $A$ và $B$ là các tập có thứ tự tốt.

1. $|A| = |B|$ khi và chỉ khi $A$ và $B$ cùng lực lượng.
2. $|A| \le |B|$ khi và chỉ khi $A \preceq B$.
3. Với hai tập bất kỳ như thế, $A \preceq B$ hoặc $B \preceq A$.
:::

::: proof
1. Nếu $A \approx B$, thì $|A|$ và $|B|$ là các số thứ tự đầu cùng lực lượng với $A$, và chúng bằng nhau theo @prop:crd-unique-initial. Nếu $|A| = |B|$, thì $A \approx |A| = |B| \approx B$.

2. Nếu $|A| \le |B|$, thì $|A| \subseteq |B|$, và $A \approx |A| \subseteq |B| \approx B$ cho một đơn ánh từ $A$ vào $B$. Cho $A \preceq B$, và giả sử $|B| < |A|$. Khi đó $|B| \subseteq |A|$, nên $|B| \preceq |A|$. Cũng có $|A| \preceq |B|$, từ $A \preceq B$. Theo @thm:schroeder-bernstein, $|A|$ cùng lực lượng với số thứ tự nhỏ hơn $|B|$, và nó không phải là số thứ tự đầu. Điều này sai, nên $|A| \le |B|$.

3. Hai số thứ tự bất kỳ so sánh được, theo @thm:wo-comparison, nên $|A| \le |B|$ hoặc $|B| \le |A|$. Phần 2 kết thúc chứng minh.
:::

::: lean prop:crd-compare
:::

Phần 3 cần các thứ tự tốt. Không có chúng, việc so sánh được hai tập bất kỳ tương đương với tiên đề chọn. Hartogs chứng minh điều này năm 1915, bằng định lý của mục tiếp theo. F1 đã phát biểu nó ở @rem:card-axiom-of-choice.

::: pitfall
Số thứ tự $\omega + 1$ và bản số $|\omega + 1|$ là hai tập khác nhau. Số thứ tự $\omega + 1$ là $\omega \cup \{\omega\}$, còn $|\omega + 1| = \omega = \aleph_0$. Một số thứ tự là một bản số chỉ khi nó là số thứ tự đầu, và phần lớn các số thứ tự vô hạn thì không.
:::

::: check chk:crd-cardinals
1. Những số thứ tự nào sau đây là bản số: $7$, $\omega$, $\omega + 7$, $\omega \cdot 2$, $\omega^\omega$?
2. Cho $|\omega^2 + 3|$ và $|\{0, 2, 4, 6\}|$.
3. Viết một song ánh từ $\omega \cdot 2$ lên $\omega$.
:::
