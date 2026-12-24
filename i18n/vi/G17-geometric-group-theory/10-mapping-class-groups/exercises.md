---
title: "Bài tập"
source: content/G17-geometric-group-theory/10-mapping-class-groups/exercises.md
source_hash: "f5be3266"
translator: agent
reviewed_by: ""
---

::: exercise exr:mcgs-slopes {level=1}
Tính các số giao hình học trên mặt xuyến với các hệ số góc $\frac12, \frac34$, với $\frac25, -\frac13$, và với $\frac58, \frac35$.
:::

::: exercise exr:mcgs-diagonal-twist {level=1}
Cho $c$ là đường cong có hệ số góc $\frac11$ trên mặt xuyến. Tính ma trận của $T_c$ bằng @eq:mcgs-transvection, và một lần nữa bằng @eq:mcgs-conjugation từ $c = T_a(b)$.
:::

::: exercise exr:mcgs-finite-order {level=1}
Trong các ma trận $\begin{pmatrix} 0 & 1 \\ -1 & 1 \end{pmatrix}$, $\begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$ và $\begin{pmatrix} -1 & 1 \\ 0 & -1 \end{pmatrix}$, ma trận nào có cấp hữu hạn, và cấp đó bằng bao nhiêu?
:::

::: exercise exr:mcgs-regions {level=1}
Hai đường cong căng với nhau trên $S_2$ cắt nhau $n \geq 1$ lần, và chúng cắt mặt này thành các đĩa. Có bao nhiêu đĩa? Chứng tỏ rằng mỗi đĩa có một số chẵn cạnh, ít nhất là $4$, và $n \geq 3$. Với $n = 4$, có tất cả bao nhiêu cạnh?
:::

::: exercise exr:mcgs-conjugation {level=2}
Cho $f \colon S \to S$ là một phép đồng phôi đảo ngược định hướng. Chứng tỏ rằng $fT_af^{-1} = T_{f(a)}^{-1}$. Tìm một phép phản xạ của mặt xuyến mà với nó bạn có thể kiểm tra điều này bằng ma trận.
:::

::: exercise exr:mcgs-conjugate-twists {level=2}
Cho $i(a, b) = 1$. Không dùng @prop:mcgs-change, hãy chứng tỏ rằng $T_a$ và $T_b$ liên hợp với nhau. Dùng @lem:mcgs-connected để suy ra rằng mọi phép xoắn dọc theo các đường cong không tách đều liên hợp với nhau trong $\operatorname{Mod}(S_g)$ với $g \geq 1$.
:::

::: exercise exr:mcgs-orders {level=2}
Chứng tỏ rằng các cấp hữu hạn của những phần tử của $\mathrm{SL}(2, \mathbb{Z})$ là $1, 2, 3, 4$ và $6$. Viết một phần tử có mỗi cấp này dưới dạng một tích của $T_a$ và $T_b$.
:::

::: exercise exr:mcgs-pants {level=2}
Một chiếc quần (pair of pants) $R$ là một đĩa có hai lỗ. Chứng tỏ rằng $\operatorname{Mod}(R) \cong \mathbb{Z}^3$, được sinh bởi các phép xoắn dọc theo ba đường tròn biên $d_0, d_1, d_2$. *Gợi ý:* bạn có thể dùng điều sau. Một cung nhúng trong $R$ từ $d_0$ đến $d_1$ là duy nhất, sai khác các phép đẳng luân mà trong đó các đầu mút của nó trượt dọc theo các đường tròn.
:::

::: exercise exr:mcgs-free {level=3}
Cho $a, b$ là các đường cong với $n = i(a, b) \geq 2$. Dùng bổ đề bóng bàn, chứng tỏ rằng $T_a$ và $T_b$ là một cơ sở của một nhóm tự do. *Gợi ý:* dùng các lớp đẳng luân của những đường cong $c$ với $i(c, a) > i(c, b)$, và của những đường cong với $i(c, a) < i(c, b)$.
:::

::: exercise exr:mcgs-centre {level=3}
Chứng tỏ rằng tâm của $\operatorname{Mod}(S_g)$ là tầm thường với $g \geq 3$. Dùng một tập các đường cong rời nhau cắt $S_g$ thành các chiếc quần, và @exr:mcgs-pants.
:::

::: exercise exr:mcgs-braids {level=3}
Cho $D$ là đĩa đơn vị với $n$ điểm đánh dấu $P$ trong phần trong của nó (một đĩa mở, nên là một mặt phẳng). Chứng tỏ rằng $\operatorname{Mod}(D)$ đẳng cấu với nhóm bện $B_n = \pi_1(\operatorname{UConf}_n(\operatorname{int} D), P)$ của @prop:covr-braids. Bạn có thể dùng điều sau: với một vòng $P_t$ gồm các tập $n$ điểm, có các phép đồng phôi $h_t$ của $D$ cố định biên, với $h_0 = \mathrm{id}$ và $h_t(P) = P_t$. Với một họ liên tục các vòng, có thể chọn chúng một cách liên tục.
:::

::: exercise exr:mcgs-humphries {level=4 source=humphries1979}
Cho $g \geq 3$. Thừa nhận định lý của Lickorish: các phép xoắn dọc theo $a_1, \dots, a_g$, $b_1, \dots, b_g$, $c_1, \dots, c_{g-1}$ sinh ra $\operatorname{Mod}(S_g)$, với $a_i, b_i$ như trong @fig:mcgs-curves và $c_i$ như trong @fig:mcgs-chain. Các đường cong $b_i, c_i, b_{i+1}$ cùng nhau là biên của một chiếc quần. Chứng tỏ rằng các phép xoắn dọc theo mọi $a_i$, mọi $c_i$, $b_1$ và $b_2$ là đủ. *Gợi ý:* tìm một tích $h$ của các phép xoắn dọc theo $a_i, c_i, a_{i+1}, b_{i+1}, c_{i+1}, a_{i+2}$ với $h(b_i) = b_{i+2}$.
:::

::: exercise exr:mcgs-growth {level=2 compute=true}
Bắt đầu với đường cong $a$ trên mặt xuyến có một điểm đánh dấu. Áp dụng $1000$ lần một trong các ánh xạ $T_a, T_a^{-1}, T_b, T_b^{-1}$, được chọn ngẫu nhiên. Theo dõi lớp của đường cong trong $\mathbb{Z}^2$, và in số chữ số của $i(\cdot, a)$ sau mỗi $100$ bước. Sự tăng trưởng có phải là hàm mũ không?
:::

::: exercise exr:mcgs-lean {level=2 lean=true}
Phát biểu và chứng minh trong Lean hệ thức bện cho các ma trận $T_a$ và $T_b$ của @eq:mcgs-torus-twists trên $\mathbb{Z}$, và $(T_aT_b)^6 = 1$.
:::
