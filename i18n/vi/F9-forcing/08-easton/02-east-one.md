---
title: "Từng bản số một"
source: content/F9-forcing/08-easton/02-east-one.md
source_hash: "f2cd6d41"
translator: agent
reviewed_by: ""
---

Ta bắt đầu với một bản số chính quy $\kappa$. Theo @thm:pcar-add-subsets, poset $\operatorname{Fn}(\lambda \times \kappa, 2, \kappa)$ làm cho $2^\kappa = \lambda$ và giữ nguyên mọi bản số. Điều gì xảy ra với $2^\mu$ đối với các bản số $\mu$ khác? Ở dưới $\kappa$ không có gì thay đổi. Ở trên $\kappa$ phải có thay đổi. Nếu $2^{\aleph_1} = \aleph_5$, thì luật thứ tự cho $2^{\aleph_2} \ge \aleph_5$, nên GCH cũng không đúng tại $\aleph_2$.

::: theorem thm:east-one (Một giá trị)
Giả sử GCH đúng trong $M$. Trong $M$ cho $\kappa$ là một bản số chính quy vô hạn, và cho $\lambda > \kappa$ là một bản số thỏa mãn $\operatorname{cf}(\lambda) > \kappa$. Đặt $\mathbb{P} = \operatorname{Fn}(\lambda \times \kappa, 2, \kappa)^M$, và cho $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$. Khi đó $M$ và $M[G]$ có cùng các bản số và cùng các độ đồng cuối. Với mỗi bản số vô hạn $\mu$, các khẳng định sau đúng trong $M[G]$.

1. Nếu $\mu < \kappa$, thì $2^\mu = \mu^+$, và $\mu$ có cùng các tập con như trong $M$.
2. Nếu $\kappa \le \mu < \lambda$ và $\operatorname{cf}(\lambda) > \mu$, thì $2^\mu = \lambda$. Nói riêng, $2^\kappa = \lambda$.
3. Nếu $\kappa \le \mu < \lambda$ và $\operatorname{cf}(\lambda) \le \mu$, thì $2^\mu = \lambda^+$.
4. Nếu $\mu \ge \lambda$, thì $2^\mu = \mu^+$.
:::

::: proof
Trong $M$, ta có $2^{<\kappa} = \kappa$ do GCH. Vậy @thm:pcar-add-subsets cho các khẳng định về các bản số và các độ đồng cuối, khẳng định về các tập con của $\mu < \kappa$, và bất đẳng thức $2^\kappa \ge \lambda$ trong $M[G]$.

*Phần 1.* Một song ánh trong $M$ từ $\mu^+$ lên $\mathcal{P}(\mu)$ vẫn là một song ánh như vậy trong $M[G]$, vì $\mathcal{P}(\mu)$ là cùng một tập. Bản số $\mu^+$ cũng không đổi.

*Một chặn trên cho các phần còn lại.* Ta làm việc trong $M$ và tính toán bằng @prop:cof-gch-powers. Vì $\kappa < \operatorname{cf}(\lambda)$, ta có $\lambda^\kappa = \lambda$. Mỗi điều kiện khác rỗng là tập giá trị của một hàm từ $\kappa$ vào $(\lambda \times \kappa) \times 2$, nên $|\mathbb{P}| \le \lambda^\kappa = \lambda$. Theo @cor:pcar-fn, poset này có điều kiện $(2^{<\kappa})^+$-xích, tức là điều kiện $\kappa^+$-xích. Cho $\mu \ge \kappa$. Khi đó $\mathbb{P}$ cũng có điều kiện $\mu^+$-xích. Theo @prop:pcar-power-bound, bản số $2^\mu$ trong $M[G]$ không vượt quá bản số $\lambda^\mu$ của $M$. Bản số này là
$$ (\lambda^\mu)^M = \begin{cases} \lambda & \text{nếu } \mu < \operatorname{cf}(\lambda), \\ \lambda^+ & \text{nếu } \operatorname{cf}(\lambda) \le \mu < \lambda, \\ \mu^+ & \text{nếu } \lambda \le \mu . \end{cases} $$ {#eq:east-power}

*Các chặn dưới.* Ta làm việc trong $M[G]$. Nếu $\kappa \le \mu < \lambda$, thì luật thứ tự cho $2^\mu \ge 2^\kappa \ge \lambda$. Trong phần 2, chặn trên là $\lambda$, và ta có đẳng thức. Trong phần 3, ta có $\operatorname{cf}(\lambda) \le \mu < \operatorname{cf}(2^\mu)$ theo luật độ đồng cuối. Vậy $2^\mu \ne \lambda$, và do đó $2^\mu \ge \lambda^+$. Đây chính là chặn trên. Trong phần 4, định lý Cantor cho $2^\mu \ge \mu^+$.
:::

Nói bằng lời: từ $\kappa$ trở lên, $2^\mu$ là bản số nhỏ nhất mà hai luật cho phép khi đã biết $2^\kappa = \lambda$. Giá trị vẫn là $\lambda$ chừng nào hai luật còn cho phép. Nếu $\lambda$ là kỳ dị, thì giá trị tăng một bước lên $\lambda^+$ khi $\mu$ đạt đến độ đồng cuối của $\lambda$. Từ $\lambda$ trở lên, GCH lại đúng.

Ta không thể làm yếu giả thiết $\operatorname{cf}(\lambda) > \kappa$, vì luật độ đồng cuối áp dụng cho $2^\kappa = \lambda$ chính là giả thiết này.

::: example ex:east-values (Ba cách chọn cho lũy thừa của ℵ₁)
Cho $\kappa = \aleph_1$. Ta lấy ba giá trị của $\lambda$. Với mỗi giá trị, định lý cho các lũy thừa trong bảng.

| $\lambda$ | $2^{\aleph_0}$ | $2^{\aleph_1}$ | $2^{\aleph_2}$ | $2^{\aleph_3}$ | $2^{\aleph_4}$ | $2^{\aleph_\omega}$ |
|---|---|---|---|---|---|---|
| $\aleph_4$ | $\aleph_1$ | $\aleph_4$ | $\aleph_4$ | $\aleph_4$ | $\aleph_5$ | $\aleph_{\omega + 1}$ |
| $\aleph_{\omega + 1}$ | $\aleph_1$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 1}$ |
| $\aleph_{\omega_2}$ | $\aleph_1$ | $\aleph_{\omega_2}$ | $\aleph_{\omega_2 + 1}$ | $\aleph_{\omega_2 + 1}$ | $\aleph_{\omega_2 + 1}$ | $\aleph_{\omega_2 + 1}$ |

*Hàng thứ nhất.* Bản số $\lambda = \aleph_4$ là chính quy. Vậy $2^\mu = \aleph_4$ với $\mu = \aleph_1, \aleph_2, \aleph_3$, và GCH đúng từ $\aleph_4$ trở lên.

*Hàng thứ hai.* Bản số $\aleph_{\omega + 1}$ cũng là chính quy. Mọi $\mu$ từ $\aleph_1$ đến $\aleph_\omega$ đều nhỏ hơn bản số này, nên tất cả chúng có lũy thừa là $\aleph_{\omega + 1}$.

*Hàng thứ ba.* Ở hàng này $\operatorname{cf}(\lambda) = \aleph_2$. Độ đồng cuối này lớn hơn $\aleph_1$, nên $2^{\aleph_1} = \lambda$ là có thể. Tại $\mu = \aleph_2$, luật độ đồng cuối cấm giá trị $\lambda$, và lũy thừa là $\lambda^+$. Lũy thừa giữ nguyên giá trị đó cho đến $\mu = \lambda$.
:::

Bây giờ ta có thể lấy $M[G]$ làm mô hình nền mới và thay đổi giá trị tại một bản số thứ hai không? Nếu $\lambda > \kappa^+$, thì GCH sai trong $M[G]$, nên @thm:east-one không áp dụng được lần nữa. Còn @thm:pcar-add-subsets chỉ cần $2^{<\kappa} = \kappa$ tại bản số thứ hai. Mục tiếp theo cho thấy giả thiết này quyết định tất cả.

::: check chk:east-one
1. Cho $\kappa = \aleph_0$ và $\lambda = \aleph_{\omega_1}$. Tìm $2^{\aleph_0}$, $2^{\aleph_1}$ và $2^{\aleph_{\omega_1}}$ trong $M[G]$.
2. Chứng minh trên dùng điều kiện $\mu^+$-xích với $\mu > \kappa$. Vì sao $\mathbb{P}$ có điều kiện này?
3. Cho $\kappa = \aleph_1$ và $\lambda = \aleph_\omega$, trái với giả thiết của định lý. Chỉ ra rằng $2^{\aleph_1} = \aleph_{\omega + 1}$ trong $M[G]$.
:::
