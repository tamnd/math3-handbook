---
title: "Các đa tạp số học"
source: content/A14-lattices-universal-algebra/09-congruence-distributivity-jonsson/06-jns-arithmetical.md
source_hash: "4dd9689a"
translator: agent
reviewed_by: ""
---

Các tương đẳng của vành $\mathbb{Z}$ có hai tính chất làm cho định lý phần dư Trung Hoa đúng. Hai tương đẳng giao hoán với nhau, và dàn các tương đẳng là phân phối. Mục này nghiên cứu các đa tạp mà trong đó cả hai tính chất đều đúng.

::: definition def:jns-arithmetical (Đa tạp số học) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Một đại số là *số học* khi nó có tương đẳng giao hoán và dàn tương đẳng của nó là phân phối. Một đa tạp là một **đa tạp số học** khi nó có tương đẳng giao hoán và có tương đẳng phân phối.
:::

::: definition def:jns-pixley-term (Hạng thức Pixley) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Một hạng thức $p \in T(\{x, y, z\})$ là một **hạng thức Pixley** cho một lớp $\mathcal{K}$ khi
$$ \mathcal{K} \models p(x, y, y) \approx x, \qquad \mathcal{K} \models p(x, y, x) \approx x, \qquad \mathcal{K} \models p(x, x, y) \approx y . $$ {#eq:jns-pixley}
:::

Một hạng thức Pixley là một hạng thức Mal'cev có thêm đồng nhất thức $p(x, y, x) \approx x$. Với các đại số Boole, hạng thức Mal'cev $p = (x \wedge y') \vee (x \wedge z) \vee (y' \wedge z)$ của @ex:mlc-boolean cũng thỏa mãn đồng nhất thức này:
$$ p(x, y, x) = (x \wedge y') \vee (x \wedge x) \vee (y' \wedge x) = x , $$
vì $x \wedge x = x$ và hai số hạng còn lại của hội nằm dưới $x$. Vậy $p$ là một hạng thức Pixley cho các đại số Boole.

Kế hoạch của chứng minh tiếp theo rất ngắn. Trong một đa tạp số học, hai tương đẳng giao hoán với nhau, nên xích của @thm:jns-jonsson-terms (b) chỉ cần hai bước. Phần tử ở giữa của xích là một hạng thức Pixley. Ngược lại, một hạng thức Pixley cho một hạng thức Mal'cev và một hạng thức đa số, và hai hạng thức này cho hai tính chất đó.

::: theorem thm:jns-pixley (Định lý Pixley) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Cho $\mathcal{V}$ là một đa tạp. Các khẳng định sau tương đương:

(a) $\mathcal{V}$ là đa tạp số học;

(b) $\mathcal{V}$ có một hạng thức Mal'cev và một hạng thức đa số;

(c) $\mathcal{V}$ có một hạng thức Pixley.
:::

::: proof
(a) $\Rightarrow$ (c). Cho $F = F_{\mathcal{V}}(\{x, y, z\})$, và định nghĩa $\eta_{xy}$, $\eta_{xz}$ và $\eta_{yz}$ như trong @sec:jns-cd-varieties. Như trong chứng minh của @thm:jns-jonsson-terms, tính phân phối cho
$$ (\bar{x}, \bar{z}) \in \xi \vee \zeta , \qquad \xi = \eta_{xz} \cap \eta_{xy} , \quad \zeta = \eta_{xz} \cap \eta_{yz} . $$
Các tương đẳng $\xi$ và $\zeta$ của $F$ giao hoán với nhau, vì $F \in \mathcal{V}$. Vậy $\xi \vee \zeta = \zeta \circ \xi$ theo @prop:mlc-join, và có $w \in F$ với $\bar{x} \mathrel{\zeta} w \mathrel{\xi} \bar{z}$. Viết $w = \bar{p}$ với $p \in T(\{x, y, z\})$. Ta đọc ra ba đồng nhất thức từ xích này bằng @lem:mlc-substitution.

- $(\bar{x}, \bar{p}) \in \zeta \subseteq \eta_{yz}$. Đồng cấu biến $x, y, z$ thành $x, y, y$ cho $\mathcal{V} \models x \approx p(x, y, y)$.
- $(\bar{p}, \bar{z}) \in \xi \subseteq \eta_{xy}$. Đồng cấu biến $x, y, z$ thành $x, x, z$ cho $\mathcal{V} \models p(x, x, z) \approx z$. Đổi tên $z$ thành $y$ theo @lem:hsp-renaming.
- $(\bar{x}, \bar{p}) \in \zeta \subseteq \eta_{xz}$. Đồng cấu biến $x, y, z$ thành $x, y, x$ cho $\mathcal{V} \models x \approx p(x, y, x)$.

Vậy $p$ là một hạng thức Pixley.

(c) $\Rightarrow$ (b). Cho $p$ là một hạng thức Pixley. Đồng nhất thức thứ nhất và thứ ba của nó nói rằng $p$ là một hạng thức Mal'cev. Đặt $m = p(x, p(x, y, z), z)$. Khi đó, theo @eq:jns-pixley,
$$ m(x, x, y) = p(x, p(x, x, y), y) = p(x, y, y) = x , $$
$$ m(x, y, x) = p(x, p(x, y, x), x) = p(x, x, x) = x , $$
$$ m(y, x, x) = p(y, p(y, x, x), x) = p(y, y, x) = x . $$
Vậy $m$ là một hạng thức đa số.

(b) $\Rightarrow$ (a). Một hạng thức Mal'cev làm cho $\mathcal{V}$ có tương đẳng giao hoán, theo @thm:mlc-malcev. Một hạng thức đa số làm cho nó có tương đẳng phân phối, theo @prop:jns-majority-cd.
:::

Pixley chứng minh định lý này năm 1963 [@pixley1963]; sách này đã không mở bài báo đó. Burris và Sankappanavar chứng minh định lý theo một con đường hơi khác [@burrissankappanavar1981, Chapter II, Theorem 12.5, p. 80]. Họ chọn xích sao cho phần tử ở giữa của nó là một hạng thức đa số $M$. Sau đó họ dùng $p(x, M, z)$ với một hạng thức Mal'cev $p$, như trong @exr:jns-pixley-from-two. Họ cũng cho một hạng thức Pixley cho các đại số Heyting, nên các đại số này cũng lập thành một đa tạp số học [@burrissankappanavar1981, Chapter II, §12, Examples, p. 80]. @exr:jns-pixley-from-two xây dựng trực tiếp một hạng thức Pixley từ một hạng thức Mal'cev và một hạng thức đa số.

Điều kiện tiếp theo mang tên định lý phần dư Trung Hoa cho các số nguyên. Với một đại số $A$, *điều kiện phần dư Trung Hoa* đòi hỏi như sau. Cho $n \ge 1$, cho $\varphi_1, \dots, \varphi_n \in \operatorname{Con} A$, và cho $a_1, \dots, a_n \in A$ với
$$ (a_i, a_j) \in \varphi_i \vee \varphi_j \qquad (1 \le i, j \le n) . $$ {#eq:jns-crt-hyp}
Khi đó có ít nhất một $a \in A$ sao cho $(a, a_i) \in \varphi_i$ với $i = 1, \dots, n$. Một phần tử $a$ như thế chỉ có thể tồn tại khi @eq:jns-crt-hyp đúng: $a_i \mathrel{\varphi_i} a \mathrel{\varphi_j} a_j$ cho $(a_i, a_j) \in \varphi_i \vee \varphi_j$.

@fig:jns-crt cho thấy trường hợp $n = 3$.

::: figure fig:jns-crt {fig=a14-jns-crt width=0.6}
Điều kiện phần dư Trung Hoa với $n = 3$. Hai điểm bất kỳ trong ba điểm $a_1$, $a_2$, $a_3$ có quan hệ với nhau theo hội $\varphi_i \vee \varphi_j$ ghi trên cạnh nằm giữa chúng. Một nghiệm $a$ ở tâm có quan hệ với mỗi $a_i$ theo $\varphi_i$.
:::

::: proposition prop:jns-crt (Điều kiện phần dư Trung Hoa) {lean="none: this book found no form for general algebras at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Một đại số là số học khi và chỉ khi nó thỏa mãn điều kiện phần dư Trung Hoa.
:::

::: proof
Cho $A$ là số học, và cho $\varphi_i$ và $a_i$ thỏa mãn @eq:jns-crt-hyp. Ta dùng quy nạp theo $n$. Với $n = 1$, lấy $a = a_1$. Với $n = 2$, $(a_1, a_2) \in \varphi_1 \vee \varphi_2 = \varphi_1 \circ \varphi_2$ theo @prop:mlc-join. Vậy có ít nhất một $a$ với $a_1 \mathrel{\varphi_1} a \mathrel{\varphi_2} a_2$.

Cho $n \ge 2$, và cho khẳng định đúng với $n$. Cho $\varphi_1, \dots, \varphi_{n+1}$ và $a_1, \dots, a_{n+1}$ thỏa mãn @eq:jns-crt-hyp. Theo khẳng định với $n$, có ít nhất một $b$ sao cho $b \mathrel{\varphi_i} a_i$ với $i \le n$. Đặt $\varphi = \varphi_1 \cap \dots \cap \varphi_n$. Luật phân phối thứ hai đúng trong $\operatorname{Con} A$ theo @prop:mdi-distributive-dual, và quy nạp theo $n$ mở rộng nó thành
$$ \varphi \vee \varphi_{n+1} = (\varphi_1 \vee \varphi_{n+1}) \cap \dots \cap (\varphi_n \vee \varphi_{n+1}) . $$
Với $i \le n$, ta có $b \mathrel{\varphi_i} a_i$ và $(a_i, a_{n+1}) \in \varphi_i \vee \varphi_{n+1}$, nên $(b, a_{n+1}) \in \varphi_i \vee \varphi_{n+1}$. Do đó $(b, a_{n+1}) \in \varphi \vee \varphi_{n+1} = \varphi \circ \varphi_{n+1}$. Vậy có ít nhất một $a$ với $b \mathrel{\varphi} a \mathrel{\varphi_{n+1}} a_{n+1}$. Khi đó $a \mathrel{\varphi_i} b \mathrel{\varphi_i} a_i$ với mỗi $i \le n$, và $a$ là phần tử ta cần.

Ngược lại, cho $A$ thỏa mãn điều kiện phần dư Trung Hoa, và cho $\theta, \varphi, \psi \in \operatorname{Con} A$. Trước hết cho $(a, c) \in \theta \vee \varphi$. Trường hợp $n = 2$ với $\varphi_1 = \theta$, $\varphi_2 = \varphi$, $a_1 = a$, $a_2 = c$ cho $b$ với $a \mathrel{\theta} b \mathrel{\varphi} c$. Vậy $\theta \vee \varphi \subseteq \theta \circ \varphi$. Bao hàm kia luôn đúng, nên $\theta \circ \varphi = \theta \vee \varphi$, và $\theta$ và $\varphi$ giao hoán với nhau theo @prop:mlc-join.

Tiếp theo cho $(a, c) \in \theta \cap (\varphi \vee \psi)$. Lấy $n = 3$, với $\varphi_1 = \varphi$, $\varphi_2 = \psi$, $\varphi_3 = \theta$ và $a_1 = a$, $a_2 = c$, $a_3 = a$. Ở đây @eq:jns-crt-hyp đúng: $(a, c) \in \varphi \vee \psi$, và $(c, a) \in \theta \subseteq \psi \vee \theta$. Vậy có ít nhất một $b$ với $b \mathrel{\varphi} a$, $b \mathrel{\psi} c$ và $b \mathrel{\theta} a$. Khi đó cũng có $b \mathrel{\theta} c$, vì $a \mathrel{\theta} c$. Vậy $a \mathrel{(\theta \cap \varphi)} b \mathrel{(\theta \cap \psi)} c$, và $(a, c) \in (\theta \cap \varphi) \vee (\theta \cap \psi)$. Đây là @eq:jns-cd-inclusion, nên $\operatorname{Con} A$ phân phối.
:::

Vậy mỗi thành viên của một đa tạp số học thỏa mãn điều kiện phần dư Trung Hoa. Điều kiện này nói về một đại số, không nói về một đa tạp. Baker và Pixley đưa định lý phần dư Trung Hoa vào tên bài báo của họ về phép nội suy [@bakerpixley1975], là chủ đề của @sec:jns-baker-pixley.

::: example ex:jns-integers (Các số nguyên)
Cho $A = \mathbb{Z}$ xem như một vành. Các vành lập thành một đa tạp có tương đẳng giao hoán, với hạng thức Mal'cev $x - y + z$. Theo @prop:alc-rings-ideals, $\operatorname{Con} \mathbb{Z}$ đẳng cấu với dàn các iđêan $m\mathbb{Z}$ với $m \ge 0$. Ở đây $m\mathbb{Z} \cap k\mathbb{Z} = \operatorname{lcm}(m, k)\mathbb{Z}$ và $m\mathbb{Z} + k\mathbb{Z} = \gcd(m, k)\mathbb{Z}$. Cho $\mathbb{P}$ là tập các số nguyên tố. Với $m \ge 1$ và $q \in \mathbb{P}$, cho $v_q(m)$ là số mũ của $q$ trong $m$. Ánh xạ $m\mathbb{Z} \mapsto (v_q(m))_{q \in \mathbb{P}}$ là một song ánh từ các iđêan khác không lên các dãy trong $\mathbb{N}^{\mathbb{P}}$ có hữu hạn số hạng khác không. Nó đảo ngược thứ tự, vì $m\mathbb{Z} \subseteq k\mathbb{Z}$ khi và chỉ khi $k$ chia hết $m$. Số mũ của $q$ trong $\operatorname{lcm}(m, k)$ là $\max(v_q(m), v_q(k))$, và trong $\gcd(m, k)$ nó là giá trị nhỏ nhất của hai số đó. Vậy ánh xạ biến $\cap$ thành giá trị lớn nhất theo từng tọa độ, và biến $+$ thành giá trị nhỏ nhất theo từng tọa độ. Trong mỗi tọa độ, @eq:mdi-d1 trở thành
$$ \max(a, \min(b, c)) = \min(\max(a, b), \max(a, c)) . $$
Đẳng thức này đúng trên xích $\mathbb{N}$. Nếu $a \ge \min(b, c)$, cả hai vế đều bằng $a$. Nếu $a < \min(b, c)$, cả hai vế đều bằng $\min(b, c)$. Vậy các iđêan khác không thỏa mãn @eq:mdi-d1.

Iđêan $0$ nằm trong mỗi iđêan, nên nó là phần tử nhỏ nhất. Nếu một trong các phần tử $x$, $y$, $z$ là $0$, thì @eq:mdi-d1 cũng đúng. Nếu $x = 0$, cả hai vế đều bằng $0$. Nếu $y = 0$, cả hai vế đều bằng $x \cap z$. Nếu $z = 0$, cả hai vế đều bằng $x \cap y$. Vậy $\operatorname{Con} \mathbb{Z}$ phân phối, và $\mathbb{Z}$ là số học.

Theo @prop:jns-crt, một hệ $x \equiv a_i \pmod{m_i}$ với $m_1, \dots, m_n \ge 1$ có nghiệm khi và chỉ khi $a_i \equiv a_j \pmod{\gcd(m_i, m_j)}$ với mọi $i, j$. Với các $m_i$ đôi một nguyên tố cùng nhau, điều kiện này luôn đúng, và ta thu lại phần tồn tại của định lý phần dư Trung Hoa cho $\mathbb{Z}$ (@thm:rcrt-crt). Nhưng đa tạp các vành không là đa tạp số học: @exr:jns-rings-not-cd cho một vành mà dàn tương đẳng của nó có một dàn con đẳng cấu với $M_3$.
:::

::: check chk:jns-arithmetical

1. Chứng minh rằng $p(x, y, z) = x - y + z$ không là một hạng thức Pixley cho các vành.
2. Hệ $x \equiv 1 \pmod 4$, $x \equiv 3 \pmod 6$ có nghiệm không? Hãy dùng điều kiện của @prop:jns-crt.
:::
