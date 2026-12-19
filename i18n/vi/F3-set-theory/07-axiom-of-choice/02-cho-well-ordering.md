---
title: Định lý sắp thứ tự tốt
source: content/F3-set-theory/07-axiom-of-choice/02-cho-well-ordering.md
source_hash: "3f4eade5"
translator: agent
reviewed_by: ""
---

Chương 6 đã định nghĩa bản số của một tập có một thứ tự tốt. Những tập nào có một thứ tự tốt? Với tiên đề chọn, mọi tập đều có. Zermelo đã chứng minh điều này vào năm 1904 [@zermelo1904]. Ý tưởng của ông là liệt kê tập đó: chọn một phần tử đầu tiên, rồi chọn phần tử tiếp theo từ phần còn lại, và cứ thế đi qua các số thứ tự cho tới khi không còn gì.

::: theorem thm:cho-well-ordering (Định lý sắp thứ tự tốt)
Giả sử tiên đề chọn. Khi đó mỗi tập có một thứ tự tốt.
:::

Ta gọi mệnh đề mỗi tập có một thứ tự tốt là **định lý sắp thứ tự tốt**.

::: proof
Cho $A$ là một tập, và cho $f$ là một hàm chọn cho tập $\mathcal{P}(A) \setminus \{\emptyset\}$. Tập $A$ không phải là phần tử của chính nó, nên ta có thể dùng nó làm dấu kết thúc danh sách. Bằng đệ quy siêu hạn (@thm:tfr-recursion), với mỗi số thứ tự $\alpha$, định nghĩa

$$
a_\alpha = \begin{cases} f(A \setminus \{a_\beta : \beta < \alpha\}) & \text{nếu tập này khác rỗng,} \\ A & \text{trong trường hợp còn lại.} \end{cases}
$$

Giả sử $a_\alpha \ne A$ với mỗi $\alpha < h(A)$, số Hartogs của @thm:crd-hartogs. Khi đó mỗi $a_\alpha$ với $\alpha < h(A)$ là một phần tử của $A$ khác mọi $a_\beta$ với $\beta < \alpha$. Vậy $\alpha \mapsto a_\alpha$ là một đơn ánh từ $h(A)$ vào $A$. Điều này mâu thuẫn với @thm:crd-hartogs. Vậy có một $\theta$ nhỏ nhất với $a_\theta = A$. Khi đó $A = \{a_\beta : \beta < \theta\}$, và ánh xạ $\beta \mapsto a_\beta$ là một song ánh từ $\theta$ lên $A$. Thứ tự $a_\beta < a_\gamma$ khi và chỉ khi $\beta < \gamma$ là một thứ tự tốt trên $A$, vì nó là một bản sao của thứ tự của $\theta$.
:::

::: lean thm:cho-well-ordering
:::

@fig:cho-zermelo cho thấy phép đệ quy trên một tập bảy điểm. Hàm chọn thực hiện mọi lần chọn cùng một lúc, trước khi phép đệ quy bắt đầu. Đây là điểm mấu chốt của chứng minh: phép đệ quy cần một quy tắc cho mỗi bước, và $f$ chính là quy tắc đó.

::: figure fig:cho-zermelo {fig=f3-cho-zermelo width=0.7}
Phép đệ quy của @thm:cho-well-ordering trên một tập $A$ gồm bảy điểm. Ở bước $\alpha$, hàm chọn $f$ chọn $a_\alpha$ từ các điểm chưa được liệt kê. Danh sách $a_0, a_1, \dots, a_6$ là một thứ tự tốt của $A$ có kiểu $7$.
:::

Chứng minh cho nhiều hơn một thứ tự tốt. Số thứ tự $\theta$ cùng lực lượng với $A$, nên mỗi tập có một bản số $|A|$ theo nghĩa của @def:crd-cardinal. Với tiên đề chọn, Chương 6 áp dụng cho mọi tập, chứ không chỉ cho các tập có sẵn một thứ tự tốt.

::: corollary cor:cho-cardinal (Mỗi tập có một bản số)
Giả sử tiên đề chọn. Khi đó mỗi tập $A$ cùng lực lượng với một bản số duy nhất $|A|$, và với hai tập bất kỳ $A$ và $B$, $|A| \le |B|$ khi và chỉ khi có một đơn ánh từ $A$ vào $B$.
:::

::: proof
Theo @thm:cho-well-ordering, $A$ có một thứ tự tốt, và @prop:crd-compare cho phần còn lại.
:::

::: lean cor:cho-cardinal
:::

Không ai có thể viết ra một thứ tự tốt của $\mathbb{R}$. Định lý nói rằng một thứ tự như thế tồn tại, và chứng minh của nó không nói cách tìm ra nó.

::: check chk:cho-well-ordering
1. Hãy chạy phép đệ quy của chứng minh trên $A = \{1, 2, 3\}$ với hàm chọn $f(X) = \max X$. Thứ tự tốt là gì, và $\theta$ là gì?
2. Vì sao phép đệ quy dùng $A$ làm dấu kết thúc, mà không dùng $\emptyset$?
3. Với hàm chọn $f(X) = \min X$ trên các tập con khác rỗng của $\omega$, $\theta$ là gì khi $A = \omega$?
:::
