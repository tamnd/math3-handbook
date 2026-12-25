---
title: "Độ đo Haar trái"
source: content/G12-lie-groups/05-haar-measure/02-lhaa-existence.md
source_hash: "0dac4e95"
translator: agent
reviewed_by: ""
---

Trong chương này, $G$ là một nhóm Lie có số chiều $n$ với đại số Lie $\mathfrak{g}$. Nó có một cơ sở đếm được, như mỗi đa tạp trong G4, nhưng nó có thể có vô hạn thành phần. Mỗi tập mở của $G$ là một hợp đếm được của các tập compact. Vậy một độ đo Borel trên $G$ hữu hạn trên các tập compact là một [[radon-measure|độ đo Radon]] theo @thm:rmk-regular, và nó σ-hữu hạn, như định lý Fubini đòi hỏi.

Với $g \in G$ và $A \subseteq G$, cho $gA = \{ ga : a \in A \}$ và $Ag = \{ ag : a \in A \}$.

::: definition def:lhaa-left-haar (Độ đo Haar trái và phải)
Một **độ đo Haar trái** trên $G$ là một độ đo Radon $\mu \ne 0$ trên $G$ với $\mu(gA) = \mu(A)$ với mọi $g \in G$ và mọi tập Borel $A$. Một độ đo Haar phải thì thay vào đó có $\mu(Ag) = \mu(A)$.
:::

::: lean def:lhaa-left-haar
:::

Đó là [[haar-measure|độ đo Haar]] của N6 cho một nhóm Lie. Với một hàm, điều này nghĩa là $\int_G f(gx) \, d\mu(x) = \int_G f(x) \, d\mu(x)$ với mỗi hàm Borel $f \ge 0$ và mỗi $g \in G$. Trong $\mathbb{R}^n$, nhóm giao hoán, và độ đo Lebesgue là một ví dụ.

::: example ex:lhaa-axb (Các ánh xạ $ax + b$)
Cho $G$ là nhóm các ánh xạ $x \mapsto ax + b$ với $a > 0$, viết là $(a, b)$, với $(c, d)(a, b) = (ca, cb + d)$. Phép nhân trái với $(c, d)$ là một ánh xạ affine của nửa mặt phẳng với định thức $c^2$, và nó nhân $a^2$ với $c^2$. Vậy theo @thm:cvar-change-of-variables, độ đo $\frac{da \, db}{a^2}$ là một độ đo Haar trái. Phép nhân phải với $(c, d)$ là $(a, b) \mapsto (ac, ad + b)$, với định thức $c$, và nó nhân $a$ với $c$. Vậy $\frac{da \, db}{a}$ là một độ đo Haar phải. Không bội nào của độ đo này là độ đo kia.

Cho $Q$ là hình hộp $1 \le a \le 2$, $0 \le b \le 1$. Độ đo trái của nó là $\int_1^2 a^{-2} \, da = \frac12$. Các ảnh tịnh tiến trái $(2^k, 2^k m) \, Q$ với $k, m \in \mathbb{Z}$ là các hình hộp $2^k \le a \le 2^{k+1}$, $2^km \le b \le 2^k(m + 1)$. Chúng phủ nửa mặt phẳng, và tất cả có độ đo trái $\frac12$ (@fig:lhaa-axb).
:::

::: figure fig:lhaa-axb {fig=g12-lhaa-axb width=0.9}
Các ảnh tịnh tiến trái của hình hộp $Q$ trong nửa mặt phẳng của các ánh xạ $ax + b$. Mỗi hình hộp có độ đo Haar trái $\frac12$. Ở gần đường thẳng $a = 0$, các hình hộp nhỏ trong hình vẽ, vì mật độ $a^{-2}$ lớn ở đó.
:::

## Độ đo của một dạng

Một dạng bậc $n$ không có không điểm cho một độ đo dương, trên một đa tạp có định hướng và cả trên một đa tạp không có định hướng.

::: lemma lem:lhaa-density (Độ đo của một dạng) {lean="none: Mathlib không có độ đo của một dạng vi phân trên một đa tạp"}
Cho $M$ là một đa tạp có số chiều $n$, và cho $\omega$ là một $n$-dạng trên $M$ khác $0$ tại mọi điểm.

1. Có đúng một độ đo Borel $|\omega|$ trên $M$ sao cho với mỗi bản đồ $x \colon U \to \mathbb{R}^n$ với $\omega = h \, dx^1 \wedge \dots \wedge dx^n$ và mỗi tập Borel $A \subseteq U$
$$ |\omega|(A) = \int_{x(A)} |h \circ x^{-1}| \, dm . $$ {#eq:lhaa-density}
Nó là một độ đo Radon, và mỗi tập mở khác rỗng có độ đo dương.
2. Cho $F \colon M \to M$ là một vi phôi với $F^*\omega = u\,\omega$, ở đó $u$ là một hàm. Khi đó $|\omega|(F(A)) = \int_A |u| \, d|\omega|$ với mọi tập Borel $A$.
:::

::: proof
1\. Nếu $y$ là một bản đồ khác trên $U$ thì $h$ thay đổi với nhân tử $\det D(x \circ y^{-1})$. Theo @thm:cvar-change-of-variables với giá trị tuyệt đối của định thức này, tích phân không đổi. Vậy @eq:lhaa-density định nghĩa một độ đo trên mỗi miền bản đồ, và hai độ đo như vậy bằng nhau trên phần giao. Phủ $M$ bằng các miền bản đồ $U_1, U_2, \dots$ có bao đóng compact trong các bản đồ lớn hơn. Các tập $V_i = U_i \setminus (U_1 \cup \dots \cup U_{i-1})$ rời nhau và phủ $M$. Vậy $|\omega|(A) = \sum_i |\omega|(A \cap V_i)$ là định nghĩa duy nhất có thể, và nó là một độ đo thỏa mãn @eq:lhaa-density. Mỗi $U_i$ có độ đo hữu hạn, và một tập compact được phủ bởi hữu hạn $U_i$. Một tập mở khác rỗng chứa một tập mở trong một bản đồ, ở đó tích phân của $|h \circ x^{-1}| > 0$ dương.

2\. Cả hai vế là các độ đo theo $A$. Vậy chỉ cần lấy $A$ trong một bản đồ $(U, x)$ sao cho $F(U)$ nằm trong một bản đồ $(V, y)$, với $\omega = h \, dx^1 \wedge \cdots$ và $\omega = k \, dy^1 \wedge \cdots$. Cho $\varphi = y \circ F \circ x^{-1}$. Khi đó $F^*\omega = u\omega$ nói rằng $(k \circ F \circ x^{-1})\det D\varphi = (uh) \circ x^{-1}$. Phép đổi biến $\varphi$ cho khẳng định.
:::

## Sự tồn tại và tính duy nhất

::: theorem thm:lhaa-haar (Độ đo Haar của một nhóm Lie)
Cho $G$ là một nhóm Lie có số chiều $n$.

1. Cho $\omega$ là một $n$-dạng bất biến trái trên $G$ với $\omega \ne 0$. Khi đó $|\omega|$ là một độ đo Haar trái.
2. Nếu $\mu$ và $\nu$ là các độ đo Haar trái trên $G$ thì $\nu = c\mu$ với một số $c > 0$.
3. Một độ đo Haar trái dương trên các tập mở khác rỗng. Nó có tổng khối lượng hữu hạn đúng khi $G$ compact.
:::

::: proof
1\. Một dạng như vậy tồn tại. Nó có một giá trị $\omega_e \ne 0$ bất kỳ tại $e$, và $\omega_g = (L_{g^{-1}})^*\omega_e$. Nó trơn và khác $0$ tại mọi điểm. Theo @lem:lhaa-density với $F = L_g$ và $u = 1$, độ đo bất biến trái.

3\. Cho $\mu$ là một độ đo Haar trái và $U$ là một tập mở khác rỗng với $\mu(U) = 0$. Hữu hạn ảnh tịnh tiến $gU$ phủ một tập compact cho trước, nên mỗi tập compact có độ đo $0$. Vì $G$ là một hợp đếm được của các tập compact, $\mu = 0$, mâu thuẫn. Nếu $G$ compact thì $\mu(G) < \infty$. Nếu không, lấy một lân cận compact $U$ của $e$ và chọn $g_1, g_2, \dots$ sao cho $g_{k+1}$ không nằm trong tập compact $\bigcup_{i \le k} g_iUU^{-1}$. Khi đó các tập $g_iU$ rời nhau, và chúng có cùng một độ đo dương. Vậy $\mu(G) = \infty$.

2\. *Kế hoạch.* Ta viết tích phân của $f$ theo $\mu$ thành tích của tích phân của một hàm cố định theo $\mu$ và một số chỉ chứa $\nu$. Cho $f$ và $\varphi$ là các hàm liên tục trên $G$ có giá compact và có giá trị trong $[0, \infty)$, và cho $\varphi \ne 0$. Cho $D(x) = \int_G \varphi(yx) \, d\nu(y)$. Hàm $y \mapsto \varphi(yx)$ liên tục, có giá compact và dương trên một tập mở khác rỗng. Vậy $0 < D(x) < \infty$ theo phần 3. Các tập Borel của $G \times G$ tạo thành σ-đại số tích, vì $G$ có một cơ sở đếm được. Theo @thm:fub-tonelli, $D$ là một hàm Borel. Hàm $h(x, y) = f(x)\varphi(yx)/D(x)$ là một hàm Borel trên $G \times G$ có giá trị trong $[0, \infty)$, và $\int_G\int_G h(x, y) \, d\nu(y) \, d\mu(x) = \int_G f(x) \, d\mu(x)$. Bây giờ ta biến đổi vế trái theo bốn bước. Đổi thứ tự các tích phân theo @thm:fub-tonelli. Thay $x$ bằng $y^{-1}x$ trong tích phân theo $\mu$. Đổi thứ tự một lần nữa. Thay $y$ bằng $xy$ trong tích phân theo $\nu$. Vế trái trở thành
$$ \int_G\!\int_G h\big( (xy)^{-1}x, \, xy \big) \, d\nu(y) \, d\mu(x) = \int_G\!\int_G h(y^{-1}, xy) \, d\nu(y) \, d\mu(x) . $$
Ở đây $h(y^{-1}, xy) = f(y^{-1})\varphi(x)/D(y^{-1})$. Ta được
$$ \int_G f \, d\mu = \int_G \varphi \, d\mu \cdot \int_G \frac{f(y^{-1})}{D(y^{-1})} \, d\nu(y) . $$ {#eq:lhaa-ratio}
Nhân tử cuối không chứa $\mu$. Cùng công thức đó đúng với $\nu$ thay cho $\mu$. Vì $\int\varphi \, d\mu > 0$ và $\int\varphi \, d\nu > 0$, ta có $\int f \, d\nu = c\int f \, d\mu$ với $c = \int\varphi \, d\nu/\int\varphi \, d\mu$ cho mọi $f$. Vậy $\nu = c\mu$ theo tính duy nhất trong @thm:rmk-riesz.
:::

::: lean thm:lhaa-haar
:::

N6 phát biểu cùng định lý này cho mọi nhóm compact địa phương (@thm:rmk-haar). Với các nhóm đó, sự tồn tại cần một cách dựng khác, vì không có các dạng.

Vì sao không có dấu nào xuất hiện? Các ánh xạ $L_g$ bảo toàn $\omega$ và định hướng mà nó xác định. Một phép tịnh tiến phải có thể đảo ngược định hướng này, ví dụ phép tịnh tiến phải bởi một phép phản xạ trong $O(2)$. Nhưng $|\omega|$ chỉ chứa các giá trị tuyệt đối, nên một ánh xạ như vậy làm độ đo thay đổi với một nhân tử dương. Mục 5.3 tìm nhân tử này.

Từ đây trở đi, $\mu_G$ là một độ đo Haar trái trên $G$. Nếu $G$ compact, ta chọn độ đo với $\mu_G(G) = 1$. Nếu $G$ rời rạc và vô hạn, ta lấy độ đo đếm. Trong một tích phân trên $G$, ta cũng viết $dg$ cho $d\mu_G(g)$.

::: check chk:lhaa-existence
1. Chứng minh của phần 2 dùng ở đâu việc các độ đo σ-hữu hạn?
2. Dạng bất biến trái nào cho độ đo $da \, db/a^2$ của @ex:lhaa-axb? Hãy biểu diễn nó qua các dạng $a^{-1}da$ và $a^{-1}db$.
3. Cho $H$ là một nhóm con mở của $G$. Chứng minh rằng $\mu_G$, thu hẹp lên $H$, là một độ đo Haar trái trên $H$.
:::
