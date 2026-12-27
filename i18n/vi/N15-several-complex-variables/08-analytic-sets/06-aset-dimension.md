---
title: "Số chiều"
source: content/N15-several-complex-variables/08-analytic-sets/06-aset-dimension.md
source_hash: "2343a1a5"
translator: agent
reviewed_by: ""
---

Tại một điểm chính quy, vành $\mathcal{O}_{n, x}/\mathcal{I}(A_x)$ có chiều bằng số chiều của đa tạp con, theo @eq:aset-regular-ideal. Ta lấy điều này làm định nghĩa tại mọi điểm.

::: definition def:aset-dimension (Số chiều) {lean="none: phần đại số, tức là chiều Krull của một vành, có trong thư viện"}
Cho $A$ là một tập giải tích và $x \in A$. Khi đó **số chiều của tập giải tích** $A$ tại $x$ là [[krull-dimension|chiều Krull]] của một vành:
$$ \dim_x A = \dim \mathcal{O}_{n, x}/\mathcal{I}(A_x) . $$ {#eq:aset-dimension}
Ta đặt $\dim A = \sup_{x \in A} \dim_x A$. Nếu $\dim_x A = d$ với mọi $x \in A$, thì $A$ có *số chiều thuần* $d$. Tập rỗng có số chiều $-\infty$.
:::

::: theorem thm:aset-dimension (Bốn cách đếm) {lean="none: dựa trên thm:aset-parametrization"}
Cho $A$ là một tập giải tích và $x \in A$. Cho $A^1, \dots, A^s$ là các thành phần bất khả quy của $A_x$, và gọi $d_i$ là số $d$ của @thm:aset-parametrization ứng với $A^i$. Các điểm chính quy của $A$ trù mật trong $A$, và các số sau bằng nhau:

1. số $\dim_x A$;
2. số lớn nhất trong các số $d_1, \dots, d_s$, tức là trong các số tọa độ tự do của các tham số hóa địa phương;
3. số $d$ lớn nhất sao cho mỗi lân cận của $x$ đều chứa các điểm chính quy của $A$ có số chiều $d$;
4. số $r$ nhỏ nhất sao cho có $f_1, \dots, f_r \in \mathcal{O}_{n, x}$ với $f_i(x) = 0$ mà không điểm chung duy nhất của chúng trên $A$ ở gần $x$ là $x$.
:::

::: proof
Đặt $\mathfrak{p}_i = \mathcal{I}(A^i)$. Với $i \ne j$, ta có $A^i \not\subseteq A^j$, nên có $g_{ij} \in \mathfrak{p}_j$ với $g_{ij} \notin \mathfrak{p}_i$. Đặt $G_i = \prod_{j \ne i} g_{ij}$. Vì $\mathfrak{p}_i$ là nguyên tố, $G_i \notin \mathfrak{p}_i$. Ở nơi $G_i \ne 0$, không có thành phần nào khác đi qua.

*Số 1 và 2.* Một iđêan nguyên tố chứa $\mathcal{I}(A_x) = \bigcap_i \mathfrak{p}_i$ thì chứa một trong các $\mathfrak{p}_i$. Vậy mỗi xích iđêan nguyên tố chứa $\mathcal{I}(A_x)$ là một xích chứa một $\mathfrak{p}_i$ nào đó. Do đó $\dim_x A = \max_i \dim \mathcal{O}_{n, x}/\mathfrak{p}_i = \max_i d_i$.

*Các điểm chính quy.* Ta chọn các đại diện của các $A^i$ trong một lân cận $U_0$ của $x$ mà trong đó $A = A^1 \cup \dots \cup A^s$, đồng thời các $g_{ij}$ chỉnh hình và bằng $0$ trên $A^j$. Với mỗi $i$, cho $P_i$ là một đa đĩa với $\bar P_i \subseteq U_0$ như trong @thm:aset-parametrization, trong các tọa độ ứng với $i$. Theo @cor:aset-generic áp dụng cho $G_i$, có một tập $S_i \subseteq A^i \cap P_i$, trù mật trong $A^i \cap P_i$, mở trong $A^i$, và là một đa tạp con liên thông có số chiều $d_i$, mà trên đó $G_i \ne 0$. Ở gần một điểm của $S_i$, tập $A$ là $A^i$. Vậy
$$ S_i \subseteq \operatorname{Reg} A \text{ với số chiều } d_i , \qquad S_1 \cup \dots \cup S_s \text{ trù mật trong } A \text{ ở gần } x . $$ {#eq:aset-good-parts}
Nói riêng, các điểm chính quy trù mật trong $A$.

*Số 2 và 3.* Mỗi lân cận của $x$ đều chứa các điểm của $S_i$, và đó là các điểm chính quy có số chiều $d_i$. Ngược lại, cho $y$ là một điểm chính quy của $A$ trong $\bigcap P_i$, có số chiều $e$. Ở gần $y$, mọi điểm của $A$ đều chính quy với số chiều $e$, và một số điểm trong đó thuộc một $S_i$ nào đó. Vậy $e = d_i$. Do đó ở gần $x$, các số chiều tại các điểm chính quy đúng là các số $d_1, \dots, d_s$.

*Số 1 và 4.* Đặt $R = \mathcal{O}_{n, x}/\mathcal{I}(A_x)$, và gọi $\mathfrak{m}$ là iđêan tối đại của vành này. Cho $f_1, \dots, f_r$ bằng $0$ tại $x$. Theo @thm:aset-nullstellensatz, không điểm chung duy nhất của chúng trên $A$ ở gần $x$ là $x$ khi và chỉ khi căn của $\mathcal{I}(A_x) + (f_1, \dots, f_r)$ là $\mathfrak{m}_{n, x}$. Điều này có nghĩa là các lớp của các $f_i$ sinh ra một iđêan của $R$ có căn là $\mathfrak{m}$. Theo @thm:hsam-dimension, số phần tử sinh nhỏ nhất của một iđêan như vậy là $\dim R$.
:::

::: example ex:aset-cone (Nón, đếm theo bốn cách)
Cho $A \subseteq \mathbb{C}^3$ là nón $xy = z^2$, và xét điểm $0$. Ta đếm số chiều của nón theo bốn cách (@fig:aset-dimension).

1. Đa thức $z^2 - xy$ bất khả quy, vì $xy$ không phải là một bình phương. Vậy $\mathcal{I}(A_0) = (z^2 - xy)$ theo @thm:aset-hypersurface. Theo @prop:hsam-hypersurface, vành này có chiều $3 - 1 = 2$.
2. Phép chiếu lên mặt phẳng $(x, y)$ có hai tờ, $z = \pm\sqrt{xy}$. Biệt thức là $4xy$. Có hai tọa độ tự do.
3. Đạo hàm $(-y, -x, 2z)$ khác $0$ trừ tại $0$. Vậy mọi điểm khác đều chính quy, với số chiều 2.
4. Các hàm $x$ và $y$ chỉ có không điểm chung trên $A$ là $0$. Theo định lý, một hàm là không đủ. Chẳng hạn, $x = 0$ cho $z = 0$, và đây là toàn bộ trục $y$.
:::

::: figure fig:aset-dimension {fig=n15-aset-dimension width=1.0 panels=4}
Bốn con số của @ex:aset-cone cho nón $xy = z^2$ tại $0$. Hình (a) là một xích iđêan nguyên tố trong vành, và (b) cho thấy hai tờ trên mặt phẳng. Hình (c) có một điểm chính quy cùng với mặt phẳng tiếp xúc tại đó, và (d) có hai phương trình chỉ để lại $0$.
:::

Số chiều có thể phụ thuộc vào điểm, nhưng không phải theo cách tùy ý.

::: corollary cor:aset-dimension (Số chiều thay đổi thế nào) {lean="none: dựa trên thm:aset-dimension"}
1. Với $y \in A$ gần $x$, ta có $\dim_y A \le \dim_x A$.
2. Giả sử $A_x$ bất khả quy, có số chiều $d$. Trong một lân cận của $x$, tập $A$ có số chiều thuần $d$. Tổng quát hơn, ở gần $x$, mỗi thành phần $A^i$ có số chiều thuần $d_i$.
3. Cho $B_x \subseteq A_x$ là các mầm của tập giải tích với $B_x \ne A_x$, và giả sử $A_x$ bất khả quy. Khi đó $\dim_x B < \dim_x A$.
4. Một mầm $A_x$ có $\dim_x A = n$ khi và chỉ khi $A$ là một lân cận của $x$. Mọi thành phần của $A_x$ có số chiều $n - 1$ khi và chỉ khi $\mathcal{I}(A_x) = (f)$ với một $f \ne 0$ nào đó thỏa mãn $f(x) = 0$.
:::

::: proof
1. Ở gần $x$, các số chiều tại các điểm chính quy nằm trong số các số $d_1, \dots, d_s$. Vậy khẳng định suy ra từ phần 3 của @thm:aset-dimension tại $y$.
2. Trong đa đĩa $P$ của @thm:aset-parametrization, mỗi lân cận của một điểm $y \in A \cap P$ đều chứa các điểm của $A_\delta$. Vậy các điểm chính quy ở gần $y$ có số chiều $d$, và $\dim_y A = d$.
3. Iđêan $\mathfrak{p} = \mathcal{I}(A_x)$ là nguyên tố, và nhỏ hơn $\mathcal{I}(B_x)$. Ta đặt $\mathfrak{p}$ vào đầu một xích iđêan nguyên tố chứa $\mathcal{I}(B_x)$. Vậy $\dim_x A \ge 1 + \dim_x B$.
4. Nếu $\dim_x A = n$, thì một $\mathfrak{p}_i$ nào đó bằng $0$ theo @lem:aset-coordinates. Bây giờ giả sử mọi $d_i = n - 1$. Khi đó $\mathfrak{p}_i \ne 0$, và iđêan này chứa một mầm bất khả quy $p_i$. Các iđêan $(p_i) \subseteq \mathfrak{p}_i$ đều nguyên tố và có các vành thương với chiều $n - 1$ (@prop:hsam-hypersurface cho $(p_i)$), nên chúng bằng nhau. Do đó $\mathcal{I}(A_x) = \bigcap_i (p_i) = (p_1 \cdots p_s)$.

   Ngược lại, giả sử $\mathcal{I}(A_x) = (f)$ với $f \ne 0$ và $f(x) = 0$. Vành $\mathcal{O}_{n, x}$ là một miền phân tích duy nhất (@thm:wprp-noetherian), và iđêan của một mầm bằng căn của chính nó. Vậy $f$ là một phần tử khả nghịch nhân với một tích $p_1 \cdots p_s$ các mầm bất khả quy, trong đó không mầm nào là một phần tử khả nghịch nhân với một mầm khác. Do đó $(f) = \bigcap_i (p_i)$, các iđêan $(p_i)$ là nguyên tố, và không iđêan nào chứa một iđêan khác. Theo @cor:aset-primes và @lem:aset-dictionary, các $\mathcal{V}(p_i)$ là các thành phần của $A_x$, và các iđêan của chúng là các $(p_i)$. Theo @prop:hsam-hypersurface, chúng có số chiều $n - 1$.
:::

::: example ex:aset-plane-line (Một mặt phẳng và một đường thẳng)
Cho $A \subseteq \mathbb{C}^3$ được cho bởi $zw = 0$ và $zv = 0$, với các tọa độ $(z, w, v)$. Tập này là hợp của mặt phẳng $z = 0$ và đường thẳng $w = v = 0$. Tại các điểm của mặt phẳng, số chiều là 2, kể cả tại $0$. Tại các điểm của đường thẳng với $z \ne 0$, số chiều là 1. Vậy $\dim_x A$ không phải là hằng, mặc dù $A$ liên thông. Tại $0$, số chiều nhảy lên, và phần 1 cho phép điều này.
:::

## Cắt bằng các phương trình

::: corollary cor:aset-cut (Mỗi phương trình làm giảm nhiều nhất một chiều) {lean="none: dựa trên thm:aset-dimension"}
Cho $A$ và $B$ là các tập giải tích trong $\Omega$ và $x \in A$.

1. Giả sử $A_x$ bất khả quy với số chiều $d$, và cho $f \in \mathcal{O}_{n, x}$ với $f(x) = 0$ và $f \notin \mathcal{I}(A_x)$. Khi đó mỗi thành phần bất khả quy của $A_x \cap \mathcal{V}(f)$ có số chiều $d - 1$.
2. Cho $f_1, \dots, f_r \in \mathcal{O}_{n, x}$ với $f_i(x) = 0$. Khi đó $\dim_x(A \cap \{f_1 = \dots = f_r = 0\}) \ge \dim_x A - r$.
3. Nếu $x \in A \cap B$, thì $\dim_x(A \cap B) \ge \dim_x A + \dim_x B - n$.
:::

::: proof
1. Đặt $R = \mathcal{O}_{n, x}/\mathcal{I}(A_x)$. Vành này không có ước của không, và lớp của $f$ khác $0$. Vậy $\dim R/(f) = d - 1$ theo @prop:hsam-hypersurface. Theo @thm:aset-nullstellensatz, iđêan của $C_x = A_x \cap \mathcal{V}(f)$ là căn của $\mathcal{I}(A_x) + (f)$, và hai iđêan này được chứa trong cùng các iđêan nguyên tố. Vậy $\dim_x C = d - 1$, và mỗi thành phần có số chiều không vượt quá số này. Cho $C^1$ là một thành phần của $C_x$, có số chiều $e$. Theo @eq:aset-good-parts, ở gần $x$ có các điểm chính quy $y$ của $C$, có số chiều $e$, mà tại đó $C = C^1$. Ta chọn $y$ gần đến mức $A$ có số chiều thuần $d$ ở gần $y$. Cho $A'$ là một thành phần bất khả quy của mầm $A_y$. Thành phần này có số chiều $d$ theo @cor:aset-dimension. Nếu $f$ bằng $0$ trên $A'$, thì $A' \subseteq C_y$ và $d \le e$, nhưng $e \le d - 1$. Vậy $f \notin \mathcal{I}(A')$. Như trên, $A' \cap \mathcal{V}(f)$ có số chiều $d - 1$, và là một phần của $C_y$. Do đó $d - 1 \le e$.
2. Với $r = 1$, lấy $R$ như trong chứng minh của phần 1, cho một mầm $A_x$ bất kỳ. Theo @prop:hsam-hypersurface, $\dim R/(f_1) \ge \dim R - 1$. Với $r > 1$, ta lặp lại điều này.
3. Tập $A \times B \subseteq \Omega \times \Omega$ là giải tích. Ở gần $(x, x)$, tập này chứa các điểm $(y, y')$, trong đó $y$ và $y'$ là các điểm chính quy của $A$ và của $B$ có số chiều lớn nhất. Tại các điểm đó, $A \times B$ là một đa tạp con có số chiều $\dim_x A + \dim_x B$. Vậy $\dim_{(x, x)}(A \times B) \ge \dim_x A + \dim_x B$. Ta cắt bằng $n$ phương trình $z_j - w_j = 0$ của đường chéo và dùng phần 2. Ánh xạ tuyến tính $z \mapsto (z, z)$ biến $A \cap B$ thành $(A \times B) \cap \{z = w\}$, nên các số chiều bằng nhau.
:::

Phần 3 không còn đúng nếu ta thay $\mathbb{C}^n$ bằng một tập kỳ dị. Trong $\mathbb{C}^4$, cho $Q$ là nón $xy = zw$, có số chiều 3. Nón này chứa các mặt phẳng $x = z = 0$ và $y = w = 0$. Hai mặt phẳng chỉ gặp nhau tại $0$, nhưng $2 + 2 - 3 = 1$. Hai mặt phẳng trong $\mathbb{C}^3$ qua $0$ luôn có một đường thẳng chung. Chứng minh đã dùng việc $n$ phương trình mô tả được đường chéo của $\mathbb{C}^n$. Đường chéo của $Q$ cần nhiều phương trình hơn.

Phần 2 cho một phép thử về số phương trình. Một đường cong trong $\mathbb{C}^n$ qua $x$ cần ít nhất $n - 1$ phương trình ở gần $x$. Một tập có số chiều $n - 2$ không bao giờ là tập không điểm của một hàm.

::: check chk:aset-dimension
1. Cho $A = \{(z, w, v) : zw = 0\}$ và $B = \{(z, w, v) : z = w\}$. Tìm $A \cap B$ và mọi số chiều tại $0$. So sánh với phần 3 của @cor:aset-cut.
2. Tập không điểm của hai hàm ở gần $0$ trong $\mathbb{C}^4$ có thể là một đường cong không? Tập không điểm của ba hàm có thể là một mặt phẳng không?
:::
