---
title: "Một tập gặp lại chính nó sớm đến đâu"
source: content/N16-ergodic-theory/02-recurrence/05-prc-return-bounds.md
source_hash: "59eabe98"
translator: agent
reviewed_by: ""
---

Khi nào những điểm đầu tiên của $A$ trở lại? Ta xét các số $n$ có $\mu(A \cap T^{-n}A) > 0$: tại một thời điểm như vậy, một phần có độ đo dương của $A$ lại ở trong $A$. Cho $(X, \mathcal{B}, \mu, T)$ là một hệ và $\mu(A) > 0$.

::: proposition prop:prc-soon (Quay lại sớm)
Có một $n$ với $1 \le n \le \frac{1}{\mu(A)}$ và $\mu(A \cap T^{-n}A) > 0$.
:::

::: proof
Cho $N = \lfloor 1/\mu(A) \rfloor$. Có $N + 1$ tập $A, T^{-1}A, \dots, T^{-N}A$, với tổng độ đo $(N + 1)\mu(A) > 1$. Vậy hai trong số đó, chẳng hạn $T^{-i}A$ và $T^{-j}A$ với $i < j$, giao nhau theo một tập có độ đo dương. Giao này là $T^{-i}(A \cap T^{-(j-i)}A)$, nên nó có độ đo của $A \cap T^{-(j-i)}A$, và $1 \le j - i \le N$.
:::

Không có cận nào tốt hơn mà chỉ phụ thuộc vào $\mu(A)$ (@exr:prc-soon-sharp). Với $A = [0, 0.1)$ cận này là $10$, và phép quay vàng có lần quay lại đầu tiên tại thời điểm $5$.

Tập $R_A = \{ n \ge 1 : \mu(A \cap T^{-n}A) > 0 \}$ là vô hạn theo @thm:prc-poincare. Các khoảng hở của nó cũng có độ dài bị chặn.

::: definition def:prc-syndetic (Tập syndetic)
Một **tập syndetic** là một tập $S$ gồm các số nguyên dương sao cho có một $L$ mà mỗi khối gồm $L$ số nguyên dương liên tiếp đều chứa một phần tử của $S$.
:::

Các bội của $7$ tạo thành một tập syndetic, còn các số chính phương thì không.

::: theorem thm:prc-difference (Các thời gian quay lại của một tập là syndetic)
Cho $(X, \mathcal{B}, \mu, T)$ là một hệ và $\mu(A) > 0$. Khi đó tập $R_A$ các $n \ge 1$ có $\mu(A \cap T^{-n}A) > 0$ là syndetic.
:::

::: proof
Xét các họ $0 = n_1 < n_2 < \dots < n_k$ mà với chúng các tập $T^{-n_i}A$ đôi một chỉ giao nhau theo các tập không. Khi đó $k \mu(A) \le 1$, nên ta lấy được một họ có $k$ lớn nhất. Cho $m \ge 1$ và $n = m + n_k$. Vì $n > n_k$, họ có thêm $n$ không còn thỏa mãn điều kiện nữa. Vậy $T^{-n}A$ giao với một $T^{-n_i}A$ nào đó theo một tập có độ đo dương, và như trên $n - n_i \in R_A$. Số này nằm giữa $m$ và $m + n_k$. Do đó $L = n_k + 1$ dùng được cho mỗi khối.
:::

Với phép quay vàng và $A = [0, 0.1)$, tập $R_A$ gồm các $n$ mà $n\alpha$ cách một số nguyên không quá $0.1$: $5, 8, 13, 21, 26, 29, 34, 42, 47, 50, 55, \dots$ Các khoảng hở ở đây là $3$, $5$ và $8$. Số $L$ phụ thuộc vào $T$, chứ không chỉ vào $\mu(A)$: nó lớn với một phép quay theo một góc nhỏ.

Định lý Khinchin trong Chương 3 nói rằng $\mu(A \cap T^{-n}A) > \mu(A)^2 - \varepsilon$ với một tập syndetic các thời điểm. Chương 11 nghiên cứu $A \cap T^{-n}A \cap \dots \cap T^{-kn}A$. Mục sau làm điều này mà không cần độ đo.

::: check chk:prc-return-bounds
1. Tập các số nguyên $n \ge 1$ có một số chẵn chữ số thập phân có là syndetic không?
2. Tìm $R_A$ cho ánh xạ nhân đôi và $A = [0, \frac12)$, và cho $A = [0, \frac14) \cup [\frac12, \frac34)$ và phép quay theo $\frac14$.
:::
