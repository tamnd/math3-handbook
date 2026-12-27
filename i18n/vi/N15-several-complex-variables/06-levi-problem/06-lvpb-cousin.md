---
title: "Giá trị trên một siêu phẳng, các cực điểm, và giá trị tại các điểm"
source: content/N15-several-complex-variables/06-levi-problem/06-lvpb-cousin.md
source_hash: "14a16559"
translator: agent
reviewed_by: ""
---

Đối với ba kết quả đầu tiên của mục này, ta không cần cận nào. Ta chỉ cần phương trình có nghiệm.

::: definition def:lvpb-condition-d (Điều kiện (D)) {lean="none: thư viện không có định nghĩa này"}
Một tập mở $\Omega \subseteq \mathbb{C}^n$ thỏa mãn *điều kiện (D)* nếu mỗi dạng $f$ kiểu $(0, 1)$ trên $\Omega$ có hệ số trơn và $\bar\partial f = 0$ đều là $\bar\partial u$ với một hàm $u \in C^\infty(\Omega)$ nào đó.
:::

Theo phần 2 của @thm:dbar-smooth, mỗi miền giả lồi $\Omega$ thỏa mãn (D). Một ánh xạ song chỉnh hình chuyển (D) từ tập này sang tập kia, vì theo phần 3 của @prop:hsev-dbar, phép kéo lùi giao hoán với $\bar\partial$.

## Thác triển từ một siêu phẳng

Viết $z = (z', z_n)$ với $z' \in \mathbb{C}^{n-1}$. *Lát cắt* của $\Omega$ là tập mở $\omega = \{ z' \in \mathbb{C}^{n-1} : (z', 0) \in \Omega \}$. Tập này có thể rỗng, và không nhất thiết liên thông khi $\Omega$ liên thông.

::: theorem thm:lvpb-hyperplane (Thác triển từ một siêu phẳng) {lean="none: thư viện không có định lý này"}
Cho $n \ge 2$, cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở thỏa mãn (D), chẳng hạn một miền giả lồi, và đặt $\omega = \{ z' \in \mathbb{C}^{n-1} : (z', 0) \in \Omega \}$. Khi đó với mỗi $f \in \mathcal{O}(\omega)$ có $F \in \mathcal{O}(\Omega)$ với $F(z', 0) = f(z')$ với mọi $z' \in \omega$.
:::

Hàm $f(z')$, không phụ thuộc vào $z_n$, đã là một thác triển, nhưng chỉ tại các điểm ở phía trên và phía dưới lát cắt. Ta nhân hàm này với một hàm cắt và hiệu chỉnh bằng một số hạng có thừa số $z_n$.

::: proof
*Hai tập đóng.* Đặt $E_1 = \Omega \cap \{ z_n = 0 \}$ và $E_2 = \{ z \in \Omega : z' \notin \omega \}$. Tập thứ nhất đóng trong $\Omega$. Tập thứ hai cũng đóng trong $\Omega$, vì đó là nghịch ảnh của tập đóng $\mathbb{C}^n \setminus \Omega$ qua ánh xạ liên tục $z \mapsto (z', 0)$. Một điểm của $E_1$ có $z' \in \omega$, nên $E_1 \cap E_2 = \emptyset$.

*Hàm cắt.* Các tập mở $\Omega \setminus E_2$ và $\Omega \setminus E_1$ phủ $\Omega$. Cho $\chi$ và $1 - \chi$ là một phân hoạch đơn vị trơn có giá lần lượt là tập con của hai tập này, theo @thm:pou-partition-exists. Khi đó $\chi = 1$ ở gần $E_1$ và $\chi = 0$ ở gần $E_2$. Vậy $\chi(z) f(z')$, được thác triển bằng 0 lên $E_2$, là một hàm trơn trên $\Omega$.

*Sai số.* Đặt
$$ g(z) = \frac{f(z')}{z_n} \, \bar\partial\chi(z) , $$ {#eq:lvpb-hyperplane}
và $g = 0$ ở gần $E_1$ và ở gần $E_2$. Đây là một dạng trơn trên toàn bộ $\Omega$: thừa số $1/z_n$ không gây hại gì, vì $\bar\partial\chi = 0$ ở gần $E_1$. Ở ngoài $E_1 \cup E_2$ ta có $g = \bar\partial(\chi f / z_n)$, nên $\bar\partial g = 0$. Theo (D), có $u \in C^\infty(\Omega)$ với $\bar\partial u = g$. Đặt
$$ F(z) = \chi(z) f(z') - z_n u(z) . $$
Khi đó $\bar\partial F = f \, \bar\partial\chi - z_n g = 0$, nên $F \in \mathcal{O}(\Omega)$. Với $z_n = 0$ ta có $\chi = 1$ và $F(z', 0) = f(z')$.
:::

Định lý không cho cận nào của $F$. Chương 12 tìm một thác triển có cận $L^2$.

::: example ex:lvpb-slice (Một lát cắt không có thác triển)
Cho $H$ là hình Hartogs @eq:dhol-figure, tức là tập mọi $(z, w) \in \Delta^2$ có $\lvert z \rvert < a$ hoặc $\lvert w \rvert > b$. Lát cắt của $H$ ứng với $w = 0$ là đĩa $\lvert z \rvert < a$. Hàm $f(z) = \frac{1}{z - a}$ chỉnh hình trên lát cắt. Giả sử có $F \in \mathcal{O}(H)$ thỏa mãn $F(z, 0) = f(z)$. Theo @thm:hart-figure, $F$ thác triển được lên $\Delta^2$, nên $F(z, 0)$ bị chặn ở gần $z = a$. Nhưng $f$ không bị chặn ở đó. Vậy $f$ không có thác triển, và $H$ không thỏa mãn (D). @fig:lvpb-slice cho thấy lát cắt này.
:::

::: figure fig:lvpb-slice {fig=n15-lvpb-slice width=0.95 panels=2}
Bên trái: hình Hartogs với $a = 0.4$ và $b = 0.6$ trong mặt phẳng của $\lvert z \rvert$ và $\lvert w \rvert$. Lát cắt $w = 0$ là đoạn thẳng đậm, và đoạn này kết thúc tại một điểm $(a, 0)$ không thuộc $H$. Bên phải: chứng minh của @prop:lvpb-converse. Đoạn thẳng từ $v$ đến $p$ ra khỏi $\Omega$ tại $q$. Hàm trên đường thẳng qua $v$ và $q$ có cực điểm tại $q$.
:::

Lập luận của ví dụ dùng được cho mỗi tập mở không là miền chỉnh hình. Đây là chiều đảo mà ta đã nhắc đến trong Mục 6.4.

::: proposition prop:lvpb-converse (Từ phương trình đến miền) {lean="none: thư viện không có mệnh đề này"}
Cho $\Omega \subseteq \mathbb{C}^2$ là tập mở thỏa mãn (D). Khi đó $\Omega$ là một miền chỉnh hình.
:::

::: proof
Giả sử $\Omega$ không là miền chỉnh hình. Khi đó có $V$ và $W$ như trong @def:dhol-domain sao cho với mỗi $f \in \mathcal{O}(\Omega)$ có $g \in \mathcal{O}(V)$ với $g = f$ trên $W$. Gọi $C$ là một thành phần liên thông của $V \cap \Omega$ có giao khác rỗng với $W$. Theo @lem:dhol-boundary, $g = f$ trên $C$, và có một điểm $p \in V \cap \partial C$ với $p \notin \Omega$.

*Một đường thẳng có một cực điểm.* Cho $B \subseteq V$ là một hình cầu có tâm $p$, và chọn $v \in B \cap C$. Trên đoạn thẳng từ $v$ đến $p$, gọi $q$ là điểm đầu tiên không thuộc $\Omega$. Điểm này tồn tại, vì phần bù của $\Omega$ đóng và chứa $p$, và $q \ne v$. Đoạn thẳng từ $v$ đến $q$ bỏ đi điểm $q$ là tập con của $B \cap \Omega \subseteq V \cap \Omega$. Đoạn này liên thông và chứa $v \in C$, nên là tập con của $C$.

*Hàm số.* Sau một phép đổi tọa độ affine, ta có $q = (0, 0)$, và đường thẳng phức qua $v$ và $q$ là $\{ w = 0 \}$. Điều kiện (D) vẫn đúng. Lát cắt $\omega$ không chứa 0. Vậy $\frac1z$ chỉnh hình trên $\omega$, và theo @thm:lvpb-hyperplane có $F \in \mathcal{O}(\Omega)$ với $F(z, 0) = \frac1z$. Cho $g \in \mathcal{O}(V)$ là hàm có $g = F$ trên $W$, và do đó cả trên $C$. Vì $q \in V$, hàm $g$ bị chặn ở gần $q$. Nhưng trên đoạn thẳng, là một tập con của $C$, ta có $g = F = \frac1z$, và hàm này dần tới $\infty$ tại $q$. Ta gặp mâu thuẫn.
:::

Vậy đối với các tập mở trong $\mathbb{C}^2$, điều kiện (D) tương đương với tính giả lồi. Với $n \ge 3$ điều này sai. @exr:lvpb-three chỉ ra điều đó cho $\mathbb{C}^3 \setminus \{ (0, 0, 0) \}$, và @exr:lvpb-converse-n có một điều kiện đủ cho mỗi $n$.

## Bài toán Cousin thứ nhất

Trong trường hợp một biến, ta có thể cho trước các cực điểm của một hàm cùng với các phần chính. Trong trường hợp nhiều biến, các cực điểm không cô lập, và phần chính không phải là một tổng hữu hạn. Vậy ở gần mỗi điểm ta cho trước chính hàm đó, sai khác một hàm chỉnh hình.

Một *hàm phân hình* trên một tập mở $U \subseteq \mathbb{C}^n$ được cho ở gần mỗi điểm dưới dạng một thương $g/h$ của hai hàm chỉnh hình, trong đó $h$ không đồng nhất bằng 0 trên bất kỳ tập mở khác rỗng nào. Hai thương $g/h$ và $g_1/h_1$ là như nhau nếu $g h_1 = g_1 h$.

::: definition def:lvpb-cousin-one (Bài toán Cousin thứ nhất) {lean="none: thư viện không có định nghĩa này"}
Cho $(U_i)$ là một phủ mở của tập mở $\Omega \subseteq \mathbb{C}^n$. Cho $m_i$ là các hàm phân hình trên $U_i$ sao cho $m_i - m_j$ chỉnh hình trên $U_i \cap U_j$ với mọi $i, j$. **Bài toán Cousin thứ nhất** với các dữ kiện này yêu cầu tìm một hàm phân hình $m$ trên $\Omega$ sao cho $m - m_i$ chỉnh hình trên $U_i$ với mọi $i$.
:::

::: theorem thm:lvpb-cousin-one (Bài toán Cousin thứ nhất) {lean="none: thư viện không có định lý này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở thỏa mãn (D), chẳng hạn một miền giả lồi. Khi đó mỗi bài toán Cousin thứ nhất trên $\Omega$ đều có nghiệm.
:::

::: proof
Đặt $g_{ij} = m_i - m_j \in \mathcal{O}(U_i \cap U_j)$. Khi đó $g_{ii} = 0$, và trên $U_i \cap U_j \cap U_k$, như trong @fig:lvpb-cover, ta có
$$ g_{ij} + g_{jk} + g_{ki} = 0 , \qquad g_{ij} = - g_{ji} . $$ {#eq:lvpb-cocycle}
Ta tìm các hàm chỉnh hình $a_i$ trên $U_i$ với $a_i - a_j = g_{ij}$. Khi đó $m_i - a_i = m_j - a_j$ trên $U_i \cap U_j$, và các hàm này ghép lại thành nghiệm $m$.

*Nghiệm trơn.* Cho $(\phi_k)$ là một phân hoạch đơn vị trơn mà giá của $\phi_k$ là tập con của $U_k$, theo @thm:pou-partition-exists. Trên $U_i$, đặt
$$ h_i = \sum_k \phi_k \, g_{ik} , $$ {#eq:lvpb-split}
trong đó $\phi_k g_{ik}$ bằng 0 tại các điểm của $U_i$ ở ngoài giá của $\phi_k$. Tổng này hữu hạn địa phương, nên $h_i \in C^\infty(U_i)$. Theo @eq:lvpb-cocycle, $g_{ik} - g_{jk} = g_{ij}$, và do đó $h_i - h_j = \sum_k \phi_k g_{ij} = g_{ij}$ trên $U_i \cap U_j$.

*Nghiệm chỉnh hình.* Vì $g_{ij}$ chỉnh hình, $\bar\partial h_i = \bar\partial h_j$ trên $U_i \cap U_j$. Vậy có một dạng trơn chung $f$ trên $\Omega$ với $f = \bar\partial h_i$ trên mỗi $U_i$, và $\bar\partial f = 0$. Cho $u \in C^\infty(\Omega)$ với $\bar\partial u = f$, và đặt $a_i = h_i - u$. Khi đó $a_i \in \mathcal{O}(U_i)$ và $a_i - a_j = h_i - h_j = g_{ij}$.
:::

::: figure fig:lvpb-cover {fig=n15-lvpb-cover width=0.95 panels=2}
Bên trái: ba tập của một phủ. Trên mỗi phần giao của hai tập có một hiệu chỉnh hình, và trên phần giao của cả ba tập, ba hiệu này có tổng bằng 0. Bên phải: các hàm trơn $h_1$ và $h_2$ ứng với hai khoảng và hiệu $g_{12} = 1$. Hàm $\phi_1$ đi từ 1 đến 0 bên trong phần giao.
:::

Các hàm trơn $h_i$ có những hiệu đúng như yêu cầu, và chúng tồn tại trên mỗi tập mở. Chỉ bước cuối cùng dùng (D).

::: example ex:lvpb-cousin-fails (Hai dữ kiện trên không gian bỏ đi một điểm)
Cho $\Omega = \mathbb{C}^2 \setminus \{ (0, 0) \}$, $U_1 = \{ z \ne 0 \}$ và $U_2 = \{ w \ne 0 \}$, với $m_1 = \frac{1}{zw}$ và $m_2 = 0$. Hiệu $g_{12} = \frac{1}{zw}$ chỉnh hình trên $U_1 \cap U_2$.

*Chứng minh trong trường hợp này.* Đặt $N = \lvert z \rvert^2 + \lvert w \rvert^2$. Thay cho một phân hoạch đơn vị, ta lấy $\phi_1 = \lvert z \rvert^2 / N$ và $\phi_2 = \lvert w \rvert^2 / N$. Khi đó $h_1 = \frac{\bar w}{zN}$ và $h_2 = - \frac{\bar z}{wN}$. Theo @eq:hart-first và @eq:hart-second, cả hai hàm có cùng một ảnh qua $\bar\partial$, đó là dạng ở @eq:hart-form. Theo @prop:hart-punctured, dạng này không phải là $\bar\partial u$ trên $\Omega$.

*Không có nghiệm.* Vậy chứng minh dừng lại ở đây, và thật ra bài toán không có nghiệm. Giả sử $a_1 - a_2 = \frac{1}{zw}$ với $a_i \in \mathcal{O}(U_i)$. Tập $U_1$ chứa những điểm có $w = 0$. Theo phần 2 của @thm:hart-laurent, chuỗi Laurent của $a_1$ không có lũy thừa âm của $w$. Chuỗi của $a_2$ không có lũy thừa âm của $z$. Vậy hệ số của $z^{-1} w^{-1}$ trong $a_1 - a_2$ bằng 0 chứ không phải 1.
:::

## Giá trị tại các điểm

Bài toán cuối cùng của mục này lại cần đến trọng, lần này là trọng có cực điểm. Một cực điểm có cấp $n + k$ buộc mọi đạo hàm đến cấp $k$ bằng 0.

::: lemma lem:lvpb-jet (Các không điểm cấp cao hơn do trọng tạo ra) {lean="none: thư viện không có bổ đề này"}
Cho $k \ge 0$ là số nguyên, và cho $u$ là hàm chỉnh hình trên một lân cận $U$ của $a \in \mathbb{C}^n$ với
$$ \int_U \lvert u \rvert^2 \, \lvert z - a \rvert^{-2(n + k)} \, d\lambda < \infty . $$ {#eq:lvpb-jet}
Khi đó mọi đạo hàm $\partial^\nu u(a)$ với $\lvert \nu \rvert \le k$ đều bằng 0.
:::

::: proof
Ta có thể lấy $a = 0$. Cho $B$ là một hình cầu có tâm 0 và bán kính $r$ mà bao đóng là tập con của một đa đĩa $P$ có tâm 0 và $\overline P \subset U$. Theo @thm:hsev-taylor, $u = \sum_j P_j$ trên $P$, trong đó $P_j$ là phần bậc $j$ của chuỗi Taylor. Chuỗi này hội tụ đều trên $\overline B$.

*Tính trực giao.* Cho $0 < \varrho \le r$ và gọi $S_\varrho$ là mặt cầu bán kính $\varrho$ với độ đo mặt $\sigma$. Ánh xạ $z \mapsto e^{i\theta} z$ bảo toàn $\sigma$. Ánh xạ này nhân $P_j \overline{P_l}$ với $e^{i(j - l)\theta}$. Vậy $\int_{S_\varrho} P_j \overline{P_l} \, d\sigma = 0$ với $j \ne l$. Sự hội tụ đều cho phép ta lấy tích phân từng số hạng, và
$$ \int_{S_\varrho} \lvert u \rvert^2 \, d\sigma = \sum_{j=0}^\infty \int_{S_\varrho} \lvert P_j \rvert^2 \, d\sigma = \sum_{j=0}^\infty c_j \, \varrho^{2j + 2n - 1} , \qquad c_j = \int_{S_1} \lvert P_j \rvert^2 \, d\sigma . $$

*Tích phân.* Mọi số hạng đều $\ge 0$, nên theo @thm:mct-monotone ta có thể đổi thứ tự của tổng và tích phân theo $\varrho$. Trong tọa độ cực, theo @thm:cvar-polar,
$$ \int_B \lvert u \rvert^2 \lvert z \rvert^{-2(n + k)} \, d\lambda = \sum_{j=0}^\infty c_j \int_0^r \varrho^{2j - 2k - 1} \, d\varrho . $$ {#eq:lvpb-jet-sum}
Với $j \le k$, tích phân ở vế phải bằng $\infty$. Vậy $c_j = 0$ với các $j$ này. Khi đó $P_j = 0$ trên $S_1$, và vì $P_j$ thuần nhất nên $P_j = 0$.
:::

Với $k = 0$, đây là @lem:dbar-vanish cho $u$ chỉnh hình.

::: theorem thm:lvpb-interpolation (Giá trị và đạo hàm tại các điểm) {lean="none: thư viện không có định lý này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là miền giả lồi. Cho $\{ a_j : j \in J \} \subset \Omega$ là một tập gồm các điểm phân biệt, không có điểm giới hạn trong $\Omega$. Với mỗi $j$, cho $k_j \ge 0$ là số nguyên và $P_j$ là đa thức có bậc không quá $k_j$. Khi đó có $F \in \mathcal{O}(\Omega)$ với
$$ \partial^\nu F(a_j) = \partial^\nu P_j(a_j) \qquad \text{với mọi } j \in J \text{ và mọi } \nu \text{ có } \lvert \nu \rvert \le k_j . $$ {#eq:lvpb-interpolation}
:::

Các số $k_j$ có thể không bị chặn. Với $k_j = 0$, ta chỉ cho trước các giá trị.

::: proof
Ta hiệu chỉnh một nghiệm trơn, với một trọng có cực điểm đúng cấp tại mỗi $a_j$.

**Bước 1: các hình cầu nhỏ.** Gọi $4 r_j$ là số nhỏ nhất trong các số sau: số 1, khoảng cách từ $a_j$ đến các điểm còn lại, và khoảng cách từ $a_j$ đến $\mathbb{C}^n \setminus \Omega$. Khi đó $r_j > 0$. Các hình cầu đóng $B_j$ có tâm $a_j$ và bán kính $r_j$ là tập con của $\Omega$ và rời nhau. Mỗi tập compact $K \subset \Omega$ chỉ cắt hữu hạn hình cầu trong số đó. Nếu không, có vô hạn điểm $a_j$ có khoảng cách đến $K$ không quá $r_j \le 1$, và các điểm này có một điểm giới hạn $a \in \mathbb{C}^n$. Theo giả thiết, $a \notin \Omega$. Vậy $r_j \to 0$ dọc theo một dãy có $a_j \to a$, và khi đó $a \in K$, mâu thuẫn.

**Bước 2: một nghiệm trơn.** Cho $\theta_j$ là hàm trơn có giá compact trong phần trong của $B_j$, với $0 \le \theta_j \le 1$ và $\theta_j = 1$ ở gần $a_j$. Khi đó $G = \sum_j \theta_j P_j$ trơn trên $\Omega$ và thỏa mãn @eq:lvpb-interpolation. Dạng $g = \bar\partial G$ đóng, và bằng 0 ở gần mỗi $a_j$.

**Bước 3: trọng.** Đặt
$$ \psi(z) = \sum_j 2 (n + k_j) \, \theta_j(z) \log \lvert z - a_j \rvert . $$ {#eq:lvpb-poles}
Hàm này trơn ở ngoài các điểm $a_j$, và ở gần $a_j$ hàm này bằng $2(n + k_j) \log \lvert z - a_j \rvert$. Dạng Levi của $\psi$ là $\ge 0$ ở gần các điểm $a_j$, trừ tại chính các điểm đó. Ở ngoài các lân cận này, dạng Levi là $\ge -M(z) \lvert w \rvert^2$ với một hàm liên tục $M \ge 0$. Gọi $p$ là hàm của @thm:plsh-exhaustion ứng với $K = \emptyset$. Hàm này có giá trị nhỏ nhất. Như trong bước 2 của chứng minh @thm:dbar-hormander, ta chọn $\chi$ lồi, tăng và trơn, và tăng nhanh đến mức
$$ \chi'(p) \, L_p(z; w) \ge M \lvert w \rvert^2 \qquad \text{và} \qquad \int_\Omega \lvert g \rvert^2 e^{-\psi - \chi(p)} \, d\lambda < \infty . $$ {#eq:lvpb-fast}
Điều này làm được, vì $M$, $\lvert g \rvert^2 e^{-\psi}$ và nghịch đảo của giá trị riêng nhỏ nhất của $L_p$ bị chặn trên mỗi tập compact $\{ p \le m \}$. Hàm $\varphi = \psi + \chi(p)$ đa điều hòa dưới trên $\Omega$: ở ngoài các điểm $a_j$ là nhờ dạng Levi của nó, và ở gần $a_j$ là vì đó là tổng của hai hàm đa điều hòa dưới.

**Bước 4: hiệu chỉnh.** Theo phần 3 của @thm:dbar-smooth, có $u \in C^\infty(\Omega)$ với $\bar\partial u = g$ và có tích phân của $\lvert u \rvert^2 e^{-\varphi} (1 + \lvert z \rvert^2)^{-2}$ hữu hạn. Ở gần $a_j$ ta có $g = 0$, nên $u$ chỉnh hình ở đó. Thừa số nhân với $\lvert u \rvert^2$ ít nhất bằng một hằng số dương nhân với $\lvert z - a_j \rvert^{-2(n + k_j)}$. Theo @lem:lvpb-jet, các đạo hàm của $u$ có cấp không quá $k_j$ bằng 0 tại $a_j$. Vậy $F = G - u$ chỉnh hình và có các đạo hàm đúng như yêu cầu.
:::

::: example ex:lvpb-growth (Tăng nhanh dọc theo một dãy)
Các điểm $(m, 0) \in \mathbb{C}^2$, $m = 0, 1, 2, \ldots$, không có điểm giới hạn. Vậy có một hàm nguyên $F$ trên $\mathbb{C}^2$ với $F(m, 0) = m!$ với mọi $m$. Một hàm như vậy là
$$ F(z, w) = \frac{\sin \pi z}{\pi} \biggl( \frac1z + \sum_{m=1}^\infty \frac{(-1)^m \, m!}{z - m} \Bigl( \frac zm \Bigr)^{2m} \biggr) . $$ {#eq:lvpb-factorial}
Trên một đĩa $\lvert z \rvert \le R$, thừa số $m! \, \lvert z/m \rvert^{2m} \le (R^2/m)^m$ làm cho chuỗi hội tụ. Các cực điểm tại các số nguyên $m \ge 0$ bị khử bởi các không điểm của hàm sin, và ở gần $z = m$ ta có $\frac1\pi \sin \pi z \approx (-1)^m (z - m)$. Vậy $F(m, w) = m!$. Giữa các số nguyên, hàm này không phải là $\int_0^\infty t^z e^{-t} \, dt$: ta có $F(\frac12, w) \approx 0.794$, nhưng với $z = \frac12$ thì tích phân là $\frac12 \sqrt\pi \approx 0.886$.
:::

Định lý cho ta một chứng minh thứ hai rằng $\Omega$ lồi chỉnh hình. Nếu $\hat K_\Omega$ không compact thì bao này chứa một dãy không có điểm giới hạn trong $\Omega$. Một hàm có giá trị $j$ tại điểm thứ $j$ không bị chặn trên bao, nhưng bị chặn trên $K$.

::: check chk:lvpb-cousin
1. Trong chứng minh của @thm:lvpb-hyperplane, vì sao chỉ có $\chi = 1$ trên $E_1$ thì chưa đủ? Ta cần $\chi = 1$ ở gần $E_1$ tại chỗ nào?
2. Cho $\Omega = \mathbb{C}$. Khi đó @thm:lvpb-cousin-one là định lý nào về hàm một biến? Làm thế nào để có phủ từ một danh sách các cực điểm và các phần chính?
3. Cho $n = 2$ và $k = 1$. Với hàm nào trong các hàm $u = z$, $u = zw$, $u = w^2$, $u = z + w^3$ thì tích phân @eq:lvpb-jet ở gần 0 hữu hạn?
4. Trong bước 3 của chứng minh @thm:lvpb-interpolation, vì sao tích phân của $\lvert g \rvert^2 e^{-\psi}$ trên một tập compact hội tụ mặc dù $e^{-\psi}$ có các cực điểm?
:::
