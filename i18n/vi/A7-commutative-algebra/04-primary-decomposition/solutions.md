---
title: "Lời giải"
source: content/A7-commutative-algebra/04-primary-decomposition/solutions.md
source_hash: "481a2689"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pdec-opening
1. Ta có $x^2 y^5 = x \cdot x y^5 \in (x)$, và $x^2 y^5 \in (x^2) \subseteq (x^2, y)$. Trong $(x^2, xy)$, nó bằng $y^5 \cdot x^2$.
2. Đặt $y = -3x$. Mọi phần tử của $(x^2, y + 3x)$ trở thành bội của $x^2$, trong khi $x$ vẫn là $x$.
3. Không. Đơn thức $xy$ nằm trong $(x^2, xy)$, nhưng cả $x^2$ lẫn $y^2$ đều không chia hết nó, nên $xy \notin (x^2, y^2)$.
:::

::: answer chk:pdec-primary
1. Có. Căn $(x, y)$ của nó là tối đại, nên @prop:pdec-maximal-radical áp dụng được.
2. Thương $((x^2, y) : x)$ chứa $x$ và $y$, và không chứa $1$, vì $x \notin (x^2, y)$. Do $(x, y)$ là tối đại, thương đó bằng $(x, y)$. Tiếp theo, $y + 1 \notin (x, y)$, nên $((x^2, y) : y + 1) = (x^2, y)$ theo phần 3 của @lem:pdec-colon-primary.
3. Không. Iđêan $(4, 2x)$ gồm các $f$ với $4 \mid f(0)$ và mọi hệ số khác đều chẵn. Vậy $2 \cdot x \in (4, 2x)$ và $2 \notin (4, 2x)$, trong khi không $x^n$ nào nằm trong nó.
:::

::: answer chk:pdec-first-uniqueness
1. Không. Iđêan $(6)$ không nguyên sơ, vì $2 \cdot 3 \in (6)$ trong khi $2 \notin (6)$ và không lũy thừa nào của $3$ nằm trong $(6)$. Một phân tích nguyên sơ là $(12) = (4) \cap (3)$.
2. Theo @eq:pdec-monomial-colon, $((x^3, y) : x^2) = (x, y)$. Iđêan này tối đại, nên nó là căn của chính nó.
3. Cả $(x^2, y)$ và $(x^2, y + x)$ đều chứa $x^2$, $xy = x(y + x) - x^2$ và $y^2 = (y + x)(y - x) + x^2$, nên chúng chứa $(x, y)^2$. Modulo $(x, y)^2$, chúng là các đường thẳng sinh bởi $y$ và bởi $y + x$ trong mặt phẳng của $x$ và $y$, hai đường này giao nhau tại $0$. Vậy giao của chúng là $(x, y)^2$, và dạng tối tiểu là $(x) \cap (x, y)^2$.
:::

::: answer chk:pdec-associated
1. Ta có $\operatorname{Ass} \mathbb{Z}/8 = \{(2)\}$, vì lớp của $4$ có linh hóa tử $(2)$ và $(8)$ là $(2)$-nguyên sơ. Với $\mathbb{Z} \oplus \mathbb{Z}/6$, phần 1 của @prop:pdec-ass-exact áp dụng cho $0 \to \mathbb{Z} \to \mathbb{Z} \oplus \mathbb{Z}/6 \to \mathbb{Z}/6 \to 0$ cho thấy tập này nằm trong $\{(0), (2), (3)\}$. Các phần tử $(1, 0)$, $(0, 3)$ và $(0, 2)$ có các linh hóa tử đó, nên $\operatorname{Ass} = \{(0), (2), (3)\}$.
2. Các lớp $1$, $x$ và $y^b$ với $b \ge 1$ lập thành một cơ sở của $k[x, y]/(x^2, xy)$. Cho $f = c + c' x + g(y)$ với $g(0) = 0$. Khi đó $xf \equiv cx$ và $yf \equiv cy + y g(y)$, nên $(x, y) f \subseteq I$ buộc $c = 0$ và $g = 0$. Các lớp cần tìm là các $c' x$ với $c' \neq 0$.
3. Không. Theo @thm:pdec-zero-divisors và @ex:pdec-ass-xy, các ước của không là các lớp của các phần tử thuộc $(x) \cup (x, y) = (x, y)$, và $1 + x \notin (x, y)$.
:::

::: answer chk:pdec-embedded
1. Với $(x^2, xy)$, iđêan nguyên tố $(x)$ là cô lập và $(x, y)$ là nhúng. Với $(xy) = (x) \cap (y)$, cả $(x)$ và $(y)$ đều cô lập, vì không iđêan nào chứa iđêan kia.
2. Ở đây $y \notin (x)$ và $y \cdot x^2 \in I$, nên $x^2$ nằm trong thành phần đó. Ngược lại, nếu $sa \in I \subseteq (x^2)$ với $x \nmid s$ thì $x^2 \mid a$, vì $x$ là phần tử nguyên tố. Vậy thành phần đó là $(x^2)$, và thật vậy $(x^3, x^2 y) = (x^2) \cap (x^3, y)$.
3. Phân tích $(12) = (4) \cap (3)$ có các căn $(2)$ và $(3)$. Chúng tối đại và khác nhau, nên không căn nào chứa căn kia.
:::

::: answer chk:pdec-modules
1. Các thương là $\mathbb{Z}^2/(2\mathbb{Z} \oplus \mathbb{Z}) \cong \mathbb{Z}/2$ và $\mathbb{Z}^2/(\mathbb{Z} \oplus 3\mathbb{Z}) \cong \mathbb{Z}/3$. Trong $\mathbb{Z}/p$, mọi ước của không đều nằm trong $(p)$ và triệt tiêu môđun, nên các mảnh là $(2)$-nguyên sơ và $(3)$-nguyên sơ. Không mảnh nào chứa mảnh kia, và $\operatorname{Ass}(\mathbb{Z}^2/(2\mathbb{Z} \oplus 3\mathbb{Z})) = \{(2), (3)\}$ theo @cor:pdec-modules.
2. Các môđun con của $\mathbb{Z}/4$ là $0 \subseteq (2) \subseteq \mathbb{Z}/4$, một xích, nên hai môđun con khác không giao nhau ít nhất là $(2)$, và $0$ là bất khả quy. Trong $\mathbb{Z}/6$, ta có $0 = (2) \cap (3)$, nên $0$ không bất khả quy.
3. Trong $M/\mathbb{Z}(a, 1)$ ta có $(0, 1) \equiv -a (1, 0)$, nên lớp của $(1, 0)$ sinh ra thương, với cấp $2a$. Vậy $M/\mathbb{Z}(a, 1) \cong \mathbb{Z}/2a$, và mảnh này nguyên sơ đúng khi $2a$ là một lũy thừa nguyên tố, tức là khi $a$ là một lũy thừa của $2$. Giao bằng $0$ với mọi $a$, vì $n(a, 1) = (na, \bar n)$ có $na = 0$ chỉ khi $n = 0$. Không mảnh nào chứa mảnh kia. Vậy câu trả lời là $a = 2^j$ với $j \ge 0$.
:::

::: answer chk:pdec-computing
1. Tách $x^2 y$ với $u = x^2$ và $v = y$. Các lá là $(x^2 y, y^2, x^2) = (x^2, y^2)$ và $(x^2 y, y^2, y) = (y)$, nên $(x^2 y, y^2) = (y) \cap (x^2, y^2)$.
2. Các căn là $(y)$ và $(x, y)$, nên $\operatorname{Ass} = \{(y), (x, y)\}$, và $(x, y)$ là nhúng.
3. Với $I = 0$, vế trái là $(x^2)$ còn vế phải là $(x) \cap (x) = (x)$. Chứng minh cần $u$ và $v$ không có biến chung, để từ $u \mid w$ và $v \mid w$ suy ra $uv \mid w$.
:::

## Bài tập

::: solution exr:pdec-integers
Trong $\mathbb{Z}$, ta có $(12) = (4) \cap (3)$. Iđêan $(4)$ là $(2)$-nguyên sơ và $(3)$ là nguyên tố, các căn khác nhau, và không iđêan nào chứa iđêan kia. Trong $k[x]$, ta có $x^3 - x^2 = x^2 (x - 1)$. Các iđêan $(x^2)$ và $(x - 1)$ nguyên tố cùng nhau, vì $1 = x^2 - (x + 1)(x - 1)$, nên giao của chúng bằng tích $(x^3 - x^2)$. Iđêan $(x^2)$ là $(x)$-nguyên sơ theo @prop:pdec-maximal-radical, và $(x - 1)$ là nguyên tố. Trong cả hai vành, các căn là các iđêan tối đại khác nhau, nên không căn nào là nhúng.
:::

::: solution exr:pdec-ass-z12
Lớp của $a$ có linh hóa tử $(12 / \gcd(12, a))$. Điều này cho $\mathbb{Z}$ khi $a = 0$, rồi $(12)$ khi $a = 1, 5, 7, 11$, rồi $(6)$ khi $a = 2, 10$, rồi $(4)$ khi $a = 3, 9$, rồi $(3)$ khi $a = 4, 8$, và $(2)$ khi $a = 6$. Các iđêan nguyên tố là $(2)$ và $(3)$. Tổng quát, lớp của $a$ có linh hóa tử $(n / \gcd(n, a))$. Nó là một iđêan nguyên tố $(p)$ đúng khi $n/\gcd(n, a) = p$, điều này buộc $p \mid n$, và khi $p \mid n$ thì lớp của $n/p$ thỏa mãn.
:::

::: solution exr:pdec-not-power
Căn của $(x^2, y)$ chứa $x$ và $y$, và $(x^2, y) \subseteq (x, y)$, nên căn là iđêan tối đại $(x, y)$. Vậy $(x^2, y)$ là nguyên sơ theo @prop:pdec-maximal-radical. Nếu $(x^2, y) = \mathfrak{p}^n$ với $\mathfrak{p}$ nguyên tố thì $\mathfrak{p} = \operatorname{rad}(\mathfrak{p}^n) = (x, y)$. Với $n = 1$ điều này sai, vì $x \notin (x^2, y)$. Với $n \ge 2$ điều này cũng sai, vì $y \notin (x, y)^2$, nơi mọi hạng tử đều có bậc ít nhất $2$.
:::

::: solution exr:pdec-maximal-radical
1. Cho $B$ có đúng một iđêan nguyên tố $\mathfrak{n}$. Theo @cor:prsp-radical-primes, nó là căn lũy linh, và nó là iđêan tối đại duy nhất. Một phần tử nằm ngoài $\mathfrak{n}$ không nằm trong iđêan tối đại nào, nên nó khả nghịch.
2. Các iđêan nguyên tố của $A/\mathfrak{q}$ là các $\mathfrak{p}/\mathfrak{q}$ với $\mathfrak{p} \supseteq \mathfrak{q}$, và mỗi $\mathfrak{p}$ như vậy chứa $\operatorname{rad}(\mathfrak{q}) = \mathfrak{m}$, nên bằng $\mathfrak{m}$. Theo phần 1, một ước của không của $A/\mathfrak{q}$, vốn không khả nghịch, là lũy linh. Trong $\mathbb{Z}[x]$, ta có $\mathbb{Z}[x]/(p, x) \cong \mathbb{F}_p$, nên $(p, x)$ là tối đại. Nó chứa $(p^n, x)$, và các phần tử sinh của nó có lũy thừa nằm trong $(p^n, x)$, nên nó là căn.
3. Cho $ab \in (x^2)$ với $a \notin (x^2)$. Nếu $x \nmid b$ thì $x^2 \mid a$, vì $x$ là phần tử nguyên tố trong miền phân tích duy nhất $k[x, y]$. Vậy $x \mid b$ và $b^2 \in (x^2)$. Căn $(x)$ là nguyên tố và nằm thực sự trong $(x, y)$.
:::

::: solution exr:pdec-power-not-primary
1. Quan hệ $z^2 = xy$ đưa mỗi đơn thức về một $x^a y^b$ hoặc $x^a y^b z$ nào đó, nên các lớp này sinh ra $A$. Một bội khác không $(xy - z^2) G$ có bậc theo $z$ ít nhất là $2$, nên không tổ hợp khác không nào có bậc theo $z$ không quá $1$ nằm trong $(xy - z^2)$. Quan hệ là thuần nhất, nên $A$ được phân bậc theo bậc, và phần bậc $1$ có cơ sở $x, y, z$. Iđêan $\mathfrak{p}^2 = (x^2, xz, z^2)$ được sinh ở bậc $2$, nên nó nằm trong các phần có bậc ít nhất $2$, và $x \notin \mathfrak{p}^2$.
2. Ta có $A/\mathfrak{p} = k[x, y, z]/(x, z, xy - z^2) = k[x, y, z]/(x, z) \cong k[y]$, và $A/(x) = k[x, y, z]/(x, z^2) \cong k[y, z]/(z^2)$.
3. Như trong chứng minh, một phần tử $f + zg$ với $f \neq 0$ không phải là ước của không. Vậy mọi ước của không đều nằm trong $(z)$, và nó lũy linh, vì $z^2 = 0$. Vậy $(x)$ là nguyên sơ, và căn của nó là nghịch ảnh ngược $(x, z) = \mathfrak{p}$ của $(z)$.
:::

::: solution exr:pdec-staircase
1. Một đơn thức nằm trong $(x^2, y) \cap (x, y^3)$ khi có một phần tử sinh của mỗi iđêan chia hết nó. Điều đó xảy ra khi bội chung nhỏ nhất của hai phần tử sinh đó chia hết nó. Các bội chung nhỏ nhất của từng cặp cho $x^2$, $x^2 y^3$, $xy$ và $y^3$, nên giao là $(x^2, xy, y^3) = I$. Tiếp theo, cho $J$ là một iđêan sao cho các iđêan của $A/J$ lập thành một xích. Nếu $J = J_1 \cap J_2$ thì $J_1 / J$ và $J_2 / J$ so sánh được, nên $J$ là iđêan nhỏ hơn trong hai iđêan $J_1$ và $J_2$. Bây giờ $A/(x^2, y) \cong k[x]/(x^2)$ và $A/(x, y^3) \cong k[y]/(y^3)$, và các iđêan của chúng lập thành xích theo @exr:nart-chain.
2. Đặt $K = (x + y^2, y^3)$. Khi đó $A/K \cong k[y]/(y^3)$ với $x \mapsto -y^2$, nên $K$ là bất khả quy theo phần 1. Modulo $K$, ta có $x^2 \equiv y^4 \equiv 0$ và $xy \equiv -y^3 \equiv 0$, nên $I \subseteq J \cap K$ với $J = (x^2, y)$. Để có dấu bằng, ta so sánh số chiều trên $k$. Dãy khớp $0 \to A/(J \cap K) \to A/J \oplus A/K \to A/(J + K) \to 0$, với $J + K = (x, y)$, cho $\dim_k A/(J \cap K) = 2 + 3 - 1 = 4$. Và $A/I$ có cơ sở $1, x, y, y^2$. Vậy $I = J \cap K$.
3. Iđêan $I$ là $(x, y)$-nguyên sơ, nên phân tích nguyên sơ tối tiểu của nó có một mảnh, chính là $I$, và phân tích này duy nhất. Các phân tích bất khả quy không duy nhất: $x \in (x, y^3)$, trong khi $x \notin K$, vì $x \mapsto -y^2 \neq 0$ trong $A/K$. Điều không đổi là căn $(x, y)$ của mỗi mảnh bất khả quy. Số mảnh, khi không có mảnh nào thừa, cũng không đổi, ở đây là hai. Noether đã chứng minh điều này trong trường hợp tổng quát, và ta không chứng minh nó ở đây.
:::

::: solution exr:pdec-ass-axes
Trong $k[x, y]$, ta có $(xy) = (x) \cap (y)$, vì $x$ và $y$ là các phần tử nguyên tố khác nhau của một miền phân tích duy nhất. Đây là một phân tích nguyên sơ tối tiểu, nên $\operatorname{Ass} = \{(x), (y)\}$ theo @prop:pdec-ass-decomposition. Lớp của $y$ có linh hóa tử $((xy) : y) = (x)$, và lớp của $x$ có linh hóa tử $(y)$. Theo @thm:pdec-zero-divisors, các ước của không của $k[x, y]/(xy)$ là các lớp của các $f$ với $x \mid f$ hoặc $y \mid f$, kể cả $0$. Với $(x^2, xy)$, @eq:pdec-opening cho $\operatorname{Ass} = \{(x), (x, y)\}$, với các lớp của $y$ và của $x$ làm nhân chứng, theo @ex:pdec-colon-xy. Các ước của không là các lớp trong $(x) \cup (x, y) = (x, y)$, tức là các $f$ với $f(0, 0) = 0$.
:::

::: solution exr:pdec-symbolic-square
Lớp của $y$ trong $A/\mathfrak{p} \cong k[y]$ khác $0$, nên $y \notin \mathfrak{p}$, và $yx = z^2 \in \mathfrak{p}^2$. Vậy $x \in \mathfrak{p}^{(2)}$. Theo phần 1 của @exr:pdec-power-not-primary, $x \notin \mathfrak{p}^2$. Theo phần 3 của @prop:pdec-power-not-primary, $(x)$ là $\mathfrak{p}$-nguyên sơ và chứa $\mathfrak{p}^2$, nên $\mathfrak{p}^{(2)} \subseteq (x)$ theo @prop:pdec-symbolic. Cùng với $x \in \mathfrak{p}^{(2)}$, điều này cho $\mathfrak{p}^{(2)} = (x)$. Cuối cùng, $z \neq 0$ trong $A/(x) \cong k[y, z]/(z^2)$, nên $z \notin \mathfrak{p}^{(2)}$.
:::

::: solution exr:pdec-variables
Một iđêan nguyên tố chứa $\mathfrak{p}^m$ đúng khi nó chứa $\mathfrak{p}$, nên $\operatorname{rad}(\mathfrak{p}^m) = \mathfrak{p}$. Cho $B = k[x_{r + 1}, \dots, x_n]$. Iđêan $\mathfrak{p}^m$ được sinh trên $B$ bởi các đơn thức theo $x_1, \dots, x_r$ có bậc ít nhất $m$. Vậy $A/\mathfrak{p}^m$ là một $B$-môđun tự do, với cơ sở là các đơn thức theo $x_1, \dots, x_r$ có bậc nhỏ hơn $m$. Viết $f = f_0 + f_1$ với $f_0 \in B$ và $f_1 \in \mathfrak{p}$, nên $f_1^m \in \mathfrak{p}^m$. Cho $f \notin \mathfrak{p}$ và $fg \in \mathfrak{p}^m$. Khi đó $f_0 \neq 0$ và $f_0^m g \equiv (-f_1)^m g \equiv 0$. Phép nhân với $f_0^m \neq 0$ là đơn ánh trên một môđun tự do trên miền nguyên $B$, nên $g \in \mathfrak{p}^m$. Vậy $\mathfrak{p}^m$ là $\mathfrak{p}$-nguyên sơ, và $\mathfrak{p}^{(m)} = \mathfrak{p}^m$ theo @prop:pdec-symbolic.
:::

::: solution exr:pdec-first-uniqueness
1. Ta có $ax \in I$ đúng khi $ax \in \mathfrak{q}_i$ với mọi $i$. Nếu $a^n \in J$ và $a^m \in K$ thì $a^{n + m} \in J \cap K$, và bao hàm kia đúng vì $J \cap K$ nằm trong $J$ và trong $K$. Quy nạp cho trường hợp giao hữu hạn.
2. Cho $\mathfrak{p} \supseteq J_1 \cap \dots \cap J_t$, và giả sử $a_i \in J_i \setminus \mathfrak{p}$ với mỗi $i$. Khi đó $a_1 \cdots a_t$ nằm trong mọi $J_i$, do đó nằm trong $\mathfrak{p}$, và $\mathfrak{p}$ không nguyên tố. Trong định lý, điều này áp dụng cho $\mathfrak{p} = \operatorname{rad}(I : x) = \bigcap_{i \in T} \mathfrak{p}_i$.
3. Ta có $(x) \subseteq (x, y)$, nên $(x) \cap (x, y) = (x)$. Vì $(x)$ là nguyên tố, $((x) : a)$ bằng $(x)$ khi $a \notin (x)$ và bằng $A$ khi $a \in (x)$. Vậy các căn là $(x)$ và $A$, không bao giờ là $(x, y)$. Điều kiện 1 thỏa, còn điều kiện 2 không thỏa: mảnh $(x, y)$ chứa giao $(x)$ của các mảnh còn lại.
:::

::: solution exr:pdec-zero-divisors
1. Cho $M \neq 0$. Tập các $\operatorname{Ann}(x)$ với $x \neq 0$ khác rỗng, và nó có các phần tử tối đại, vì $A$ là Noether. Chúng là nguyên tố theo @prop:pdec-ass-nonempty, nên $\operatorname{Ass} M \neq \emptyset$. Nếu $ax = 0$ với $x \neq 0$ thì $a \in \operatorname{Ann}(x)$, iđêan này nằm trong một $\operatorname{Ann}(x')$ tối đại, là một iđêan nguyên tố liên kết. Bao hàm kia đúng vì mỗi phần tử của $\operatorname{Ann}(x)$ triệt tiêu $x$.
2. Iđêan $(x_1^2, x_2^2, \dots)$ được sinh tuyến tính bởi các đơn thức có một số mũ nào đó ít nhất là $2$. Vậy các đơn thức không có nhân tử bình phương lập thành một cơ sở của $A$. Mỗi $x_i$ đều lũy linh, nên mọi iđêan nguyên tố đều chứa $\mathfrak{m}$, và $\mathfrak{m}$ là tối đại, vì $A/\mathfrak{m} \cong k$. Bây giờ cho $f \neq 0$ chỉ chứa $x_1, \dots, x_{N - 1}$. Nhân các đơn thức không có nhân tử bình phương của nó với $x_N$ cho các đơn thức không có nhân tử bình phương khác nhau, nên $x_N f \neq 0$, và $\operatorname{Ann}(f) \neq \mathfrak{m}$. Ngoài ra $\operatorname{Ann}(0) = A$.
3. Iđêan nguyên tố duy nhất là $\mathfrak{m}$, và nó không là linh hóa tử nào, nên $\operatorname{Ass}_A A = \emptyset$ dù $A \neq 0$. Và $x_1 \neq 0$ là một ước của không, vì $x_1 \cdot x_1 = 0$, nhưng nó không nằm trong iđêan nguyên tố liên kết nào. Vành này không Noether, nên phần 1 không áp dụng được.
:::

::: solution exr:pdec-second-uniqueness
1. Ta quy nạp theo số $t$ các iđêan nguyên tố; trường hợp $t = 1$ là hiển nhiên. Cho $J \subseteq \mathfrak{p}_1 \cup \dots \cup \mathfrak{p}_t$ với $t \ge 2$, và giả sử $J$ không nằm trong $\mathfrak{p}_i$ nào. Theo giả thiết quy nạp, $J$ không nằm trong hợp của $t - 1$ iđêan bất kỳ trong số đó. Vậy với mỗi $i$ có $a_i \in J$ nằm ngoài mọi $\mathfrak{p}_j$ với $j \neq i$, và khi đó $a_i \in \mathfrak{p}_i$. Đặt $a = \sum_i \prod_{l \neq i} a_l \in J$. Với mỗi $j$, các số hạng với $i \neq j$ chứa $a_j$, nên chúng nằm trong $\mathfrak{p}_j$. Số hạng với $i = j$ thì không, vì $\mathfrak{p}_j$ là nguyên tố. Vậy $a$ không nằm trong $\mathfrak{p}_j$ nào, mâu thuẫn.
2. Phần tử $1$ không nằm trong iđêan nguyên tố nào, và nếu $s, t \notin \mathfrak{p}_i$ thì $st \notin \mathfrak{p}_i$. Vậy $S$ là tập nhân. Tiếp theo, $\mathfrak{p}_j \cap S = \emptyset$ nghĩa là $\mathfrak{p}_j \subseteq \bigcup_{\mathfrak{p}_i \in \Sigma} \mathfrak{p}_i$. Theo phần 1, điều này xảy ra đúng khi $\mathfrak{p}_j \subseteq \mathfrak{p}_i$ với một $\mathfrak{p}_i \in \Sigma$ nào đó, tức là khi $\mathfrak{p}_j \in \Sigma$.
3. Với $\mathfrak{p}_j \notin \Sigma$, chọn $s_j \in \mathfrak{p}_j \cap S$ và $n_j$ với $s_j^{n_j} \in \mathfrak{q}_j$. Cho $a \in \bigcap_{\mathfrak{p}_i \in \Sigma} \mathfrak{q}_i$ và $s = \prod_{\mathfrak{p}_j \notin \Sigma} s_j^{n_j} \in S$. Khi đó $sa$ nằm trong mọi $\mathfrak{q}_j$, do đó nằm trong $I$. Ngược lại, cho $sa \in I$ với $s \in S$, và $\mathfrak{p}_i \in \Sigma$. Khi đó $sa \in \mathfrak{q}_i$, và không lũy thừa nào của $s$ nằm trong $\mathfrak{q}_i$, nên $a \in \mathfrak{q}_i$. Với một $\mathfrak{p}_i$ cô lập, tập $\{\mathfrak{p}_i\}$ là cô lập, và đây là @thm:pdec-second-uniqueness. Với $(x^2, xy)$, các tập cô lập là $\emptyset$, $\{(x)\}$ và $\{(x), (x, y)\}$, với các giao tương ứng $A$, $(x)$ và $I$.
:::

::: solution exr:pdec-monomial
1. Trong chứng minh của @prop:pdec-monomial, mỗi biến có trong $uv$ số mũ bằng số mũ của nó trong $u$ hoặc trong $v$, nên $u \mid w$ và $v \mid w$ cho $uv \mid w$. Với $I = 0$ và $u = v = x$, vế trái $(x^2)$ khác $(x) \cap (x) = (x)$.
2. Tách $xy$ với $u = x$, $v = y$, thành $(x, yz)$ và $(y, xz)$. Tiếp theo tách $yz$ và $xz$: $(x, yz) = (x, y) \cap (x, z)$ và $(y, xz) = (x, y) \cap (y, z)$. Để kiểm tra, $(x, y) \cap (x, z)$ được sinh bởi các bội chung nhỏ nhất $x, xz, xy, yz$, nên nó bằng $(x, yz)$. Khi đó $(x, yz) \cap (y, z)$ được sinh bởi $xy$, $xz$, $yz$ và $yz$, điều này cho @eq:pdec-three-lines.
3. Ba iđêan nguyên tố khác nhau. Ngoài ra $(x, z) \cap (y, z) = (xy, z)$ không nằm trong $(x, y)$, vì $z \notin (x, y)$, và theo tính đối xứng, điều tương tự đúng với hai mảnh còn lại. Vậy phân tích là tối tiểu. Mỗi iđêan nguyên tố thiếu một biến mà mỗi iđêan nguyên tố khác chứa, nên không iđêan nguyên tố nào chứa iđêan khác, và cả ba đều cô lập.
:::

::: solution exr:pdec-monomial-witness
1. @alg:pdec-monomial cho một phân tích tối tiểu $I = \mathfrak{q}_1 \cap \dots \cap \mathfrak{q}_r$ thành các iđêan đơn thức, với các căn $\mathfrak{p}_i$ sinh bởi các biến, theo @lem:pdec-monomial-pieces. Trong chứng minh của @prop:pdec-ass-decomposition, $\bigcap_{j \neq i} \mathfrak{q}_j$ là một iđêan đơn thức không nằm trong $\mathfrak{q}_i$. Vậy ta có thể lấy phần tử được gọi là $x_i$ trong chứng minh đó là một đơn thức $w$ của iđêan này nằm ngoài $\mathfrak{q}_i$. Cho $N$ là số mũ được gọi là $n$ ở đó. Khi đó $\mathfrak{p}_i^{N - 1} w$ là một iđêan đơn thức không nằm trong $I$, nên ta có thể lấy phần tử $y$ của chứng minh là một đơn thức. Chứng minh cho $(I : y) = \mathfrak{p}_i$, và mọi iđêan nguyên tố liên kết đều là một $\mathfrak{p}_i$ nào đó.
2. Theo @eq:pdec-monomial-colon, $(I : m)$ chỉ phụ thuộc vào các số mũ $\max(g_i - m_i, 0)$ của mỗi phần tử sinh $g$. Vì $g_i \le L_i$, các số mũ này không đổi khi ta thay $m_i \ge L_i$ bởi $L_i$. Vậy $(I : m) = (I : m')$, và $m'$ chia hết $L$.
3. Theo các phần 1 và 2, mọi iđêan nguyên tố liên kết đều là một $(I : m)$ nào đó với $m \mid L$. Ngược lại, một iđêan nguyên tố $(I : m)$ là linh hóa tử của lớp của $m$, nên nó là liên kết. Các đơn thức chia hết $L$ chỉ có hữu hạn.
:::

::: solution exr:pdec-lasker
1. Theo định lý cơ sở Hilbert, $k[x_1, \dots, x_n]$ và $\mathbb{Z}[x_1, \dots, x_n]$ là Noether, vì $k$ và $\mathbb{Z}$ là Noether. Vậy A4, @thm:noeth-lasker-noether áp dụng được, và @prop:pdec-minimal-exists làm cho phân tích trở thành tối tiểu.
2. Giả sử điều kiện cũ đúng, và cho $ab \in \mathfrak{q}$ với $a \notin \mathfrak{q}$. Lấy $J = (a)$ và $K = (b)$. Khi đó $b \in \operatorname{rad}(\mathfrak{q})$. Ngược lại, cho $JK \subseteq \mathfrak{q}$ và $a \in J \setminus \mathfrak{q}$. Với $b \in K$, ta có $ab \in \mathfrak{q}$, nên có một $b^n \in \mathfrak{q}$, và $K \subseteq \operatorname{rad}(\mathfrak{q})$.
3. Cho $f = 2g$. Khi đó $f \in (4, x)$ đúng khi $4 \mid f(0)$, tức là $2 \mid g(0)$, tức là $g \in (2, x)$. Vậy $(2) \cap (4, x) = 2 (2, x) = (4, 2x)$. Iđêan $(2)$ là nguyên tố, vì $\mathbb{Z}[x]/(2) \cong \mathbb{F}_2[x]$. Theo phần 2 của @exr:pdec-maximal-radical, $(4, x)$ là $(2, x)$-nguyên sơ. Không mảnh nào chứa mảnh kia, vì $2 \notin (4, x)$ và $x \notin (2)$. Iđêan nguyên tố $(2, x)$ chứa $(2)$, nên nó là nhúng.
:::

::: solution exr:pdec-macaulay
1. Các căn $(x) \subsetneq (x, y)$ của @eq:pdec-opening làm cho $(x, y)$ là nhúng.
2. Vành $k[x_1, \dots, x_n]$ là miền phân tích duy nhất, nên mỗi $f_i$ sinh ra một iđêan nguyên tố. Cho $ab \in (f_i^{e_i})$ với $a \notin (f_i^{e_i})$. Nếu $f_i \nmid b$ thì $f_i^{e_i} \mid a$, điều này sai. Vậy $f_i \mid b$, $b^{e_i} \in (f_i^{e_i})$, và $(f_i^{e_i})$ là $(f_i)$-nguyên sơ. Theo tính phân tích duy nhất, một đa thức nằm trong mọi $(f_i^{e_i})$ đúng khi $f$ chia hết nó. Tích của các $f_j^{e_j}$ với $j \neq i$ nằm trong các mảnh khác nhưng không nằm trong $(f_i^{e_i})$, nên phân tích là tối tiểu. Nếu $(f_i) \subseteq (f_j)$ thì $f_j \mid f_i$, nên $i = j$, và không iđêan nguyên tố nào là nhúng.
3. Cho $g = xh \in (y, z)$. Đặt $y = z = 0$ ta được $x h(x, 0, 0) = 0$, nên $h \in (y, z)$. Vậy $(x) \cap (y, z) = x (y, z) = (xy, xz)$. Các iđêan nguyên tố $(x)$ và $(y, z)$ không so sánh được, nên không iđêan nào là nhúng. Nhưng $A/(x) \cong k[y, z]$ có số chiều ít nhất $2$, nhờ xích $0 \subsetneq (y) \subsetneq (y, z)$. Còn $A/(y, z) \cong k[x]$ có số chiều $1$, vì các iđêan nguyên tố khác không của nó đều tối đại. Vậy các thành phần, mặt phẳng $x = 0$ và trục $x$, có số chiều khác nhau.
:::

::: solution exr:pdec-compute
Các phần tử sinh tối tiểu là $x^3, x^2 y, x y^2 z, z^2$. Tách $x^2 y$ thành $(x^2, xy^2 z, z^2)$ và lá $(x^3, y, z^2)$. Tách $x y^2 z$ trong iđêan thứ nhất thành lá $(x, z^2)$ và $(x^2, y^2 z, z^2)$. Tách $y^2 z$ thành các lá $(x^2, y^2, z^2)$ và $(x^2, z)$. Không lá nào chứa lá khác. Các lá với các biến $x, z$ giao nhau thành $(x, z^2) \cap (x^2, z) = (x^2, xz, z^2) = (x, z)^2$. Các lá với $x, y, z$ giao nhau thành $(x^3, y, z^2) \cap (x^2, y^2, z^2) = (x^3, x^2 y, y^2, z^2)$. Vậy $I = (x, z)^2 \cap (x^3, x^2 y, y^2, z^2)$, và $\operatorname{Ass}(A/I) = \{(x, z), (x, y, z)\}$, với $(x, y, z) \supseteq (x, z)$ là nhúng. Với $m = x^2 z \notin I$, @eq:pdec-monomial-colon cho $(I : m) = (x, y, y^2, z) = (x, y, z)$.
:::

::: solution exr:pdec-lean
Thư viện chứng minh mệnh đề này dưới tên `Ideal.isPrime_radical`.

```lean
import Mathlib

example (R : Type*) [CommRing R] {I : Ideal R} (hI : I.IsPrimary) :
    I.radical.IsPrime := by
  exact Ideal.isPrime_radical hI
```
:::
