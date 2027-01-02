---
title: "Lật một regulus"
source: content/G25-incidence-geometry-and-buildings/06-non-desarguesian-planes/05-ndpl-hall.md
source_hash: "7bca6487"
translator: agent
reviewed_by: ""
---

Mặt phẳng của Mục 6.1 đến từ một thay đổi của phép nhân. Mục này tạo ra các mặt phẳng mới từ một thay đổi của khung trải. Ta bắt đầu với khung trải của mặt phẳng trên trường $\mathbf{P}^2(\mathbb{F}_{q^2})$, bỏ đi $q + 1$ thành phần của khung trải, và đặt $q + 1$ không gian con khác vào chỗ của các thành phần đó. Với $q \ge 3$, mặt phẳng mới không phải là mặt phẳng Desargues. Vậy với mỗi lũy thừa $q \ge 3$ của một số nguyên tố, có một mặt phẳng cấp $q^2$ không có định lý Desargues. Moorhouse gọi các mặt phẳng này là các mặt phẳng Hall [@moorhouse2007, Example 3.5].

## Chuẩn của một mở rộng bậc hai

Giả sử $q$ là một lũy thừa của số nguyên tố, $F = \mathbb{F}_q$ và $E = \mathbb{F}_{q^2}$. Theo @thm:ffld-subfields, trường $E$ có đúng một trường con có $q$ phần tử, cụ thể là $\{ a \in E : a^q = a \}$, và ta lấy trường con này làm $F$. Mỗi $x \in E$ thỏa $x^{q^2} = x$, theo cùng định lý đó với $m = 2$. Ánh xạ $x \mapsto x^q$ bảo toàn tích, và bảo toàn tổng, vì $(x + y)^p = x^p + y^p$ trong đặc số $p$. Vậy ánh xạ này là một tự đẳng cấu của $E$ cố định đúng các phần tử của $F$, và áp dụng hai lần thì cho ánh xạ đồng nhất.

Chuẩn của $x \in E$ là
$$ N(x) = x^{q + 1} = x \cdot x^q . $$ {#eq:ndpl-norm}
Chuẩn này nằm trong $F$, vì $N(x)^q = x^q x^{q^2} = x^q x = N(x)$. Chuẩn có tính nhân, và $N(x) = 0$ chỉ khi $x = 0$. Đặt
$$ U = \{ m \in E : N(m) = 1 \} . $$
Theo @prop:ffld-generators, nhóm $E^\times$ là nhóm cyclic cấp $q^2 - 1 = (q - 1)(q + 1)$. Cho $g$ là một phần tử sinh của nhóm này. Khi đó $N(g^k) = g^{k(q + 1)} = 1$ khi và chỉ khi $q^2 - 1$ chia hết $k(q + 1)$, tức là khi $q - 1$ chia hết $k$. Vậy $U$ có $q + 1$ phần tử.

Ánh xạ $x \mapsto x^{q - 1}$ là một đồng cấu của $E^\times$. Hạt nhân của đồng cấu này là $F^\times$, vì $x^{q - 1} = 1$ nghĩa là $x^q = x$. Vậy ảnh của đồng cấu này có $(q^2 - 1)/(q - 1) = q + 1$ phần tử. Ảnh nằm trong $U$, vì $N(x^{q - 1}) = N(x)^{q - 1} = 1$ vì $N(x)$ là một phần tử khác $0$ của $F$. Vậy ảnh là $U$: mỗi $u \in U$ bằng $x^{q - 1}$ với đúng $q - 1$ phần tử $x$, và các phần tử này tạo thành một lớp kề $x_0 F^\times$.

Với $q = 3$, ta có $E = \mathbb{F}_9$ như trong Mục 6.1, $N(x) = x^4$, và $U = \{ 1, 2, i, 2i \}$ là tập các bình phương khác $0$.

## Khung trải đã đổi

Không gian $V = E \times E$ là một không gian vectơ có số chiều $4$ trên $F$. Mặt phẳng trên trường $E$ có khung trải
$$ \Sigma_0 = \{ S_\infty \} \cup \{ S_m : m \in E \}, \qquad S_\infty = \{ (0, y) : y \in E \}, \quad S_m = \{ (x, m x) : x \in E \} , $$
của Mục 6.4, với tựa thể $E$. Các đường thẳng của $A(\Sigma_0)$ là các đường thẳng $y = m x + b$ và $x = c$ của mặt phẳng afin trên $E$, nên theo @thm:rpp-affine-completion, $\Pi(\Sigma_0)$ là $\mathbf{P}^2(E)$. Với $m \in U$, ta đặt
$$ S'_m = \{ (x, m x^q) : x \in E \} . $$

::: theorem thm:ndpl-hall (Mặt phẳng Hall) {lean="none: Mathlib has no spreads of a vector space; the tie waits for Math3/G25/Ch06NonDesarguesianPlanes.lean"}
Giả sử $q$ là một lũy thừa của số nguyên tố, và $F$, $E$, $U$, $S_\infty$, $S_m$ và $S'_m$ như trên. Khi đó
$$ \Sigma = \{ S_\infty \} \cup \{ S_m : m \in E, \ m \notin U \} \cup \{ S'_m : m \in U \} $$ {#eq:ndpl-hall-spread}
là một khung trải của $V$ trên $F$ có $q^2 + 1$ thành phần, và $\Pi(\Sigma)$ là một mặt phẳng tịnh tiến cấp $q^2$.

1. Nếu $q \ge 3$, thì hạt nhân của nhóm phép tịnh tiến của $\Pi(\Sigma)$ gồm các ánh xạ $(x, y) \mapsto (c x, c y)$ với $c \in F$, và $\Pi(\Sigma)$ không phải là mặt phẳng Desargues.
2. Nếu $q = 2$, thì $\Pi(\Sigma)$ đẳng cấu với $\mathbf{P}^2(\mathbb{F}_4)$.
:::

Kế hoạch của chứng minh:

1. Mỗi $S'_m$ là một không gian con có số chiều $2$ trên $F$.
2. Hai thành phần chỉ cắt nhau theo $0$, và một phép đếm cho thấy các thành phần phủ $V$.
3. Một phần tử của hạt nhân có dạng $(x, y) \mapsto (f(x), g(y))$, và các thành phần $y = m x$ với $m \notin U$ buộc $f(x) = g(x) = c x$.
4. Thành phần $S'_1$ buộc $c \in F$, và @prop:ndpl-kernel kết thúc chứng minh.

::: proof
*Các thành phần.* Ánh xạ $x \mapsto x^q$ bảo toàn phép cộng, và $(a x)^q = a^q x^q = a x^q$ với $a \in F$. Vậy $x \mapsto m x^q$ là một ánh xạ tuyến tính của $E$ trên $F$, và $S'_m$ là đồ thị của ánh xạ này. Vậy $S'_m$ là một không gian con có số chiều $2$ trên $F$, vì $E$ có số chiều $2$ trên $F$. Điều này cũng đúng với $S_m$ và $S_\infty$. Vậy mỗi thành phần có $q^2$ phần tử.

*Hai thành phần cắt nhau theo $0$.* Một vectơ của $S_\infty$ có $x = 0$, và khi đó $y = 0$ nếu vectơ này nằm trong một thành phần khác. Nếu $(x, m x) = (x, n x)$ với $m \ne n$, hoặc $(x, m x^q) = (x, n x^q)$ với $m \ne n$, thì $x = 0$. Cho $m \notin U$ và $n \in U$, và cho $(x, m x) = (x, n x^q)$ với $x \ne 0$. Khi đó $m = n x^{q - 1}$, và
$$ N(m) = N(n) \, N(x)^{q - 1} = 1 , $$
vì $N(x)$ là một phần tử khác $0$ của $F$. Điều này mâu thuẫn với $m \notin U$.

*Phép phủ.* Tập $\Sigma$ có $1 + (q^2 - q - 1) + (q + 1) = q^2 + 1$ thành phần. Mỗi thành phần có $q^2 - 1$ vectơ khác $0$, và không vectơ khác $0$ nào nằm trong hai thành phần. Vậy tổng cộng các thành phần chứa $(q^2 + 1)(q^2 - 1) = q^4 - 1$ vectơ khác $0$, và đây là tất cả các vectơ khác $0$ của $V$. Hai thành phần khác nhau $S$ và $S'$ cắt nhau theo $0$, và $\dim S + \dim S' = 4 = \dim V$, nên $V = S \oplus S'$. Vậy $\Sigma$ là một khung trải của $V$ trên $F$. Theo phần 1 của @thm:ndpl-spread, mặt phẳng $\Pi(\Sigma)$ là một mặt phẳng tịnh tiến. Một đường thẳng của $A(\Sigma)$ là một lớp kề của một thành phần, nên có $q^2$ điểm, và $\Pi(\Sigma)$ có cấp $q^2$.

*Hạt nhân, với $q \ge 3$.* Theo phần 1 của @thm:ndpl-spread, ánh xạ $u \mapsto \tau_u$ đồng nhất $V$ với nhóm phép tịnh tiến $T$, và đồng nhất mỗi thành phần $S$ với một nhóm $T_C$. Vậy theo @def:dsrg-kernel, một phần tử của hạt nhân là một ánh xạ bảo toàn phép cộng $\varphi \colon V \to V$ biến mỗi thành phần vào chính nó. Cho $\varphi$ là một ánh xạ như vậy. Ta có $N(0) = 0$, nên $0 \notin U$, và $S_0 = E \times 0$ là một thành phần. $S_\infty$ cũng vậy. Vậy $\varphi(x, 0) = (f(x), 0)$ và $\varphi(0, y) = (0, g(y))$ với hai ánh xạ bảo toàn phép cộng $f, g \colon E \to E$, và $\varphi(x, y) = (f(x), g(y))$.

Cho $B$ là tập các phần tử $e \in E$ sao cho $g(e x) = e f(x)$ với mọi $x \in E$. Nếu $e, e' \in B$, thì
$$ g\bigl((e - e') x\bigr) = g(e x) - g(e' x) = e f(x) - e' f(x) = (e - e') f(x) , $$
nên $B$ là một nhóm con của $(E, +)$. Với $m \notin U$, ánh xạ $\varphi$ biến $S_m$ vào chính nó, nên $g(m x) = m f(x)$ với mọi $x$, và $m \in B$. Vậy $B$ có ít nhất $q^2 - q - 1$ phần tử. Với $q \ge 3$, số này lớn hơn $q^2 / 2$, vì
$$ 2(q^2 - q - 1) - q^2 = q^2 - 2q - 2 = (q - 1)^2 - 3 > 0 . $$
Theo định lý Lagrange, cấp của $B$ chia hết $q^2$, nên $B = E$. Với $e = 1$, ta được $g = f$, và khi đó $f(e x) = e f(x)$ với mọi $e$ và $x$. Vậy $f(x) = c x$ với $c = f(1)$, và $\varphi(x, y) = (c x, c y)$.

Bây giờ $1 \in U$, và $\varphi$ biến $S'_1$ vào chính nó. Vậy $(c x, c x^q) \in S'_1$, tức là $c x^q = (c x)^q = c^q x^q$, với mọi $x$. Với $x = 1$, ta được $c^q = c$, nên $c \in F$. Ngược lại, với $c \in F$, ánh xạ $(x, y) \mapsto (c x, c y)$ bảo toàn phép cộng, và biến mỗi thành phần vào chính nó, vì các thành phần là các không gian con trên $F$. Vậy hạt nhân là một trường có $q$ phần tử. Một thành phần có $q^2$ phần tử, nên có số chiều $2$ trên hạt nhân, và theo @prop:ndpl-kernel, $\Pi(\Sigma)$ không phải là mặt phẳng Desargues.

*Trường hợp $q = 2$.* Ở đây $E = \mathbb{F}_4$, và $N(x) = x^3 = 1$ với mỗi $x \ne 0$. Vậy $U = E^\times$ và $\Sigma = \{ S_\infty, S_0 \} \cup \{ S'_m : m \ne 0 \}$. Đặt $\psi(x, y) = (x, y^2)$. Ánh xạ này bảo toàn phép cộng và là song ánh. Ánh xạ này cố định $S_\infty$ và $S_0$, và
$$ \psi(S'_m) = \{ (x, m^2 x^4) : x \in E \} = \{ (x, m^2 x) : x \in E \} = S_{m^2} . $$
Ánh xạ $m \mapsto m^2$ là một song ánh của $E^\times$. Vậy $\psi$ biến các thành phần của $\Sigma$ lên các thành phần của $\Sigma_0$, và, vì $\psi$ bảo toàn phép cộng, $\psi$ biến các lớp kề của khung trải thứ nhất lên các lớp kề của khung trải thứ hai. Vậy $\psi$ là một đẳng cấu từ $A(\Sigma)$ lên $A(\Sigma_0)$. Theo @thm:rpp-affine-completion, đẳng cấu này mở rộng thành một đẳng cấu từ $\Pi(\Sigma)$ lên $\Pi(\Sigma_0) = \mathbf{P}^2(\mathbb{F}_4)$.
:::

Với $q \ge 3$, ta gọi $\Pi(\Sigma)$ là **mặt phẳng Hall** cấp $q^2$. Chứng minh chỉ dùng $q \ge 3$ ở một chỗ: chứng minh cần hơn một nửa số phần tử của $E$ làm các hệ số góc được giữ lại. Với $q = 2$, chỉ có hệ số góc $0$ được giữ lại, và mặt phẳng lại là mặt phẳng trên trường. Các thành phần mới là các không gian con trên $F$ nhưng không phải trên $E$: nếu $e \in E$ và $e (x, m x^q) \in S'_m$ với một $x \ne 0$ nào đó, thì $e m x^q = m e^q x^q$, nên $e = e^q$ và $e \in F$. Đây là lý do hạt nhân có thể thu nhỏ lại thành $F$. Với $q = 2$, hạt nhân không thu nhỏ, vì ánh xạ $\psi$ biến các thành phần mới lên các không gian con trên $E$.

::: example ex:ndpl-hall-nine (Khung trải đã đổi cấp chín)
Giả sử $q = 3$. Khi đó $U = \{ 1, 2, i, 2i \}$, và mười thành phần của khung trải đã đổi là
$$ x = 0 ; \quad y = m x \text{ với } m \in \{ 0, \ 1 + i, \ 1 + 2i, \ 2 + i, \ 2 + 2i \} ; \quad y = m x^3 \text{ với } m \in \{ 1, \ 2, \ i, \ 2i \} . $$
Chẳng hạn, thành phần qua $(0, 0)$ và $(1 + i, 1)$ được tìm như sau. Đặt $x = 1 + i$. Hệ số góc $m = 1/(1 + i) = 2 + i$ không nằm trong $U$, nên thành phần $y = (2 + i) x$ chứa điểm này. Để kiểm tra, các thành phần $y = m x^3$ cho $m = 1/(1 + i)^3 = 1/(1 + 2i) = 2 + 2i$, không nằm trong $U$, nên không thành phần nào trong số đó chứa điểm này.

Mặt phẳng này là mặt phẳng của Mục 6.1. Đặt $\psi(x, y) = (x, y^3)$. Ánh xạ này bảo toàn phép cộng và là song ánh, vì $y \mapsto y^3$ là một tự đẳng cấu của $\mathbb{F}_9$. Mặt phẳng gần trường có khung trải gồm các tập $S_\infty$ và $\{ (x, m \circ x) \}$, tức là $y = m x$ với $m$ là một bình phương hoặc $m = 0$, và $y = m x^3$ với $m$ không phải là bình phương. Bây giờ $\psi$ biến $y = m x$ với $m \notin U$ lên $y = m^3 x^3$, và $m^3$ không phải là bình phương hoặc bằng $0$. Ánh xạ $\psi$ biến $y = m x^3$ với $m \in U$ lên $y = m^3 x^9 = m^3 x$, và $m^3$ là một bình phương. Ánh xạ $m \mapsto m^3$ là một song ánh của $\mathbb{F}_9$ giữ các bình phương và các phần tử không phải bình phương tách riêng. Vậy $\psi$ biến khung trải đã đổi lên khung trải của gần trường, và như trong trường hợp $q = 2$ ở trên, hai mặt phẳng đẳng cấu với nhau. Mặt phẳng của Mục 6.1 là mặt phẳng Hall cấp $9$. Moorhouse đến cùng mặt phẳng này từ một gần trường với quy ước còn lại [@moorhouse2007, Example 3.6].
:::

## Regulus

Vì sao phép đổi có tác dụng? Câu trả lời nằm trong không gian $\mathbf{P}(V) = \mathbf{P}^3(\mathbb{F}_q)$. Một thành phần của $\Sigma_0$ là một không gian con có số chiều $2$ trên $F$, nên là một đường thẳng của không gian này. Các thành phần của $\Sigma_0$ là $q^2 + 1$ đường thẳng, không có hai đường thẳng nào có một điểm chung, và mỗi điểm nằm trên một trong các đường thẳng đó. Phép đổi bỏ đi $q + 1$ đường thẳng $S_m$ với $m \in U$ và đặt vào $q + 1$ đường thẳng khác có cùng các điểm.

::: definition def:ndpl-regulus (Regulus) {lean="none: Mathlib has no lines of a projective space over a finite field; the tie waits for Math3/G25/Ch06NonDesarguesianPlanes.lean"}
Giả sử $q$ là một lũy thừa của số nguyên tố. Một **regulus** của $\mathbf{P}^3(\mathbb{F}_q)$ là một tập $R$ gồm $q + 1$ đường thẳng có hai tính chất sau. Không có hai đường thẳng nào của $R$ có một điểm chung. Mỗi đường thẳng cắt ba đường thẳng của $R$ thì cắt mọi đường thẳng của $R$.
:::

::: proposition prop:ndpl-regulus (Hai họ đường sinh) {lean="none: this library has not stated it yet"}
Giả sử $q$ là một lũy thừa của số nguyên tố, và cho $R = \{ S_m : m \in U \}$ và $R' = \{ S'_m : m \in U \}$, xem như các tập đường thẳng của $\mathbf{P}(V) = \mathbf{P}^3(\mathbb{F}_q)$.

1. Mỗi đường thẳng của $R$ cắt mỗi đường thẳng của $R'$ tại đúng một điểm.
2. Các đường thẳng của $R$ phủ cùng các điểm với các đường thẳng của $R'$, cụ thể là $(q + 1)^2$ điểm của mặt bậc hai $N(x) = N(y)$.
3. Các tập $R$ và $R'$ là các regulus. Một đường thẳng cắt ba đường thẳng của $R$ khi và chỉ khi đường thẳng đó là một đường thẳng của $R'$, và một đường thẳng cắt ba đường thẳng của $R'$ khi và chỉ khi đường thẳng đó là một đường thẳng của $R$.
:::

::: proof
*Phần 1.* Cho $m, n \in U$. Một vectơ $(x, m x)$ với $x \ne 0$ nằm trong $S'_n$ khi và chỉ khi $m x = n x^q$, tức là $x^{q - 1} = m / n$. Phần tử $m / n$ nằm trong $U$, nên các nghiệm $x$ tạo thành một lớp kề $x_0 F^\times$. Vậy $S_m \cap S'_n = \{ (x, m x) : x \in F x_0 \}$ là một không gian con có số chiều $1$ trên $F$, tức là một điểm.

*Phần 2.* Một vectơ $(x, y) \ne 0$ nằm trên một đường thẳng của $R$ khi và chỉ khi $x \ne 0$ và $y / x \in U$, tức là khi $N(y) = N(x)$, vì $N(y) = N(x) = 0$ kéo theo $x = y = 0$. Vectơ này nằm trên một đường thẳng của $R'$ khi và chỉ khi $x \ne 0$ và $y / x^q \in U$. Bây giờ $N(x^q) = N(x)^q = N(x)$, nên đây lại là điều kiện $N(y) = N(x)$. Ánh xạ $Q(x, y) = N(x) - N(y)$ là một dạng toàn phương trên $V$ trên $F$: ta có $N(a x) = a^2 N(x)$ với $a \in F$, và $N(x + x') - N(x) - N(x') = x x'^q + x^q x'$ là song tuyến tính trên $F$. Các đường thẳng của $R$ chứa $(q + 1)(q^2 - 1)$ vectơ khác $0$, nên phủ $(q + 1)(q^2 - 1)/(q - 1) = (q + 1)^2$ điểm.

*Phần 3.* Theo chứng minh của @thm:ndpl-hall, không có hai đường thẳng nào của $R$ cắt nhau, và $R$ có $q + 1$ đường thẳng. Cho $W$ là một đường thẳng cắt ba đường thẳng đôi một khác nhau $L_1$, $L_2$, $L_3$ của $R$, tại các điểm $P_1$, $P_2$, $P_3$. Các điểm này đôi một khác nhau, vì các đường thẳng $L_j$ không cắt nhau. Thu hẹp của $Q$ lên mặt phẳng $W$ của không gian vectơ là một dạng toàn phương $a s^2 + b s t + c t^2$ theo hai biến, và dạng này triệt tiêu tại ba điểm của $W$. Một dạng kiểu này với $(a, b, c) \ne 0$ triệt tiêu tại nhiều nhất hai điểm. Các điểm với $t \ne 0$ cho các nghiệm $u = s/t$ của $a u^2 + b u + c$, và điểm $t = 0$ chỉ được tính nếu $a = 0$, khi đó đa thức có bậc nhiều nhất là $1$. Vậy $Q$ triệt tiêu trên $W$, và theo phần 2, mỗi điểm của $W$ nằm trên một đường thẳng của $R$. Đường thẳng $W$ không nằm trong $R$, vì $W$ cắt hai đường thẳng của $R$ khác chính $W$. Vậy $W$ cắt mỗi đường thẳng của $R$ tại nhiều nhất một điểm. Các $q + 1$ điểm của $W$ nằm trên $q + 1$ đường thẳng đôi một khác nhau của $R$, và đây là tất cả các đường thẳng của $R$. Vậy $R$ là một regulus.

Cho $P_1$ như trên, và cho $W'$ là đường thẳng của $R'$ qua $P_1$. Giả sử $W \ne W'$. Khi đó $W$ và $W'$ sinh ra một mặt phẳng $\pi$ của $\mathbf{P}(V)$. Cho $M \ne L_1$ là một đường thẳng của $R$. Đường thẳng $M$ cắt $W$, như ta đã thấy, và theo phần 1, $M$ cắt $W'$. Hai giao điểm khác nhau, vì $W \cap W' = \{ P_1 \}$ và $P_1$ nằm trên $L_1$, không nằm trên $M$. Vậy $M$ nằm trong $\pi$. Điều này đúng với $q \ge 2$ đường thẳng của $R$ khác $L_1$, và khi đó hai đường thẳng trong số đó sẽ cắt nhau, vì hai đường thẳng trong một mặt phẳng thì cắt nhau. Điều này sai, nên $W = W'$ là một đường thẳng của $R'$. Ngược lại, theo phần 1, mỗi đường thẳng của $R'$ cắt mọi đường thẳng của $R$.

Các tập $R$ và $R'$ có cùng các tính chất: $q + 1$ đường thẳng, không có hai đường thẳng nào cắt nhau, cùng với phần 1 và phần 2. Vậy cùng chứng minh đó với $R$ và $R'$ đổi chỗ cho nhau cho thấy $R'$ là một regulus và các đường thẳng cắt ba đường thẳng của $R'$ là các đường thẳng của $R$.
:::

Vậy các đường thẳng của $R$ và các đường thẳng của $R'$ là hai họ đường thẳng trên một mặt bậc hai, và mỗi đường thẳng của họ này cắt mỗi đường thẳng của họ kia. @fig:ndpl-regulus cho thấy một mặt bậc hai như vậy trên trường số thực, với hai họ đường thẳng của mặt đó. Chứng minh của @thm:ndpl-hall không dùng regulus. Nhưng regulus cho thấy nơi cần tìm thêm các mặt phẳng. Nếu một khung trải của $\mathbf{P}^3(\mathbb{F}_q)$ chứa mọi đường thẳng của một regulus, thì có thể thay các đường thẳng này bằng các đường thẳng của regulus đối, vì cả hai phủ cùng các điểm [@moorhouse2007, Section 26]. Mặt phẳng Hall là trường hợp đầu tiên.

::: figure fig:ndpl-regulus {fig=g25-ndpl-regulus width=0.6}
Hai họ đường thẳng trên mặt bậc hai thực $x^2 + y^2 = z^2 + 1$. Mỗi đường thẳng của họ này cắt mỗi đường thẳng của họ kia, và không có hai đường thẳng nào của cùng một họ cắt nhau. Trên $\mathbb{F}_q$, mỗi họ có $q + 1$ đường thẳng, và phép đổi của @thm:ndpl-hall thay một họ bằng họ kia.
:::

::: check chk:ndpl-hall
1. Với $q = 3$, tìm thành phần của khung trải đã đổi qua $(0, 0)$ và $(i, 1)$.
2. Bước nào của chứng minh của @thm:ndpl-hall không đúng với $q = 2$? Kiểm tra rằng mặt phẳng cấp $4$ là mặt phẳng Desargues, phù hợp với @prop:ndpl-kernel.
3. Giả sử $q = 3$. Tìm điểm của $\mathbf{P}^3(\mathbb{F}_3)$ tại đó các đường thẳng $S_1$ và $S'_i$ cắt nhau.
:::
