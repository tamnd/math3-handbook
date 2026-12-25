---
title: "Đa thức nguyên thủy và lôgarit"
source: content/D5-coding-theory/05-finite-fields-coding/02-ffc-primitive.md
source_hash: "41ddb070"
translator: agent
reviewed_by: ""
---

Trong cả hai trường của @ex:ffc-bytes, byte $\texttt{02}$ là lớp của $x$. Nó có 255 lũy thừa trong trường của mã QR, nhưng chỉ có 51 lũy thừa trong trường của AES.

## Đa thức nguyên thủy

::: definition def:ffc-primitive-polynomial (Đa thức nguyên thủy trên trường hữu hạn)
Một **đa thức nguyên thủy trên trường hữu hạn** $\mathbb{F}_q$, bậc $m \ge 1$, là đa thức tối tiểu trên $\mathbb{F}_q$ của một phần tử sinh của nhóm $\mathbb{F}_{q^m}^\times$.
:::

::: lean def:ffc-primitive-polynomial
:::

Một đa thức $f$ như vậy là monic và bất khả quy, và $f(0) \ne 0$. Bậc của nó là $m$, vì các lũy thừa của một phần tử sinh $g$ lấp đầy $\mathbb{F}_{q^m}^\times$. Lớp của $x$ trong $\mathbb{F}_q[x]/(f)$ là một [[multiplicative-generator|phần tử sinh của nhóm nhân]], vì $x \mapsto g$ cho một đẳng cấu với $\mathbb{F}_{q^m}$. (Khái niệm này khác với đa thức nguyên bản của A4, tức đa thức có nội dung 1.)

::: theorem thm:ffc-primitive-count (Số đa thức nguyên thủy)
Có $\varphi(q^m - 1)/m$ đa thức nguyên thủy bậc $m$ trên $\mathbb{F}_q$.
:::

::: proof
Gọi $g$ là một phần tử sinh. Theo @eq:ffc-minpoly, các nghiệm của đa thức tối tiểu của nó là $m$ liên hợp phân biệt $g^{q^i}$. Vì $\gcd(q^i, q^m - 1) = 1$, mỗi liên hợp đó là một phần tử sinh. Vậy $\varphi(q^m - 1)$ phần tử sinh chia thành các lớp gồm $m$ liên hợp, mỗi lớp ứng với một đa thức nguyên thủy bậc $m$.
:::

::: lean thm:ffc-primitive-count
:::

Với $q = 2$ và $m = 1$, đa thức nguyên thủy duy nhất là $x + 1$. Với các byte, $\varphi(255) = 2 \cdot 4 \cdot 16 = 128$, nên 16 trong số 30 đa thức bất khả quy bậc 8 trên $\mathbb{F}_2$ là nguyên thủy (@fig:ffc-primitive).

::: figure fig:ffc-primitive {fig=d5-ffc-primitive width=1}
Số các đa thức bất khả quy (chấm rỗng) và số các đa thức nguyên thủy (chấm đặc) bậc $m$ trên $\mathbb{F}_2$, trên thang lôgarit. Hai số bằng nhau khi $m = 2, 3, 5, 7$, tức là khi $2^m - 1$ là số nguyên tố. Với $m = 11$, chúng là 186 và 176, vì $2^{11} - 1 = 23 \cdot 89$.
:::

::: proposition prop:ffc-primitive-test (Một phép thử cho đa thức nguyên thủy)
Cho $f \in \mathbb{F}_q[x]$ monic bậc $m \ge 1$, và đặt $N = q^m - 1$. Khi đó $f$ nguyên thủy đúng khi

1. $x^N \equiv 1 \pmod f$, và
2. $x^{N/\ell} \not\equiv 1 \pmod f$ với mọi số nguyên tố $\ell$ chia hết $N$.
:::

::: proof
Nếu $f$ nguyên thủy thì lớp của $x$ trong $\mathbb{F}_q[x]/(f)$ là một phần tử sinh, có cấp $N$, và cả hai điều kiện đều đúng.

Ngược lại, giả sử các điều kiện đúng, và đặt $R = \mathbb{F}_q[x]/(f)$. Lớp của $x$ là một phần tử khả nghịch của $R$ có cấp chia hết $N$ nhưng không chia hết bất kỳ $N/\ell$ nào. Vậy cấp đó là $N$, và $1, x, \dots, x^{N-1}$ là $N$ phần tử khả nghịch phân biệt. Vì $R$ có $q^m = N + 1$ phần tử, mọi phần tử khác không của $R$ đều khả nghịch. Vậy $R$ là một trường có $q^m$ phần tử, $f$ bất khả quy, và $f$ là đa thức tối tiểu của phần tử sinh $x$.
:::

::: lean prop:ffc-primitive-test
:::

Phép thử không giả thiết rằng $f$ bất khả quy. Nó chứng minh điều đó. Điều kiện 1 không thỏa khi $f(0) = 0$, vì khi đó $x$ không khả nghịch modulo $f$.

::: algorithm alg:ffc-primitive-test (Một đa thức có nguyên thủy không?)
1. đầu vào: một đa thức monic $f \in \mathbb{F}_q[x]$ bậc $m \ge 1$, và các số nguyên tố chia hết $N = q^m - 1$
2. nếu $f(0) = 0$: trả về sai
3. nếu $x^N \bmod f \ne 1$: trả về sai
4. với mỗi số nguyên tố $\ell$ chia hết $N$:
5. | nếu $x^{N/\ell} \bmod f = 1$: trả về sai
6. trả về đúng
:::

Phép bình phương liên tiếp tìm mỗi lũy thừa với không quá $2 \log_2 N$ phép nhân modulo $f$.

::: example ex:ffc-aes-qr (Hai đa thức cho các byte)
Ở đây $N = 255 = 3 \cdot 5 \cdot 17$, nên phép thử xét $x^{85}$, $x^{51}$ và $x^{15}$. Modulo $x^8 + x^4 + x^3 + x + 1$, chương trình tìm được $x^{51} = 1$. Vậy đa thức này không nguyên thủy, và $x$ có cấp 51, vì $x^3$ và $x^{17}$ khác 1. Đa thức của mã QR qua được phép thử, nên nó nguyên thủy.
:::

## Bảng lôgarit

Cho $g$ là một phần tử sinh của $\mathbb{F}_q^\times$. Với $a \ne 0$, [[discrete-logarithm-field|lôgarit rời rạc trong trường hữu hạn]] $\operatorname{ind}_g(a)$ là số mũ $k$ với $g^k = a$ và $0 \le k < q - 1$ (@def:ffld-generator). Khi đó $ab = g^{\operatorname{ind}_g(a) + \operatorname{ind}_g(b)}$ với $a$ và $b$ khác không. Phần tử 0 không có lôgarit, nên nó là một trường hợp riêng.

::: algorithm alg:ffc-tables (Phép nhân bằng bảng)
1. đầu vào: một trường có $q$ phần tử và một phần tử sinh $g$
2. $a \leftarrow 1$
3. với $k = 0, \dots, q - 2$:
4. | $\mathrm{exp}[k] \leftarrow a$, $\mathrm{exp}[k + q - 1] \leftarrow a$, $\mathrm{log}[a] \leftarrow k$
5. | $a \leftarrow a g$
6. tích của $a$ và $b$ bằng $0$ nếu $a = 0$ hoặc $b = 0$, và bằng $\mathrm{exp}[\mathrm{log}[a] + \mathrm{log}[b]]$ trong trường hợp còn lại
:::

::: lean alg:ffc-tables
:::

```go file=examples/D5/gf/gf.go region=tables
f.log[0] = -1 // 0 has no logarithm
a := 1
for k := range n {
    f.exp[k], f.exp[k+n] = a, a // twice, so that a sum of two logarithms needs no reduction
    f.log[a] = k
    a = f.slowMul(a, g)
}
```

Việc lập bảng tốn $q - 1$ phép nhân chậm, chỉ một lần. Sau đó, một phép nhân cần một phép cộng số nguyên và ba lần tra bảng.

## Tổng của các lôgarit

Nếu các phần tử được lưu bằng lôgarit của chúng, thêm một bảng nữa cho ta các tổng.

::: definition def:ffc-zech (Lôgarit Zech)
Cho $g$ là một phần tử sinh của $\mathbb{F}_q^\times$, và cho $i$ là một thặng dư modulo $q - 1$ với $g^i \ne -1$. **Lôgarit Zech** $Z(i)$ là thặng dư modulo $q - 1$ với $g^{Z(i)} = 1 + g^i$.
:::

::: lean def:ffc-zech
:::

Có đúng một thặng dư không có lôgarit Zech. Khi $q$ lẻ, đó là $(q - 1)/2$, vì $-1$ là phần tử cấp 2. Khi $q$ chẵn, đó là $0$, vì $-1 = 1$. Với $g^j \ne -g^i$, ta được
$$ g^i + g^j = g^i (1 + g^{j-i}) = g^{i + Z(j - i)} . $$ {#eq:ffc-zech-sum}

::: example ex:ffc-zech (Lôgarit Zech của trường có tám phần tử)
Cho $g^3 = g + 1$ trong $\mathbb{F}_8$. Khi đó $Z(1), \dots, Z(6)$ lần lượt là $3, 6, 1, 5, 4, 2$. Chẳng hạn $1 + g^2 = g^6$, nên $Z(2) = 6$ và $Z(6) = 2$. Theo @eq:ffc-zech-sum, $g^2 + g^6 = g^{2 + Z(4)} = g^7 = 1$.
:::

## Thanh ghi dịch có chu kỳ dài nhất

A5 đã định nghĩa thanh ghi của một đa thức trên $\mathbb{F}_2$. Trên $\mathbb{F}_q$, thanh ghi của $f = x^m + f_{m-1} x^{m-1} + \dots + f_0$ có $m$ ô chứa các phần tử của $\mathbb{F}_q$. Như trong @def:ffld-lfsr, một trạng thái $(s_0, \dots, s_{m-1})$ là lớp của $s_0 + s_1 x + \dots + s_{m-1} x^{m-1}$ modulo $f$. Một bước nhân nó với $x$. Vậy ô $0$ mới là $-f_0 s_{m-1}$, và ô $i \ge 1$ mới là $s_{i-1} - f_i s_{m-1}$. Chu kỳ của một trạng thái là số bước nhỏ nhất, ít nhất là 1, đưa nó trở về chính nó. @fig:ffc-lfsr cho thấy một thanh ghi và chu trình dài nhất của nó.

::: theorem thm:ffc-lfsr-primitive (Thanh ghi có chu kỳ dài nhất) {lean="none: chứng minh cần cấp của một đa thức như chu kỳ của mọi trạng thái của thanh ghi; chứng minh dài"}
Cho $f \in \mathbb{F}_q[x]$ monic bậc $m \ge 1$ với $f(0) \ne 0$. Các điều sau tương đương:

1. đa thức $f$ nguyên thủy;
2. mọi trạng thái khác không của thanh ghi đều có chu kỳ $q^m - 1$;
3. có một trạng thái khác không của thanh ghi có chu kỳ $q^m - 1$.
:::

::: proof
Đặt $R = \mathbb{F}_q[x]/(f)$ và $N = q^m - 1$. Nếu $f$ nguyên thủy thì $R$ là một trường và $x$ có cấp $N$. Với $s \ne 0$, phương trình $x^k s = s$ nghĩa là $x^k = 1$, nên chu kỳ là $N$. Phần 2 kéo theo phần 3.

Giả sử $s \ne 0$ có chu kỳ $N$. Vì $f(0) \ne 0$, lớp của $x$ khả nghịch, nên các trạng thái $x^k s$ khác không. Với $0 \le k < N$, chúng phân biệt. Vậy chúng là tất cả $N$ phần tử khác không của $R$, và một trong số đó là $1$. Do đó $s$ khả nghịch, và $x^k s = s$ đúng khi $x^k = 1$. Vậy $x$ có cấp $N$, và $f$ nguyên thủy theo @prop:ffc-primitive-test.
:::

::: figure fig:ffc-lfsr {fig=d5-ffc-lfsr width=1}
Thanh ghi của $x^4 + x + 1$ và chu trình gồm 15 trạng thái khác không của nó, viết dưới dạng $s_0 s_1 s_2 s_3$. Trạng thái sau $k$ bước kể từ $1000$ là $\alpha^k$.
:::

Hãy đọc một ô ở mỗi bước, hoặc một tổ hợp tuyến tính cố định của các ô. Vì $x^m = -f_{m-1} x^{m-1} - \dots - f_0$ trong $R$, dãy các giá trị $u_0, u_1, \dots$ thỏa mãn
$$ u_{t+m} = -f_{m-1} u_{t+m-1} - \dots - f_1 u_{t+1} - f_0 u_t \qquad (t \ge 0) . $$ {#eq:ffc-recurrence}
Vậy chính $f$, chứ không phải dạng đảo ngược của nó, ứng với hệ thức truy hồi này. Chương 8 viết các hệ thức truy hồi bằng đa thức đảo ngược $x^m f(1/x)$, và @exr:ffc-reciprocal so sánh hai cách viết.

::: check chk:ffc-primitive
1. Có bao nhiêu đa thức nguyên thủy bậc 4 trên $\mathbb{F}_2$? Đa thức bất khả quy bậc 4 nào không nguyên thủy?
2. Với thặng dư $i$ nào thì $Z(i)$ không xác định trong $\mathbb{F}_9$?
3. Đa thức $x^2 + 1$ trên $\mathbb{F}_2$ có $f(0) \ne 0$. Ba trạng thái khác không của nó có chu kỳ bao nhiêu?
:::
