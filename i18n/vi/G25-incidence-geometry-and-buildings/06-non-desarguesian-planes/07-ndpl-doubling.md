---
title: "Nhân đôi các quaternion"
source: content/G25-incidence-geometry-and-buildings/06-non-desarguesian-planes/07-ndpl-doubling.md
source_hash: "b96aba2c"
translator: agent
reviewed_by: ""
---

Các tựa thể của các Mục 6.3 đến 6.6 giữ luật phân phối trái và mất luật phân phối phải. Mục 6.8 đi theo hướng ngược lại. Mục đó giữ cả hai luật phân phối và chỉ bỏ một phần của luật kết hợp. Mục này dựng đại số cho Mục 6.8. Ta nhân đôi một đại số có một phép liên hợp, chẳng hạn các quaternion, thành một đại số có số chiều gấp đôi. Tích sau khi nhân đôi không có tính kết hợp, nhưng chuẩn vẫn có tính nhân, và hai dạng yếu của luật kết hợp vẫn đúng.

## Đại số có một phép liên hợp

Trong mục này, $F$ là một trường. Một đại số trên $F$ là một không gian vectơ trên $F$ với một tích song tuyến tính và một phần tử $1$ thỏa $1x = x1 = x$. Ta không đòi hỏi tích có tính kết hợp. Ta đồng nhất $c \in F$ với $c \cdot 1$.

Giả sử $Q$ là một đại số có tính kết hợp trên $F$, và $a \mapsto \bar a$ là một ánh xạ $F$-tuyến tính từ $Q$ vào $Q$. Ta nói rằng ánh xạ này là một phép liên hợp của $Q$ nếu với mọi $a, b \in Q$:

1. $\bar{\bar a} = a$, và $\overline{a b} = \bar b \, \bar a$;
2. $t(a) = a + \bar a$ nằm trong $F$;
3. $N(a) = a \bar a$ nằm trong $F$, và $\bar a a = a \bar a$.

Ta gọi $t(a)$ là vết và $N(a)$ là chuẩn của $a$. Sau đây là hai ví dụ mà ta cần.

- Giả sử $F$ có đặc số khác $2$, và $Q = (\alpha, \beta)_F$ là một đại số quaternion (@def:csa-quaternion-algebra), với $\bar x = x_0 - x_1 i - x_2 j - x_3 ij$. Khi đó $t(x) = 2 x_0$, chuẩn là chuẩn của @eq:csa-norm, nửa đầu của quy tắc 1 là hiển nhiên, và nửa sau là phần 1 của @prop:csa-quaternion-norm. Với $F = \mathbb{R}$ và $\alpha = \beta = -1$, đây là $\mathbb{H}$, với $N(x) = x_0^2 + x_1^2 + x_2^2 + x_3^2$.
- Giả sử $F$ là một trường bất kỳ và $Q = M_2(F)$. Với một ma trận $a$ có các hàng $(a_{11}, a_{12})$ và $(a_{21}, a_{22})$, cho $\bar a$ là ma trận phụ hợp, có các hàng $(a_{22}, -a_{12})$ và $(-a_{21}, a_{11})$. Khi đó $t(a)$ là vết của $a$ và $N(a) = \det a$, và $\overline{ab} = \bar b \, \bar a$ là quy tắc cho ma trận phụ hợp của một tích. Ví dụ này cũng dùng được trong đặc số $2$.

Ba sự kiện suy ra từ các quy tắc. Thứ nhất, chuẩn có tính nhân:
$$ N(ab) = a b \, \bar b \, \bar a = a \, N(b) \, \bar a = N(a) N(b) , $$
vì $N(b)$ nằm trong $F$ và giao hoán với $a$. Thứ hai, $a^2 - t(a) a + N(a) = a^2 - (a + \bar a) a + \bar a a = 0$. Thứ ba, $t(uv) = t(vu)$. Thật vậy, thay $\bar u = t(u) - u$ và $\bar v = t(v) - v$ vào $\bar v \bar u$ và $\bar u \bar v$. Các số hạng chứa vết giống nhau trong cả hai tích, nên $\bar v \bar u - \bar u \bar v = vu - uv$, và
$$ t(uv) - t(vu) = uv + \bar v \bar u - vu - \bar u \bar v = 0 . $$ {#eq:ndpl-trace-swap}
Từ các quy tắc 1 và 2, ta cũng được quy tắc cho một tổng. Vì $N(u + v) = (u + v)(\bar u + \bar v)$, và $v \bar u$ là liên hợp của $u \bar v$, ta có
$$ N(u + v) = N(u) + N(v) + t(u \bar v) . $$ {#eq:ndpl-norm-sum}

## Đại số nhân đôi

::: definition def:ndpl-doubling (Phép nhân đôi Cayley-Dickson) {lean="none: Mathlib has no Cayley-Dickson doubling and no octonions"}
Giả sử $Q$ là một đại số có tính kết hợp trên $F$ với một phép liên hợp, và $\gamma \in F$, $\gamma \ne 0$. **Phép nhân đôi Cayley-Dickson** của $Q$ theo $\gamma$ là không gian vectơ $C = Q \oplus Q$ với tích
$$ (a, b)(c, d) = (a c + \gamma \, \bar d \, b, \ \ d a + b \, \bar c) . $$ {#eq:ndpl-doubling}
Trên $C$, ta đặt $\overline{(a, b)} = (\bar a, -b)$ và $N(a, b) = N(a) - \gamma N(b)$.
:::

Tích này song tuyến tính, và $(1, 0)$ là một phần tử đơn vị: $(1, 0)(c, d) = (c, d)$ và $(a, b)(1, 0) = (a, b)$. Các phần tử $(a, 0)$ tạo thành một bản sao của $Q$, và ta viết $a$ thay cho $(a, 0)$. Đặt $\ell = (0, 1)$. Khi đó quy tắc nhân cho
$$ b \ell = (0, b), \qquad \ell a = (0, \bar a) = \bar a \ell, \qquad \ell^2 = \gamma . $$
Vậy $(a, b) = a + b \ell$, và $C$ có số chiều gấp đôi số chiều của $Q$.

::: theorem thm:ndpl-doubling (Đại số nhân đôi) {lean="none: Mathlib has QuaternionAlgebra, but no Cayley-Dickson doubling and no octonions"}
Giả sử $C$ là phép nhân đôi Cayley-Dickson của $Q$ theo $\gamma$, và $x, y \in C$.

1. $x + \bar x$ và $x \bar x = \bar x x = N(x)$ nằm trong $F$, và $\overline{x y} = \bar y \, \bar x$.
2. $N(x y) = N(x) N(y)$.
3. $\bar x (x y) = N(x) \, y = (y x) \bar x$.
4. $x (x y) = x^2 y$ và $(y x) x = y x^2$.
:::

Kế hoạch của chứng minh:

1. Các phần 1 và 2 là các phép tính với @eq:ndpl-doubling và ba sự kiện về $Q$.
2. Nửa đầu của phần 3 cũng là một phép tính.
3. Nửa sau của phần 3 suy ra từ nửa đầu bằng phép liên hợp.
4. Phần 4 suy ra từ phần 3, vì $\bar x = t(x) - x$ và $x^2 = t(x) x - N(x)$.

::: proof
Cho $x = (a, b)$ và $y = (c, d)$.

Phần 1. Ta có $x + \bar x = (a + \bar a, 0) = t(a)$. Với $c = \bar a$ và $d = -b$ trong @eq:ndpl-doubling, ta được
$$ x \bar x = (a \bar a - \gamma \bar b b, \ -b a + b a) = N(a) - \gamma N(b) , \qquad \bar x x = (\bar a a - \gamma \bar b b, \ b \bar a - b \bar a) = N(x) . $$
Bây giờ $xy = (ac + \gamma \bar d b, \ da + b \bar c)$, nên $\overline{xy} = (\bar c \bar a + \gamma \bar b d, \ -da - b \bar c)$. Mặt khác, $\bar y \bar x = (\bar c, -d)(\bar a, -b) = (\bar c \bar a + \gamma \bar b d, \ -b \bar c - d a)$. Hai kết quả này bằng nhau.

Phần 2. Theo @eq:ndpl-norm-sum và sự kiện thứ nhất,
$$ N(a c + \gamma \bar d b) = N(a) N(c) + \gamma^2 N(d) N(b) + \gamma \, t(a c \, \bar b d) , $$
$$ N(d a + b \bar c) = N(d) N(a) + N(b) N(c) + t(d a c \, \bar b) , $$
trong đó ta đã dùng $\overline{\bar d b} = \bar b d$ và $\overline{b \bar c} = c \bar b$. Vậy
$$ N(xy) = \big(N(a) - \gamma N(b)\big)\big(N(c) - \gamma N(d)\big) + \gamma \big( t(a c \bar b \cdot d) - t(d \cdot a c \bar b) \big) , $$
và theo @eq:ndpl-trace-swap, biểu thức trong ngoặc cuối bằng $0$.

Phần 3. Viết $xy = (p, r)$ với $p = ac + \gamma \bar d b$ và $r = da + b \bar c$. Khi đó $\bar x (x y) = (\bar a, -b)(p, r) = (\bar a p - \gamma \bar r b, \ r \bar a - b \bar p)$. Ở đây $\bar r = \bar a \bar d + c \bar b$ và $\bar p = \bar c \bar a + \gamma \bar b d$. Vậy
$$ \bar a p - \gamma \bar r b = N(a) c + \gamma \bar a \bar d b - \gamma \bar a \bar d b - \gamma c \, \bar b b = \big(N(a) - \gamma N(b)\big) c , $$
$$ r \bar a - b \bar p = N(a) d + b \bar c \bar a - b \bar c \bar a - \gamma b \bar b d = \big(N(a) - \gamma N(b)\big) d . $$
Vậy $\bar x (x y) = N(x) y$ với mọi $x, y$. Áp dụng phép liên hợp của phần 1 cho đẳng thức này với $\bar x$ và $\bar y$. Vì $\bar{\bar x} = x$ và $N(\bar x) = N(x)$, ta được $(y x) \bar x = N(x) y$.

Phần 4. Theo phần 1, $\bar x = t(x) - x$ với $t(x) = x + \bar x \in F$, và $x^2 = t(x) x - x \bar x = t(x) x - N(x)$. Vậy
$$ \bar x (x y) = t(x) \, x y - x (x y) , \qquad N(x) y = t(x) \, x y - x^2 y . $$
Theo phần 3, hai vế này bằng nhau, nên $x (x y) = x^2 y$. Tương tự, $(yx) \bar x = N(x) y$ cho $(y x) x = y x^2$.
:::

Phần 1 nói rằng phép liên hợp của $C$ thỏa các quy tắc 1 đến 3, nhưng $C$ không nhất thiết có tính kết hợp, như ví dụ dưới đây cho thấy. Ta không dùng $\gamma \ne 0$. Giả thiết của hệ quả tiếp theo cần điều này, vì $N(0, 1) = -\gamma$.

Giả sử $N(x) \ne 0$ với mỗi $x \ne 0$ trong $C$. Khi đó mỗi $x \ne 0$ có nghịch đảo $x^{-1} = N(x)^{-1} \bar x$, và theo phần 3,
$$ x^{-1} (x y) = y = (y x) x^{-1} . $$ {#eq:ndpl-doubling-inverse}
Ngoài ra, theo phần 3 với $\bar x$, ta có $x (x^{-1} w) = w = (w x^{-1}) x$. Vậy phương trình $x z = w$ có nghiệm duy nhất $z = x^{-1} w$, và $z x = w$ có nghiệm duy nhất $z = w x^{-1}$. Nếu $N(x) = 0$ với một $x \ne 0$ nào đó, thì $x \bar x = 0$ với $\bar x \ne 0$, và $x$ là một ước của không.

## Các số octonion

Lấy $Q = \mathbb{H}$ và $\gamma = -1$. Phép nhân đôi là đại số $\mathbb{O}$ của các số octonion, có số chiều $8$ trên $\mathbb{R}$. Chuẩn của đại số này là
$$ N(a + b \ell) = N(a) + N(b) , $$
một tổng của tám bình phương. Chuẩn chỉ bằng $0$ khi $x = 0$, nên mỗi số octonion khác $0$ có một nghịch đảo, và @eq:ndpl-doubling-inverse đúng trong $\mathbb{O}$. Ta đánh số một cơ sở:
$$ e_1 = i, \quad e_2 = j, \quad e_3 = i j, \quad e_4 = \ell, \quad e_5 = i \ell, \quad e_6 = j \ell, \quad e_7 = (ij) \ell . $$
Với @eq:ndpl-doubling, ta tìm được $e_s^2 = -1$ với mỗi $s$, $e_s e_r = -e_r e_s$ với $s \ne r$, và bảy quy tắc
$$ e_1 e_2 = e_3, \ e_1 e_4 = e_5, \ e_1 e_7 = e_6, \ e_2 e_4 = e_6, \ e_2 e_5 = e_7, \ e_3 e_4 = e_7, \ e_3 e_6 = e_5 . $$ {#eq:ndpl-octonion-rules}
Chẳng hạn, $e_1 e_7 = (i, 0)(0, ij) = (0, (ij) i) = (0, j) = e_6$, vì $(ij) i = -i^2 j = j$. Mỗi quy tắc $e_r e_s = e_u$ đi kèm với các hoán vị vòng quanh $e_s e_u = e_r$ và $e_u e_r = e_s$ của quy tắc đó. Mỗi bộ ba $\{r, s, u\}$ của bảy quy tắc là một đường thẳng của mặt phẳng Fano trên các điểm $1, \dots, 7$, và @fig:ndpl-fano vẽ các đường thẳng với các mũi tên.

::: figure fig:ndpl-fano {fig=g25-ndpl-fano width=0.55}
Bảy đơn vị ảo của $\mathbb{O}$ trên mặt phẳng Fano. Một mũi tên từ $e_r$ đến $e_s$ trên đường thẳng $\{r, s, u\}$ có nghĩa là $e_r e_s = e_u$. Trên một đường thẳng với các mũi tên $e_r \to e_s \to e_u$, ta cũng có $e_u e_r = e_s$. Tích ngược chiều mũi tên có dấu $-1$.
:::

::: example ex:ndpl-octonions (Ba số octonion có tích phụ thuộc vào cách đặt ngoặc)
Lấy $e_1$, $e_2$ và $e_4$. Theo @eq:ndpl-octonion-rules,
$$ (e_1 e_2) e_4 = e_3 e_4 = e_7 , \qquad e_1 (e_2 e_4) = e_1 e_6 = -e_6 e_1 = -e_7 , $$
vì $e_6 e_1 = e_7$ là một hoán vị vòng quanh của $e_1 e_7 = e_6$. Vậy $\mathbb{O}$ không có tính kết hợp. Phần 4 của @thm:ndpl-doubling vẫn đúng. Chẳng hạn, $e_1 (e_1 e_2) = e_1 e_3 = -e_2$ và $e_1^2 e_2 = -e_2$.
:::

Bây giờ lấy $Q = M_2(F)$ và $\gamma = 1$. Phép nhân đôi là đại số của các số octonion tách trên $F$. Chuẩn của đại số này là $N(a, b) = \det a - \det b$, và $N(1, 1) = 0$. Vậy đại số này có ước của không. Mục 8.7 dùng đại số này.

::: check chk:ndpl-doubling
1. Tính $(1 + e_1)(e_2 + e_4)$ trong $\mathbb{O}$, và kiểm tra rằng chuẩn của tích này là $N(1 + e_1) N(e_2 + e_4) = 4$.
2. Nhân đôi $\mathbb{R}$, với ánh xạ đồng nhất làm phép liên hợp và $\gamma = -1$, cho $\mathbb{C}$. Phép nhân đôi của $\mathbb{C}$ theo $\gamma = -1$ cho gì?
3. Chứng minh của phần 3 của @thm:ndpl-doubling dùng tính kết hợp của $Q$ ở đâu?
:::
