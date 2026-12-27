---
title: "Họ mũ và độ lệch lớn trong P3"
source: content/P7-mathematical-statistics/01-models-sufficiency/10-smod-link.md
source_hash: "0ca6a59c"
translator: agent
reviewed_by: ""
---

## Phép nghiêng mũ và entropy cực đại {#sec:smod-link-entropy link=P3}

Cho $0 \in \Xi$ và $k = 1$. Khi đó phân phối của $T$ dưới $P_\eta$ là phân phối nghiêng của phân phối của $T$ dưới $P_0$ (@def:ldev-tilted). Ở đây $A(\eta) - A(0)$ là hàm sinh tích lũy của P3. Với một vectơ $T$, một điểm trong $\eta$ của $\Xi$ và một phân phối $Q$ bất kỳ trên $\mathcal{X}$ có $E_Q T = \nabla A(\eta)$ và có $\int \ln \frac{dQ}{dP_0} \, dQ$ hữu hạn, ta có
$$ \int \ln \frac{dQ}{dP_0} \, dQ = \int \ln \frac{dQ}{dP_\eta} \, dQ + \langle \eta, E_Q T \rangle - A(\eta) + A(0) . $$ {#eq:smod-entropy}
Số hạng đầu tiên ở vế phải là một entropy tương đối, nên nó ít nhất bằng $0$, và nó chỉ bằng $0$ với $Q = P_\eta$. Trong mọi phân phối có cùng trung bình của $T$, phân phối $P_\eta$ gần $P_0$ nhất theo entropy tương đối.

**Thống kê ngắn với mọi cỡ mẫu.** Một mẫu từ một họ mũ có $T$ liên tục có một thống kê đủ liên tục với $k$ thành phần, với mọi $n$. **Định lý Pitman-Koopman-Darmois** nói rằng, với các mật độ trơn và dương trên cùng một khoảng, không họ nào khác có tính chất này. Ta phát biểu dạng của Barndorff-Nielsen và Pedersen [@barndorffnielsenpedersen1968]. Cho $k < n$, và cho các phân phối trong $\mathcal{P}$ có mật độ dương $p_P$ với đạo hàm liên tục trên cùng một khoảng mở $I$. Cho $T \colon I^n \to \mathbb{R}^k$ liên tục, và cố định $P_0 \in \mathcal{P}$. Giả sử với mỗi $P \in \mathcal{P}$, tỉ số $\prod_i p_P(x_i)/p_{P_0}(x_i)$ là một hàm của $T(x)$ tại mọi điểm $x \in I^n$. Khi đó $\mathcal{P}$ là một họ mũ với nhiều nhất $k$ thống kê.

Có ba điều kiện quan trọng. Khoảng là như nhau với mọi phân phối: các phân phối đều trên $(0, \theta)$ có giá trị lớn nhất làm thống kê đủ. Ánh xạ $T$ liên tục, và điều này loại trừ phép gói của @lem:smod-one-number. Tỉ số là một hàm của $T$ tại mọi điểm, không chỉ hầu khắp nơi. Một bài tập bốn sao chứng minh trường hợp $k = 1$.
