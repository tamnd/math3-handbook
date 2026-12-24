---
title: "Thuật toán LLL"
source: content/T8-diophantine-approximation/01-dirichlet/08-dgeo-lll.md
source_hash: "5d65b05f"
translator: agent
reviewed_by: ""
---

Định lý Minkowski chứng minh rằng có một vectơ ngắn, nhưng nó không tìm ra vectơ đó. Thuật toán của A. K. Lenstra, H. W. Lenstra và Lovász tìm ra một vectơ gần như ngắn bằng thế [@lenstralenstralovasz1982]. Nó thay đổi một cơ sở từng bước một cho đến khi các vectơ của cơ sở gần như trực giao.

Trong mục này, $b_1, \dots, b_n$ là các vectơ độc lập tuyến tính của $\mathbb{R}^d$, và $\Lambda = \mathbb{Z}b_1 + \dots + \mathbb{Z}b_n$. Với $d > n$, dàn này chỉ có hạng đầy đủ trong không gian mà nó sinh ra. Ta viết $|x|$ thay cho $|x|_2$, và $\lambda_1$ là độ dài của một vectơ khác không ngắn nhất của $\Lambda$.

## Các cơ sở rút gọn

Quá trình Gram-Schmidt (A1, @thm:gram-schmidt) cho các vectơ trực giao $\hat b_i = b_i - \sum_{j<i}\mu_{ij}\hat b_j$ với $\mu_{ij} = (b_i \cdot \hat b_j)/|\hat b_j|^2$. Tích của các $|\hat b_i|$ là đối thể tích của $\Lambda$. Với $d > n$, ta lấy tích này làm định nghĩa. Bình phương của nó là định thức của ma trận gồm mọi $b_i \cdot b_j$, nên nó không phụ thuộc vào cơ sở.

::: definition def:dgeo-lll (Cơ sở rút gọn LLL) {lean="none: Mathlib has the Gram-Schmidt process but no reduced bases of lattices"}
Cơ sở $b_1, \dots, b_n$ là một **cơ sở rút gọn LLL** của $\Lambda$ nếu

1. ta có $|\mu_{ij}| \leq \frac12$ với $1 \leq j < i \leq n$;
2. ta có $|\hat b_i|^2 \geq \bigl(\frac34 - \mu_{i,i-1}^2\bigr)|\hat b_{i-1}|^2$ với $2 \leq i \leq n$.
:::

Khi đổi chỗ $b_{i-1}$ và $b_i$, số $|\hat b_{i-1}|^2$ trở thành $|\hat b_i|^2 + \mu_{i,i-1}^2|\hat b_{i-1}|^2$. Vậy điều kiện 2 nói rằng không bước đổi chỗ nào làm $|\hat b_{i-1}|^2$ nhỏ hơn $\frac34$ giá trị của nó.

::: algorithm alg:dgeo-lll (Rút gọn LLL)
Đầu vào: một cơ sở $b_1, \dots, b_n$. Đầu ra: một cơ sở rút gọn LLL của cùng dàn đó. Bắt đầu với $k = 2$. Chừng nào còn $k \leq n$, thực hiện một lượt:

1. Với $j = k - 1, \dots, 1$, thay $b_k$ bằng $b_k - tb_j$, trong đó $t$ là một số nguyên gần $\mu_{kj}$ nhất.
2. Nếu điều kiện 2 đúng với $i = k$, thay $k$ bằng $k + 1$. Nếu không, đổi chỗ $b_{k-1}$ và $b_k$, rồi thay $k$ bằng $\max(k - 1, 2)$.

Trong chương trình, các chỉ số bắt đầu từ $0$. Hàm `Gram` cho $\mu_{ij}$ và $|\hat b_i|^2$ dưới dạng thương của các số nguyên, và hàm `lovasz` kiểm tra điều kiện 2.

```go file=examples/T8/lattices/lattices.go region=lll
// LLL replaces the rows of b by an LLL-reduced basis of the same lattice.
// It returns the number of exchanges and the number of passes.
func LLL(b [][]*big.Int) (swaps, passes int) {
    for k := 1; k < len(b); passes++ {
        for j := k - 1; j >= 0; j-- {
            d, l := Gram(b)
            subtract(b[k], nearest(l[k][j], d[j+1]), b[j])
        }
        if d, l := Gram(b); lovasz(d, l, k) {
            k++
            continue
        }
        b[k-1], b[k] = b[k], b[k-1]
        swaps++
        k = max(k-1, 1)
    }
    return swaps, passes
}
```
:::

::: theorem thm:dgeo-lll (Thuật toán LLL) {lean="none: Mathlib has no lattice reduction"}
1. Nếu $b_1, \dots, b_n$ là một cơ sở rút gọn LLL thì
$$ |b_1| \leq 2^{(n-1)/2}\lambda_1 , \qquad |b_1| \leq 2^{(n-1)/4}\operatorname{covol}(\Lambda)^{1/n} . $$ {#eq:dgeo-lll-bounds}
2. Cho đầu vào là các vectơ trong $\mathbb{Z}^d$ với $|b_i|^2 \leq B$ với mọi $i$, trong đó $B \geq 1$. Khi đó @alg:dgeo-lll dừng với một cơ sở rút gọn LLL. Nó thực hiện không quá $\frac{n(n-1)}2 \cdot \frac{\log B}{\log(4/3)}$ bước đổi chỗ. Với $S$ bước đổi chỗ, nó thực hiện không quá $2S + n - 1$ lượt.
:::

::: proof
1\. Theo hai điều kiện, $|\hat b_i|^2 \geq (\frac34 - \frac14)|\hat b_{i-1}|^2$. Vậy
$$ |b_1|^2 = |\hat b_1|^2 \leq 2^{i-1}|\hat b_i|^2 \qquad (i = 1, \dots, n) . $$ {#eq:dgeo-lll-chain}
Cho $x = t_1b_1 + \dots + t_kb_k$ là một vectơ của $\Lambda$ với $t_k \neq 0$. Thành phần của nó theo hướng $\hat b_k$ là $t_k\hat b_k$, và $t_k$ là một số nguyên. Vậy $|x| \geq |\hat b_k| \geq 2^{-(n-1)/2}|b_1|$. Đây là cận thứ nhất. Nhân @eq:dgeo-lll-chain với mọi $i$, ta được $|b_1|^{2n} \leq 2^{n(n-1)/2}\operatorname{covol}(\Lambda)^2$, và điều này cho cận thứ hai.

2\. Mỗi bước không làm thay đổi dàn, và khi bắt đầu mỗi lượt, $b_1, \dots, b_{k-1}$ là một cơ sở rút gọn LLL. Vậy nếu thuật toán dừng thì cơ sở đã rút gọn.

Với $1 \leq i \leq n$, cho $d_i$ là định thức của ma trận gồm mọi $b_j \cdot b_l$ với $j, l \leq i$. Nó là một số nguyên, và $d_i = |\hat b_1|^2 \cdots |\hat b_i|^2 > 0$. Vậy $d_i \geq 1$. Bước 1 không làm thay đổi $\hat b_i$ nào, nên cũng không làm thay đổi $d_i$ nào. Khi đổi chỗ $b_{k-1}$ và $b_k$, mọi $d_i$ với $i \neq k - 1$ không đổi, vì các vectơ $b_1, \dots, b_i$ sinh ra cùng một dàn như trước. Bước này nhân $d_{k-1}$ với thương của giá trị mới và giá trị cũ của $|\hat b_{k-1}|^2$. Thương này nhỏ hơn $\frac34$ vì điều kiện 2 không đúng. Đặt $D = d_1 \cdots d_{n-1}$. Lúc đầu $d_i \leq B^i$, vì $|\hat b_j| \leq |b_j|$. Vậy $D \leq B^{n(n-1)/2}$. Sau $S$ bước đổi chỗ, $1 \leq D \leq (\frac34)^SB^{n(n-1)/2}$, và đây là cận cho $S$.

Một lượt không có bước đổi chỗ tăng $k$ thêm $1$, và một bước đổi chỗ giảm $k$ không quá $1$. Vì $k$ đi từ $2$ đến $n + 1$, có không quá $S + n - 1$ lượt không có bước đổi chỗ.
:::

::: example ex:dgeo-lll-plane (Một cơ sở trong mặt phẳng)
Cho $b_1 = (11, 2)$ và $b_2 = (15, 4)$, với đối thể tích $14$. Trong lượt thứ nhất $\mu_{21} = \frac{173}{125}$, nên $b_2$ trở thành $(4, 2)$, và có một bước đổi chỗ. Trong lượt thứ hai $\mu_{21} = \frac{48}{20}$, nên $(11, 2)$ trở thành $(3, -2)$, và có một bước đổi chỗ nữa. Trong lượt thứ ba $\mu_{21} = \frac8{13}$, nên $(4, 2)$ trở thành $(1, 4)$. Cơ sở rút gọn là $(3, -2), (1, 4)$ (@fig:dgeo-lll).
:::

::: figure fig:dgeo-lll {fig=t8-dgeo-lll width=0.98}
Các cơ sở của @ex:dgeo-lll-plane lúc đầu, sau hai lượt và lúc cuối. Các hình bình hành có cùng diện tích $14$.
:::

## Hai cách dùng

::: proposition prop:dgeo-lll-denominator (Một mẫu số chung nhờ LLL) {lean="none: Mathlib has no lattice reduction"}
Cho $\alpha \in \mathbb{R}^n$ và $0 < \varepsilon < 1$, và đặt $\delta = 2^{-n(n+1)/4}\varepsilon^{n+1}$. Cho $\Lambda$ là dàn gồm mọi $(\delta q, q\alpha - p)$ với $q \in \mathbb{Z}$ và $p \in \mathbb{Z}^n$. Vectơ đầu tiên của một cơ sở rút gọn LLL của $\Lambda$ có $1 \leq |q| \leq 2^{n(n+1)/4}\varepsilon^{-n}$ và $|q\alpha_i - p_i| \leq \varepsilon$ với mọi $i$.
:::

::: proof
Dàn này có hạng $n + 1$ và đối thể tích $\delta$. Theo @eq:dgeo-lll-bounds, vectơ này có độ dài không quá $2^{n/4}\delta^{1/(n+1)} = \varepsilon$. Vậy mọi sai số không quá $\varepsilon$, và $|q| \leq \varepsilon/\delta$. Nếu $q = 0$ thì $|p_i| \leq \varepsilon < 1$ với mọi $i$. Khi đó vectơ này bằng $0$, và ta có một mâu thuẫn.
:::

Định lý Dirichlet cho $q \leq \varepsilon^{-n}$. LLL mất thừa số $2^{n(n+1)/4}$, nhưng nó không cần phép tìm nào. Để có các số nguyên chính xác, ta nhân với một số lớn rồi làm tròn.

::: example ex:dgeo-lll-4109 (Ba căn bậc hai)
Lấy hàng $(1, 14142136, 17320508, 22360680)$ với $\sqrt2, \sqrt3, \sqrt5$ nhân $10^7$, và các hàng $10^7e_2, 10^7e_3, 10^7e_4$. Sau $23$ bước đổi chỗ và $41$ lượt, vectơ đầu tiên là $-(4109, 36824, -32628, 34120)$. Vậy $q = 4109$. Các số nguyên gần $q\sqrt2, q\sqrt3, q\sqrt5$ nhất là $5811, 7117, 9188$, với các sai số dưới $0.0036$.
:::

Cách dùng thứ hai là tìm một hệ thức nguyên. Cho $x_1, \dots, x_n$ là các số thực. Các hàng $(e_i, \lfloor 10^sx_i \rceil)$ sinh ra một dàn trong $\mathbb{Z}^{n+1}$, trong đó $\lfloor y \rceil$ là một số nguyên gần $y$ nhất. Một vectơ của dàn này có dạng $(a, \sum a_i\lfloor 10^sx_i \rceil)$. Nếu nó ngắn thì $a_1x_1 + \dots + a_nx_n$ gần $0$.

::: example ex:dgeo-lll-polynomial (Một đa thức từ sáu chữ số thập phân)
Số $x = 3.146264$ có gần một nghiệm của một đa thức bậc $4$ với các hệ số nhỏ không? Lấy $x_i = x^i$ với $i = 0, \dots, 4$ và $s = 6$. Vectơ đầu tiên của cơ sở rút gọn là $(1, 0, -10, 0, 1, -21)$. Vậy $x^4 - 10x^2 + 1$ xấp xỉ $-21 \cdot 10^{-6}$. Đây là một phỏng đoán chứ không phải một chứng minh. Số $\sqrt2 + \sqrt3 = 3.1462643\ldots$ là một nghiệm. Thật vậy, bình phương của nó là $5 + 2\sqrt6$, và $(x^2 - 5)^2 = 24$ là phương trình $x^4 - 10x^2 + 1 = 0$.
:::

::: pitfall pit:dgeo-lll-guess (Một vectơ ngắn không chứng minh điều gì về các số)
Thuật toán cho một câu trả lời với mọi đầu vào, kể cả với các số không có hệ thức nào. Theo định lý Minkowski, có một vectơ có độ lớn khoảng $(10^s|x|)^{1/n}$ với $x = (x_1, \dots, x_n)$. Trong @ex:dgeo-lll-polynomial, độ lớn này khoảng $40$, còn vectơ tìm được có độ dài $23.3\ldots$, nên sáu chữ số thập phân nói lên rất ít. Một hệ thức chỉ đáng tin nếu vectơ ngắn hơn nhiều, và ngay cả khi đó nó vẫn cần một chứng minh.
:::

::: check chk:dgeo-lll
1. Cơ sở $(2, 0), (1, 1)$ có là cơ sở rút gọn LLL không?
2. Với $n = 2$, @thm:dgeo-lll cho phép thừa số nào giữa $|b_1|$ và $\lambda_1$?
3. Trong dàn dùng để tìm hệ thức, $n$ tọa độ đầu tiên của một vectơ cho biết điều gì?
:::
