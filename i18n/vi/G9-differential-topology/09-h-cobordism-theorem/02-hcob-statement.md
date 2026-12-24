---
title: "Phát biểu định lý"
source: content/G9-differential-topology/09-h-cobordism-theorem/02-hcob-statement.md
source_hash: "04479804"
translator: agent
reviewed_by: ""
---

::: definition def:hcob-h-cobordism (h-cobordism) {lean="none: Mathlib không có quan hệ cobordism"}
Cho $W$ là một [[cobordism|cobordism]] từ $V$ đến $V'$, tức là một đa tạp compact với $\partial W = V \sqcup V'$. Nó là một **h-cobordism** nếu các phép bao hàm $V \to W$ và $V' \to W$ là các tương đương đồng luân. Nếu có một h-cobordism như thế thì ta nói $V$ và $V'$ *h-cobordant* với nhau.
:::

Chữ h là viết tắt của "homotopy", nghĩa là đồng luân. Như trước, $n$ là số chiều của $W$, nên $V$ và $V'$ có số chiều $n - 1$. Một hình trụ là một h-cobordism. Nếu $V = \emptyset$ thì một h-cobordism $W$ là rỗng, và $V'$ cũng rỗng. Ta không xét trường hợp này. Theo định nghĩa, một không gian *đơn liên* thì khác rỗng và liên thông đường.

Với một h-cobordism, ta có $H_*(W, V) = 0$ và $H_*(W, V') = 0$, theo dãy khớp của cặp (@prop:exc-pair-sequence). Đây là điều kiện mà ta tính được. Khi các nhóm cơ bản tầm thường, điều kiện này tương đương với định nghĩa.

::: proposition prop:hcob-homology-form (Chỉ cần đồng điều) {lean="none: Mathlib không có đồng điều tương đối của một cặp đa tạp"}
Cho $W$ là một đa tạp compact với $\partial W = V \sqcup V'$, và giả sử $W$, $V$ và $V'$ đơn liên. Khi đó các điều sau tương đương.

1. Đa tạp $W$ là một h-cobordism.
2. $H_*(W, V) = 0$.
3. $H_*(W, V') = 0$.
:::

Ta vừa nói ở trên rằng điều 1 kéo theo điều 2 và điều 3. Sự tương đương của điều 2 và điều 3 là @exr:hcob-other-side. Bước đi từ điều 2 và điều 3 trở lại điều 1 là một định lý của Whitehead mà ta không chứng minh. Xét một ánh xạ giữa hai không gian đơn liên tương đương đồng luân với các phức CW. Nếu ánh xạ này cảm sinh các đẳng cấu trên mọi nhóm đồng điều thì nó là một tương đương đồng luân [@hatcher2002, Mục 4.2; @whitehead1949]. Ta chỉ dùng định lý đó cho từ "h-cobordism". Định lý tiếp theo có giả thiết về đồng điều, và chứng minh của nó không cần định lý Whitehead.

::: theorem thm:hcob-h-cobordism (Smale) {lean="none: Mathlib không có phân tích quai"}
Cho $W$ là một đa tạp compact có số chiều $n \geq 6$ với $\partial W = V \sqcup V'$. Giả sử $W$, $V$ và $V'$ đơn liên, và giả sử $H_*(W, V; \mathbb{Z}) = 0$. Khi đó có một vi phôi
$$ W \to V \times [0, 1] $$ {#eq:hcob-cylinder}
biến mỗi $x \in V$ thành $(x, 0)$. Nói riêng, $V'$ vi phôi với $V$.
:::

Đây là **định lý h-cobordism** của Smale [@smale1962]. Chứng minh kéo dài qua bốn mục tiếp theo và kết thúc trong @sec:hcob-matrix. Bảng sau cho biết mỗi giả thiết được dùng ở đâu. Hãy trở lại bảng này khi bạn đã đọc xong chứng minh.

| Giả thiết | Được dùng ở đâu | Cho điều gì |
| --- | --- | --- |
| $W$ compact | @cor:hndl-existence | hữu hạn quai |
| $W$, $V$ và $V'$ liên thông | @prop:hndl-one-zero-handle | không có quai chỉ số $0$ và $n$ |
| $\pi_1(W) = 1$ | @prop:hcob-index-0-1 | các 1-quai được đổi lấy các 3-quai |
| $\pi_1(V) = 1$ | @lem:hcob-levels | phần bù của một mặt cầu đai là đơn liên, nên có các đĩa Whitney |
| $\pi_1(V') = 1$ | như trên, nhìn từ phía trên | hai chỉ số cuối cùng |
| $H_*(W, V) = 0$ | @thm:hcob-basis | các ma trận trở thành các ma trận đơn vị |
| $n \geq 6$ | @thm:hcob-second-cancellation | một mức có số chiều ít nhất là $5$, và đủ chỗ cho các chỉ số $2$ và $3$ |

Nếu thiếu một giả thiết thì sao? Khi $H_*(W, V) \neq 0$, kết luận là sai, vì một hình trụ có đồng điều tương đối bằng $0$. Với các nhóm cơ bản, có các phản ví dụ trong @sec:hcob-spheres và @sec:hcob-limits. Trong số chiều $5$, định lý này sai với các đa tạp trơn.

::: pitfall pit:hcob-only-ends (Hai đầu giống nhau là chưa đủ)
Biết rằng $V$ và $V'$ vi phôi với nhau là chưa đủ. Hãy lấy tổng liên thông của $S^5 \times [0, 1]$ với $S^3 \times S^3$. Đó là một cobordism từ $S^5$ đến $S^5$, đơn liên và có hai đầu đơn liên. Nhưng $H_3(W, V) = \mathbb{Z}^2$, và $W$ không phải là hình trụ.
:::

::: check chk:hcob-statement
1. Cho $V$ đơn liên và $W = V \times [0, 1]$. Hãy kiểm tra từng giả thiết của @thm:hcob-h-cobordism.
2. Đĩa $D^n$ bỏ đi một quả cầu mở ở phần trong có phải là một h-cobordism không? Đó là h-cobordism từ đâu đến đâu?
3. Với một cobordism mà mỗi đầu $V$ và $V'$ có hai thành phần, bạn cần hàng nào của bảng?
:::
