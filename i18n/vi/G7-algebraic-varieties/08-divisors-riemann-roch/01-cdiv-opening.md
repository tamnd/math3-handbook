---
title: "Không điểm và cực điểm"
source: content/G7-algebraic-varieties/08-divisors-riemann-roch/01-cdiv-opening.md
source_hash: "d4bce05a"
translator: agent
reviewed_by: ""
---

## Hàm trên đường thẳng

Cho $t$ là tọa độ của $\mathbb{A}^1 \subseteq \mathbb{P}^1$, và cho $f \in k(t)$ là một hàm hữu tỉ khác không. Trên trường đóng đại số $k$, hàm này là một hằng số nhân với một tích các nhân tử $(t - a)^{n_a}$ với các số nguyên $n_a$. Ta gọi $n_a$ là cấp của $f$ tại điểm $a$. Nếu $n_a > 0$ thì $f$ có một không điểm cấp $n_a$ tại $a$. Nếu $n_a < 0$ thì nó có một cực điểm cấp $-n_a$. Tại điểm $\infty = [1 : 0]$ ta dùng tọa độ $u = 1/t$. Vì $t - a = u^{-1}(1 - au)$, cấp của $f$ tại $\infty$ là $-\sum_a n_a$.

Vậy các cấp tại mọi điểm của $\mathbb{P}^1$ có tổng bằng $0$: một hàm hữu tỉ có số không điểm bằng số cực điểm, khi mỗi điểm được đếm theo cấp của nó. Với hàm trong @fig:cdiv-opening, điểm $\infty$ cần cho sự cân bằng này.

Không có gì khác ràng buộc các cấp. Chọn hữu hạn điểm của $\mathbb{P}^1$, và chọn cho chúng các số nguyên có tổng bằng $0$. Khi đó tích các $(t - a)^{n_a}$ lấy trên các điểm $a \ne \infty$ đã chọn có đúng các cấp này, kể cả tại $\infty$. Hai hàm có cùng các cấp thì có thương với cấp $0$ ở mọi nơi. Thương này là một hằng số.

| Hàm | Không điểm | Cực điểm | Tổng các cấp |
| --- | --- | --- | --- |
| $t$ | $0$ | $\infty$ | $1 - 1$ |
| $1/(t^2 - t)$ | $\infty$ hai lần | $0$ và $1$ | $2 - 1 - 1$ |
| $t^2(t - 2)/(t - 1)$ | $0$ hai lần, $2$ | $1$, $\infty$ hai lần | $2 + 1 - 1 - 2$ |

## Hàm trên một đường bậc ba

Bây giờ cho $\operatorname{char} k \ne 2$, và cho $C \subseteq \mathbb{P}^2$ là bao đóng xạ ảnh của đường cong $y^2 = x^3 - x$. Phương trình của nó là $y^2z = x^3 - xz^2$. Nó có đúng một điểm với $z = 0$, đó là $O = [0 : 1 : 0]$. Các điểm còn lại lập thành đường cong afin $U = C \setminus \{ O \}$. Ta tìm một hàm trên $C$ có đúng một cực điểm, tại $O$, với cấp $1$.

*Các cấp tại $O$.* Trong mảnh afin $y = 1$ đường cong có phương trình $z = x^3 - xz^2$. Để tránh nhầm lẫn, ta viết $w$ thay cho $x/y$ và $v$ thay cho $z/y$. Khi đó
$$ v \, (1 + wv) = w^3 . $$ {#eq:cdiv-cubic-infinity}
Điểm $O$ là $w = v = 0$, và $1 + wv$ khác $0$ tại đó. Vậy $v$ bằng $w^3$ nhân với một hàm không có không điểm hay cực điểm tại $O$. Hàm $w$ là một tọa độ của đường cong gần $O$, giống như $u$ trên đường thẳng gần $\infty$. Do đó $v$ có một không điểm cấp $3$, và các hàm
$$ x = \frac{w}{v} , \qquad y = \frac{1}{v} $$ {#eq:cdiv-cubic-orders}
có cực điểm cấp $2$ và $3$ tại $O$.

*Mọi hàm chỉ có cực điểm tại $O$.* Một hàm chính quy trên $U$ nằm trong vành tọa độ $k[U] = k[x, y]/(y^2 - x^3 + x)$ (@thm:mrat-affine-regular). Ở đó ta có thể thay $y^2$ bằng $x^3 - x$. Vậy mỗi hàm như thế có dạng $P(x) + yQ(x)$ với các đa thức $P$ và $Q$. Nếu $P$ có bậc $a$ thì $P(x)$ có một cực điểm cấp chẵn $2a$ tại $O$. Nếu $Q$ có bậc $b$ thì $yQ(x)$ có một cực điểm cấp lẻ $2b + 3$. Hai cấp này khác nhau, nên các số hạng không thể triệt tiêu nhau. Hàm có một cực điểm với cấp là số lớn hơn trong hai cấp. Số này không bao giờ là $1$.

Vậy không có hàm nào trên $C$ có một cực điểm cấp $1$ tại $O$ và không có cực điểm nào khác. Trong Mục 8.3 ta cũng suy ra điều này cho mọi điểm khác của $C$.

## Điều gì quyết định?

Ta so sánh ba đường cong trong @fig:cdiv-gaps.

::: figure fig:cdiv-gaps {fig=g7-cdiv-gaps width=0.95}
Các cấp của cực điểm tại điểm ở vô cực, lấy trên những hàm không có cực điểm nào khác. Trên đường thẳng, mọi số $n = 0, 1, 2, \dots$ đều xuất hiện. Trên $y^2 = x^3 - x$ thiếu cấp $1$. Trên $y^2 = x^5 - 1$ thiếu các cấp $1$ và $3$, nếu $\operatorname{char} k \ne 2, 5$.
:::

Trên $y^2 = x^5 - 1$ các hàm $x$ và $y$ có cực điểm cấp $2$ và $5$ tại điểm duy nhất ở vô cực, và lập luận trên cho các cấp bị thiếu là $1$ và $3$. Ta sẽ thấy rằng *số* các cấp bị thiếu không phụ thuộc vào điểm. Đó là một con số gắn với đường cong, và ta gọi nó là giống. Con số này là $0$ với đường thẳng, $1$ với đường bậc ba, và $2$ với đường cong thứ ba.

Đôi lời về hình vẽ. Các điểm thực của $y^2 = x^3 - x$ tạo thành một ôvan và một nhánh. Hình vẽ này cho thấy rõ các tiếp tuyến và cát tuyến. Nhưng nó chỉ cho thấy một phần nhỏ các điểm trên $\mathbb{C}$, và hoàn toàn không cho thấy gì trên $\overline{\mathbb{F}}_p$. Khi đếm các không điểm của một hàm, ta đếm các điểm có tọa độ trong $k$.

::: check chk:cdiv-opening
1. Tìm cấp của $(t^3 - 1)/t^5$ tại mọi điểm của $\mathbb{P}^1$ với $k = \mathbb{C}$, và với một trường $k$ có đặc số $3$.
2. Hàm nào có không điểm cấp $1$ tại $0$ và $1$, có một cực điểm cấp $2$ tại $2$, và không có không điểm hay cực điểm nào khác trên $\mathbb{P}^1$?
3. Các hàm $x^2$, $xy$ và $x^3 - y^2$ có cấp bằng bao nhiêu tại điểm $O$ của $y^2 = x^3 - x$?
:::
