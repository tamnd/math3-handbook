---
title: "Lời giải"
source: content/A9-lie-algebras/08-weyl-group/solutions.md
source_hash: "b738a4f2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:wgrp-opening
1. $s_1s_2 = (1\ 2)(2\ 3)$ gửi $1$ đến $2$, $2$ đến $3$ (trước hết đến $3$, rồi $3$ đứng yên) và $3$ đến $1$ (trước hết đến $2$, rồi đến $1$). Vậy nó là $(1\ 2\ 3)$. Tích $s_2s_1$ là nghịch đảo $(1\ 3\ 2)$ của nó.
2. Các nhóm của $B_2$ và $G_2$. Chúng chứa các phép quay góc $90^\circ$ và $60^\circ$, và các lũy thừa của những phép quay này bao gồm phép quay góc $180^\circ$. Các phép quay của $A_2$ có góc là bội của $120^\circ$, nên $-1$ không nằm trong đó.
3. Các phép quay góc $60^\circ$, $180^\circ$ và $300^\circ$, và các phép phản xạ qua ba đường thẳng đi qua các đỉnh đối nhau.
:::

::: answer chk:wgrp-definition
1. $w\alpha = \varepsilon_2 - \varepsilon_3$. Phép phản xạ $s_\alpha$ là $(1\ 2)$, và $w(1\ 2)w^{-1}$ đổi chỗ $w(1) = 2$ và $w(2) = 3$. Vậy nó là $(2\ 3) = s_{w\alpha}$.
2. Theo @eq:wgrp-product cấp là $6 \cdot 8 = 48$.
3. Nó không thuộc $W(D_3)$, vì nó có ba lần đổi dấu. Nó thuộc $W(D_4)$, vì nó có bốn lần.
:::

::: answer chk:wgrp-simple
1. Phép phản xạ $s_1$ đổi chỗ các tọa độ. Vậy $\alpha_1 \mapsto -\alpha_1$, $\varepsilon_2 \mapsto \varepsilon_1$, $\varepsilon_1 \mapsto \varepsilon_2$, và $\varepsilon_1 + \varepsilon_2$ đứng yên. Ba nghiệm dương cuối được hoán vị, như bổ đề nói.
2. $\alpha_1 + \alpha_2 = s_1(\alpha_2)$, nên phép phản xạ là $s_1s_2s_1$. Từ $\alpha_1 + \alpha_2 = s_2(\alpha_1)$ ta cũng được $s_2s_1s_2$.
3. Bốn. Điểm này là $v = \tfrac12(\varepsilon_1 + \varepsilon_2)$, vì $\langle v, \alpha_1\rangle = 0$ và $\langle v, \varepsilon_2\rangle = 1$. Quỹ đạo gồm các điểm $(\pm\tfrac12, \pm\tfrac12)$.
:::

::: answer chk:wgrp-length
1. Trong $W(B_2)$ ta có $(s_1s_2)^2 = -1$, và tích là $-s_1$. Đây là phép phản xạ $s_1s_2s_1s_2s_1 = s_2s_1s_2$, và nó biến ba nghiệm dương thành âm. Vậy độ dài là $3$. Trong $W(A_2)$ ta dùng $s_1s_2s_1 = s_2s_1s_2$ và được $s_2s_1s_2s_2s_1 = s_2$, có độ dài $1$.
2. Các cặp giá trị sai thứ tự là $42$, $43$, $41$, $21$ và $31$. Vậy độ dài là $5$.
3. $\ell(ws_1) = 4$ và $\ell(w^{-1}) = 5$. Có: lấy một từ ngắn nhất của $ws_1$ và thêm chữ cái $1$ vào cuối. Nó có năm chữ cái và có tích $w$.
:::

::: answer chk:wgrp-chambers
1. Các buồng kề của $wC$ là $ws_1C$ và $ws_2C$. Với $w = s_1s_2$ đó là $s_1s_2s_1C$ và $s_1C$. Buồng $s_1(s_1s_2C)$ là $s_2C$.
2. Buồng đóng là $v_1 \geq v_2 \geq v_3 \geq 0$. Vậy ta làm mọi tọa độ dương và sắp xếp chúng: $(4, 2, 1)$.
3. Điểm này nằm trong buồng đóng. Nó trực giao với $\varepsilon_2 - \varepsilon_3$ và với $\varepsilon_3$. Vậy nhóm con ổn định được sinh bởi $s_2$ và $s_3$, và nó gồm $8$ hoán vị có dấu của hai tọa độ cuối. Quỹ đạo có $48/8 = 6$ điểm.
:::

::: answer chk:wgrp-longest
1. $w_0 = 4321$ có $6$ nghịch thế. Một từ ngắn nhất là $s_1s_2s_1s_3s_2s_1$. Để kiểm tra, hãy sắp xếp danh sách $4321$ bằng sáu lần đổi chỗ hai số kề nhau.
2. $N$ là $9$ với $B_3$, $12$ với $D_4$ và $n(n + 1)/2$ với $A_n$.
3. Theo @prop:wgrp-longest và $\ell(w^{-1}) = k$, phần tử $w^{-1}w_0$ có độ dài $N - k$. Thêm một từ ngắn nhất của nó vào cuối từ đã cho. Kết quả có tích $w_0$ và $N$ chữ cái.
:::

::: answer chk:wgrp-presentation
1. Với $B_3$: $m_{12} = 3$, $m_{23} = 4$, $m_{13} = 2$. Với $D_4$: $m_{12} = m_{23} = m_{24} = 3$ và $m_{13} = m_{14} = m_{34} = 2$. Mọi $m_{ii}$ là $1$.
2. Với $B_2$ các ảnh của $s_1$ và $s_2$ có thể là hai dấu bất kỳ, vì $(x_1x_2)^4$ đi đến $1$. Vậy có bốn đồng cấu. Với $A_2$ hệ thức $(x_1x_2)^3$ buộc hai dấu bằng nhau, nên có hai.
3. $x_1(x_3x_2x_3)x_2 = x_1(x_2x_3x_2)x_2 = x_1x_2x_3$. Từ này là một từ ngắn nhất, vì hoán vị $s_1s_2s_3$ là danh sách $2341$ với $3$ nghịch thế.
:::

::: answer chk:wgrp-orders
1. Với $k = 3$ điểm có $p = (0, 0, 1)$. Trong tọa độ ta có thể lấy $(0, 0, 0, -1)$, sai khác một vectơ mà $W$ cố định. Quỹ đạo của nó có $4$ điểm. Với $k = 2$ nhóm con hoán vị ba tọa độ đầu, và điểm $(0, 0, -1)$ có $3$ ảnh. Với $k = 1$ có $2$ ảnh. Tích là $24$.
2. $2N = \ell h_W = 7 \cdot 18 = 126$.
3. $c$ là phép quay góc $90^\circ$ với $c\varepsilon_1 = \varepsilon_2$ và $c\varepsilon_2 = -\varepsilon_1$. Các lũy thừa của nó là $c$, $c^2 = -1$, $c^3 = c^{-1} = s_2s_1$ và $c^4 = e$. Vậy $w_0 = c^2$.
:::

## Lời giải

::: solution exr:wgrp-a2-elements

| $w$ | Danh sách | $w\alpha_1$ | $w\alpha_2$ | $\ell(w)$ |
| --- | --- | --- | --- | --- |
| $e$ | $123$ | $\alpha_1$ | $\alpha_2$ | $0$ |
| $s_1$ | $213$ | $-\alpha_1$ | $\alpha_1 + \alpha_2$ | $1$ |
| $s_2$ | $132$ | $\alpha_1 + \alpha_2$ | $-\alpha_2$ | $1$ |
| $s_1s_2$ | $231$ | $\alpha_2$ | $-\alpha_1 - \alpha_2$ | $2$ |
| $s_2s_1$ | $312$ | $-\alpha_1 - \alpha_2$ | $\alpha_1$ | $2$ |
| $s_1s_2s_1$ | $321$ | $-\alpha_2$ | $-\alpha_1$ | $3$ |

Ta dùng $w\alpha_1 = \varepsilon_{w(1)} - \varepsilon_{w(2)}$ và $w\alpha_2 = \varepsilon_{w(2)} - \varepsilon_{w(3)}$. Các độ dài là các khoảng cách từ $e$ trong hình lục giác.
:::

::: solution exr:wgrp-b2-lengths
Ở đây $s_1(v_1, v_2) = (v_2, v_1)$ và $s_2(v_1, v_2) = (v_1, -v_2)$.

| Từ | Ảnh của $(v_1, v_2)$ | Các nghiệm dương trở thành âm | Độ dài |
| --- | --- | --- | --- |
| $e$ | $(v_1, v_2)$ | không có | $0$ |
| $s_1$ | $(v_2, v_1)$ | $\varepsilon_1 - \varepsilon_2$ | $1$ |
| $s_2$ | $(v_1, -v_2)$ | $\varepsilon_2$ | $1$ |
| $s_1s_2$ | $(-v_2, v_1)$ | $\varepsilon_2$, $\varepsilon_1 + \varepsilon_2$ | $2$ |
| $s_2s_1$ | $(v_2, -v_1)$ | $\varepsilon_1 - \varepsilon_2$, $\varepsilon_1$ | $2$ |
| $s_1s_2s_1$ | $(-v_1, v_2)$ | $\varepsilon_1 - \varepsilon_2$, $\varepsilon_1$, $\varepsilon_1 + \varepsilon_2$ | $3$ |
| $s_2s_1s_2$ | $(-v_2, -v_1)$ | $\varepsilon_2$, $\varepsilon_1$, $\varepsilon_1 + \varepsilon_2$ | $3$ |
| $s_1s_2s_1s_2$ | $(-v_1, -v_2)$ | cả bốn | $4$ |

Trong mỗi hàng số chữ cái bằng số nghiệm. Vậy theo @prop:wgrp-length-inversions mọi từ là từ ngắn nhất.
:::

::: solution exr:wgrp-minus-one
1. $s_1s_2$ gửi $(v_1, v_2)$ đến $s_1(v_1, -v_2) = (-v_2, v_1)$. Ta áp dụng nó hai lần và được $(-v_1, -v_2)$.
2. Một phần tử của $W(A_2)$ gửi $\varepsilon_1 - \varepsilon_2$ đến $\varepsilon_{w(1)} - \varepsilon_{w(2)}$. Với $w = -1$ ta cần $w(1) = 2$ và $w(2) = 1$. Cũng như vậy $\varepsilon_2 - \varepsilon_3$ cho $w(2) = 3$. Đây là một mâu thuẫn.
3. Với $\beta \in \Phi^+$ nghiệm $-w\beta$ âm khi và chỉ khi $w\beta$ dương. Vậy $n(-w) = N - n(w)$, và $n$ là độ dài theo @prop:wgrp-length-inversions.
:::

::: solution exr:wgrp-reading
Ở bước $a$ hành lang vượt qua gương của $s_{i_1}\cdots s_{i_{a-1}}(\alpha_{i_a})$. Với $(1, 2)$ đó là gương của $\alpha_1$ rồi gương của $s_1(\alpha_2) = \alpha_1 + \alpha_2$. Hành lang kết thúc tại $s_1s_2C$, buồng có nhãn $(1\ 2\ 3)$. Với $(2, 1)$ đó là gương của $\alpha_2$ rồi gương của $s_2(\alpha_1) = \alpha_1 + \alpha_2$. Hành lang kết thúc tại $s_2s_1C$, buồng có nhãn $(1\ 3\ 2)$. Hành lang thứ nhất đi ngược chiều kim đồng hồ và hành lang thứ hai đi cùng chiều kim đồng hồ.
:::

::: solution exr:wgrp-finite
1. Mỗi phép phản xạ $s_\beta$ đưa $\Phi$ đến $\Phi$, nên $w\alpha_j$ là một nghiệm với mỗi $j$. Theo (B2) nó là một tổ hợp nguyên của $\Delta$. Các hệ số của nó là cột $j$ của ma trận của $w$. Vậy với mỗi cột trong $\ell$ cột có nhiều nhất $\lvert\Phi\rvert$ lựa chọn, và có nhiều nhất $\lvert\Phi\rvert^\ell$ ma trận. Một ánh xạ tuyến tính được xác định bởi ma trận của nó.
2. Cho $t = ws_\alpha w^{-1}$. Nếu $(v, w\alpha) = 0$, thì $(w^{-1}v, \alpha) = 0$, vì $w$ giữ nguyên tích trong. Vậy $s_\alpha w^{-1}v = w^{-1}v$ và $tv = v$. Cũng vậy $t(w\alpha) = ws_\alpha(\alpha) = -w\alpha$. Phép phản xạ $s_{w\alpha}$ có cùng các giá trị trên siêu phẳng trực giao với $w\alpha$ và trên $w\alpha$. Chúng sinh ra $E$, nên $t = s_{w\alpha}$.
:::

::: solution exr:wgrp-simple-permutes
Với một số thực $t > 0$ cho $\gamma$ là vectơ với $(\gamma, \alpha_i) = t$ và $(\gamma, \alpha_j) = 1$ với $j \neq i$. Nó tồn tại vì $\Delta$ là một cơ sở của $E$, và nó nằm trong $C$. Cho $\beta = \sum_j k_j\alpha_j$ là một nghiệm dương với $\beta \neq \alpha_i$. Theo (R2) một $k_j$ nào đó với $j \neq i$ ít nhất là $1$, nên $(\gamma, \beta) \geq 1$. Số $\langle\gamma, \alpha_i\rangle\lvert(\alpha_i, \beta)\rvert$ là $t$ nhân với một hằng số phụ thuộc vào $\beta$. Có hữu hạn $\beta$, nên với $t$ nhỏ nó nhỏ hơn $1$ với mọi nghiệm đó.

Khi đó $(s_i\gamma, \beta) = (\gamma, \beta) - \langle\gamma, \alpha_i\rangle(\alpha_i, \beta) > 0$ với mỗi nghiệm dương $\beta \neq \alpha_i$, và $(s_i\gamma, \alpha_i) = -t < 0$. Vì $(\gamma, s_i\beta) = (s_i\gamma, \beta) > 0$ và $\gamma \in C$, nghiệm $s_i\beta$ dương. Nó không phải là $\alpha_i$, vì $s_i(-\alpha_i) = \alpha_i$ và $\beta \neq -\alpha_i$. Vậy $s_i$ đưa $\Phi^+ \setminus \{\alpha_i\}$ vào chính nó. Nó là đơn ánh và tập này hữu hạn, nên nó là một hoán vị của tập này.
:::

::: solution exr:wgrp-length-inversions
Cho $u_a = s_{i_{a+1}}\cdots s_{i_k}$. Khi đó $\gamma_a = u_a^{-1}(\alpha_{i_a})$.

1. Theo phần 3 của @prop:wgrp-finite, $s_{\gamma_a} = u_a^{-1}s_{i_a}u_a$. Vì $w = s_{i_1}\cdots s_{i_a}u_a$, ta được $ws_{\gamma_a} = s_{i_1}\cdots s_{i_a}s_{i_a}u_a = s_{i_1}\cdots s_{i_{a-1}}u_a$.

2. Giả sử $\gamma_a = \pm\gamma_b$ với $a < b$. Khi đó $s_{\gamma_a} = s_{\gamma_b}$. Theo phần 1 từ này sau khi bỏ $i_a$ và từ này sau khi bỏ $i_b$ có cùng tích. Ta giản ước các chữ cái chung ở hai đầu và được
$$ s_{i_{a+1}}\cdots s_{i_b} = s_{i_a}s_{i_{a+1}}\cdots s_{i_{b-1}} . $$
Nhân với $s_{i_a}$ ở bên trái: $s_{i_a}s_{i_{a+1}}\cdots s_{i_b} = s_{i_{a+1}}\cdots s_{i_{b-1}}$. Vậy $w$ là tích của một từ với $k - 2$ chữ cái, một mâu thuẫn.

3. Đặt $\beta_k = \beta$ và $\beta_{a-1} = s_{i_a}\beta_a$, nên $\beta_a = u_a\beta$. Theo @lem:wgrp-simple-permutes, áp dụng cho $\beta_a$ hoặc $-\beta_a$, dấu của $\beta_a$ và $\beta_{a-1}$ khác nhau khi và chỉ khi $\beta_a = \pm\alpha_{i_a}$. Điều này có nghĩa là $\beta = \pm\gamma_a$. Theo phần 2 điều này xảy ra với nhiều nhất một $a$. Vậy $w\beta = \beta_0$ âm khi và chỉ khi $\beta$ là một trong các nghiệm $\pm\gamma_a$. Với mỗi $a$ đúng một trong $\gamma_a$ và $-\gamma_a$ dương, và theo phần 2 cả $k$ nghiệm dương này khác nhau. Do đó $n(w) = k = \ell(w)$.
:::

::: solution exr:wgrp-longest
*Tồn tại.* $W$ hữu hạn, nên có $w$ với độ dài lớn nhất. Khi đó $\ell(ws_i) < \ell(w)$ với mọi $i$. Theo phần 2 của @prop:wgrp-length-inversions mọi $w\alpha_i$ âm. Một nghiệm dương là một tổ hợp của các $\alpha_i$ với các hệ số $\geq 0$. Vậy ảnh của nó là một tổ hợp của các nghiệm âm với các hệ số như thế, và nó âm. Do đó $w(\Phi^+) \subseteq \Phi^-$. Cả hai tập có $N$ phần tử, nên chúng bằng nhau.

*Duy nhất.* Nếu $w(\Phi^+) = w'(\Phi^+) = \Phi^-$, thì $w^{-1}w'$ gửi $\Phi^+$ đến $\Phi^+$. Vậy độ dài của nó là $0$, và $w = w'$.

*Độ dài.* $\ell(w) = n(w)$ nhiều nhất là $N$, và nó là $N$ chỉ khi $w$ gửi mọi nghiệm dương đến một nghiệm âm. Vậy $\ell(w_0) = N$ và mọi phần tử khác ngắn hơn.

*Bình phương.* Phần tử $w_0^{-1}$ gửi $\Phi^-$ đến $\Phi^+$, nên nó gửi $\Phi^+ = -\Phi^-$ đến $-\Phi^+ = \Phi^-$. Theo tính duy nhất $w_0^{-1} = w_0$.

*Công thức.* Với $\beta \in \Phi^+$ đặt $\beta' = -w_0\beta$. Ánh xạ $\beta \mapsto \beta'$ là một hoán vị của $\Phi^+$, và $ww_0\beta = -w\beta'$. Vậy $ww_0$ biến $\beta$ thành âm khi và chỉ khi $w$ giữ $\beta'$ dương, và $\ell(ww_0) = N - \ell(w)$. Ta áp dụng điều này cho $w^{-1}$ và dùng $\ell(x) = \ell(x^{-1})$ với $x = w_0w$. Điều này cho $\ell(w_0w) = \ell(w^{-1}w_0) = N - \ell(w)$.
:::

::: solution exr:wgrp-dn
1. Với $w\varepsilon_i = c_i\varepsilon_{\sigma(i)}$ cho $\chi(w) = c_1c_2\cdots c_n$. Nếu $w'\varepsilon_i = c'_i\varepsilon_{\sigma'(i)}$, thì $w'w\varepsilon_i = c_ic'_{\sigma(i)}\varepsilon_{\sigma'\sigma(i)}$. Khi $i$ chạy qua mọi chỉ số, $\sigma(i)$ cũng vậy. Vậy $\chi(w'w) = \chi(w')\chi(w)$, và $\chi$ là một đồng cấu từ $W(B_n)$ đến $\{1, -1\}$. Nó là toàn ánh, vì một lần đổi dấu duy nhất có giá trị $-1$. Hạt nhân của nó là $H$, nên $H$ là một nhóm con với một nửa trong số $2^nn!$ phần tử.

2. Phép phản xạ theo $\varepsilon_i - \varepsilon_j$ không có lần đổi dấu nào, và phép phản xạ theo $\varepsilon_i + \varepsilon_j$ có hai lần. Đây là mọi phần tử sinh của $W(D_n)$, nên $W(D_n) \subseteq H$.

3. Cho $t_{ij}$ là tích của các phép phản xạ theo $\varepsilon_i - \varepsilon_j$ và theo $\varepsilon_i + \varepsilon_j$. Phép thứ hai gửi $\varepsilon_i$ đến $-\varepsilon_j$ và $\varepsilon_j$ đến $-\varepsilon_i$, và phép thứ nhất đổi chỗ $\varepsilon_i$ và $\varepsilon_j$. Vậy $t_{ij}$ đổi dấu tại $i$ và $j$ và cố định các $\varepsilon_m$ khác. Cho $w \in H$, và cho $\sigma$ là hoán vị của nó. Các phép phản xạ theo các nghiệm $\varepsilon_i - \varepsilon_j$ sinh ra mọi hoán vị của các tọa độ, nên $\sigma \in W(D_n)$ khi xem là một ánh xạ tuyến tính. Ánh xạ $\sigma^{-1}w$ gửi mỗi $\varepsilon_i$ đến $c_i\varepsilon_i$, với một số chẵn $c_i = -1$. Ta ghép các vị trí này thành từng cặp, và $\sigma^{-1}w$ là một tích của các ánh xạ $t_{ij}$. Vậy $w \in W(D_n)$.
:::

::: solution exr:wgrp-b3-orbits
Cả năm điểm nằm trong buồng đóng $v_1 \geq v_2 \geq v_3 \geq 0$. Theo @prop:wgrp-stabilizer các phép phản xạ đơn cố định $v$ sinh ra nhóm con ổn định.

| $v$ | Các phép phản xạ đơn cố định $v$ | Cấp của nhóm con ổn định | Kích thước quỹ đạo |
| --- | --- | --- | --- |
| $(1, 0, 0)$ | $s_2$, $s_3$ | $8$ | $6$ |
| $(1, 1, 0)$ | $s_1$, $s_3$ | $4$ | $12$ |
| $(1, 1, 1)$ | $s_1$, $s_2$ | $6$ | $8$ |
| $(2, 1, 0)$ | $s_3$ | $2$ | $24$ |
| $(3, 2, 1)$ | không có | $1$ | $48$ |

Trong hàng thứ nhất $s_2$ và $s_3$ sinh ra một nhóm Weyl kiểu $B_2$. Trong hàng thứ hai hai phép phản xạ giao hoán. Trong hàng thứ ba chúng sinh ra các hoán vị của các tọa độ. Các kích thước là $48$ chia cho các cấp. Lấy hình lập phương có các đỉnh $(\pm1, \pm1, \pm1)$. Quỹ đạo thứ nhất gồm tâm của $6$ mặt. Quỹ đạo thứ hai gồm trung điểm của $12$ cạnh, và quỹ đạo thứ ba gồm $8$ đỉnh.
:::

::: solution exr:wgrp-compute
1. `Order(Pairings(rootsys.SimpleE(7)))` trả về $2903040$. Các quỹ đạo của dãy nhóm con có các kích thước $56, 27, 16, 10, 3, 2, 2$.
2. `Orbit(a, p, 8)` với `a = Pairings(rootsys.SimpleE(8))` và `p = [0 0 0 0 0 0 0 1]` trả về $240$ điểm. Với mỗi nghiệm trong $240$ nghiệm $\beta$ tính các số $\langle\beta, \alpha_j\rangle$. Một trong các nghiệm có các số $(0, \dots, 0, 1)$. Vậy quỹ đạo gồm các nghiệm, và nó có cùng số phần tử với $\Phi$. Do đó nó là $\Phi$.
3. Nhóm con ổn định của $v$ được sinh bởi $s_1, \dots, s_7$ (@prop:wgrp-stabilizer), nên đó là $W(E_7)$. Định lý quỹ đạo-nhóm con ổn định cho $\lvert W(E_8)\rvert = 240 \cdot 2903040 = 696729600$.
:::

::: solution exr:wgrp-lean
Thư viện có điều này dưới dạng một bổ đề, và phép ghép cặp cùng chỉ số là các đối số của nó.

```lean
import Mathlib

example (ι R M N : Type*) [CommRing R] [AddCommGroup M] [Module R M]
    [AddCommGroup N] [Module R N] (P : RootPairing ι R M N) (i : ι) :
    RootPairing.Equiv.reflection P i ∈ P.weylGroup := by
  exact P.reflection_mem_weylGroup i
```

Nhóm Weyl được định nghĩa là nhóm con mà các phép phản xạ sinh ra, và một phần tử sinh thuộc nhóm con đó.
:::

::: solution exr:wgrp-generated
1. Cho $\gamma \in C$. Nhóm $W' \subseteq W$ hữu hạn, nên ta có thể chọn $w \in W'$ sao cho $(w\gamma', \gamma)$ lớn nhất có thể. Với mỗi $i$ cũng có $s_iw \in W'$. Vậy $(w\gamma', \gamma) \geq (s_iw\gamma', \gamma) = (w\gamma', \gamma) - \langle w\gamma', \alpha_i\rangle(\alpha_i, \gamma)$, và $\langle w\gamma', \alpha_i\rangle \geq 0$. Số này không phải là $0$, vì $w\gamma'$ chính quy. Do đó $w\gamma' \in C$.

2. Với $\delta \neq \pm\beta$ các siêu phẳng $P_\delta$ và $P_\beta$ khác nhau theo (R2), nên $P_\delta \cap P_\beta$ là một không gian con thực sự của $P_\beta$. Một không gian vectơ thực không phải là hợp của hữu hạn không gian con thực sự. Vậy có $q \in P_\beta$ với $(q, \delta) \neq 0$ với mọi $\delta \neq \pm\beta$. Đặt $\gamma' = q + t\beta$ với $t > 0$. Khi đó $(\gamma', \beta) = t(\beta, \beta)$ dần tới $0$ cùng với $t$, và $(\gamma', \delta)$ dần tới $(q, \delta) \neq 0$. Vậy một $t$ nhỏ có tính chất này. Nói riêng $\gamma'$ chính quy.

3. Vì $w\gamma' \in C$ và $(w\gamma', w\beta) = (\gamma', \beta) > 0$, nghiệm $w\beta$ dương. Giả sử nó không đơn. Cơ sở nghiệm gồm các nghiệm dương không phải là tổng của hai nghiệm dương (@thm:rsys-base-exists). Vậy $w\beta = \delta_1 + \delta_2$ với $\delta_1, \delta_2 \in \Phi^+$. Không nghiệm nào trong đó là $\pm w\beta$: nếu không thì nghiệm kia sẽ là $0$ hoặc $2w\beta$. Vậy $w^{-1}\delta_1$ và $w^{-1}\delta_2$ không phải là $\pm\beta$. Các số $(\gamma', w^{-1}\delta_1) = (w\gamma', \delta_1)$ và $(\gamma', w^{-1}\delta_2)$ dương, và theo phần 2 mỗi số lớn hơn $(\gamma', \beta)$. Nhưng tổng của chúng là $(\gamma', \beta)$, một mâu thuẫn. Vậy $w\beta = \alpha_i$ với một $i$ nào đó.

Khi đó $\beta = w^{-1}\alpha_i$ với $w^{-1} \in W'$, và đây là phần 1 của định lý. Theo phần 3 của @prop:wgrp-finite, $s_\beta = w^{-1}s_iw \in W'$. Vậy $W'$ chứa mọi phần tử sinh của $W$.
:::

::: solution exr:wgrp-regular
1. Cho $P_\beta \neq P_\delta$ là hai gương. Nếu đoạn thẳng từ $\gamma$ đến $\gamma'$ có một điểm $q \in P_\beta \cap P_\delta$, thì $q \neq \gamma$, và $\gamma'$ nằm trên đường thẳng qua $\gamma$ và $q$. Vậy $\gamma'$ thuộc không gian sinh của $\gamma$ và $P_\beta \cap P_\delta$, vốn có số chiều nhiều nhất là $\ell - 1$. Có hữu hạn không gian con như vậy. Buồng $C'$ là một tập mở khác rỗng, nên nó không nằm trong hợp của chúng. Chọn $\gamma' \in C'$ ở ngoài chúng.

2. Đoạn thẳng gặp các gương tại hữu hạn điểm $q_1, \dots, q_r$ theo thứ tự này, và mỗi điểm chỉ nằm trên một gương $P_{\beta_a}$. Giữa hai điểm kề nhau đoạn thẳng ở trong một buồng. Cho $D_0 = C, D_1, \dots, D_r = C'$ là các buồng này. Ta chứng tỏ $D_a = s_{\beta_a}D_{a-1}$. Trên đoạn thẳng có các điểm của $D_{a-1}$ và của $D_a$ gần $q_a$ tùy ý, ở hai phía khác nhau của $P_{\beta_a}$. Với một nghiệm $\delta \neq \pm\beta_a$ ta có $(q_a, \delta) \neq 0$, nên gần $q_a$ mọi điểm nằm cùng phía của $P_\delta$. Phép phản xạ $s_{\beta_a}$ cố định $q_a$ và giữ nguyên khoảng cách. Vậy nó gửi một điểm $x \in D_{a-1}$ gần $q_a$ đến một điểm gần $q_a$ ở phía kia của $P_{\beta_a}$, và cùng phía của mọi gương khác. Đây là một điểm của $D_a$. Một phép phản xạ đưa buồng lên buồng, nên $s_{\beta_a}D_{a-1} = D_a$. Do đó $C' = s_{\beta_r}\cdots s_{\beta_1}C$.

3. Cho $wC = C$. Khi đó $w\Delta = \Delta$ theo @eq:wgrp-equivariant, nên $w\alpha_j$ dương với mọi $j$. Giả sử $w \neq e$, và cho $(i_1, \dots, i_k)$ là một từ ngắn nhất của $w$ với $k \geq 1$ và $j = i_k$. Phần tử $w' = ws_j$ là tích của $(i_1, \dots, i_{k-1})$, và $w'\alpha_j = -w\alpha_j$ âm. Theo phần 1 của @lem:wgrp-deletion, $w = w's_j$ là tích của từ này sau khi bỏ một chữ cái. Vậy $w$ có một từ với $k - 2$ chữ cái, một mâu thuẫn. Với một buồng khác $C' = uC$ phương trình $wC' = C'$ cho $u^{-1}wuC = C$, nên $w = e$.
:::

::: solution exr:wgrp-presentation
1. Các phần tử $us_i$ và $us_j$ thuộc $wW_{ij}$, nên chúng không ngắn hơn $u$. Vậy $u\alpha_i$ và $u\alpha_j$ dương (@prop:wgrp-length-inversions). Một nghiệm dương trong không gian sinh của $\alpha_i$ và $\alpha_j$ là một tổ hợp của chúng với các hệ số $\geq 0$. Vậy ảnh của nó qua $u$ là một nghiệm với các hệ số $\geq 0$, và nó dương. Vì $a$ kết thúc bằng $i$ và $b$ kết thúc bằng $j$, ta có $\ell(ws_i) < \ell(w)$ và $\ell(ws_j) < \ell(w)$. Vậy $w\alpha_i = u(v\alpha_i)$ và $w\alpha_j = u(v\alpha_j)$ âm. Nghiệm $v\alpha_i$ thuộc không gian sinh của $\alpha_i$ và $\alpha_j$. Nếu nó dương, ảnh của nó qua $u$ sẽ dương. Vậy $v\alpha_i$ âm, và $v\alpha_j$ cũng vậy. Do đó $v$ gửi mọi nghiệm dương trong không gian sinh này đến một nghiệm âm.

2. Các nghiệm trong không gian sinh này lập thành một hệ nghiệm $\Psi$ hạng $2$ với cơ sở nghiệm $\alpha_i, \alpha_j$ và với $m$ nghiệm dương, theo bảng của $m_{ij}$ và @thm:rsys-rank-two. Ta đếm các nghiệm $\beta \in \Phi^+$ với $w\beta \in \Phi^-$. Nếu $\beta \in \Psi$, thì $w\beta = u(v\beta)$ âm theo phần 1, và điều này cho $m$ nghiệm. Phần tử $v$ hoán vị các nghiệm dương ngoài $\Psi$, vì $s_i$ và $s_j$ làm như thế theo @lem:wgrp-simple-permutes. Vậy số các $\beta$ ngoài $\Psi$ với $u(v\beta)$ âm là số các $\beta'$ ngoài $\Psi$ với $u\beta'$ âm. Theo phần 1 số này là $n(u)$. Do đó $\ell(w) = \ell(u) + m$.

Theo phần 1, $v$ là phần tử dài nhất của nhóm Weyl $W_{ij}$ của $\Psi$, và các từ ngắn nhất của nó có $m$ chữ cái $i$ và $j$. Hai chữ cái kề nhau bằng nhau sẽ triệt tiêu, nên một từ như vậy là luân phiên. Hai từ luân phiên với $m$ chữ cái có cùng tích theo @eq:wgrp-braid, nên cả hai là từ của $v$. Gọi chúng là $d_i$, kết thúc bằng $i$, và $d_j$, kết thúc bằng $j$. Cho $g$ là một từ ngắn nhất của $u$. Khi đó $(g, d_i)$ và $(g, d_j)$ là các từ của $w$ với $\ell(u) + m$ chữ cái, nên chúng là từ ngắn nhất. Theo @eq:wgrp-braid trong $G$, $X(d_i) = X(d_j)$. Vậy $X(g, d_i) = X(g, d_j)$.

3. Ta quy nạp theo $\ell(w)$. Với $\ell(w) = 0$ có một từ. Cho $\ell(w) > 0$. Nếu hai từ ngắn nhất của $w$ có cùng chữ cái cuối $i$, hãy bỏ nó. Ta được các từ ngắn nhất của $ws_i$, và các $X$ của chúng trùng nhau theo giả thiết quy nạp. Vậy các $X$ của hai từ trùng nhau. Nếu các chữ cái cuối là $i \neq j$, thì với phần 2
$$ X(a) = X(g, d_i) = X(g, d_j) = X(b) . $$
:::

::: solution exr:wgrp-a3-counts
Một phần tử của $W(A_n) = S_{n+1}$ là một danh sách các số $1, \dots, n + 1$, và độ dài của nó là số các cặp sai thứ tự. Bỏ số $n + 1$ khỏi danh sách. Còn lại một danh sách của $1, \dots, n$, và các cặp không có $n + 1$ không thay đổi. Nếu có $j$ số đứng bên phải $n + 1$, thì $n + 1$ nằm trong đúng $j$ cặp sai thứ tự. Theo chiều ngược lại, $n + 1$ có thể được chèn vào mỗi danh sách $n$ số theo đúng một cách với $j$ số ở bên phải nó, với $j = 0, 1, \dots, n$. Vậy
$$ \sum_{w \in W(A_n)} t^{\ell(w)} = (1 + t + \dots + t^n)\sum_{w \in W(A_{n-1})} t^{\ell(w)} , $$
trong đó với $n = 1$ tổng cuối là $1$. Quy nạp cho tích này. Với $n = 3$ ta được
$$ (1 + t)(1 + t + t^2)(1 + t + t^2 + t^3) = (1 + 2t + 2t^2 + t^3)(1 + t + t^2 + t^3) = 1 + 3t + 5t^2 + 6t^3 + 5t^4 + 3t^5 + t^6 . $$
Các hệ số là các số của @fig:wgrp-length-a3.
:::

::: solution exr:wgrp-reflection-groups
1. Các vectơ $u_1, \dots, u_\ell$ là một cơ sở của $E$ và $s$ không phải là ánh xạ đồng nhất. Vậy có $j$ với $su_j \neq u_j$. Vectơ $u_j - su_j$ thuộc $L$, nó không phải là $0$, và nó trực giao với gương của $s$. Một tập bị chặn chỉ chứa hữu hạn điểm của $L$. Vậy có một vectơ khác không ngắn nhất của $L$ trên đường thẳng trực giao với gương này.

2. Cho $\Phi$ là tập mọi $\pm\alpha_s$.

- Mọi vectơ của $L$ trên đường thẳng của $\alpha_s$ là một bội nguyên của $\alpha_s$. Nếu không thì ta trừ đi bội nguyên gần nhất của $\alpha_s$ và được một vectơ khác không ngắn hơn của $L$ trên đường thẳng này.
- $\Phi$ hữu hạn, vì $G$ hữu hạn, và nó không chứa $0$. Trên mỗi đường thẳng nó chứa hai vectơ đối nhau hoặc không chứa vectơ nào. Điều này cho (R2), và (R1) với không gian sinh của $\Phi$.
- Cho $g \in G$. Khi đó $gL = L$, vì $gL \subseteq L$ và $g^{-1}L \subseteq L$. Ánh xạ $gsg^{-1}$ là phép phản xạ qua siêu phẳng trực giao với $g\alpha_s$. Nó thuộc $G$, và $g$ mang các vectơ của $L$ trên đường thẳng của $\alpha_s$ đến các vectơ của nó trên đường thẳng của $g\alpha_s$. Vậy $g\alpha_s$ là một vectơ ngắn nhất, và $g\alpha_s \in \Phi$. Với $g = s'$ cho một phép phản xạ $s' \in G$ đây là (R3).
- Với $\alpha, \beta \in \Phi$ vectơ $\beta - s_\alpha\beta = \langle\beta, \alpha\rangle\alpha$ thuộc $L$. Theo điểm thứ nhất $\langle\beta, \alpha\rangle$ là một số nguyên. Đây là (R4).

Vậy $\Phi$ là một hệ nghiệm trong không gian sinh $E'$ của nó. Các phép phản xạ của $\Phi$ là các phép phản xạ trong $G$, và chúng sinh ra $G$. Chúng cố định các vectơ trực giao với $E'$. Vậy $G$ là nhóm Weyl của $\Phi$, được mở rộng bằng ánh xạ đồng nhất trên những vectơ này.

Ngược lại, cho $W$ là nhóm Weyl của một hệ nghiệm trong $E$ với cơ sở nghiệm $\Delta$. Dàn nghiệm $Q$ là tập các tổ hợp nguyên của $\Delta$ (@def:rsys-root-lattice), và mọi $s_\alpha$ đưa nó đến chính nó. Vậy $Q$ là một tập $L$ như thế cho $W$.

3. Một phép quay của $\mathbb{R}^3$ góc $72^\circ$ có vết $1 + 2\cos72^\circ = \tfrac12(1 + \sqrt5)$, và đây không phải là một số nguyên. Nếu nhóm này là nhóm Weyl của một hệ nghiệm trong $\mathbb{R}^3$, thì theo phần 2 nó sẽ đưa một tập $L$ đến chính nó. Ma trận của mỗi phần tử trong cơ sở $u_1, u_2, u_3$ sẽ có các phần tử nguyên, và vết của nó sẽ là một số nguyên. Vết không phụ thuộc vào cơ sở, một mâu thuẫn.

Coxeter tìm ra mọi nhóm hữu hạn được sinh bởi các phép phản xạ [@coxeter1934]. Các nhóm bất khả quy là các nhóm Weyl của các hệ nghiệm bất khả quy, các nhóm đối xứng của các đa giác đều, và hai nhóm nữa: nhóm của khối hai mươi mặt đều, và nhóm của một khối đều trong $\mathbb{R}^4$ với $120$ khối mười hai mặt. Trong các nhóm của đa giác đều $m$ cạnh với $m \geq 3$, chỉ những nhóm với $m = 3, 4, 6$ là nhóm Weyl (@exr:rsys-coxeter).
:::

::: solution exr:wgrp-e8-eigenvalues
Cho $g_{ij} = (\alpha_i, \alpha_j)$. Mọi nghiệm có $(\alpha, \alpha) = 2$, nên $\langle v, \alpha_i\rangle = (v, \alpha_i)$. Ma trận của các $g_{ij}$ là $U + U^{\mathsf{T}}$.

1. Cho $v = \sum x_j\alpha_j$ và $cv = \sum y_j\alpha_j$. Phép phản xạ $s_i$ chỉ thay đổi hệ số của $\alpha_i$. Trong $c$ phép phản xạ $s_8$ tác động đầu tiên và $s_1$ cuối cùng. Khi $s_i$ tác động, các hệ số với $j > i$ đã có các giá trị cuối $y_j$, và các hệ số với $j \leq i$ vẫn là $x_j$. Vậy
$$ y_i = x_i - \sum_{j \leq i} g_{ij}x_j - \sum_{j > i} g_{ij}y_j . $$
Vì $g_{ii} = 2$, đây là $y_i + \sum_{j > i} g_{ij}y_j = -x_i - \sum_{j < i} g_{ij}x_j$. Viết bằng ma trận đó là $Uy = -U^{\mathsf{T}}x$. Vậy $c$ có ma trận $-U^{-1}U^{\mathsf{T}}$. Với $\det U = 1$ ta được $\det(xI + U^{-1}U^{\mathsf{T}}) = \det(xU + U^{\mathsf{T}})$.

2. Ma trận $xU + U^{\mathsf{T}}$ có $x + 1$ trên đường chéo. Với mỗi cặp trong bảy cặp $i < j$ nó có $-x$ ở vị trí $(i, j)$ và $-1$ ở vị trí $(j, i)$. Vẽ một đồ thị với các đỉnh $1, \dots, 8$ và một cạnh cho mỗi cặp: đó là đường $1, 3, 4, 5, 6, 7, 8$ và đỉnh $2$ nối với $4$. Cùng quy tắc đó xác định một ma trận cho mỗi phần của đồ thị này. Cho $i$ là một đỉnh có một đỉnh kề $j$. Ta khai triển định thức theo hàng $i$, vốn có hai phần tử khác không, rồi theo cột $i$:
$$ p_{\text{đồ thị}} = (x + 1)\,p_{\text{đồ thị bỏ } i} - x\,p_{\text{đồ thị bỏ } i, j} . $$
Cho $P_n$ là định thức ứng với một đường có $n$ đỉnh, với $P_0 = 1$ và $P_1 = x + 1$. Khi đó $P_n = (x + 1)P_{n-1} - xP_{n-2}$, và bằng quy nạp $P_n = 1 + x + \dots + x^n$. Với đồ thị của ta lấy $i = 2$ và $j = 4$. Bỏ cả hai thì còn lại các đường $1, 3$ và $5, 6, 7, 8$. Vậy
$$ p = (x + 1)P_7 - xP_2P_4 . $$
Ở đây $(x + 1)P_7 = 1 + 2x + 2x^2 + \dots + 2x^7 + x^8$, và $P_2P_4 = 1 + 2x + 3x^2 + 3x^3 + 3x^4 + 2x^5 + x^6$. Hiệu là $p = x^8 + x^7 - x^5 - x^4 - x^3 + x + 1$.

3. Ta có $(x^5 + 1)(x^3 + 1) = x^8 + x^5 + x^3 + 1$. Ta nhân $p$ với mỗi số hạng này và cộng lại. Mọi số hạng triệt tiêu trừ $x^{16} + x^{15} + x + 1 = (x^{15} + 1)(x + 1)$.

Các nghiệm của đa thức $x^{15} + 1$ là $15$ số $z$ với $z^{15} = -1$. Cấp của chúng với tư cách là các căn của đơn vị là $2d$ với $d$ là một ước của $15$, tức là $2$, $6$, $10$ hoặc $30$. Các nghiệm của $x^5 + 1$ là các số cấp $2$ hoặc $10$, và các nghiệm của $x^3 + 1$ là các số cấp $2$ hoặc $6$. Mọi đa thức này có các nghiệm đơn. Ở vế phải $-1$ là một nghiệm kép, và ở vế trái hai thừa số đã biết chiếm trọn nghiệm này. Vậy các nghiệm của $p$ là các số có cấp đúng bằng $30$. Đó là $e^{2\pi ik/30}$ với $k = 1, 7, 11, 13, 17, 19, 23, 29$, tám số khác nhau.

Vậy $c$ có tám trị riêng khác nhau và chéo hóa được trên $\mathbb{C}$. Lũy thừa bậc $k$ của nó là ánh xạ đồng nhất khi và chỉ khi mọi trị riêng có lũy thừa bậc $k$ bằng $1$. Do đó cấp của $c$ là $30$, và $h_W = 30$.
:::
