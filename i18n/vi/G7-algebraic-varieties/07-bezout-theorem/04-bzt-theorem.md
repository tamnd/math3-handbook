---
title: "Định lý"
source: content/G7-algebraic-varieties/07-bezout-theorem/04-bzt-theorem.md
source_hash: "f23320d0"
translator: agent
reviewed_by: ""
---


## Một vành phân bậc

Các số $i_p(F, G)$ đến từ các vành địa phương. Tổng của chúng đến từ một vành duy nhất cho cả mặt phẳng, đó là vành phân bậc $S/(F, G)$ với $S = k[x, y, z]$. Ta viết $S_m$ cho các dạng bậc $m$ cùng với $0$, và $S_m = 0$ với $m < 0$.

::: lemma lem:bzt-graded (Vành phân bậc của hai đường cong) {lean="none: the dimensions of the graded pieces of S/(F, G) need the Koszul exact sequence of two forms without a common factor, which Mathlib does not give for graded pieces"}
Cho $F, G \in S$ là các dạng bậc $d, e \ge 1$ không có nhân tử chung, và $A = S/(F, G)$.

1. $\dim_k A_m = de$ với mọi $m \ge d + e - 2$.
2. Cho $L$ là một dạng tuyến tính sao cho $F$, $G$ và $L$ không có không điểm chung trong $\mathbb{P}^2$. Nếu $H \in S$ và $LH \in (F, G)$ thì $H \in (F, G)$.
:::

::: proof
*Phần 1.* Với $C \in S_{m - d - e}$ và $(P, Q) \in S_{m - d} \times S_{m - e}$ xét các ánh xạ
$$ 0 \longrightarrow S_{m - d - e} \xrightarrow{\ C \,\mapsto\, (CG, -CF)\ } S_{m - d} \times S_{m - e} \xrightarrow{\ (P, Q) \,\mapsto\, PF + QG\ } S_m \longrightarrow A_m \longrightarrow 0 . $$ {#eq:bzt-koszul}
Dãy này là khớp. Nếu $PF + QG = 0$ thì $G$ chia hết $PF$, và do đó $G$ chia hết $P$. Với $P = CG$ ta được $Q = -CF$. Các vị trí khác suy ra từ định nghĩa.

Đặt $D(j) = \frac{1}{2}(j + 1)(j + 2)$. Khi đó $\dim S_j = D(j)$ với mọi $j \ge -2$, vì $D(-1) = D(-2) = 0$. Với $m \ge d + e - 2$ cả bốn bậc đều ít nhất là $-2$, vậy
$$ \dim A_m = D(m) - D(m - d) - D(m - e) + D(m - d - e) . $$
Trong biểu thức này phần hằng và phần tuyến tính của $D$ triệt tiêu. Phần $\frac{1}{2}j^2$ cho $\frac{1}{2}\bigl(m^2 - (m - d)^2 - (m - e)^2 + (m - d - e)^2\bigr) = de$.

*Phần 2.* Chọn tọa độ với $L = z$, và viết $P_0 = P(x, y, 0)$ với $P \in S$. Cho $zH = PF + QG$. Khi đó $P_0F_0 + Q_0G_0 = 0$ trong $k[x, y]$. Các dạng $F_0$ và $G_0$ không có không điểm chung trong $\mathbb{P}^1$. Vậy cả hai khác không, vì dạng còn lại có một không điểm, và chúng không có nhân tử chung. Do đó $P_0 = CG_0$ và $Q_0 = -CF_0$ với một $C \in k[x, y]$ nào đó. Đặt $P' = P - CG$ và $Q' = Q + CF$. Khi đó $P'F + Q'G = zH$, và $P'_0 = Q'_0 = 0$. Vậy $z$ chia hết $P'$ và $Q'$, và $H = (P'/z)F + (Q'/z)G$.
:::

Với hai đường bậc ba $\dim A_m$ là $1, 3, 6, 8, 9, 9, 9, \dots$ với $m = 0, 1, 2, \dots$ Số $9$ xuất hiện tại $m = 4 = d + e - 2$ và giữ nguyên từ đó.

## Phép đếm

Kết quả chính của chương này là **định lý Bézout cho các đường cong phẳng xạ ảnh**.

::: theorem thm:bzt-bezout (Bézout) {lean="none: Mathlib has no intersection numbers of plane curves with their sum over the points of P^2, so Bezout's theorem has no statement there"}
Cho $F, G \in k[x, y, z]$ là các dạng bậc $d, e \ge 1$ không có nhân tử chung. Cho phép các nhân tử bội, và đặc số là bất kỳ. Khi đó $F$ và $G$ chỉ có hữu hạn điểm chung trong $\mathbb{P}^2$, và
$$ \sum_{p \in \mathbb{P}^2} i_p(F, G) = de . $$
:::

Để chứng minh, ta chọn một đường thẳng ở vô cực không đi qua điểm chung nào. Khi đó vành afin $k[x, y]/(f, g)$ thấy được tất cả các điểm chung. Ta so sánh nó với các phần $A_m$ và tách nó thành các vành địa phương.

::: proof
*Chỉ có hữu hạn điểm chung.* Các khử thuần nhất hóa $f$ và $g$ không có nhân tử chung (@lem:pvar-homogenization), vậy $V(f, g)$ hữu hạn (@prop:avar-plane-closed). Điều tương tự đúng trong hai phần afin còn lại.

*Một đường thẳng không đi qua chúng.* Các dạng tuyến tính triệt tiêu tại một điểm cho trước tạo thành một mặt phẳng trong không gian $k^3$ của các dạng tuyến tính. Trường $k$ vô hạn, vậy hữu hạn mặt phẳng không phủ được $k^3$. Do đó có một dạng tuyến tính $L$ không triệt tiêu tại điểm chung nào. Hai vế của công thức không phụ thuộc vào tọa độ, vậy ta có thể giả sử $L = z$.

*Vành afin.* Đặt $B = k[x, y]/(f, g)$. Với $m \ge d + e - 2$ xét ánh xạ tuyến tính
$$ \varphi_m : A_m \to B , \qquad H \mapsto H(x, y, 1) . $$
Nó là đơn ánh. Thật vậy, nếu $H(x, y, 1) = af + bg$ thì nhân với một lũy thừa cao của $z$ cho $z^rH = PF + QG$ với $P, Q \in S$. Theo phần 2 của @lem:bzt-graded, dùng $r$ lần, $H \in (F, G)$. Vậy ảnh $B_m$ của $\varphi_m$ có số chiều $de$. Vì $H$ và $zH$ có cùng một ảnh, $B_m \subseteq B_{m + 1}$, và do đó mọi $B_m$ bằng nhau. Mọi đa thức đều là $H(x, y, 1)$ với một dạng $H$ có bậc cao. Vậy $B = B_m$ và $\dim_k B = de$.

*Các vành địa phương.* Vì $\dim_k B$ hữu hạn, $B$ là một vành Artin (@prop:nart-finite-algebra), và nó là tích của các địa phương hóa của nó tại các iđêan tối đại (@thm:nart-structure). Các iđêan tối đại của $B$ ứng với các điểm $p \in V(f, g)$ (@thm:avar-dictionary). Phép địa phương hóa giao hoán với phép lấy thương, vậy
$$ k[x, y]/(f, g) \;\cong\; \prod_{p \in V(f, g)} \mathcal{O}_p/(f, g)\mathcal{O}_p . $$ {#eq:bzt-product}
Số chiều ở vế trái là $de$. Ở vế phải nó là tổng của các số $i_p(F, G)$. Tại mọi điểm khác số này là $0$.
:::

Vậy hai đường cong luôn gặp nhau, tại nhiều nhất $de$ điểm. Hai đường cong bậc $d$ và $e$ có nhiều hơn $de$ điểm chung thì có một thành phần chung.

Tích @eq:bzt-product đúng với mọi cặp $f, g$ mà không điểm chung nào nằm trên đường thẳng ở vô cực. Nó nói nhiều hơn một phép đếm: ta có thể chọn một giá trị modulo $(f, g)$ tại mỗi điểm chung, và có một đa thức nhận tất cả các giá trị đó. Ta dùng điều này trong @sec:bzt-noether.

::: pitfall pit:bzt-points (Ít điểm hơn tích của các bậc)
Định lý đếm cả bội, và các điểm có thể nằm ở vô cực. Các đường cong $yz^3 = x^4$ và $yz^3 = x^4 + y^4$ có bậc $4$. Tại một điểm chung $y = 0$ và khi đó $x = 0$. Vậy chỉ có một điểm chung, với số giao $16$.
:::

## Chứng minh bằng kết thức

Các chứng minh cũ hơn khử một biến, và chúng cho thấy cách tìm các điểm. Cho điểm $[0 : 1 : 0]$ không nằm trên $F$ và cũng không nằm trên $G$. Ta có thể đạt được điều này bằng một phép đổi tọa độ, vì hữu hạn đường cong không phủ được $\mathbb{P}^2$. Khi đó
$$ F = \alpha y^d + a_1y^{d - 1} + \dots + a_d , \qquad G = \beta y^e + b_1y^{e - 1} + \dots + b_e , $$
với $\alpha, \beta \in k$ khác $0$ và các $a_i, b_i \in k[x, z]$ là các dạng bậc $i$ hoặc là $0$. Cho $R(x, z) = \operatorname{Res}_y(F, G)$ là kết thức theo $y$ (A5, @def:splf-resultant). Nó là định thức của ma trận Sylvester (A5, @exr:splf-sylvester), và do đó là một đa thức theo các hệ số $a_i$ và $b_i$. Các đường thẳng đi qua $[0 : 1 : 0]$ là các đường thẳng $cx = az$ với $[a : c] \in \mathbb{P}^1$.

::: proposition prop:bzt-resultant (Các nghiệm của kết thức) {lean="none: Mathlib has the resultant of two polynomials, but not its homogeneous form in two variables with the orders of its zeros as sums of intersection numbers"}
Cho $F, G \in k[x, y, z]$ là các dạng bậc $d, e \ge 1$ không có nhân tử chung, và cho $[0 : 1 : 0]$ không nằm trên đường nào trong hai đường. Khi đó $R = \operatorname{Res}_y(F, G)$ là một dạng khác không bậc $de$ theo $x$ và $z$. Cấp của không điểm của nó tại $[a : c]$ là $\sum_p i_p(F, G)$, trong đó $p$ chạy qua các điểm của đường thẳng $cx = az$.
:::

::: proof
*Bậc.* Một nhân tử chung trên $k(x, z)$ có bậc dương theo $y$ có thể được chọn nguyên thủy trong $k[x, z][y]$. Khi đó nó chia hết $F$ và $G$ trong $k[x, y, z]$ (A4, @lem:pring-divides-primitive), điều này đã bị loại trừ. Vậy $F$ và $G$ không có nghiệm chung theo $y$, và $R \ne 0$. Cho $\xi_1, \dots, \xi_d$ là các nghiệm của $F$ và $\eta_1, \dots, \eta_e$ là các nghiệm của $G$, trong một trường mở rộng của $k(x, z)$. Với một biến mới $t$ ta có $F(tx, y, tz) = t^dF(x, y/t, z)$. Vậy các nghiệm của $F(tx, y, tz)$ là các $t\xi_i$, và tương tự ta được các $t\eta_j$. Do đó
$$ R(tx, tz) = \alpha^e\beta^d\prod_{i, j}(t\xi_i - t\eta_j) = t^{de}R(x, z) . $$

*Cấp.* Cho $c \ne 0$; trường hợp $a \ne 0$ cũng vậy với $x$ và $z$ đổi chỗ. Ta có thể lấy $c = 1$. Phép đổi $x$ thành $x + az$ giữ nguyên $[0 : 1 : 0]$ và dời đường thẳng về $x = 0$. Vậy cho $a = 0$, đặt $z = 1$, và cho $f, g \in k[x][y]$ là các khử thuần nhất hóa. Đặt $\Lambda = k[x]_{(x)}$, một miền iđêan chính với phần tử nguyên tố $x$. Vì $\alpha$ khả nghịch, $M = \Lambda[y]/(f)$ là một $\Lambda$-môđun tự do với cơ sở $1, y, \dots, y^{d - 1}$. Cho $\mu : M \to M$ là phép nhân với $g$. Phép nhân với $y$ có đa thức đặc trưng $f/\alpha$, với các nghiệm $\xi_i$ tại $z = 1$. Vậy $\det \mu = \prod_i g(\xi_i)$ và
$$ R(x, 1) = \alpha^e \det \mu . $$

Theo dạng chuẩn Smith (A4, @thm:snf-smith) có các cơ sở của $M$ mà trong đó $\mu$ có dạng đường chéo, với các phần tử $u_ix^{n_i}$ và các $u_i$ khả nghịch. Không phần tử nào bằng $0$, vì $\det \mu \ne 0$. Vậy cấp của $R(x, 1)$ tại $0$ là $\sum n_i$. Đây cũng là số chiều của $M/gM$, một tổng của các không gian $\Lambda/(x^{n_i})$.

Vành $M/gM = \Lambda[y]/(f, g)$ có số chiều hữu hạn, và một lũy thừa nào đó của $x$ bằng $0$ trong nó. Vậy các iđêan tối đại của nó ứng với các điểm chung $p$ của $f$ và $g$ trên đường thẳng $x = 0$, và địa phương hóa của nó ở đó là $\mathcal{O}_p/(f, g)$. Theo @thm:nart-structure số chiều của nó là tổng của các số $i_p(f, g)$ trên đường thẳng này.
:::

Các cấp của các không điểm của một dạng bậc $de$ có tổng bằng $de$. Điều này chứng minh @thm:bzt-bezout lần thứ hai.

::: example ex:bzt-ellipses (Hai elip)
Cho $k = \mathbb{C}$, và lấy các đường conic $F = x^2 + 4y^2 - 4z^2$ và $G = 4x^2 + y^2 - 4z^2$ của @ex:pvar-two-ellipses. Theo $y$ chúng là $4y^2 + a$ và $y^2 + b$ với $a = x^2 - 4z^2$ và $b = 4x^2 - 4z^2$. Các nghiệm của dạng thứ nhất là $\pm\eta$ với $\eta^2 = -a/4$. Vậy kết thức là
$$ R = 4^2\,(\eta^2 + b)^2 = (4b - a)^2 = 9(5x^2 - 4z^2)^2 . $$
Các không điểm của nó tại $x = \pm 2/\sqrt{5}$ có cấp $2$. Trên mỗi không điểm có hai điểm chung, mỗi điểm với số giao $1$ (@fig:bzt-resultant). Trong đặc số $5$ kết thức là $9 \cdot 16z^4$, và mọi điểm chung nằm trên đường thẳng $z = 0$.
:::

::: figure fig:bzt-resultant {fig=g7-bzt-resultant width=0.66}
Hai elip và, ở bên dưới trên một trục riêng, đồ thị của kết thức $9(5x^2 - 4)^2$ của chúng. Mỗi nghiệm trong hai nghiệm kép của nó nằm dưới hai điểm chung.
:::

::: check chk:bzt-theorem
1. Hai đường bậc bốn không có nhân tử chung có một điểm nút tại cùng một điểm $p$, với bốn tiếp tuyến khác nhau. Chúng có thể gặp nhau tại nhiều nhất bao nhiêu điểm khác?
2. Chứng minh của @thm:bzt-bezout dùng ở đâu việc $F$ và $G$ không có nhân tử chung?
3. Tính $\operatorname{Res}_y$ của $y - x^2$ và $y^2 - x^3$. Vì sao bậc của nó không cho $2 \cdot 3$? Điểm nào còn thiếu?
:::
