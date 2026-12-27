---
title: "Khoảng trống trên đường thẳng hữu tỉ và trong trường số thực"
source: content/F8-model-theory/07-types-saturation/01-mtyp-opening.md
source_hash: "9cfe458f"
translator: agent
reviewed_by: ""
---

Câu hỏi mở đầu chương hỏi $\sqrt{2}$ nằm ở đâu trên đường thẳng hữu tỉ. Mục này viết câu trả lời thành một tập công thức, tìm thêm những tập cùng loại, và nêu các câu hỏi mà chương này trả lời. Như trong Chương 1, ta viết $a$ thay cho hằng $c_a$ của một tham số $a$.

## Khoảng trống tại căn bậc hai của hai

Trong thứ tự $(\mathbb{Q}, <)$, gọi $\Sigma(x)$ là tập các công thức
$$ q < x \quad \text{với } q \in \mathbb{Q} \text{ thỏa mãn } q \leq 0 \text{ hoặc } q^2 < 2, \qquad x < r \quad \text{với } r \in \mathbb{Q} \text{ thỏa mãn } r > 0 \text{ và } r^2 > 2 . $$
Mỗi công thức có một tham số trong $\mathbb{Q}$ và có biến tự do $x$.

*Mỗi phần hữu hạn của $\Sigma$ đều có nghiệm trong $\mathbb{Q}$.* Một phần hữu hạn chỉ nhắc tới hữu hạn cận dưới $q$ và hữu hạn cận trên $r$. Gọi $q_0$ là cận dưới lớn nhất và $r_0$ là cận trên nhỏ nhất trong các cận ấy. Khi đó $q_0 < r_0$, vì $q_0 < \sqrt{2} < r_0$. Thứ tự là trù mật, nên có một số hữu tỉ nằm giữa $q_0$ và $r_0$, và số này thỏa mãn phần hữu hạn đang xét. Nếu phần ấy không có cận dưới hoặc không có cận trên, ta dùng việc thứ tự không có điểm đầu mút.

*Không số hữu tỉ nào thỏa mãn toàn bộ $\Sigma$.* Cho $s \in \mathbb{Q}$. Khi đó $s^2 \neq 2$. Nếu $s \leq 0$ hoặc $s^2 < 2$, thì $s < x$ thuộc $\Sigma$, và $s$ không thỏa mãn công thức này. Trong trường hợp còn lại, $s > 0$ và $s^2 > 2$, nên $x < s$ thuộc $\Sigma$, và $s$ cũng không thỏa mãn công thức này.

Vậy $\Sigma$ mô tả một chỗ trong thứ tự mà không phần tử nào của thứ tự lấp vào. Trong $(\mathbb{R}, <)$, số $\sqrt{2}$ thỏa mãn toàn bộ $\Sigma$. Phép bao hàm của $(\mathbb{Q}, <)$ vào $(\mathbb{R}, <)$ là sơ cấp, vì các thứ tự trù mật có tính chất khử lượng từ (@thm:dfn-dlo-qe, @prop:qelm-elementary). Vậy một mở rộng sơ cấp lấp khoảng trống này.

## Những khoảng trống mà đường thẳng thực để ngỏ

Đường thẳng thực không lấp được mọi khoảng trống loại này. Gọi $\Sigma_0(x)$ là tập các công thức
$$ 0 < x \qquad \text{và} \qquad x < r \quad \text{với } r \in \mathbb{Q} \text{ thỏa mãn } r > 0 . $$
Mỗi phần hữu hạn đều có nghiệm trong $\mathbb{Q}$, đó là một số dương nhỏ. Không số thực nào thỏa mãn toàn bộ $\Sigma_0$, vì một số thực $s > 0$ lớn hơn một số hữu tỉ dương $r$ nào đó, và khi đó $s$ không thỏa mãn $x < r$.

Có một mở rộng sơ cấp của $(\mathbb{Q}, <)$ lấp cả khoảng trống này. Sắp thứ tự $\mathbb{Q} \times \mathbb{Q}$ theo tọa độ thứ nhất, và theo tọa độ thứ hai khi hai tọa độ thứ nhất bằng nhau. Thứ tự này là trù mật và không có điểm đầu mút. Ánh xạ $q \mapsto (q, 0)$ là một phép nhúng, nên là phép nhúng sơ cấp theo chính hai kết quả vừa dẫn. Phần tử $(0, 1)$ nằm trên $(0, 0)$ và nằm dưới mỗi $(r, 0)$ với $r > 0$. Vậy phần tử này thỏa mãn $\Sigma_0$.

Trong trường sắp thứ tự $(\mathbb{R}, +, -, \cdot, 0, 1, <)$, ta hoàn toàn không cần tham số. Ta viết $\underline{n}$ cho hạng thức $1 + \dots + 1$ có $n$ số hạng $1$. Đặt
$$ \Pi(x) = \{\underline{n} < x : n \in \mathbb{N}\} . $$
Mỗi phần hữu hạn đều có nghiệm trong $\mathbb{R}$, đó là một số lớn hơn số $n$ lớn nhất trong phần ấy. Không số thực nào thỏa mãn toàn bộ $\Pi$, vì các số thực có tính chất Archimedes. Chương 3 đã xây dựng các mở rộng sơ cấp của $\mathbb{R}$ có phần tử vô cùng lớn dưới dạng các siêu lũy thừa. Mục 7.2 chỉ ra rằng tính compact cho ta một mở rộng như vậy với mỗi tập công thức loại này.

## Khoảng trống trên mọi phần tử, và các câu hỏi

Trong mỗi cấu trúc vô hạn $\mathfrak{M}$, mỗi phần hữu hạn của $\{x \neq a : a \in M\}$ đều có nghiệm, còn toàn bộ tập này không có nghiệm nào trong $M$. Vậy ta chỉ có thể đòi hỏi một cấu trúc lấp các khoảng trống trên những tập tham số có ít phần tử hơn cấu trúc ấy. Thứ tự các số hữu tỉ lấp các khoảng trống trên những tập hữu hạn, còn thứ tự các số thực không lấp được mọi khoảng trống trên tập đếm được $\mathbb{Q}$, như $\Sigma_0$ cho thấy. Từ đó có ba câu hỏi.

1. Những tập công thức nào mô tả một phần tử của một mở rộng sơ cấp nào đó? Mục 7.2 trả lời câu hỏi này.
2. Có phải mỗi cấu trúc đều có một mở rộng sơ cấp lấp mọi khoảng trống trên những tập nhỏ hơn chính mở rộng ấy không? Hãy xem Mục 7.5 và 7.7.
3. Hai cấu trúc như vậy có cùng cỡ thì có đẳng cấu với nhau không? Mục 7.6 chứng minh rằng câu trả lời là “có” khi hai cấu trúc tương đương sơ cấp, và từ đó ta lại được định lý Cantor (@thm:dfn-cantor).

::: check chk:mtyp-opening

1. Viết ra một tập công thức trên $\mathbb{Q}$ mô tả vị trí của $\pi$ trong $(\mathbb{Q}, <)$. Bạn có thể dùng việc $\pi$ không phải là số hữu tỉ.
2. Nêu một phần hữu hạn của $\Pi$ và một nghiệm thực của phần ấy. Vì sao $\Pi$ không có nghiệm trong $\mathbb{R}$?
3. Trong $(\mathbb{Z}, <)$, có phải mỗi phần hữu hạn của $\{0 < x\} \cup \{x < n : n \in \mathbb{Z}, n > 0\}$ đều có nghiệm trong $\mathbb{Z}$ không?
:::
