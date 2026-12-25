---
title: 'Một tác động của $\mathbb{R}^n$'
source: content/C8-classical-mechanics/10-liouville-arnold/03-larn-action.md
source_hash: "a0442b58"
translator: agent
reviewed_by: ""
---

Trên một thành phần chính quy compact $\mathcal{T}$ có $n$ dòng giao hoán. Gộp lại chúng là một đối tượng: nhóm $\mathbb{R}^n$ di chuyển các điểm của $\mathcal{T}$. Bước này không cần dạng symplectic, nên ta phát biểu nó cho một đa tạp bất kỳ.

Trong mục này và mục sau, $Y$ là một đa tạp liên thông có số chiều $n$. Trên nó có các trường trơn đầy đủ $X_1, \dots, X_n$ với $[X_i, X_j] = 0$ với mọi $i, j$, và chúng độc lập tuyến tính tại mỗi điểm. Cho $g_i^s$ là dòng của $X_i$. Với $\tau = (\tau_1, \dots, \tau_n) \in \mathbb{R}^n$ đặt
$$ g^\tau = g_1^{\tau_1} \circ g_2^{\tau_2} \circ \dots \circ g_n^{\tau_n} . $$ {#eq:larn-action}

::: proposition prop:larn-action (Tác động của $\mathbb{R}^n$)
Ánh xạ $(\tau, x) \mapsto g^\tau(x)$ là một tác động trơn của nhóm $\mathbb{R}^n$ lên $Y$: $g^0 = \mathrm{id}$ và $g^{\tau + \sigma} = g^\tau \circ g^\sigma$. Với $a \in \mathbb{R}^n$ đường cong $s \mapsto g^{sa}(x)$ là đường cong tích phân của $\sum_ia_iX_i$ qua $x$.
:::

::: proof
Ánh xạ này trơn vì là hợp thành của các dòng trơn. Theo @thm:vff-commuting-flows các ánh xạ $g_i^s$ và $g_j^r$ giao hoán. Vậy ta có thể gom các nhân tử:
$$ g^\tau \circ g^\sigma = (g_1^{\tau_1} \circ g_1^{\sigma_1}) \circ \dots \circ (g_n^{\tau_n} \circ g_n^{\sigma_n}) = g^{\tau + \sigma} . $$
Ta có thể đưa bất kỳ nhân tử nào lên đầu. Vậy đạo hàm của $\tau \mapsto g^\tau(x)$ theo hướng $e_i$ là $X_i(g^\tau(x))$, và theo quy tắc hàm hợp $\frac{d}{ds}g^{sa}(x) = \sum_ia_iX_i(g^{sa}(x))$.
:::

::: lean prop:larn-action
:::

Cố định một điểm $x_0 \in Y$. Ánh xạ quỹ đạo là
$$ \Theta \colon \mathbb{R}^n \to Y , \qquad \Theta(\tau) = g^\tau(x_0) , \qquad d\Theta_\tau(e_i) = X_i(\Theta(\tau)) . $$ {#eq:larn-orbit-map}
Vi phân của nó đưa một cơ sở thành một cơ sở. Theo @thm:inverse-function trong các bản đồ, $\Theta$ là một [[local-diffeomorphism|vi phôi địa phương]].

::: lemma lem:larn-open-orbit (Một quỹ đạo)
Tác động này là bắc cầu: $\Theta$ là toàn ánh.
:::

::: lean lem:larn-open-orbit
:::

Bạn chứng minh điều này trong @exr:larn-open-orbit. Ý tưởng rất ngắn. Mỗi quỹ đạo là mở, vì ánh xạ quỹ đạo là một vi phôi địa phương. Phần bù của một quỹ đạo là hợp của các quỹ đạo khác, nên nó cũng mở. Một đa tạp liên thông không phải là hợp của hai tập mở khác rỗng rời nhau.

Vậy $\Theta$ cuốn không gian $\mathbb{R}^n$ quanh $Y$. Nó không thể là đơn ánh nếu $Y$ compact, vì khi đó $\mathbb{R}^n$ sẽ [[homeomorphism|đồng phôi]] với $Y$. Mục sau tìm xem $\Theta$ nhận mỗi giá trị bao nhiêu lần.

::: example ex:larn-action-oscillators (Hai dao động tử)
Cho $\mathcal{T}$ là tích của các đường tròn $F_i = f_i > 0$ trong @ex:larn-oscillators với $n = 2$. Mỗi $g_i^s$ quay cặp $(q^i, p_i)$ và để yên cặp kia. Dòng của $F_i$ là nghiệm của $(q^i)' = p_i$, $p_i' = -\nu_i^2q^i$, nên nó có chu kỳ $2\pi/\nu_i$. Vậy $g^\tau(x) = x$ khi và chỉ khi $\tau_1 \in \frac{2\pi}{\nu_1}\mathbb{Z}$ và $\tau_2 \in \frac{2\pi}{\nu_2}\mathbb{Z}$.
:::

::: check chk:larn-action
1. Các trường $\partial_x$ và $x\,\partial_y$ trên $\mathbb{R}^2$ không giao hoán. Tính cả hai hợp thành của các dòng của chúng.
2. Cho $Y = \mathbb{R} \times S^1$ với các trường $\partial_x + \partial_\theta$ và $\partial_\theta$. Tính $g^\tau$ và mọi $\tau$ với $g^\tau(x_0) = x_0$.
3. Phần nào của chứng minh @lem:larn-open-orbit không còn đúng khi $\mathbb{R}$ tác động lên $\mathbb{R}^2$ bằng các phép tịnh tiến dọc theo trục thứ nhất?
:::
