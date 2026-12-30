---
title: "Tập mẫu số trái"
source: content/A18-noncommutative-rings/02-rings-of-fractions/02-oreq-localization.md
source_hash: "aaa5b60f"
translator: agent
reviewed_by: ""
---

Một miền giao hoán có một vành các thương ứng với mỗi tập nhân (@sec:idom-localization). Trong một vành không giao hoán, các mẫu số phải thỏa hai điều kiện. Mục này phát biểu hai điều kiện đó, dựng vành các thương trái từ các cặp, và chỉ ra rằng hai điều kiện đó cũng là điều kiện cần.

Trong mục này, $R$ là một vành và $S \subseteq R$ là một tập nhân: $1 \in S$, và $s t \in S$ với mọi $s, t \in S$. Đây là @def:idom-multiplicative-set khi bỏ tính giao hoán. Ta cho phép $S$ chứa các ước của không, và thậm chí cho phép $0 \in S$.

## Hai điều kiện

::: definition def:oreq-denominator-set (Tập mẫu số trái) {lean="none: the tie to OreLocalization.OreSet is planned in math3-lean and not written yet"}
Cho $S$ là một tập nhân của một vành $R$.

1. $S$ thỏa **điều kiện Ore** trái nếu với mọi $r \in R$ và $s \in S$, có $r' \in R$ và $s' \in S$ sao cho $s' r = r' s$.
2. $S$ thuận nghịch trái (left reversible) nếu với mọi $r \in R$ và $s \in S$ sao cho $r s = 0$, có $s' \in S$ sao cho $s' r = 0$.
3. $S$ là một **tập mẫu số trái** nếu $S$ thỏa điều kiện Ore trái và thuận nghịch trái.
:::

Nếu các phần tử của $S$ có nghịch đảo trong một vành lớn hơn, thì $s' r = r' s$ có nghĩa là
$$ r s^{-1} = s'^{-1} r' . $$ {#eq:oreq-move}
Một thương phải trở thành một thương trái. @fig:oreq-square vẽ hình vuông này. Ta cần nó để viết tích của $s^{-1} r$ và $t^{-1} u$ thành một thương trái.

::: figure fig:oreq-square {fig=a18-oreq-square width=0.9}
Hình vuông của điều kiện Ore. Đọc một đường đi từ góc bên trái tới góc bên phải: mỗi cạnh mới nhân vào bên trái. Đường phía trên cho $s' r$, đường phía dưới cho $r' s$, và điều kiện Ore làm cho hai tích đó bằng nhau. Các cạnh đậm mang các phần tử của $S$.
:::

Tính thuận nghịch đến từ hạt nhân. Nếu $r s = 0$ và $s$ trở thành phần tử khả nghịch, thì $r$ trở thành $0$, và điều kiện 3 dưới đây nói rằng các phần tử trở thành $0$ là các phần tử có $s' r = 0$ với một $s' \in S$ nào đó. Khi $S$ không chứa ước của không, tính thuận nghịch đúng với $s' = 1$.

Các điều kiện bên phải là ảnh gương của các điều kiện bên trái. $S$ là Ore phải nếu với $r \in R$ và $s \in S$, có $r'$ và $s'$ sao cho $r s' = s r'$, và $S$ thuận nghịch phải nếu $s r = 0$ kéo theo $r s' = 0$. Trong vành đối $R^{\mathrm{op}}$, các tích được lấy theo thứ tự ngược lại (@def:lmod-opposite-ring). Vậy $S$ là một tập mẫu số phải trong $R$ khi và chỉ khi $S$ là một tập mẫu số trái trong $R^{\mathrm{op}}$. Khi $R$ giao hoán, mọi tập nhân đều là tập mẫu số trái và phải: lấy $s' = s$ và $r' = r$.

::: definition def:oreq-left-fractions (Vành các thương trái) {lean="none: the tie to OreLocalization is planned in math3-lean and not written yet"}
Cho $S$ là một tập nhân của một vành $R$. Một **vành các thương trái** của $R$ đối với $S$ là một vành $Q$ cùng với một đồng cấu vành $\varphi : R \to Q$ sao cho:

1. $\varphi(s)$ là một phần tử khả nghịch của $Q$ với mọi $s \in S$;
2. mọi phần tử của $Q$ đều có dạng $\varphi(s)^{-1} \varphi(r)$ với $s \in S$ và $r \in R$ nào đó;
3. hạt nhân của $\varphi$ là $\{ r \in R : s r = 0 \text{ với ít nhất một } s \in S \}$.
:::

Điều kiện 3 đòi hỏi hạt nhân nhỏ nhất mà điều kiện 1 cho phép, vì $s r = 0$ cùng với phần tử khả nghịch $\varphi(s)$ cho $\varphi(r) = 0$. Với một miền giao hoán $R$ và $0 \notin S$, vành của @def:idom-ring-of-fractions cùng với ánh xạ nhúng của nó là một vành các thương trái. Khi @thm:oreq-localization đã chỉ ra rằng $Q$ là duy nhất, ta viết $S^{-1} R$ cho vành đó.

## Định lý

::: theorem thm:oreq-localization (Vành các thương trái) {lean="none: the tie to OreLocalization is planned in math3-lean and not written yet"}
Cho $S$ là một tập nhân của một vành $R$.

1. $R$ có một vành các thương trái đối với $S$ khi và chỉ khi $S$ là một tập mẫu số trái.
2. Cho $\varphi' : R \to Q'$ là một vành các thương trái đối với $S$, và cho $\psi : R \to T$ là một đồng cấu vành sao cho $\psi(s)$ là một phần tử khả nghịch của $T$ với mọi $s \in S$. Khi đó có đúng một đồng cấu vành $\Psi' : Q' \to T$ sao cho $\Psi' \circ \varphi' = \psi$.
3. Hai vành các thương trái $\varphi_1 : R \to Q_1$ và $\varphi_2 : R \to Q_2$ đối với $S$ đẳng cấu với nhau qua đúng một đẳng cấu $\Theta$ sao cho $\Theta \circ \varphi_1 = \varphi_2$.
:::

::: proof
Kế hoạch: với một tập mẫu số trái, ta dựng $Q$ từ các cặp $(s, r)$, mỗi cặp đại diện cho $s^{-1} r$. Hai cặp bằng nhau khi một bội trái của cặp này trùng với một bội trái của cặp kia, với mẫu số thuộc $S$. Phép cộng dùng một mẫu số chung, và tích của $s^{-1} r$ với $t^{-1} u$ dùng một hình vuông $t' r = r' t$. Điều kiện Ore cho ta các lựa chọn, và tính thuận nghịch chỉ ra rằng các kết quả không phụ thuộc vào các lựa chọn đó. Sau đó ta chứng minh tính chất phổ dụng, và cuối cùng là chiều ngược lại.

Trong các Bước 1 đến 10, $S$ là một tập mẫu số trái. Ta dùng điều kiện Ore nhiều lần dưới dạng sau.

*Bước 1: bội chung trong $S$.* Với $s_1, s_2 \in S$, có $x \in S$ và $y \in R$ sao cho $x s_1 = y s_2 \in S$. Thật vậy, điều kiện Ore với $r = s_1$ và $s = s_2$ cho $x \in S$ và $y \in R$ sao cho $x s_1 = y s_2$, và $x s_1 \in S$ vì nó là tích của các phần tử của $S$.

*Bước 2: quan hệ.* Trên $S \times R$, ta đặt $(s_1, r_1) \sim (s_2, r_2)$ nếu có $a, b \in R$ sao cho
$$ a s_1 = b s_2 \in S \quad \text{và} \quad a r_1 = b r_2 . $$ {#eq:oreq-relation}
Ta gọi $a$ và $b$ là các phần tử chứng. Trong một vành chứa các nghịch đảo, @eq:oreq-relation cho $s_1^{-1} r_1 = (a s_1)^{-1} a r_1 = (b s_2)^{-1} b r_2 = s_2^{-1} r_2$, nên quan hệ này đúng là điều ta muốn. @fig:oreq-pairs vẽ quan hệ này.

Quan hệ này có tính phản xạ với $a = b = 1$, và có tính đối xứng, vì ta có thể đổi chỗ $a$ và $b$. Về tính bắc cầu, cho $a_1, b_1$ là các phần tử chứng cho $(s_1, r_1) \sim (s_2, r_2)$ và $a_2, b_2$ là các phần tử chứng cho $(s_2, r_2) \sim (s_3, r_3)$. Theo Bước 1 áp dụng cho $a_1 s_1$ và $a_2 s_2$ thuộc $S$, có $c \in S$ và $d \in R$ sao cho $c a_1 s_1 = d a_2 s_2 \in S$. Vì $a_1 s_1 = b_1 s_2$, ta được
$$ (c b_1 - d a_2) s_2 = c a_1 s_1 - d a_2 s_2 = 0 . $$
Ở đây ta dùng tính thuận nghịch, lần đầu tiên: vì $s_2 \in S$, có $e \in S$ sao cho $e c b_1 = e d a_2$. Đặt $a = e c a_1$ và $b = e d b_2$. Khi đó $a s_1 = e (c a_1 s_1) \in S$, và
$$ b s_3 = e d a_2 s_2 = e c a_1 s_1 = a s_1 , \qquad a r_1 = e c b_1 r_2 = e d a_2 r_2 = e d b_2 r_3 = b r_3 . $$
Vậy $a$ và $b$ là các phần tử chứng cho $(s_1, r_1) \sim (s_3, r_3)$. Gọi $Q$ là tập các lớp tương đương, và viết $[s, r]$ cho lớp của $(s, r)$.

::: figure fig:oreq-pairs {fig=a18-oreq-pairs width=0.9}
Các thương bằng nhau. Các phần tử chứng $a_1, b_1$ đưa hai cặp về một cặp, và $a_2, b_2$ làm như vậy với hai cặp tiếp theo. Bước 1 nối hai cặp ở giữa bằng $c$ và $d$, và tính thuận nghịch cho thừa số $e$ làm cho cặp trên cùng là cặp chung của cả ba.
:::

*Bước 3: mở rộng.* Nếu $c \in R$ và $c s \in S$, thì $(s, r) \sim (c s, c r)$, với các phần tử chứng $c$ và $1$. Ta gọi $(c s, c r)$ là một mở rộng của $(s, r)$. Nếu $a, b$ là các phần tử chứng cho $(s_1, r_1) \sim (s_2, r_2)$, thì $(a s_1, a r_1) = (b s_2, b r_2)$ là một mở rộng của cả hai cặp. Do đó một ánh xạ $F$ trên $S \times R$ thỏa $F(s, r) = F(c s, c r)$ với mọi mở rộng thì là hằng trên mỗi lớp: $F(s_1, r_1) = F(a s_1, a r_1) = F(b s_2, b r_2) = F(s_2, r_2)$.

*Bước 4: mẫu số chung.* Với các lớp $[s_1, r_1], \dots, [s_n, r_n]$, có $w \in S$ và $p_1, \dots, p_n \in R$ sao cho $[s_i, r_i] = [w, p_i]$ với mọi $i$. Với $n = 1$, lấy $w = s_1$. Với $n \geq 2$, theo quy nạp, viết $n - 1$ lớp đầu dưới dạng $[w', p_i]$. Bước 1 cho $x \in S$ và $y \in R$ sao cho $w = x w' = y s_n \in S$. Các mở rộng cho $[w', p_i] = [w, x p_i]$ và $[s_n, r_n] = [w, y r_n]$.

*Bước 5: tử số bằng nhau.* Ta khẳng định rằng $[w, p] = [w, q]$ khi và chỉ khi $e p = e q$ với một $e \in S$ nào đó. Nếu $e p = e q$, thì $(w, p) \sim (e w, e p) = (e w, e q) \sim (w, q)$ theo các mở rộng. Ngược lại, cho $a, b$ là các phần tử chứng: $a w = b w \in S$ và $a p = b q$. Khi đó $(a - b) w = 0$, nên tính thuận nghịch cho $e_1 \in S$ sao cho $e_1 a = e_1 b$. Đặt $g = e_1 a$. Khi đó $g w = e_1 (a w) \in S$ và $g p = e_1 b q = e_1 a q = g q$. Nhưng bản thân $g$ không nhất thiết thuộc $S$. Điều kiện Ore áp dụng cho $w$ và $g w$ cho ta $x \in S$ và $y \in R$ sao cho $x w = y g w$. Khi đó $(x - y g) w = 0$, và tính thuận nghịch cho $e_2 \in S$ sao cho $e_2 x = e_2 y g$. Bây giờ $e = e_2 x$ thuộc $S$, và $e p = e_2 y g p = e_2 y g q = e q$.

*Bước 6: tổng.* Với hai lớp, ta chọn một mẫu số chung, $X = [w, p]$ và $Y = [w, q]$ (Bước 4), và đặt $X + Y = [w, p + q]$. Ta chỉ ra rằng một lựa chọn khác, $X = [w_2, p_2]$ và $Y = [w_2, q_2]$, cho cùng một lớp. Cho $c, d$ là các phần tử chứng cho $(w, p) \sim (w_2, p_2)$ và $c', d'$ là các phần tử chứng cho $(w, q) \sim (w_2, q_2)$. Ta cần một cặp phần tử chứng chung cho cả hai. Bước 1 áp dụng cho $c w$ và $c' w$ cho ta $x \in S$ và $y \in R$ sao cho $x c w = y c' w \in S$. Khi đó $(x c - y c') w = 0$, và tính thuận nghịch cho $e \in S$ sao cho $e x c = e y c'$. Vì $d w_2 = c w$ và $d' w_2 = c' w$, ta có
$$ (e x d - e y d') w_2 = e x c w - e y c' w = 0 , $$
và tính thuận nghịch cho $f \in S$ sao cho $f e x d = f e y d'$. Đặt $\alpha = f e x c = f e y c'$ và $\beta = f e x d = f e y d'$. Khi đó $\alpha w = f e (x c w) \in S$ và $\beta w_2 = f e x c w = \alpha w$. Ngoài ra $\alpha p = f e x d p_2 = \beta p_2$ và $\alpha q = f e y d' q_2 = \beta q_2$. Vậy $\alpha$ và $\beta$ là các phần tử chứng cho $(w, p + q) \sim (w_2, p_2 + q_2)$, và tổng được xác định tốt.

Với ba lớp, ta lấy một mẫu số chung, nên các tổng là tổng của các tử số trong $R$. Do đó phép cộng có tính kết hợp và giao hoán. Lớp $[1, 0]$ là phần tử không, vì $[1, 0] = [w, 0]$ theo một mở rộng. Phần tử đối của $[w, p]$ là $[w, -p]$.

*Bước 7: tích.* Với $[s, r]$ và $[t, u]$, điều kiện Ore cho $t' \in S$ và $r' \in R$ sao cho $t' r = r' t$. Ta gọi $(t', r')$ là một cặp Ore ứng với $(r, t)$, và đặt
$$ [s, r] \cdot [t, u] = [t' s, r' u] . $$ {#eq:oreq-product}
Đây là công thức $s^{-1} r t^{-1} u = s^{-1} t'^{-1} r' u = (t' s)^{-1} r' u$ rút ra từ @eq:oreq-move, và $t' s \in S$. Ta kiểm tra ba điều.

(a) Cặp Ore không ảnh hưởng đến kết quả. Cho $(t'', r'')$ là một cặp Ore thứ hai ứng với $(r, t)$. Bước 1 cho $x \in S$ và $y \in R$ sao cho $x t' = y t'' \in S$. Khi đó $(x r' - y r'') t = x t' r - y t'' r = 0$, và tính thuận nghịch cho $e \in S$ sao cho $e x r' = e y r''$. Các phần tử $e x$ và $e y$ là các phần tử chứng cho $(t' s, r' u) \sim (t'' s, r'' u)$: ta có $e x t' s \in S$, $e y t'' s = e x t' s$ và $e x r' u = e y r'' u$.

(b) Có thể mở rộng thừa số thứ nhất. Cho $c s \in S$, và so sánh $(s, r)$ với $(c s, c r)$. Lấy các cặp Ore $t' r = r' t$ và $t'' c r = r'' t$, khi đó hai tích là $[t' s, r' u]$ và $[t'' c s, r'' u]$. Bước 1 áp dụng cho $t' s$ và $t'' c s$ cho ta $x \in S$ và $y \in R$ sao cho $x t' s = y t'' c s \in S$. Khi đó $(x t' - y t'' c) s = 0$, và tính thuận nghịch cho $e \in S$ sao cho $e x t' = e y t'' c$. Chú ý thứ tự: $c$ đứng bên phải $t''$. Bây giờ
$$ (e x r' - e y r'') t = e x t' r - e y t'' c r = 0 , $$
và tính thuận nghịch cho $f \in S$ sao cho $f e x r' = f e y r''$. Các phần tử chứng $f e x$ và $f e y$ cho $f e x t' s = f e y t'' c s \in S$ và $f e x r' u = f e y r'' u$.

(c) Có thể mở rộng thừa số thứ hai. Cho $c t \in S$, và lấy một cặp Ore $(t'', r'')$ ứng với $(r, c t)$: $t'' r = r'' c t$. Tích với $(c t, c u)$ là $[t'' s, r'' c u]$. Nhưng $(t'', r'' c)$ cũng là một cặp Ore ứng với $(r, t)$, và với cặp này, tích với $(t, u)$ là $[t'' s, (r'' c) u]$, cùng một lớp.

Theo (a), tích của hai cặp là một lớp xác định tốt. Theo (b), (c) và Bước 3, áp dụng cho từng thừa số một, tích này chỉ phụ thuộc vào các lớp.

*Bước 8: các tiên đề vành.* Lớp $[1, 1]$ là phần tử đơn vị. Với $[1, 1] \cdot [t, u]$, dùng cặp Ore $(t, 1)$ ứng với $(1, t)$; với $[s, r] \cdot [1, 1]$, dùng cặp $(1, r)$ ứng với $(r, 1)$.

Về tính kết hợp, cho $X = [s, r]$, $Y = [t, u]$ và $Z = [v, z]$. Cố định một cặp Ore $v' u = u' v$, khi đó $Y Z = [v' t, u' z]$. Cố định một cặp Ore $x r = y v' t$ ứng với $(r, v' t)$, khi đó $X (Y Z) = [x s, y u' z]$. Với $X Y$, ta có thể dùng một cặp Ore bất kỳ, theo Bước 7 (a). Ta dùng $(x, y v')$, vì $x r = (y v') t$. Khi đó $X Y = [x s, y v' u]$. Với $(X Y) Z$, ta cần một cặp Ore ứng với $(y v' u, v)$, và $(1, y u')$ là một cặp như vậy, vì $y v' u = y u' v$. Do đó $(X Y) Z = [x s, y u' z] = X (Y Z)$.

Về tính phân phối bên trái, viết $Y = [t, u]$ và $Z = [t, u_2]$ với cùng một mẫu số. Một cặp Ore $t' r = r' t$ dùng được cho cả ba tích, nên $X (Y + Z) = [t' s, r' u + r' u_2] = X Y + X Z$.

Tính phân phối bên phải cần cẩn thận hơn, vì phép cộng làm thay đổi tử số mà cặp Ore chuyển qua. Viết $X = [s, r]$ và $Y = [s, r_2]$, và cho $Z = [t, u]$. Lấy các cặp Ore $t_1 r = a_1 t$ và $t_2 r_2 = a_2 t$. Bước 1 cho $x \in S$ và $y \in R$ sao cho $t' = x t_1 = y t_2 \in S$. Khi đó
$$ t' (r + r_2) = x t_1 r + y t_2 r_2 = (x a_1 + y a_2) t . $$
Vậy $(t', x a_1 + y a_2)$ là một cặp Ore ứng với $(r + r_2, t)$, và $(X + Y) Z = [t' s, x a_1 u + y a_2 u]$. Ngoài ra $(t', x a_1)$ là một cặp Ore ứng với $(r, t)$, vì $t' r = x a_1 t$, và $(t', y a_2)$ là một cặp Ore ứng với $(r_2, t)$. Vậy $X Z = [t' s, x a_1 u]$ và $Y Z = [t' s, y a_2 u]$ có mẫu số chung $t' s$, và tổng của chúng là $(X + Y) Z$. Như vậy $Q$ là một vành.

*Bước 9: ánh xạ từ $R$.* Đặt $\varphi(r) = [1, r]$. Khi đó $\varphi(r) + \varphi(r_2) = [1, r + r_2]$, và cặp Ore $(1, r)$ ứng với $(r, 1)$ cho $\varphi(r) \varphi(u) = [1, r u]$. Vậy $\varphi$ là một đồng cấu vành. Với $s \in S$, cặp Ore $(1, 1)$ ứng với $(1, 1)$ cho $[s, 1] [1, s] = [s, s] = [1, 1]$, theo một mở rộng. Cặp Ore $(1, 1)$ ứng với $(s, s)$ cho $[1, s] [s, 1] = [1, 1]$. Vậy $\varphi(s)$ khả nghịch với nghịch đảo $[s, 1]$, và
$$ \varphi(s)^{-1} \varphi(r) = [s, 1] \cdot [1, r] = [s, r] . $$ {#eq:oreq-class}
Cuối cùng, $\varphi(r) = 0$ có nghĩa là $[1, r] = [1, 0]$, và theo Bước 5, điều này xảy ra khi và chỉ khi $e r = 0$ với một $e \in S$ nào đó. Vậy $\varphi : R \to Q$ là một vành các thương trái. Điều này chứng minh chiều “khi” của phần 1.

*Bước 10: tính chất phổ dụng của $Q$.* Cho $\psi : R \to T$ như trong phần 2. Đặt $F(s, r) = \psi(s)^{-1} \psi(r)$. Với một mở rộng có $c s \in S$, phần tử $\psi(c) = \psi(c s) \psi(s)^{-1}$ khả nghịch, và $F(c s, c r) = \psi(s)^{-1} \psi(c)^{-1} \psi(c) \psi(r) = F(s, r)$. Theo Bước 3, $\Psi([s, r]) = \psi(s)^{-1} \psi(r)$ được xác định tốt. Nó bảo toàn tổng, nhờ các mẫu số chung. Với tích, một cặp Ore $t' r = r' t$ cho $\psi(t') \psi(r) = \psi(r') \psi(t)$, nên $\psi(r) \psi(t)^{-1} = \psi(t')^{-1} \psi(r')$, và
$$ \Psi([s, r]) \Psi([t, u]) = \psi(s)^{-1} \psi(t')^{-1} \psi(r') \psi(u) = \psi(t' s)^{-1} \psi(r' u) = \Psi([s, r][t, u]) . $$
Ngoài ra $\Psi([1, 1]) = 1$ và $\Psi(\varphi(r)) = \psi(r)$. Mọi đồng cấu vành $\Psi_0$ thỏa $\Psi_0 \circ \varphi = \psi$ đều biến $\varphi(s)^{-1} \varphi(r)$ thành $\psi(s)^{-1} \psi(r)$. Theo @eq:oreq-class, $\Psi_0 = \Psi$.

*Bước 11: mọi vành các thương trái.* Cho $\varphi' : R \to Q'$ là một vành các thương trái bất kỳ đối với $S$, và cho $\Psi : Q \to Q'$ là đồng cấu của Bước 10 với $\psi = \varphi'$. Nó là toàn ánh theo điều kiện 2 cho $Q'$. Nếu $\Psi([s, r]) = 0$, thì $\varphi'(r) = 0$, nên theo điều kiện 3 cho $Q'$, $e r = 0$ với một $e \in S$ nào đó, và $[s, r] = \varphi(s)^{-1} \varphi(r) = 0$. Vậy $\Psi$ là một đẳng cấu. Bây giờ phần 2 cho $Q'$ suy ra từ Bước 10 qua $\Psi$, và tính duy nhất đúng vì điều kiện 2 nói rằng $\varphi'(s)^{-1} \varphi'(r)$ chạy khắp $Q'$. Với phần 3, lấy $\Theta = \Psi_2 \circ \Psi_1^{-1}$ với các đẳng cấu $\Psi_i : Q \to Q_i$ của bước này. Nó là duy nhất vì cùng lý do đó.

*Bước 12: chiều ngược lại.* Cho $\varphi : R \to Q$ là một vành các thương trái đối với $S$, và cho $r \in R$, $s \in S$. Theo điều kiện 2, $\varphi(r) \varphi(s)^{-1} = \varphi(s')^{-1} \varphi(r')$ với $s' \in S$ và $r' \in R$ nào đó. Khi đó $\varphi(s' r - r' s) = 0$, và điều kiện 3 cho $s'' \in S$ sao cho $s'' (s' r - r' s) = 0$. Vậy $(s'' s') r = (s'' r') s$ với $s'' s' \in S$, đó chính là điều kiện Ore. Nếu $r s = 0$, thì $\varphi(r) \varphi(s) = 0$, nên $\varphi(r) = 0$, vì $\varphi(s)$ khả nghịch. Điều kiện 3 cho $s' \in S$ sao cho $s' r = 0$, đó chính là tính thuận nghịch. Điều này chứng minh chiều “chỉ khi” của phần 1. Trong các phần 2 và 3, theo bước này vành $Q$ của các Bước 2 đến 9 tồn tại, nên có thể áp dụng các Bước 10 và 11.
:::

Ta đã dùng tính thuận nghịch ở đâu? Ta dùng nó khi chứng minh tính bắc cầu (Bước 2), khi xét các tử số bằng nhau (Bước 5), khi xét tổng (Bước 6) và khi xét tích (Bước 7). @ex:oreq-not-reversible chỉ ra rằng không thể bỏ điều kiện này.

::: proposition prop:oreq-common-denominator (Mẫu số chung) {lean="none: the tie to OreLocalization is planned in math3-lean and not written yet"}
Cho $\varphi : R \to Q$ là một vành các thương trái đối với $S$.

1. Với hữu hạn phần tử $q_1, \dots, q_n \in Q$, có $w \in S$ và $p_1, \dots, p_n \in R$ sao cho $q_i = \varphi(w)^{-1} \varphi(p_i)$ với mọi $i$.
2. $\varphi(w)^{-1} \varphi(p) = \varphi(w)^{-1} \varphi(q)$ khi và chỉ khi $e p = e q$ với một $e \in S$ nào đó.
3. $\varphi$ là đơn ánh khi và chỉ khi $s r = 0$ với $s \in S$ kéo theo $r = 0$.
:::

::: proof
Theo @thm:oreq-localization, $S$ là một tập mẫu số trái. Với phần 1 khi $n = 2$, viết $q_i = \varphi(s_i)^{-1} \varphi(r_i)$. Bước 1 của chứng minh định lý cho $x \in S$ và $y \in R$ sao cho $w = x s_1 = y s_2 \in S$. Khi đó $\varphi(w) = \varphi(x) \varphi(s_1)$, nên $\varphi(s_1)^{-1} = \varphi(w)^{-1} \varphi(x)$ và $q_1 = \varphi(w)^{-1} \varphi(x r_1)$. Tương tự, $q_2 = \varphi(w)^{-1} \varphi(y r_2)$. Quy nạp theo $n$ cho trường hợp tổng quát. Với phần 2, giản ước phần tử khả nghịch $\varphi(w)^{-1}$: đẳng thức trở thành $\varphi(p - q) = 0$, và điều kiện 3 biến điều này thành $e (p - q) = 0$ với một $e \in S$ nào đó. Phần 3 chính là điều kiện 3.
:::

## Hai ví dụ

::: example ex:oreq-quaternions (Quaternion nguyên)
Cho $H$ là vành các quaternion $a + b i + c j + d k$ với $a, b, c, d \in \mathbb{Z}$, trong đó $i^2 = j^2 = -1$ và $i j = -j i = k$, và cho $S = \mathbb{Z} \setminus \{0\}$. Các phần tử của $S$ thuộc tâm, nên $s r = r s$ là một hình vuông Ore, và chúng không phải là ước của không. Vậy $S$ là một tập mẫu số trái. Các quaternion hữu tỉ $H_{\mathbb{Q}} = (-1, -1)_{\mathbb{Q}}$ (@def:csa-quaternion-algebra) thỏa ba điều kiện của @def:oreq-left-fractions. Mỗi $n \in S$ có nghịch đảo $1/n$, mỗi quaternion hữu tỉ có dạng $n^{-1} q$ với $q \in H$ và $n$ là một mẫu số chung của các tọa độ của nó, và hạt nhân là $0$. Vậy $S^{-1} H = H_{\mathbb{Q}}$.

Vành này là một vành chia. Với $\bar{q} = a - b i - c j - d k$, ta có $\bar{q} q = q \bar{q} = a^2 + b^2 + c^2 + d^2 = N(q)$, nên $q^{-1} = N(q)^{-1} \bar{q}$. Chẳng hạn, $(1 + i)^{-1} = 2^{-1} (1 - i)$.
:::

::: example ex:oreq-not-reversible (Điều kiện Ore khi không có tính thuận nghịch)
Cho $k$ là một trường và cho $M$ là không gian vectơ trên $k$ với cơ sở $e_1, e_2, e_3, \dots$. Các quy tắc $e_j x = e_{j-1}$ với $j \geq 2$ và $e_1 x = 0$ biến $M$ thành một $k[x]$-môđun phải (@def:lmod-right-module). Ánh xạ $m \mapsto m x$ là toàn ánh. Cho $R$ là tập các ma trận với $\alpha \in k$, $m \in M$ và $f \in k[x]$, với phép nhân
$$ \begin{pmatrix} \alpha & m \\ 0 & f \end{pmatrix} \begin{pmatrix} \beta & n \\ 0 & g \end{pmatrix} = \begin{pmatrix} \alpha \beta & \alpha n + m g \\ 0 & f g \end{pmatrix} . $$
Các đẳng thức $(m g) h = m (g h)$ và $(\alpha m) g = \alpha (m g)$ làm cho phép nhân này có tính kết hợp, như với ma trận, nên $R$ là một vành. Cho $S$ là tập các ma trận $s_n$ có đường chéo $1, x^n$, với $n \geq 0$. Khi đó $s_n s_p = s_{n + p}$, nên $S$ là một tập nhân.

$S$ thỏa điều kiện Ore. Cho $r$ có các phần tử $\alpha, m, f$, và cho $s_n \in S$. Chọn $m'$ sao cho $m' x^n = m$, và cho $r'$ có các phần tử $\alpha, m', f$. Khi đó $s_n r$ và $r' s_n$ đều có các phần tử $\alpha, m, x^n f$.

$S$ không thuận nghịch trái. Cho $r$ có các phần tử $0, e_1, 0$. Khi đó $r s_1$ có các phần tử $0, e_1 x, 0$, nên $r s_1 = 0$. Nhưng hàng đầu của $s_n$ là $(1, 0)$, nên $s_n r = r \neq 0$ với mọi $n$. Theo @thm:oreq-localization, $R$ không có vành các thương trái đối với $S$.
:::

::: pitfall pit:oreq-order
Tích $s^{-1} r \cdot t^{-1} u$ không phải là $(t s)^{-1} r u$. Mẫu số $t$ phải chuyển sang trái qua $r$, và việc này làm thay đổi cả $t$ lẫn $r$, như trong @eq:oreq-product. Trong đại số Weyl, $\partial x^{-1} = x^{-1} \partial - x^{-2}$, chứ không phải $x^{-1} \partial$ (@sec:oreq-weyl-division-ring).
:::

::: check chk:oreq-localization

1. Cho $S$ là nhóm các phần tử khả nghịch của $R$. Chỉ ra rằng $S$ là một tập mẫu số trái và $\varphi : R \to S^{-1} R$ là một đẳng cấu.
2. Cho $t \in S$ thuộc tâm. Hãy cho một cặp Ore ứng với $(r, t)$, và viết $[s, r] \cdot [t, u]$.
3. Trong @ex:oreq-not-reversible, tìm $m' \in M$ sao cho $m' x^2 = e_1 + e_3$.
:::
