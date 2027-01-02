---
title: "Tựa thể và mặt phẳng tịnh tiến"
source: content/G25-incidence-geometry-and-buildings/06-non-desarguesian-planes/03-ndpl-quasifield.md
source_hash: "0fb72fe5"
translator: agent
reviewed_by: ""
---

Mặt phẳng của Mục 6.1 có một nhóm lớn các phép cộng tuyến: các ánh xạ $(x, y) \mapsto (x + u, y + v)$. Trong mục này, ta chỉ ra rằng các ánh xạ này tồn tại khi và chỉ khi $T(m, x, b) = m \circ x + b$ với một phép nhân $\circ$ phân phối từ bên trái. Sau đó ta tìm các phép cộng tuyến mà các luật khác cho. Các tập $R$ có thể vô hạn, nên không bước nào đếm các phần tử.

Nhắc lại từ Chương 2 rằng $\Gamma(C, l)$ là nhóm các phép cộng tuyến cố định mỗi điểm của $l$ và mỗi đường thẳng qua $C$. Mặt phẳng là $(C, l)$-bắc cầu nếu điều sau đúng với mỗi đường thẳng $m \ne l$ qua $C$. Với hai điểm bất kỳ $P$, $P'$ của $m$ không phải là $C$ và không nằm trên $l$, có một phần tử của $\Gamma(C, l)$ biến $P$ thành $P'$ (@def:dsrg-transitive).

::: definition def:ndpl-translation-plane (Mặt phẳng tịnh tiến) {lean="none: Mathlib has no central collineations of a plane; the tie waits for Math3/G25/Ch06NonDesarguesianPlanes.lean"}
Giả sử $l$ là một đường thẳng của một mặt phẳng xạ ảnh $\Pi$. Khi đó $\Pi$ là một **mặt phẳng tịnh tiến** đối với $l$ nếu $\Pi$ là $(C, l)$-bắc cầu với mỗi điểm $C$ của $l$. Ta cũng nói rằng $l$ là một đường thẳng tịnh tiến của $\Pi$. Khi đó các phép elation với trục $l$, cùng với $1$, được gọi là các phép tịnh tiến.
:::

Theo @lem:dsrg-translations, các phép tịnh tiến tạo thành một nhóm abel $T$, và với hai điểm bất kỳ $P$, $P'$ ngoài $l$, có đúng một phép tịnh tiến biến $P$ thành $P'$. Một mặt phẳng afin được gọi là một mặt phẳng tịnh tiến nếu bổ sung xạ ảnh của nó là một mặt phẳng tịnh tiến đối với đường thẳng ở vô cực.

::: definition def:ndpl-quasifield (Tựa thể, gần trường) {lean="none: Mathlib has no quasifields; the tie waits for Math3/G25/Ch06NonDesarguesianPlanes.lean"}
Một **tựa thể** là một tập $Q$ với hai phép toán $+$ và $\circ$ có các tính chất sau.

1. $(Q, +)$ là một nhóm abel với phần tử trung hòa $0$.
2. $0 \circ x = x \circ 0 = 0$ với mỗi $x$.
3. Có một phần tử $1 \ne 0$ với $1 \circ x = x \circ 1 = x$ với mỗi $x$.
4. $a \circ (x + y) = a \circ x + a \circ y$ với mọi $a$, $x$, $y$.
5. Nếu $a \ne 0$, thì với mỗi $c$, phương trình $x \circ a = c$ có đúng một nghiệm $x$.
6. Nếu $m \ne m'$, thì với mỗi $c$, phương trình $m \circ x = m' \circ x + c$ có đúng một nghiệm $x$.

Một tựa thể trong đó $\circ$ có tính kết hợp được gọi là một gần trường.
:::

Với $m' = 0$, tính chất 6 nói rằng với $a \ne 0$, phương trình $a \circ x = c$ có đúng một nghiệm. Ta viết $m \circ x + b$ để chỉ $(m \circ x) + b$. Một vành chia là một tựa thể, vì $m x = m' x + c$ nghĩa là $(m - m') x = c$. Theo Mục 6.1, phép nhân @eq:ndpl-nine biến $\mathbb{F}_9$ thành một gần trường, và gần trường này không phải là một vành chia. Nếu $Q$ hữu hạn, thì tính chất 6 suy ra từ các tính chất khác: ánh xạ $x \mapsto m \circ x - m' \circ x$ là đơn ánh, vì theo tính chất 5, $m \circ d = m' \circ d$ với $d \ne 0$ cho $m = m'$, và theo tính chất 4, $m \circ x - m \circ y = m \circ (x - y)$.

Trong một gần trường, mỗi $a \ne 0$ có một phần tử nghịch đảo từ cả hai phía. Cho $a'$ là nghiệm của $x \circ a = 1$. Khi đó $(a \circ a') \circ a = a \circ (a' \circ a) = a = 1 \circ a$, nên theo tính chất 5, $a \circ a' = 1$. Ta viết $a^{-1} = a'$.

## Các phép tịnh tiến

::: theorem thm:ndpl-quasifield (Tựa thể cho mặt phẳng tịnh tiến) {lean="none: this library has not stated it yet"}
1. Giả sử $Q$ là một tựa thể. Khi đó $T(m, x, b) = m \circ x + b$ biến $Q$ thành một vành tam phân phẳng. Mặt phẳng $\Pi(Q)$ của vành này là một mặt phẳng tịnh tiến đối với $l_\infty$, và các phép tịnh tiến là các ánh xạ $\tau_{u, v} \colon (x, y) \mapsto (x + u, y + v)$ cố định mỗi điểm của $l_\infty$.
2. Giả sử $\Pi$ là một mặt phẳng có bốn điểm $O$, $X$, $Y$, $J$ và vành tam phân phẳng $(R, T)$ của nó như trong @thm:ndpl-ternary. Giả sử $\Pi$ là một mặt phẳng tịnh tiến đối với $l_\infty = XY$. Khi đó có các phép toán $+$ và $\circ$ trên $R$ biến $R$ thành một tựa thể, với các phần tử $0$ và $1$ của $R$, sao cho $T(m, x, b) = m \circ x + b$ với mọi $m$, $x$, $b$.
:::

::: proof
*Phần 1, vành tam phân.* Ta kiểm tra các quy tắc của @def:ndpl-ternary. Các quy tắc 1 và 2 suy ra từ các tính chất 2 và 3 của một tựa thể. Quy tắc 3: $m \circ x + b = m' \circ x + b'$ nghĩa là $m \circ x = m' \circ x + (b' - b)$, và theo tính chất 6, phương trình này có đúng một nghiệm. Quy tắc 4: $b = y - m \circ x$. Quy tắc 5: giả sử $x \ne x'$. Theo tính chất 4, $m \circ x = m \circ (x - x') + m \circ x'$. Vậy hai phương trình $m \circ x + b = y$ và $m \circ x' + b = y'$ đúng khi và chỉ khi $m \circ (x - x') = y - y'$ và $b = y' - m \circ x'$. Theo tính chất 5, có đúng một $m$ như vậy, và khi đó có đúng một $b$.

*Phần 1, các phép tịnh tiến.* Cho $u, v \in Q$, và cho $\tau = \tau_{u, v}$ cố định mỗi điểm của $l_\infty$. Điểm $(x, m \circ x + b)$ của $[m, b]$ được biến thành $(x + u, m \circ x + b + v)$. Đặt $x' = x + u$. Theo tính chất 4, $m \circ x = m \circ x' - m \circ u$. Vì $+$ giao hoán, ảnh là $(x', m \circ x' + b')$ với $b' = b + v - m \circ u$. Vậy $\tau$ biến $[m, b]$ lên $[m, b']$. Ánh xạ này biến $[c]$ lên $[c + u]$ và biến $l_\infty$ lên chính nó. Ánh xạ này là một song ánh trên các điểm với ánh xạ ngược $\tau_{-u, -v}$, nên là một phép cộng tuyến, và phép cộng tuyến này cố định mỗi điểm của $l_\infty$.

Cho $C = (m)$. Với $u \in Q$, ánh xạ $\tau_{u, m \circ u}$ biến mỗi đường thẳng $[m, b]$ lên $[m, b + m \circ u - m \circ u] = [m, b]$. Vậy ánh xạ này cố định mỗi đường thẳng qua $(m)$, và thuộc $\Gamma((m), l_\infty)$. Cho $P = (x, m \circ x + b)$ và $P' = (x', m \circ x' + b)$ là các điểm của $[m, b]$, và $u = x' - x$. Khi đó theo tính chất 4, $\tau_{u, m \circ u}(P) = (x', m \circ x + m \circ u + b) = P'$. Với $C = (\infty)$, các ánh xạ $\tau_{0, v}$ cố định mỗi đường thẳng $[c]$, và $\tau_{0, y' - y}$ biến $(c, y)$ thành $(c, y')$. Vậy $\Pi(Q)$ là $(C, l_\infty)$-bắc cầu với mỗi $C$ trên $l_\infty$. Theo @lem:dsrg-translations, một phép elation với trục $l_\infty$ biến $(0, 0)$ thành $(u, v)$ là duy nhất, nên các phép tịnh tiến là các ánh xạ $\tau_{u, v}$.

*Phần 2, phép cộng.* Cho $T$ là nhóm các phép tịnh tiến. Với $v \in R$, cho $\beta_v \in T$ là phép tịnh tiến với $\beta_v(0, 0) = (0, v)$. Phép tịnh tiến này cố định $Y$, là điểm nằm trên trục của nó, và tâm của nó là $Y$ nếu $v \ne 0$. Vậy $\beta_v$ biến mỗi đường thẳng $[c]$ lên chính nó. Phép tịnh tiến này cũng cố định $X$, nên biến mỗi đường thẳng qua $X$ khác $l_\infty$ lên một đường thẳng như vậy. Theo quy tắc 1, các đường thẳng này là các đường thẳng $[0, y]$. Điểm $(x, y)$ là điểm chung của $[x]$ và $[0, y]$. Vậy có một ánh xạ $h_v \colon R \to R$ với $\beta_v(x, y) = (x, h_v(y))$ với mọi $x$ và $y$, và $h_v(0) = v$. Đường thẳng $[m, b]$ đi qua $(m)$ và $(0, b)$, nên ảnh của nó đi qua $(m)$ và $(0, h_v(b))$, và ảnh đó là $[m, h_v(b)]$. Ảnh của điểm $(x, T(m, x, b))$ nằm trên đường thẳng ảnh này, nên
$$ h_v\bigl(T(m, x, b)\bigr) = T\bigl(m, x, h_v(b)\bigr) . $$ {#eq:ndpl-vertical}
Ta định nghĩa $y + v = h_v(y)$ và $m \circ x = T(m, x, 0)$. Khi đó @eq:ndpl-vertical với $b = 0$ nói rằng $T(m, x, v) = m \circ x + v$.

Bây giờ $\beta_0 = 1$, nên $y + 0 = y$, và $0 + v = h_v(0) = v$. Phép tịnh tiến $\beta_w \beta_v$ biến $(0, 0)$ thành $\beta_w(0, v) = (0, v + w)$. Theo tính duy nhất trong @lem:dsrg-translations, $\beta_w \beta_v = \beta_{v + w}$, và do đó $(y + v) + w = y + (v + w)$. Ánh xạ ngược của $\beta_v$ cố định $[0]$, nên là $\beta_{v'}$ với một $v'$ nào đó, và $\beta_{v + v'} = \beta_{v'} \beta_v = 1$ cho $v + v' = 0$. Theo @lem:dsrg-translations, nhóm $T$ là nhóm abel. Vậy $\beta_{v + w} = \beta_w \beta_v = \beta_v \beta_w = \beta_{w + v}$, và áp dụng cho $(0, 0)$, điều này cho $v + w = w + v$. Vậy $(R, +)$ là một nhóm abel với phần tử trung hòa $0$. Ánh xạ $v \mapsto \beta_v$ là một đẳng cấu từ nhóm này lên nhóm các phép tịnh tiến có tâm $Y$.

*Phần 2, luật phân phối trái.* Với $u \in R$, cho $\alpha_u \in T$ là phép tịnh tiến với $\alpha_u(0, 0) = (u, 0)$. Tâm của phép tịnh tiến này là $X$ nếu $u \ne 0$, nên nó cố định mỗi đường thẳng $[0, y]$, và nó biến các đường thẳng qua $Y$ thành các đường thẳng qua $Y$. Vậy $\alpha_u(x, y) = (k_u(x), y)$ với một ánh xạ $k_u \colon R \to R$. Ảnh của $[m, 0]$ đi qua $(m)$ và $(u, 0)$, nên ảnh đó là $[m, b']$ với $m \circ u + b' = 0$. Ảnh $(k_u(x), m \circ x)$ của điểm $(x, m \circ x)$ nằm trên đường thẳng ảnh này, nên
$$ m \circ x = m \circ k_u(x) - m \circ u . $$ {#eq:ndpl-horizontal}
Với $m = 1$, điều này cho $k_u(x) = x + u$. Khi đó @eq:ndpl-horizontal nói rằng $m \circ (x + u) = m \circ x + m \circ u$.

*Phần 2, các tính chất khác.* Theo quy tắc 1, $0 \circ x = T(0, x, 0) = 0$ và $x \circ 0 = T(x, 0, 0) = 0$. Theo quy tắc 2, $1 \circ x = x$ và $x \circ 1 = x$. Giả sử $a \ne 0$. Theo quy tắc 5 cho các điểm $(0, 0)$ và $(a, c)$, có đúng một cặp $(m, b)$ với $T(m, 0, b) = 0$ và $T(m, a, b) = c$. Phương trình thứ nhất nói rằng $b = 0$, nên có đúng một $m$ với $m \circ a = c$. Theo quy tắc 3 với $b = 0$ và $b' = c$, với $m \ne m'$, có đúng một $x$ với $m \circ x = m' \circ x + c$. Vậy $R$ là một tựa thể.
:::

Phép cộng của phần 2 là $x + b = T(1, x, b)$, và phép nhân là $m \circ x = T(m, x, 0)$. Vậy cả hai phép toán đều được xác định bởi $T$, và chứng minh cho thấy nhiều hơn: nếu $\Pi$ là một mặt phẳng tịnh tiến đối với $l_\infty$, thì mỗi cách tọa độ hóa với $l_\infty = XY$ cho một tựa thể.

Mặt phẳng Moulton không phải là một mặt phẳng tịnh tiến đối với $l_\infty$. Nếu không, tựa thể của phần 2 sẽ có phép cộng $T(1, x, b) = x + b$ và phép nhân $T(m, x, 0)$ của @eq:ndpl-moulton. Theo @ex:ndpl-moulton, phép nhân này không phân phối từ bên trái.

## Phép trượt và tính kết hợp

Các luật khác của một vành chia cho các phép cộng tuyến có tâm khác. Nhắc lại rằng $X = (0)$ và $Y = (\infty)$, rằng trục $x$ là $[0, 0]$, và rằng trục $y$ là $[0]$.

::: proposition prop:ndpl-associative (Tính kết hợp và hai loại phép vị tự xạ ảnh) {lean="none: this library has not stated it yet"}
Giả sử $Q$ là một tựa thể. Các điều sau là tương đương.

1. Phép nhân $\circ$ có tính kết hợp, tức là $Q$ là một gần trường.
2. $\Pi(Q)$ là $((\infty), [0, 0])$-bắc cầu.
3. $\Pi(Q)$ là $((0), [0])$-bắc cầu.
:::

::: proof
*1 kéo theo 2.* Giả sử $a \ne 0$, và đặt $h_a(x, y) = (x, a \circ y)$, $h_a(m) = (a \circ m)$ và $h_a(\infty) = (\infty)$. Theo tính chất 4 và tính kết hợp,
$$ a \circ (m \circ x + b) = (a \circ m) \circ x + a \circ b , $$ {#eq:ndpl-h}
nên $h_a$ biến $[m, b]$ lên $[a \circ m, a \circ b]$. Ánh xạ này biến mỗi $[c]$ lên chính nó và biến $l_\infty$ lên chính nó. Ánh xạ này là một song ánh trên các điểm với ánh xạ ngược $h_{a^{-1}}$, nên là một phép cộng tuyến. Phép cộng tuyến này cố định mỗi điểm $(x, 0)$ và điểm $(0)$ của $[0, 0]$, và mỗi đường thẳng qua $(\infty)$. Vậy $h_a \in \Gamma((\infty), [0, 0])$. Các đường thẳng qua $(\infty)$ là các đường thẳng $[c]$ và $l_\infty$. Trên $[c]$, lấy $(c, y)$ và $(c, y')$ với $y, y' \ne 0$. Theo tính chất 5, cho $a$ là nghiệm của $a \circ y = y'$. Khi đó $a \ne 0$ và $h_a(c, y) = (c, y')$. Trên $l_\infty$, lấy $(m)$ và $(m')$ với $m, m' \ne 0$, và lấy $a$ với $a \circ m = m'$.

*2 kéo theo 1.* Giả sử $a \ne 0$. Theo 2, có $h \in \Gamma((\infty), [0, 0])$ với $h(0, 1) = (0, a)$, vì cả hai điểm nằm trên $[0]$ và không nằm trên $[0, 0]$. Ánh xạ $h$ cố định mỗi đường thẳng $[x]$, và cố định $(0)$, nên biến mỗi đường thẳng $[0, y]$ lên một đường thẳng $[0, y']$. Vậy $h(x, y) = (x, \varphi(y))$ với một ánh xạ $\varphi$ thỏa $\varphi(0) = 0$ và $\varphi(1) = a$. Đường thẳng $l_\infty$ đi qua tâm, nên $h$ biến $(m)$ thành một điểm $(m')$. Ánh xạ $h$ cố định $O$, nên biến $[m, 0]$ lên $[m', 0]$, và $\varphi(m \circ x) = m' \circ x$ với mọi $x$. Với $x = 1$, ta được $m' = \varphi(m)$. Vậy $\varphi(m \circ x) = \varphi(m) \circ x$ với mọi $m$ và $x$. Với $m = 1$, điều này cho $\varphi(x) = a \circ x$. Vậy $a \circ (m \circ x) = (a \circ m) \circ x$. Với $a = 0$, cả hai vế bằng $0$.

*1 kéo theo 3.* Giả sử $a \ne 0$, và đặt $g_a(x, y) = (a \circ x, y)$, $g_a(m) = (m \circ a^{-1})$ và $g_a(\infty) = (\infty)$. Điểm $(x, m \circ x + b)$ được biến thành $(a \circ x, m \circ x + b)$, và theo tính kết hợp, $m \circ x = (m \circ a^{-1}) \circ (a \circ x)$. Vậy $g_a$ biến $[m, b]$ lên $[m \circ a^{-1}, b]$. Ánh xạ này biến $[c]$ lên $[a \circ c]$ và biến $l_\infty$ lên chính nó, và có ánh xạ ngược $g_{a^{-1}}$. Vậy ánh xạ này là một phép cộng tuyến. Phép cộng tuyến này cố định mỗi điểm $(0, y)$ và $(\infty)$ của $[0]$, và mỗi đường thẳng qua $(0)$: các đường thẳng $[0, b]$ và $l_\infty$. Vậy $g_a \in \Gamma((0), [0])$. Trên $[0, b]$, lấy $(x, b)$ và $(x', b)$ với $x, x' \ne 0$, và cho $a$ là nghiệm của $a \circ x = x'$. Trên $l_\infty$, lấy $(m)$ và $(m')$ với $m, m' \ne 0$. Cho $z$ là nghiệm của $m \circ z = m'$, nên $z \ne 0$, và đặt $a = z^{-1}$.

*3 kéo theo 1.* Giả sử $a \ne 0$. Theo 3, có $g \in \Gamma((0), [0])$ với $g(1, 1) = (a, 1)$, vì cả hai điểm nằm trên $[0, 1]$ và không nằm trên $[0]$. Ánh xạ $g$ cố định mỗi đường thẳng $[0, y]$, và cố định $(\infty)$, nên biến mỗi đường thẳng $[x]$ lên một đường thẳng $[x']$. Vậy $g(x, y) = (\psi(x), y)$ với $\psi(0) = 0$ và $\psi(1) = a$. Ánh xạ $g$ biến $(m)$ thành một điểm $(m'')$ nào đó, và cố định $O$, nên biến $[m, 0]$ lên $[m'', 0]$. Vậy $m'' \circ \psi(x) = m \circ x$ với mọi $x$. Với $x = 1$, ta được $m'' \circ a = m$. Với $m = a$, ta được $m'' = 1$, nên $\psi(x) = a \circ x$. Vậy $m'' \circ (a \circ x) = (m'' \circ a) \circ x$ với mọi $x$. Khi $m$ chạy khắp $Q$, nghiệm $m''$ của $m'' \circ a = m$ chạy khắp $Q$, nên $n \circ (a \circ x) = (n \circ a) \circ x$ với mọi $n$ và $x$.
:::

Các phần tử của $\Gamma((\infty), [0, 0])$ và $\Gamma((0), [0])$ là các phép vị tự xạ ảnh, vì tâm không nằm trên trục. Các phép cộng tuyến $(x, y) \mapsto (x, y + a \circ x)$ được gọi là các phép trượt. Các phép trượt cần luật phân phối phải, và @exr:ndpl-dual-translation hỏi các phép trượt cho điều gì.

## Gốc tọa độ và hình Desargues

::: corollary cor:ndpl-desarguesian (Khi nào một mặt phẳng tịnh tiến là mặt phẳng Desargues) {lean="none: this library has not stated it yet"}
Giả sử $Q$ là một tựa thể, và $O = (0, 0)$. Các điều sau là tương đương.

1. $Q$ là một vành chia: $\circ$ có tính kết hợp và $(x + y) \circ a = x \circ a + y \circ a$ với mọi $x$, $y$, $a$.
2. $\Pi(Q)$ là $(O, l_\infty)$-bắc cầu.
3. $\Pi(Q)$ là mặt phẳng Desargues.
:::

::: proof
*1 kéo theo 2.* Giả sử $a \ne 0$, đặt $k_a(x, y) = (x \circ a, y \circ a)$, và cho $k_a$ cố định mỗi điểm của $l_\infty$. Theo luật phân phối phải và tính kết hợp, $(m \circ x + b) \circ a = m \circ (x \circ a) + b \circ a$. Vậy $k_a$ biến $[m, b]$ lên $[m, b \circ a]$, và biến $[c]$ lên $[c \circ a]$. Ánh xạ này có ánh xạ ngược $k_{a^{-1}}$, nên là một phép cộng tuyến. Phép cộng tuyến này cố định mỗi đường thẳng qua $O$: các đường thẳng $[m, 0]$ và $[0]$. Vậy $k_a \in \Gamma(O, l_\infty)$. Trên $[m, 0]$, lấy $(x, m \circ x)$ và $(x', m \circ x')$ với $x, x' \ne 0$, và đặt $a = x^{-1} \circ x'$. Khi đó $k_a$ biến điểm thứ nhất thành điểm thứ hai. Trên $[0]$, lấy $(0, y)$ và $(0, y')$ với $y, y' \ne 0$, và $a = y^{-1} \circ y'$.

*2 kéo theo 1.* Giả sử $a \ne 0$. Theo 2, có $k \in \Gamma(O, l_\infty)$ với $k(1, 1) = (a, a)$, vì cả hai điểm nằm trên $[1, 0]$. Ánh xạ $k$ cố định $X$ và $Y$, nên biến các đường thẳng qua $Y$ thành các đường thẳng qua $Y$ và các đường thẳng qua $X$ thành các đường thẳng qua $X$. Vậy $k(x, y) = (\kappa_1(x), \kappa_2(y))$. Ánh xạ $k$ cố định đường thẳng $[1, 0]$ qua $O$, có các điểm là các điểm $(x, x)$, nên $\kappa_1 = \kappa_2$. Ta viết $\kappa$ cho ánh xạ này. Khi đó $\kappa(0) = 0$ và $\kappa(1) = a$. Đường thẳng $[m, 0]$ đi qua $O$, nên được cố định, và $\kappa(m \circ x) = m \circ \kappa(x)$. Với $x = 1$, điều này cho $\kappa(m) = m \circ a$, và do đó $(m \circ x) \circ a = m \circ (x \circ a)$. Đường thẳng $[1, b]$ được biến thành đường thẳng qua $(1)$ và $(0, \kappa(b))$, tức là $[1, \kappa(b)]$. Vậy $\kappa(x + b) = \kappa(x) + \kappa(b)$, tức là $(x + b) \circ a = x \circ a + b \circ a$. Với $a = 0$, cả hai luật đều đúng. Vậy $Q$ là một vành có $1$ trong đó mỗi $a \ne 0$ có phần tử nghịch đảo, tức là một vành chia.

*2 kéo theo 3.* Theo @thm:ndpl-quasifield, mặt phẳng $\Pi(Q)$ là $(C, l_\infty)$-bắc cầu với mỗi $C$ trên $l_\infty$, và theo 2, mặt phẳng này là $(O, l_\infty)$-bắc cầu. Theo phần 1 của @thm:dsrg-coordinates, mặt phẳng này đẳng cấu với $\mathbf{P}^2(D)$ với một vành chia $D$. Theo @thm:dsrg-desargues, mặt phẳng này là mặt phẳng Desargues.

*3 kéo theo 2.* Theo @cor:dsrg-all, một mặt phẳng Desargues là $(C, l)$-bắc cầu với mỗi điểm $C$ và mỗi đường thẳng $l$.
:::

Vậy mặt phẳng của Mục 6.1 là một mặt phẳng tịnh tiến đối với $l_\infty$. Mặt phẳng này là $((\infty), [0, 0])$-bắc cầu và $((0), [0])$-bắc cầu, vì phép nhân có tính kết hợp. Mặt phẳng này không phải là $(O, l_\infty)$-bắc cầu, và không phải là mặt phẳng Desargues, vì luật phân phối phải không đúng. Đây là một chứng minh thứ hai rằng mặt phẳng này không phải là mặt phẳng Desargues, và chứng minh này không cần tìm một hình mở.

Nhóm phép tịnh tiến $T$ của $\Pi(Q)$ là nhóm $Q \times Q$ với phép cộng các cặp. Chương 2 đã hỏi về các số kéo giãn mọi phép tịnh tiến và giữ nguyên phương của chúng. Ở đây các số đó tạo thành một tập con của $Q$, và Mục 6.4 tính tập con này.

::: check chk:ndpl-quasifield
1. Trong mặt phẳng của Mục 6.1, hãy nêu phép tịnh tiến biến $(1, 2)$ thành $(i, 0)$, và tìm tâm của phép tịnh tiến đó.
2. Những tính chất nào của @def:ndpl-quasifield không đúng cho các số nguyên với phép cộng và phép nhân thông thường?
3. Trong chứng minh của "2 kéo theo 1" trong @prop:ndpl-associative, vì sao $h$ biến đường thẳng $[0, y]$ lên một đường thẳng $[0, y']$?
:::
