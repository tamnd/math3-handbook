---
title: "Số mũ 3"
source: content/T2-algebraic-number-theory/09-cyclotomic-fields/07-cyfd-exponent-three.md
source_hash: "68d47778"
translator: agent
reviewed_by: ""
---

Với số mũ $3$, ta có thể chứng minh toàn bộ định lý, với cả hai trường hợp. Chứng minh là một phép xuống thang vô hạn trong vành $\mathbb{Z}[\omega]$ với $\omega = \zeta_3$ và $\lambda = 1 - \omega$. Nó cũng là một mô hình cho trường hợp thứ hai của các số mũ khác.

## Vành và các lập phương của nó

Vành $\mathbb{Z}[\omega]$ có tính phân tích duy nhất (@prop:cyfd-euclidean), và các đơn vị của nó là $\pm1, \pm\omega, \pm\omega^2$. Theo @lem:cyfd-lambda, phần tử $\lambda$ là nguyên tố với trường thặng dư $\mathbb{F}_3$, và $\lambda^2$ là một đơn vị nhân $3$. Với $x \neq 0$, cho $v(x)$ là số mũ của $\lambda$ trong $x$. Vậy $v(3) = 2$ và $v(9) = 4$, và $v(n)$ chẵn với mọi số nguyên $n \neq 0$.

::: lemma lem:cyfd-cubes (Các lập phương modulo 9)
Nếu $\lambda \nmid x$ trong $\mathbb{Z}[\omega]$ thì $x^3 \equiv 1$ hoặc $x^3 \equiv -1 \pmod 9$.
:::

::: proof
Trường thặng dư có các lớp $0, 1, -1$, nên $x \equiv \pm1 \pmod\lambda$. Ta có thể thay $x$ bởi $-x$, nên cho $x = 1 + \lambda t$. Khi đó $x - \omega = \lambda(t + 1)$, và $x - \omega^2 = \lambda t + (1 - \omega)(1 + \omega) = \lambda(t - \omega^2)$, vì $1 + \omega = -\omega^2$. Vậy
$$ x^3 - 1 = (x - 1)(x - \omega)(x - \omega^2) = \lambda^3 \, t(t + 1)(t - \omega^2) . $$
Modulo $\lambda$, ba nhân tử cuối là $t$, $t + 1$ và $t - 1$, và một trong số đó là $0$. Vậy $\lambda^4$ chia hết $x^3 - 1$.
:::

::: lean lem:cyfd-cubes
:::

::: lemma lem:cyfd-unit-three (Các đơn vị modulo 3)
Nếu một đơn vị $u$ của $\mathbb{Z}[\omega]$ đồng dư với $1$ hoặc $-1$ modulo $3$ thì $u = 1$ hoặc $u = -1$.
:::

::: proof
Ta có $\omega - 1 = -\lambda$ và $\omega^2 - 1 = -\lambda(1 + \omega)$, và cả hai có $v = 1$. Các số $\omega + 1 = -\omega^2$ và $\omega^2 + 1 = -\omega$ là các đơn vị. Không số nào trong đó chia hết cho $3$. Điều này cũng đúng với $-\omega$ và $-\omega^2$.
:::

::: lean lem:cyfd-unit-three
:::

## Định lý

Phép xuống thang làm đổi phương trình. Ngay cả khi ta bắt đầu với $x^3 + y^3 = z^3$, phương trình tiếp theo có một đơn vị ở vế phải. Vậy ta chứng minh định lý cho mọi đơn vị cùng một lúc. @fig:cyfd-descent cho thấy bước mà chứng minh lặp lại.

::: theorem thm:cyfd-three (Số mũ 3) {lean="none: thư viện này chỉ có phát biểu cho các số nguyên, không có cho các số nguyên Eisenstein"}
Cho $u$ là một đơn vị của $\mathbb{Z}[\omega]$. Khi đó phương trình $x^3 + y^3 = uz^3$ không có nghiệm nào trong $\mathbb{Z}[\omega]$ với $xyz \neq 0$. Nói riêng, không có các số nguyên $x, y, z$ với $x^3 + y^3 = z^3$ và $xyz \neq 0$.
:::

::: proof
Giả sử có một nghiệm với $xyz \neq 0$. Nếu một phần tử nguyên tố chia hết hai trong các số $x, y, z$ thì lập phương của nó chia hết số hạng thứ ba, và nó chia hết số thứ ba. Ta chia $x$, $y$, $z$ cho nó. Sau hữu hạn bước, ba số đôi một nguyên tố cùng nhau. Vậy $\lambda$ chia hết nhiều nhất một số, và có ba trường hợp.

*Trường hợp A: $\lambda \nmid xyz$.* Theo @lem:cyfd-cubes, phương trình modulo $9$ là $\pm1 \pm 1 \equiv \pm u$. Vế trái là $0$ hoặc $\pm2$. Nếu nó là $0$ thì $9$ chia hết một đơn vị, điều này sai. Nếu nó là $\pm2$ thì $9$ chia hết $2 - u$ hoặc $2 + u$. Các số này khác $0$, và chuẩn của chúng nhiều nhất là $(2 + 1)^2 = 9$. Nhưng $\operatorname{N}(9) = 81$. Vậy trường hợp A là không thể.

*Trường hợp B: $\lambda \mid z$.* Ta chứng tỏ rằng có một nghiệm khác $x_1^3 + y_1^3 = u_1z_1^3$ cùng loại, với các số đôi một nguyên tố cùng nhau, $\lambda \nmid x_1y_1$, và $v(z_1) = v(z) - 1$. Ngoài ra $\lambda \mid z_1$. Khi đó ta có thể lặp lại bước này mãi mãi, điều này là không thể, vì các số nguyên dương $v(z), v(z_1), \dots$ không thể giảm mãi.

Modulo $9$, vế trái $x^3 + y^3$ là $0$ hoặc $\pm2$. Nó chia hết cho $\lambda$, còn $2$ thì không. Vậy $x^3 + y^3 \equiv 0 \pmod 9$, và $3v(z) \geq 4$. Vậy $v(z) \geq 2$. Bây giờ ta phân tích:
$$ (x + y)(x + \omega y)(x + \omega^2 y) = uz^3 . $$
Hiệu của hai trong ba nhân tử là một đơn vị nhân $\lambda y$, nên nó có $v = 1$. Các số mũ $v$ của ba nhân tử có tổng $3v(z) \geq 6$. Vậy một nhân tử chia hết cho $\lambda^2$, và khi đó hai nhân tử kia có đúng $v = 1$. Nếu ta thay $y$ bởi $\omega y$ hoặc $\omega^2 y$ thì $y^3$ không đổi. Vậy ta có thể giả sử $\lambda^2$ chia hết $x + y$, và khi đó $v(x + y) = 3v(z) - 2$.

Một phần tử nguyên tố không liên kết với $\lambda$ và chia hết hai trong các nhân tử thì chia hết $\lambda y$ và $\lambda x$, như trong @lem:cyfd-coprime. Vậy nó chia hết $x$ và $y$, điều này sai. Do đó ba số
$$ \frac{x + y}{\lambda} , \quad \frac{x + \omega y}{\lambda} , \quad \frac{x + \omega^2 y}{\lambda} $$
đôi một nguyên tố cùng nhau, và tích của chúng là $u(z/\lambda)^3$. Theo tính phân tích duy nhất, mỗi số là một đơn vị nhân một lập phương. Ta viết
$$ x + y = \varepsilon_1\lambda a^3 , \quad x + \omega y = \varepsilon_2\lambda b^3 , \quad x + \omega^2 y = \varepsilon_3\lambda c^3 . $$ {#eq:cyfd-three-factors}
Ở đây $a, b, c$ đôi một nguyên tố cùng nhau, $\lambda \nmid bc$, và $3v(a) = 3v(z) - 3$, nên $v(a) = v(z) - 1 \geq 1$. Vì $1 + \omega + \omega^2 = 0$, ta có
$$ (x + y) + \omega(x + \omega y) + \omega^2(x + \omega^2 y) = 0 . $$
Ta thay @eq:cyfd-three-factors vào và chia cho $\varepsilon_2\omega\lambda$. Điều này cho các đơn vị $\varepsilon$ và $u_1$ với
$$ b^3 + \varepsilon c^3 = u_1 a^3 . $$ {#eq:cyfd-descent}
Vế phải chia hết cho $\lambda^3$, nên chia hết cho $3$. Theo @lem:cyfd-cubes, $\pm1 \pm \varepsilon \equiv 0 \pmod 3$. Vậy $\varepsilon = \pm1$ theo @lem:cyfd-unit-three, và $\varepsilon = \varepsilon^3$. Nghiệm mới là $x_1 = b$, $y_1 = \varepsilon c$, $z_1 = a$.

*Trường hợp C: $\lambda \mid x$ hoặc $\lambda \mid y$.* Phương trình đối xứng theo $x$ và $y$, nên cho $\lambda \mid x$. Khi đó $\lambda \nmid yz$, và $uz^3 = x^3 + y^3 \equiv y^3 \pmod{\lambda^3}$. Theo @lem:cyfd-cubes, $\pm u \equiv \pm 1 \pmod 3$, nên $u = \pm1$ và $u = u^3$. Do đó $(uz)^3 + (-y)^3 = x^3$. Đây là một nghiệm thuộc loại của trường hợp B, với đơn vị $1$. Vậy trường hợp C cũng là không thể.
:::

::: figure fig:cyfd-descent {fig=t2-cyfd-descent width=0.95}
Một bước của phép xuống thang. Ba nhân tử có các số mũ $3v(z) - 2$, $1$ và $1$ của $\lambda$. Các căn bậc ba $b$, $c$ và $a$ của các phần là một nghiệm mới, trong đó số mũ của $\lambda$ nhỏ hơn $1$ đơn vị.
:::

Bước này dùng tính phân tích duy nhất hai lần, một lần cho các ước chung lớn nhất và một lần cho các lập phương. Nó cũng dùng việc ta biết mọi đơn vị.

::: example ex:cyfd-three-sharp (Những trường hợp suýt đúng)
- Phương trình $1^3 + 2^3 = 9$ có $v(9) = 4$. Vậy $x^3 + y^3$ có thể chia hết cho $\lambda^4$, nhưng $4$ không phải một bội của $3$. Các số $1 + 2 = 3$, $1 + 2\omega$ và $1 + 2\omega^2$ có các số mũ $2$, $1$, $1$, như trong chứng minh.
- Với một số nguyên $u$ không phải đơn vị thì có thể có nghiệm. Chẳng hạn $1^3 + 1^3 = 2 \cdot 1^3$, và $17^3 + 37^3 = 6 \cdot 21^3$.
- Với $xyz = 0$ có các nghiệm như $x = -y$, $z = 0$. Trong $\mathbb{Z}[\omega]$ còn có $1^3 + (-\omega)^3 = 0$.
:::

Định lý nói rằng đường cong $x^3 + y^3 = 1$ chỉ có các điểm hữu tỉ $(1, 0)$ và $(0, 1)$. Mục 9 đếm các điểm của cùng đường cong đó trên các trường hữu hạn, và ở đó nó có nhiều điểm.

::: check chk:cyfd-exponent-three
1. Tính $v(x + y)$, $v(x + \omega y)$ và $v(x + \omega^2 y)$ với $x = 1$, $y = 8$.
2. Vì sao định lý phải cho phép một đơn vị $u$, nếu ta chỉ muốn phương trình $x^3 + y^3 = z^3$?
3. Chứng tỏ rằng $x^3 + y^3 = 3z^3$ không có nghiệm nào trong $\mathbb{Z}[\omega]$ với $\lambda \nmid xyz$.
:::
