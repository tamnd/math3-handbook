---
title: Các cận của e và pi, và tính vô tỉ của chúng
source: content/N1-calculus/16-elementary-functions/09-elem-irrational.md
source_hash: "fd27b8d3"
translator: agent
reviewed_by: ""
---

Bây giờ ta đã có định nghĩa chính xác của $e$ và $\pi$. Mục này đưa ra các cận kẹp mỗi số trong một khoảng ngắn, rồi chứng minh rằng không số nào trong hai số đó là thương của hai số nguyên.

## Các cận của e

Theo @prop:elem-exp-one, $e = \sum_{k \ge 0} 1/k!$. Phần đuôi sau số hạng $1/n!$ nhỏ hơn một chuỗi hình học:
$$ 0 < \sum_{k=n+1}^\infty \frac{1}{k!} = \frac{1}{(n+1)!} \Bigl(1 + \frac{1}{n+2} + \frac{1}{(n+2)(n+3)} + \cdots\Bigr) < \frac{1}{(n+1)!} \sum_{j=0}^\infty \frac{1}{(n+1)^j} = \frac{1}{n! \, n} . $$ {#eq:elem-e-tail}
Vậy $s_n < e < s_n + 1/(n!\,n)$ với $s_n = \sum_{k=0}^n 1/k!$. Với $n = 6$, ta được $2.7180556 < e < 2.7182870$, và $e = 2.7182818$. Cận này tốt: với $n = 2$ nó bằng $0.25$, trong khi phần đuôi thật bằng $0.218$.

::: proposition prop:e-irrational (e là số vô tỉ)
Số $e$ là số vô tỉ.
:::

::: proof
Giả sử $e = p/q$ với $p$ và $q$ là các số nguyên dương. Nhân @eq:elem-e-tail, với $n = q$, cho $q!$:
$$ 0 < q!\,e - q!\,s_q < \frac{1}{q} \le 1 . $$
Ở đây $q!\,e = (q - 1)!\,p$ là một số nguyên, và $q!\,s_q = \sum_{k=0}^q q!/k!$ là một số nguyên, vì $k!$ chia hết $q!$ khi $k \le q$. Vậy hiệu của chúng là một số nguyên nằm ngặt giữa 0 và 1. Không có số nguyên nào như vậy.
:::

::: lean prop:e-irrational
:::

Chứng minh này thành công vì chuỗi của $e$ hội tụ nhanh đến mức $q!$ nhân với phần đuôi vẫn nhỏ hơn 1. Phần lớn các chuỗi hội tụ quá chậm để dùng được mẹo này.

## Các cận của pi

Các cận của $\pi$ đến từ một bất đẳng thức.

::: proposition prop:elem-sin-x-tan
Với $0 < x < \pi/2$, $\sin x < x < \tan x$.
:::

::: proof
Đặt $g(x) = x - \sin x$ và $h(x) = \tan x - x$. Khi đó $g(0) = h(0) = 0$, $g'(x) = 1 - \cos x > 0$ và $h'(x) = \tan^2 x > 0$ trên $(0, \pi/2)$, theo @eq:elem-tan-derivative. Hàm côsin giảm ngặt trên $[0, \pi]$, nên ở đó $\cos x < 1$, và $\tan x > 0$. Theo @prop:derivative-sign-monotone, $g$ và $h$ tăng ngặt trên $[0, \pi/2)$, nên chúng dương trên $(0, \pi/2)$.
:::

::: lean prop:elem-sin-x-tan
:::

Đặt $x = \pi/n$ với $n \ge 3$ và nhân với $n$:
$$ n \sin\frac\pi n < \pi < n \tan\frac\pi n . $$ {#eq:elem-pi-bounds}
@fig:elem-pi-bounds cho thấy ý nghĩa của bất đẳng thức này. Đa giác đều $n$ cạnh có các đỉnh nằm trên đường tròn đơn vị có $2n$ nửa cạnh, mỗi nửa cạnh dài $\sin(\pi/n)$, nên nửa chu vi của nó là $n \sin(\pi/n)$. Đa giác đều $n$ cạnh có các cạnh tiếp xúc với đường tròn có nửa chu vi $n \tan(\pi/n)$. Đường tròn có nửa chu vi $\pi$, và nằm giữa hai đa giác; nhưng ta không thể dùng độ dài của một đường cong trước N2, và mệnh đề trên thay cho bước đó.

::: figure fig:elem-pi-bounds {fig=n1-pi-bounds width=1}
Các đa giác đều nội tiếp và ngoại tiếp đường tròn đơn vị, với (a) $n = 6$ và (b) $n = 12$. Nửa chu vi của đa giác nội tiếp là $n \sin(\pi/n)$, nửa chu vi của đa giác ngoại tiếp là $n \tan(\pi/n)$, và $\pi$ nằm giữa hai số đó.
:::

Để dùng @eq:elem-pi-bounds, ta cần $\sin(\pi/n)$ mà không biết $\pi$. Bắt đầu với $n = 6$. Từ @eq:elem-addition, $\sin 3x = 3 \sin x - 4 \sin^3 x$. Với $x = \pi/6$ và $\sin(\pi/2) = 1$, số $s = \sin(\pi/6)$ là một nghiệm của $4s^3 - 3s + 1 = (2s - 1)^2 (s + 1)$, và $s > 0$, nên $s = 1/2$. Khi đó $\cos(\pi/6) = \sqrt3/2$ và $\tan(\pi/6) = 1/\sqrt3$. Để đi từ $n$ đến $2n$, các công thức góc chia đôi
$$ \cos\frac x2 = \sqrt{\frac{1 + \cos x}{2}} , \qquad \sin\frac x2 = \frac{\sin x}{2 \cos(x/2)} , $$ {#eq:elem-half-angle}
đúng với $0 < x < \pi$, cho hàng tiếp theo. Chúng suy ra từ $\cos x = 2\cos^2(x/2) - 1$ và $\sin x = 2 \sin(x/2) \cos(x/2)$, tức là các công thức cộng với $y = x$. Archimedes đã làm phép tính này bằng tay, với các căn bậc hai, cho đến $n = 96$:

| $n$ | 6 | 12 | 24 | 48 | 96 |
| --- | --- | --- | --- | --- | --- |
| $n \sin(\pi/n)$ | 3.0000000 | 3.1058285 | 3.1326286 | 3.1393502 | 3.1410320 |
| $n \tan(\pi/n)$ | 3.4641016 | 3.2153903 | 3.1596599 | 3.1460862 | 3.1427146 |

Với $n = 96$, khoảng là $3.14103 < \pi < 3.14271$. Archimedes phát biểu nó bằng các phân số đơn giản: $3\tfrac{10}{71} = 3.1408451 < \pi < 3\tfrac17 = 3.1428571$. Mỗi lần nhân đôi $n$, khoảng cách giảm khoảng 4 lần, nên phương pháp này được thêm khoảng 0.6 chữ số sau mỗi bước. Công thức Machin trong @alg:machin nhanh hơn nhiều.

## Pi là số vô tỉ

Chứng minh rằng $\pi$ là số vô tỉ khó hơn chứng minh cho $e$, vì không có chuỗi nào của $\pi$ hội tụ đủ nhanh. Chứng minh dưới đây là của Niven [@niven1947]. Nó dùng tích phân của một đa thức nhân với $\sin$, một số dương nhỏ hơn 1 nhưng đồng thời là một số nguyên.

::: theorem thm:pi-irrational (pi là số vô tỉ)
Số $\pi$ là số vô tỉ.
:::

::: proof
Giả sử $\pi = a/b$ với $a$ và $b$ là các số nguyên dương. Với mỗi $n \ge 1$, đặt
$$ f(x) = \frac{x^n (a - bx)^n}{n!} , \qquad F(x) = f(x) - f''(x) + f^{(4)}(x) - \cdots + (-1)^n f^{(2n)}(x) . $$
Ta chứng minh bốn sự kiện.

1. *Các đạo hàm của $f$ tại 0 và tại $\pi$ là số nguyên.* Khai triển: $f(x) = \frac{1}{n!} \sum_{k=n}^{2n} c_k x^k$ với các số nguyên $c_k$. Vậy $f^{(k)}(0) = 0$ khi $k < n$ và khi $k > 2n$, và $f^{(k)}(0) = k!\,c_k / n!$ khi $n \le k \le 2n$, là một số nguyên vì $n!$ chia hết $k!$. Ngoài ra $a - b(\pi - x) = bx$, nên $f(\pi - x) = (\pi - x)^n (bx)^n / n! = x^n (a - bx)^n / n! = f(x)$. Theo quy tắc dây chuyền, $f^{(k)}(\pi - x) (-1)^k = f^{(k)}(x)$, và tại $x = 0$ điều này cho $f^{(k)}(\pi) = (-1)^k f^{(k)}(0)$, một số nguyên. Vậy $F(0)$ và $F(\pi)$ là số nguyên.
2. *$F'' + F = f$.* Tổng $F'' + F$ rút gọn thành $f + (-1)^n f^{(2n+2)}$, và $f^{(2n+2)} = 0$ vì $f$ là một đa thức bậc $2n$.
3. *$\int_0^\pi f(x) \sin x \, dx = F(\pi) + F(0)$.* Theo phần 2 và @thm:sin-cos-derivatives, $(F' \sin - F \cos)' = F'' \sin + F' \cos - F' \cos + F \sin = f \sin$. Vậy theo @thm:ftc-second, tích phân bằng $\big[F'(x)\sin x - F(x)\cos x\big]_0^\pi = F(\pi) + F(0)$.
4. *$0 < \int_0^\pi f(x) \sin x \, dx < 1$ khi $n$ lớn.* Trên $(0, \pi)$, $x > 0$ và $a - bx = b(\pi - x) > 0$, nên hàm dưới dấu tích phân liên tục và dương, và tích phân dương. Ngoài ra $x(a - bx) = b\,x(\pi - x) \le b\pi^2/4 = a\pi/4$, nên $0 \le f(x)\sin x \le (a\pi/4)^n / n!$, và theo @thm:integral-properties, tích phân không vượt quá $\pi (a\pi/4)^n / n!$. Số này dần tới 0 khi $n \to \infty$, vì $c^n/n! \to 0$ với mỗi $c$, như trong @ex:ser-ratio.

Lấy $n$ đủ lớn để cận trong phần 4 nhỏ hơn 1. Theo phần 1 và phần 3, tích phân là một số nguyên, và theo phần 4, nó nằm ngặt giữa 0 và 1. Đây là một mâu thuẫn.
:::

::: lean thm:pi-irrational
:::

@fig:elem-niven-integrand cho thấy hàm dưới dấu tích phân của phần 4, với $a = \pi$ và $b = 1$ (không tồn tại các số nguyên $a$ và $b$ như vậy, nhưng hình dạng thì như nhau). Điểm cao nhất nằm tại $\pi/2$, với độ cao $(\pi^2/4)^n/n!$: 2.467, 3.044, 1.544 và 0.313 với $n = 1, 2, 4, 6$. Cuối cùng giai thừa thắng, như trong @prop:exp-dominates-polynomials.

::: figure fig:elem-niven-integrand {fig=n1-niven-integrand width=0.8}
Hàm dưới dấu tích phân $f(x) \sin x$ trong chứng minh của Niven, vẽ với $a = \pi$ và $b = 1$, với $n = 1, 2, 4, 6$. Nó dương trên $(0, \pi)$ và đối xứng qua $\pi/2$. Độ cao của nó lúc đầu tăng, rồi giảm về 0 như $(\pi^2/4)^n / n!$.
:::

Tính dương trong phần 4 dùng sự kiện sau: một hàm liên tục, không âm trên $[c, d]$ và dương tại một điểm, có tích phân dương. Theo tính liên tục, hàm lớn hơn một nửa giá trị của nó tại điểm đó trên một khoảng ngắn, và @thm:integral-properties chặn dưới tích phân bằng tích phân trên khoảng đó.

::: check chk:elem-irrational
1. Cần bao nhiêu số hạng của chuỗi của $e$, theo @eq:elem-e-tail, để sai số nhỏ hơn $10^{-10}$?
2. Tính $\cos(\pi/12)$ và $\sin(\pi/12)$ bằng @eq:elem-half-angle, và kiểm tra rằng $12 \sin(\pi/12) = 3.1058285$.
3. Trong chứng minh của Niven với $n = 1$, tìm $f$, $F$, và kiểm tra rằng $F(0) + F(\pi) = \int_0^\pi f(x) \sin x \, dx$ với $a = \pi$, $b = 1$.
:::
