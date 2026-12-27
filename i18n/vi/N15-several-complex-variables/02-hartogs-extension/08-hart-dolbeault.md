---
title: "Bổ đề Dolbeault và Grothendieck"
source: content/N15-several-complex-variables/02-hartogs-extension/08-hart-dolbeault.md
source_hash: "4a67ed10"
translator: agent
reviewed_by: ""
---

Điều kiện $\bar\partial f = 0$ là cần để $\bar\partial u = f$ có nghiệm. Trên những tập nào thì điều kiện này là đủ? Mục này trả lời câu hỏi đó cho các đa đĩa, và cho các dạng thuộc mọi kiểu.

::: theorem thm:hart-dolbeault (Bổ đề Dolbeault-Grothendieck) {lean="none: thư viện không có định lý này"}
Cho $n \ge 1$, cho $D_1, \ldots, D_n$ là các tập mở bị chặn trong mặt phẳng, và $D = D_1 \times \cdots \times D_n$. Cho $0 \le p \le n$ và $q \ge 0$, và cho $f$ là một dạng trơn kiểu $(p, q + 1)$ trên một tập mở chứa $\overline D$, với $\bar\partial f = 0$. Khi đó có một dạng trơn $u$ kiểu $(p, q)$ trên một tập mở chứa $\overline D$, thỏa mãn $\bar\partial u = f$ trên tập mở đó.
:::

Đây là **bổ đề Dolbeault-Grothendieck**. Với $q + 1 > n$, dạng duy nhất là $f = 0$, và $u = 0$ là một nghiệm.

Kế hoạch của chứng minh có bốn bước. @fig:hart-induction cho thấy các bước này với $n = 3$.

1. Sắp xếp các số hạng của $f$ theo các vi phân $d\bar z_1, \ldots, d\bar z_n$, và gọi $d\bar z_k$ là vi phân cuối cùng có mặt.
2. Vì $\bar\partial f = 0$, các hệ số đứng cạnh $d\bar z_k$ chỉnh hình theo các biến sau, là $z_{k+1}, \ldots, z_n$.
3. Giải một phương trình theo biến $z_k$ bằng phép biến đổi. Các biến sau chỉ là tham số, nên nghiệm vẫn chỉnh hình theo các biến đó.
4. Trừ đi. Phần còn lại chỉ chứa $d\bar z_1, \ldots, d\bar z_{k-1}$. Lặp lại trên một tập mở nhỏ hơn.

::: figure fig:hart-induction {fig=n15-hart-induction width=0.9}
Các bước với $n = 3$ và một dạng kiểu $(0, 1)$. Mỗi bước bỏ đi vi phân cuối cùng và làm tập mở nhỏ hơn, nhưng tập mở này luôn chứa $\overline D$. Hàm $u_j$ là nghiệm của phương trình theo biến $z_j$. Một ô được tô màu là một hệ số có thể khác 0. Chữ ở bên cạnh cho biết mọi hệ số chỉnh hình theo những biến nào.
:::

::: proof
Với $0 \le k \le n$, gọi $S_k$ là phát biểu của định lý cho các dạng $f$ chỉ chứa $d\bar z_1, \ldots, d\bar z_k$ và không chứa vi phân nào trong $d\bar z_{k+1}, \ldots, d\bar z_n$. Ta chứng minh $S_k$ bằng quy nạp theo $k$. Định lý là $S_n$.

*Bước đầu.* Một dạng kiểu $(p, q + 1)$ chứa ít nhất một $d\bar z_j$ trong mỗi số hạng. Vậy với $k = 0$, ta có $f = 0$, và $u = 0$ là một nghiệm.

*Sắp xếp.* Cho $k \ge 1$, và giả sử $S_{k-1}$ đã được chứng minh. Cho $f$ là một dạng chỉ chứa $d\bar z_1, \ldots, d\bar z_k$. Viết
$$ f = d\bar z_k \wedge g + h , \qquad g = \sum_{J, K} g_{JK} \, dz_J \wedge d\bar z_K , $$ {#eq:hart-sort}
trong đó $g$ và $h$ chỉ chứa $d\bar z_1, \ldots, d\bar z_{k-1}$. Ở đây $g$ có kiểu $(p, q)$, $\lvert J \rvert = p$, $\lvert K \rvert = q$ và $K \subseteq \{1, \ldots, k-1\}$. Cho $j > k$. Trong $\bar\partial f$, các số hạng chứa cả $d\bar z_j$ lẫn $d\bar z_k$ là
$$ \sum_{J, K} \bar\partial_j g_{JK} \, d\bar z_j \wedge d\bar z_k \wedge dz_J \wedge d\bar z_K , $$
vì $\bar\partial h$ không có số hạng nào chứa cả hai. Các tích vi phân này độc lập tuyến tính, nên
$$ \bar\partial_j g_{JK} = 0 \qquad \text{với mọi } j > k . $$ {#eq:hart-later}

*Một phương trình.* Tập compact $\overline D = \overline{D_1} \times \cdots \times \overline{D_n}$ có khoảng cách dương đến phần bù của tập mở mà trên đó $f$ được cho. Vậy có các tập mở bị chặn $D_j'' \supset \overline{D_j}$ sao cho $f$ được cho trên một tập mở chứa $\overline{D''}$, trong đó $D'' = D_1'' \times \cdots \times D_n''$. Chọn các tập mở $D_j'$ có $\overline{D_j} \subset D_j'$ và $\overline{D_j'} \subset D_j''$, và theo @prop:pou-cutoff chọn một hàm $\psi \in C^\infty_c(D_k'')$ có $\psi = 1$ trên $D_k'$. Với $z \in D''$, đặt
$$ G_{JK}(z) = \frac1\pi \int_{D_k''} \frac{\psi(\zeta) \, g_{JK}(z_1, \ldots, z_{k-1}, \zeta, z_{k+1}, \ldots, z_n)}{z_k - \zeta} \, d\lambda(\zeta) . $$ {#eq:hart-step}
Hàm $\psi g_{JK}$ trơn, và bằng 0 khi $\zeta$ ở ngoài một tập con compact của $D_k''$. Theo @prop:hart-transform, với các biến khác là tham số, $G_{JK}$ trơn trên $D''$, và
$$ \bar\partial_k G_{JK} = \psi \, g_{JK} , \qquad \bar\partial_j G_{JK} = 0 \quad \text{với } j > k . $$
Trên $D' = D_1' \times \cdots \times D_n'$, vế phải thứ nhất là $g_{JK}$.

*Trừ đi.* Đặt $G = \sum_{J, K} G_{JK} \, dz_J \wedge d\bar z_K$. Trên $D'$, ta có
$$ \bar\partial G = \sum_{J, K} \sum_{j \le k} \bar\partial_j G_{JK} \, d\bar z_j \wedge dz_J \wedge d\bar z_K = d\bar z_k \wedge g + h_1 , $$
trong đó $h_1$ gom các số hạng có $j < k$ và chỉ chứa $d\bar z_1, \ldots, d\bar z_{k-1}$. Vậy $f - \bar\partial G = h - h_1$ trên $D'$. Dạng này chỉ chứa $d\bar z_1, \ldots, d\bar z_{k-1}$ và là $\bar\partial$-đóng. Tập mở $D'$ chứa $\overline D$. Theo $S_{k-1}$, có một dạng trơn $v$ ở gần $\overline D$ sao cho $\bar\partial v = f - \bar\partial G$. Khi đó $u = v + G$ thỏa mãn $\bar\partial u = f$ ở gần $\overline D$, và $S_k$ được chứng minh.
:::

Với $p = 0$, $q = 0$ và $n = 2$, chứng minh diễn ra như sau. Cho $f = f_1 \, d\bar z + f_2 \, d\bar w$. Trước mỗi phép biến đổi, ta nhân với một hàm cắt chỉ phụ thuộc vào biến lấy tích phân. Vậy các phương trình đúng trên một tích nhỏ hơn. Giải $\frac{\partial G}{\partial \bar w} = f_2$ bằng phép biến đổi theo $w$. Khi đó $f - \bar\partial G = h \, d\bar z$, và $h$ chỉnh hình theo $w$ vì dạng này đóng. Giải $\frac{\partial v}{\partial \bar z} = h$ bằng phép biến đổi theo $z$. Phép biến đổi này giữ nguyên $\frac{\partial v}{\partial \bar w} = 0$, nên $u = G + v$.

## Toàn bộ đa đĩa

Nghiệm trong bổ đề xác định trên một tập nhỏ hơn tập xác định của $f$. Trên một đa đĩa, ta không mất gì cả.

::: corollary cor:hart-polydisc (Phương trình trên một đa đĩa) {lean="none: thư viện không có hệ quả này"}
Cho $P = \{ z \in \mathbb{C}^n : \lvert z_j - a_j \rvert < r_j \text{ với mọi } j \}$ với $0 < r_j \le \infty$. Nói riêng, trường hợp $P = \mathbb{C}^n$ được phép. Cho $f$ là một dạng trơn kiểu $(p, q + 1)$ trên $P$ với $q \ge 0$ và $\bar\partial f = 0$. Khi đó có một dạng trơn $u$ kiểu $(p, q)$ trên $P$ thỏa mãn $\bar\partial u = f$.
:::

::: proof
Chọn các đa đĩa $P_1, P_2, \ldots$ có tâm $a$ và các bán kính hữu hạn sao cho $\overline{P_m} \subset P_{m+1}$ và hợp của mọi $P_m$ là $P$.

Theo @thm:hart-dolbeault, với mỗi $m$ có một dạng trơn $v_m$ ở gần $\overline{P_m}$ sao cho $\bar\partial v_m = f$. Nhân dạng này với một hàm cắt bằng 1 trên $P_m$ và có giá là tập con của tập mà trên đó $v_m$ được cho. Vậy ta có thể giả sử $v_m$ trơn trên $P$ và $\bar\partial v_m = f$ trên $P_m$. Ta xây dựng các dạng mới $u_m$ có cùng hai tính chất đó và gần nhau. Bắt đầu với $u_1 = v_1$ và $u_2 = v_2$. Cho $m \ge 2$ và giả sử đã tìm được $u_m$. Dạng $v_{m+1} - u_m$ là $\bar\partial$-đóng trên $P_m$.

*Trường hợp $q \ge 1$.* Theo @thm:hart-dolbeault cho $\overline{P_{m-1}} \subset P_m$, có một dạng trơn $w$ kiểu $(p, q - 1)$ ở gần $\overline{P_{m-1}}$ sao cho $\bar\partial w = v_{m+1} - u_m$. Dùng một hàm cắt, ta được $w$ trơn trên $P$, và phương trình đúng trên $P_{m-1}$. Đặt $u_{m+1} = v_{m+1} - \bar\partial w$. Khi đó $\bar\partial u_{m+1} = f$ trên $P_{m+1}$ và $u_{m+1} = u_m$ trên $P_{m-1}$. Vậy trên mỗi $P_{m-1}$, các dạng $u_m, u_{m+1}, \ldots$ đều bằng nhau. Gọi $u$ là dạng chung này. Dạng $u$ trơn trên $P$, và $\bar\partial u = f$.

*Trường hợp $q = 0$.* Bây giờ $v_{m+1} - u_m = \sum_J h_J \, dz_J$, và các $h_J$ là những hàm trên $P$ chỉnh hình trên $P_m$. Theo @thm:hsev-taylor, chuỗi Taylor của $h_J$ tại $a$ hội tụ đều trên $\overline{P_{m-1}}$. Vậy có các đa thức $p_J$ sao cho $\lvert h_J - p_J \rvert \le 2^{-m}$ trên $P_{m-1}$. Đặt $u_{m+1} = v_{m+1} - \sum_J p_J \, dz_J$. Các đa thức chỉnh hình, nên $\bar\partial u_{m+1} = f$ trên $P_{m+1}$, và các hệ số của $u_{m+1} - u_m$ có giá trị tuyệt đối không vượt quá $2^{-m}$ trên $P_{m-1}$. Vậy các hệ số của $u_m$ hội tụ đều trên mỗi $P_l$. Gọi $u$ là giới hạn.

Cố định $l \ge 2$. Với $m \ge l$, các hệ số của $u_m - u_l$ chỉnh hình trên $P_l$, vì cả hai dạng là nghiệm của $\bar\partial u = f$ trên đó. Các hệ số này hội tụ đều trên $P_{l-1}$, nên theo @thm:hsev-weierstrass, các hệ số của $u - u_l$ chỉnh hình trên $P_{l-1}$. Vậy $u$ trơn trên đó, và $\bar\partial u = \bar\partial u_l = f$ trên $P_{l-1}$. Điều này đúng với mỗi $l$.
:::

Hai trường hợp này khác nhau. Với $q \ge 1$, hiệu của hai nghiệm lại có dạng $\bar\partial w$, và ta có thể khử hiệu này. Với $q = 0$, hiệu này chỉnh hình. Ta chỉ có thể làm cho hiệu này nhỏ, và muốn vậy ta cần biết rằng một hàm chỉnh hình trên $P_m$ gần với một hàm chỉnh hình trên toàn bộ $P$. Trên các tập khác, điều này có thể sai: trên hình vành khăn $1 < \lvert z \rvert < 2$ trong mặt phẳng, hàm $\frac1z$ không gần với hàm nguyên nào, như ta thấy khi lấy tích phân trên một đường tròn. Mục 6.5 trở lại câu hỏi này.

Cho $q \ge 1$. Các dạng trơn $\bar\partial$-đóng kiểu $(p, q)$ trên một tập mở, lấy thương theo các dạng $\bar\partial u$ với $u$ trơn kiểu $(p, q - 1)$, tạo thành một không gian vectơ, gọi là một *nhóm Dolbeault*. Hệ quả nói rằng các không gian này bằng 0 với một đa đĩa. Chương 10 nghiên cứu các không gian này với $p = 0$.

::: check chk:hart-dolbeault
1. Cho $n = 1$. Với những $p$ và $q$ nào thì dạng $f$ trong @thm:hart-dolbeault có thể khác 0? Khi đó công thức nào giải phương trình?
2. Giải $\bar\partial u = \bar w \, d\bar z \wedge d\bar w$ trên $\mathbb{C}^2$ bằng các bước của chứng minh.
3. Trong chứng minh của @cor:hart-polydisc, vì sao ta không thể lấy giới hạn của các dạng $v_m$?
:::
