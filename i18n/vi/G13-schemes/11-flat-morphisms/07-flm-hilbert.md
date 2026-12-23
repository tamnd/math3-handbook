---
title: "Những con số không đổi"
source: content/G13-schemes/11-flat-morphisms/07-flm-hilbert.md
source_hash: "e1488afd"
translator: agent
reviewed_by: ""
---

## Đa thức Hilbert của một thớ

Cho $K$ là một trường và $Z \subseteq \mathbb{P}^n_K$ là một lược đồ con đóng, được xác định bởi một iđêan thuần nhất $I$. Với $m$ lớn, số $\dim_K(K[x_0, \dots, x_n]/I)_m$ là giá trị của một đa thức $P_Z(m)$ (@thm:hsam-hilbert). Đa thức này không phụ thuộc vào cách chọn $I$ (@thm:prj-saturation). Đây là [[hilbert-polynomial|đa thức Hilbert]] của $Z$. Bậc của nó là số chiều của $Z$, và hệ số cao nhất của nó cho bậc của $Z$ (@sec:bzt-degree).

Với một họ $Z \subseteq \mathbb{P}^n_S$, thớ trên $s$ là một lược đồ con đóng của $\mathbb{P}^n_{\kappa(s)}$, và ta đếm các số chiều trên $K = \kappa(s)$.

::: proposition prop:flm-limit-hilbert (Giới hạn có cùng đa thức Hilbert) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $A$ là một vành định giá rời rạc với trường các thương $K$, và cho $J$ và $J_o$ như trong @cor:flm-limit-ideal. Khi đó với mỗi $m \ge 0$
$$ \dim_K\bigl(K[x_0, \dots, x_n]/JK[x_0, \dots, x_n]\bigr)_m = \dim_{\kappa(o)}\bigl(\kappa(o)[x_0, \dots, x_n]/J_o\bigr)_m . $$ {#eq:flm-limit-hilbert}
Vậy $Z^\ast$ và giới hạn phẳng của nó có cùng đa thức Hilbert.
:::

::: proof
Nếu $\pi F \in J$ thì $F \in J$, theo @eq:flm-saturation. Vậy $A[x_0, \dots, x_n]/J$ không xoắn, và nó phẳng trên $A$ (@prop:flt-pid). Bây giờ @prop:flt-hilbert áp dụng được.
:::

Với một đường cong $C$ bất kỳ, ta dùng điều này với $A = \mathcal{O}_{C,o}$: phép địa phương hóa không làm thay đổi thớ tổng quát, và cũng không làm thay đổi giới hạn.

Với đường bậc ba xoắn của @ex:flm-cubic, cả hai vế là $3m + 1$. Đường bậc ba phẳng có điểm nút có đa thức Hilbert $3m$ (@fig:flm-hilbert). Vậy điểm nhúng là cần thiết: nó thêm vào số $1$ còn thiếu.

::: figure fig:flm-hilbert {fig=g13-flm-hilbert width=0.95}
Số các đơn thức chuẩn bậc $m$, do một chương trình đếm. Bên trái: đường bậc ba xoắn và giới hạn phẳng của nó có cùng các giá trị $3m + 1$, còn đường bậc ba phẳng có ít hơn. Bên phải: hai đường thẳng chéo nhau và giới hạn phẳng của chúng có cùng các giá trị với $m \ge 1$, còn hai đường thẳng cắt nhau trong một mặt phẳng có ít hơn.
:::

Phát biểu tổng quát không cần đến đường cong.

::: theorem thm:flm-hilbert (Các đa thức Hilbert trong các họ phẳng) {lean="none: stated here, not proved"}
Cho $S$ là một lược đồ Noether địa phương liên thông và $Z$ là một lược đồ con đóng của $\mathbb{P}^n_S$ phẳng trên $S$. Khi đó các đa thức Hilbert của mọi thớ $Z_s \subseteq \mathbb{P}^n_{\kappa(s)}$ đều bằng nhau.
:::

Với $S = \operatorname{Spec} A$ trong đó $A$ là một miền nguyên Noether, đây là một nửa của @thm:flt-hilbert-polynomial, định lý mà A7 phát biểu không có chứng minh [@hartshorne1977, Theorem III.9.9]. Ở đó chiều ngược lại cũng đúng: nếu các đa thức Hilbert bằng nhau thì họ là phẳng. Trường hợp tổng quát suy ra từ trường hợp một miền nguyên. Nếu $s'$ nằm trong bao đóng của $s$ thì ta thu hẹp họ lên bao đóng này với cấu trúc rút gọn, ở gần $s'$. Vậy đa thức là hằng trên mỗi thành phần bất khả quy của $S$. Một tập mở Noether có hữu hạn thành phần, nên đa thức là hằng địa phương trên $S$.

Vậy số chiều và bậc của các thớ là hằng trong một họ xạ ảnh phẳng trên một đáy liên thông. Với các đường cong, hạng tử tự do của $P_Z$ cũng là hằng, và số này liên quan đến giống.

## Hai đường thẳng chéo nhau gặp nhau

::: example ex:flm-lines (Hai đường thẳng và một điểm nhúng)
Trong không gian, cho $L$ là đường thẳng $x = z = 0$, tức là trục $y$. Cho $L_t$ là đường thẳng $y = z - t = 0$, song song với trục $x$ ở độ cao $t$. Với $t \neq 0$, chúng không gặp nhau. Với $t = 0$, chúng cắt nhau tại gốc tọa độ. Ta làm việc trong $\mathbb{P}^3$ trên một trường $k$ với các tọa độ $w, x, y, z$, trong đó $L$ là $x = z = 0$ và $L_t$ là $y = z - tw = 0$. Các tích của các phương trình là
$$ xy, \quad x(z - tw), \quad yz, \quad z(z - tw) . $$ {#eq:flm-lines}
Cho $J$ là iđêan của các dạng này trong $k[t][w, x, y, z]$. Như trong @ex:flm-cubic, các quy tắc cho $xy$, $xz$, $yz$ và $z^2$ cho thấy rằng trong bậc $m \ge 1$, thương $T$ được sinh trên $k[t]$ bởi
$$ w^{m - j}x^j \ (0 \le j \le m), \quad w^{m - j}y^j \ (1 \le j \le m), \quad w^{m - 1}z . $$
Đó là $2m + 2$ đơn thức. Giả sử rằng $F = \sum a_jw^{m - j}x^j + \sum b_jw^{m - j}y^j + cw^{m - 1}z$ với $a_j, b_j, c \in k[t]$ bằng $0$ trên cả hai đường thẳng. Trên $L$ ta được $a_0w^m + \sum b_jw^{m - j}y^j = 0$, nên $a_0 = 0$ và mọi $b_j = 0$. Trên $L_t$ ta được $a_0 + ct = 0$ và $a_j = 0$ với $j \ge 1$. Vậy $F = 0$. Do đó $T$ tự do trên $k[t]$, và $J$ là iđêan của mọi dạng triệt tiêu trên cả hai đường thẳng. Giới hạn phẳng được xác định bởi
$$ J_0 = (xy,\ xz,\ yz,\ z^2) . $$ {#eq:flm-lines-limit}
Cả hai đa thức Hilbert đều là $2m + 2$, gấp đôi đa thức $m + 1$ của một đường thẳng.
:::

Giới hạn gồm hai đường thẳng cắt nhau trong mặt phẳng $z = 0$ và một điểm nhúng tại gốc tọa độ (@fig:flm-lines). Đường cong phẳng $xy = 0$ có đa thức $2m + 1$. Một vectơ tiếp xúc của giới hạn tại gốc tọa độ là một cấu xạ từ $\operatorname{Spec} k[\varepsilon]$, được cho bởi $x = \alpha\varepsilon$, $y = \beta\varepsilon$, $z = \gamma\varepsilon$ với $\alpha, \beta, \gamma \in k$ (@def:aff-thickening). Các phương trình không có phần tuyến tính, nên cả ba số đều tự do. Phương của $z$, mà dọc theo đó hai đường thẳng đã nhập lại, cũng là một phương tiếp xúc.

::: figure fig:flm-lines {fig=g13-flm-lines width=0.95}
Bên trái: đường thẳng $L$ và đường thẳng $L_t$ ở độ cao $t$. Bên phải: giới hạn phẳng khi $t \to 0$. Hai đường thẳng cắt nhau, và mũi tên tại giao điểm là một phương tiếp xúc hướng ra ngoài mặt phẳng của chúng.
:::

## Trở lại phép nổ

Phép nổ $\mathbb{A}^2_k$ tại gốc tọa độ là lược đồ con đóng $xv = yu$ của $\mathbb{A}^2_k \times \mathbb{P}^1_k$, trong đó $u, v$ là các tọa độ trên $\mathbb{P}^1$. Vậy nó là một họ xạ ảnh trên lược đồ liên thông $\mathbb{A}^2_k$. Trên một điểm $(a, b) \neq (0, 0)$, thớ được cho bởi một dạng tuyến tính $av - bu \ne 0$, và đa thức Hilbert của nó là $1$. Trên gốc tọa độ, thớ là $\mathbb{P}^1$ với đa thức $m + 1$. Vậy họ này không phẳng.

::: check chk:flm-hilbert
1. Một họ phẳng trên $\mathbb{A}^1_k$ có thành viên tổng quát là một đường conic trơn trong $\mathbb{P}^3$. Thớ trên $0$ có thể là hợp của hai đường thẳng chéo nhau không? Nó có thể là đường thẳng kép $z = x^2 = 0$ không?
2. Đa thức Hilbert của $r$ điểm khác nhau của $\mathbb{P}^n(k)$ là gì? Với một họ phẳng các điểm, @thm:flm-hilbert nói gì?
3. Cho $Z^\ast$ là ba điểm $(1 : 0 : 0)$, $(0 : 1 : 0)$ và $(1 : 1 : t)$ của $\mathbb{P}^2$ với $t \neq 0$. Có bao nhiêu dạng tuyến tính độc lập triệt tiêu trên ba điểm này khi $t \neq 0$, và bao nhiêu trên giới hạn phẳng? Điều này có mâu thuẫn với @eq:flm-limit-hilbert không?
4. Lược đồ $\{(x : y), t : tx = 0\} \subseteq \mathbb{P}^1_k \times \mathbb{A}^1_k$ có phẳng trên đường thẳng $t$ không? Cho các đa thức Hilbert của các thớ.
:::
