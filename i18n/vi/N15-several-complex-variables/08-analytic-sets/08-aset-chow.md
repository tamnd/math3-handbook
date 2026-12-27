---
title: "Ánh xạ hữu hạn và định lý Chow"
source: content/N15-several-complex-variables/08-analytic-sets/08-aset-chow.md
source_hash: "bb156b89"
translator: agent
reviewed_by: ""
---

Tham số hóa trong @sec:aset-parametrization là một ánh xạ có các thớ hữu hạn. Trong mục này ta nghiên cứu các ánh xạ như vậy trên toàn bộ các tập giải tích. Mục tiêu là một định lý về không gian xạ ảnh: ở đó mỗi tập giải tích được cho bởi các đa thức.

Cho $A$ là một tập giải tích trong $\Omega \subseteq \mathbb{C}^n$ và cho $D \subseteq \mathbb{C}^m$ là một tập mở. Một ánh xạ $F : A \to D$ là *chỉnh hình* nếu ở gần mỗi điểm của $A$, ánh xạ đó là hạn chế của một ánh xạ chỉnh hình từ một tập con mở của $\mathbb{C}^n$.

::: definition def:aset-finite (Ánh xạ hữu hạn) {lean="none: dựa trên def:aset-analytic"}
Một **ánh xạ chỉnh hình hữu hạn** $F : A \to D$ là một ánh xạ chỉnh hình [[proper-map|riêng]] có các thớ hữu hạn.
:::

Ở đây chỉ cần điều kiện riêng là đủ. Thớ trên $y$ là một tập giải tích trong $\Omega$. Nếu $F$ riêng, thì thớ này compact, và theo @prop:aset-compact, nó hữu hạn. Ánh xạ $z \mapsto z^2$ từ $\mathbb{C}$ vào $\mathbb{C}$ là hữu hạn. Phép chiếu từ hyperbol $zw = 1$ xuống trục $z$ có các thớ hữu hạn, nhưng không riêng, và ảnh $\{z \ne 0\}$ của phép chiếu này không giải tích trong $\mathbb{C}$.

## Ảnh của các ánh xạ hữu hạn

Điểm chính là phép khử: ta bỏ đi từng biến một.

::: lemma lem:aset-projection (Phép chiếu ở gần một điểm) {lean="none: dựa trên thm:wprp-division"}
Cho $B$ là một tập giải tích trong một lân cận của $0$ trong $\mathbb{C}^m \times \mathbb{C}^n$, với các tọa độ $(y, x)$. Giả sử $0$ là điểm duy nhất có dạng $(0, x)$ của $B$ ở gần $0$. Khi đó có các đa đĩa $E \subseteq \mathbb{C}^m$ và $V \subseteq \mathbb{C}^n$ tâm $0$, nhỏ tùy ý, sao cho phép chiếu $p : B \cap (E \times V) \to E$ là riêng, ảnh của phép chiếu này là một tập giải tích trong $E$, và $\dim_0 p(B \cap (E \times V)) = \dim_0 B$.
:::

::: proof
*Một biến, $n = 1$.* Có $g \in \mathcal{I}(B_0)$ chính quy theo $x$, vì $B$ không chứa trục $x$ ở gần $0$. Vậy $\mathcal{I}(B_0)$ chứa một đa thức Weierstrass $W$ theo $x$ có bậc $k \ge 1$. Cho $W, g_1, \dots, g_r$ sinh ra iđêan này. Cho $E \times V$ là đa đĩa tốt đối với $W$ và nhỏ đến mức mọi hàm này chỉnh hình ở gần bao đóng của đa đĩa đó, và $B$ được cho ở đó bởi $W = g_1 = \dots = g_r = 0$. Phép chiếu là riêng, như trong chứng minh phần 1 của @thm:aset-parametrization. Với $y \in E$, gọi $t_1, \dots, t_k \in V$ là các không điểm của $W(y, \cdot)$. Với $\lambda \in \mathbb{C}^r$, đặt
$$ R(y, \lambda) = \prod_{i = 1}^{k} \sum_{j = 1}^{r} \lambda_j \, g_j(y, t_i) = \sum_\alpha c_\alpha(y) \, \lambda^\alpha . $$ {#eq:aset-elimination}
Các hàm $c_\alpha$ chỉnh hình trên $E$. Để thấy điều này, ta thay $g_j$ bằng phần dư của nó theo modulo $W$ (@thm:wprp-division). Việc này không làm thay đổi giá trị $g_j(y, t_i)$ nào. Khi đó các $c_\alpha$ là các đa thức đối xứng theo $t_1, \dots, t_k$ với các hệ số thuộc $\mathcal{O}(E)$, và theo @thm:splf-symmetric-fundamental, chúng là các đa thức theo các hệ số của $W$. Đa thức $R(y, \cdot)$ theo $\lambda$ bằng $0$ khi và chỉ khi một trong các nhân tử của nó bằng $0$. Điều này có nghĩa là một $t_i$ nào đó là một không điểm chung của $g_1(y, \cdot), \dots, g_r(y, \cdot)$. Vậy ảnh là tập mà trên đó mọi $c_\alpha$ đều bằng $0$.

*Số chiều, $n = 1$.* Gọi $B' \subseteq E$ là ảnh. Một mầm theo $y$ bằng $0$ trên $B'$ ở gần $0$ khi và chỉ khi nó bằng $0$ trên $B$ ở gần $0$, vì các điểm của $B$ trên $y$ tiến về $0$ khi $y \to 0$. Vậy $\mathcal{O}_m/\mathcal{I}(B'_0) \to \mathcal{O}_{m + 1}/\mathcal{I}(B_0)$ là đơn ánh. Nhờ phép chia cho $W$, vành thứ hai là một môđun trên vành thứ nhất sinh bởi $1, x, \dots, x^{k - 1}$. Theo @cor:intx-dimension, hai vành có cùng số chiều.

*Nhiều biến hơn.* Cho $n > 1$ và giả sử bổ đề đúng với $n - 1$. Trước hết ta chiếu dọc theo $x_n$, với các đa đĩa $E_1 \times V_n$, trong đó $E_1 \subseteq \mathbb{C}^{m + n - 1}$. Ảnh $B_1$ giải tích trong $E_1$. Nếu $(0, x_1, \dots, x_{n - 1}) \in B_1$, thì có một $(0, x) \in B$, nên $x = 0$. Theo giả thiết quy nạp, ta tìm được $E \times V' \subseteq E_1$ cho $B_1$. Khi đó $E$ và $V = V' \times V_n$ có các tính chất cần tìm: phép chiếu của $B \cap (E \times V)$ là hợp thành của hai ánh xạ riêng, và số chiều không đổi trong cả hai bước.
:::

::: theorem thm:aset-finite (Ảnh qua các ánh xạ hữu hạn) {lean="none: dựa trên lem:aset-projection"}
Cho $F : A \to D$ là một ánh xạ chỉnh hình hữu hạn. Khi đó $F(A)$ là một tập giải tích trong $D$, và với mỗi $y \in F(A)$ ta có
$$ \dim_y F(A) = \max_{x \in F^{-1}(y)} \dim_x A . $$ {#eq:aset-image-dimension}
:::

::: proof
Cho $y_0 \in D$ và $F^{-1}(y_0) = \{x_1, \dots, x_s\}$, có thể rỗng. Cho $U_1, \dots, U_s$ là các lân cận đôi một không giao nhau của các $x_i$. Tập $A \setminus \bigcup_i U_i$ đóng trong $A$, nên ảnh của nó qua ánh xạ riêng $F$ là đóng. Ảnh này không chứa $y_0$. Vậy $y_0$ có một lân cận $E_0$ với $F^{-1}(E_0) \subseteq \bigcup_i U_i$. Với $s = 0$, không có điểm nào của $E_0$ thuộc $F(A)$.

Với $i \le s$, cho $U_i$ nhỏ đến mức $F$ là hạn chế của một ánh xạ chỉnh hình $\tilde F$ trên $U_i$. Tập $B_i = \{(y, x) : x \in A \cap U_i, \ y = \tilde F(x)\}$ giải tích trong $\mathbb{C}^m \times U_i$. Ánh xạ song chỉnh hình $(y, x) \mapsto (y - \tilde F(x), x)$ biến tập này thành $\{0\} \times (A \cap U_i)$, nên số chiều của $B_i$ tại $(y_0, x_i)$ là $\dim_{x_i} A$. Điểm duy nhất của $B_i$ trên $y_0$ là $(y_0, x_i)$. Theo @lem:aset-projection, có các đa đĩa nhỏ $E_i \ni y_0$ và $V_i \ni x_i$ sao cho $F(A \cap V_i) \cap E_i$ giải tích trong $E_i$ và có số chiều $\dim_{x_i} A$ tại $y_0$. Ta lấy các $V_i$ thay cho các $U_i$ và chọn $E_0$ ứng với chúng, nằm trong mọi $E_i$. Khi đó $F(A) \cap E_0$ là hợp của $s$ tập $F(A \cap V_i) \cap E_0$.
:::

Trong một trường hợp, chỉ cần một phương trình, và ta chỉ có một cách chọn phương trình đó.

::: lemma lem:aset-monic (Một phương trình monic) {lean="none: dựa trên thm:aset-finite"}
Cho $E \subseteq \mathbb{C}^e$ là một miền với $e \ge 1$. Cho $B \ne \emptyset$ là một tập giải tích trong $E \times \mathbb{C}$ có số chiều thuần $e$ sao cho phép chiếu $p : B \to E$ là riêng. Khi đó có đúng một đa thức monic $H \in \mathcal{O}(E)[t]$ có tập không điểm là $B$ và có biệt thức không đồng nhất bằng $0$.
:::

::: proof
Theo @thm:aset-finite, $p(B)$ giải tích trong $E$ và có số chiều thuần $e$. Vậy tập này chứa một hình cầu, và $p(B) = E$ theo @lem:aset-identity.

*Sự tồn tại địa phương.* Cho $y_0 \in E$, và cho $t_1, \dots, t_s$ là các giá trị của $t$ trên $y_0$. Theo @cor:aset-dimension, iđêan của $B$ tại $(y_0, t_i)$ được sinh bởi một mầm $f_i$, và $f_i$ không có nhân tử bội. Mầm này chính quy theo $t - t_i$, vì thớ hữu hạn. Theo @thm:wprp-preparation, ta có thể lấy một đa thức Weierstrass $H_i$ theo $t - t_i$. Biệt thức của nó không đồng nhất bằng $0$ theo @prop:wprp-discriminant. Đặt $H = H_1 \cdots H_s$. Trên một đa đĩa nhỏ $E_0$ quanh $y_0$, mọi điểm của $B$ đều ở gần một trong các điểm $(y_0, t_i)$, vì $p$ riêng. Vậy $B \cap (E_0 \times \mathbb{C})$ là tập không điểm của $H$. Các không điểm của $H_i$ và $H_j$ trên $E_0$ khác nhau với $i \ne j$, nên biệt thức của $H$ không đồng nhất bằng $0$.

*Tính duy nhất.* Cho $H$ và $\tilde H$ là hai đa thức như vậy trên một tập mở $E_0$, với các biệt thức khác $0$ trên các tập con trù mật. Trên một tập mở trù mật gồm các điểm $y$, cả hai đa thức chỉ có không điểm đơn, và đó là các điểm của $B$ trên $y$. Vậy $H = \tilde H = \prod (t - b)$ ở đó, và do tính liên tục, $H = \tilde H$ trên $E_0$. Do đó các đa thức địa phương khớp với nhau tại những nơi mà hai trong số chúng xác định. Chúng ghép lại thành một đa thức trên $E$, vì $E$ liên thông và do đó bậc là hằng số.
:::

## Định lý Chow

Một điểm của không gian xạ ảnh $\mathbb{P}^n$ là một lớp $[z_0 : \dots : z_n]$ các vectơ $z \in \mathbb{C}^{n + 1} \setminus \{0\}$, sai khác một nhân tử thuộc $\mathbb{C}^* = \mathbb{C} \setminus \{0\}$. Các điểm với $z_i \ne 0$ tạo thành một bản sao của $\mathbb{C}^n$ với các tọa độ $z_j/z_i$, $j \ne i$. Một tập con $V \subseteq \mathbb{P}^n$ là một *tập giải tích* nếu phần của nó trong mỗi bản sao trong $n + 1$ bản sao này là giải tích ở đó. *Nón* của $V$ là

$$ C(V) = \{z \in \mathbb{C}^{n + 1} \setminus \{0\} : [z] \in V\} . $$ {#eq:aset-cone}

Nếu $V$ giải tích, thì $C(V)$ giải tích trong $\mathbb{C}^{n + 1} \setminus \{0\}$: tại những nơi mà $z_i \ne 0$, ta thay $z_j/z_i$ vào các phương trình của $V$.

Nếu một đa thức thuần nhất $p(z_0, \dots, z_n)$ bằng $0$ tại một vectơ, thì nó bằng $0$ trên cả lớp của vectơ đó. Vậy hữu hạn đa thức thuần nhất xác định một tập trong $\mathbb{P}^n$, và tập này giải tích. **Định lý Chow về tập giải tích** là chiều ngược lại.

::: theorem thm:aset-chow (Định lý Chow) {lean="none: dựa trên thm:aset-finite và lem:aset-monic"}
Mỗi tập giải tích $V \subseteq \mathbb{P}^n$ là tập các không điểm chung của hữu hạn đa thức thuần nhất.
:::

Kế hoạch của chứng minh: ta chiếu một nón có số chiều $e$ xuống $\mathbb{C}^e$ dọc theo các tọa độ sao cho phép chiếu là riêng. Đối với một đường cong trong mặt phẳng, đây là phép chiếu từ một điểm (@fig:aset-projection). Thêm một tọa độ tuyến tính nữa, ta được một phương trình monic. Các hệ số của phương trình này thuần nhất và chỉnh hình, nên là các đa thức. Tất cả các phương trình này cùng nhau không có không điểm nào khác.

::: figure fig:aset-projection {fig=n15-aset-projection width=0.9}
Một phép chiếu từ một điểm $q$ không thuộc đường cong $V$. Mỗi đường thẳng qua $q$ cắt $V$ tại hữu hạn điểm, ở đây là hai điểm. Hai giá trị của một tọa độ trên đường thẳng là các không điểm của một đa thức bậc 2, và các hệ số của đa thức này phụ thuộc vào đường thẳng. Đường thẳng đứng biểu diễn không gian $\mathbb{P}^1$ gồm mọi đường thẳng qua $q$, và mỗi điểm rỗng biểu diễn một trong các đường thẳng đó.
:::

::: proof
Với $V = \emptyset$, ta lấy $z_0, \dots, z_n$, và với $V = \mathbb{P}^n$, ta lấy đa thức $0$. Trong mọi trường hợp khác, đặt $C = C(V)$.

*Bước 1: số chiều thuần.* Với $\lambda \in \mathbb{C}^*$, ánh xạ $z \mapsto \lambda z$ biến $C$ thành chính nó và $\operatorname{Reg} C$ thành chính nó. Tập $\mathbb{C}^*z$ liên thông, nên với $z \in \operatorname{Reg} C$, nó ở trong một thành phần của $\operatorname{Reg} C$. Do đó mỗi thành phần bất khả quy của $C$ cũng là một nón: nó bất biến dưới tác động của $\mathbb{C}^*$. Mỗi nón đều cắt mặt cầu $|z| = 1$, và mặt cầu này compact. Theo @thm:aset-global-components, có hữu hạn thành phần. Nếu mỗi thành phần là tập không điểm chung của hữu hạn đa thức thuần nhất, thì các tích của các đa thức này cho $C$. Vậy ta có thể giả sử $C$ bất khả quy, có số chiều $e$. Nón $C$ chứa một tập $\mathbb{C}^*z$, nên $e \ge 1$, và $e \le n$ vì $C \ne \mathbb{C}^{n + 1} \setminus \{0\}$.

*Bước 2: các tọa độ.* Ta tìm các dạng tuyến tính $u_1, \dots, u_e$ trên $\mathbb{C}^{n + 1}$, độc lập tuyến tính và không có không điểm chung nào trên $C$. Đặt $C^0 = C$. Khi đã tìm được $u_1, \dots, u_i$, gọi $C^i$ là tập các không điểm chung của chúng trên $C$. Tập này là một nón hoặc rỗng, và như trong Bước 1, nó có hữu hạn thành phần. Chọn một điểm trong mỗi thành phần, và chọn một dạng tuyến tính $u_{i + 1}$ khác $0$ tại các điểm này và không phải là tổ hợp tuyến tính của $u_1, \dots, u_i$. Theo @lem:aset-identity, $u_{i + 1}$ không đồng nhất bằng $0$ trên thành phần bất khả quy nào của một mầm của $C^i$. Vậy theo @cor:aset-cut, số chiều giảm ít nhất 1: $\dim C^{i + 1} \le \dim C^i - 1$. Sau $e$ bước, $\dim C^e \le 0$. Nhưng một nón khác rỗng có số chiều ít nhất là 1. Vậy $C^e = \emptyset$.

Sau một phép đổi tọa độ tuyến tính, ta có $z = (z', z'')$ với $z' = (u_1, \dots, u_e) \in \mathbb{C}^e$ và $z'' \in \mathbb{C}^{n + 1 - e}$, và $z' \ne 0$ trên $C$. Hàm $|z'|$ có một giá trị nhỏ nhất $c > 0$ trên tập compact $C \cap \{|z| = 1\}$. Vậy
$$ c \, |z| \le |z'| \le |z| \text{ với } z \in C . $$ {#eq:aset-cone-bound}

*Bước 3: một phương trình cho mỗi dạng tuyến tính.* Đặt $E = \mathbb{C}^e \setminus \{0\}$, một miền. Theo @eq:aset-cone-bound, phép chiếu $C \to E$, $z \mapsto z'$, là riêng. Cho $\ell$ là một dạng tuyến tính theo $z''$. Ánh xạ $F_\ell : C \to E \times \mathbb{C}$, $z \mapsto (z', \ell(z''))$, cũng là riêng. Vậy theo @thm:aset-finite, ảnh $C_\ell$ của ánh xạ này là một tập giải tích có số chiều thuần $e$. Phép chiếu $C_\ell \to E$ là riêng, vì $|\ell(z'')| \le |\ell||z'|/c$ trên $C$. Theo @lem:aset-monic, có đúng một đa thức monic
$$ H_\ell(z', t) = t^k + a_1(z') \, t^{k - 1} + \dots + a_k(z') , \qquad a_j \in \mathcal{O}(E) , $$ {#eq:aset-chow-equation}
có tập không điểm $C_\ell$ và có biệt thức không đồng nhất bằng $0$. Với $\lambda \in \mathbb{C}^*$, đa thức $\lambda^{-k}H_\ell(\lambda z', \lambda t)$ có cùng các tính chất, vì $C_\ell$ bất biến. Vậy đa thức này bằng $H_\ell$. Điều này có nghĩa là $a_j(\lambda z') = \lambda^ja_j(z')$.

*Bước 4: các hệ số là các đa thức.* Theo công thức này, $|a_j(z')| \le |z'|^j \max_{|v| = 1} |a_j(v)|$. Vậy $a_j$ bị chặn ở gần $0$. Điểm $0$ là một tập giải tích trong $\mathbb{C}^e$ có số chiều $0 \le e - 1$. Theo @thm:aset-riemann, $a_j$ thác triển thành một hàm chỉnh hình trên $\mathbb{C}^e$. Ta so sánh các chuỗi Taylor của hai vế của $a_j(\lambda z') = \lambda^ja_j(z')$. Chỉ còn lại các số hạng bậc $j$. Vậy $a_j$ là một đa thức thuần nhất bậc $j$ hoặc bằng $0$, và $h_\ell(z) = H_\ell(z', \ell(z''))$ là một đa thức thuần nhất bậc $k$. Đa thức này bằng $0$ trên $C$.

*Bước 5: không có không điểm nào khác.* Cho $q = (q', q'') \ne 0$ không thuộc $C$. Nếu $q' = 0$, ta chọn $\ell$ với $\ell(q'') \ne 0$. Mọi $a_j$ với $j \ge 1$ đều bằng $0$ tại $0$, nên $h_\ell(q) = \ell(q'')^k \ne 0$. Nếu $q' \ne 0$, gọi $(q', x_1), \dots, (q', x_m)$ là các điểm của $C$ trên $q'$. Chúng khác $q$. Chọn $\ell$ với $\ell(q'') \ne \ell(x_i)$ với mọi $i$. Khi đó $(q', \ell(q''))$ không thuộc $C_\ell$, nên $h_\ell(q) \ne 0$. Do đó $C$ là tập các không điểm chung của mọi $h_\ell$ trong $\mathbb{C}^{n + 1} \setminus \{0\}$. Theo @thm:noeth-hilbert-basis, hữu hạn đa thức trong số các $h_\ell$ sinh ra iđêan của tất cả các $h_\ell$. Hữu hạn đa thức này xác định $V$.
:::

::: example ex:aset-twisted-cubic (Đường bậc ba xoắn)
Cho $V \subseteq \mathbb{P}^3$ là tập các điểm $[s^3 : s^2t : st^2 : t^3]$. Trên nón của $V$, điều kiện $z_0 = z_3 = 0$ sẽ cho $s = t = 0$. Vậy ta lấy $z' = (z_0, z_3)$ và $z'' = (z_1, z_2)$. Ở đây $e = 2$. Đặt $\ell = z_1 + cz_2$. Trên nón, ta có $z_1^3 = z_0^2z_3$, $z_2^3 = z_0z_3^2$ và $z_1z_2 = z_0z_3$. Vậy
$$ \ell^3 = z_1^3 + c^3z_2^3 + 3c \, z_1z_2 \, \ell = z_0^2z_3 + c^3z_0z_3^2 + 3c \, z_0z_3 \, \ell . $$
Đa thức trong chứng minh là
$$ H_\ell(z_0, z_3, t) = t^3 - 3c \, z_0z_3 \, t - z_0^2z_3 - c^3z_0z_3^2 . $$ {#eq:aset-cubic}
Trên một điểm với $z_0z_3 \ne 0$, nón có ba điểm, mỗi điểm ứng với một cách chọn căn $z_1$ của $z_0^2z_3$. Vậy bậc 3 là đúng. Ta đặt $t = z_1 + cz_2$ và sắp xếp theo các lũy thừa của $c$. Các hệ số là
$$ z_1^3 - z_0^2z_3 , \quad 3z_1(z_1z_2 - z_0z_3) , \quad 3z_2(z_1z_2 - z_0z_3) , \quad z_2^3 - z_0z_3^2 . $$ {#eq:aset-cubic-equations}
Tất cả các $h_\ell$ bằng $0$ tại một điểm khi và chỉ khi bốn đa thức này bằng $0$ tại điểm đó. Theo định lý, chúng xác định $V$. Các phương trình thường dùng của $V$ là ba phương trình bậc 2: $z_0z_2 - z_1^2$, $z_1z_3 - z_2^2$ và $z_0z_3 - z_1z_2$. Chứng minh chỉ tìm được các phương trình bậc 3, nhưng tập không điểm vẫn như vậy.
:::

Trong $\mathbb{C}^n$, định lý này sai. Tập $A = \{e^z = w\}$ giải tích trong $\mathbb{C}^2$. Cho $p$ là một đa thức với $p = 0$ trên $A$. Với $w \ne 0$, chọn $z_0$ với $e^{z_0} = w$. Khi đó $p(z_0 + 2\pi im, w) = 0$ với mọi số nguyên $m$, nên $p(\cdot, w) = 0$. Do đó $p = 0$. Tính compact của không gian xạ ảnh là cần thiết: tập $A$ không có bao đóng giải tích trong $\mathbb{P}^2$.

Các chương trình trong `examples/N15/analytic-sets/` tìm các phương trình như vậy cho các đường cong $t \mapsto (t^a, p(t))$ với các số hữu tỉ chính xác. Các điểm trên $x$ ứng với $a$ nghiệm $t$ của $t^a = x$. Chương trình tìm các tổng lũy thừa của các giá trị $p(t)$ và từ đó tìm các hệ số:

```go file=examples/N15/analytic-sets/curve.go region=eliminate
// Eliminate returns c[0] = 1, c[1], ..., c[a] such that
// T^a + c[1](x) T^(a-1) + ... + c[a](x) is the product of T - p(t) over the
// a roots t of t^a = x.
func Eliminate(a int, p Poly) []Poly {
    s := make([]Poly, a+1) // s[m] is the sum of p(t)^m over the roots t
    power := P(1)
    for m := 1; m <= a; m++ {
        power = power.Times(p)
        for i := 0; i < len(power); i += a {
            term := new(big.Rat).Mul(power[i], big.NewRat(int64(a), 1))
            s[m] = append(s[m], term) // only powers of t^a have a sum
        }
    }
    c := make([]Poly, a+1)
    c[0] = P(1)
    for m := 1; m <= a; m++ {
        for j := range m {
            c[m] = c[m].Plus(c[j].Times(s[m-j]), big.NewRat(-1, int64(m)))
        }
    }
    return c
}
```

::: check chk:aset-chow
1. Cho $V \subseteq \mathbb{P}^2$ là tập các điểm $[s^3 : st^2 : t^3]$. Có thể lấy những tọa độ nào trong $z_0, z_1, z_2$ làm $z'$? Tìm đa thức của $V$ bằng phương pháp của chứng minh.
2. Tại sao $\{[1 : z : w] : zw = 1\}$ không phải là một tập giải tích trong $\mathbb{P}^2$? Thiếu những điểm nào?
:::
