---
title: "Chín số với một phép nhân lạ"
source: content/G25-incidence-geometry-and-buildings/06-non-desarguesian-planes/01-ndpl-opening.md
source_hash: "62055cb2"
translator: agent
reviewed_by: ""
---

Trường $\mathbb{F}_9$ là $\mathbb{F}_3[i]$ với $i^2 = -1 = 2$. Các phần tử của trường này là $x + y i$ với $x, y \in \mathbb{F}_3$. Theo @prop:ffld-generators, nhóm $\mathbb{F}_9^\times$ là nhóm cyclic cấp $8$, và $1 + i$ sinh ra nhóm này: $(1 + i)^2 = 2i$ và $(1 + i)^4 = (2i)^2 = 2$. Vậy các bình phương khác $0$ là các lũy thừa chẵn của $1 + i$, và có bốn bình phương như vậy:
$$ \text{bình phương: } 1, \ 2, \ i, \ 2i ; \qquad \text{không phải bình phương: } 1 + i, \ 1 + 2i, \ 2 + i, \ 2 + 2i . $$ {#eq:ndpl-squares}
Tích của hai bình phương là một bình phương, tích của một bình phương với một phần tử không phải là bình phương thì không phải là bình phương, và tích của hai phần tử không phải là bình phương là một bình phương, vì các số mũ chẵn và lẻ cộng với nhau theo cách này.

Ánh xạ $b \mapsto b^3$ là ánh xạ Frobenius của $\mathbb{F}_9$. Ánh xạ này là một tự đẳng cấu, là ánh xạ đồng nhất trên $\mathbb{F}_3$, và $i^3 = -i$. Vậy $(x + y i)^3 = x - y i$. Ta viết $\bar b = b^3$ và gọi phần tử này là liên hợp của $b$. Khi đó $b \bar b = x^2 + y^2$ nằm trong $\mathbb{F}_3$, và $\bar{\bar b} = b^9 = b$.

## Phép nhân mới

::: definition def:ndpl-nine (Gần trường cấp chín) {lean="none: Mathlib has GaloisField 3 2, but no product that depends on the square class"}
Trên tập $\mathbb{F}_9$, giữ nguyên phép cộng, và định nghĩa
$$ a \circ b = \begin{cases} a b & \text{nếu } a = 0 \text{ hoặc } a \text{ là một bình phương}, \\ a b^3 & \text{nếu } a \text{ không phải là bình phương}. \end{cases} $$ {#eq:ndpl-nine}
:::

Phần tử $0$ là một trường hợp riêng: ở đây $0$ không được gọi là một bình phương, và $0 \circ b = 0$. Quy tắc này chỉ xét thừa số bên trái. Với $a \in \{1, 2, i, 2i\}$, phép nhân mới là phép nhân cũ. Với bốn phần tử còn lại, phép nhân mới lấy liên hợp của thừa số bên phải trước.

::: example ex:ndpl-nine-table (Bảng của phép nhân mới)
Các hàng là các thừa số bên trái $a$, và các cột là các thừa số bên phải $b$. Các tích với $0$ bằng $0$. Bốn hàng đầu tiên trùng với bảng của $\mathbb{F}_9$.

| $a \circ b$ | $1$ | $2$ | $i$ | $2i$ | $1{+}i$ | $1{+}2i$ | $2{+}i$ | $2{+}2i$ |
|---|---|---|---|---|---|---|---|---|
| $1$ | $1$ | $2$ | $i$ | $2i$ | $1{+}i$ | $1{+}2i$ | $2{+}i$ | $2{+}2i$ |
| $2$ | $2$ | $1$ | $2i$ | $i$ | $2{+}2i$ | $2{+}i$ | $1{+}2i$ | $1{+}i$ |
| $i$ | $i$ | $2i$ | $2$ | $1$ | $2{+}i$ | $1{+}i$ | $2{+}2i$ | $1{+}2i$ |
| $2i$ | $2i$ | $i$ | $1$ | $2$ | $1{+}2i$ | $2{+}2i$ | $1{+}i$ | $2{+}i$ |
| $1{+}i$ | $1{+}i$ | $2{+}2i$ | $1{+}2i$ | $2{+}i$ | $2$ | $2i$ | $i$ | $1$ |
| $1{+}2i$ | $1{+}2i$ | $2{+}i$ | $2{+}2i$ | $1{+}i$ | $i$ | $2$ | $1$ | $2i$ |
| $2{+}i$ | $2{+}i$ | $1{+}2i$ | $1{+}i$ | $2{+}2i$ | $2i$ | $1$ | $2$ | $i$ |
| $2{+}2i$ | $2{+}2i$ | $1{+}i$ | $2{+}i$ | $1{+}2i$ | $1$ | $i$ | $2i$ | $2$ |

Chẳng hạn, $(1 + i) \circ i = (1 + i)(-i) = 1 + 2i$, nhưng $i \circ (1 + i) = i(1 + i) = 2 + i$. Vậy phép nhân này không giao hoán. Mỗi hàng và mỗi cột chứa mỗi phần tử khác $0$ đúng một lần. Chương trình `examples/G25/ternary` tính bảng này và kiểm tra mọi luật dưới đây với mọi bộ ba.
:::

Những luật nào còn đúng? Ta viết $\varphi_a$ cho ánh xạ đồng nhất của $\mathbb{F}_9$ nếu $a = 0$ hoặc $a$ là một bình phương, và cho ánh xạ Frobenius nếu $a$ không phải là bình phương. Khi đó $a \circ b = a \, \varphi_a(b)$ với mọi $a$ và $b$, và mỗi $\varphi_a$ là một tự đẳng cấu của trường.

1. *Phần tử đơn vị và số 0.* $1 \circ b = b$, $0 \circ b = 0$, và $b \circ 1 = b$, $b \circ 0 = 0$, vì $\varphi_b$ cố định $0$ và $1$.
2. *Luật phân phối trái.* $a \circ (b + c) = a \circ b + a \circ c$, vì $\varphi_a$ bảo toàn phép cộng.
3. *Tính kết hợp.* Trước hết, $a \circ b$ có cùng lớp bình phương với $a b$. Điều này hiển nhiên nếu $\varphi_a$ là ánh xạ đồng nhất. Nếu không, $a b^3 = (a b) \cdot b^2$, và $b^2$ là một bình phương, nên $a b^3$ là một bình phương khi và chỉ khi $a b$ là một bình phương. Vậy với $a, b \ne 0$, phần tử $a \circ b$ là một bình phương khi và chỉ khi $a$ và $b$ cùng là bình phương hoặc cùng không phải là bình phương. Trong mỗi trường hợp của bốn trường hợp, $\varphi_{a \circ b} = \varphi_a \varphi_b$: với hai phần tử không phải là bình phương, cả hai vế là ánh xạ đồng nhất, vì ánh xạ Frobenius có cấp $2$. Với $a, b \ne 0$, ta được
$$ (a \circ b) \circ c = a \varphi_a(b) \cdot \varphi_a \varphi_b(c) = a \, \varphi_a\bigl(b \varphi_b(c)\bigr) = a \circ (b \circ c) , $$ {#eq:ndpl-nine-assoc}
vì $\varphi_a$ bảo toàn phép nhân. Nếu $a = 0$ hoặc $b = 0$, cả hai vế bằng $0$.
4. *Phép chia.* Giả sử $a \ne 0$. Phương trình $a \circ x = c$ có nghiệm duy nhất $x = \varphi_a^{-1}(a^{-1} c)$. Phương trình $x \circ a = c$ cũng có đúng một nghiệm. Ánh xạ $x \mapsto x \circ a$ là đơn ánh: nếu $x \circ a = y \circ a \ne 0$, thì theo bước 3, $x a$ và $y a$ có cùng lớp bình phương, nên $x$ và $y$ có cùng lớp, do đó $\varphi_x = \varphi_y$ và $x = y$. Một đơn ánh từ một tập hữu hạn vào chính tập đó là toàn ánh.
5. *Luật phân phối phải không đúng.* Với $a = 1$, $b = 2 + i$ và $c = 2 + i$, ta được $(a + b) \circ c = i \circ (2 + i) = 2 + 2i$. Nhưng $a \circ c + b \circ c = (2 + i) + (2 + i)(2 + 2i) = (2 + i) + 2 = 1 + i$.

Vậy các phần tử khác $0$ tạo thành một nhóm với phép toán $\circ$, và phép cộng cùng phép nhân thỏa mọi luật của một vành chia, trừ một luật. Các phần tử của $\mathbb{F}_3$ hành xử tốt hơn: với $a \in \mathbb{F}_3$ và mỗi $x$, ta có $a \circ x = x \circ a = a x$, vì $a$ là một bình phương và $a^3 = a$. Mục 6.6 chứng minh tất cả các điều này cho mỗi $q$ lẻ thay cho $3$ (@prop:ndpl-near-field).

## Một mặt phẳng có 91 điểm

Phép cộng và phép nhân mới cho một mặt phẳng theo cùng cách như một trường.

- Các điểm là các cặp $(x, y) \in \mathbb{F}_9^2$, các điểm $(m)$ với $m \in \mathbb{F}_9$, và thêm một điểm $(\infty)$.
- Các đường thẳng là các tập $[m, b] = \{ (x, m \circ x + b) : x \in \mathbb{F}_9 \} \cup \{ (m) \}$, các tập $[c] = \{ (c, y) : y \in \mathbb{F}_9 \} \cup \{ (\infty) \}$, và đường thẳng ở vô cực $l_\infty = \{ (m) : m \in \mathbb{F}_9 \} \cup \{ (\infty) \}$.

Có $81 + 9 + 1 = 91$ điểm và $91$ đường thẳng, và mỗi đường thẳng có $10$ điểm. Đây là lý do vì sao hai điểm $(x, y)$ và $(x', y')$ với $x \ne x'$ cùng nằm trên đúng một đường thẳng. Đường thẳng $[m, b]$ chứa cả hai điểm khi và chỉ khi $m \circ x + b = y$ và $m \circ x' + b = y'$. Theo luật phân phối trái, $m \circ x = m \circ (x - x') + m \circ x'$, nên hai phương trình này nói rằng $m \circ (x - x') = y - y'$ và $b = y - m \circ x$. Theo bước 4, có đúng một $m$, và khi đó có đúng một $b$. Mục 6.3 kiểm tra mọi trường hợp khác cho mỗi phép nhân như vậy (@thm:ndpl-quasifield), và chương trình kiểm tra P1 đến P3 cho mặt phẳng này.

Ta viết $m \circ x + b$ cho $(m \circ x) + b$. Hệ số góc đứng bên trái $x$. Nếu ta đặt hệ số góc ở bên phải, thì lập luận trên sẽ cần $x \circ m - x' \circ m = (x - x') \circ m$. Đây là luật phân phối phải, và luật này không đúng.

## Hình không khép lại

Chương trình `examples/G25/ternary` tìm hai tam giác phối cảnh có các cạnh cắt nhau tại ba điểm không cùng nằm trên một đường thẳng. Chương trình tìm được một cặp tam giác với tâm tại gốc tọa độ.

::: example ex:ndpl-nine-figure (Một hình Desargues mở)
Đặt $C = (0, 0)$, và
$$ A_0 = (1, 0), \quad A_1 = (1, 1), \quad A_2 = (2, 1), $$
$$ B_0 = (2, 0), \quad B_1 = (2 + i, 2 + i), \quad B_2 = (2 + i, 1 + 2i) . $$
Các đường thẳng qua $C$ là $[0, 0]$, $[1, 0]$ và $[2, 0]$, với các phương trình $y = 0$, $y = x$ và $y = 2x$. Đường thẳng thứ nhất chứa $A_0$ và $B_0$, đường thẳng thứ hai chứa $A_1$ và $B_1$, và đường thẳng thứ ba chứa $A_2$ và $B_2$, vì $2 \cdot 2 = 1$ và $2(2 + i) = 1 + 2i$. Vậy hai tam giác phối cảnh từ $C$.

Bây giờ xét các cạnh. Các hệ số góc $2 + 2i$ và $1 + i$ không phải là bình phương, nên trên các đường thẳng này $m \circ x = m \bar x$.

- $A_0 A_1$ là $[1]$, đường thẳng $x = 1$. $B_0 B_1$ là $[2 + 2i, 2 + 2i]$: tại $x = 2$, ta được $(2 + 2i) \cdot 2 + 2 + 2i = 0$, và tại $x = 2 + i$, ta được $(2 + 2i)(2 + 2i) + 2 + 2i = 2 + i$. Hai đường thẳng này cắt nhau tại $X = (1, 1 + i)$.
- $A_1 A_2$ là $[0, 1]$, đường thẳng $y = 1$. $B_1 B_2$ là $[2 + i]$. Hai đường thẳng này cắt nhau tại $Y = (2 + i, 1)$.
- $A_0 A_2$ là $[1, 2]$, đường thẳng $y = x + 2$. $B_0 B_2$ là $[1 + i, 1 + i]$: tại $x = 2$, ta được $(1 + i) \cdot 2 + 1 + i = 0$, và tại $x = 2 + i$, ta được $(1 + i)(2 + 2i) + 1 + i = 1 + 2i$. Hai đường thẳng này cắt nhau tại $Z = (1 + i, i)$, vì $(1 + i) + 2 = i$ và $(1 + i)(1 + 2i) + 1 + i = i$.

Đường thẳng qua $X$ và $Z$ là $[i, 1]$, đường thẳng $y = i x + 1$, vì $i$ là một bình phương: $i \cdot 1 + 1 = 1 + i$ và $i (1 + i) + 1 = i$. Tại $x = 2 + i$, đường thẳng này có điểm $(2 + i, 2i)$, không phải là $Y = (2 + i, 1)$. Vậy $X$, $Y$ và $Z$ không cùng nằm trên một đường thẳng.
:::

@fig:ndpl-nine cho thấy hình này dưới dạng một sơ đồ. Theo @thm:dsrg-desargues, hình này khép lại trong mỗi mặt phẳng trên một vành chia. Vậy mặt phẳng của ta không đẳng cấu với $\mathbf{P}^2(\mathbb{F}_9)$, và theo @thm:dsrg-coordinates, mặt phẳng này không phải là mặt phẳng trên bất kỳ vành chia nào. Phép nhân mới đã mất đúng một luật của một vành chia, và điều này đã đủ.

Phần còn lại của chương giải thích ví dụ này. Mục 6.2 gán tọa độ cho mỗi mặt phẳng. Mục 6.3 chỉ ra rằng luật phân phối trái cho mọi phép tịnh tiến, và luật phân phối phải là điều mà hình Desargues cần.

::: check chk:ndpl-opening
1. Tính $(1 + 2i) \circ (2 + i)$ và $(2 + i) \circ (1 + 2i)$ bằng @eq:ndpl-nine, và so sánh với bảng.
2. Chứng minh rằng $2 \circ x = x \circ 2$ với mỗi $x$, và tìm một phần tử $a$ với $a \circ i \ne i \circ a$.
3. Tìm đường thẳng qua $(0, 0)$ và $(1 + i, 1)$.
:::
