---
title: Trường
source: content/A2-advanced-linear-algebra/01-vector-spaces/01-fld-fields.md
source_hash: "155bfcae"
translator: agent
reviewed_by: ""
---

A1 đã định nghĩa trường ở Mục 4.7 (@def:field). Đó là một tập $F$ có phép cộng và phép nhân tuân theo các quy tắc thông thường, và trong đó mỗi phần tử khác không có một nghịch đảo. Các trường của A1 là $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$ và $\mathbb{F}_2$. Mục này xây dựng một trường hữu hạn cho mỗi số nguyên tố, và một số trường nằm giữa $\mathbb{Q}$ và $\mathbb{C}$. Sau đó mục xét một con số phân biệt hai loại trường, đó là đặc số.

## Các số nguyên modulo n

Cố định một số tự nhiên $n \ge 2$. Hai số nguyên đồng dư modulo $n$ khi hiệu của chúng là một bội của $n$ (@def:congruence). Mỗi số nguyên đồng dư với đúng một trong các số dư $0, 1, \dots, n - 1$. Gọi $\mathbb{Z}/n\mathbb{Z}$ là tập các số dư này. Để cộng hay nhân hai số dư, ta cộng hay nhân chúng như các số nguyên rồi giữ lại số dư của kết quả. Với $n = 5$, ta có $3 + 4 = 2$ và $3 \cdot 4 = 2$, vì $7$ và $12$ đều có số dư 2.

Các quy tắc của trường không liên quan đến nghịch đảo đều đúng trong $\mathbb{Z}/n\mathbb{Z}$. Chúng đúng trong $\mathbb{Z}$, và số dư của một tổng hay một tích chỉ phụ thuộc vào số dư của các số hạng (F1, Chương 9). Số dư 0 là phần tử không, 1 là phần tử đơn vị, và phần tử đối của $a \neq 0$ là $n - a$. Chỉ có nghịch đảo là có thể không tồn tại, và định lý sau nói chính xác khi nào điều đó xảy ra.

::: theorem thm:fld-fp-field (Các số nguyên modulo n)
Tập $\mathbb{Z}/n\mathbb{Z}$ là một trường khi và chỉ khi $n$ là số nguyên tố.
:::

::: proof
Trước hết giả sử $n$ không phải là số nguyên tố, tức là $n = ab$ với $1 < a, b < n$. Khi đó $a$ và $b$ là các phần tử khác không của $\mathbb{Z}/n\mathbb{Z}$, và $ab = 0$. Nếu $a$ có nghịch đảo $c$ thì $b = (ca)b = c(ab) = c \cdot 0 = 0$, điều này sai. Vậy $a$ không có nghịch đảo, và $\mathbb{Z}/n\mathbb{Z}$ không phải là một trường.

Bây giờ giả sử $n = p$ là số nguyên tố, và lấy $a$ là một trong các số $1, \dots, p - 1$. Các ước dương của $p$ chỉ có 1 và $p$, và $p$ không chia hết $a$, nên $\gcd(a, p) = 1$. Đẳng thức Bézout (@thm:bezout) cho các số nguyên $s$ và $t$ với $sa + tp = 1$. Theo modulo $p$, điều này nói rằng $sa = 1$, nên số dư của $s$ là một nghịch đảo của $a$.
:::

::: lean thm:fld-fp-field
:::

Với một số nguyên tố $p$, ta viết $\mathbb{F}_p$ cho trường $\mathbb{Z}/p\mathbb{Z}$. @fig:fld-f5-tables cho thấy hai bảng của $\mathbb{F}_5$. Mỗi hàng của bảng cộng chứa mỗi phần tử đúng một lần, vì $x \mapsto a + x$ có ánh xạ ngược $x \mapsto x - a$. Điều đó cũng đúng với các hàng $a \neq 0$ của bảng nhân, và đây chính là sự tồn tại nghịch đảo dưới một hình thức khác: số 1 xuất hiện đúng một lần trong mỗi hàng như vậy.

::: figure fig:fld-f5-tables {fig=a2-fld-f5-tables width=0.9}
Trường $\mathbb{F}_5$. (a) Tổng $a + b$ ở hàng $a$ và cột $b$. (b) Tích $ab$. Mỗi giá trị có một màu riêng. Mỗi hàng, trừ hàng của 0 trong (b), chứa mỗi giá trị đúng một lần, và số 1 trong mỗi hàng khác không của (b), được khoanh tròn, đánh dấu nghịch đảo: $2 \cdot 3 = 1$ và $4 \cdot 4 = 1$.
:::

Chứng minh của @thm:fld-fp-field cũng cho cách tính nghịch đảo, và phương pháp này dùng được với mọi môđun $n$. Thuật toán Euclid mở rộng của F1 tìm $s$ và $t$ với $sa + tn = \gcd(a, n)$, và ta chỉ giữ lại $s$. Khi $\gcd(a, n) = 1$, số dư của $s$ là nghịch đảo của $a$ modulo $n$. Với một số nguyên tố $n = p$, điều này đúng với mọi $a$ từ 1 đến $p - 1$. Thuật toán giữ hai số dư $r_0$ và $r_1$, cùng các số $s_0$, $s_1$ với $r_i \equiv s_i a \pmod n$. Lúc đầu $r_0 = n = 0 \cdot a$ và $r_1 = a = 1 \cdot a$. Mỗi bước thay cặp số dư bằng $r_1$ và số dư $r_0 - qr_1$, và cùng một tổ hợp đó của $s_0$ và $s_1$ giữ cho hệ thức vẫn đúng.

::: algorithm alg:fld-inverse-mod-p (Nghịch đảo modulo n)
1. đặt $(r_0, r_1) = (n, a)$ và $(s_0, s_1) = (0, 1)$
2. trong khi $r_1 \neq 0$
3. | gọi $q$ là thương của $r_0$ chia cho $r_1$
4. | thay $(r_0, r_1)$ bằng $(r_1, r_0 - qr_1)$ và $(s_0, s_1)$ bằng $(s_1, s_0 - qs_1)$
5. nếu $r_0 \neq 1$, báo rằng $a$ không có nghịch đảo
6. trả về số dư của $s_0$ modulo $n$
:::

::: lean alg:fld-inverse-mod-p
:::

```go file=examples/A2/field/field.go region=inverse
r0, r1 := n, ((a%n)+n)%n     // remainders
s0, s1 := int64(0), int64(1) // r_i = s_i a modulo n
for r1 != 0 {
    q := r0 / r1
    r0, r1 = r1, r0-q*r1
    s0, s1 = s1, s0-q*s1
}
if r0 != 1 { // r0 is gcd(a, n)
    return 0, ErrNotInvertible
}
return ((s0 % n) + n) % n, nil
```

::: example ex:fld-inverse-3-mod-7 (Nghịch đảo của 3 trong trường có bảy phần tử)
Lấy $n = 7$ và $a = 3$. Các số dư là $7, 3, 1, 0$ với các thương $2$ và $3$. Các hệ số là $s_0 = 0$, $s_1 = 1$, rồi $0 - 2 \cdot 1 = -2$, rồi $1 - 3 \cdot (-2) = 7$. Vòng lặp dừng với $r_0 = 1$ và $s_0 = -2$, nên nghịch đảo là $-2 \equiv 5$. Kiểm tra: $3 \cdot 5 = 15 = 2 \cdot 7 + 1$.
:::

Như trong F1, số bước không vượt quá một hằng số nhân với số chữ số của $n$, nên việc tính nghịch đảo vẫn nhanh ngay cả modulo các số nguyên tố có hàng trăm chữ số.

## Các trường nằm trong số phức

Một tập con của một trường chứa 0 và 1 và đóng với bốn phép toán thì tự nó là một trường, gọi là một trường con. Sau đây là hai ví dụ mà ta sẽ dùng lại trong chương này.

::: example ex:fld-q-sqrt2 (Trường các số a + b√2)
Gọi $\mathbb{Q}(\sqrt{2})$ là tập các số thực $a + b\sqrt{2}$ với $a$, $b$ thuộc $\mathbb{Q}$. Tổng và tích vẫn nằm trong tập này:
$$ (a + b\sqrt{2})(c + d\sqrt{2}) = (ac + 2bd) + (ad + bc)\sqrt{2} . $$
Để tìm nghịch đảo của $a + b\sqrt{2} \neq 0$, ta nhân cả tử và mẫu với $a - b\sqrt{2}$:
$$ \frac{1}{a + b\sqrt{2}} = \frac{a}{a^2 - 2b^2} - \frac{b}{a^2 - 2b^2}\sqrt{2} . $$ {#eq:fld-inverse-sqrt2}
Mẫu số khác không. Nếu $a^2 = 2b^2$ với $b \neq 0$ thì $(a/b)^2 = 2$, và $\sqrt{2}$ sẽ là số hữu tỉ, điều mà F1 đã chứng minh là sai. Vậy $\mathbb{Q}(\sqrt{2})$ là một trường con của $\mathbb{R}$. Chẳng hạn, $1/(1 + \sqrt{2}) = -1 + \sqrt{2}$.
:::

::: example ex:fld-rational-functions (Hàm hữu tỉ)
Với một trường $F$, gọi $F[x]$ là tập các đa thức $a_0 + a_1x + \dots + a_nx^n$ có hệ số thuộc $F$. Nó không phải là một trường, vì $x$ không có nghịch đảo trong đó. Các thương $p/q$ của các đa thức với $q \neq 0$ lập thành một trường $F(x)$, trường các [hàm hữu tỉ]{.idx}. Hai thương $p/q$ và $r/s$ bằng nhau khi $ps = qr$, và chúng cộng và nhân như các phân số. Trong $F(x)$, nghịch đảo của $x$ là $1/x$.
:::

## Đặc số

Trong $\mathbb{F}_2$ ta có $1 + 1 = 0$, và trong $\mathbb{F}_5$ ta có $1 + 1 + 1 + 1 + 1 = 0$. Trong $\mathbb{Q}$, không có tổng nào của các số 1 bằng không. Với một số nguyên dương $m$, ta viết $m \cdot 1$ cho tổng của $m$ số hạng bằng $1$.

::: definition def:fld-characteristic (Đặc số)
**Đặc số** $\operatorname{char} F$ của một trường $F$ là số nguyên dương $m$ nhỏ nhất sao cho $m \cdot 1 = 0$. Nếu không có $m$ nào như vậy thì đặc số bằng 0.
:::

::: lean def:fld-characteristic
:::

Vậy $\operatorname{char} \mathbb{F}_p = p$, còn $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$, $\mathbb{Q}(\sqrt{2})$ và $\mathbb{Q}(x)$ có đặc số 0. Trường $\mathbb{F}_p(x)$ là vô hạn nhưng có đặc số $p$.

::: proposition prop:fld-char-prime (Đặc số bằng 0 hoặc là số nguyên tố)
Đặc số của một trường bằng 0 hoặc là một số nguyên tố. Nếu $\operatorname{char} F = p > 0$ thì $p \cdot a = 0$ với mọi $a$ thuộc $F$.
:::

::: proof
Đặt $m = \operatorname{char} F > 0$. Khi đó $m \ge 2$, vì $1 \cdot 1 = 1 \neq 0$. Nếu $m = ab$ với $1 < a, b < m$ thì $(a \cdot 1)(b \cdot 1) = m \cdot 1 = 0$, theo luật phân phối. Tích của hai phần tử của một trường chỉ bằng không khi một trong hai phần tử bằng không, vì ta có thể nhân với nghịch đảo của phần tử kia. Vậy $a \cdot 1 = 0$ hoặc $b \cdot 1 = 0$, và cả hai đều mâu thuẫn với việc chọn $m$ là số nhỏ nhất. Vậy $m$ là số nguyên tố. Cuối cùng, $p \cdot a = (p \cdot 1)a = 0$.
:::

::: lean prop:fld-char-prime
:::

Trong đặc số 2, quy tắc $1 + 1 = 0$ cho $a + a = 0$ và $-a = a$ với mọi $a$, nên phép trừ trùng với phép cộng. Đó là lý do các mã của A1 có thể cộng và trừ các bit bằng một phép toán. Điều này cũng làm hỏng một số chứng minh có chia cho 2. Trên $\mathbb{R}$, mỗi ma trận vuông là tổng của một ma trận đối xứng và một ma trận phản đối xứng, $A = \frac12(A + A^{\mathsf T}) + \frac12(A - A^{\mathsf T})$, nhưng trên $\mathbb{F}_2$ phân số $\frac12$ không tồn tại.

::: pitfall pit:fld-char-not-size (Đặc số không phải là số phần tử)
Một trường có đặc số $p$ không nhất thiết có $p$ phần tử, và cũng không nhất thiết hữu hạn. Trường $\mathbb{F}_2(x)$ là vô hạn và có đặc số 2. @sec:fld-change-of-field chỉ ra rằng một trường hữu hạn có đặc số $p$ có $p^n$ phần tử với một $n$ nào đó, và @exr:fld-four-elements xây dựng một trường có bốn phần tử. Trường đó không phải là $\mathbb{Z}/4\mathbb{Z}$, vì vành này không phải là trường.
:::

Các bội $m \cdot 1$ tạo thành phần nhỏ nhất của một trường. Trong đặc số $p$, chúng là $0, 1, \dots, (p - 1) \cdot 1$, và chúng cộng và nhân như các số dư modulo $p$, nên chúng tạo thành một bản sao của $\mathbb{F}_p$ bên trong $F$. Trong đặc số 0, chúng tạo thành một bản sao của $\mathbb{Z}$, và các thương $(m \cdot 1)(k \cdot 1)^{-1}$ tạo thành một bản sao của $\mathbb{Q}$.

::: definition def:fld-prime-field (Trường nguyên tố)
**Trường nguyên tố** của một trường $F$ là tập các thương $(m \cdot 1)(k \cdot 1)^{-1}$ với các số nguyên $m$, $k$ và $k \cdot 1 \neq 0$. Đó là trường con nhỏ nhất của $F$, và nó là một bản sao của $\mathbb{F}_p$ khi $\operatorname{char} F = p$ và là một bản sao của $\mathbb{Q}$ khi $\operatorname{char} F = 0$.
:::

::: lean def:fld-prime-field
:::

Mỗi trường con đều chứa 1, và do đó chứa mọi thương như trên; vì vậy trường nguyên tố là trường con nhỏ nhất. Như thế mọi trường đều chứa một bản sao của $\mathbb{F}_p$ hoặc của $\mathbb{Q}$, và @sec:fld-change-of-field dùng điều này để đếm số phần tử của một trường hữu hạn.

::: check chk:fld-fields
1. Trong $\mathbb{F}_7$, tính $5 + 4$, $5 \cdot 4$, $-3$ và $3^{-1}$.
2. Tìm nghịch đảo của $1 + \sqrt{2}$ và của $3 - 2\sqrt{2}$ trong $\mathbb{Q}(\sqrt{2})$.
3. Vì sao $2$ không có nghịch đảo trong $\mathbb{Z}/6\mathbb{Z}$? Những phần tử nào của $\mathbb{Z}/6\mathbb{Z}$ có nghịch đảo?
:::
