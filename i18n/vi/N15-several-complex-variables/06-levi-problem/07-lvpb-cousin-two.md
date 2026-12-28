---
title: "Không điểm và bài toán Cousin thứ hai"
source: content/N15-several-complex-variables/06-levi-problem/07-lvpb-cousin-two.md
source_hash: "ce494d8c"
translator: agent
reviewed_by: ""
---

Bây giờ ta cho trước các không điểm. Trong trường hợp một biến, một danh sách các điểm kèm theo bội là đủ. Trong trường hợp nhiều biến, các không điểm của một hàm không cô lập, nên ở gần mỗi điểm ta cho trước một hàm, sai khác một thừa số chỉnh hình không có không điểm.

::: definition def:lvpb-cousin-two (Bài toán Cousin thứ hai) {lean="none: thư viện không có định nghĩa này"}
Cho $(U_i)$ là một phủ mở của tập mở $\Omega \subseteq \mathbb{C}^n$. Cho $f_i \in \mathcal{O}(U_i)$ là các hàm không đồng nhất bằng 0 trên bất kỳ thành phần liên thông nào của $U_i$, và giả sử
$$ f_i = g_{ij} f_j \quad \text{trên } U_i \cap U_j , $$ {#eq:lvpb-two-data}
trong đó $g_{ij} \in \mathcal{O}(U_i \cap U_j)$ không có không điểm. **Bài toán Cousin thứ hai** với các dữ kiện này yêu cầu tìm $f \in \mathcal{O}(\Omega)$ sao cho $f = f_i e_i$ trên mỗi $U_i$, với $e_i \in \mathcal{O}(U_i)$ không có không điểm. Bài toán *giải được bằng các hàm liên tục* nếu có các hàm liên tục $c_i \colon U_i \to \mathbb{C} \setminus \{0\}$ với
$$ c_i = g_{ij} \, c_j \quad \text{trên } U_i \cap U_j \text{ với mọi } i, j . $$ {#eq:lvpb-two}
:::

Theo @thm:hsev-identity, tập không điểm của $f_j$ không chứa tập mở khác rỗng nào. Vậy @eq:lvpb-two-data xác định $g_{ij}$, và $g_{ij} \, g_{jk} = g_{ik}$ trên $U_i \cap U_j \cap U_k$. Nếu $f$ là một nghiệm thì các hàm $c_i = 1/e_i$ không có không điểm và thỏa mãn @eq:lvpb-two. Ngược lại, nếu các hàm chỉnh hình $c_i$ không có không điểm và thỏa mãn @eq:lvpb-two thì các hàm $f_i / c_i$ trùng nhau trên các phần giao, và ghép lại thành một nghiệm.

Lôgarit biến @eq:lvpb-two thành một bài toán Cousin thứ nhất.

::: lemma lem:lvpb-log (Lôgarit liên tục) {lean="none: thư viện không có bổ đề này ở dạng này"}
Cho $X \subseteq \mathbb{R}^N$ là tập lồi, mở hoặc compact. Cho $g \colon X \to \mathbb{C} \setminus \{0\}$ là hàm liên tục. Khi đó có một hàm liên tục $\beta \colon X \to \mathbb{C}$ với $g = e^\beta$. Hai hàm như vậy sai khác nhau một hằng số thuộc $2\pi i \mathbb{Z}$.
:::

::: proof
Hiệu của hai hàm như vậy liên tục và nhận giá trị trong $2\pi i \mathbb{Z}$, và $X$ liên thông. Vậy hiệu này là hằng số. Để chứng minh sự tồn tại, cho $0 \in X$ và $g(0) = e^{\beta_0}$.

Giả sử $X$ compact. Vì $g$ liên tục đều và $\lvert g \rvert$ có giá trị nhỏ nhất dương, có $M$ sao cho mỗi thương $q_k(x) = g(\frac kM x) / g(\frac{k-1}M x)$ với $x \in X$ và $1 \le k \le M$ có khoảng cách đến 1 nhỏ hơn 1. Khi đó $\beta = \beta_0 + \sum_k \operatorname{Log} q_k$, với nhánh chính của lôgarit, có tính chất cần tìm. Nếu $X$ mở thì $X$ là hợp của một dãy tăng các tập lồi compact chứa 0 mà các phần trong phủ $X$. Các hàm $\beta$ với $\beta(0) = \beta_0$ trên các tập này trùng nhau.
:::

::: theorem thm:lvpb-cousin-two (Bài toán Cousin thứ hai) {lean="none: thư viện không có định lý này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là miền giả lồi. Một bài toán Cousin thứ hai trên $\Omega$ có nghiệm khi và chỉ khi bài toán đó giải được bằng các hàm liên tục.
:::

::: proof
Một nghiệm cho ta các hàm chỉnh hình $c_i = 1/e_i$ của @eq:lvpb-two. Để chứng minh chiều đảo, cho $c_i$ là các hàm liên tục thỏa mãn @eq:lvpb-two.

*Các hình cầu nhỏ.* Quanh mỗi điểm có một hình cầu là tập con của một trong các tập $U_i$. Ta thay phủ bằng các hình cầu $V_k \subseteq U_{i(k)}$. Một nghiệm $f$ ứng với các hình cầu là một nghiệm ứng với các $U_i$, vì $g_{i(k) i}$ không có không điểm trên $U_i \cap V_k$. Vậy ta có thể giả sử mỗi $U_i$ là một hình cầu.

*Lôgarit.* Theo @lem:lvpb-log, $c_i = e^{\beta_i}$ với $\beta_i$ liên tục trên $U_i$. Trên $U_i \cap U_j$ ta có $e^{\beta_i - \beta_j} = c_i / c_j = g_{ij}$. Ở gần mỗi điểm, $g_{ij}$ có một lôgarit chỉnh hình, và lôgarit này sai khác $\beta_i - \beta_j$ một hằng số. Vậy $\beta_i - \beta_j$ chỉnh hình, mặc dù $\beta_i$ chỉ liên tục.

*Các hàm trơn.* Cho $(\phi_k)$ là một phân hoạch đơn vị trơn mà giá của $\phi_k$ là tập con của $U_k$. Như trong @eq:lvpb-split, hàm
$$ b_i = \sum_k \phi_k \, (\beta_i - \beta_k) $$ {#eq:lvpb-two-split}
trơn trên $U_i$, và $b_i - b_j = \beta_i - \beta_j$ trên $U_i \cap U_j$.

*Các hàm chỉnh hình.* Các dạng $\bar\partial b_i$ trùng nhau trên các phần giao. Vậy có $u \in C^\infty(\Omega)$ với $\bar\partial u = \bar\partial b_i$ trên mỗi $U_i$, theo phần 2 của @thm:dbar-smooth. Các hàm $a_i = b_i - u$ chỉnh hình, và $a_i - a_j = \beta_i - \beta_j$. Vậy $e^{a_i} = g_{ij} e^{a_j}$, và các hàm $f_i e^{-a_i}$ ghép lại thành một nghiệm.
:::

Vậy trên một tập giả lồi, trở ngại duy nhất là trở ngại tôpô. Nếu $\Omega$ đồng phôi với $\mathbb{R}^{2n}$ thì không có trở ngại: @exr:lvpb-cousin-ball tìm ra các hàm liên tục. Đối với các tập khác thì có thể có trở ngại.

::: example ex:lvpb-oka (Các không điểm không tách được)
Cho $A = \{ z \in \mathbb{C} : \frac34 < \lvert z \rvert < \frac54 \}$ và $\Omega = A \times A$. Là tích của các tập phẳng, $\Omega$ là một miền chỉnh hình. Đặt $Z = \{ (z, w) \in \Omega : w = z + 1 \}$.

*Hai mảnh.* Không có số thực $z$ nào có $z \in A$ và $z + 1 \in A$: từ $z > \frac34$ suy ra $z + 1 > \frac74$, và từ $-\frac54 < z < -\frac34$ suy ra $\lvert z + 1 \rvert < \frac14$. Vậy $Z$ là hợp rời của phần $Z_+$ có $\operatorname{Im} z > 0$ và phần $Z_-$ có $\operatorname{Im} z < 0$, và cả hai phần đều đóng trong $\Omega$. Mỗi phần liên thông. Với $\operatorname{Im} z > 0$, các số $r = \lvert z \rvert$ và $s = \lvert z + 1 \rvert$ là hai cạnh của một tam giác dựng trên đoạn từ $-1$ đến 0. Hai số này xác định $z$, và mọi cặp $(r, s) \in (\frac34, \frac54)^2$ đều xuất hiện. @fig:lvpb-oka cho thấy hai mảnh.

*Các dữ kiện.* Ta muốn có các không điểm của $w - z - 1$ trên $Z_+$, và không có không điểm nào khác. Đặt $U_1 = \Omega \setminus Z_-$ và $f_1 = w - z - 1$, và đặt $U_2 = \Omega \setminus Z_+$ và $f_2 = 1$. Trên $U_1 \cap U_2$, thương $w - z - 1$ không có không điểm. Ta chỉ ra rằng không có nghiệm nào, kể cả với các hàm liên tục.

*Một số vòng quay.* Giả sử có các hàm liên tục $c_1$ và $c_2$. Các hàm $f_i / c_i$ ghép lại thành một hàm liên tục $F \colon \Omega \to \mathbb{C}$. Hàm này chỉ có không điểm trên $Z_+$, và $q = F/(w - z - 1)$ thác triển được thành một hàm liên tục không có không điểm trên $U_1$. Trên hình xuyến $\lvert z \rvert = \lvert w \rvert = 1$, phương trình $w = z + 1$ đúng tại hai điểm: mọi cạnh của tam giác bằng 1, nên $z = e^{\pm 2\pi i/3}$ và $w = e^{\pm \pi i/3}$. Các dấu ở trên cho điểm thuộc $Z_+$.

Với một hàm $h$ trên hình xuyến, gọi $n_h(\theta)$ là số vòng quay quanh 0 của đường cong kín $t \mapsto h(e^{i\theta}, e^{it})$, $0 \le t \le 2\pi$. Theo @lem:lvpb-log trên các hình chữ nhật, đây là một số nguyên phụ thuộc liên tục vào $\theta$, chừng nào $h$ không có không điểm trên đường tròn đó. Vậy số này không đổi trên các khoảng gồm những $\theta$ như vậy.

- Với $h = w - z - 1$, đường cong là một đường tròn đơn vị có tâm $-1 - e^{i\theta}$. Đường cong này đi quanh 0 khi và chỉ khi $\lvert 1 + e^{i\theta} \rvert < 1$. Vậy $n_h = 0$ với $\lvert \theta \rvert < \frac{2\pi}3$ và $n_h = 1$ với $\frac{2\pi}3 < \theta < \frac{4\pi}3$.
- Với $h = q$ và $\theta$ ở gần $\frac{2\pi}3$ thì không có không điểm, nên $n_q$ không đổi ở đó.
- Số vòng quay của một tích là tổng các số vòng quay. Vậy $n_F = n_h + n_q$ tăng thêm 1 khi $\theta$ đi qua $\frac{2\pi}3$.
- Nhưng $F$ chỉ có một không điểm trên hình xuyến. Vậy $n_F$ không đổi trên $\frac{2\pi}3 < \theta < \frac{2\pi}3 + 2\pi$, và có cùng một giá trị ở hai phía của $\frac{2\pi}3$.

Ta gặp mâu thuẫn. @fig:lvpb-torus cho thấy bước nhảy ứng với $h$.
:::

::: figure fig:lvpb-oka {fig=n15-lvpb-oka width=0.95 panels=2}
Tập $w = z + 1$ trong tích của hai hình vành khăn. Bên trái: mặt phẳng $z$ với $A$, các điểm $z \in A$ có $z + 1 \in A$ lập thành hai mảnh được tô, và hai điểm $e^{\pm 2\pi i/3}$. Bên phải: cũng hai mảnh đó trong mặt phẳng $w$, được dời đi 1.
:::

::: figure fig:lvpb-torus {fig=n15-lvpb-torus width=0.95 panels=2}
Bên trái: hình xuyến $z = e^{i\theta}$, $w = e^{it}$ được vẽ thành một hình vuông có các cạnh đối diện dán với nhau. Hai điểm được đánh dấu là các không điểm của $w - z - 1$, và $n$ là số vòng quay trên các đường tròn thẳng đứng. Bên phải: các đường cong $w - z - 1$ với $\theta = \frac{\pi}2$ và $\theta = \frac{5\pi}6$. Chỉ đường cong thứ hai đi quanh 0.
:::

Trên tập $\Omega$ này, bài toán Cousin thứ nhất có nghiệm với mọi dữ kiện. Bài toán thứ hai không có nghiệm với các dữ kiện của ví dụ. Trong Chương 10, trở ngại này trở thành một lớp trong nhóm đối đồng điều $H^2(\Omega, \mathbb{Z})$.

::: check chk:lvpb-cousin-two
1. Trong chứng minh của @thm:lvpb-cousin-two, vì sao áp dụng $\bar\partial$ cho $\beta_i$ thì chưa đủ?
2. Trong @ex:lvpb-oka, hãy lấy cả hai mảnh $Z_+$ và $Z_-$ cùng một lúc. Vì sao bây giờ không có mâu thuẫn?
3. Cho $\Omega = \{ (z, w) : 1 < \lvert z \rvert < 2 \}$ với phủ gồm $U_1 = \{ (z, w) \in \Omega : \lvert z - \frac32 \rvert < \frac14 \}$ và $U_2 = \{ (z, w) \in \Omega : z \ne \frac32 \}$. Cho $f_1 = z - \frac32$ và $f_2 = 1$. Hãy đưa ra một nghiệm.
:::
