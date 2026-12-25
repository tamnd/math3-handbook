---
title: "Đa thức trong thực hành"
source: content/D5-coding-theory/05-finite-fields-coding/06-ffc-polynomials.md
source_hash: "03fb742d"
translator: agent
reviewed_by: ""
---

Các bộ giải mã của Chương 7 và Chương 8 cần thuật toán Euclid, phép nội suy và việc tìm nghiệm trên $\mathbb{F}_q$.

## Thuật toán Euclid và các bậc

Cho $a, b \in \mathbb{F}_q[x]$ với $b \ne 0$. Bắt đầu với $r_0 = a$, $s_0 = 1$, $t_0 = 0$ và $r_1 = b$, $s_1 = 0$, $t_1 = 1$. Khi $r_i \ne 0$, ta chia có dư (@thm:pring-division) và dùng cùng một thương cho cả ba cột:
$$ r_{i-1} = Q_i r_i + r_{i+1} , \qquad s_{i+1} = s_{i-1} - Q_i s_i , \qquad t_{i+1} = t_{i-1} - Q_i t_i . $$ {#eq:ffc-euclid}
Ở đây $r_{i+1} = 0$ hoặc $\deg r_{i+1} < \deg r_i$. Thuật toán dừng với $r_{h+1} = 0$ tại một $h \ge 1$ nào đó, và $r_h$ là một ước chung lớn nhất (@prop:ufd-euclid-gcd).

::: algorithm alg:ffc-poly (Phép chia và thuật toán Euclid)
1. chia $a$ cho $b \ne 0$: $r \leftarrow a$, $Q \leftarrow 0$
2. | trong khi $r \ne 0$ và $\deg r \ge \deg b$: trừ đi bội $c x^e b$ khử hạng tử cao nhất của $r$, và cộng $c x^e$ vào $Q$
3. | trả về $Q$ và $r$
4. Euclid: viết các hàng $(a, 1, 0)$ và $(b, 0, 1)$
5. | trong khi hàng cuối $(r, s, t)$ có $r \ne 0$: chia $r$ của hàng trước nó cho $r$, và thêm vào cuối hàng trước nó trừ $Q$ lần hàng cuối
6. | trả về các hàng
:::

::: lean alg:ffc-poly
:::

::: proposition prop:ffc-euclid-degrees (Các bậc trong thuật toán Euclid) {lean="none: chứng minh cần một bất biến qua các bước của thuật toán Euclid mở rộng cho bậc của các hệ số nhân; Mathlib không có phát biểu này"}
Cho $b \ne 0$. Khi đó $r_i = s_i a + t_i b$ với $0 \le i \le h + 1$. Nếu thêm $a \ne 0$ và $\deg a \ge \deg b$ thì
$$ \deg t_i + \deg r_{i-1} = \deg a \qquad \text{với } 1 \le i \le h + 1 . $$
:::

::: proof
Khẳng định thứ nhất đúng với $i = 0, 1$, và @eq:ffc-euclid chuyển nó từ $i - 1$ và $i$ sang $i + 1$.

Với khẳng định thứ hai, trường hợp $i = 1$ là rõ ràng, vì $t_1 = 1$ và $r_0 = a$. So sánh các hạng tử cao nhất trong phép chia cho $\deg Q_i = \deg r_{i-1} - \deg r_i$. Ta khẳng định rằng $\deg t_{i+1} = \deg t_i + \deg Q_i$ với $1 \le i \le h$. Với $i = 1$ điều này đúng, vì $t_2 = -Q_1$. Cho $i \ge 2$. Khi đó $\deg Q_i \ge 1$, và theo quy nạp $\deg t_{i-1} \le \deg t_i$. Vậy $Q_i t_i$ có bậc lớn hơn $t_{i-1}$, và nó quyết định bậc của $t_{i+1}$. Do đó $\deg t_{i+1} + \deg r_i = \deg t_i + \deg r_{i-1}$, và mọi tổng này đều bằng $\deg a$.
:::

Nếu $\deg b > \deg a$ với $a \ne 0$, bước đầu tiên chỉ đổi chỗ $a$ và $b$. Khi đó $t_2 = 0$, và đẳng thức sai với $i = 2$.

Nếu dừng giữa chừng, thuật toán cho $r_i \equiv t_i b \pmod a$ với $r_i$ và $t_i$ có bậc nhỏ. Chương 8 giải mã theo cách này.

::: example ex:ffc-euclid (Nghịch đảo của một byte)
Cho $a = x^8 + x^4 + x^3 + x + 1$ và $b = x^6 + x^4 + x + 1$ trên $\mathbb{F}_2$, tức byte $\texttt{53}$. Các hàng là

| $i$ | $r_i$ | $t_i$ |
| --- | --- | --- |
| 0 | $x^8 + x^4 + x^3 + x + 1$ | $0$ |
| 1 | $x^6 + x^4 + x + 1$ | $1$ |
| 2 | $x^2$ | $x^2 + 1$ |
| 3 | $x + 1$ | $x^6 + x^2 + 1$ |
| 4 | $1$ | $x^7 + x^6 + x^3 + x$ |
| 5 | $0$ | $x^8 + x^4 + x^3 + x + 1$ |

Hàng 4 nói rằng $t_4 b \equiv 1 \pmod a$. Vậy nghịch đảo của $\texttt{53}$ trong trường của AES là $\texttt{CA}$. @fig:ffc-euclid cho thấy các bậc.
:::

::: figure fig:ffc-euclid {fig=d5-ffc-euclid width=0.9}
Các bậc trong lần chạy của @ex:ffc-euclid. Ở hàng $i$, thanh của $t_i$ và thanh của $r_{i-1}$ có tổng độ dài 8, bằng bậc của $a$.
:::

## Phép nội suy

Cho $x_1, \dots, x_n$ là các phần tử phân biệt của $\mathbb{F}_q$, và cho $y_1, \dots, y_n \in \mathbb{F}_q$. Theo @prop:dual-lagrange, có đúng một đa thức bậc nhỏ hơn $n$ nhận các giá trị $y_i$ tại các $x_i$. Trong [[lagrange-basis|cơ sở Lagrange]], đa thức đó là
$$ \sum_{i=1}^{n} \frac{y_i}{P_i(x_i)}\, P_i , \qquad P_i = \prod_{j \ne i} (x - x_j) . $$ {#eq:ffc-interpolation}

Hàm `Interpolate` trước hết tính $P = \prod_j (x - x_j)$ với khoảng $n^2/2$ phép nhân. Sau đó, mỗi $P_i = P/(x - x_i)$, giá trị của nó tại $x_i$ và phần của nó trong tổng tốn khoảng $n$ phép nhân mỗi việc. Tổng cộng là $O(n^2)$ phép toán.

## Nghiệm

Một bộ giải mã tìm một đa thức mà các nghiệm của nó chỉ ra các vị trí sai. Trong một trường nhỏ, nó thử mọi phần tử.

::: algorithm alg:ffc-roots (Tìm kiếm Chien)
1. đầu vào: $f = f_0 + f_1 x + \dots + f_d x^d \ne 0$ trên $\mathbb{F}_q$, và một phần tử sinh $g$ của $\mathbb{F}_q^\times$
2. $w_i \leftarrow f_i$ với $i = 0, \dots, d$
3. với $k = 0, \dots, q - 2$:
4. | nếu $w_0 + w_1 + \dots + w_d = 0$: xuất nghiệm $g^k$
5. | $w_i \leftarrow w_i g^i$ với $i = 1, \dots, d$
:::

::: lean alg:ffc-roots
:::

Đây là phép **tìm kiếm Chien**. Ở bước $k$ ta có $w_i = f_i g^{ik}$, nên tổng bằng $f(g^k)$. Mỗi phần tử tốn $d$ phép nhân và $d$ phép cộng, như với quy tắc Horner. Cái lợi nằm ở phần cứng, vì ô $i$ luôn nhân với cùng một hằng số $g^i$. Phép tìm kiếm không thử phần tử 0, và phần tử này là nghiệm đúng khi $f_0 = 0$.

::: example ex:ffc-chien (Ba nghiệm trong trường có mười sáu phần tử)
Cho $f = x^3 + x^2 + \alpha^{12} x + \alpha^5$ trên $\mathbb{F}_{16}$. Phép tìm kiếm tìm được các nghiệm $\alpha^2$, $\alpha^7$ và $\alpha^{11}$ (@fig:ffc-chien).
:::

::: figure fig:ffc-chien {fig=d5-ffc-chien width=1}
Các giá trị $f(\alpha^k)$ của đa thức trong @ex:ffc-chien với $k = 0, \dots, 14$. Độ cao là lôgarit của giá trị, và các giá trị 0 nằm trên đường thấp nhất. Ba nghiệm được đánh dấu.
:::

Với một trường lớn, có một cách thứ hai. Theo @prop:ffld-roots-xq, $x^q - x$ là tích của $x - a$ trên mọi $a \in \mathbb{F}_q$. Vậy $\gcd(f, x^q - x)$ là tích của $x - a$ trên các nghiệm phân biệt của $f$ trong $\mathbb{F}_q$. Phép bình phương liên tiếp tìm được $x^q \bmod f$, như trong @prop:ffld-rabin. Bậc của ước chung lớn nhất này là số nghiệm. Berlekamp [@berlekamp1967] phân tích $f$ hoàn toàn thành nhân tử.

## Phép nhân nhanh hơn {#sec:ffc-link-d12 link=D12}

Nếu nhân từng số hạng, tích của hai đa thức bậc nhỏ hơn $n$ tốn tới $n^2$ phép nhân trong trường. D12 trình bày biến đổi Fourier nhanh, cần ít phép nhân hơn nhiều.

::: check chk:ffc-polynomials
1. Thuật toán Euclid chạy với $a$ bậc 10 và $b$ bậc 8, và $r_3$ có bậc 4. Bậc của $t_4$ là bao nhiêu?
2. Với $f \ne 0$, khi nào thì $\gcd(f, x^q - x) = 1$?
:::
