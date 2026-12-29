---
title: "Thể tích từ các mặt tối đa"
source: content/G26-convex-geometry/06-mixed-volumes/02-mixv-cones.md
source_hash: "005d5efe"
translator: agent
reviewed_by: ""
---

## Pháp tuyến của các mặt tối đa

Với một tập $A$ trong một không gian con afin $E$ có số chiều $k$, $|A|_k$ là thể tích $k$ chiều của nó: chọn một phép đẳng cự afin $\varphi$ từ $E$ lên $\mathbb{R}^k$ và đặt $|A|_k = \operatorname{vol}_k(\varphi(A))$. Hai ánh xạ như vậy sai khác nhau một phép đẳng cự của $\mathbb{R}^k$, và phép này bảo toàn thể tích (@thm:cvar-linear), nên $|A|_k$ không phụ thuộc vào $\varphi$. Một điểm có $|A|_0 = 1$.

Cho $P$ là một đa diện lồi khác rỗng trong $\mathbb{R}^n$, $n \ge 1$, và cho $S^{n-1}$ là mặt cầu đơn vị. Ta viết
$$ U(P) = \{ u \in S^{n-1} : \dim F(P, u) = n - 1 \} . $$
Nếu $\dim P = n$, thì $U(P)$ là tập các pháp tuyến ngoài đơn vị của các mặt tối đa. Thật vậy, một mặt $F(P, u)$ có số chiều $n - 1$ là một mặt tối đa, và @thm:pltp-facets (phần 2, với các hàng của các mặt tối đa và hàng $\langle x, u \rangle \le h_P(u)$) cho thấy $u$ là pháp tuyến đơn vị $u_F$ của mặt tối đa này. Vậy $U(P)$ hữu hạn (@prop:pltp-faces), và theo @thm:pltp-facets,
$$ P = \{ x : \langle x, u \rangle \le h_P(u) \text{ với mọi } u \in U(P) \} . $$ {#eq:mixv-facets}
Nếu $\dim P = n - 1$, thì $P$ nằm trong một siêu phẳng $\{ \langle x, v \rangle = c \}$ với $|v| = 1$, và $U(P) = \{ v, -v \}$. Với $u \ne \pm v$, hàm $\langle \cdot, u \rangle$ không hằng trên $P$, nên $F(P, u)$ là một mặt thực sự và có số chiều nhỏ hơn $n - 1$ (@prop:pltp-faces). Nếu $\dim P \le n - 2$, thì $U(P)$ rỗng.

## Công thức hình chóp

::: example ex:mixv-triangle-cones (Một tam giác)
Cho $T = \operatorname{conv}\{ 0, (2, 0), (0, 1) \}$, có diện tích $1$. Các cạnh của nó có các pháp tuyến đơn vị $(0, -1)$, $(-1, 0)$ và $(1, 2)/\sqrt5$, các độ dài $2$, $1$ và $\sqrt5$, và các giá trị $h_T = 0$, $0$ và $2/\sqrt5$. Vậy $\sum h_T(u) |F(T, u)|_1 = (2/\sqrt5) \sqrt5 = 2 = 2 \operatorname{vol}(T)$. Tam giác này là hình chóp từ $0$ trên cạnh dài, và hai hình chóp còn lại dẹt. Ngoài ra $2(0, -1) + 1 \cdot (-1, 0) + \sqrt5 (1, 2)/\sqrt5 = 0$.
:::

::: proposition prop:mixv-cone-formula (Thể tích từ các mặt tối đa) {lean="none: Mathlib không có mặt của đa diện lồi"}
Cho $P$ là một đa diện lồi khác rỗng trong $\mathbb{R}^n$, $n \ge 1$. Khi đó
$$ n \operatorname{vol}(P) = \sum_{u \in U(P)} h_P(u) \, |F(P, u)|_{n-1} . $$ {#eq:mixv-cone}
:::

Nếu $\dim P \le n - 1$, cả hai vế đều bằng $0$: tổng là tổng rỗng, hoặc nó bằng $h_P(v)|P|_{n-1} + h_P(-v)|P|_{n-1}$ với $h_P(-v) = -c = -h_P(v)$. Vậy chỉ trường hợp $\dim P = n$ cần chứng minh. Trước hết ta chứng minh công thức khi $0 \in \operatorname{int} P$, sau đó chứng minh sự cân bằng của các mặt tối đa, rồi đến trường hợp tổng quát.

::: proof
*Trường hợp $0 \in \operatorname{int} P$.* Khi đó $h_P(u) > 0$ với mọi $u \ne 0$. Với $u \in U(P)$, đặt $C_u = \operatorname{conv}(\{0\} \cup F(P, u))$, một hình chóp có đáy $F(P, u)$. Chọn một phép quay $R$ với $Ru = e_n$; phép quay bảo toàn thể tích (@prop:cvar-rotation). Đặt $h = h_P(u)$. Thiết diện của $RC_u$ ở độ cao $s \in [0, h]$ là $(s/h) RF(P, u)$, có thể tích $(n-1)$ chiều bằng $(s/h)^{n-1} |F(P, u)|_{n-1}$ (@prop:omeas-dilation). Theo @thm:fub-tonelli,
$$ \operatorname{vol}(C_u) = \int_0^h \Big( \frac{s}{h} \Big)^{n-1} |F(P, u)|_{n-1} \, ds = \frac1n h_P(u) |F(P, u)|_{n-1} . $$

Các hình chóp phủ $P$. Cho $x \in P$, $x \ne 0$, và gọi $s \ge 1$ là số lớn nhất sao cho $y = sx \in P$. Theo @eq:mixv-facets, có một $u \in U(P)$ với $\langle y, u \rangle = h_P(u)$, vì nếu không thì một hình cầu nhỏ quanh $y$ nằm trong $P$. Vậy $y \in F(P, u)$ và $x \in C_u$.

Các hình chóp chỉ chồng lên nhau trên các tập có độ đo không. Cho $x = ay = bz \ne 0$ với $y \in F(P, u)$, $z \in F(P, w)$, $u \ne w$ và $a, b \in (0, 1]$. Nếu $a < b$, thì $y = (b/a) z$ nằm xa hơn $z$ trên tia từ $0$, và $z$ nằm trong $\operatorname{int} P$ theo @lem:cvxh-segment. Điều này sai, vì $z$ nằm trên một mặt. Vậy $a = b$ và $y = z$, và khi đó $\langle x, h_P(w) u - h_P(u) w \rangle = a(h_P(w) h_P(u) - h_P(u) h_P(w)) = 0$. Vectơ $h_P(w) u - h_P(u) w$ khác $0$, nên $C_u \cap C_w$ nằm trong một siêu phẳng. Tính cộng tính của $\operatorname{vol}$ cho @eq:mixv-cone.

*Trường hợp tổng quát.* Với $z \in \mathbb{R}^n$, đa diện lồi $P + z$ có cùng thể tích và cùng tập $U(P)$, với $h_{P+z}(u) = h_P(u) + \langle z, u \rangle$ và các mặt $F(P, u) + z$. Vậy vế phải của @eq:mixv-cone thay đổi một lượng $\langle z, \sum_u |F(P, u)|_{n-1} u \rangle$, và lượng này bằng $0$ theo @prop:mixv-closed ở dưới. Chọn $z$ sao cho $0 \in \operatorname{int}(P + z)$.
:::

Nếu $0 \notin \operatorname{int} P$, một số giá trị $h_P(u)$ bằng $0$ hoặc âm. Khi đó công thức tính hình chóp trên $F(P, u)$ với dấu của $h_P(u)$, như trong @fig:mixv-cones. Với tam giác $T + (1, 1)$, các giá trị là $-1$, $-1$ và $5/\sqrt5$, và $-2 - 1 + 5 = 2$.

::: figure fig:mixv-cones {fig=g26-mixv-cones width=0.9}
(a) Một ngũ giác chứa $0$ ở bên trong là hợp của năm hình chóp trên các cạnh của nó. (b) Tam giác $T + (1, 1)$ với $0$ ở bên ngoài. Hình chóp trên cạnh dài có diện tích $5/2$; các hình chóp trên hai cạnh còn lại, có diện tích $1$ và $1/2$, mang dấu của $h$, là dấu âm, và $5/2 - 1 - 1/2 = 1$.
:::

## Các mặt tối đa cân bằng

::: proposition prop:mixv-closed (Các mặt tối đa cân bằng) {lean="none: Mathlib không có mặt của đa diện lồi"}
Với mỗi đa diện lồi khác rỗng $P$ trong $\mathbb{R}^n$,
$$ \sum_{u \in U(P)} |F(P, u)|_{n-1} \, u = 0 . $$ {#eq:mixv-closed}
:::

::: proof
Với $\dim P \le n - 1$ điều này hiển nhiên, nên cho $\dim P = n$. Cố định một vectơ đơn vị $w$. Ta chứng minh $\sum_u \langle u, w \rangle |F(P, u)|_{n-1} = 0$. Gọi $\pi$ là phép chiếu trực giao lên $w^\perp$.

*Bước 1.* Với $u \in S^{n-1}$ và một tập $A$ trong một siêu phẳng trực giao với $u$, ta có $|\pi(A)|_{n-1} = |\langle u, w \rangle| \, |A|_{n-1}$. Nếu $u = \pm w$, thì $\pi$ dời $A$ bằng một phép tịnh tiến. Nếu không, gọi $e_1$ là một vectơ đơn vị trong $u^\perp \cap \operatorname{span}(u, w)$, và gọi $e_2, \dots, e_{n-1}$ là một cơ sở trực chuẩn của $u^\perp \cap w^\perp$. Ánh xạ $\pi$ giữ nguyên $e_2, \dots, e_{n-1}$, và $\pi e_1 = e_1 - \langle e_1, w \rangle w$ trực giao với chúng. Trong mặt phẳng $\operatorname{span}(u, w)$ ta có $w = \langle w, e_1 \rangle e_1 + \langle w, u \rangle u$, nên $|\pi e_1|^2 = 1 - \langle e_1, w \rangle^2 = \langle u, w \rangle^2$. Trong các cơ sở trực chuẩn, ánh xạ tuyến tính $\pi : u^\perp \to w^\perp$ là $\operatorname{diag}(|\langle u, w \rangle|, 1, \dots, 1)$, và @thm:cvar-linear cho khẳng định.

*Bước 2.* Đặt $D = \pi(P)$ và $U_+ = \{ u \in U(P) : \langle u, w \rangle > 0 \}$. Với $y \in D$, điểm trên cùng của $P$ phía trên $y$ là $x = y + bw$ với $b$ lớn nhất. Với mỗi $\varepsilon > 0$, điểm $x + \varepsilon w$ nằm ngoài $P$, nên theo @eq:mixv-facets nó vi phạm một trong số hữu hạn bất đẳng thức. Có một $u$ dùng được cho một dãy $\varepsilon \to 0$, và khi đó $\langle x, u \rangle = h_P(u)$ và $\langle w, u \rangle > 0$. Vậy các tập $\pi(F(P, u))$, $u \in U_+$, phủ $D$. Mỗi điểm $x$ của một mặt như vậy là điểm trên cùng phía trên $\pi(x)$, vì $\langle x + \varepsilon w, u \rangle > h_P(u)$. Vậy nếu $y$ nằm trong hai trong số các tập này, thì điểm trên cùng của nó nằm trong giao của hai mặt tối đa, một mặt có số chiều không quá $n - 2$ (@prop:pltp-faces). Hình chiếu của các giao này là các tập có độ đo không. Theo Bước 1, $\sum_{u \in U_+} \langle u, w \rangle |F(P, u)|_{n-1} = |D|_{n-1}$.

*Bước 3.* Theo cùng cách, các điểm dưới cùng cho $\sum_{u \in U_-} |\langle u, w \rangle| |F(P, u)|_{n-1} = |D|_{n-1}$, với $U_- = \{ u : \langle u, w \rangle < 0 \}$. Hiệu của hai đẳng thức là khẳng định.
:::

Theo ngôn ngữ vật lý, các lực ép từ bên ngoài lên các mặt của một hộp kín có tổng bằng $0$.

::: check chk:mixv-cones

1. Kiểm tra @eq:mixv-cone cho hình vuông $[0, 1]^2$ và cho hình vuông $[-1/2, 1/2]^2$.
2. Kiểm tra @eq:mixv-closed cho tứ diện $\operatorname{conv}\{ 0, e_1, e_2, e_3 \}$.
3. Trong Bước 2 của chứng minh @prop:mixv-closed, một mặt tối đa có $\langle u, w \rangle = 0$ nằm ở đâu?
:::
