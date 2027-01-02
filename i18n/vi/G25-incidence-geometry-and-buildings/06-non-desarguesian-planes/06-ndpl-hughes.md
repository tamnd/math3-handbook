---
title: "Gần trường và các mặt phẳng Hughes"
source: content/G25-incidence-geometry-and-buildings/06-non-desarguesian-planes/06-ndpl-hughes.md
source_hash: "a156eb81"
translator: agent
reviewed_by: ""
---

Mỗi mặt phẳng của các Mục 6.3 đến 6.5 có một đường thẳng tịnh tiến, và một tựa thể mô tả mặt phẳng từ đường thẳng đó. Năm 1957, D. R. Hughes tìm được các mặt phẳng cấp $q^2$, với mỗi lũy thừa $q$ của một số nguyên tố lẻ, trong đó không đường thẳng nào là một đường thẳng tịnh tiến [@hughes1957]. Mỗi mặt phẳng đó chứa $\mathbf{P}^2(\mathbb{F}_q)$ như một mặt phẳng con Baer. Với $q = 3$, mặt phẳng của Hughes là mặt phẳng cấp $9$ mà Oswald Veblen và Joseph Wedderburn đưa ra năm 1907 [@hughes1957, Section 1]. Mục này dựng các mặt phẳng đó và chứng minh rằng chúng là các mặt phẳng.

## Gần trường cấp q²

::: proposition prop:ndpl-near-field (Gần trường cấp q²) {lean="none: Mathlib has GaloisField p n, but no product that depends on the square class"}
Giả sử $q$ là một lũy thừa của một số nguyên tố lẻ, $F = \mathbb{F}_q$ và $E = \mathbb{F}_{q^2}$. Trên tập $E$, giữ nguyên phép cộng, và định nghĩa
$$ a \circ b = \begin{cases} a b & \text{nếu } a = 0 \text{ hoặc } a \text{ là một bình phương trong } E, \\ a b^q & \text{nếu } a \text{ không phải là bình phương trong } E. \end{cases} $$ {#eq:ndpl-near-field}
Khi đó $\mathcal{N} = (E, +, \circ)$ là một gần trường, và không phải là một vành chia. Với $c \in F$ và mọi $x, y \in E$, ta có $c \circ x = x \circ c = c x$ và $(x + y) \circ c = x \circ c + y \circ c$.
:::

::: proof
Ta theo các bước của Mục 6.1, với $b \mapsto b^q$ thay cho $b \mapsto b^3$. Ánh xạ này là một tự đẳng cấu cấp $2$ của $E$ cố định đúng các phần tử của $F$, như trong Mục 6.5. Cho $\varphi_a$ là ánh xạ đồng nhất của $E$ nếu $a = 0$ hoặc $a$ là một bình phương, và là ánh xạ $b \mapsto b^q$ trong trường hợp còn lại. Khi đó $a \circ b = a \, \varphi_a(b)$.

Theo @prop:ffld-generators, nhóm $E^\times$ là nhóm cyclic có cấp chẵn $q^2 - 1$. Vậy các bình phương là các lũy thừa chẵn của một phần tử sinh, có $(q^2 - 1)/2$ bình phương, và các lớp bình phương nhân với nhau như trong Mục 6.1. Phần tử $b^q = b \cdot b^{q - 1}$ có cùng lớp bình phương với $b$, vì $q - 1$ chẵn và $b^{q - 1} = (b^{(q - 1)/2})^2$. Vậy $a \circ b$ có cùng lớp bình phương với $a b$, và $\varphi_{a \circ b} = \varphi_a \varphi_b$ với $a, b \ne 0$. Bây giờ các bước 1 đến 4 của Mục 6.1 vẫn đúng từng chữ. Các bước này cho các phần tử đơn vị, luật phân phối trái, luật kết hợp @eq:ndpl-nine-assoc, và nghiệm duy nhất của $a \circ x = c$ và $x \circ a = c$ với $a \ne 0$. Tính chất 6 của @def:ndpl-quasifield suy ra từ các tính chất khác, vì $E$ hữu hạn, như ta đã thấy trong Mục 6.3. Vậy $\mathcal{N}$ là một gần trường.

Cho $c \in F$. Nếu $c \ne 0$, thì $c$ là một bình phương trong $E$. Thật vậy, $F^\times$ là tập các phần tử thỏa $x^{q - 1} = 1$, nên $F^\times$ được sinh bởi $g^{q + 1}$ với một phần tử sinh $g$ của $E^\times$, và $q + 1$ chẵn. Vậy $c \circ x = c x$. Ngoài ra $x \circ c = x \varphi_x(c) = x c$, vì $c^q = c$. Vậy $(x + y) \circ c = (x + y) c = x \circ c + y \circ c$.

Luật phân phối phải không đúng. Trước hết, có các bình phương $x$ và $y$ sao cho $x + y$ không phải là bình phương. Nếu không, tập gồm các bình phương và $0$ sẽ đóng với phép cộng, và một tập con khác rỗng của một nhóm hữu hạn đóng với phép toán của nhóm là một nhóm con. Nhóm con đó sẽ có $(q^2 + 1)/2$ phần tử, và số này không phải là ước của $q^2$, vì số này nằm thực sự giữa $q^2/2$ và $q^2$. Điều này mâu thuẫn với định lý Lagrange. Bây giờ lấy $x$ và $y$ như vậy, và $c \notin F$. Khi đó $(x + y) \circ c = (x + y) c^q$, nhưng $x \circ c + y \circ c = (x + y) c$. Hai phần tử này khác nhau, vì $x + y \ne 0$ và $c^q \ne c$. Vậy $\mathcal{N}$ không phải là một vành chia.
:::

Với $q = 3$, đây là gần trường của Mục 6.1. Hughes dựng các mặt phẳng của ông từ một gần trường trái cấp $q^2$ có tâm là một trường $F$ cấp $q$ [@hughes1957, Section 2]. Ta chỉ dùng các tính chất của $F$ trong câu cuối của mệnh đề.

## Mặt phẳng

Ta viết các phần tử của $\mathcal{N}^3$ dưới dạng hàng $v = (v_1, v_2, v_3)$, và $k \circ v = (k \circ v_1, k \circ v_2, k \circ v_3)$ với $k \in \mathcal{N}$. Các ma trận có các phần tử trong $F$ tác động từ bên phải. Phép tính sau đây làm cho mọi thứ hoạt động. Cho $k \in \mathcal{N}$. Ánh xạ $x \mapsto k \circ x$ bảo toàn phép cộng, và với $c \in F$, ta có
$$ (k \circ x) c = (k \circ x) \circ c = k \circ (x \circ c) = k \circ (x c) . $$
Vậy $x \mapsto k \circ x$ là một ánh xạ tuyến tính của $E$ trên $F$. Do đó, với mỗi ma trận $M$ có các phần tử trong $F$ và mỗi cột $r \in F^3$,
$$ (k \circ v) M = k \circ (v M) \qquad \text{và} \qquad (k \circ v) r = k \circ (v r) . $$ {#eq:ndpl-hughes-linear}

Đặt $\nu = q^2 + q + 1$, số điểm của $\mathbf{P}^2(F)$. Ta cần một ma trận $A \in \mathrm{GL}_3(F)$ sao cho $A^\nu$ là một ma trận vô hướng và các lũy thừa $A^0, \dots, A^{\nu - 1}$ tác động chính quy trên các điểm của $\mathbf{P}^2(F)$, theo $F u \mapsto F u A$. Theo @thm:fnpl-singer, có một ma trận như vậy. Lấy một phần tử sinh $a$ của $\mathbb{F}_{q^3}^\times$ và cho $A$ là ma trận của ánh xạ $x \mapsto a x$ trong một cơ sở của $\mathbb{F}_{q^3}$ trên $F$. Khi đó $A^\nu$ là ma trận của $x \mapsto a^\nu x$, và $a^\nu$ nằm trong $F$, vì $(a^\nu)^{q - 1} = a^{q^3 - 1} = 1$.

::: definition def:ndpl-hughes (Mặt phẳng Hughes) {lean="none: Mathlib has no near-fields; the tie waits for Math3/G25/Ch06NonDesarguesianPlanes.lean"}
Giả sử $q$ là một lũy thừa của một số nguyên tố lẻ, $F = \mathbb{F}_q$, $\mathcal{N}$ là gần trường của @prop:ndpl-near-field, và $A$ là một ma trận như trên.

- Các điểm là các lớp $[v] = \{ k \circ v : k \in \mathcal{N}, \ k \ne 0 \}$ của các $v \in \mathcal{N}^3$ khác $0$.
- Với $t \in \mathcal{N}$, cho $L_t$ là tập các điểm $[(x, y, z)]$ với $x + y \circ t + z = 0$.
- Các đường thẳng là các tập $L_t A^e = \{ [v A^e] : [v] \in L_t \}$, với $t = 1$ hoặc $t \notin F$, và $0 \le e < \nu$.

Điểm $X$ nằm trên đường thẳng $L$ nếu $X \in L$. Các điểm và các đường thẳng tạo thành **mặt phẳng Hughes** cấp $q^2$.
:::

Định nghĩa này có nghĩa. Các phần tử khác $0$ của $\mathcal{N}$ tạo thành một nhóm với phép $\circ$, nên các lớp $[v]$ là các quỹ đạo của một nhóm, và các lớp này không chồng lên nhau. Mỗi lớp có $q^2 - 1$ phần tử: nếu $k \circ v = k' \circ v$ và $v_j \ne 0$, thì $k \circ v_j = k' \circ v_j$, và theo tính chất 5 của @def:ndpl-quasifield, $k = k'$. Điều kiện của $L_t$ không phụ thuộc vào phần tử đại diện, vì
$$ k \circ x + (k \circ y) \circ t + k \circ z = k \circ (x + y \circ t + z) $$
theo luật kết hợp và luật phân phối trái. Theo @eq:ndpl-hughes-linear, ma trận $A^e$ biến các lớp thành các lớp. Vậy có $(q^6 - 1)/(q^2 - 1) = q^4 + q^2 + 1$ điểm và $(q^2 - q + 1)(q^2 + q + 1) = q^4 + q^2 + 1$ đường thẳng. Tập $\{ (x, y, z) : x + y \circ t + z = 0 \}$ có $q^4$ phần tử, vì $y$ và $z$ tự do, nên mỗi đường thẳng có $(q^4 - 1)/(q^2 - 1) = q^2 + 1$ điểm.

::: theorem thm:ndpl-hughes (Các mặt phẳng Hughes) {lean="none: this library has not stated it yet"}
Giả sử $q$ là một lũy thừa của một số nguyên tố lẻ. Mặt phẳng Hughes cấp $q^2$ là một mặt phẳng xạ ảnh cấp $q^2$, và $q^4 + q^2 + 1$ đường thẳng $L_t A^e$ của nó là các tập điểm đôi một khác nhau. Các điểm $[u]$ với $u \in F^3$ và các đường thẳng $L_1 A^e$ tạo thành một mặt phẳng con Baer, và mặt phẳng con này đẳng cấu với $\mathbf{P}^2(\mathbb{F}_q)$.
:::

Kế hoạch của chứng minh:

1. Các điểm $[u]$ với $u \in F^3$ và các đường thẳng $u_1 r_1 + u_2 r_2 + u_3 r_3 = 0$ với $r \in F^3$ tạo thành một bản sao của $\mathbf{P}^2(F)$, và mỗi điểm khác nằm trên đúng một trong các đường thẳng này.
2. Một $F$-điểm $P$ và một điểm $X$ nằm ngoài các đường thẳng của bước 1 qua $P$ sinh ra một tập $S(P, X)$ gồm $q^2 + 1$ điểm.
3. Các đường thẳng $L_t A^e$ chính là các đường thẳng của bước 1 và các tập của bước 2.
4. P1 đúng trong bốn trường hợp, và P2 và P3 suy ra bằng phép đếm.

::: proof
Cố định $\theta \in E$ với $\theta \notin F$. Khi đó $1, \theta$ là một cơ sở của $E$ trên $F$, và mỗi $v \in E^3$ viết được duy nhất dưới dạng $v = a + \theta b$ với $a, b \in F^3$. Cho $R(v)$ là không gian con của $F^3$ sinh bởi $a$ và $b$. Nếu $g \colon E \to E$ là một ánh xạ tuyến tính trên $F$ và $g(v) = (g(v_1), g(v_2), g(v_3))$, thì $g(v) = g(1) a + g(\theta) b$. Viết $g(1)$ và $g(\theta)$ trong cơ sở $1, \theta$: cả hai phần của $g(v)$ đều nằm trong $R(v)$. Vậy $R(g(v)) \subseteq R(v)$. Với $g(x) = k \circ x$ và sau đó $g(x) = k^{-1} \circ x$, ta được $R(k \circ v) = R(v)$. Vậy $R(X) = R(v)$ được định nghĩa tốt với điểm $X = [v]$.

*Bước 1: $F$-điểm và $F$-đường.* Một $F$-điểm là một điểm $[u]$ với $u \in F^3$. Với $u \in F^3$ và $k \in \mathcal{N}$, ta có $k \circ u = k u$, vì $u_j^q = u_j$. Vậy $[u] = \{ k u : k \ne 0 \}$, và với $u, u' \in F^3$, $[u] = [u']$ khi và chỉ khi $F u = F u'$. Vậy các $F$-điểm là $q^2 + q + 1$ điểm của $\mathbf{P}^2(F)$. Điểm $X$ là một $F$-điểm khi và chỉ khi $\dim R(X) = 1$. Thật vậy, $R(u) = F u$. Ngược lại, nếu $a = \alpha u$ và $b = \beta u$ với $u \in F^3$, thì $v = (\alpha + \theta \beta) u$ nằm trong $[u]$.

Với một cột $r \in F^3$ khác $0$, cho $\ell_r$ là tập các điểm $[v]$ với $v r = 0$. Theo @eq:ndpl-hughes-linear, tập này không phụ thuộc vào phần tử đại diện. Ta gọi các tập này là các $F$-đường. Tập $\{ v : v r = 0 \}$ là một không gian con có số chiều $2$ của $E^3$, nên $\ell_r$ có $q^2 + 1$ điểm. Bây giờ $v r = a r + \theta \, b r$ với $a r, b r \in F$. Vậy $[v] \in \ell_r$ khi và chỉ khi $r$ trực giao với $R(v)$. Một $F$-điểm $[u]$ nằm trên $\ell_r$ khi và chỉ khi $u r = 0$, nên các $F$-điểm và các $F$-đường tạo thành một bản sao của $\mathbf{P}^2(F)$, và $\ell_r$ có $q + 1$ $F$-điểm. Cho $X$ là một điểm không phải là $F$-điểm. Khi đó $R(X)$ có số chiều $2$, và các cột $r$ trực giao với $R(X)$ tạo thành một đường thẳng qua $0$. Vậy $X$ nằm trên đúng một $F$-đường, và ta gọi $F$-đường đó là $\ell(X)$.

Theo @eq:ndpl-hughes-linear, mỗi $M \in \mathrm{GL}_3(F)$ biến các điểm thành các điểm theo $[v] \mapsto [v M]$. Ma trận này biến các $F$-điểm thành các $F$-điểm. Vì $(v M) r = v (M r)$, ma trận này biến $\ell_{M r}$ lên $\ell_r$. Vậy $M$ biến $\ell(X)$ lên $\ell(X M)$.

*Bước 2: các tập $S(P, X)$.* Cho $P = [p]$ là một $F$-điểm và $X = [x]$ là một điểm không phải là $F$-điểm, với $P \notin \ell(X)$. Đặt
$$ S(P, X) = \{ [\alpha \circ p + \beta \circ x] : \alpha, \beta \in \mathcal{N} \} , $$
trong đó ta bỏ vectơ $0$. Ta có $k \circ (\alpha \circ p + \beta \circ x) = (k \circ \alpha) \circ p + (k \circ \beta) \circ x$, và $\beta \circ (\gamma \circ x) = (\beta \circ \gamma) \circ x$. Vậy $S(P, X)$ chỉ phụ thuộc vào các điểm $P$ và $X$. Theo @eq:ndpl-hughes-linear, một ma trận $M \in \mathrm{GL}_3(F)$ biến $S(P, X)$ lên $S(P M, X M)$.

Viết $x = a + \theta b$. Vectơ $p$ không nằm trong $R(x)$, vì $P \notin \ell(X)$. Vậy $p, a, b$ là một cơ sở của $F^3$, và có một $M \in \mathrm{GL}_3(F)$ biến cơ sở này thành cơ sở chính tắc. Khi đó $x M = (0, 1, \theta)$ và $p M = (1, 0, 0)$. Mọi tính chất dưới đây được $M$ giữ nguyên, nên ta có thể giả sử $P = [(1, 0, 0)]$ và $X = [(0, 1, \theta)]$. Khi đó $\alpha \circ p + \beta \circ x = (\alpha, \beta, \beta \circ \theta)$. Với $\beta = 0$, điều này cho $P$. Với $\beta \ne 0$, ta nhân với $\beta^{-1}$ từ bên trái và được $(\beta^{-1} \circ \alpha, 1, \theta)$. Vậy
$$ S(P, X) = \{ P \} \cup \{ [(a, 1, \theta)] : a \in E \} , $$ {#eq:ndpl-sline}
và $q^2 + 1$ điểm này đôi một khác nhau. Viết $a = a_0 + \theta a_1$ với $a_0, a_1 \in F$. Khi đó $(a, 1, \theta) = (a_0, 1, 0) + \theta (a_1, 0, 1)$, nên $[(a, 1, \theta)]$ không phải là $F$-điểm, và $F$-đường của điểm này là $\ell_{r_a}$ với $r_a = (1, -a_0, -a_1)$. Các $F$-đường không đi qua $P$ là các đường thẳng $\ell_r$ với $r_1 \ne 0$, và có $q^2$ đường thẳng như vậy, mỗi đường thẳng ứng với một $r = r_a$. Điều này chứng minh ba tính chất:

- (S1) $P$ là $F$-điểm duy nhất của $S(P, X)$, và $S(P, X)$ có $q^2 + 1$ điểm.
- (S2) $S(P, X)$ cắt mỗi $F$-đường qua $P$ chỉ tại $P$, và cắt mỗi $F$-đường không đi qua $P$ tại đúng một điểm.
- (S3) Nếu $Y \ne P$ nằm trong $S(P, X)$, thì $P \notin \ell(Y)$ và $S(P, Y) = S(P, X)$.

Với (S3), cho $Y = [(a, 1, \theta)]$, với $y = (a, 1, \theta) = a \circ p + x$. Khi đó $\alpha \circ p + \beta \circ y = (\alpha + \beta \circ a) \circ p + \beta \circ x$, và $(\alpha, \beta) \mapsto (\alpha + \beta \circ a, \beta)$ là một song ánh của $\mathcal{N}^2$.

Ta gọi các tập $S(P, X)$ là các $S$-đường. Ta đếm các $S$-đường. Có $q^4 - q$ điểm không phải là $F$-điểm. Các $q + 1$ $F$-đường qua $P$ chứa $(q + 1)(q^2 - q) = q^3 - q$ điểm trong số đó, vì không điểm nào như vậy nằm trên hai $F$-đường. Vậy $q^4 - q^3$ điểm trong số đó không nằm trên $F$-đường nào qua $P$. Theo (S2) và (S3), các $S$-đường có $F$-điểm $P$ chia các điểm này thành các tập gồm $q^2$ điểm. Vậy có $q^2 - q$ $S$-đường có $F$-điểm $P$, và theo (S1), tổng cộng có $(q^2 + q + 1)(q^2 - q) = q^4 - q$ $S$-đường.

*Bước 3: các đường thẳng của mặt phẳng.* Đường thẳng $L_1$ là $x + y + z = 0$, tức là $\ell_{(1, 1, 1)}$. Vậy theo bước 1, các đường thẳng $L_1 A^e$ là các $F$-đường. Nhóm sinh bởi $A$ tác động trên $\mathbf{P}^2(F)$ như một nhóm cấp $\nu$ chính quy trên các điểm. Theo phần 2 của @cor:fnpl-orbits, nhóm này cũng có một quỹ đạo trên $\nu$ đường thẳng, nên nhóm chính quy trên các đường thẳng. Vậy các đường thẳng $L_1 A^e$ với $0 \le e < \nu$ là $\nu$ $F$-đường, mỗi $F$-đường xuất hiện một lần.

Cho $t \notin F$, và cho $P_0 = [(1, 0, -1)]$ và $X_t = [(-t, 1, 0)]$. Viết $t = t_0 + \theta t_1$ với $t_1 \ne 0$. Khi đó $(-t, 1, 0) = (-t_0, 1, 0) + \theta(-t_1, 0, 0)$, nên $X_t$ không phải là $F$-điểm, và $\ell(X_t) = \ell_{(0, 0, 1)}$ là đường thẳng $z = 0$. Đường thẳng này không chứa $P_0$. Các điểm của $S(P_0, X_t)$ là các điểm
$$ [(\alpha - \beta \circ t, \ \beta, \ -\alpha)] , $$
và $(\alpha - \beta \circ t) + \beta \circ t - \alpha = 0$. Vậy $S(P_0, X_t) \subseteq L_t$. Cả hai tập có $q^2 + 1$ điểm, nên $L_t = S(P_0, X_t)$. Ma trận $A^e$ biến tập này lên $S(P_0 A^e, X_t A^e)$, nên mỗi đường thẳng $L_t A^e$ là một $S$-đường.

Các $S$-đường này đôi một khác nhau. Cho $L_t A^e = L_s A^f$ với $t, s \notin F$. $F$-điểm duy nhất của tập thứ nhất là $P_0 A^e$, và của tập thứ hai là $P_0 A^f$, nên $P_0 A^e = P_0 A^f$, và theo tính chính quy, $e = f$. Khi đó $L_t = L_s$. Điểm $[(-t, 1, 0)]$ của $L_t$ nằm trên $L_s$, nên $-t + s = 0$. Vậy $(q^2 - q) \nu = q^4 - q$ đường thẳng $L_t A^e$ với $t \notin F$ là tất cả các $S$-đường. Một $F$-đường có $q + 1$ $F$-điểm và một $S$-đường có một $F$-điểm. Vậy các đường thẳng của mặt phẳng chính là các $F$-đường và các $S$-đường, và chúng là $q^4 + q^2 + 1$ tập đôi một khác nhau.

*Bước 4: tiên đề P1.* Cho $X \ne Y$ là các điểm. Có bốn trường hợp.

- $X$ và $Y$ là các $F$-điểm. Theo bước 1, hai điểm này nằm trên đúng một $F$-đường, và theo (S1), không nằm trên $S$-đường nào.
- $X$ là một $F$-điểm và $Y$ không phải là $F$-điểm. Nếu $X \in \ell(Y)$, thì $\ell(Y)$ là một đường thẳng qua cả hai điểm, và đó là $F$-đường duy nhất qua $Y$. Theo (S2), không $S$-đường nào chứa cả hai điểm: một $S$-đường có $F$-điểm $X$ cắt các $F$-đường qua $X$ chỉ tại $X$. Nếu $X \notin \ell(Y)$, thì không $F$-đường nào chứa cả hai điểm. Đường $S(X, Y)$ chứa cả hai điểm, và theo (S3), mỗi $S$-đường có $F$-điểm $X$ chứa $Y$ là $S(X, Y)$.
- $X$ và $Y$ không phải là $F$-điểm, và $\ell(X) = \ell(Y)$. $F$-đường này chứa cả hai điểm, và đó là $F$-đường duy nhất như vậy. Theo (S2), một $S$-đường cắt $F$-đường $\ell(X)$ tại nhiều nhất một điểm khác $F$-điểm của $S$-đường đó, nên $S$-đường không chứa cả hai điểm.
- $X$ và $Y$ không phải là $F$-điểm, và $\ell(X) \ne \ell(Y)$. Không $F$-đường nào chứa cả hai điểm. Ta tìm một $F$-điểm $P \notin \ell(X)$ với $Y \in S(P, X)$. Theo (S3), các điểm $P$ này tương ứng với các $S$-đường qua $X$ và $Y$. Nhóm $\mathrm{GL}_3(F)$ biến một cặp đường thẳng khác nhau bất kỳ của $\mathbf{P}^2(F)$ thành một cặp bất kỳ khác, và các phần tử của nhóm biến các đường thẳng của mặt phẳng thành các đường thẳng. Vậy ta có thể giả sử rằng $\ell(X)$ là đường thẳng $x = 0$ và $\ell(Y)$ là đường thẳng $y = 0$. Khi đó $X = [(0, x_2, x_3)]$ với $x_2 \ne 0$, vì nếu không thì $X$ là $F$-điểm $[(0, 0, 1)]$. Ta nhân với $x_2^{-1}$ và được $X = [(0, 1, \sigma)]$ với $\sigma \notin F$. Tương tự, $Y = [(1, 0, \rho)]$ với $\rho \notin F$. Một $F$-điểm nằm ngoài đường thẳng $x = 0$ là $P = [(1, b, c)]$ với $b, c \in F$. Ta nhân với $\beta^{-1}$ từ bên trái như trong bước 2. Vậy các điểm của $S(P, X)$ khác $P$ là các điểm
$$ [\alpha \circ (1, b, c) + (0, 1, \sigma)] = [(\alpha, \ \alpha b + 1, \ \alpha c + \sigma)] , \qquad \alpha \in \mathcal{N} . $$
Điểm này là $Y$ khi và chỉ khi $\alpha b + 1 = 0$ và $\alpha \circ \rho = \alpha c + \sigma$. Vậy $b \ne 0$ và $\alpha = -b^{-1} \in F$, và khi đó $\alpha \circ \rho = \alpha \rho$, và điều kiện trở thành $\rho + b \sigma = c$. Viết $\sigma = \sigma_0 + \theta \sigma_1$ và $\rho = \rho_0 + \theta \rho_1$ với $\sigma_1, \rho_1 \ne 0$. Khi đó $\rho + b \sigma \in F$ khi và chỉ khi $b = -\rho_1 / \sigma_1$, và khi đó $c = \rho_0 + b \sigma_0$. Vậy có đúng một $P$ thỏa điều kiện, và có đúng một đường thẳng chứa $X$ và $Y$.

*Bước 5: P2, P3, và cấp.* Một $F$-điểm nằm trên $q + 1$ $F$-đường và $q^2 - q$ $S$-đường. Một điểm $Y$ không phải là $F$-điểm nằm trên $F$-đường $\ell(Y)$ và trên $q^2$ $S$-đường đôi một khác nhau $S(P, Y)$ với $P \notin \ell(Y)$, và theo (S2) và (S3), không nằm trên $S$-đường nào khác. Vậy mỗi điểm nằm trên $q^2 + 1$ đường thẳng. Cho $L \ne M$ là các đường thẳng. Theo P1, hai đường thẳng này có nhiều nhất một điểm chung. Mỗi điểm trong $q^2 + 1$ điểm của $L$ nằm trên $q^2$ đường thẳng khác $L$, và theo P1, không đường thẳng nào khác $L$ đi qua hai điểm của $L$. Vậy $(q^2 + 1) q^2 = q^4 + q^2$ đường thẳng khác $L$ cắt $L$. Đây là tất cả các đường thẳng khác $L$, nên $M$ cắt $L$. Đây là P2. Với P3, lấy bốn $F$-điểm $[(1, 0, 0)]$, $[(0, 1, 0)]$, $[(0, 0, 1)]$ và $[(1, 1, 1)]$. Một đường thẳng qua ba điểm trong số đó chứa hai $F$-điểm, nên là một $F$-đường, và không $F$-đường nào của $\mathbf{P}^2(F)$ chứa ba điểm trong số đó. Vậy cấu trúc này là một mặt phẳng xạ ảnh, và các đường thẳng của nó có $q^2 + 1$ điểm, nên nó có cấp $q^2$.

*Bước 6: mặt phẳng con Baer.* Theo bước 1 và P1, đường thẳng qua hai $F$-điểm là một $F$-đường, và điểm chung của hai $F$-đường là một $F$-điểm. Cùng với bốn điểm của bước 5, các $F$-điểm và các $F$-đường tạo thành một mặt phẳng con theo nghĩa của @def:plax-subplane, và mặt phẳng con này là một bản sao của $\mathbf{P}^2(F)$. Mặt phẳng con này là thực sự. Mỗi $S$-đường chứa một $F$-điểm, và mỗi điểm không phải là $F$-điểm nằm trên một $F$-đường. Vậy theo @def:plax-baer, mặt phẳng con này là một mặt phẳng con Baer. Theo bước 3, các đường thẳng của mặt phẳng con này là các đường thẳng $L_1 A^e$.
:::

Vậy tập các đường thẳng không phụ thuộc vào $A$, và mỗi $M \in \mathrm{GL}_3(F)$ là một phép cộng tuyến của mặt phẳng. Chương trình `examples/G25/ternary` dựng mặt phẳng với $q = 3$ và $q = 5$ và kiểm tra P1 đến P3 bằng máy.

Hughes đã chứng minh rằng mặt phẳng này không phải là mặt phẳng Desargues với mỗi $q$ lẻ [@hughes1957, Section 4, Corollary]. Ông cũng chứng minh rằng không tựa thể nào tọa độ hóa mặt phẳng này, với bất kỳ cách chọn tọa độ nào [@hughes1957, Sections 2 and 4]. Theo @thm:ndpl-quasifield, điều này có nghĩa là không đường thẳng nào của mặt phẳng là một đường thẳng tịnh tiến. Với $q = 3$, một hình Desargues mở cho thấy sự kiện thứ nhất ở dưới đây.

## Hai đường thẳng và một hình mở trong mặt phẳng cấp chín

Giả sử $q = 3$ và $\theta = i$, và lấy
$$ A = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix}, \qquad (v_1, v_2, v_3) A = (v_2, \ v_3, \ v_1 + v_2), \qquad (w_1, w_2, w_3) A^{-1} = (w_3 - w_1, \ w_1, \ w_2) . $$
Đa thức đặc trưng của $A$ là $t^3 - t - 1$. Đa thức này không có nghiệm trong $\mathbb{F}_3$, nên bất khả quy, và các ma trận $c_0 + c_1 A + c_2 A^2$ với $c_j \in \mathbb{F}_3$ tạo thành một trường $K$ có $27$ phần tử. Không gian $\mathbb{F}_3^3$ là một không gian vectơ có số chiều $1$ trên $K$, và $A$ tác động trên không gian này như phép nhân với một phần tử $a \in K$ nằm ngoài $\mathbb{F}_3$. Nhóm $K^\times / \mathbb{F}_3^\times$ có cấp nguyên tố $13$, nên $a$ sinh ra nhóm này, và theo @thm:fnpl-singer, các lũy thừa của $A$ tác động chính quy trên $13$ điểm của $\mathbf{P}^2(\mathbb{F}_3)$. Ngoài ra $A^{13}$ là phép nhân với $a^{13} \in \mathbb{F}_3$, một vô hướng. Vậy $A$ là một ma trận như trong @def:ndpl-hughes.

Đường thẳng $L_{2 + i}$ gồm các điểm $[(x, y, z)]$ với $x + y \circ (2 + i) + z = 0$. Với cột $2 + i$ của bảng trong Mục 6.1, ta được mười điểm của đường thẳng này:
$$ (0, 1, 1{+}2i), \ (1, 0, 2), \ (1, 1, 2i), \ (1, 2, 1{+}i), \ (1, i, i), $$
$$ (1, 2i, 1{+}2i), \ (1, 1{+}i, 2{+}2i), \ (1, 1{+}2i, 1), \ (1, 2{+}i, 0), \ (1, 2{+}2i, 2{+}i) . $$
Chẳng hạn, với $y = 1$, ta được $z = -1 - (2 + i) = 2i$. Đường thẳng $L_i A$ gồm các điểm $[w]$ với $[w A^{-1}] \in L_i$. Với $w = (1, 1, 2i)$, ta được $w A^{-1} = (2 + 2i, 1, 1)$, và $(2 + 2i) + 1 \circ i + 1 = 3 + 3i = 0$. Vậy $(1, 1, 2i)$ là một điểm chung của $L_{2 + i}$ và $L_i A$. Theo @thm:ndpl-hughes, đó là điểm chung duy nhất. Cả hai đường thẳng là $S$-đường: $F$-điểm của $L_{2 + i}$ là $P_0 = [(1, 0, 2)]$, và $F$-điểm của $L_i A$ là $P_0 A = [(0, 2, 1)]$.

::: example ex:ndpl-hughes-nine (Một hình Desargues mở trong mặt phẳng Hughes)
Chương trình `examples/G25/ternary` tìm được hình sau. Ta viết các điểm dưới dạng bộ ba và các đường thẳng theo mô tả trong chứng minh của @thm:ndpl-hughes. Cho $C = (0, 0, 1)$, và cho
$$ A_0 = (1, 2, 0), \quad A_1 = (1, 0, 0), \quad A_2 = (0, 1, 2 + i) , $$
$$ B_0 = (1, 2, 1), \quad B_1 = (1, 0, 2 + i), \quad B_2 = (0, 1, 0) . $$
Điểm $B_1 = (1, 0, 2) + i (0, 0, 1)$ không phải là $F$-điểm, và $\ell(B_1)$ là đường thẳng $y = 0$. Tương tự, $\ell(A_2)$ là đường thẳng $x = 0$. Vậy các $F$-đường $x + y = 0$, $y = 0$ và $x = 0$ lần lượt chứa $C, A_0, B_0$, rồi $C, A_1, B_1$, rồi $C, A_2, B_2$. Hai tam giác phối cảnh từ $C$.

- $A_0 A_1$ là $F$-đường $z = 0$. $B_0 B_1$ là $S$-đường $S(B_0, B_1)$. Điểm $X = (1, i, 0)$ nằm trên cả hai đường thẳng. Trên đường thẳng thứ hai, điểm này là $2i \circ B_0 + (1 + i) \circ B_1$, vì $(1 + i) \circ (2 + i) = (1 + i)(2 + 2i) = i$.
- $A_1 A_2$ là $S(A_1, A_2) = \{ [(\alpha, \beta, \beta \circ (2 + i))] \}$, và $B_1 B_2$ là $S(B_2, B_1) = \{ [(\beta, \alpha, \beta \circ (2 + i))] \}$. Với $\alpha = \beta = 1$, cả hai đường thẳng chứa $Y = (1, 1, 2 + i)$.
- $A_0 A_2$ là $S(A_0, A_2) = \{ [(\alpha, 2 \alpha + \beta, \beta \circ (2 + i))] \}$, và $B_0 B_2$ là $F$-đường $x = z$. Với $\alpha = 1$ và $\beta = 1 + 2i$, đường thẳng thứ nhất chứa $Z = (1, 2i, 1)$, vì $(1 + 2i) \circ (2 + i) = 1$. Đường thẳng thứ hai cũng chứa $Z$.

Bây giờ ta kiểm tra xem $X$, $Y$ và $Z$ có nằm trên một đường thẳng hay không. Các $F$-đường $\ell(X)$, $\ell(Y)$ và $\ell(Z)$ là $z = 0$, $x = y$ và $x = z$, ba đường thẳng đôi một khác nhau. Vậy đường thẳng $X Z$ là một $S$-đường $S(P, X)$, với $P = [(p_1, p_2, 1)]$, vì $P \notin \ell(X)$. Các điểm của đường thẳng này khác $P$ là các điểm $[(\alpha p_1 + 1, \ \alpha p_2 + i, \ \alpha)]$. Điểm này bằng $k \circ (1, 2i, 1)$ khi $k = \alpha$ và $k(1 - p_1) = 1$, nên $k \in F$, và khi đó $k p_2 + i = 2 i k$. Phần trong $F$ và phần trong $i F$ cho $p_2 = 0$ và $k = 2$, nên $p_1 = 2$, và $X Z = S([(2, 0, 1)], X)$. Điểm $Y$ sẽ cần $(2 \alpha + 1, i, \alpha) = k \circ (1, 1, 2 + i)$. Điều này buộc $k = i$, khi đó từ tọa độ đầu, $\alpha = 1 + 2i$, nhưng từ tọa độ cuối, $\alpha = i (2 + i) = 2 + 2i$. Vậy $Y$ không nằm trên $X Z$, và hình không khép lại.
:::

Vậy theo @thm:dsrg-desargues, mặt phẳng Hughes cấp $9$ không phải là mặt phẳng Desargues. Mặt phẳng này chứa mặt phẳng $\mathbf{P}^2(\mathbb{F}_3)$, và theo phép đếm của chương trình, chứa $33696$ mặt phẳng con cấp $2$, trong khi $\mathbf{P}^2(\mathbb{F}_9)$ không chứa mặt phẳng con nào như vậy. Mặt phẳng gần trường cấp $9$ chứa $51840$ mặt phẳng con như vậy (@exr:ndpl-fano-count). Mục 6.9 nói về vị trí của mặt phẳng Hughes trong bốn mặt phẳng cấp $9$.

::: check chk:ndpl-hughes
1. Giả sử $q = 3$. Điểm nào trong các điểm $(1, i, 0)$, $(i, 2i, i)$ và $(1, 1 + i, 1 + i)$ là $F$-điểm? Tìm $\ell(X)$ với các điểm còn lại.
2. Chứng minh rằng $x \circ i = x i$ với mỗi bình phương $x$ của $\mathbb{F}_9$, nhưng $(1 + i) \circ i \ne (1 + i) i$. Vì sao định nghĩa của $L_t$ dùng $y \circ t$ mà không dùng $t \circ y$?
3. Trong trường hợp cuối của bước 4, chứng minh dùng $\sigma \notin F$ và $\rho \notin F$ ở đâu?
:::
