---
title: "Dấu và thặng dư của biệt thức"
source: content/T2-algebraic-number-theory/02-norm-trace-discriminant/07-nrmd-stickelberger.md
source_hash: "fbbae3d8"
translator: agent
reviewed_by: ""
---

Một số biệt thức của chương này là $-23$, $-107$, $-108$, $-300$, $-503$, $125$ và $2869$. Có cả số dương và số âm. Modulo $4$ tất cả chúng đều là $0$ hoặc $1$. Cả hai sự kiện đều không phải ngẫu nhiên.

## Dấu

Cho $r_1$ là số phép nhúng thực của $K$ và $r_2$ là số cặp phép nhúng phức, nên $n = r_1 + 2r_2$.

::: proposition prop:nrmd-sign (Dấu của biệt thức) {lean="none: thư viện này chỉ có kết quả cho biệt thức của trường, chưa có cho mọi cơ sở"}
Với mọi cơ sở $w_1, \dots, w_n$ của $K$ trên $\mathbb{Q}$, dấu của $\operatorname{disc}(w_1, \dots, w_n)$ là $(-1)^{r_2}$. Nói riêng, đây là dấu của $d_K$.
:::

@exr:nrmd-sign yêu cầu chứng minh điều này. Ý tưởng nằm trong @prop:nrmd-square: phép liên hợp phức hoán vị các hàng của ma trận $(\sigma_i(w_j))$, và nó đổi chỗ hai hàng của mỗi cặp phức.

Vậy biệt thức cho thông tin về các nghiệm. Với một đa thức monic bất khả quy $f(x)$ có một nghiệm $a$, các số $\operatorname{disc} f$ và $d_K$ có cùng dấu, vì thương của chúng là một bình phương. Một trường bậc ba có biệt thức âm có một phép nhúng thực, và một trường có biệt thức dương có ba. Đa thức $x^5 - x - 1$ có biệt thức $2869 > 0$, nên $r_2$ là chẵn. Nó có một nghiệm thực, nên $r_2 = 2$.

## Thặng dư modulo 4

Với một trường bậc hai, $d_K \equiv 0$ hoặc $1 \pmod 4$ theo @eq:nrmd-quadratic. Điều này đúng ở mọi bậc.

::: theorem thm:nrmd-stickelberger (Định lý Stickelberger về biệt thức) {lean="none: Mathlib không có định lý Stickelberger rằng một biệt thức đồng dư với 0 hoặc 1 modulo 4, mà chứng minh tách định thức thành các hoán vị chẵn và lẻ"}
Cho $w_1, \dots, w_n$ là một cơ sở của $K$ trên $\mathbb{Q}$ gồm các số nguyên của $K$. Khi đó
$$ \operatorname{disc}(w_1, \dots, w_n) \equiv 0 \text{ hoặc } 1 \pmod 4 . $$
Nói riêng, $d_K \equiv 0$ hoặc $1 \pmod 4$.
:::

Đây là **định lý Stickelberger về biệt thức**. Chứng minh tách định thức thành phần chẵn và phần lẻ của nó.

::: proof
Cho $D = \det(\sigma_i(w_j))$, nên $D^2 = \operatorname{disc}(w_1, \dots, w_n)$ theo @prop:nrmd-square. Công thức cho một định thức là một tổng trên các hoán vị $\pi$ của $\{1, \dots, n\}$, với dấu cộng cho các hoán vị chẵn và dấu trừ cho các hoán vị lẻ. Đặt
$$ P = \sum_{\pi \text{ chẵn}} \prod_{i=1}^{n} \sigma_i(w_{\pi(i)}) , \qquad N = \sum_{\pi \text{ lẻ}} \prod_{i=1}^{n} \sigma_i(w_{\pi(i)}) , $$ {#eq:nrmd-even-odd}
trong đó một tổng rỗng bằng $0$. Khi đó $D = P - N$.

Cho $M \subset \mathbb{C}$ là một mở rộng Galois hữu hạn của $\mathbb{Q}$ chứa mọi trường $\sigma_i(K)$, chẳng hạn trường sinh bởi mọi nghiệm của đa thức tối tiểu của một phần tử nguyên thủy của $K$. Lấy $\tau$ trong nhóm Galois của nó. Các ánh xạ $\tau\sigma_1, \dots, \tau\sigma_n$ là $n$ phép nhúng khác nhau của $K$, nên chúng là các $\sigma_i$ theo một thứ tự khác. Vậy $\tau$ hoán vị các hàng của ma trận $(\sigma_i(w_j))$. Nếu hoán vị này của các hàng là chẵn, thì $\tau(P) = P$ và $\tau(N) = N$. Nếu nó là lẻ, thì $\tau(P) = N$ và $\tau(N) = P$. Trong cả hai trường hợp $\tau$ cố định $P + N$ và $PN$.

Điều này đúng với mọi $\tau$, nên $P + N$ và $PN$ nằm trong $\mathbb{Q}$. Chúng cũng là các tổng và tích của các số nguyên đại số, do đó là các số nguyên đại số. Một số hữu tỉ là số nguyên đại số thì nằm trong $\mathbb{Z}$ (A7, @prop:intx-ufd-normal). Vậy $P + N$ và $PN$ nằm trong $\mathbb{Z}$, và
$$ \operatorname{disc}(w_1, \dots, w_n) = (P - N)^2 = (P + N)^2 - 4PN \equiv (P + N)^2 \pmod 4 . $$
Bình phương của một số nguyên là $0$ hoặc $1$ modulo $4$.
:::

::: example ex:nrmd-even-odd (Hai phần ở bậc 2 và bậc 3)
Với $1, \sqrt5$ ma trận có các hàng $(1, \sqrt5)$ và $(1, -\sqrt5)$. Vậy $P = -\sqrt5$ và $N = \sqrt5$, với $P + N = 0$, $PN = -5$ và $D^2 = 20$. Với $1, \omega$ trong đó $\omega = \frac{1 + \sqrt5}{2}$, ta có $P + N = 1$ và $PN = -1$, và $D^2 = 1 + 4 = 5$.

Với các lũy thừa $1, a, a^2$ của một nghiệm của $x^3 - x - 1$, có các nghiệm $a_1, a_2, a_3$,
$$ P = a_2a_3^2 + a_3a_1^2 + a_1a_2^2 , \qquad N = a_3a_2^2 + a_1a_3^2 + a_2a_1^2 . $$
Ở đây $P + N = (a_1 + a_2 + a_3)(a_1a_2 + a_1a_3 + a_2a_3) - 3a_1a_2a_3 = 0 \cdot (-1) - 3 = -3$. Vì $D^2 = -23$, ta được $PN = (9 + 23)/4 = 8$.
:::

Định lý là một cách kiểm tra nhanh cho một tính toán. Nó cũng quyết định chỉ số trong một số trường hợp. Giả sử $\operatorname{disc}(w_1, \dots, w_n) = 4m$ với $m \equiv 2$ hoặc $3 \pmod 4$. Cho $\Lambda$ là nhóm mà cơ sở sinh ra, và giả sử chỉ số của nó là một số chẵn $2j$. Theo @thm:nrmd-index, $4m = (2j)^2d_K$, nên $m = j^2d_K$. Nếu $j$ chẵn, thì $4 \mid m$, là điều sai. Nếu $j$ lẻ, thì $j^2 \equiv 1$ và $m \equiv d_K \equiv 0$ hoặc $1 \pmod 4$, cũng là điều sai. Vậy chỉ số là lẻ.

::: example ex:nrmd-quick (Một chỉ số được quyết định bởi thặng dư)
Đa thức $x^3 - x - 2$ không có nghiệm nguyên, nên nó bất khả quy. Biệt thức của nó là $4 - 108 = -104 = 4 \cdot (-26)$, và $-26 \equiv 2 \pmod 4$. Vậy chỉ số là lẻ. Bình phương của nó chia hết $104 = 2^3 \cdot 13$, nên chỉ số bằng $1$, và trường có biệt thức $-104$.

Với $x^3 - x - 4$ biệt thức là $4 - 432 = -428 = 4 \cdot (-107)$, và $-107 \equiv 1 \pmod 4$. Định lý để ngỏ cả hai trường hợp. Ở đây chỉ số là $2$, vì $(a + a^2)/2$ là một số nguyên. Đa thức đặc trưng của nó là $x^3 - x^2 - 3x - 2$.
:::

@fig:nrmd-stickelberger cho thấy các biệt thức của các trường bậc ba cho bởi $x^3 + ax + b$ với $\lvert a\rvert, \lvert b\rvert \le 5$. Có $42$ biệt thức khác nhau, từ $-1175$ đến $473$. Các hàng của các thặng dư $2$ và $3$ để trống.

::: figure fig:nrmd-stickelberger {fig=t2-nrmd-stickelberger width=0.9}
$42$ biệt thức của các trường bậc ba $x^3 + ax + b$ với $\lvert a\rvert, \lvert b\rvert \le 5$, xếp thành bốn hàng theo thặng dư modulo $4$. Hai hàng để trống.
:::

::: pitfall pit:nrmd-converse (Điều ngược lại là sai)
Không phải mọi số nguyên bằng $0$ hoặc $1$ modulo $4$ đều là biệt thức của một trường số. Số $1$ chỉ là biệt thức của $\mathbb{Q}$, như Chương 5 chứng minh. Số $4$ không phải là biệt thức của trường số nào. Ở bậc 2 trường hợp $d = 1$ của @eq:nrmd-quadratic không được phép, và ở bậc 3 trở lên cận của Chương 5 cho $\lvert d_K\rvert > 12$. Số $-23$ là biệt thức của một trường bậc ba và cũng là biệt thức của $\mathbb{Q}(\sqrt{-23})$.
:::

::: check chk:nrmd-stickelberger
1. Dấu của biệt thức của $\mathbb{Q}(\sqrt[5]{2})$ là gì?
2. Một trường bậc 4 có biệt thức $-275$. Nó có bao nhiêu phép nhúng thực?
3. Một nghiệm $a$ của một đa thức có $\operatorname{disc}(1, a, a^2) = -152 = 4 \cdot (-38)$. Chỉ số của $a$ là gì?
4. Tìm $P + N$ với các lũy thừa $1, a, a^2$ của một nghiệm của $x^3 + bx + c$.
:::
