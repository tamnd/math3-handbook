---
title: "Các đường cong có bội"
source: content/G7-algebraic-varieties/06-plane-curves/02-pcrv-curves.md
source_hash: "6388df55"
translator: agent
reviewed_by: ""
---


## Một đường conic trở thành một đường thẳng

Các đường cong $x(x - tz) = 0$ trong $\mathbb{P}^2$ là các cặp đường thẳng với $t \ne 0$. Với $t = 0$ hai đường thẳng trùng nhau, và tập $V(x^2)$ đã quên rằng nó từng là một đường conic. Vì vậy ta không định nghĩa một đường cong như một tập hợp. Ta định nghĩa nó như một phương trình.

Ta viết $[x : y : z]$ cho các điểm của $\mathbb{P}^2$ và $S = k[x, y, z]$. Mặt phẳng afin là phần $z \ne 0$, với $(x, y) = [x : y : 1]$, và $z = 0$ là đường thẳng ở vô cực. Vậy $z$ đóng vai trò của biến $x_0$ trong Chương 2.

::: definition def:pcrv-curve (Đường cong phẳng đại số)
Cho $d \ge 1$. Một **đường cong phẳng đại số** bậc $d$ là một dạng khác không $F \in S_d$ sai khác một nhân tử hằng: $F$ và $cF$ với $c \ne 0$ trong $k$ là cùng một đường cong. Các *điểm* của nó là các điểm của $V(F) \subseteq \mathbb{P}^2$. Cho $F = cF_1^{e_1} \cdots F_r^{e_r}$ với các dạng bất khả quy $F_i$, không có hai dạng nào tỉ lệ với nhau. Các đường cong $F_i$ là các *thành phần* của đường cong, và $e_i$ là *bội của thành phần* $F_i$. Nếu $e_i \ge 2$, ta gọi $F_i$ là một *thành phần bội* và cũng gọi là một nhân tử bội.
:::

::: lean def:pcrv-curve
:::

Ta nói “đường cong $F$” hoặc “đường cong $y^2z = x^3$”. Một phương trình afin $f(x, y) = 0$ với $f$ khác hằng thay cho đường cong cho bởi dạng thuần nhất hóa $f^{\mathrm{h}}$. Theo chiều ngược lại $f(x, y) = F(x, y, 1)$ là khử thuần nhất hóa. Nó chỉ làm mất các nhân tử $z$ của $F$ (@lem:pvar-homogenization). Một đường cong bậc $1$, $2$, $3$, $4$ là một đường thẳng, một đường conic, một đường bậc ba, một đường bậc bốn.

Khi nào tập $V(F)$ xác định đường cong? Theo @prop:avar-hypersurface, áp dụng trong $\mathbb{A}^3$ cho nón afin, iđêan của $V(F)$ là
$$ I(V(F)) = (F_1F_2 \cdots F_r) . $$ {#eq:pcrv-ideal}
Vậy một đường cong không có nhân tử bội được xác định bởi các điểm của nó, và $V(F)$ có các thành phần $V(F_1), \dots, V(F_r)$. Mỗi thành phần có số chiều $1$ (@thm:vdim-hypersurface).

::: proposition prop:pcrv-finite-singular (Có ít điểm kỳ dị) {lean="none: Mathlib has no finiteness of the common zeros of two coprime plane curves, which needs resultants or Bezout's theorem"}
Cho $F$ là một đường cong không có nhân tử bội. Khi đó $V(F)$ chỉ có hữu hạn điểm kỳ dị.
:::

::: proof
Các điểm trơn của đa tạp $V(F)$ là một tập mở và trù mật (@thm:tspc-smooth-dense). Vậy $\operatorname{Sing} V(F)$ là đóng và không chứa thành phần nào. Giao của nó với một thành phần là một tập con đóng thực sự của một đường cong bất khả quy. Một tập như vậy có số chiều nhiều nhất là $0$ và là hữu hạn.
:::

## Không gian của mọi đường cong bậc d

Có $\binom{d + 2}{2}$ đơn thức $x^iy^jz^l$ với $i + j + l = d$. Vì vậy các hệ số của $F$ là các tọa độ của một điểm trong một không gian xạ ảnh có số chiều
$$ \binom{d + 2}{2} - 1 = \frac{d(d + 3)}{2} . $$ {#eq:pcrv-dimension}
Các đường thẳng lập thành một $\mathbb{P}^2$, các đường conic một $\mathbb{P}^5$, các đường bậc ba một $\mathbb{P}^9$.

Chẳng hạn, cho $\operatorname{char} k \ne 2$. Một đường conic là một ma trận đối xứng khác không $A$ cỡ $3$ sai khác một nhân tử, và theo @thm:pvar-quadrics nó bất khả quy khi và chỉ khi $\det A \ne 0$. Các đường conic còn lại lập thành một siêu mặt bậc ba trong $\mathbb{P}^5$.

Một đường thẳng $L$ được cho bởi một dạng tuyến tính, và hạn chế của $F$ trên $L$ là một dạng hai biến bậc $d$ hoặc là $0$. Nếu nó khác $0$ thì nó có đúng $d$ không điểm khi ta đếm mỗi nhân tử tuyến tính (@prop:pvar-line-hypersurface).

::: check chk:pcrv-curves
1. Tìm các thành phần và bội của chúng cho đường cong $x^2y^2z - x^2z^3$, trong đó $\operatorname{char} k \ne 2$. Câu trả lời thay đổi thế nào trong đặc số $2$?
2. Không gian xạ ảnh của các đường cong bậc $5$ có số chiều bao nhiêu?
3. Đường cong $x^3 + y^3 = 3xy$ có những điểm nào ở vô cực với $k = \mathbb{C}$?
:::
