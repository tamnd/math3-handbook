---
title: "Một đại số tự do trong một vành chia"
source: content/A18-noncommutative-rings/02-rings-of-fractions/07-oreq-free-embeds.md
source_hash: "c6f72e08"
translator: agent
reviewed_by: ""
---

Đại số tự do $k\langle x, y \rangle$ không phải là Ore, nên nó không có vành chia các thương trái. Liệu nó có nằm trong một vành chia nào không? Ta dựng một vành $R$ là Ore trái nhưng không phải là Ore phải. Phần 2 của @thm:oreq-jategaonkar tìm được một đại số tự do trong $R$, và $R$ nằm trong vành chia các thương trái của nó.

## Một vành có phép nhân xoắn

Cho $k$ là một trường và $K = k(s)$ là trường các hàm hữu tỉ theo $s$. Phép thế $s^2$ vào chỗ $s$ là một đồng cấu vành đơn ánh $\sigma : K \to K$, $\sigma(f)(s) = f(s^2)$, và nó giữ cố định $k$. Ảnh của nó là trường $k(s^2)$. Phần tử $s$ không thuộc $k(s^2)$: từ $s \, q(s^2) = p(s^2)$ với các đa thức $p, q$, vế trái chỉ có các lũy thừa lẻ của $s$ và vế phải chỉ có các lũy thừa chẵn, nên $p = q = 0$. Vì $s$ là một nghiệm của $X^2 - s^2$, vành $k(s^2) + s \, k(s^2)$ là một trường chứa $k$ và $s$, nên
$$ K = k(s^2) \oplus s \, k(s^2) . $$ {#eq:oreq-even-odd}

Cho $R = K[t; \sigma]$ là tập các tổng hữu hạn $\sum_i a_i t^i$ với $a_i \in K$. Ta cộng chúng theo hệ số và nhân theo quy tắc
$$ \Big( \sum_i a_i t^i \Big) \Big( \sum_j b_j t^j \Big) = \sum_{i, j} a_i \sigma^i(b_j) t^{i + j} . $$ {#eq:oreq-skew-product}
Nói riêng, $t a = \sigma(a) t$ với $a \in K$. Phép nhân cộng tính theo từng thừa số, nên để kiểm tra tính kết hợp, chỉ cần kiểm tra trên các đơn thức. Cả $(a t^i \cdot b t^j) \cdot c t^l$ lẫn $a t^i \cdot (b t^j \cdot c t^l) = a \sigma^i(b \sigma^j(c)) t^{i+j+l}$ đều bằng $a \sigma^i(b) \sigma^{i+j}(c) t^{i+j+l}$, vì $\sigma^i$ là một đồng cấu vành. Vậy $R$ là một vành với phần tử đơn vị $1 = 1 \cdot t^0$, và nó là một $k$-đại số với $k$ thuộc tâm, vì $\sigma$ giữ cố định $k$. Nếu $f$ có số hạng cao nhất $a t^m$ và $g$ có số hạng cao nhất $b t^n$, thì $f g$ có số hạng cao nhất $a \sigma^m(b) t^{m+n} \neq 0$, vì $\sigma$ là đơn ánh. Vậy $R$ là một miền, và bậc của tích bằng tổng các bậc.

::: proposition prop:oreq-one-sided (Phép chia về một phía) {lean="none: Mathlib has skew monoid algebras but no division with remainder for them"}
Cho $R = K[t; \sigma]$ như trên.

1. Với $f, g \in R$ và $g \neq 0$, có $q, r \in R$ sao cho $f = q g + r$ và hoặc $r = 0$ hoặc $\deg r < \deg g$.
2. Mọi iđêan trái của $R$ đều có dạng $R g$ với một $g$ nào đó. Vậy $R$ là Noether trái và là một miền Ore trái.
3. $t R \cap s t R = 0$. Vậy $R$ không phải là một miền Ore phải.
:::

::: proof
1. Ta quy nạp theo $\deg f$. Nếu $f = 0$ hoặc $\deg f < \deg g$, lấy $q = 0$ và $r = f$. Trong trường hợp còn lại, cho $a t^m$ và $b t^n$ là các số hạng cao nhất, với $m \geq n$, và đặt $c = a \, \sigma^{m-n}(b)^{-1}$. Số hạng cao nhất của $c t^{m-n} g$ là $c \sigma^{m-n}(b) t^m = a t^m$. Vậy $f - c t^{m-n} g$ có bậc nhỏ hơn, và quy nạp kết thúc chứng minh.
2. Cho $L \neq 0$ là một iđêan trái, và cho $g \in L$ là một phần tử khác không có bậc nhỏ nhất. Với $f \in L$, phần 1 cho $r = f - q g \in L$ với $r = 0$ hoặc $\deg r < \deg g$. Vậy $r = 0$ và $L = R g$. Mọi iđêan trái đều hữu hạn sinh, nên $R$ là Noether trái (@thm:noeth-equivalent), và ta áp dụng được @prop:oreq-noetherian-domain.
3. Theo @eq:oreq-skew-product, mọi hệ số của $t \sum_j b_j t^j = \sum_j \sigma(b_j) t^{j+1}$ đều thuộc $k(s^2)$, và mọi hệ số của $s t \sum_j b_j t^j$ đều thuộc $s \, k(s^2)$. Một phần tử thuộc cả hai tập có các hệ số thuộc $k(s^2) \cap s \, k(s^2) = 0$, theo @eq:oreq-even-odd.
:::

::: example ex:oreq-division (Một phép chia có dư)
Chia $f = t^2$ cho $g = s t + 1$. Bước đầu dùng $c = \sigma(s)^{-1} = s^{-2}$, và $s^{-2} t g = t^2 + s^{-2} t$. Bước thứ hai chia $- s^{-2} t$ với $c = - s^{-3}$. Kết quả, mà chương trình của chúng ta kiểm tra, là
$$ t^2 = (s^{-2} t - s^{-3}) (s t + 1) + s^{-3} . $$
Về phía kia thì không có phép chia như vậy. Nếu $t^2 = (s t + 1)(c t + e) + r'$ với $c, e, r' \in K$, thì hệ số của $t^2$ cho $s \sigma(c) = 1$, nên $\sigma(c) = s^{-1}$. Nhưng $s^{-1} \notin k(s^2)$, vì $s \notin k(s^2)$.
:::

## Đại số tự do nhúng được

::: theorem thm:oreq-free-embeds (Đại số tự do nhúng được vào một vành chia) {lean="none: Mathlib has no skew polynomial ring over k(s) with the substitution s to s^2"}
Cho $k$ là một trường và $D$ là vành chia các thương trái của $R = k(s)[t; \sigma]$. Khi đó $t$ và $s t$ sinh ra một đại số tự do. Vậy $k\langle x, y \rangle$ đẳng cấu với một vành con của vành chia $D$.
:::

::: proof
$R$ là một $k$-đại số với $k$ thuộc tâm và là một miền, và $t R \cap s t R = 0$ theo @prop:oreq-one-sided. Phần 2 của @thm:oreq-jategaonkar chỉ ra rằng $t$ và $s t$ sinh ra một đại số tự do trong $R$. Theo @prop:oreq-one-sided và @thm:oreq-ore, $R$ là một vành con của $D$.
:::

Một phép kiểm tra trực tiếp cũng cho kết quả đó, và @fig:oreq-one-sided vẽ nó. Mỗi chữ cái là $s^{\varepsilon} t$ với $\varepsilon \in \{0, 1\}$, và $t s^e = s^{2e} t$. Bằng quy nạp theo $n$,
$$ (s^{\varepsilon_1} t)(s^{\varepsilon_2} t) \cdots (s^{\varepsilon_n} t) = s^{N} t^n , \qquad N = \varepsilon_1 + 2 \varepsilon_2 + \cdots + 2^{n-1} \varepsilon_n . $$
Vậy một từ độ dài $n$ theo $t$ và $s t$ bằng $s^N t^n$, trong đó $N$ có các chữ số nhị phân $\varepsilon_1, \dots, \varepsilon_n$, đọc từ phải sang trái. Các từ khác nhau cho các đơn thức $s^N t^n$ khác nhau, và các đơn thức này độc lập tuyến tính trên $k$. Chương trình của chúng ta kiểm tra các từ có độ dài đến $6$. @fig:oreq-embeds vẽ các vành của mục này, vành trước nằm trong vành sau.

::: figure fig:oreq-one-sided {fig=a18-oreq-one-sided width=0.9}
Tám từ độ dài $3$ theo $t$ và $s t$. Từ có các chữ cái $s^{\varepsilon_1} t, s^{\varepsilon_2} t, s^{\varepsilon_3} t$ bằng $s^N t^3$ với $N = \varepsilon_1 + 2 \varepsilon_2 + 4 \varepsilon_3$, nên các từ nằm ở tám vị trí khác nhau $N = 0, \dots, 7$.
:::

::: figure fig:oreq-embeds {fig=a18-oreq-embeds width=0.9}
Ba vành, vành trước nằm trong vành sau. Đại số tự do không phải là Ore. Vành $k(s)[t; \sigma]$ là Ore trái nhưng không phải là Ore phải, và nó nằm trong vành chia các thương trái $D$ của nó.
:::

Vậy một vành không phải là Ore vẫn có thể nằm trong một vành chia. Nhưng khi đó vành chia không gồm các thương trái của vành đó: theo @thm:oreq-ore, các thương trái như vậy chỉ tồn tại với các miền Ore trái.

::: check chk:oreq-free-embeds

1. Tính $(s t)(s t)$ và $t (s t)$ trong $R$.
2. Tìm từ theo $t$ và $s t$ bằng $s^5 t^3$.
3. Thay $\sigma$ bằng ánh xạ đồng nhất của $K$. Vành mới có là Ore trái không? Có là Ore phải không?
:::
