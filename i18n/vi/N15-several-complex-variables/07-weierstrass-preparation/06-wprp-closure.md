---
title: "Các môđun các mầm là đóng"
source: content/N15-several-complex-variables/07-weierstrass-preparation/06-wprp-closure.md
source_hash: "f6fe091e"
translator: agent
reviewed_by: ""
---

Một iđêan $I$ của $\mathcal{O}_n$ là một tập các mầm. Xét một dãy các hàm $F_k$ trên một lân cận chung của $0$, trong đó mầm của mỗi $F_k$ thuộc $I$ và dãy hội tụ đều tới $F$. Mầm của $F$ có thuộc $I$ không? Với một biến, câu trả lời là “có”: ta có $I = (z^m)$, và $F \in I$ nói rằng $m$ hệ số Taylor đầu tiên bằng $0$. Ta bắt đầu với một iđêan theo hai biến, trong đó ta có thể viết ra mọi cận.

::: example ex:wprp-ideal (Iđêan sinh bởi $w^2 - z$ và $zw$)
Đặt $W = w^2 - z$, $I = (W, zw) \subseteq \mathcal{O}_2$ và $P = \{|z| < \frac14\} \times \{|w| < 1\}$. Cho $F$ chỉnh hình trên $P$ với $|F| \le M$. Ta chia: $F = qW + r_0(z) + r_1(z)w$. Trong @sec:wprp-division, ta đã tìm được $|r_0|, |r_1| \le \frac43M$.

Khi nào mầm của $F$ thuộc $I$? Phép chia biến $I$ thành tập các cặp $(r_0, r_1)$ của những mầm thuộc $I$ có bậc nhỏ hơn 2 theo $w$. Các cặp này tạo thành một môđun trên $\mathcal{O}_1$, sinh bởi các phần dư của $zw$ và $zw \cdot w = zW + z^2$, tức là bởi $(0, z)$ và $(z^2, 0)$. Vậy
$$ F \in I \iff z^2 \mid r_0 \text{ và } z \mid r_1 . $$
Khi đó $r_1/z$ chỉnh hình với $|z| < \frac14$, và theo nguyên lý cực đại (@thm:hsev-maximum), $|r_1/z| \le \frac{16}{3}M$ và $|r_0/z^2| \le \frac{64}{3}M$. Với $z^2 = w \cdot zw - zW$, ta được
$$ F = \left( q - z \, \frac{r_0}{z^2} \right) W + \left( \frac{r_1}{z} + w \, \frac{r_0}{z^2} \right) zw . $$ {#eq:wprp-ideal}
Ở gần cạnh $|w| = 1$, ta có $|q| = |F - r|/|W| \le \frac43(1 + \frac83)M = \frac{44}{9}M$, và theo nguyên lý cực đại, cận này đúng trên $P$. Vậy hệ số thứ nhất không vượt quá $(\frac{44}{9} + \frac{16}{3})M = \frac{92}{9}M$, và hệ số thứ hai không vượt quá $\frac{80}{3}M$. Các hàm $F \in I$ với $|F| \le M$ có các hệ số không vượt quá $27M$ trên toàn bộ đa đĩa $P$.

Viết theo các hệ số Taylor của $F = \sum f_{ij}z^iw^j$, điều kiện là $f_{00} = 0$, $f_{01} = 0$ và $f_{10} + f_{02} = 0$. Một giới hạn đều bảo toàn điều kiện này.
:::

Nói chung có vô hạn điều kiện. Công cụ thích hợp là cận, và ta chứng minh cận trước. Với một vectơ $F = (F^1, \dots, F^p)$ gồm các hàm, gọi $\sup_P |F|$ là số lớn nhất trong các số $\sup_P |F^i|$.

::: theorem thm:wprp-bounds (Các hệ số kèm theo cận) {lean="none: dựa trên thm:wprp-division"}
Cho $n \ge 0$ và $p \ge 1$, và cho $M \subseteq \mathcal{O}_n^p$ là một môđun con. Cho $G_1, \dots, G_m$ là các hàm nhận giá trị trong $\mathbb{C}^p$, chỉnh hình ở gần $0$ và có các mầm sinh ra $M$. Cho $P$ là một đa đĩa có tâm $0$, hoặc bất kỳ lân cận mở nào khác của $0$. Khi đó có một đa đĩa $P_1 \subseteq P$ có tâm $0$ và một số $C$ với tính chất sau. Nếu $F \in \mathcal{O}(P)^p$ bị chặn và mầm của $F$ tại $0$ thuộc $M$, thì có $c_1, \dots, c_m \in \mathcal{O}(P_1)$ sao cho
$$ F = \sum_{j = 1}^{m} c_jG_j \text{ trên } P_1 , \qquad \sup_{P_1} |c_j| \le C \sup_P |F| . $$ {#eq:wprp-bounds}
:::

Số $C$ và đa đĩa $P_1$ phụ thuộc vào $P$ và vào $G_1, \dots, G_m$, không phụ thuộc vào $F$. Nếu tính chất này đúng với $P_1$, thì nó đúng với mỗi đa đĩa nhỏ hơn.

Kế hoạch của chứng minh như sau. Với $p = 1$, ta chia cho một đa thức Weierstrass của iđêan. Phần dư là một vectơ gồm các hàm của $z'$, thuộc một môđun trên $\mathcal{O}_{n - 1}$, và với môđun này ta dùng quy nạp theo $n$. Với $p > 1$, ta tách riêng thành phần thứ nhất.

::: proof
*Hai nhận xét.* (a) Tính chất này không phụ thuộc vào các phần tử sinh. Giả sử tính chất đúng với các phần tử sinh $G'_1, \dots, G'_s$ của $M$. Ở gần $0$, ta có $G'_i = \sum_j h_{ij}G_j$ với các $h_{ij}$ chỉnh hình. Chọn $P_1$ đủ nhỏ để đẳng thức này đúng ở gần $\bar P_1$. Khi đó $\sum_i c'_iG'_i = \sum_j \left( \sum_i c'_ih_{ij} \right) G_j$, và các hệ số mới có một cận với một số $C$ khác. (b) Tính chất này không phụ thuộc vào các tọa độ tuyến tính. Chính vì vậy ta đã phát biểu tính chất cho mọi lân cận mở $P$ của $0$. Một ánh xạ tuyến tính khả nghịch $L$ biến các lân cận mở thành các lân cận mở, và mỗi lân cận mở chứa một đa đĩa $P_1$ trong các tọa độ mới.

*Trường hợp $n = 0$.* Ở đây $M$ là một không gian con của $\mathbb{C}^p$. Một số trong các $G_j$ tạo thành một cơ sở của $M$, và các tọa độ đối với một cơ sở là các hàm tuyến tính, nên bị chặn.

Bây giờ cho $n \ge 1$, và giả sử định lý đúng với $n - 1$ và mọi $p$.

*Trường hợp $p = 1$.* Ở đây $M = I$ là một iđêan. Với $I = 0$, lấy $P_1 \subseteq P$ là một đa đĩa bất kỳ có tâm $0$ mà trên đó mọi $G_j$ đều xác định. Mầm của $F$ bằng $0$, nên $F = 0$ trên $P_1$ theo @thm:hsev-identity, và ta lấy mọi $c_j = 0$. Giả sử $I \ne 0$. Theo (b) và @thm:wprp-preparation, ta có thể chọn các tọa độ sao cho $I$ chứa một đa thức Weierstrass $W$ theo $z_n$ có bậc $k$. Nếu $k = 0$, thì $W = 1$ sinh ra $I$, và $F = F \cdot W$. Vậy tính chất đúng với phần tử sinh $W$, với $C = 1$ và một đa đĩa $P_1 \subseteq P$ bất kỳ, và theo (a), tính chất đúng với các $G_j$. Bây giờ cho $k \ge 1$. Theo @lem:wprp-good, có một đa đĩa $Q = Q' \times D \subseteq P$ tốt đối với $W$. Theo @thm:wprp-division,
$$ F = qW + \sum_{j < k} r_jz_n^j \text{ trên } Q , \qquad \sup_Q |q|, \ \sup_{Q'} |r_j| \le C_1 \sup_P |F| . $$
Gọi $M'$ là tập mọi $(s_0, \dots, s_{k - 1}) \in \mathcal{O}_{n - 1}^k$ sao cho $\sum_j s_jz_n^j \in I$. Tập này là một môđun con, và theo @thm:wprp-noetherian và @prop:noeth-fg-module, nó có hữu hạn phần tử sinh $S_1, \dots, S_t$. Các mầm của $F$ và $W$ thuộc $I$, nên mầm của $(r_0, \dots, r_{k - 1})$ thuộc $M'$. Theo giả thiết quy nạp theo $n$, áp dụng cho lân cận $Q'$, có $P'_1 \subseteq Q'$ và $C_2$ sao cho
$$ (r_0, \dots, r_{k - 1}) = \sum_{i = 1}^{t} c_iS_i \text{ trên } P'_1 , \qquad \sup_{P'_1} |c_i| \le C_2 \max_j \sup_{Q'} |r_j| \le C_1C_2 \sup_P |F| . $$
Gọi $R_i$ là đa thức theo $z_n$ có các hệ số $S_i$. Khi đó $F = qW + \sum_i c_iR_i$ trên $P'_1 \times D$. Các mầm $W, R_1, \dots, R_t$ sinh ra $I$, và tính chất đúng với các phần tử sinh này. Theo (a), tính chất đúng với $G_1, \dots, G_m$.

*Trường hợp $p > 1$.* Giả sử định lý đúng với $n$ này và với $p - 1$. Gọi $I$ là iđêan gồm các thành phần thứ nhất của các phần tử của $M$. Các mầm $G_1^1, \dots, G_m^1$ sinh ra iđêan này. Theo trường hợp $p = 1$, có một đa đĩa $Q \subseteq P$ và $C_3$ sao cho
$$ F^1 = \sum_j b_jG_j^1 \text{ trên } Q , \qquad \sup_Q |b_j| \le C_3 \sup_P |F| . $$
Ta thu nhỏ $Q$ sao cho mọi $G_j$ chỉnh hình ở gần $\bar Q$. Khi đó $H = F - \sum_j b_jG_j$ bị chặn trên $Q$ bởi $C_4 \sup_P |F|$. Thành phần thứ nhất của $H$ bằng $0$, và mầm của $H$ thuộc $M$. Vậy mầm này thuộc môđun $N = \{H \in M : H^1 = 0\}$, và $N$ là một môđun con của $\mathcal{O}_n^{p - 1}$. Theo @prop:noeth-fg-module, $N$ có hữu hạn phần tử sinh $H_1, \dots, H_s$. Định lý đối với $p - 1$, áp dụng cho lân cận $Q$, cho ta $P_1 \subseteq Q$ và $H = \sum_i d_iH_i$ trên $P_1$ với $\sup_{P_1} |d_i| \le C_5 \sup_P |F|$. Vậy
$$ F = \sum_j b_jG_j + \sum_i d_iH_i \text{ trên } P_1 . $$
Các mầm $G_1, \dots, G_m, H_1, \dots, H_s$ sinh ra $M$, và theo (a), tính chất đúng với $G_1, \dots, G_m$.
:::

::: theorem thm:wprp-closure (Tính đóng của môđun các mầm) {lean="none: dựa trên thm:wprp-bounds"}
Cho $M \subseteq \mathcal{O}_n^p$ là một môđun con, và cho $V$ là một lân cận mở của $0$. Giả sử $F_1, F_2, \dots \in \mathcal{O}(V)^p$ có các mầm tại $0$ thuộc $M$, và $F_k \to F$ đều địa phương trên $V$. Khi đó mầm của $F$ tại $0$ thuộc $M$.
:::

::: proof
Theo @thm:hsev-weierstrass, $F$ chỉnh hình trên $V$. Cho $P$ là một đa đĩa với $\bar P \subseteq V$. Trên $P$, dãy hội tụ đều. Ta chuyển sang một dãy con thỏa mãn $\sup_P |F_{k + 1} - F_k| \le 2^{-k}$. Môđun $M$ có hữu hạn phần tử sinh $G_1, \dots, G_m$. Lấy $P_1$ và $C$ từ @thm:wprp-bounds. Mầm của $F_{k + 1} - F_k$ thuộc $M$, nên
$$ F_{k + 1} - F_k = \sum_j c_{jk}G_j \text{ trên } P_1 , \qquad \sup_{P_1} |c_{jk}| \le 2^{-k}C . $$
Vậy $c_j = \sum_k c_{jk}$ hội tụ đều trên $P_1$ tới một hàm chỉnh hình, và $F = F_1 + \sum_k (F_{k + 1} - F_k) = F_1 + \sum_j c_jG_j$ trên $P_1$. Do đó mầm của $F$ thuộc $M$.
:::

Giả thiết chỉ xét điểm $0$. Các hàm $F_k$ xác định trên toàn bộ $V$, nhưng giả thiết không đòi hỏi gì tại các điểm khác của $V$. Kết luận chỉ đúng tại $0$.

::: remark
Có một chứng minh thứ hai, bằng đại số. Vành $\mathcal{O}_n$ là một vành địa phương Noether, và theo @cor:acmp-embeds, $M = \bigcap_k (M + \mathfrak{m}_n^k \mathcal{O}_n^p)$. Không gian $\mathcal{O}_n^p/\mathfrak{m}_n^k\mathcal{O}_n^p$ có số chiều hữu hạn, và mỗi không gian con của nó là đóng. Nếu các hệ số Taylor của $F_k$ hội tụ tới các hệ số Taylor của $F$, thì $F \in M + \mathfrak{m}_n^k\mathcal{O}_n^p$ với mỗi $k$, nên $F \in M$. Chứng minh này chỉ cần một giả thiết hội tụ yếu hơn, nhưng không cho ta đa đĩa $P_1$ và số $C$.
:::

Cận này cũng có ích với vô hạn hàm.

::: corollary cor:wprp-families (Hữu hạn phần tử của một họ) {lean="none: dựa trên thm:wprp-bounds"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở, $a \in \Omega$, và cho $\mathcal{F} \subseteq \mathcal{O}(\Omega)^p$ là một tập hàm bất kỳ. Khi đó có hữu hạn hàm $G_1, \dots, G_m \in \mathcal{F}$ và một đa đĩa $P_1 \subseteq \Omega$ có tâm $a$ sao cho mỗi $F \in \mathcal{F}$ bằng $\sum_j c_jG_j$ trên $P_1$ với $c_j \in \mathcal{O}(P_1)$. Nếu $P$ là một đa đĩa có tâm $a$ và $\bar P \subseteq \Omega$, thì ta có thể chọn $P_1 \subseteq P$ và một số $C$ sao cho $\sup_{P_1} |c_j| \le C \sup_P |F|$ với mọi $F \in \mathcal{F}$.
:::

::: proof
Ta tịnh tiến $a$ về $0$. Gọi $M$ là môđun con của $\mathcal{O}_n^p$ sinh bởi các mầm của mọi $F \in \mathcal{F}$. Môđun này hữu hạn sinh, và mỗi phần tử sinh là một tổ hợp của hữu hạn mầm của các hàm thuộc $\mathcal{F}$. Vậy hữu hạn phần tử $G_1, \dots, G_m$ của $\mathcal{F}$ sinh ra $M$. Mỗi $F \in \mathcal{F}$ bị chặn trên $P$, vì $\bar P$ compact. Bây giờ @thm:wprp-bounds cho ta $P_1$ và $C$.
:::

Vậy ở gần $a$, các không điểm chung của mọi phần tử của $\mathcal{F}$ là các không điểm chung của $G_1, \dots, G_m$. Vô hạn phương trình không cho nhiều hơn hữu hạn phương trình.

::: check chk:wprp-closure
1. Trong @ex:wprp-ideal, vì sao mầm của $z$ không thuộc $I$? Bội nào của mầm này thuộc $I$?
2. Cho $F_k = w^2 - z + \frac{1}{k}$. Các mầm của $F_k$ tại $0$ khả nghịch. Giới hạn này có chứng tỏ rằng một giới hạn của các phần tử khả nghịch là khả nghịch không?
:::
