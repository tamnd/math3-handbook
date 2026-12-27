---
title: "Tham số hóa địa phương"
source: content/N15-several-complex-variables/08-analytic-sets/04-aset-parametrization.md
source_hash: "33a30aa7"
translator: agent
reviewed_by: ""
---

Đường cong có điểm lùi $w^2 = z^3$ có hai điểm trên mỗi $z \ne 0$ nhỏ và một điểm trên $0$. Ở nơi $z \ne 0$, về mặt địa phương hai điểm này là các giá trị của hai hàm chỉnh hình của $z$. Mục này cho thấy mỗi mầm bất khả quy đều có một mô tả như vậy: nằm trên một tập mở của một $\mathbb{C}^d$ nào đó, với hữu hạn tờ. Ta bắt đầu với một đường cong cần nhiều hơn một phương trình.

::: example ex:aset-space-curve (Một đường cong trong không gian)
Cho $A$ là ảnh của $t \mapsto (t^3, t^4, t^5)$ trong $\mathbb{C}^3$, và đặt $\mathfrak{p} = \mathcal{I}(A_0)$. Đây là hạt nhân của $f \mapsto f(t^3, t^4, t^5)$, nên là một iđêan nguyên tố. Ba phần tử của iđêan này là
$$ f_1 = z_2^2 - z_1z_3 , \quad f_2 = z_2z_3 - z_1^3 , \quad f_3 = z_3^2 - z_1^2z_2 . $$ {#eq:aset-space-curve}
Chúng sinh ra $\mathfrak{p}$. Để thấy điều đó, đặt $I = (f_1, f_2, f_3)$. Modulo $I$, ta có $z_2^3 = z_1z_2z_3 = z_1^4$ và $z_3^3 = z_1^2z_2z_3 = z_1^5$. Vậy $I$ chứa các đa thức Weierstrass
$$ W_2 = z_2^3 - z_1^4 , \qquad W_3 = z_3^3 - z_1^5 . $$ {#eq:aset-curve-weierstrass}
Ta chia cho các đa thức này, trước hết theo $z_3$, rồi theo $z_2$. Vậy modulo $I$, mỗi mầm là một đa thức theo $z_2, z_3$ có các hệ số trong $\mathcal{O}_1$, vành các mầm theo $z_1$. Nhờ các $f_i$, ta thay được $z_2^2$, $z_2z_3$ và $z_3^2$. Còn lại $a + bz_2 + cz_3$ với $a, b, c \in \mathcal{O}_1$. Nếu phần tử này thuộc $\mathfrak{p}$, thì
$$ a(t^3) + b(t^3) \, t^4 + c(t^3) \, t^5 = 0 . $$
Các số mũ trong ba số hạng có các số dư khác nhau modulo 3, nên $a = b = c = 0$. Do đó $\mathfrak{p} = I$.

Bây giờ ta nhìn đường cong này từ trục $z_1$, như trong @fig:aset-cover. Trên $z_1 \ne 0$ có ba điểm, mỗi điểm ứng với một căn $t$ của $t^3 = z_1$. Tọa độ $z_2 = t^4$ có các giá trị khác nhau tại ba điểm này. Vậy $z_2$ là một nghiệm của $W_2(z_1, \cdot)$, và nó xác định điểm tương ứng: $z_3 = z_2^2/z_1$.
:::

::: figure fig:aset-cover {fig=n15-aset-cover width=1.0 panels=2}
Đường cong của @ex:aset-space-curve trên đĩa $|z_1| < 1$. Bên trái: một đĩa nhỏ $U'$ quanh $\frac12$. Bên phải: các giá trị của $z_2$ trên các điểm của $U'$. Các giá trị này lấp đầy ba miền nhỏ, mỗi miền ứng với một tờ. Cả ba cùng tiến về $0$ khi $z_1 \to 0$.
:::

Nói chung, ta cần các tọa độ tốt. Trong mục này $z' = (z_1, \dots, z_d)$ và $z'' = (z_{d + 1}, \dots, z_n)$ với một số $d$ thỏa mãn $0 \le d \le n$, và $\mathcal{O}_d$ là vành các mầm theo $z'$.

::: lemma lem:aset-coordinates (Tọa độ cho một iđêan nguyên tố) {lean="none: dựa trên thm:wprp-noether"}
Cho $\mathfrak{p} \subseteq \mathcal{O}_n$ là một iđêan nguyên tố, $R = \mathcal{O}_n/\mathfrak{p}$ và $d = \dim R$. Gọi $x_j \in R$ là lớp của $z_j$.

1. Sau một phép đổi tọa độ tuyến tính, gần phép đồng nhất tùy ý, ánh xạ $\mathcal{O}_d \to R$ là đơn ánh, và $R$ là một môđun hữu hạn sinh trên $\mathcal{O}_d$. Với $d = n$, ta có $\mathfrak{p} = 0$.
2. Giả sử các tọa độ được chọn như trong phần 1, với $d < n$. Gọi $K$ và $L$ là các trường các thương của $\mathcal{O}_d$ và $R$, và đặt $k = [L : K]$. Nếu ta thay $z_{d + 1}$ bằng $z_{d + 1} + \sum_{j > d + 1} c_jz_j$ với các hằng số $c_j$ thích hợp, nhỏ tùy ý, thì $L = K(x_{d + 1})$. Với mỗi $j > d$, đa thức tối tiểu $W_j$ của $x_j$ trên $K$ là một đa thức Weierstrass trong $\mathcal{O}_d[z_j]$, và $W_j \in \mathfrak{p}$. Bậc của $W_{d + 1}$ là $k$.
3. Trong các tọa độ của phần 2, gọi $\delta \in \mathcal{O}_d$ là biệt thức của $W_{d + 1}$. Khi đó $\delta \ne 0$. Với mỗi $g \in \mathcal{O}_n$ có đúng một đa thức $G \in \mathcal{O}_d[t]$ có bậc nhỏ hơn $k$ với
$$ \delta \, g - G(z_{d + 1}) \in \mathfrak{p} . $$ {#eq:aset-primitive}
:::

::: proof
1. Câu thứ nhất là @thm:wprp-noether. Với $d = n$, ánh xạ $\mathcal{O}_n \to \mathcal{O}_n/\mathfrak{p}$ là đơn ánh, nên $\mathfrak{p} = 0$.

2. *Các đa thức $W_j$.* Cho $j > d$. Vì $R$ hữu hạn trên $\mathcal{O}_d$, phần tử $x_j$ là một không điểm của một đa thức monic $F \in \mathcal{O}_d[t]$ (@thm:intx-integral-criteria). Theo @lem:wprp-hensel, $F = F_0F_1$ với một đa thức Weierstrass $F_0$ và $F_1(0, 0) \ne 0$. Vậy $F_1(z', z_j)$ là một phần tử khả nghịch của $\mathcal{O}_n$, và $F_0(z', z_j) \in \mathfrak{p}$. Vành $\mathcal{O}_d$ là một miền phân tích duy nhất, nên $F_0$ là một tích của các đa thức monic bất khả quy trong $\mathcal{O}_d[t]$. Theo @lem:wprp-factors, đó là các đa thức Weierstrass. Một trong số chúng, gọi là $W_j$, có $W_j(x_j) = 0$, vì $\mathfrak{p}$ là nguyên tố. Theo @prop:pring-irreducible-over-fraction-field, đa thức này bất khả quy trên $K$, nên nó là đa thức tối tiểu.

   *Phần tử nguyên thủy.* Ta chia một mầm $g$ cho $W_n$, rồi chia các hệ số của phần dư cho $W_{n - 1}$, và cứ tiếp tục như vậy. Điều này cho thấy
   $$ \mathcal{O}_n = \mathcal{O}_d[z_{d + 1}, \dots, z_n] + (W_{d + 1}, \dots, W_n) . $$ {#eq:aset-successive-division}
   Vậy $L = K(x_{d + 1}, \dots, x_n)$. Đặc số là $0$. Theo @thm:sepn-primitive-element, $K(\alpha, \beta) = K(\alpha + c\beta)$ với mọi $c \in \mathbb{C}$ trừ hữu hạn giá trị. Ta áp dụng điều này cho $x_{d + 1}$ và $x_{d + 2}$, rồi cho phần tử mới và $x_{d + 3}$, và cứ tiếp tục như vậy. Phép đổi này không động đến $z'$, nên phần 1 vẫn đúng. Lập luận ở trên cho $W_{d + 1}$ đối với tọa độ mới. Bậc của nó là $[K(x_{d + 1}) : K] = k$.

3. Đa thức $W_{d + 1}$ bất khả quy trên một trường có đặc số $0$, nên nó có $k$ nghiệm khác nhau $\alpha_1, \dots, \alpha_k$ trong một mở rộng của $K$ (@thm:sepn-multiple-root), và $\delta = \prod_{i < l} (\alpha_i - \alpha_l)^2 \ne 0$. Gọi $\sigma_i$ là đồng cấu từ $L$ vào mở rộng này với $\sigma_i(x_{d + 1}) = \alpha_i$ và là ánh xạ đồng nhất trên $K$. Gọi $\gamma \in R$ là lớp của $g$. Khi đó $\gamma = \sum_{l < k} c_lx_{d + 1}^l$ với các $c_l \in K$ duy nhất, và do đó
   $$ \sigma_i(\gamma) = \sum_{l = 0}^{k - 1} c_l \, \alpha_i^l \qquad (i = 1, \dots, k) . $$ {#eq:aset-conjugates}
   Đây là một hệ tuyến tính đối với các $c_l$. Định thức $V = \det(\alpha_i^l)$ của hệ thỏa mãn $V^2 = \delta$. Theo quy tắc Cramer, $Vc_l$ là một định thức theo các $\alpha_i$ và các $\sigma_i(\gamma)$. Các phần tử này nguyên trên $\mathcal{O}_d$. Vậy $\delta c_l = V \cdot Vc_l$ nguyên trên $\mathcal{O}_d$, và thuộc $K$. Vành $\mathcal{O}_d$ đóng nguyên (@cor:wprp-dimension), nên $\delta c_l \in \mathcal{O}_d$. Ta lấy $G = \sum_l \delta c_lt^l$. Đa thức này là duy nhất, vì $x_{d + 1}$ không phải là không điểm của đa thức nào trên $K$ có bậc nhỏ hơn $k$, trừ đa thức $0$.
:::

Theo phần 3, có các đa thức $Q_j \in \mathcal{O}_d[t]$ có bậc nhỏ hơn $k$ với $\delta z_j - Q_j(z_{d + 1}) \in \mathfrak{p}$ khi $j > d + 1$. Trong @ex:aset-space-curve, ta có $d = 1$, $k = 3$ và $\delta = -27z_1^8$. Từ $z_3 = z_2^2/z_1$, ta được $Q_3 = -27z_1^7z_2^2$.

Một ánh xạ liên tục là *riêng* nếu nghịch ảnh của mỗi tập compact là compact.

::: theorem thm:aset-parametrization (Định lý tham số hóa địa phương) {lean="none: dựa trên lem:aset-coordinates"}
Cho $\mathfrak{p} \subseteq \mathcal{O}_n$ là một iđêan nguyên tố với $d = \dim \mathcal{O}_n/\mathfrak{p} < n$, và giả sử các tọa độ được chọn như trong phần 2 của @lem:aset-coordinates. Cho $A$ là một tập giải tích trong một lân cận của $0$ với $A_0 = \mathcal{V}(\mathfrak{p})$. Khi đó có các đa đĩa $P = P' \times P''$ có tâm $0$, nhỏ tùy ý, với $P' \subseteq \mathbb{C}^d$, $P'' \subseteq \mathbb{C}^{n - d}$ và có các tính chất sau. Ta đặt $P'_\delta = \{z' \in P' : \delta(z') \ne 0\}$, và $A_\delta$ là phần của $A \cap P$ trên $P'_\delta$.

*Các phương trình.* Hàm $\delta$ và các hệ số của mọi $W_j$ và $Q_j$ chỉnh hình trên $P'$. Các hàm $W_j(z', z_j)$ với $j > d$ và $\delta(z') \, z_j - Q_j(z', z_{d + 1})$ với $j > d + 1$ bằng $0$ trên $A \cap P$. Với $z' \in P'$, mọi không điểm của $W_j(z', \cdot)$ đều nằm trong đĩa của $P''$ ứng với $z_j$.

1. Phép chiếu $\pi : A \cap P \to P'$, $\pi(z) = z'$, là riêng và là toàn ánh. Mỗi thớ có nhiều nhất $k$ điểm, và $\pi^{-1}(0) = \{0\}$.
2. Tập $A_\delta$ là tập mọi $z$ với $z' \in P'_\delta$ và
$$ W_{d + 1}(z', z_{d + 1}) = 0 , \qquad z_j = \frac{Q_j(z', z_{d + 1})}{\delta(z')} \quad (j > d + 1) . $$ {#eq:aset-sheets}
Đây là một đa tạp con phức liên thông có số chiều $d$. Mỗi điểm của $P'_\delta$ có một lân cận $U'$ sao cho phần của $A_\delta$ trên $U'$ gồm $k$ đồ thị không giao nhau của các ánh xạ chỉnh hình $U' \to P''$.
3. Tập $A_\delta$ trù mật trong $A \cap P$.
4. Cho $g \in \mathcal{O}(P')$ không đồng nhất bằng $0$. Phần của $A_\delta$ trên các điểm với $g(z') \ne 0$ cũng liên thông và trù mật trong $A \cap P$.
:::

Đây là **định lý tham số hóa địa phương**. Số $k$ là *số tờ*. Phần 2 nói rằng $A_\delta \to P'_\delta$ là một ánh xạ phủ $k$ tờ. Với $d = n$, ta có $\mathfrak{p} = 0$, và $A$ là một lân cận của $0$. Khi đó không có $W_j$ và $Q_j$ nào, và ta lấy một đa đĩa $P = P'$ trong $A$, $A_\delta = P$, $\delta = 1$ và $k = 1$. Mọi phần cũng đúng trong trường hợp này, trong đó phần 2 không có phương trình nào. Phần 4 suy ra từ @cor:hart-connected và @thm:hsev-identity.

Kế hoạch của chứng minh: trên $P'_\delta$, các phương trình @eq:aset-sheets kéo theo mọi phương trình khác, vì $\delta^Nf$ là một tổ hợp của chúng với mỗi $f \in \mathfrak{p}$. Nếu $A_\delta$ có hai phần, thì đa thức $W_{d + 1}$ sẽ là một tích. Để chứng minh tính trù mật, ta xét một điểm của $A$ không phải là giới hạn của các điểm của $A_\delta$. Một dạng tuyến tính tách điểm này khỏi các giới hạn đó và cho một hàm trong $\mathfrak{p}$ khác $0$ tại điểm này.

::: proof
*Trường hợp $d = 0$.* Ở đây $P'$ là một điểm. Vành $\mathcal{O}_n/\mathfrak{p}$ không có ước của không, và hữu hạn trên $\mathbb{C}$. Vậy vành này là $\mathbb{C}$, và $\mathfrak{p}$ là iđêan tối đại. Do đó $k = 1$, $W_j = z_j$, $\delta = 1$, $Q_j = 0$, và ở gần $0$, $A$ là $\{0\}$. Mọi khẳng định đều đúng. Từ đây cho $d \ge 1$.

*Cách chọn $P$.* Cho $f_1, \dots, f_m$ sinh ra $\mathfrak{p}$. Theo @eq:aset-successive-division, modulo $(W_{d + 1}, \dots, W_n)$, $f_i$ là một đa thức $F_i \in \mathcal{O}_d[z'']$. Ta nhân $F_i$ với một lũy thừa $\delta^N$, thay mỗi $\delta z_j$ với $j > d + 1$ bằng $Q_j(z_{d + 1})$, rồi chia cho $W_{d + 1}$. Phần dư là một đa thức theo $z_{d + 1}$ có bậc nhỏ hơn $k$. Phần dư thuộc $\mathfrak{p}$, nên nó bằng $0$ theo tính duy nhất trong @lem:aset-coordinates. Vậy ta có các đẳng thức giữa các mầm

$$ \delta^Nf_i = \sum_{j > d} a_{ij}W_j + \sum_{j > d + 1} b_{ij} (\delta z_j - Q_j) . $$ {#eq:aset-generic-equations}

Tiếp theo, với $j > d + 1$, $\delta^{\deg W_j}W_j(z', Q_j/\delta)$ là một đa thức theo $z_{d + 1}$ trên $\mathcal{O}_d$, và $x_{d + 1}$ là một không điểm của đa thức này. Vậy nó là một bội của $W_{d + 1}$ trong $\mathcal{O}_d[z_{d + 1}]$. Tất cả các đẳng thức này đúng trên một đa đĩa $P_0$ mà trên đó mọi hàm đều chỉnh hình và $A = \{f_1 = \dots = f_m = 0\}$. Các mầm $W_j$ với $j > d$ và $\delta z_j - Q_j(z_{d + 1})$ với $j > d + 1$ thuộc $\mathfrak{p}$. Vậy ta có thể lấy $P_0$ nhỏ đến mức các hàm này bằng $0$ trên $A \cap P_0$. Theo @lem:wprp-good, trước hết ta chọn các bán kính nhỏ $\rho_j$ với $j > d$, rồi chọn $P'$ sao cho $P' \times D(0, \rho_j)$ tốt đối với $W_j$ với mỗi $j > d$. Với $P'' = \prod_{j > d} D(0, \rho_j)$, đa đĩa $P = P' \times P''$ là tập con của $P_0$ và nhỏ tùy ý. Điều này cũng cho các khẳng định về các phương trình.

*Phần 2, các phương trình.* Trên $A \cap P$, các hàm $W_{d + 1}$ và $\delta z_j - Q_j(z_{d + 1})$ bằng $0$. Vậy @eq:aset-sheets đúng trên $A_\delta$. Ngược lại, cho $z$ thỏa mãn @eq:aset-sheets. Khi đó $W_j(z', z_j) = 0$ với mọi $j > d$ theo đẳng thức thứ hai. Mọi không điểm của $W_j(z', \cdot)$ đều thuộc $D(0, \rho_j)$, nên $z \in P$. Theo @eq:aset-generic-equations, $f_i(z) = 0$ với mọi $i$, nên $z \in A$.

*Phần 2, các tờ.* Cho $c' \in P'_\delta$. Theo @prop:wprp-discriminant, có một hình cầu $U' \subseteq P'_\delta$ quanh $c'$ và các hàm chỉnh hình $h_1, \dots, h_k$ trên $U'$ có các giá trị khác nhau tại mỗi điểm, sao cho các $h_i(z')$ là các không điểm của $W_{d + 1}(z', \cdot)$. Vậy phần của $A_\delta$ trên $U'$ là hợp của các đồ thị của các ánh xạ
$$ s_i(z') = \left( h_i(z'), \ \frac{Q_{d + 2}(z', h_i(z'))}{\delta(z')}, \ \dots, \ \frac{Q_n(z', h_i(z'))}{\delta(z')} \right) . $$ {#eq:aset-sections}
Do đó $A_\delta$ là một đa tạp con phức có số chiều $d$.

*Phần 1, chưa kể cận $k$.* Cho $C \subseteq P'$ là một tập compact. Tập mọi $z \in C \times \bar P''$ với $W_j(z', z_j) = 0$ với mọi $j > d$ là compact. Nó là tập con của $C \times P''$, vì $W_j(z', \cdot)$ không có không điểm trên đường tròn $|z_j| = \rho_j$. Tập $\pi^{-1}(C)$ là một tập con đóng của tập compact này, nên nó compact. Trên $0$, ta có $W_j(0, z_j) = z_j^{\deg W_j}$, nên thớ là $\{0\}$. Ảnh của $\pi$ chứa $P'_\delta$, một tập trù mật trong $P'$. Ảnh của một ánh xạ riêng là đóng, nên $\pi$ là toàn ánh.

*Phần 2 và 4, tính liên thông.* Cho $g$ như trong phần 4, hoặc $g = 1$. Đặt $P'_* = \{\delta g \ne 0\} \subseteq P'$ và gọi $A_*$ là phần của $A$ trên tập này. Theo @cor:hart-connected, $P'_*$ liên thông. Giả sử $A_* = B \cup C$ với các tập mở $B$ và $C$ không giao nhau và khác rỗng. Trên một hình cầu nhỏ $U' \subseteq P'_*$, mỗi đồ thị trong $k$ đồ thị là tập con của $B$ hoặc của $C$. Vậy số $b$ các điểm của $B$ trên $z'$ là hằng địa phương, do đó là hằng, và $0 < b < k$. Đặt
$$ p_B(z', t) = \prod_{y \in B, \ \pi(y) = z'} (t - y_{d + 1}) , $$
và định nghĩa $p_C$ theo cùng cách đó. Các hệ số chỉnh hình trên $P'_*$, vì chúng đối xứng theo các hàm $h_i$ thuộc về $B$. Chúng bị chặn, vì $|y_{d + 1}| < \rho_{d + 1}$. Theo @thm:hart-riemann, chúng thác triển thành các hàm chỉnh hình trên $P'$. Khi đó $W_{d + 1} = p_Bp_C$ đúng trên $P'_*$, nên đúng trên $P'$ theo @thm:hsev-identity. Đây là một tích của hai đa thức monic có bậc dương, nhưng $W_{d + 1}$ bất khả quy. Mâu thuẫn này cho thấy $A_*$ liên thông.

*Phần 3, 4 và cận $k$.* Với một số $s$, đặt $\ell_s(z'') = \sum_{j > d} s^{j - d - 1}z_j$. Với một vectơ $v \in \mathbb{C}^{n - d}$ và $v \ne 0$, số $\ell_s(v)$ là một đa thức theo $s$ có bậc nhiều nhất là $n - d - 1$, và đa thức này khác $0$. Vậy với $k$ vectơ bất kỳ như vậy, trong các số $s = 0, 1, \dots, q$ với $q = k(n - d - 1)$ có một số $s$ sao cho $\ell_s(v) \ne 0$ đối với tất cả các vectơ đó.

Với $z' \in P'_\delta$, gọi $s_1(z'), \dots, s_k(z')$ là các tọa độ $z''$ của các điểm của $A$ trên $z'$. Như trước, @thm:hart-riemann cho thấy các đa thức
$$ H_s(z', t) = \prod_{i = 1}^{k} \left( t - \ell_s(s_i(z')) \right) \qquad (s = 0, 1, \dots, q) $$ {#eq:aset-separating}
có các hệ số thác triển được thành các hàm trong $\mathcal{O}(P')$. Đặt $h_s(z) = H_s(z', \ell_s(z''))$. Hàm này bằng $0$ trên $A_\delta$. *Mầm của hàm này tại $0$ thuộc $\mathfrak{p}$.* Theo @eq:aset-primitive, có một đa thức $G$ có bậc nhỏ hơn $k$ với $\delta h_s - G(z_{d + 1}) \in \mathfrak{p}$. Với $z' \in P'_\delta$ gần $0$, tất cả $k$ điểm của $A$ trên $z'$ đều gần $0$, vì các không điểm của $W_j(z', \cdot)$ gần $0$. Vậy $G(z', \cdot)$ bằng $0$ tại $k$ số khác nhau $h_i(z')$, và $G(z', \cdot) = 0$. Do đó $G = 0$ và $\delta h_s \in \mathfrak{p}$. Vì $\mathcal{O}_d \to \mathcal{O}_n/\mathfrak{p}$ là đơn ánh, ta có $\delta \notin \mathfrak{p}$. Vậy $h_s \in \mathfrak{p}$.

Đây là hữu hạn hàm, nên chúng bằng $0$ trên $A$ trong một lân cận của $0$. Ta thu nhỏ $P$, theo đúng cách mà ta đã chọn nó, sao cho các hàm này bằng $0$ trên $A \cap P$. Các hàm $H_s$ ứng với $P$ mới là các hạn chế của các hàm cũ, theo mô tả @eq:aset-sheets.

Bây giờ cho $a = (a', a'') \in A \cap P$, và cho $g$ như trong phần 4, hoặc $g = 1$. Chọn các điểm $c^{(m)} \to a'$ trong $P'_*$. Theo phần 1, các điểm của $A$ trên các $c^{(m)}$ nằm trong một tập con compact của $A \cap P$. Sau khi chuyển sang một dãy con, ta có $s_i(c^{(m)}) \to y_i \in P''$ với $i = 1, \dots, k$. Khi đó $H_s(a', t) = \prod_i (t - \ell_s(y_i))$ với mọi $s$. Nếu $a'' \ne y_i$ với mọi $i$, thì với một $s \le q$ nào đó, các số $\ell_s(a'' - y_i)$ đều khác $0$, và $h_s(a) = H_s(a', \ell_s(a'')) \ne 0$. Điều này mâu thuẫn với $h_s = 0$ trên $A \cap P$. Vậy $a'' = y_i$ với một $i$ nào đó. Điều này có nghĩa là $a$ là một giới hạn của các điểm của $A$ trên $P'_*$, và $A$ có nhiều nhất $k$ điểm trên $a'$.
:::

Ta thường có một hàm trên $A$ và muốn chỉ xét phần mà hàm đó khác $0$.

::: corollary cor:aset-generic (Một phần lớn không có không điểm) {lean="none: dựa trên thm:aset-parametrization"}
Trong @thm:aset-parametrization, cho $f$ là một hàm bị chặn và chỉnh hình trên $P$, và giả sử mầm của $f$ tại $0$ không thuộc $\mathfrak{p}$. Khi đó có $g \in \mathcal{O}(P')$, không đồng nhất bằng $0$, sao cho $f$ không có không điểm trên phần $S$ của $A_\delta$ trên $\{g \ne 0\}$. Tập $S$ là một đa tạp con phức liên thông có số chiều $d$, mở trong $A$ và trù mật trong $A \cap P$.
:::

::: proof
Với $d = 0$, ta có $f(0) \ne 0$ và lấy $g = 1$. Cho $d \ge 1$. Với $z' \in P'_\delta$, gọi $g(z')$ là tích của $k$ giá trị của $f$ tại các điểm của $A$ trên $z'$. Hàm $g$ chỉnh hình và bị chặn, nên thác triển tới $P'$ theo @thm:hart-riemann. Giả sử $g = 0$. Trên một hình cầu nhỏ $U'$, tích của $k$ hàm $f(z', s_i(z'))$ bằng $0$, nên một trong các hàm này bằng $0$. Khi đó $\{f = 0\}$ chứa một phần mở của $A_\delta$. Theo @lem:aset-identity, $f = 0$ trên $A_\delta$. Như đối với các hàm $h_s$ trong chứng minh trước, suy ra rằng mầm của $f$ thuộc $\mathfrak{p}$. Ta gặp mâu thuẫn, nên $g$ không đồng nhất bằng $0$. Các khẳng định còn lại là phần 2 và 4 của định lý.
:::

::: check chk:aset-parametrization
1. Với cái ô $x^2 = y^2z$, lấy $z' = (y, z)$. Tìm $k$, $\delta$ và các điểm mà trên đó có ít hơn $k$ điểm.
2. Đường cong có điểm lùi $w^2 = z^3$ là một phủ trên trục $z$ bỏ đi $0$, và cũng là một phủ trên trục $w$ bỏ đi $0$. Trong mỗi trường hợp có bao nhiêu tờ?
:::
