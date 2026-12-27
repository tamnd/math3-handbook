---
title: "Các định lý A và B cho hộp"
source: content/N15-several-complex-variables/10-stein-manifolds/06-stei-box.md
source_hash: "bbb04ad9"
translator: agent
reviewed_by: ""
---

Ta chứng minh cả hai định lý của Cartan trước hết ở gần một hộp đóng $K$ trong $\mathbb{C}^m$. Phép quy nạp chạy theo số chiều của $K$ khi xem $K$ là một hộp thực. Làm được như vậy vì $K$ có thể có các cạnh có độ dài $0$. Một hộp có số chiều $0$ là một điểm, và ở gần một điểm, một bó mạch lạc có hữu hạn phần tử sinh theo định nghĩa.

## Đối đồng điều ở gần một tập compact

Cho $K$ là một tập compact trong một không gian Hausdorff và $\mathcal{F}$ là một bó các nhóm abel trên một lân cận của $K$. Các tập mở $U \supseteq K$ mà trên đó $\mathcal{F}$ được xác định tạo thành một hệ có hướng, và ta đặt
$$ H^q(K, \mathcal{F}) = \operatorname{colim}_{U \supseteq K} H^q(U, \mathcal{F}) . $$ {#eq:stei-colimit}
Vậy một phần tử của $H^0(K, \mathcal{F})$ là một lát cắt trên một lân cận nào đó của $K$, và hai lát cắt bằng nhau nếu chúng trùng nhau trên một lân cận nhỏ hơn. Một lớp trong $H^q(K, \mathcal{F})$ bằng $0$ nếu nó bằng $0$ trên một lân cận nào đó của $K$. Một dãy khớp ngắn các bó ở gần $K$ cho ta một dãy khớp dài các nhóm này, vì đối giới hạn lọc giữ tính khớp (@prop:lexh-filtered). Trong chương này $H^q(K, \mathcal{F})$ luôn chỉ đối giới hạn này, và ta không cần đối đồng điều của chính không gian $K$.

::: lemma lem:stei-near (Mayer-Vietoris ở gần các tập compact) {lean="none: dựa trên đối đồng điều của bó trên một không gian tôpô, thư viện không có ở dạng này"}
Cho $K'$ và $K''$ là các tập compact trong một không gian Hausdorff và $\mathcal{F}$ là một bó các nhóm abel ở gần $K' \cup K''$. Có một dãy khớp dài
$$ \cdots \to H^{q - 1}(K' \cap K'', \mathcal{F}) \to H^q(K' \cup K'', \mathcal{F}) \to H^q(K', \mathcal{F}) \oplus H^q(K'', \mathcal{F}) \to H^q(K' \cap K'', \mathcal{F}) \to \cdots . $$ {#eq:stei-near}
Ánh xạ thứ hai được cho bởi hai phép thu hẹp, và ánh xạ thứ ba được cho bởi hiệu của chúng.
:::

::: proof
Mọi tập mở trong chứng minh này là tập con của tập mở mà trên đó $\mathcal{F}$ được cho. Cho $U' \supseteq K'$ và $U'' \supseteq K''$ là các tập mở. Theo @thm:drvf-mayer-vietoris, có một dãy như vậy đối với $U' \cup U''$, $U'$, $U''$ và $U' \cap U''$. Lấy đối giới hạn theo mọi cặp $(U', U'')$. Dãy nhận được là khớp theo @prop:lexh-filtered. Các tập $U' \cup U''$ là tất cả các lân cận mở của $K' \cup K''$, vì trường hợp $U' = U''$ được cho phép. Còn phải thấy rằng mỗi tập mở $W \supseteq K' \cap K''$ chứa $U' \cap U''$ với một cặp nào đó. Các tập $K' \setminus W$ và $K'' \setminus W$ compact và rời nhau. Vậy chúng có các lân cận mở rời nhau $V'$ và $V''$. Đặt $U' = W \cup V'$ và $U'' = W \cup V''$. Khi đó $U' \cap U'' = W$.
:::

## Số chiều là cận trên của bậc

*Số chiều* của một hộp đóng là số các cạnh có độ dài dương của hộp. Số này nhiều nhất là $2m$ trong $\mathbb{C}^m$.

::: lemma lem:stei-slices (Các mặt cắt của một hộp) {lean="none: dựa trên lem:stei-near"}
Cho $K$ là một hộp đóng có số chiều $d$.

1. Cho $\mathcal{F}$ là một bó các nhóm abel ở gần $K$. Khi đó $H^q(K, \mathcal{F}) = 0$ với $q > d$.
2. Cho $M$ là một nhóm abel. Khi đó $H^q(K, M) = 0$ với mọi $q \ge 1$, đối với bó hằng có các thớ $M$.
:::

::: proof
Ta dùng quy nạp theo $d$. Nếu $d = 0$, thì $K$ là một điểm, và mỗi lớp có bậc dương bằng $0$ ở gần điểm này theo @prop:drvf-locally-zero. Cho $d \ge 1$, và cho $x$ là một tọa độ thực có khoảng $[a, b]$ với $a < b$ trên $K$. Cho $\alpha \in H^q(K, \mathcal{F})$, với $q > d$ trong phần 1 và $q \ge 1$ trong phần 2.

Với $t \in [a, b]$, đặt $K_t = \{x = t\} \cap K$, một hộp có số chiều $d - 1$. Theo giả thiết quy nạp, $\alpha$ bằng $0$ ở gần $K_t$. Trong phần 1, điều này đúng vì $q > d - 1$. Một lân cận của tập compact $K_t$ chứa mọi điểm của $K$ với $|x - t| < \delta_t$, với một $\delta_t > 0$ nào đó. Hữu hạn khoảng mở trong số này phủ $[a, b]$. Vậy có $a = t_0 < t_1 < \dots < t_k = b$ sao cho $\alpha$ bằng $0$ ở gần mỗi lát $S_j = \{t_{j - 1} \le x \le t_j\} \cap K$, như trong @fig:stei-slices.

Đặt $L_j = S_1 \cup \dots \cup S_j$. Ta chỉ ra bằng quy nạp theo $j$ rằng $\alpha$ bằng $0$ ở gần $L_j$. Với $j = 1$ ta đã biết điều này. Cho $j \ge 2$. Ta có $L_j = L_{j - 1} \cup S_j$ và $L_{j - 1} \cap S_j = K_t$ với $t = t_{j - 1}$. Theo @lem:stei-near, dãy
$$ H^{q - 1}(L_{j - 1}, \mathcal{F}) \oplus H^{q - 1}(S_j, \mathcal{F}) \to H^{q - 1}(K_t, \mathcal{F}) \to H^q(L_j, \mathcal{F}) \to H^q(L_{j - 1}, \mathcal{F}) \oplus H^q(S_j, \mathcal{F}) $$
là khớp. Lớp của $\alpha$ trong $H^q(L_j, \mathcal{F})$ được đưa đến $0$ ở bên phải. Vậy chỉ cần chỉ ra rằng ánh xạ đầu tiên là toàn ánh. Trong phần 1, đích của ánh xạ này bằng $0$, vì $q - 1 > d - 1$. Trong phần 2, đích bằng $0$ với $q \ge 2$. Với $q = 1$, đích là $H^0(K_t, M)$. Vì $K_t$ liên thông, một hàm hằng địa phương ở gần $K_t$ là hằng ở gần $K_t$, và một hằng số mở rộng được lên $S_j$. Vậy ánh xạ đầu tiên là toàn ánh. Với $j = k$, ta được $\alpha = 0$.
:::

::: figure fig:stei-slices {fig=n15-stei-slices width=1.0 panels=2}
Phép quy nạp theo số chiều. Bên trái: ở gần mỗi mặt cắt $K_t$, ta đã biết khẳng định, và khẳng định đúng trên một lát quanh mặt cắt đó. Bên phải: hữu hạn lát phủ hộp, và hai lát kề nhau gặp nhau trong một mặt cắt có số chiều nhỏ hơn.
:::

## Hai định lý

Cho $\mathcal{F}$ là một bó mạch lạc trên một lân cận của một hộp đóng $K \subseteq \mathbb{C}^m$. Ta nói rằng các lát cắt $s_1, \dots, s_p$ *sinh ra* $\mathcal{F}$ ở gần $K$ nếu chúng sinh ra thớ $\mathcal{F}_x$ tại mỗi điểm $x$ của một lân cận của $K$. Theo @lem:ochr-near, chỉ cần biết điều này với $x \in K$.

::: theorem thm:stei-box (Các định lý A và B cho hộp) {lean="none: thư viện không có bó giải tích mạch lạc"}
Cho $\mathcal{F}$ là một bó mạch lạc ở gần một hộp đóng $K \subseteq \mathbb{C}^m$.

1. Có hữu hạn lát cắt ở gần $K$ sinh ra $\mathcal{F}$ ở gần $K$.
2. Ta có $H^q(K, \mathcal{F}) = 0$ với mọi $q \ge 1$.
3. Giả sử $s_1, \dots, s_p$ sinh ra $\mathcal{F}$ ở gần $K$. Khi đó mỗi lát cắt $s$ của $\mathcal{F}$ ở gần $K$ có dạng $s = \sum_i c_is_i$ ở gần $K$, với các hàm $c_i$ chỉnh hình ở gần $K$.
:::

::: proof
Kế hoạch có bốn bước.

1. Với mọi hộp đóng có số chiều nhiều nhất là $d$, gọi $A_d$ là phần 1 và $B_d$ là phần 2.
2. Khẳng định $A_0$ đúng theo định nghĩa của bó mạch lạc, và $B_0$ là @lem:stei-slices.
3. Từ $A_{d - 1}$ và $B_{d - 1}$ ta được $A_d$: ta tìm các phần tử sinh trên các lát mỏng và dán chúng bằng bổ đề Cartan.
4. Từ $A_d$ ta được $B_d$: một giải thức bằng $\mathcal{O}^p$ chuyển câu hỏi từ bậc $q$ sang bậc $q + 1$.

*Phần 3 từ phần 2.* Giả sử $B_d$ đúng và $K$ có số chiều $d$. Các $s_i$ xác định một toàn cấu $\mathcal{O}^p \to \mathcal{F}$ ở gần $K$. Hạt nhân $\mathcal{R}$ của toàn cấu này mạch lạc theo @cor:ochr-calculus. Dãy $0 \to \mathcal{R} \to \mathcal{O}^p \to \mathcal{F} \to 0$ cho ta dãy khớp
$$ H^0(K, \mathcal{O}^p) \to H^0(K, \mathcal{F}) \to H^1(K, \mathcal{R}) = 0 . $$ {#eq:stei-lift}
Vậy mỗi lát cắt ở gần $K$ đến từ một bộ $(c_1, \dots, c_p)$.

*Bước 3 của kế hoạch.* Giả sử $d \ge 1$ và $K$ có số chiều $d$. Ta cắt $K$ theo một tọa độ $x$ như trong chứng minh của @lem:stei-slices. Theo $A_{d - 1}$, có các phần tử sinh ở gần mỗi mặt cắt $K_t$, nên chúng sinh ra bó ở gần một lát quanh $K_t$. Do đó ta có các lát $S_1, \dots, S_k$ với các phần tử sinh ở gần mỗi lát. Đặt $L_j = S_1 \cup \dots \cup S_j$. Ta chỉ ra bằng quy nạp theo $j$ rằng có hữu hạn lát cắt sinh ra bó ở gần $L_j$. Với $j = k$, đây là $A_d$.

Cho $s' = (s'_1, \dots, s'_p)$ là các phần tử sinh ở gần $K' = L_{j - 1}$ và $s'' = (s''_1, \dots, s''_r)$ là các phần tử sinh ở gần $K'' = S_j$. Hộp $K' \cap K''$ là một mặt cắt có số chiều $d - 1$. Theo $B_{d - 1}$ và phần 3, có các ma trận $A$ và $B$, chỉnh hình ở gần $K' \cap K''$, với
$$ s'' = s'A , \qquad s' = s''B . $$
Các ma trận này không nhất thiết vuông hay khả nghịch. Vậy ta dùng $p + r$ lát cắt ở cả hai bên. Ma trận
$$ T = \begin{pmatrix} I & A \\ 0 & I \end{pmatrix}\begin{pmatrix} I & 0 \\ -B & I \end{pmatrix} = \begin{pmatrix} I - AB & A \\ -B & I \end{pmatrix} $$ {#eq:stei-trick}
khả nghịch, và $(s', 0)T = (s' - s'AB, s'A) = (0, s'')$, vì $s'AB = s''B = s'$. Theo @lem:stei-cartan, ta có $T = c'c''$ với $c'$ khả nghịch ở gần $K'$ và $c''$ khả nghịch ở gần $K''$. Do đó
$$ (s', 0)c' = (0, s'')(c'')^{-1} \qquad \text{ở gần } K' \cap K'' . $$
Vế trái là một bộ gồm $p + r$ lát cắt ở gần $K'$, và vế phải là một bộ như vậy ở gần $K''$. Theo @lem:stei-near với $q = 0$, chúng là các thu hẹp của $p + r$ lát cắt ở gần $K' \cup K'' = L_j$. Các lát cắt này sinh ra $\mathcal{F}$ ở gần $K'$, vì $s'$ sinh ra $\mathcal{F}$ ở đó và $c'$ khả nghịch. Tương tự, chúng sinh ra $\mathcal{F}$ ở gần $K''$.

*Bước 4 của kế hoạch.* Giả sử $K$ có số chiều $d$. Với $q > d$, ta có $H^q(K, \mathcal{G}) = 0$ với mỗi bó mạch lạc $\mathcal{G}$ ở gần $K$, theo @lem:stei-slices. Bây giờ cho $q \ge 1$, và giả sử $H^{q + 1}(K, \mathcal{G}) = 0$ với mỗi bó mạch lạc $\mathcal{G}$ ở gần $K$. Theo $A_d$, có một dãy khớp $0 \to \mathcal{R} \to \mathcal{O}^p \to \mathcal{F} \to 0$ các bó mạch lạc ở gần $K$, nên
$$ H^q(K, \mathcal{O})^p \to H^q(K, \mathcal{F}) \to H^{q + 1}(K, \mathcal{R}) = 0 $$
là khớp. Các hộp mở $N_r(K)$ lồi, nên chúng giả lồi, và $H^q(N_r(K), \mathcal{O}) = 0$ theo @cor:stei-vanishing. Mỗi lân cận của $K$ chứa một hộp như vậy. Vậy $H^q(K, \mathcal{O}) = 0$ và $H^q(K, \mathcal{F}) = 0$. Bằng quy nạp giảm theo $q$, điều này đúng với mọi $q \ge 1$, và đó là $B_d$.
:::

Hai định lý cần đến nhau. Các phần tử sinh trên hai lát được so sánh bằng Định lý B trên một mặt cắt, và Định lý B trên cả hộp cần các phần tử sinh trên hộp đó.

::: check chk:stei-box
1. Vì sao phép quy nạp dùng các hộp có cạnh độ dài $0$, mặc dù ta muốn có định lý cho các hộp có điểm trong?
2. Cho $\mathcal{F}$ là bó trên $\mathbb{C}$ có thớ $\mathbb{C}$ tại $0$ và thớ $0$ ở mọi điểm khác, xem như thương $\mathcal{O}/z\mathcal{O}$. Đặt $s' = s'' = 1$. Tìm $A$, $B$ và $T$.
3. Trong bước nào của chứng minh, ta cần giả thiết rằng bó mạch lạc, chứ không chỉ có hữu hạn phần tử sinh ở gần mỗi điểm?
:::
