---
title: "Phát biểu"
source: content/F11-homotopy-type-theory/10-freudenthal-suspension/02-freu-statement.md
source_hash: "1bb1c87c"
translator: agent
reviewed_by: ""
---

Cố định một kiểu có điểm gốc $(X, x_0)$ trong $\mathcal{U}_i$. Ta lấy cực bắc $\mathrm{N}$ làm điểm gốc của phép treo $\Sigma X$. Ta đặt tên cho các luật nghịch đảo của @sec:pths-concatenation với một đường $p$:
$$ \iota_p : p \bullet p^{-1} = \mathrm{refl} , \qquad \iota'_p : p^{-1} \bullet p = \mathrm{refl} . $$
Cả hai được định nghĩa bằng quy nạp đường trên $p$, với giá trị $\mathrm{refl}$ tại $\mathrm{refl}$. Trong chương này, ta viết $m_x := \mathrm{merid}(x) : \mathrm{N} = \mathrm{S}$ với $x : X$.

::: definition def:freu-unit (Ánh xạ đơn vị của phép treo) {lean="none: Lean has no higher inductive types, so the suspension of a type and its meridians have no counterpart there"}
**Ánh xạ đơn vị của phép treo** của $(X, x_0)$ là ánh xạ
$$ \sigma : X \to \Omega(\Sigma X, \mathrm{N}) , \qquad \sigma(x) := m_x \bullet m_{x_0}^{-1} . $$
Nó bảo toàn điểm gốc nhờ đường $\sigma_0 := \iota_{m_{x_0}} : \sigma(x_0) = \mathrm{refl}_{\mathrm{N}}$.
:::

Vòng $\sigma(x)$ đi từ $\mathrm{N}$ tới $\mathrm{S}$ dọc theo kinh tuyến của $x$, rồi quay lại dọc theo kinh tuyến của $x_0$ (@fig:freu-sigma). Đây chính là ánh xạ $\sigma$ của @sec:hits-suspensions, với cùng công thức, nên định nghĩa này chỉ đặt tên cho nó và cho nó đường bảo toàn điểm gốc. Đường $\sigma_0$ là một luật nghịch đảo chứ không phải một phán đoán: $m_{x_0} \bullet m_{x_0}^{-1}$ không tính được tiếp, vì phép nối chỉ tính được khi đường thứ hai là $\mathrm{refl}$.

::: figure fig:freu-sigma {fig=f11-freu-sigma width=0.6}
Phép treo của $X$ với hai cực của nó. Vòng $\sigma(x)$ đi dọc theo kinh tuyến $m_x$ từ $\mathrm{N}$ tới $\mathrm{S}$, rồi quay lại dọc theo kinh tuyến $m_{x_0}$ của điểm gốc.
:::

Vì sao $\sigma$ được gọi là đơn vị? Theo phần 1 của @thm:hits-suspension-loops, một ánh xạ bảo toàn điểm gốc $(f, f_0) : \Sigma X \to_\bullet (B, b_0)$ tương ứng với một ánh xạ bảo toàn điểm gốc $X \to_\bullet \Omega(B, b_0)$, mà thành phần thứ nhất bằng $x \mapsto f_0^{-1} \bullet \mathrm{ap}_f(\sigma(x)) \bullet f_0$. Lấy $B := \Sigma X$, $b_0 := \mathrm{N}$ và $(f, f_0) := (\mathrm{id}, \mathrm{refl})$. Vì $q \bullet \mathrm{refl} \equiv q$ và $\mathrm{refl}^{-1} \equiv \mathrm{refl}$, công thức cho $\mathrm{refl} \bullet \mathrm{ap}_{\mathrm{id}}(\sigma(x))$. Theo $\mathrm{lu}$ và phần 4 của @prop:pths-ap-laws, hạng thức này bằng $\sigma(x)$. Vậy $\sigma$ là ánh xạ tương ứng với ánh xạ đồng nhất của $\Sigma X$.

## Định lý phát biểu bằng lời

Nội dung của **định lý treo Freudenthal** (@thm:freu-freudenthal) là: nếu $X$ là $n$-liên thông với $n \ge 0$ thì $\sigma$ là $2n$-liên thông. Mỗi thớ $\mathrm{fib}_\sigma(u)$ của một vòng $u : \mathrm{N} = \mathrm{N}$ có phép chặt cụt bậc $2n$ co rút được. Cùng với @prop:hfib-connected-map, định lý cho một song ánh
$$ \pi_k(X) \to \pi_k(\Omega \Sigma X) \equiv \pi_{k+1}(\Sigma X) \qquad (k \le 2n) , $$
và một toàn ánh khi $k = 2n + 1$. Ở đây không áp dụng được quy nạp đường có gốc, vì một thớ của $\sigma$ không phải là một kiểu các đường có một đầu mút tự do. Chứng minh dựng một họ mã trên $\Sigma X$, giống như Chương 8 đã dựng một họ trên đường tròn.

::: example ex:freu-circle (Đường tròn)
Lấy $X := S^1$, với điểm gốc $\mathrm{base}$. Nó là $0$-liên thông theo @ex:trnc-circle-truncations, nên định lý cho một ánh xạ $0$-liên thông $\sigma : S^1 \to \Omega \Sigma S^1$, và $\Sigma S^1 \equiv S^2$ theo @def:hits-spheres. Theo phần 2 của @prop:hfib-connected-map với $n = 0$, đồng cấu $\pi_1(\sigma) : \pi_1(S^1) \to \pi_2(S^2)$ là toàn ánh. Các nhóm này trùng với các nhóm của @prop:scir-groups, như @sec:freu-suspension chỉ ra.

Cả hai nhóm đều đẳng cấu với $\mathbb{Z}$, theo @cor:scir-circle-groups và @cor:hfib-sphere-groups. Một đồng cấu toàn ánh $h : \mathbb{Z} \to \mathbb{Z}$ là phép nhân với $h(1)$, và ảnh của nó chỉ chứa $1$ khi $h(1) = \pm 1$. Vậy $\pi_1(\sigma)$ là một đẳng cấu. Định lý chỉ cho tính toàn ánh, còn Chương 9 cho phần còn lại.

Ở đây không thể nâng cận $2n = 0$ lên được. Nếu $\sigma$ là $1$-liên thông thì $\pi_2(\sigma) : \pi_2(S^1) \to \pi_3(S^2)$ sẽ là toàn ánh. Nhưng $\pi_2(S^1)$ tầm thường theo @cor:scir-circle-groups, còn $\pi_3(S^2) \cong \mathbb{Z}$ theo @cor:freu-dimension, mà chứng minh của hệ quả đó không dùng ví dụ này.
:::

::: check chk:freu-statement

1. Cho biết $\sigma(x_0)$ và đường $\sigma_0$ với kiểu có điểm gốc $(\mathbf{2}, 0_{\mathbf{2}})$.
2. Vì sao $\sigma_0$ không phải là $\mathrm{refl}$ theo phán đoán?
3. Với một kiểu $1$-liên thông $X$, $\pi_k(X) \to \pi_{k+1}(\Sigma X)$ là một song ánh cho tới $k$ nào?
:::
