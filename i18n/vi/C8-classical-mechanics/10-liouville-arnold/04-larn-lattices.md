---
title: "Các nhóm con rời rạc và các xuyến"
source: content/C8-classical-mechanics/10-liouville-arnold/04-larn-lattices.md
source_hash: "a2a190c2"
translator: agent
reviewed_by: ""
---

Ta giữ đa tạp $Y$, các trường $X_i$, tác động $g^\tau$ và điểm $x_0$ của @sec:larn-action. Hai vectơ $\tau$ và $\sigma$ có cùng ảnh qua ánh xạ quỹ đạo $\Theta$ khi và chỉ khi $\tau - \sigma$ đưa $x_0$ về chính nó. Vậy mọi thứ phụ thuộc vào tập
$$ \Gamma = \{\tau \in \mathbb{R}^n \mid g^\tau(x_0) = x_0\} . $$ {#eq:larn-stabilizer}

::: lemma lem:larn-stabilizer-discrete (Nhóm con ổn định là rời rạc)
$\Gamma$ là một nhóm con đóng của $\mathbb{R}^n$ không phụ thuộc vào điểm $x_0 \in Y$. Nó rời rạc: một hình cầu nào đó quanh $0$ không chứa phần tử nào của $\Gamma$ ngoài $0$.
:::

::: proof
Trước hết, $0 \in \Gamma$. Với $\tau, \sigma \in \Gamma$ ta có $g^{\tau - \sigma}(x_0) = g^{-\sigma}(g^\tau(x_0)) = g^{-\sigma}(x_0) = x_0$. Vậy $\Gamma$ là một nhóm con. Nó đóng vì là nghịch ảnh của một điểm qua ánh xạ liên tục $\Theta$. Cho $y = g^\sigma(x_0)$ là một điểm khác; theo @lem:larn-open-orbit mọi điểm đều có dạng này. Nếu $\tau \in \Gamma$, thì $g^\tau(y) = g^\sigma(g^\tau(x_0)) = y$. Do tính đối xứng, các nhóm con ổn định của $x_0$ và $y$ bằng nhau. Cuối cùng, $\Theta$ là đơn ánh trên một hình cầu quanh $0$, vì nó là một vi phôi địa phương. Không $\tau \ne 0$ nào trong hình cầu này có $\Theta(\tau) = \Theta(0) = x_0$.
:::

::: lean lem:larn-stabilizer-discrete
:::

## Mọi nhóm con rời rạc của $\mathbb{R}^n$

::: proposition prop:larn-discrete-subgroups (Các nhóm con rời rạc)
Cho $\Gamma$ là một nhóm con rời rạc của $\mathbb{R}^n$. Khi đó có các vectơ độc lập tuyến tính $v_1, \dots, v_d \in \Gamma$, với $0 \le d \le n$, sao cho
$$ \Gamma = \mathbb{Z}v_1 + \dots + \mathbb{Z}v_d . $$ {#eq:larn-lattice}
:::

::: lean prop:larn-discrete-subgroups
:::

Ta gọi $v_1, \dots, v_d$ là một cơ sở của $\Gamma$. Với $d = 0$ điều này có nghĩa là $\Gamma = \{0\}$. Nếu $d = n$, thì $\Gamma$ là một dàn trong $\mathbb{R}^n$.

::: proof
Trước hết, một tập bị chặn chỉ chứa hữu hạn phần tử của $\Gamma$. Nếu không, có một dãy vô hạn gồm các phần tử khác nhau hội tụ, và các hiệu của các số hạng của nó là các phần tử của $\Gamma \setminus \{0\}$ ngắn tùy ý.

Ta dùng quy nạp theo $n$. Với $n = 0$ không có gì phải chứng minh, và với $\Gamma = \{0\}$ ta lấy $d = 0$. Trong trường hợp còn lại, cho $v_1$ là một vectơ ngắn nhất của $\Gamma \setminus \{0\}$. Nó tồn tại theo bước thứ nhất. Khi đó $\Gamma \cap \mathbb{R}v_1 = \mathbb{Z}v_1$: nếu $cv_1 \in \Gamma$, trừ đi $mv_1$ với một số nguyên $m$ sao cho $\lvert c - m\rvert \le \frac12$. Kết quả ngắn hơn $v_1$, nên nó là $0$.

Cho $\pi$ là phép chiếu trực giao của $\mathbb{R}^n$ lên phần bù $v_1^\perp$, có số chiều $n - 1$. Ta khẳng định rằng nhóm $\pi(\Gamma)$ là rời rạc. Cho $w = \pi(\gamma) \ne 0$ với $\gamma \in \Gamma$. Khi đó $\gamma = w + cv_1$, và sau khi trừ đi một bội của $v_1$ ta có $\lvert c\rvert \le \frac12$. Ta vẫn có $\gamma \ne 0$ thuộc $\Gamma$, nên
$$ \lvert v_1\rvert^2 \le \lvert\gamma\rvert^2 = \lvert w\rvert^2 + c^2\lvert v_1\rvert^2 \le \lvert w\rvert^2 + \tfrac14\lvert v_1\rvert^2 . $$ {#eq:larn-projection}
Vậy $\lvert w\rvert \ge \frac{\sqrt3}2\lvert v_1\rvert$ với mọi $w \ne 0$ trong $\pi(\Gamma)$. Khẳng định được chứng minh.

Theo giả thiết quy nạp $\pi(\Gamma)$ có một cơ sở $w_2, \dots, w_d$. Chọn $v_j \in \Gamma$ với $\pi(v_j) = w_j$. Các vectơ $v_1, \dots, v_d$ độc lập, vì $w_2, \dots, w_d$ độc lập và $\pi(v_1) = 0$. Cho $\gamma \in \Gamma$. Khi đó $\pi(\gamma) = \sum_{j \ge 2}m_jw_j$ với các số nguyên $m_j$. Vậy $\gamma - \sum_{j \ge 2}m_jv_j$ nằm trong $\Gamma \cap \mathbb{R}v_1 = \mathbb{Z}v_1$.
:::

Bước dùng phép chiếu là phần cốt lõi của chứng minh. Phép chiếu của một nhóm rời rạc dọc theo một hướng không chứa phần tử nào của nhóm có thể không rời rạc. Với $\Gamma = \mathbb{Z}^2$, phép chiếu lên trục thứ nhất dọc theo $(\sqrt2, -1)$ là $m_1 + m_2\sqrt2$, và các số này trù mật trong $\mathbb{R}$. Đó là một hệ quả của @prop:vff-kronecker.

Với $n = 1$ mệnh đề nói rằng một nhóm con rời rạc của $\mathbb{R}$ là $\mathbb{Z}v$. Mọi nhóm con khác của $\mathbb{R}$ đều trù mật. Bạn chứng minh điều này bằng Lean trong @exr:larn-lean.

Hai cơ sở $v$ và $v'$ của một dàn liên hệ với nhau bằng $v_j = \sum_iA_{ij}v'_i$ với một ma trận nguyên $A$ mà nghịch đảo của nó cũng là một ma trận nguyên. Nhóm các ma trận này là $\mathrm{GL}_n(\mathbb{Z})$. Chúng là các ma trận nguyên có định thức $\pm1$ (@fig:larn-lattice).

::: figure fig:larn-lattice {fig=c8-larn-lattice width=0.95}
(a) Một dàn trong $\mathbb{R}^2$ với các cơ sở $v_1 = (2, 0.4)$, $v_2 = (0.6, 1.6)$ và $v_1$, $v_1 + v_2$. Hai ô có cùng diện tích $2.96$. (b) Xuyến có được khi dán các cạnh đối của ô. Các cạnh trở thành hai đường cong kín.
:::

## Đa tạp là tích của một xuyến và một không gian phẳng

Cho $T^d = (\mathbb{R}/2\pi\mathbb{Z})^d$, với các góc $\varphi_1, \dots, \varphi_d$ modulo $2\pi$.

::: theorem thm:larn-tori (Các đa tạp với n trường giao hoán)
Cho $Y$ là một đa tạp liên thông có số chiều $n$ với các trường đầy đủ, giao hoán $X_1, \dots, X_n$ độc lập tại mỗi điểm. Cho $v_1, \dots, v_d$ là một cơ sở của $\Gamma$, và cho $v_{d + 1}, \dots, v_n$ bổ sung nó thành một cơ sở của $\mathbb{R}^n$. Khi đó
$$ \Psi(\varphi, y) = g^{\tau(\varphi, y)}(x_0) , \qquad \tau(\varphi, y) = \sum_{j \le d}\frac{\varphi_j}{2\pi}v_j + \sum_{j > d}y_jv_j , $$ {#eq:larn-psi}
là một vi phôi xác định tốt từ $T^d \times \mathbb{R}^{n - d}$ đến $Y$. Trong các tọa độ $(\varphi, y)$ mỗi $X_i$ có các thành phần không đổi. $Y$ compact khi và chỉ khi $d = n$, và khi đó $Y$ vi phôi với $T^n$.
:::

::: proof
Khi $\varphi_j$ thay đổi một lượng $2\pi$, $\tau$ thay đổi một lượng $v_j \in \Gamma$, và ảnh không thay đổi. Vậy $\Psi$ xác định tốt. Cho $\rho \colon \mathbb{R}^n \to T^d \times \mathbb{R}^{n - d}$ là ánh xạ lấy $d$ tọa độ đầu modulo $2\pi$, và cho $L$ là đẳng cấu tuyến tính $(\varphi, y) \mapsto \tau(\varphi, y)$ của $\mathbb{R}^n$. Khi đó
$$ \Psi \circ \rho = \Theta \circ L . $$ {#eq:larn-psi-square}
Ở đây $\rho$ và $\Theta \circ L$ là các vi phôi địa phương, nên $\Psi$ trơn và là một vi phôi địa phương. Nó là toàn ánh, vì $\Theta$ là toàn ánh. Nó là đơn ánh: nếu $\Theta(L(z)) = \Theta(L(z'))$, thì $L(z - z') \in \Gamma$. Vậy $L(z - z')$ là một tổ hợp nguyên của $v_1, \dots, v_d$, tức là $\rho(z) = \rho(z')$. Một vi phôi địa phương song ánh là một vi phôi.

Theo @eq:larn-orbit-map trường $e_i$ trên $\mathbb{R}^n$ là $\Theta$-liên hệ với $X_i$. Ánh xạ tuyến tính $L^{-1}$ đưa $e_i$ thành một trường hằng. Nếu $d < n$, nhân tử $\mathbb{R}^{n - d}$ không compact, và do đó $Y$ không compact.
:::

::: lean thm:larn-tori
:::

Để $\Psi$ trơn, điều quan trọng là $\Theta$ là một vi phôi địa phương. Một song ánh trơn không nhất thiết có nghịch đảo trơn, như $s \mapsto s^3$ cho thấy.

::: example ex:larn-free-levels (Chuyển động tự do trên một xuyến và trong không gian)
Với hạt tự do trong $\mathbb{R}^n$ mức $p = \text{const}$ có $\Gamma = \{0\}$ và $d = 0$. Nếu hạt chuyển động trên xuyến $Q = T^n$, các tích phân đầu $p_i$ vẫn như vậy. Nhưng bây giờ $\Gamma = 2\pi\mathbb{Z}^n$, và các mức là các xuyến. Với $Q = \mathbb{R} \times S^1$ ta được $d = 1$, một mặt trụ.
:::

::: check chk:larn-lattices
1. $\{m + n\sqrt2 \mid m, n \in \mathbb{Z}\}$ có phải là một nhóm con rời rạc của $\mathbb{R}$ không? @prop:larn-discrete-subgroups nói gì về nó?
2. Tìm một cơ sở của nhóm $\Gamma$ sinh bởi $(2, 0)$, $(0, 2)$ và $(1, 1)$ trong $\mathbb{R}^2$.
3. Mặt cầu $S^2$ compact, liên thông và có số chiều 2. @thm:larn-tori nói gì về các trường trên nó?
:::
