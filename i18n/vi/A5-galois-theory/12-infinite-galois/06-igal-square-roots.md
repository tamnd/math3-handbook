---
title: Căn bậc hai của mọi số nguyên tố
source: content/A5-galois-theory/12-infinite-galois/06-igal-square-roots.md
source_hash: "e2f8b5bc"
translator: agent
reviewed_by: ""
---

Ví dụ cuối cùng cho thấy các nhóm con đóng có thể khác xa tập mọi nhóm con đến mức nào. Ghép thêm vào $\mathbb{Q}$ căn bậc hai của mọi số nguyên tố. Nhóm Galois là tích của đếm được bản sao của $\mathbb{Z}/2$. Nó chỉ có đếm được nhóm con đóng có chỉ số 2, mỗi nhóm con ứng với một trường bậc hai, nhưng có tất cả không đếm được nhóm con có chỉ số 2.

## Nhóm các dấu

Gọi $p_1 = 2, p_2 = 3, p_3 = 5, \dots$ là các số nguyên tố, đặt $L_n = \mathbb{Q}(\sqrt{p_1}, \dots, \sqrt{p_n})$, và đặt $L = \bigcup_n L_n$. Mỗi $L_n$ là trường phân rã của đa thức tách được $(x^2 - p_1)\cdots(x^2 - p_n)$, nên $L/\mathbb{Q}$ là Galois. Với một số $d = p_{i_1}\cdots p_{i_r}$ không có ước chính phương, viết $\sqrt d = \sqrt{p_{i_1}}\cdots\sqrt{p_{i_r}}$.

::: proposition prop:igal-square-roots (Căn bậc hai của các số nguyên tố) {lean="none: phát biểu nói về trường sinh bởi căn bậc hai của mọi số nguyên tố, và phép tính được để lại cho một lượt sau"}
1. $[L_n : \mathbb{Q}] = 2^n$, và $\operatorname{Gal}(L_n/\mathbb{Q}) \cong (\mathbb{Z}/2)^n$. Một tự đẳng cấu được cho bởi các dấu $\varepsilon_i = \pm 1$ với $\sqrt{p_i} \mapsto \varepsilon_i\sqrt{p_i}$, và mỗi cách chọn dấu đều xảy ra.
2. $\operatorname{Gal}(L/\mathbb{Q})$ là nhóm mọi dãy dấu $\varepsilon = (\varepsilon_1, \varepsilon_2, \dots)$, nhân theo từng số hạng. Nó không đếm được.
3. Các trường con bậc hai của $L$ là các trường $\mathbb{Q}(\sqrt d)$ với $d > 1$ không có ước chính phương, và có đếm được các trường như vậy. Trường $\mathbb{Q}(\sqrt d)$ là trường cố định của $H_d = \{\varepsilon : \chi_d(\varepsilon) = 1\}$, trong đó $\chi_d(\varepsilon) = \prod_{p_i \mid d} \varepsilon_i$.
:::

::: proof
1. Quy nạp theo $n$, bắt đầu từ $L_0 = \mathbb{Q}$. Giả sử phần 1 đúng với $n$, và đặt $G_n = \operatorname{Gal}(L_n/\mathbb{Q})$. $2^n$ số $\sqrt d$ với $d \mid p_1\cdots p_n$ sinh ra $L_n$ trên $\mathbb{Q}$, theo công thức tháp. Vậy chúng tạo thành một cơ sở. Mỗi $\varepsilon \in G_n$ gửi $\sqrt d$ tới $\chi_d(\varepsilon)\sqrt d$.

Giả sử $\sqrt{q} \in L_n$, với $q = p_{n+1}$. Mỗi $\varepsilon$ gửi $\sqrt q$ tới một nghiệm của $x^2 - q$, nên $\varepsilon(\sqrt q) = \chi(\varepsilon)\sqrt q$ với $\chi(\varepsilon) = \pm 1$. Viết $\sqrt q = \sum_d c_d\sqrt d$ với $c_d \in \mathbb{Q}$. Áp dụng $\varepsilon$ và so sánh các hệ số, ta được $c_d\chi_d(\varepsilon) = c_d\chi(\varepsilon)$ với mọi $\varepsilon$. Các $\chi_d$ là các hàm phân biệt trên $G_n$, nên $c_d \neq 0$ với nhiều nhất một $d$. Khi đó $\sqrt q = c\sqrt d$ và $q = c^2 d$. Số nguyên tố $q$ chia hết vế trái đúng một lần và chia hết vế phải một số chẵn lần, mâu thuẫn. Vậy $[L_{n+1} : L_n] = 2$, và $L_{n+1}$ có bậc $2^{n+1}$. Nó là Galois, nên nó có $2^{n+1}$ tự đẳng cấu. Mỗi tự đẳng cấu được xác định bởi các dấu của nó, và có $2^{n+1}$ vectơ dấu, nên mỗi vectơ đều xảy ra.

2. Mỗi mở rộng con hữu hạn của $L$ nằm trong một $L_n$ nào đó. Vậy, như trong chứng minh của @thm:igal-cyclotomic, @thm:igal-galois-limit biến một tự đẳng cấu thành một họ tương thích các vectơ dấu có độ dài $n = 1, 2, \dots$. Đó là một dãy dấu vô hạn duy nhất. Các dãy 0-1 không đếm được (@thm:cantor-diagonal).

3. Một trường con bậc hai $F = \mathbb{Q}(\alpha)$ nằm trong một $L_n$ nào đó, vì $\alpha$ nằm trong đó. Nhóm $\operatorname{Gal}(L_n/F)$ của nó có chỉ số 2 trong $G_n$, là hạt nhân của một đồng cấu không tầm thường $G_n \to \{\pm 1\}$. Các đồng cấu đó là $2^n - 1$ hàm $\chi_d$ với $1 < d \mid p_1\cdots p_n$. Hạt nhân của $\chi_d$ cố định $\sqrt d$, nên $F = \mathbb{Q}(\sqrt d)$. Trường cố định của $H_d$ trong $L$ suy ra từ phần 2 của @thm:igal-fundamental.
:::

Chẳng hạn, vectơ dấu đổi dấu $\sqrt 2$ và $\sqrt 3$ và cố định các $\sqrt{p_i}$ khác thì cố định $\sqrt 6$ và $\sqrt{30}$, và đổi dấu $\sqrt{10}$ và $\sqrt{15}$. @fig:igal-quadratic-lattice cho thấy bảy trường con bậc hai của $L_3 = \mathbb{Q}(\sqrt 2, \sqrt 3, \sqrt 5)$, mỗi trường với nhóm con $H_d$ của nó.

::: figure fig:igal-quadratic-lattice {fig=a5-igal-quadratic-lattice width=0.95}
Bảy trường con bậc hai $\mathbb{Q}(\sqrt d)$ của $\mathbb{Q}(\sqrt 2, \sqrt 3, \sqrt 5)$, với $d = 2, 3, 5, 6, 10, 15, 30$. Mỗi ô cho một trường và điều kiện trên các dấu $(\varepsilon_1, \varepsilon_2, \varepsilon_3)$ của $\sqrt 2, \sqrt 3, \sqrt 5$ xác định nhóm con chỉ số 2 của nó. Các cạnh đi ra từ $\mathbb{Q}$ có bậc 2 và các cạnh đi lên đỉnh có bậc 4. Trong $L$, cùng các điều kiện đó xác định các nhóm con đóng $H_d$ có chỉ số 2.
:::

## Các nhóm con chỉ số 2 không đóng

Viết nhóm $G = \operatorname{Gal}(L/\mathbb{Q})$ theo lối cộng, với $0$ thay cho $+1$ và $1$ thay cho $-1$. Khi đó $G = \mathbb{F}_2^{\mathbb{N}}$, một không gian vectơ trên $\mathbb{F}_2$. Một nhóm con chỉ số 2 là hạt nhân của một ánh xạ tuyến tính khác không $G \to \mathbb{F}_2$, và ánh xạ được xác định bởi hạt nhân của nó.

::: proposition prop:igal-index-two (Các nhóm con chỉ số 2) {lean="none: phát biểu cần trường sinh bởi căn bậc hai của mọi số nguyên tố và một phép đếm các nhóm con chỉ số 2 của nó, và được để lại cho một lượt sau"}
1. Các nhóm con đóng chỉ số 2 của $G$ là các $H_d$, và có đếm được các nhóm con như vậy.
2. Có không đếm được nhóm con chỉ số 2. Trừ một số đếm được, tất cả chúng đều không đóng, và mỗi nhóm con như vậy trù mật, với trường cố định $\mathbb{Q}$.
:::

::: proof
1. Một nhóm con đóng chỉ số 2 là mở theo @prop:igal-closed-open. Trường cố định của nó có bậc 2 theo phần 3 của @thm:igal-fundamental, nên nó là một $\mathbb{Q}(\sqrt d)$ nào đó, và nhóm con là $H_d$.

2. Bao đóng của một nhóm con $H$ chỉ số 2 là một nhóm con chứa $H$, nên nó là $H$ hoặc $G$. Nếu $H$ không đóng thì nó trù mật, và $\operatorname{Gal}(L/L^H) = G$ theo phần 1 của @thm:igal-fundamental. Khi đó $L^H = L^G = \mathbb{Q}$ theo phần 2. Ta còn phải tìm không đếm được nhóm con $H$ như vậy.

Gọi $W \subseteq G$ là tập các dãy có hữu hạn số 1. Nó là một không gian con đếm được, vì mỗi phần tử là một tập hữu hạn các chỉ số. Không gian $V = G/W$ không đếm được, vì $G$ không đếm được và mỗi lớp kề của $W$ đếm được (@prop:card-countable-union). Theo @thm:fld-basis-exists, $V$ có một cơ sở $B$. Cơ sở này vô hạn, vì một $B$ hữu hạn sẽ làm cho $V$ hữu hạn.

Với mỗi $S \subseteq B$ khác rỗng, có đúng một ánh xạ tuyến tính $f_S \colon V \to \mathbb{F}_2$ với $f_S(b) = 1$ khi $b \in S$ và $f_S(b) = 0$ khi $b \notin S$. Gọi $H_S$ là hạt nhân của $G \to V \to \mathbb{F}_2$. Các $S$ khác nhau cho các ánh xạ khác nhau, và do đó cho các nhóm con chỉ số 2 khác nhau. Theo định lý Cantor (@thm:cantor-power-set), có không đếm được tập $S$.

Mỗi $H_S$ chứa $W$. Mọi $\varepsilon \in G$ trùng trên $L_n$ với một phần tử của $W$: cắt dãy của nó sau $n$ số hạng. Vậy $W$ trù mật, và $\overline{H_S} = G \neq H_S$. Vậy không có $H_S$ nào đóng, và các $H_S$ là không đếm được nhóm con trù mật có chỉ số 2.
:::

Vậy tương ứng ngây thơ hỏng theo hai cách. Nhiều nhóm con có cùng trường cố định $\mathbb{Q}$. Và một nhóm con có chỉ số hữu hạn không nhất thiết có trường cố định cùng bậc. Chứng minh không gọi tên một $H_S$ cụ thể nào. Nó chọn một cơ sở của một không gian không đếm được, và việc chọn đó dựa vào bổ đề Zorn (@thm:fld-zorn).

::: check chk:igal-square-roots
1. Số nào trong các số $\sqrt 6$, $\sqrt{10}$, $\sqrt{15}$ và $\sqrt{30}$ được cố định bởi dãy dấu $(-1, -1, +1, +1, \dots)$?
2. $\mathbb{Q}(\sqrt 2, \sqrt 3, \sqrt 5, \sqrt 7)$ có bao nhiêu trường con bậc hai?
3. Vì sao nhóm con $W$ gồm các dãy chỉ đổi dấu hữu hạn lần không đóng trong $G$?
:::
