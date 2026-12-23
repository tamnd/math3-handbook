---
title: "Thuật toán Sudan"
source: content/D5-coding-theory/13-list-decoding/04-ldec-sudan.md
source_hash: "c5eba1ab"
translator: agent
reviewed_by: ""
---

Thuật toán Berlekamp-Welch tìm $E$ và $N$ sao cho $N(\alpha_i) = y_i E(\alpha_i)$ với mọi $i$ (@eq:bwd-welch). Đặt $Q(x, y) = N(x) - yE(x)$. Đây là một đa thức hai biến bằng 0 tại mọi điểm nhận được $(\alpha_i, y_i)$. Thông điệp cho một nhân tử: $N = fE$ cho $Q = -E \cdot (y - f)$. Nhưng $Q$ có bậc 1 theo $y$, nên nó chỉ có thể chứa một thông điệp. Để tìm nhiều thông điệp, ta cho phép thêm các lũy thừa của $y$.

Ta cần bậc của $Q(x, f(x))$. Nếu $\deg f < k$ thì đơn thức $x^i y^j$ trở thành một đa thức bậc không quá $i + (k - 1)j$. Trong @fig:ldec-monomials, số này không quá 12.

::: definition def:ldec-weighted-degree (Bậc có trọng số)
Cho $k \ge 2$. **Bậc có trọng số** $(1, k - 1)$ của đơn thức $x^i y^j$ là $i + (k - 1)j$. Bậc có trọng số $(1, k - 1)$ của một đa thức $Q(x, y) \ne 0$ là bậc có trọng số lớn nhất của một đơn thức trong $Q$. Ta viết $N_k(D)$ cho số các đơn thức có bậc có trọng số không quá $D$.
:::

::: lean def:ldec-weighted-degree
:::

::: figure fig:ldec-monomials {fig=d5-ldec-monomials width=0.72}
Các đơn thức $x^i y^j$ với $i + 3j \le 12$, khi $k = 4$. Có $N_4(12) = 35$ đơn thức như vậy. Số này lớn hơn 32, nên với $\operatorname{RS}_{32}[32, 4]$ luôn có một đa thức $Q$ gồm các đơn thức này.
:::

::: proposition prop:ldec-interpolation (Nội suy hai biến)
Cho $k \ge 2$ và $D \ge 0$, và đặt $\ell = \lfloor D/(k - 1) \rfloor$.

1. Ta có
$$ N_k(D) = (\ell + 1)(D + 1) - \frac{(k - 1)\ell(\ell + 1)}{2} > \frac{(D + 1)^2}{2(k - 1)} . $$ {#eq:ldec-count}
2. Nếu $N_k(D) > n$ thì với mọi $y \in \mathbb{F}_q^n$ có một đa thức $Q \ne 0$ có bậc có trọng số không quá $D$ sao cho $Q(\alpha_i, y_i) = 0$ với $1 \le i \le n$.
:::

::: proof
Với phần 1, đặt $a = k - 1$. Với mỗi $j$ mà $0 \le j \le \ell$, có $D + 1 - aj$ giá trị của $i$, và tổng theo $j$ chính là công thức trên. Viết $D + 1 = a\ell + s$ với $1 \le s \le a$. Khai triển ra, ta được $2a N_k(D) - (D + 1)^2 = a^2 \ell + 2as - s^2$. Số này dương vì $s^2 \le as$.

Với phần 2, các ẩn là $N_k(D)$ hệ số của $Q$. Mỗi điều kiện $Q(\alpha_i, y_i) = 0$ là một phương trình tuyến tính không có hạng tử tự do. Ánh xạ tuyến tính từ các hệ số tới $n$ giá trị có hạng không quá $n$. Theo @thm:rank-nullity-maps, hạt nhân của nó có số chiều ít nhất $N_k(D) - n > 0$.
:::

::: lean prop:ldec-interpolation
:::

::: proposition prop:ldec-divides (Nhiều vị trí trùng khớp cho một nhân tử)
Cho $k \ge 2$, và cho $Q \ne 0$ có bậc có trọng số không quá $D$ và $Q(\alpha_i, y_i) = 0$ với mọi $i$. Nếu $\deg f < k$ và $f(\alpha_i) = y_i$ với hơn $D$ chỉ số $i$ thì $y - f(x)$ là ước của $Q(x, y)$.
:::

::: proof
Đa thức $g(x) = Q(x, f(x))$ có bậc không quá $D$, hoặc bằng 0. Với mỗi chỉ số mà $f(\alpha_i) = y_i$, ta có $g(\alpha_i) = Q(\alpha_i, y_i) = 0$. Vậy $g$ có hơn $D$ nghiệm phân biệt. Theo @thm:pring-roots, $g = 0$.

Xem $Q$ là một đa thức theo $y$ với hệ số trong vành $\mathbb{F}_q[x]$. Đa thức $y - f$ là monic theo $y$, nên @thm:pring-division cho $Q = (y - f)P + g_0$ với $g_0 \in \mathbb{F}_q[x]$. Thay $y = f(x)$. Khi đó $g_0 = Q(x, f(x)) = 0$.
:::

::: lean prop:ldec-divides
:::

::: definition def:ldec-sudan (Thuật toán Sudan)
Cho $2 \le k \le n$, và cho $D$ là số nhỏ nhất với $N_k(D) > n$. **Thuật toán Sudan** cho $\operatorname{RS}_q[n, k]$ là @alg:ldec-sudan.
:::

::: lean def:ldec-sudan
:::

::: algorithm alg:ldec-sudan (Sudan)
1. đầu vào: các điểm phân biệt $\alpha_1, \dots, \alpha_n$, một số chiều $k \ge 2$ và một từ $y$
2. $D \leftarrow$ số nhỏ nhất với $N_k(D) > n$
3. tìm $Q \ne 0$ có bậc có trọng số không quá $D$ với $Q(\alpha_i, y_i) = 0$ với mọi $i$, bằng phép khử Gauss
4. tìm mọi $f$ với $\deg f < k$ sao cho $y - f(x)$ là ước của $Q$ (Mục 13.7)
5. đầu ra: các $f$ đó mà $f(\alpha_i) = y_i$ với ít nhất $D + 1$ chỉ số $i$
:::

::: theorem thm:ldec-sudan (Sudan)
Cho $2 \le k \le n$, và cho $D$ như trong @def:ldec-sudan. Với mọi $y$, thuật toán Sudan trả về đúng các đa thức $f$ bậc nhỏ hơn $k$ mà $f(\alpha_i) \ne y_i$ với nhiều nhất $n - D - 1$ chỉ số $i$. Có nhiều nhất $D/(k - 1)$ đa thức như vậy. Bán kính thỏa mãn
$$ n - D - 1 \ge n - \bigl\lceil \sqrt{2n(k - 1)} \, \bigr\rceil . $$ {#eq:ldec-sudan-radius}
:::

::: proof
Theo @prop:ldec-interpolation, có một đa thức $Q$ như vậy. Cho $f$ khác $y$ tại nhiều nhất $n - D - 1$ vị trí. Khi đó nó trùng khớp tại ít nhất $D + 1$ vị trí, và @prop:ldec-divides nói rằng bước 4 tìm ra nó. Bước 5 giữ lại nó và loại bỏ mọi đa thức khác.

Nếu $y - f_1, \dots, y - f_m$ là ước của $Q$ với các $f_i$ phân biệt thì các $f_i$ là $m$ nghiệm của $Q$, xem như một đa thức theo $y$ trên miền nguyên $\mathbb{F}_q[x]$. Theo @thm:pring-roots, $m \le \deg_y Q \le D/(k - 1)$.

Về bán kính, cho $D \ge 1$. Theo cách chọn $D$, ta có $N_k(D - 1) \le n$, và @eq:ldec-count cho $D^2 < 2(k - 1)n$. Vậy $D < \sqrt{2n(k - 1)}$, và $D + 1 \le \lceil \sqrt{2n(k - 1)} \, \rceil$ vì $D$ là số nguyên. Với $D = 0$, bất đẳng thức cuối cũng đúng.
:::

::: lean thm:ldec-sudan
:::

::: example ex:ldec-sudan-hand (Hai từ mã cho một từ)
Lấy $\operatorname{RS}_5[5, 2]$ với các điểm $0, 1, 2, 3, 4$. Mã này có $d = 4$ và sửa được một lỗi. Ta nhận được $y = (0, 1, 2, 2, 1)$. Với $D = 2$ có 6 đơn thức $1, x, y, x^2, xy, y^2$, và $6 > 5$. Một đa thức bằng 0 tại năm điểm $(0, 0), (1, 1), (2, 2), (3, 2), (4, 1)$ là
$$ Q = y^2 - x^2 = (y - x)(y + x) . $$
Các nhân tử cho $f_1 = x$ và $f_2 = -x$. Mỗi đa thức này trùng với $y$ tại $D + 1 = 3$ vị trí. Vậy nếu có hai lỗi thì thông điệp là $x$ hoặc $-x$, và $y$ không cho biết là đa thức nào.
:::

@fig:ldec-sudan cho thấy một từ khác có hai câu trả lời.

::: figure fig:ldec-sudan {fig=d5-ldec-sudan width=0.75}
Một từ của $\operatorname{RS}_{13}[13, 2]$ và các không điểm của $Q = 3(y - 2x - 1)(y + x - 1)(y - 4x^2 - 12x - 11)$. Mỗi đường thẳng $y = 2x + 1$ và $y = 1 - x$ đi qua năm điểm nhận được. Nhân tử cuối đi qua bốn điểm còn lại.
:::

Ở đây $D = 4$, và bán kính là $13 - 5 = 8$, so với 5 của giải mã duy nhất. Nhân tử thứ ba của $Q$ không cho câu trả lời nào, vì $\deg f = 2$ và $k = 2$.

## Khi nào nó sửa được nhiều hơn

Thuật toán Sudan không bao giờ kém hơn thuật toán của Chương 8. Đặt $D' = \lfloor (n + k - 1)/2 \rfloor$. Chỉ riêng các đơn thức với $j \le 1$ đã đủ cho $N_k(D') \ge 2(D' + 1) - (k - 1) > n$. Vậy $D \le D'$, và bán kính ít nhất bằng $n - D' - 1 = \lfloor (n - k)/2 \rfloor$.

Khi $n \to \infty$ và $k/n \to R > 0$, ta chỉ dùng các đơn thức với $j \le \ell$ cho một $\ell \ge 1$ cố định. Số các đơn thức này ít nhất bằng $(\ell + 1)(D + 1) - (k - 1)\ell(\ell + 1)/2$. Nó lớn hơn $n$ khi $D/n$ gần $1/(\ell + 1) + \ell R/2$. Vậy tỉ lệ lỗi dần tới
$$ \max_{\ell \ge 1} \Bigl( \frac{\ell}{\ell + 1} - \frac{\ell R}{2} \Bigr) , $$ {#eq:ldec-sudan-rate}
trong đó $\ell = 1$ cho $(1 - R)/2$. Với $\ell \ge 2$, số hạng ứng với $\ell$ vượt quá $(1 - R)/2$ khi và chỉ khi $R < 1/(\ell + 1)$. Vậy với các mã dài, thuật toán Sudan sửa được nhiều hơn một nửa khoảng cách khi và chỉ khi $R < 1/3$. Ước lượng @eq:ldec-sudan-radius cho tỉ lệ $1 - \sqrt{2R}$. Nó chỉ cho thấy một sự cải thiện khi $R < 3 - 2\sqrt{2} \approx 0.17$.

::: check chk:ldec-sudan
1. Tính $N_3(4)$. Khi $k = 3$, độ dài mã $n$ lớn nhất mà $D = 4$ là đủ là bao nhiêu?
2. Trong @ex:ldec-sudan-hand, cho $y = (0, 1, 2, 3, 4)$. Chứng minh rằng $Q = (y - x) \cdot x$ là một kết quả có thể có của bước 3. Thuật toán trả về những $f$ nào?
3. Chứng minh của @prop:ldec-divides dùng việc các điểm $\alpha_i$ phân biệt. Dùng ở đâu?
:::
