---
title: "Thuật toán Berlekamp-Welch"
source: content/D5-coding-theory/08-berlekamp-welch/02-bwd-welch.md
source_hash: "8249637f"
translator: agent
reviewed_by: ""
---

Trong mục này, mã là $\operatorname{RS}_q[n, k]$ với các điểm $\alpha_1, \dots, \alpha_n$, và các chữ cái được đánh số từ 1 đến $n$. Từ được gửi là $c_i = f(\alpha_i)$ với $\deg f < k$, và từ nhận được là $y$.

Giả sử một đa thức $E \ne 0$ bằng không tại mọi điểm sai. Khi đó $y_i E(\alpha_i) = f(\alpha_i) E(\alpha_i)$ với mọi $i$: tại một điểm đúng thì $y_i = f(\alpha_i)$, còn tại một điểm sai thì cả hai vế đều bằng 0. Tích $fE$ có bậc hai theo các hệ số chưa biết. Ta đặt cho nó một tên mới là $N$ và quên đi rằng nó là một tích. Khi đó các phương trình trở thành tuyến tính.

**Thuật toán Berlekamp-Welch** giải các phương trình này. Nó tìm các đa thức $E$ và $N$ trên $\mathbb{F}_q$ sao cho
$$ N(\alpha_i) = y_i E(\alpha_i) \quad (1 \le i \le n), \qquad E \text{ monic bậc } t, \quad \deg N < t + k . $$ {#eq:bwd-welch}
Đây là $n$ phương trình tuyến tính cho $t + k$ hệ số của $N$ và $t$ hệ số bậc thấp của $E$. Vì $2t + k \le n$, số phương trình ít nhất bằng số ẩn.

::: proposition prop:bwd-welch-solvable (Hệ có nghiệm)
Nếu $w \le t$ thì hệ @eq:bwd-welch có nghiệm.
:::

::: proof
Gọi $I$ là tập gồm $w$ vị trí sai. Lấy $E = x^{t-w} \prod_{i \in I} (x - \alpha_i)$ và $N = fE$. Khi đó $E$ monic bậc $t$, và $\deg N < k + t$. Các phương trình được thỏa mãn như đã thấy ở trên.
:::

::: lean prop:bwd-welch-solvable
:::

::: theorem thm:bwd-welch (Berlekamp và Welch)
Cho $1 \le k \le n$ và $t = \lfloor (n - k)/2 \rfloor$. Cho $\deg f < k$, và giả sử $y_i \ne f(\alpha_i)$ với nhiều nhất $t$ chỉ số $i$. Khi đó mọi nghiệm $(E, N)$ của @eq:bwd-welch đều thỏa mãn $N = fE$. Vậy $f = N/E$.
:::

::: proof
Đặt $P = N - fE$. Bậc của nó nhỏ hơn $t + k$. Tại mỗi điểm trong $n - w$ điểm đúng, ta có $P(\alpha_i) = y_i E(\alpha_i) - f(\alpha_i) E(\alpha_i) = 0$. Ta có $n - w \ge n - t \ge t + k$, vì $2t \le n - k$. Vậy $P$ có nhiều nghiệm hơn mức mà bậc của nó cho phép, và $P = 0$ theo @thm:pring-roots.
:::

::: lean thm:bwd-welch
:::

::: proposition prop:bwd-welch-locator (Các không điểm của E)
Cho $w \le t$, và gọi $I$ là tập các vị trí sai. Các nghiệm của @eq:bwd-welch là các cặp $(E, fE)$ với
$$ E = E_1 \prod_{i \in I} (x - \alpha_i) , \qquad E_1 \text{ monic bậc } t - w . $$
Vậy $E$ bằng không tại mọi điểm sai, và có $q^{t-w}$ nghiệm.
:::

::: proof
Cho $(E, N)$ là một nghiệm. Tại một điểm sai, $y_i E(\alpha_i) = N(\alpha_i) = f(\alpha_i) E(\alpha_i)$ với $y_i \ne f(\alpha_i)$, nên $E(\alpha_i) = 0$. Vậy $E$ chia hết cho tích (@thm:pring-roots), và thương là đa thức monic bậc $t - w$. Ngược lại, mỗi $E$ như vậy cho một nghiệm, như trong chứng minh của @prop:bwd-welch-solvable.
:::

::: lean prop:bwd-welch-locator
:::

Với $w = t$, nghiệm là duy nhất, và các không điểm của $E$ chính là các điểm sai (@fig:bwd-welch). Với $w < t$, nhân tử $E_1$ là tùy ý, nên một không điểm của $E$ không chứng tỏ rằng có lỗi ở đó.

::: figure fig:bwd-welch {fig=d5-bwd-welch width=0.95}
Từ của @fig:bwd-opening, với $f = x^2 + 5x + 3$. Đa thức $E = (x - 1)(x - 4)(x - 6)$ bằng 0 tại các điểm sai (tô bóng). Tại đó $f$ và $y$ khác nhau, nhưng các tích $yE$ và $fE$ bằng nhau ở mọi điểm.
:::

::: algorithm alg:bwd-welch (Berlekamp và Welch)
1. đầu vào: các điểm phân biệt $\alpha_1, \dots, \alpha_n$, một số chiều $k \ge 1$ và một từ $y$
2. $t \leftarrow \lfloor (n - k)/2 \rfloor$
3. giải @eq:bwd-welch bằng phép khử Gauss; nếu không có nghiệm, báo thất bại
4. chia $N$ cho $E$; nếu số dư khác 0 hoặc $\deg(N/E) \ge k$, báo thất bại
5. $c \leftarrow$ các giá trị của $N/E$; nếu $d(y, c) > t$, báo thất bại
6. đầu ra: $N/E$ và $c$
:::

::: lean alg:bwd-welch
:::

Các phép kiểm tra ở các bước 3, 4 và 5 có ý nghĩa khi $w > t$. Khi đó hệ có thể không có nghiệm, $E$ có thể không là ước của $N$, hoặc $N/E$ có thể thuộc về một từ mã khác. Nhờ các phép kiểm tra này, thuật toán là một bộ giải mã khoảng cách giới hạn. Thật vậy, nếu có một từ mã cách $y$ không quá $t$ thì định lý áp dụng được cho từ mã đó. Nghiệm nào của hệ cũng dùng được.

Phép khử Gauss cho $n$ phương trình cần $O(n^3)$ phép toán trong $\mathbb{F}_q$. Phương pháp này dùng được với mọi tập điểm, và nó không cần cấu trúc cyclic.

::: example ex:bwd-welch (Hai lỗi trên trường có bảy phần tử)
Lấy $\operatorname{RS}_7[6, 2]$ với các điểm $1, 3, 2, 6, 4, 5$. Chúng là các lũy thừa $3^0, \dots, 3^5$, và $t = 2$. Thông điệp $f = x + 2$ có từ mã $(3, 5, 4, 1, 6, 0)$. Ta nhận được $y = (3, 6, 4, 1, 2, 0)$. Viết $E = x^2 + E_1 x + E_0$ và $N = N_3 x^3 + N_2 x^2 + N_1 x + N_0$. Điểm 1 cho phương trình $N_0 + N_1 + N_2 + N_3 = 3(E_0 + E_1 + 1)$. Sáu phương trình có nghiệm $E = x^2 + 5$ và $N = x^3 + 2x^2 + 5x + 3$. Ở đây $E = (x - 3)(x - 4)$, nên chữ cái thứ hai và chữ cái thứ năm bị sai. Phép chia cho $N = (x + 2)E$.
:::

::: check chk:bwd-welch
1. Trong @ex:bwd-welch, hệ có bao nhiêu nghiệm nếu $y$ chính là từ mã?
2. Với $t = 0$, các đa thức $E$ và $N$ là gì?
3. Chứng minh của @thm:bwd-welch dùng giả thiết các điểm phân biệt ở đâu?
:::
