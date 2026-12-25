---
title: "Mã cyclic là iđêan"
source: content/D5-coding-theory/06-cyclic-codes/02-cycc-ideals.md
source_hash: "5ab5fd74"
translator: agent
reviewed_by: ""
---

::: theorem thm:cycc-ideals (Mã cyclic là iđêan)
Một tập con $C$ của $R_n$ là một mã cyclic đúng khi nó là một [[ideal|iđêan]] của $R_n$.
:::

::: proof
Cho $C$ là một mã cyclic và $c \in C$. Theo @eq:cycc-shift, $xc \in C$, và do đó $x^i c \in C$ với mọi $i \ge 0$. Vì $C$ tuyến tính, nó chứa $\sum_i a_i x^i c$ với mọi $a_i \in \mathbb{F}_q$. Vậy $ac \in C$ với mỗi $a \in R_n$. Vì là một không gian con, $C$ đóng với phép trừ và khác rỗng. Theo @prop:rng-ideal-test, nó là một iđêan.

Ngược lại, một iđêan đóng với phép cộng và với phép nhân với các hằng số trong $\mathbb{F}_q$, nên nó là một không gian con. Nó đóng với phép nhân với $x$, tức là phép dịch vòng.
:::

::: lean thm:cycc-ideals
:::

## Mỗi mã một đa thức

Vành $\mathbb{F}_q[x]$ là một [[principal-ideal-domain|miền iđêan chính]] (@thm:ufd-euclidean-pid). Vành thương $R_n$ của nó nói chung không phải là một miền nguyên.

::: proposition prop:cycc-principal (Iđêan và ước)
Với mỗi iđêan $C$ của $R_n$, có đúng một ước monic $g$ của $x^n - 1$ trong $\mathbb{F}_q[x]$ sao cho $C$ là iđêan sinh bởi $g$. Điều này đúng cả khi $\gcd(n, q) > 1$.
:::

::: proof
Gọi $J$ là tập các $f \in \mathbb{F}_q[x]$ có lớp nằm trong $C$. Theo @thm:rquo-correspondence, quy tắc $C \mapsto J$ là một song ánh từ các iđêan của $R_n$ lên các iđêan của $\mathbb{F}_q[x]$ chứa $x^n - 1$. Mỗi $J$ như vậy được sinh bởi một đa thức $g \ne 0$, mà ta có thể chọn là monic, và $g$ chia hết $x^n - 1$. Hai đa thức monic cùng sinh ra $J$ thì chia hết cho nhau, nên chúng bằng nhau. Ngược lại, mỗi ước monic $g$ của $x^n - 1$ cho iđêan $(g)$, và iđêan này chứa $x^n - 1$.
:::

::: lean prop:cycc-principal
:::

::: definition def:cycc-generator (Đa thức sinh)
**Đa thức sinh** của một mã cyclic $C$ độ dài $n$ là ước monic $g$ của $x^n - 1$ sinh ra $C$ như một iđêan của $R_n$.
:::

::: lean def:cycc-generator
:::

Những phần tử khác cũng sinh ra cùng [[principal-ideal|iđêan chính]] đó, chẳng hạn $xg$, vì $x$ là phần tử khả nghịch. Chỉ có $g$ là monic và chia hết $x^n - 1$.

::: theorem thm:cycc-generator (Các từ mã là các bội của đa thức sinh)
Cho $C$ là một mã cyclic độ dài $n$ với đa thức sinh $g = g_0 + \dots + g_r x^r$ bậc $r$.

1. Một từ $c$ thuộc $C$ đúng khi $g$ chia hết $c(x)$ trong $\mathbb{F}_q[x]$.
2. Mỗi từ mã bằng $m(x) g(x)$ với đúng một $m$ bằng 0 hoặc có bậc nhỏ hơn $n - r$. Vậy $\dim C = n - r$. Nếu $r < n$, các từ $g, xg, \dots, x^{n-r-1} g$ là các hàng của một ma trận sinh.
3. Nếu $C \ne \{0\}$ thì $g$ là đa thức monic duy nhất có bậc nhỏ nhất trong số các từ mã khác không.
:::

::: proof
1. Gọi $J$ như trong chứng minh trước. Từ $c$ thuộc $C$ đúng khi $c(x) \in J = (g)$.
2. Theo phần 1, $c(x) = m(x) g(x)$ trong $\mathbb{F}_q[x]$, và $m$ là duy nhất. Với $c \ne 0$, ta có $\deg m = \deg c - r < n - r$. Ngược lại, mỗi $m$ như vậy cho một đa thức bậc nhỏ hơn $n$. Đa thức $m$ có $n - r$ hệ số tự do.
3. Nếu $C \ne \{0\}$ thì $r < n$ và $g$ là một từ mã. Theo phần 1, một từ mã khác không có bậc ít nhất là $r$. Nếu nó có bậc $r$ và là monic thì nó bằng $g$.
:::

::: lean thm:cycc-generator
:::

Toàn không gian có $g = 1$. Mã không có $g = x^n - 1$, bằng 0 trong $R_n$, và phần 3 loại trường hợp này ra.

Với mã trong @ex:cycc-seven, $g = 1 + x + x^3$. Đây là một từ mã, vì $1 + \alpha + \alpha^3 = 0$, và bậc của nó khớp với $\dim C = 4$. Ma trận sinh là
$$ G = \begin{bmatrix} 1 & 1 & 0 & 1 & 0 & 0 & 0 \\ 0 & 1 & 1 & 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 1 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 & 1 & 0 & 1 \end{bmatrix} . $$

## Đa thức kiểm tra và mã đối ngẫu

::: definition def:cycc-check (Đa thức kiểm tra)
Cho $C$ là một mã cyclic độ dài $n$ với đa thức sinh $g$. **Đa thức kiểm tra** của $C$ là $h = (x^n - 1)/g$.
:::

::: lean def:cycc-check
:::

Đa thức này monic và có bậc $n - \deg g = \dim C$. Một từ $c$ thuộc $C$ đúng khi $c(x) h(x) = 0$ trong $R_n$. Thật vậy, đẳng thức này nói rằng $gh$ chia hết $ch$ trong $\mathbb{F}_q[x]$, tức là $g$ chia hết $c$.

::: theorem thm:cycc-dual (Mã đối ngẫu của một mã cyclic) {lean="none: chứng minh cần đa thức kiểm tra viết ngược và tích của các phép dịch của nó với mọi từ mã; chứng minh dài"}
Cho $C$ là một mã cyclic độ dài $n$ và số chiều $k$ với đa thức kiểm tra $h = h_0 + h_1 x + \dots + h_k x^k$. Đặt
$$ h^*(x) = x^k h(1/x) = h_k + h_{k-1} x + \dots + h_0 x^k . $$
Khi đó $h_0 \ne 0$, và mã đối ngẫu $C^{\perp}$ là mã cyclic với đa thức sinh $h_0^{-1} h^*(x)$. Với $k < n$, các từ $h^*, x h^*, \dots, x^{n-k-1} h^*$ là các hàng của một ma trận kiểm tra chẵn lẻ của $C$.
:::

::: proof
Hệ số tự do của $gh = x^n - 1$ cho $g_0 h_0 = -1$, nên $h_0 \ne 0$. Cho $c = mg$ là một từ mã với $m = 0$ hoặc $\deg m < k$. Khi đó $c(x) h(x) = m(x) (x^n - 1) = x^n m(x) - m(x)$. Vậy hệ số của $x^j$ trong $c(x) h(x)$ bằng 0 với $k \le j \le n - 1$, tức là
$$ h_k c_{j-k} + h_{k-1} c_{j-k+1} + \dots + h_0 c_j = 0 . $$ {#eq:cycc-check-row}
Đây là tích vô hướng của $c$ với từ $x^{j-k} h^*$, từ này có $h_k, \dots, h_0$ tại các vị trí $j - k, \dots, j$. Vậy $n - k$ từ $x^i h^*$ với $0 \le i < n - k$ nằm trong $C^{\perp}$. Chúng độc lập tuyến tính, vì $h_k = 1$ và mỗi từ bắt đầu muộn hơn từ trước nó một vị trí. Vì $\dim C^{\perp} = n - k$ (@thm:lcod-dual-dimension), chúng tạo thành một cơ sở của $C^{\perp}$.

Vậy $C^{\perp}$ gồm các từ $m h^*$ với $m = 0$ hoặc $\deg m < n - k$. Đảo ngược các hệ số của $gh = x^n - 1$, ta được $g^* h^* = 1 - x^n$ với $g^* = x^{n-k} g(1/x)$. Vậy $h_0^{-1} h^*$ là một ước monic của $x^n - 1$. Theo @thm:cycc-generator, mã cyclic có đa thức sinh này có cùng các từ.
:::

::: example ex:cycc-dual-seven (Mã đối ngẫu của mã độ dài 7)
Với $g = 1 + x + x^3$, ta có $h = (x + 1)(x^3 + x^2 + 1) = 1 + x + x^2 + x^4$. Mã đối ngẫu có đa thức sinh $h^* = 1 + x^2 + x^3 + x^4$. Các từ $1011100$, $0101110$ và $0010111$ tạo thành một ma trận kiểm tra. Mã đối ngẫu là mã đơn hình $[7, 3, 4]$ của Chương 3 theo một thứ tự vòng. Hãy chú ý phép đảo ngược: bản thân $h$ không trực giao với $xg$.
:::

## Mọi mã cyclic có cùng một độ dài

::: proposition prop:cycc-count (Số các mã cyclic) {lean="none: dựa trên thm:ffc-xn-factor"}
Cho $\gcd(n, q) = 1$, và gọi $s$ là số lớp kề chia đường tròn của $q$ modulo $n$. Khi đó có $2^s$ mã cyclic độ dài $n$ trên $\mathbb{F}_q$.
:::

::: proof
Theo @prop:cycc-principal, ta đếm các ước monic của $x^n - 1$. Theo @thm:ffc-xn-factor, đa thức này là tích của $s$ đa thức monic bất khả quy phân biệt. Vì phép phân tích thành nhân tử là duy nhất, mỗi ước là tích của một tập con của chúng.
:::

Nếu $\gcd(n, q) > 1$ thì các nhân tử lặp lại, và @exr:ffc-repeated-roots đếm các ước.

::: algorithm alg:cycc-codes (Mọi mã cyclic có cùng một độ dài)
1. đầu vào: $q$ và $n$ với $\gcd(n, q) = 1$, và $\alpha$ cấp $n$ trong một mở rộng của $\mathbb{F}_q$
2. bắt đầu danh sách với cặp $(\emptyset, 1)$
3. với mỗi lớp kề chia đường tròn $K$ của $q$ modulo $n$:
4. | $M \leftarrow$ đa thức tối tiểu của $\alpha^s$ trên $\mathbb{F}_q$, với một $s \in K$ nào đó
5. | với mỗi cặp $(T, g)$ đang có trong danh sách: thêm $(T \cup K, g M)$ vào cuối danh sách
6. trả về danh sách
:::

Tập $T$ được đặt tên ở Mục 6.4. Với $q = 2$ và $n = 7$, có ba nhân tử (@ex:ffc-xn) và do đó có tám mã, được vẽ trong @fig:cycc-ideals.

| $g$ | Mã | $g$ của mã đối ngẫu |
| --- | --- | --- |
| $1$ | toàn không gian, $[7, 7, 1]$ | $x^7 - 1$ |
| $1 + x$ | trọng số chẵn, $[7, 6, 2]$ | $1 + x + \dots + x^6$ |
| $1 + x + x^3$ | Hamming, $[7, 4, 3]$ | $1 + x^2 + x^3 + x^4$ |
| $1 + x^2 + x^3$ | Hamming, $[7, 4, 3]$ | $1 + x + x^2 + x^4$ |
| $1 + x^2 + x^3 + x^4$ | đơn hình, $[7, 3, 4]$ | $1 + x + x^3$ |
| $1 + x + x^2 + x^4$ | đơn hình, $[7, 3, 4]$ | $1 + x^2 + x^3$ |
| $1 + x + \dots + x^6$ | mã lặp, $[7, 1, 7]$ | $1 + x$ |
| $x^7 - 1$ | mã không | $1$ |

::: figure fig:cycc-ideals {fig=d5-cycc-ideals width=0.9}
Tám mã cyclic nhị phân độ dài 7, mỗi mã cùng với đa thức sinh và số chiều của nó. Một đoạn thẳng đi lên từ một mã tới một mã lớn hơn chứa nó.
:::

Theo @thm:cycc-generator, mã của $g_1$ chứa mã của $g_2$ đúng khi $g_1$ chia hết $g_2$.

::: check chk:cycc-ideals
1. Tìm $g$ và $h$ của mã lặp độ dài $n$ trên $\mathbb{F}_q$.
2. Một mã cyclic nhị phân độ dài 15 có đa thức sinh bậc 11. Mã này có bao nhiêu từ mã?
3. Từ $x + x^5 + x^6$ thuộc một mã cyclic nhị phân $C$ độ dài 7. Chứng tỏ rằng $C$ chứa một trong hai mã Hamming của bảng. Đó là mã nào?
:::
