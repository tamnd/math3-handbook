---
title: "Thứ tự bóc vỏ"
source: content/G26-convex-geometry/04-face-numbers/03-fltc-shelling.md
source_hash: "a9298225"
translator: agent
reviewed_by: ""
---

## Dựng biên từng mặt tối đa một

Ta đặt sáu mặt tối đa của hình lập phương $[-1, 1]^3$ xuống từng mặt một, theo thứ tự
$$ z_+, \ x_+, \ y_+, \ x_-, \ y_-, \ z_-, $$
trong đó $x_+$ là mặt tối đa $x_1 = 1$, $x_-$ là mặt tối đa $x_1 = -1$, và tương tự cho các mặt còn lại. @fig:fltc-shelling cho thấy sáu bước này. Mặt tối đa thứ hai $x_+$ cắt mặt thứ nhất theo một cạnh. Mặt tối đa thứ ba $y_+$ cắt hai mặt đầu theo hai cạnh có chung một đỉnh. Các mặt tối đa $x_-$ và $y_-$ cắt các mặt trước chúng lần lượt theo một đường gấp khúc gồm hai cạnh và một đường gấp khúc gồm ba cạnh. Mặt tối đa cuối cùng $z_-$ cắt các mặt trước nó theo toàn bộ biên của nó. Ở mỗi bước, hình vuông mới cắt phần cũ theo một mảnh mà ta có thể dựng từng cạnh một theo cùng cách đó.

::: figure fig:fltc-shelling {fig=g26-fltc-shelling width=0.95}
Sáu bước của một thứ tự bóc vỏ của hình lập phương, vẽ phẳng: hình vuông nhỏ là $z_+$, phần bên ngoài hình vuông lớn là $z_-$, và bốn hình thang là các mặt tối đa còn lại. Mỗi ô cho thấy các mặt tối đa đã được đặt xuống. Mặt tối đa mới có màu đậm, và các cạnh nơi nó cắt các mặt tối đa trước nó được vẽ đậm nét. Từ ô thứ hai tới ô thứ sáu, số các cạnh này là $1$, $2$, $2$, $3$ và $4$, và trong mỗi ô trừ ô cuối, chúng tạo thành một đường gấp khúc.
:::

Không phải thứ tự nào cũng được. Trong thứ tự $z_+, x_+, x_-, z_-, \dots$, mặt tối đa thứ tư $z_-$ cắt ba mặt đầu theo hai cạnh đối diện của hình vuông $z_-$. Theo quy tắc dưới đây, hai cạnh này phải là hai cạnh đầu tiên trong một thứ tự của bốn cạnh mà ở đó cạnh thứ hai cắt cạnh thứ nhất. Hai cạnh đối diện không cắt nhau, nên thứ tự này hỏng ở bước bốn. Thứ tự $z_+, z_-, \dots$ hỏng ở bước hai, vì $z_+ \cap z_- = \varnothing$.

::: definition def:fltc-shelling (Thứ tự bóc vỏ) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $P$ là một đa diện lồi có số chiều $d \ge 1$, và cho $F_1, \dots, F_m$ là các mặt tối đa của $P$ theo một thứ tự nào đó. Nếu $d = 1$, mỗi thứ tự trong hai thứ tự của hai đỉnh của $P$ là một **thứ tự bóc vỏ** của $P$. Nếu $d \ge 2$, thứ tự đã cho là một thứ tự bóc vỏ nếu với mỗi $j$ có một thứ tự bóc vỏ $G_1, \dots, G_s$ của các mặt tối đa của đa diện lồi $F_j$ và một số $r_j$ sao cho
$$ F_j \cap (F_1 \cup \dots \cup F_{j-1}) = G_1 \cup \dots \cup G_{r_j}, $$
trong đó $r_1 = 0$ và $1 \le r_j \le s$ với $j \ge 2$.
:::

Với $j = 1$, hợp ở vế trái là tập rỗng, nên điều kiện chỉ nói rằng $F_1$ có một thứ tự bóc vỏ. Mỗi mặt tối đa $F_j$ có số chiều $d - 1$, nên định nghĩa gọi lại chính nó ở số chiều $d - 1$ và dừng ở số chiều $1$.

Với $d = 2$, đa diện lồi $P$ là một đa giác, các mặt tối đa của nó là các cạnh, và các mặt tối đa của một cạnh là hai đầu mút của cạnh đó. Vậy một thứ tự bóc vỏ của một đa giác là một thứ tự của các cạnh sao cho mỗi cạnh sau cạnh đầu tiên cắt các cạnh trước nó tại một hoặc cả hai đầu mút của nó. Với $d = 3$, mỗi mặt tối đa sau mặt đầu tiên cắt các mặt tối đa trước nó theo hợp của $r_j \ge 1$ cạnh đầu tiên trong một thứ tự bóc vỏ của đa giác $F_j$. Trong thứ tự thứ nhất của hình lập phương, các hợp này là các đường đậm nét của @fig:fltc-shelling.

## Các đường thẳng ở vị trí tổng quát

Một thứ tự bóc vỏ có thể đến từ một đường thẳng. Trước hết ta cố định một dạng chuẩn. Cho $P \subseteq \mathbb{R}^d$ là một đa diện lồi có số chiều $d \ge 1$ và $z \in \operatorname{int} P$. Tịnh tiến $P$ sao cho $z = 0$. Với mỗi mặt tối đa $F$, chọn $u_F \ne 0$ sao cho $F = F(P, u_F)$. Vì $0$ là một điểm trong, nó không thuộc $F$ (@prop:pltp-faces, phần 3), nên $h_P(u_F) > \langle 0, u_F \rangle = 0$. Đặt $a_F = u_F / h_P(u_F)$. Theo @thm:pltp-facets, phần 1,
$$ P = \{ x : \langle a_i, x \rangle \le 1, \ i = 1, \dots, m \}, \qquad F_i = \{ x \in P : \langle a_i, x \rangle = 1 \}, $$
trong đó $a_i = a_{F_i}$. Hai mặt tối đa khác nhau có hai vectơ $a_i$ khác nhau, vì $F_i = F(P, a_i)$. Ta gọi đây là *dạng chuẩn* của $P$ tại $z$.

::: definition def:fltc-line-shelling (Thứ tự bóc vỏ theo đường thẳng) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $P$ là một đa diện lồi có số chiều $d \ge 1$ với các mặt tối đa $F_1, \dots, F_m$. Cho $z \in \operatorname{relint} P$, và cho $c \ne 0$ là một vectơ với $z + c \in \operatorname{aff} P$. Với mỗi $i$, đường thẳng $z + sc$, $s \in \mathbb{R}$, hoặc cắt $\operatorname{aff} F_i$ tại một điểm $z + s_i c$, hoặc không cắt. Đặt $t_i = 1 / s_i$ trong trường hợp thứ nhất và $t_i = 0$ trong trường hợp thứ hai. Đường thẳng này, với hướng $c$, là *tổng quát* đối với $P$ nếu các số $t_1, \dots, t_m$ đôi một khác nhau và khác $0$. Khi đó thứ tự của các mặt tối đa theo $t_i$ giảm dần là một **thứ tự bóc vỏ theo đường thẳng** của $P$.
:::

Định nghĩa này có nghĩa. Một song ánh afin từ $\operatorname{aff} P$ lên $\mathbb{R}^d$ bảo toàn các mặt (@sec:pltp-faces) và biến $z + sc$ thành $z' + sc'$ với cùng một $s$, nên nó giữ nguyên các số $t_i$. Vậy ta có thể giả sử $P \subseteq \mathbb{R}^d$ ở dạng chuẩn tại $z$. Khi đó $\operatorname{aff} F_i$ là siêu phẳng $\langle a_i, x \rangle = 1$, vì nó nằm trong siêu phẳng này và có số chiều $d - 1$. Đường thẳng $sc$ cắt siêu phẳng này tại điểm có $s \langle a_i, c \rangle = 1$, nên
$$ t_i = \langle a_i, c \rangle. $$
Với một điểm $z \ne 0$ của $\operatorname{int} P$ và các hàng $\langle a_i, x \rangle \le 1$, phép tính tương tự cho $t_i = \langle a_i, c \rangle / (1 - \langle a_i, z \rangle)$.

Ý nghĩa của thứ tự này như sau, và @fig:fltc-line minh họa nó cho một ngũ giác. Hãy bay từ $z$ dọc theo đường thẳng theo hướng $c$. Khi $s$ tăng từ $0$, đường bay đi qua các siêu phẳng có $t_i > 0$ tại $s = 1/t_i$, theo thứ tự $t_i$ giảm dần. Sau mỗi lần đi qua, có thêm một mặt tối đa *nhìn thấy được*: điểm bay đã ở phía bên kia siêu phẳng của mặt đó. Sau đó đường bay đi qua vô cùng và quay lại từ phía bên kia, với $s$ từ $-\infty$ tăng lên $0$. Nó đi qua các siêu phẳng có $t_i < 0$, cũng theo thứ tự $t_i$ giảm dần, và ở mỗi lần đi qua có một mặt tối đa không còn nhìn thấy được. Hãy ghi lại mỗi mặt tối đa khi đường bay đi qua siêu phẳng của nó. Danh sách này là thứ tự theo $t$ giảm dần, với bước qua vô cùng nằm giữa các giá trị dương và các giá trị âm.

::: figure fig:fltc-line {fig=g26-fltc-line width=0.9}
Đường bay dọc theo một đường thẳng đi qua ngũ giác có các đỉnh $(0, 0)$, $(4, 0)$, $(5, 3)$, $(2, 5)$ và $(-1, 3)$. Đường thẳng xuất phát tại $z = (3/4, 15/4)$ với hướng $c = (4, 3)$. Các chấm là các điểm nơi nó cắt các đường thẳng chứa năm cạnh, và các số từ $1$ tới $5$ cho thứ tự bóc vỏ theo đường thẳng.
:::

Cho $E_1, \dots, E_5$ là các cạnh của ngũ giác trong @fig:fltc-line, trong đó $E_k$ nối đỉnh thứ $k$ với đỉnh thứ $k + 1$ trong danh sách, và $E_5$ nối $(-1, 3)$ với $(0, 0)$. Với $z = (3/4, 15/4)$ và $c = (4, 3)$, các số là
$$ t(E_3) = \tfrac{68}{25}, \quad t(E_4) = \tfrac{4}{5}, \quad t(E_2) = \tfrac{2}{3}, \quad t(E_1) = -\tfrac{4}{5}, \quad t(E_5) = -\tfrac{5}{2}. $$
Thứ tự $E_3, E_4, E_2, E_1, E_5$ là một thứ tự bóc vỏ: mỗi cạnh cắt các cạnh trước nó tại một đầu mút, còn $E_5$ cắt chúng tại cả hai đầu mút. Với hình lập phương $[-1, 1]^3$ có các hàng $\pm x_k \le 1$, điểm $z = (1/2, 0, 0)$ và $c = (1, 1, 3)$, công thức với $z \ne 0$ cho $t = 3, 2, 1, -2/3, -1, -3$ ứng với $z_+, x_+, y_+, x_-, y_-, z_-$. Đây là thứ tự của @fig:fltc-shelling.

Đường thẳng tổng quát luôn tồn tại, nhờ một bổ đề nhỏ về các hàm afin.

::: lemma lem:fltc-general-point (Tránh hữu hạn siêu phẳng) {lean="none: bổ đề này là một bước trong các chứng minh của chương này"}
Cho $A \subseteq \mathbb{R}^n$ là một không gian con afin có số chiều $k \ge 0$, và cho $U \subseteq A$ là một tập khác rỗng, mở trong $A$. Cho $\varphi_1, \dots, \varphi_r$ là các hàm afin trên $\mathbb{R}^n$, không hàm nào bằng $0$ tại mọi điểm của $A$. Khi đó có một $z \in U$ với $\varphi_i(z) \ne 0$ với mọi $i$.
:::

::: proof
Nếu $k = 0$, thì $A = U = \{p\}$ và mỗi $\varphi_i(p) \ne 0$. Cho $k \ge 1$, lấy $p \in U$ và một cơ sở $e_1, \dots, e_k$ của không gian các hướng của $A$. Viết $\varphi_i(x) = \lambda_i(x) + \beta_i$ với $\lambda_i$ tuyến tính. Với một số $\tau$, đặt $e(\tau) = e_1 + \tau e_2 + \dots + \tau^{k-1} e_k$. Nếu $\lambda_i(e_l) = 0$ với mọi $l$, thì $\varphi_i$ là hằng trên $A$, và hằng số này khác $0$. Với các $i$ còn lại, hàm $\tau \mapsto \lambda_i(e(\tau))$ là một đa thức khác không có bậc nhiều nhất là $k - 1$, nên nó có nhiều nhất $k - 1$ nghiệm. Chọn $\tau$ ngoài hữu hạn nghiệm này và đặt $e = e(\tau)$. Với mỗi $i$ thuộc loại thứ hai, $s \mapsto \varphi_i(p + se)$ là một hàm afin của $s$ có hệ số góc khác không, nên nó có đúng một không điểm. Vì $U$ mở trong $A$, có $\delta > 0$ sao cho các điểm $p + se$ với $|s| < \delta$ nằm trong $U$. Lấy một $s$ như vậy nằm ngoài hữu hạn không điểm đó, và đặt $z = p + se$.
:::

Trong dạng chuẩn tại $z$, đường thẳng với hướng $c$ là tổng quát nếu $\langle a_i, c \rangle \ne 0$ và $\langle a_i - a_j, c \rangle \ne 0$ với mọi $i \ne j$. Các vectơ $a_i$ và $a_i - a_j$ khác $0$, nên các hàm tuyến tính này của $c$ không đồng nhất bằng $0$ trên $\mathbb{R}^d$. Theo @lem:fltc-general-point với $A = U = \mathbb{R}^d$, có một hướng tổng quát $c$. Vậy mỗi đa diện lồi có số chiều $d \ge 1$ có các thứ tự bóc vỏ theo đường thẳng, và theo định lý sau, nó có các thứ tự bóc vỏ.

## Định lý Bruggesser và Mani

::: theorem thm:fltc-line-shelling (Thứ tự bóc vỏ theo đường thẳng là thứ tự bóc vỏ) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $P$ là một đa diện lồi có số chiều $d \ge 1$. Cho một đường thẳng $z + sc$ tổng quát đối với $P$, và cho $F_1, \dots, F_m$ là các mặt tối đa theo thứ tự của đường thẳng, tức là $t_1 > t_2 > \dots > t_m$. Đặt $U_j = F_j \cap (F_1 \cup \dots \cup F_{j-1})$.

1. Ta có $t_1 > 0 > t_m$.
2. Đường thẳng $z + s(-c)$ là tổng quát đối với $P$, và thứ tự của nó là $F_m, \dots, F_1$.
3. Với $1 < j < m$, tập $U_j$ khác rỗng, và nó không phải là hợp của mọi mặt tối đa của $F_j$. Tập $U_m$ là hợp của mọi mặt tối đa của $F_m$.
4. Thứ tự $F_1, \dots, F_m$ là một thứ tự bóc vỏ của $P$. Nếu $d \ge 2$, thì với mỗi $j \ge 2$, tập $U_j$ là hợp của $r_j \ge 1$ mặt tối đa đầu tiên trong một thứ tự bóc vỏ theo đường thẳng của $F_j$.
:::

Chứng minh theo kế hoạch sau.

1. Đưa $P$ về dạng chuẩn tại $z$, để có $t_i = \langle a_i, c \rangle$.
2. Điểm $x_j = c / t_j$, tại đó đường bay đi qua siêu phẳng của $F_j$, cho biết những mặt tối đa nào đứng trước $F_j$.
3. Tập $U_j$ là hợp của các mặt tối đa của $F_j$ mà $x_j$ nhìn thấy, hoặc của các mặt mà nó không nhìn thấy.
4. Các mặt tối đa này đứng đầu trong một thứ tự bóc vỏ theo đường thẳng của $F_j$ qua $x_j$, nên phép quy nạp theo $d$ kết thúc chứng minh.

::: proof
*Dạng chuẩn.* Theo các nhận xét sau @def:fltc-line-shelling, ta có thể lấy $P \subseteq \mathbb{R}^d$ ở dạng chuẩn tại $z = 0$, với các hàng $\langle a_i, x \rangle \le 1$ và $t_i = \langle a_i, c \rangle$. Đặt $H_j = \{ x : \langle a_j, x \rangle = 1 \}$.

*Phần 1 và phần 2.* Đa diện lồi $P$ bị chặn, nên điểm $sc$ nằm ngoài $P$ với $s > 0$ đủ lớn. Khi đó điểm này vi phạm một hàng nào đó, nên có một $\langle a_i, c \rangle > 0$. Lập luận như vậy với $-c$ cho một $\langle a_i, c \rangle < 0$. Vậy $t_1 > 0 > t_m$. Với hướng $-c$, các số là $-t_i$, chúng đôi một khác nhau và khác $0$, và thứ tự giảm dần của chúng là $F_m, \dots, F_1$.

*Các điểm $x_j$.* Đặt $x_j = c / t_j$. Khi đó $x_j \in H_j$ và $\langle a_i, x_j \rangle = t_i / t_j$ với mọi $i$. Vì các $t_i$ đôi một khác nhau, $\langle a_i, x_j \rangle \ne 1$ với $i \ne j$, và

(A) nếu $t_j > 0$, thì $i < j$ khi và chỉ khi $\langle a_i, x_j \rangle > 1$; nếu $t_j < 0$, thì $i < j$ khi và chỉ khi $\langle a_i, x_j \rangle < 1$.

*Số chiều một.* Nếu $d = 1$, thì $P$ là một đoạn thẳng và $m = 2$. Phần 4 đúng theo @def:fltc-shelling. Trong phần 3 chỉ có trường hợp $j = m = 2$, và $U_2 = F_2 \cap F_1$ là tập rỗng, tức là hợp các mặt tối đa của điểm $F_2$ (nó chỉ có một mặt tối đa là $\varnothing$). Bây giờ cho $d \ge 2$, và giả thiết định lý đúng ở số chiều $d - 1$.

*Các mặt tối đa của $F_j$.* Cho $G$ là một mặt tối đa của $F_j$. Theo @lem:fltc-faces-of-face, $G$ là một mặt của $P$ có số chiều $d - 2$, nên theo @prop:pltp-ridge, nó nằm trong đúng hai mặt tối đa của $P$, là $F_j$ và một mặt tối đa nữa $F_{i(G)}$. Tập $F_j \cap F_{i(G)}$ là một mặt của $F_j$ (@prop:pltp-faces, phần 5, và @lem:fltc-faces-of-face). Mặt này chứa $G$, và nó khác $F_j$, vì hai mặt tối đa cùng số chiều không thể nằm trong nhau (@thm:fltc-lattice, phần 2). Cũng theo phần đó, $F_j \cap F_{i(G)} = G$. Vậy $\langle a_{i(G)}, x \rangle \le 1$ trên $F_j$, và dấu bằng xảy ra đúng trên $G$, tức là $G = F(F_j, a_{i(G)})$ và $h_{F_j}(a_{i(G)}) = 1$. Bao afin của $F_j$ là $H_j$, vì cả hai có số chiều $d - 1$. Bây giờ @thm:pltp-facets, phần 1, áp dụng cho $F_j$ với $u_G = a_{i(G)}$, cho

(B) $F_j = H_j \cap \{ x : \langle a_{i(G)}, x \rangle \le 1 \text{ với mỗi mặt tối đa } G \text{ của } F_j \}$.

Một điểm $y \in \operatorname{relint} G$ không nằm trong mặt tối đa $G'$ nào khác của $F_j$. Thật vậy, nếu $y \in G'$, thì $G \cap G'$ là một mặt của $G$ cắt $\operatorname{relint} G$, nên $G \cap G' = G$ theo @prop:pltp-faces, phần 3, và khi đó $G = G'$ theo @thm:fltc-lattice, phần 2.

*Tập $U_j$.* Ta chứng minh rằng

(C) $U_j$ là hợp của các mặt tối đa $G$ của $F_j$ có $i(G) < j$.

Mỗi $G$ như vậy nằm trong $F_j \cap F_{i(G)} \subseteq U_j$. Ngược lại, cho $y \in F_j \cap F_i$ với $i < j$. Đặt $w = x_j - y$ nếu $t_j > 0$, và $w = y - x_j$ nếu $t_j < 0$. Khi đó $\langle a_j, w \rangle = 0$, và theo (A), $\langle a_i, w \rangle > 0$, vì $\langle a_i, y \rangle = 1$. Với mỗi $\varepsilon > 0$, điểm $y + \varepsilon w$ nằm trong $H_j$ và vi phạm hàng $i$, nên nó không thuộc $F_j$. Theo (B), có một mặt tối đa $G$ của $F_j$ với $\langle a_{i(G)}, y + \varepsilon w \rangle > 1$. Có hữu hạn mặt tối đa, nên có một mặt tối đa $G$ dùng được cho những $\varepsilon$ nhỏ tùy ý. Khi đó $\langle a_{i(G)}, y \rangle \ge 1$, nên $y \in G$ và $\langle a_{i(G)}, w \rangle > 0$. Nếu $t_j > 0$, điều này nghĩa là $\langle a_{i(G)}, x_j \rangle > 1$, và nếu $t_j < 0$, nó nghĩa là $\langle a_{i(G)}, x_j \rangle < 1$. Trong cả hai trường hợp, theo (A), $i(G) < j$.

*Một đường thẳng cho $F_j$.* Với một mặt tối đa $G$ của $F_j$, viết $a = a_{i(G)}$ và $\alpha_G = \langle a, x_j \rangle$, nên $\alpha_G \ne 1$. Với $y \in \mathbb{R}^d$, đặt $\varphi_G(y) = \alpha_G - \langle a, y \rangle$. Với hai mặt tối đa $G \ne G'$, với $a' = a_{i(G')}$ và $\alpha' = \alpha_{G'}$, đặt
$$ \psi_{G, G'}(y) = (\alpha_G - \alpha') + (\alpha' - 1) \langle a, y \rangle - (\alpha_G - 1) \langle a', y \rangle. $$
Trên $G$ ta có $\varphi_G = \alpha_G - 1 \ne 0$. Tại một điểm $y \in \operatorname{relint} G$ ta có $\psi_{G, G'}(y) = (\alpha_G - 1)(1 - \langle a', y \rangle) \ne 0$, vì $y \notin G'$. Vậy không hàm afin nào trong các hàm này bằng $0$ trên toàn bộ $H_j$. Theo @lem:fltc-general-point, có một điểm $z_j \in \operatorname{relint} F_j$ tại đó mọi hàm này đều khác $0$. Đặt $c_j = x_j - z_j$. Vectơ này khác $0$, vì $\varphi_G(x_j) = 0$, và $z_j + c_j = x_j \in H_j$. Đường thẳng $z_j + s c_j$ cắt $\operatorname{aff} G = H_j \cap \{ \langle a, x \rangle = 1 \}$ tại điểm có $\langle a, z_j \rangle + s(\alpha_G - \langle a, z_j \rangle) = 1$. Vậy số của nó ứng với $G$ là
$$ t_G = \frac{\alpha_G - \langle a, z_j \rangle}{1 - \langle a, z_j \rangle}, \qquad t_G - 1 = \frac{\alpha_G - 1}{1 - \langle a, z_j \rangle}, $$
trong đó $1 - \langle a, z_j \rangle > 0$ vì $z_j \notin G$. Số $t_G$ chỉ bằng $0$ khi $\varphi_G(z_j) = 0$. Sau khi nhân với hai mẫu số dương, ta thấy $t_G = t_{G'}$ chỉ khi $\psi_{G, G'}(z_j) = 0$. Vậy đường thẳng này là tổng quát đối với $F_j$. Ngoài ra $t_G > 1$ khi và chỉ khi $\alpha_G > 1$, và $t_G < 1$ khi và chỉ khi $\alpha_G < 1$.

*Phần 4.* Theo (A) và (C), $U_j$ là hợp của các mặt tối đa $G$ của $F_j$ có $\alpha_G > 1$ nếu $t_j > 0$, và có $\alpha_G < 1$ nếu $t_j < 0$. Trong trường hợp thứ nhất, đó là các mặt tối đa có $t_G > 1$. Chúng là $r_j$ mặt tối đa đầu tiên của thứ tự bóc vỏ theo đường thẳng của $F_j$ với hướng $c_j$, trong đó $r_j$ là số các mặt này. Trong trường hợp thứ hai, đó là các mặt tối đa có $t_G < 1$, tức là có $-t_G > -1$. Theo phần 2 cho $F_j$, chúng là $r_j$ mặt tối đa đầu tiên của thứ tự bóc vỏ theo đường thẳng với hướng $-c_j$. Cả hai thứ tự đều là thứ tự bóc vỏ theo đường thẳng của $F_j$, nên theo phần 4 ở số chiều $d - 1$, chúng là thứ tự bóc vỏ. Với $j = 1$ ta có $U_1 = \varnothing$ và $r_1 = 0$. Vậy thứ tự $F_1, \dots, F_m$ là một thứ tự bóc vỏ miễn là $r_j \ge 1$ với $j \ge 2$, và điều này suy ra từ phần 3.

*Phần 3.* Cho $1 < j < m$. Nếu $t_j > 0$, thì $\langle a_1, x_j \rangle = t_1 / t_j > 1$. Nếu $t_j < 0$, thì $\langle a_m, x_j \rangle = t_m / t_j > 1$, vì $t_m < t_j < 0$. Trong cả hai trường hợp $x_j \notin P$, nên $x_j \in H_j \setminus F_j$. Theo (B), có một mặt tối đa $G$ của $F_j$ với $\alpha_G > 1$, nên $t_G > 1$. Theo phần 1 cho $F_j$, có một mặt tối đa $G'$ với $t_{G'} < 0 < 1$. Vậy tập các mặt tối đa có $t_G > 1$ và tập các mặt tối đa có $t_G < 1$ đều khác rỗng, và không tập nào chứa mọi mặt tối đa của $F_j$. Với mỗi mặt tối đa $G''$ nằm ngoài một tập như vậy, hợp các mặt tối đa trong tập đó không chứa các điểm của $\operatorname{relint} G''$. Vậy $U_j$ khác rỗng và không phải là hợp của mọi mặt tối đa của $F_j$. Với $j = m$ ta có $t_m < 0$ và $\langle a_i, x_m \rangle = t_i / t_m < 1$ với mọi $i \ne m$, nên $\alpha_G < 1$ với mọi $G$, và $U_m$ là hợp của mọi mặt tối đa của $F_m$.
:::

::: check chk:fltc-shelling

1. Đưa hình vuông $[-1, 1]^2$ về dạng chuẩn tại $0$, và lấy $c = (2, 1)$. Tìm bốn số $t_i$ và thứ tự bóc vỏ theo đường thẳng.
2. Thứ tự $x_+, x_-, y_+, y_-$ của các cạnh của hình vuông có phải là một thứ tự bóc vỏ không?
3. Trong thứ tự bóc vỏ theo đường thẳng $z_+, x_+, y_+, x_-, y_-, z_-$ của hình lập phương, những cạnh nào của mặt tối đa thứ năm $y_-$ nằm trong các mặt tối đa trước nó? Hợp của chúng có phải là phần đầu của một thứ tự bóc vỏ của hình vuông $y_-$ không?
:::
