---
title: "Định lý Nash"
source: content/C21-game-theory/03-nash-fixed-points/04-nfix-nash.md
source_hash: "f84894cc"
translator: agent
reviewed_by: ""
---

Bây giờ ta chứng minh **định lý Nash**, mà Chương 1 đã phát biểu là @thm:sgam-nash. Chứng minh áp dụng @thm:nfix-brouwer cho ánh xạ Nash của @def:nfix-nash-map.

::: theorem thm:nfix-nash (Định lý Nash) {lean="none: Mathlib không có định lý điểm bất động Brouwer"}
Cho $G$ là một trò chơi hữu hạn. Một bộ chiến lược hỗn hợp $\sigma$ là một điểm bất động của ánh xạ Nash $\varphi$ khi và chỉ khi nó là một [[nash-equilibrium|cân bằng Nash]]. Nói riêng, $G$ có một cân bằng Nash.
:::

::: proof
Cho $m = |S_1| + \dots + |S_n|$, để $\Sigma \subseteq \mathbb{R}^m$. Mỗi $\Delta(S_i)$ được cho bởi hữu hạn phương trình và bất đẳng thức không ngặt, và nó nằm trong $[0, 1]^{S_i}$. Vậy $\Sigma$ đóng và bị chặn, và theo @thm:heine-borel nó compact. Nó lồi, vì mỗi thừa số lồi, và nó khác rỗng.

Ánh xạ $\varphi$ liên tục. Theo @prop:sgam-multilinear, phần 3, lợi ích $u_i$ liên tục trên $\Sigma$. Bộ chiến lược $(t, \sigma_{-i})$, trong đó người chơi $i$ đặt toàn bộ xác suất vào $t$, phụ thuộc liên tục vào $\sigma$, nên $u_i(t, \sigma_{-i})$ liên tục theo $\sigma$. Hàm $r \mapsto \max(0, r)$ liên tục, nên mỗi phần lợi $g_{i t}$ của @eq:nfix-gain liên tục. Các mẫu số trong @eq:nfix-nash-map không nhỏ hơn $1$. Vậy mỗi tọa độ của $\varphi$ liên tục. Theo @sec:nfix-opening, $\varphi$ ánh xạ $\Sigma$ vào $\Sigma$, và @thm:nfix-brouwer cho một điểm bất động.

Nếu $\sigma$ là một cân bằng, thì $u_i(t, \sigma_{-i}) \le u_i(\sigma)$ với mọi $i$ và $t$, mọi phần lợi đều bằng $0$, và $\varphi(\sigma) = \sigma$. Ngược lại, cho $\varphi(\sigma) = \sigma$, cố định một người chơi $i$, và viết $G_i = \sum_{t'} g_{i t'}(\sigma)$. Theo @prop:sgam-multilinear, phần 2,
$$ u_i(\sigma) = \sum_{t \in S_i} \sigma_i(t) \, u_i(t, \sigma_{-i}) $$
là một trung bình có trọng số của các số $u_i(t, \sigma_{-i})$ với $\sigma_i(t) > 0$. Một trung bình có trọng số không nhỏ hơn tất cả các số đó. Vậy có một $s \in S_i$ với $\sigma_i(s) > 0$ và $u_i(s, \sigma_{-i}) \le u_i(\sigma)$, tức là với $g_{i s}(\sigma) = 0$. Phương trình điểm bất động tại $s$ là
$$ \sigma_i(s) = \frac{\sigma_i(s) + 0}{1 + G_i} . $$
Vì $\sigma_i(s) > 0$, điều này cho $G_i = 0$. Vậy $u_i(t, \sigma_{-i}) \le u_i(\sigma)$ với mọi $t \in S_i$. Khi đó mỗi $\tau_i \in \Delta(S_i)$ có $u_i(\tau_i, \sigma_{-i}) = \sum_t \tau_i(t) \, u_i(t, \sigma_{-i}) \le u_i(\sigma)$, lại theo phần 2. Điều này đúng với mọi người chơi, nên $\sigma$ là một cân bằng Nash.
:::

Chứng minh cho thấy một cân bằng tồn tại. Nó không nói cách tìm một cân bằng. @sec:nfix-complexity trở lại câu hỏi này.

::: example ex:nfix-bos (Trận chiến giới tính)
Trong trận chiến giới tính của Chương 1, các lợi ích là $(2, 1)$ tại $(O, O)$, $(1, 2)$ tại $(F, F)$, và $(0, 0)$ trong các trường hợp khác. Cho $p$ và $q$ là các xác suất chọn $O$ của người chơi hàng và người chơi cột. Khi đó $u_1(O, q) = 2 q$, $u_1(F, q) = 1 - q$, và $u_1 = 2 p q + (1 - p)(1 - q)$. Một phép tính ngắn cho các phần lợi
$$ g_{1 O} = (1 - p) \max(0, 3 q - 1) , \qquad g_{1 F} = p \max(0, 1 - 3 q) $$
của người chơi hàng, và các phần lợi
$$ g_{2 O} = (1 - q) \max(0, 3 p - 2) , \qquad g_{2 F} = q \max(0, 2 - 3 p) $$
của người chơi cột. Như trong trò khớp đồng xu, $p$ không đổi khi và chỉ khi $q = \frac13$, hoặc $q > \frac13$ và $p = 1$, hoặc $q < \frac13$ và $p = 0$. Và $q$ không đổi khi và chỉ khi $p = \frac23$, hoặc $p > \frac23$ và $q = 1$, hoặc $p < \frac23$ và $q = 0$. Nếu $q = \frac13$, thì $q \ne 0, 1$, nên $p = \frac23$. Nếu $p = 1$, thì $q = 1$; nếu $p = 0$, thì $q = 0$. Vậy $\varphi$ có ba điểm bất động $(1, 1)$, $(0, 0)$ và $(\frac23, \frac13)$. Đây là ba cân bằng của @ex:sgam-bos-support, đúng như định lý nói.
:::

## Các trò chơi đối xứng

Nhiều trò chơi đối xử với các người chơi như nhau. Một trò chơi hữu hạn là một **trò chơi đối xứng** nếu mọi người chơi có cùng một tập $S_i = T$ các chiến lược thuần, và
$$ u_{p(i)}(s \circ p^{-1}) = u_i(s) $$ {#eq:nfix-symmetric}
với mọi [[permutation|hoán vị]] $p$ của các người chơi, mọi người chơi $i$ và mọi bộ chiến lược thuần $s$. Ở đây $s \circ p^{-1}$ là bộ chiến lược trong đó người chơi $p(i)$ chơi $s_i$. Vậy nếu các người chơi đổi chỗ cho nhau, thì các lợi ích đổi chỗ theo họ. Với hai người chơi có các ma trận lợi ích $A$ và $B$, trò chơi đối xứng khi và chỉ khi $B = A^{\mathsf T}$. Một trò chơi tổng bằng không có $B = -A$, nên nó đối xứng khi và chỉ khi $A^{\mathsf T} = -A$, trường hợp của @prop:zsum-symmetric.

::: proposition prop:nfix-symmetric (Các cân bằng đối xứng) {lean="none: không dự định nối với Lean"}
Một trò chơi hữu hạn đối xứng có một cân bằng Nash trong đó mọi người chơi dùng cùng một chiến lược hỗn hợp.
:::

::: proof
Trước hết, @eq:nfix-symmetric đúng với các bộ chiến lược hỗn hợp, với $(\sigma \circ p^{-1})_{p(j)} = \sigma_j$. Theo @eq:sgam-mixed-payoff,
$$ u_{p(i)}(\sigma \circ p^{-1}) = \sum_{s'} \prod_{j} (\sigma \circ p^{-1})_{j}(s'_{j}) \, u_{p(i)}(s') . $$
Đặt $s' = s \circ p^{-1}$. Khi $s$ chạy qua mọi bộ chiến lược thuần, $s'$ cũng vậy. Tích trở thành $\prod_l \sigma_l(s_l)$, và $u_{p(i)}(s') = u_i(s)$. Vậy tổng bằng $u_i(\sigma)$.

Cho $D \subseteq \Sigma$ là tập các bộ chiến lược có $\sigma_1 = \dots = \sigma_n$. Nó là giao của $\Sigma$ với một không gian con tuyến tính, nên nó compact, lồi và khác rỗng. Cho $\sigma \in D$, cho $i \ne j$ là hai người chơi, và cho $p$ đổi chỗ $i$ và $j$. Khi đó $\sigma \circ p^{-1} = \sigma$, nên $u_j(\sigma) = u_i(\sigma)$. Bộ chiến lược $(t, \sigma_{-i})$ đi đến $(t, \sigma_{-j})$, nên $u_j(t, \sigma_{-j}) = u_i(t, \sigma_{-i})$ với mọi $t \in T$. Do đó $g_{j t}(\sigma) = g_{i t}(\sigma)$, và @eq:nfix-nash-map cho $\varphi(\sigma)_j = \varphi(\sigma)_i$. Vậy $\varphi$ ánh xạ $D$ vào $D$. Theo @thm:nfix-brouwer, hạn chế của $\varphi$ lên $D$ có một điểm bất động, và theo @thm:nfix-nash nó là một cân bằng.
:::

Một trò chơi đối xứng cũng có thể có các cân bằng không đối xứng. Trong trò chơi với $T = \{ a, b \}$ và các lợi ích $(0, 0)$ tại $(a, a)$ và $(b, b)$ và $(1, 1)$ tại $(a, b)$ và $(b, a)$, các cân bằng thuần là $(a, b)$ và $(b, a)$. Cân bằng đối xứng là bộ chiến lược hỗn hợp trong đó cả hai người chơi chọn $a$ với xác suất $\frac12$.

::: check chk:nfix-nash
1. Trong chứng minh của @thm:nfix-nash, vì sao ta cần một chiến lược thuần $s$ với $\sigma_i(s) > 0$, mà không lấy một $s$ bất kỳ với $g_{i s}(\sigma) = 0$?
2. Kiểm tra phần lợi $g_{1 O}$ của @ex:nfix-bos.
:::
