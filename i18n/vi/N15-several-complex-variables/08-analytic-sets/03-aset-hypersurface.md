---
title: "Siêu mặt và ánh xạ đơn ánh"
source: content/N15-several-complex-variables/08-analytic-sets/03-aset-hypersurface.md
source_hash: "b5c9a81a"
translator: agent
reviewed_by: ""
---

Ta bắt đầu với các không điểm của một hàm. Trong trường hợp này, định lý không điểm có một chứng minh ngắn, bằng phép chia. Như một áp dụng, ta trả lời câu hỏi thứ nhất của @sec:aset-opening.

Sự phân tích các mầm thành nhân tử là duy nhất (@thm:wprp-noetherian). Vậy mỗi mầm $f \in \mathcal{O}_n$ với $f \ne 0$ và $f(0) = 0$ có dạng

$$ f = u f_1^{k_1} \cdots f_s^{k_s} , $$ {#eq:aset-factorization}

với một phần tử khả nghịch $u$, các số mũ $k_i \ge 1$ và các mầm bất khả quy $f_i$, trong đó không mầm nào là một phần tử khả nghịch nhân với một mầm khác. Ta nói rằng $f$ không có nhân tử bội nếu mọi $k_i$ đều bằng $1$.

::: theorem thm:aset-hypersurface (Các không điểm của một hàm) {lean="none: dựa trên thm:wprp-division"}
Cho $f \in \mathcal{O}_n$ như trong @eq:aset-factorization, và đặt $g = f_1 \cdots f_s$.

1. Ta có $\mathcal{I}(\mathcal{V}(f)) = (g)$. Các thành phần bất khả quy của $\mathcal{V}(f)$ là $\mathcal{V}(f_1), \dots, \mathcal{V}(f_s)$.
2. Giả sử $f$ không có nhân tử bội. Khi đó $0$ có một lân cận mở $U$ với tính chất sau. Một điểm $a$ của $A = \{z \in U : f(z) = 0\}$ là chính quy khi và chỉ khi $f'(a) \ne 0$, và ở gần một điểm chính quy, $A$ có số chiều $n - 1$. Các điểm chính quy trù mật trong $A$.
:::

Kế hoạch của chứng minh: một mầm $h$ bằng $0$ trên $\mathcal{V}(f)$ được chia cho đa thức Weierstrass của $g$. Phần dư có quá nhiều không điểm, nên nó bằng $0$. Với phần 2, ta áp dụng phần 1 tại mọi điểm ở gần $0$.

::: proof
1. Theo @lem:wprp-regular và @thm:wprp-preparation, ta chọn các tọa độ tuyến tính sao cho $g$ là một phần tử khả nghịch nhân với một đa thức Weierstrass $W$ theo $z_n$ có bậc $k \ge 1$. Đa thức này không có nhân tử bội. Theo @prop:wprp-discriminant, biệt thức $\Delta(z')$ của nó không đồng nhất bằng $0$. Cho $h \in \mathcal{O}_n$ bằng $0$ trên $\mathcal{V}(f) = \mathcal{V}(W)$. Theo @lem:wprp-good, có một đa đĩa $P = P' \times D$ tốt đối với $W$ và nhỏ đến mức $h$ chỉnh hình ở gần $\bar P$ và bằng $0$ tại mọi không điểm của $W$ trong $P$. Ta chia theo @thm:wprp-division: $h = qW + r$ trên $P$, với một đa thức $r(z', \cdot)$ có bậc nhỏ hơn $k$. Nếu $\Delta(z') \ne 0$, thì $W(z', \cdot)$ có $k$ không điểm khác nhau trong $D$, và $r(z', \cdot)$ bằng $0$ tại mỗi không điểm đó. Vậy $r(z', \cdot) = 0$. Các điểm với $\Delta(z') \ne 0$ trù mật trong $P'$ theo @thm:hsev-identity. Do đó $r = 0$ và $h \in (W) = (g)$. Bao hàm còn lại đúng vì $f$ và $g$ có cùng các không điểm.

   Với một $f_i$ bất khả quy, điều này nói rằng $\mathcal{I}(\mathcal{V}(f_i)) = (f_i)$. Trong một miền phân tích duy nhất, iđêan này là nguyên tố, nên $\mathcal{V}(f_i)$ bất khả quy theo @prop:aset-components. Mầm $\mathcal{V}(f)$ là hợp của các $\mathcal{V}(f_i)$. Nếu $\mathcal{V}(f_i) \subseteq \mathcal{V}(f_j)$, thì $f_j \in (f_i)$, nên $i = j$.

2. Trong các tọa độ của phần 1, ta có thể thay $f$ bằng $W$, vì một phần tử khả nghịch không làm thay đổi các không điểm, và cũng không làm thay đổi điều kiện $f'(a) \ne 0$ tại một không điểm $a$. *Trước hết ta chỉ ra rằng $W$ và $\partial W/\partial z_n$ không có nhân tử chung nào ngoài các phần tử khả nghịch.* Giả sử $p$ là một nhân tử chung bất khả quy, $W = pq$. Theo @lem:wprp-factors, ta có thể lấy $p$ là một đa thức Weierstrass có bậc $m \ge 1$. Khi đó $p$ chia hết $\frac{\partial p}{\partial z_n}q$, và $p$ không chia hết $q$. Vậy $p$ chia hết $\frac{\partial p}{\partial z_n}$. Đây là một đa thức theo $z_n$ có bậc $m - 1$, nên nó là phần dư của chính nó trong phép chia cho $p$. Hệ số cao nhất của nó là $m \ne 0$, và ta gặp mâu thuẫn.

   Theo @prop:wprp-coprime, có một lân cận $U$ của $0$ sao cho tại mỗi $c \in U$, các mầm của $W$ và $\partial W/\partial z_n$ không có nhân tử chung nào ngoài các phần tử khả nghịch. Vậy $W$ không có nhân tử bội trong $\mathcal{O}_{n, c}$: nếu $p^2$ chia hết $W$, thì $p$ chia hết cả hai mầm. Phần 1 tại điểm $c$ cho
   $$ \mathcal{I}(A_c) = (W_c) \text{ với mỗi } c \in A . $$ {#eq:aset-principal-near}

   Cho $a \in A$ là một điểm chính quy, với số chiều $k'$. Theo @eq:aset-regular-ideal, iđêan $\mathcal{I}(A_a)$ sinh bởi $n - k'$ tọa độ $\zeta_j$. Đây là một iđêan chính và khác $0$, nên $k' < n$. Nếu $k' \le n - 2$, thì hai tọa độ khác nhau sẽ là các bội của $W_a$, nhưng chúng bất khả quy, và không tọa độ nào là một phần tử khả nghịch nhân với tọa độ kia. Vậy $k' = n - 1$, và $W_a = v \zeta_n$ với một phần tử khả nghịch $v$. Do đó $W'(a) = v(a)\zeta_n'(a) \ne 0$. Ngược lại, nếu $W'(a) \ne 0$, thì ở gần $a$, $A$ là một đa tạp con có số chiều $n - 1$ theo @prop:hsev-equations.

   *Các điểm chính quy trù mật.* Giả sử $c \in A$ có một lân cận không chứa điểm chính quy nào của $A$. Khi đó mọi $\partial W/\partial z_j$ đều bằng $0$ trên $A$ ở gần $c$, nên theo @eq:aset-principal-near, chúng là các bội của $W_c$. Mặt khác, gọi $m \ge 1$ là cấp của $W_c$, và gọi $p$ là phần bậc $m$ của mầm này. Một $\partial p/\partial z_j$ nào đó khác $0$, nên $\partial W/\partial z_j$ có cấp $m - 1$. Mỗi bội của $W_c$ có cấp ít nhất là $m$. Ta gặp mâu thuẫn.
:::

Giả thiết trong phần 2 là cần thiết. Tập $z^2 = 0$ trong $\mathbb{C}^2$ chỉ gồm các điểm chính quy, nhưng đạo hàm của $z^2$ bằng $0$ tại mọi điểm đó.

::: example ex:aset-umbrella (Cái ô)
Cho $f = x^2 - y^2z$ và $A = \{f = 0\} \subseteq \mathbb{C}^3$. Theo @ex:wprp-umbrella, với tên khác của các biến, $f$ bất khả quy trong $\mathcal{O}_3$. Vậy mầm $A_0$ bất khả quy, và $\mathcal{I}(A_0) = (f)$. Đạo hàm là $f' = (2x, -2yz, -y^2)$. Đạo hàm này bằng $0$ khi và chỉ khi $x = y = 0$. Vậy các điểm kỳ dị là các điểm của trục $z$.

Tại một điểm $(0, 0, c)$ với $c \ne 0$, có một căn chỉnh hình $s(z)$ của $z$, và
$$ f = (x - s(z)y)(x + s(z)y) . $$ {#eq:aset-umbrella}
Cả hai nhân tử đều có đạo hàm khác $0$. Vậy tại điểm này $A$ có hai thành phần, cả hai đều chính quy, và chúng cắt nhau theo trục $z$. Với $c > 0$ thực, ta thấy hai thành phần này ở bên phải của @fig:aset-three. Với $c < 0$, căn $s(c)$ là thuần ảo, và các điểm thực của hai thành phần chỉ là các điểm của trục. Tập phức trông giống nhau tại mọi điểm có $c \ne 0$.

Tại $0$, tập bất khả quy, mặc dù nó có hai thành phần tại những điểm gần $0$ tùy ý. Khi $z$ đi một vòng quanh $0$, căn $s(z)$ đổi dấu, và hai tờ đổi chỗ cho nhau. @fig:aset-sheets cho thấy tập này với ba giá trị thực của $z$.
:::

::: figure fig:aset-sheets {fig=n15-aset-sheets width=1.0 panels=3}
Các điểm thực của cái ô $x^2 = y^2z$ với $z = 1$, $z = \frac14$ và $z = 0$. Đường thẳng nét liền ứng với $x = sy$, đường thẳng nét đứt ứng với $x = -sy$, trong đó $s = \sqrt z$. Với $z = 0$, hai đường thẳng trùng nhau. Khi $z$ đi một vòng quanh $0$ trong $\mathbb{C}$, số $s$ đổi dấu, và đường nét liền đổi chỗ cho đường nét đứt.
:::

## Ánh xạ đơn ánh

Một hàm đơn ánh của một biến có đạo hàm không có không điểm. Với các hàm thực, điều này sai, như $x^3$ cho thấy. Đường cong có điểm lùi của @sec:aset-opening cho thấy điều này cũng sai với các ánh xạ chỉnh hình vào một không gian có số chiều lớn hơn.

::: theorem thm:aset-injective (Ánh xạ chỉnh hình đơn ánh) {lean="none: dựa trên thm:aset-hypersurface"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở, và cho $F : \Omega \to \mathbb{C}^n$ là một ánh xạ chỉnh hình và đơn ánh. Khi đó $\det F'(z) \ne 0$ với mọi $z \in \Omega$. Ảnh $F(\Omega)$ là một tập mở, và $F : \Omega \to F(\Omega)$ là song chỉnh hình.
:::

Kế hoạch: quy nạp theo $n$ cho thấy ma trận $F'(a)$ bằng $0$ hoặc khả nghịch. Nếu định thức có không điểm, thì $F' = 0$ trên một tập có số chiều $n - 1$, và $F$ sẽ là hằng trên tập đó. @fig:aset-injective cho thấy bước thứ nhất với $n = 2$.

::: figure fig:aset-injective {fig=n15-aset-injective width=1.0 panels=2}
Bước thứ nhất của chứng minh với $n = 2$. Trong các tọa độ mới, $F$ là $(\zeta_1, \zeta_2) \mapsto (\zeta_1, H(\zeta_1, \zeta_2))$. Ánh xạ này biến mỗi đường thẳng đứng vào chính đường đó, và là đơn ánh trên mỗi đường. Hình vẽ ứng với $H = \zeta_2 + \frac12\zeta_1 + \frac12\zeta_1\zeta_2$.
:::

::: proof
Với $n = 1$, đây là @prop:argp-univalent-derivative. Cho $n \ge 2$, và giả sử định lý đúng với ít biến hơn. Ta đặt $J = \det F'$.

*Bước 1: với mỗi $a \in \Omega$, hạng $r$ của $F'(a)$ bằng $0$ hoặc $n$.* Giả sử $0 < r < n$. Ta có thể lấy $a = 0$ và $F(0) = 0$. Ta đổi thứ tự của các biến và của các thành phần của $F$ sao cho ma trận $(\partial F_i/\partial z_j)_{i, j \le r}$ khả nghịch tại $0$. Theo @thm:hsev-inverse, các hàm
$$ \zeta_1 = F_1(z), \ \dots, \ \zeta_r = F_r(z), \quad \zeta_{r + 1} = z_{r + 1}, \ \dots, \ \zeta_n = z_n $$
là các tọa độ ở gần $0$. Trong các tọa độ này, $F$ là $G(\zeta) = (\zeta_1, \dots, \zeta_r, H(\zeta))$, trong đó $H$ có $n - r$ thành phần. Viết $\zeta = (\zeta', \zeta'')$ với $\zeta' = (\zeta_1, \dots, \zeta_r)$, như trong @fig:aset-injective. Với $\zeta' = 0$, ánh xạ $\zeta'' \mapsto H(0, \zeta'')$ là đơn ánh ở gần $0$ trong $\mathbb{C}^{n - r}$, vì $G$ là đơn ánh. Theo giả thiết quy nạp, $\det \frac{\partial H}{\partial \zeta''}(0) \ne 0$. Ma trận $G'(0)$ có các khối $1$ và $\frac{\partial H}{\partial \zeta''}(0)$ trên đường chéo và có $0$ ở phía trên đường chéo. Vậy ma trận này khả nghịch, và hạng của $F'(0)$ là $n$. Điều này mâu thuẫn với $r < n$.

*Bước 2: $J$ không có không điểm.* Giả sử $J(a) = 0$. Nếu $J = 0$ trong một hình cầu quanh $a$, thì hạng nhỏ hơn $n$ trong hình cầu đó. Theo Bước 1, hạng bằng $0$, nên $F$ là hằng trên hình cầu và không phải là đơn ánh. Nếu $J$ không đồng nhất bằng $0$ ở gần $a$, gọi $g$ là tích của các nhân tử bất khả quy khác nhau của mầm của $J$ tại $a$. Theo @thm:aset-hypersurface, tập $\{J = 0\} = \{g = 0\}$ có một điểm chính quy $b$ ở gần $a$, và ở gần $b$ tập này là một đa tạp con $M$ có số chiều $n - 1 \ge 1$. Tại mỗi điểm của $M$, hạng nhỏ hơn $n$, nên theo Bước 1, $F' = 0$ trên $M$. Cho $\gamma$ là một ánh xạ chỉnh hình đơn ánh từ một đĩa vào $M$. Khi đó $(F \circ \gamma)' = F'(\gamma)\gamma' = 0$, nên $F$ là hằng trên ảnh của $\gamma$. Điều này mâu thuẫn với tính đơn ánh.

Vậy $J \ne 0$ trên $\Omega$. Theo @thm:hsev-inverse, $F$ là song chỉnh hình địa phương. Do đó ảnh của $F$ là tập mở, và ánh xạ ngược của $F$ chỉnh hình.
:::

Chứng minh cần một tập không điểm có số chiều ít nhất là 1, nên trường hợp $n = 1$ phải được chứng minh ở chỗ khác. Trong trường hợp đó, cơ sở là định lý nói rằng $z^k$ không phải là đơn ánh ở gần $0$ với $k \ge 2$.

::: check chk:aset-hypersurface
1. Cho $f = z^2w$ trong $\mathbb{C}^2$. Tìm $\mathcal{I}(\mathcal{V}(f))$ tại $0$ và các điểm chính quy của tập $f = 0$.
2. Với $F(z, w) = (z, zw)$, tìm các điểm có $\det F' = 0$ và hạng của $F'$ tại các điểm đó. Kết luận nào của Bước 1 không đúng, và vì sao điều này không phải là mâu thuẫn?
:::
