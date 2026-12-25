---
title: "Tiêu chuẩn Jacobi"
label: sec:rlr-jacobian
source: content/A7-commutative-algebra/11-regular-local-rings/07-rlr-jacobian.md
source_hash: "17d8a2e4"
translator: agent
reviewed_by: ""
---

## Dời điểm về gốc tọa độ

@lem:rlr-linear đọc chiều nhúng tại gốc tọa độ từ các phần tuyến tính. Tại một điểm khác, phần tuyến tính có được từ đạo hàm. Cho $P = k[x_1, \dots, x_n]$. Đạo hàm riêng $\partial f/\partial x_j$ là [[formal-derivative|đạo hàm hình thức]] của $f$, xem như một đa thức theo $x_j$ trên vành các đa thức của những biến còn lại. Nó tuân theo các quy tắc cho tổng và tích trong mọi đặc số, như trong A5, @prop:sepn-derivative-rules.

Với $f_1, \dots, f_m \in P$ và $a \in k^n$, gọi $J(a)$ là ma trận $m \times n$ trên $k$ có phần tử $(\partial f_i/\partial x_j)(a)$ ở hàng $i$ và cột $j$. Đó là ma trận Jacobi của $f_1, \dots, f_m$ tại $a$.

::: lemma lem:rlr-rank (Chiều nhúng từ đạo hàm)
Cho $k$ là một trường bất kỳ, $I = (f_1, \dots, f_m)$ là một iđêan của $P$, và $a \in k^n$ là một không điểm chung của các $f_i$. Đặt $\mathfrak{m}_a = (x_1 - a_1, \dots, x_n - a_n)$ và $A = (P/I)_{\mathfrak{m}_a}$. Khi đó
$$ \operatorname{edim} A = n - \operatorname{rank} J(a) . $$ {#eq:rlr-rank}
:::

::: proof
Đặt $y_j = x_j - a_j$. Ta khẳng định rằng với mọi $f \in P$
$$ f = f(a) + \sum_{j=1}^n \frac{\partial f}{\partial x_j}(a)\, y_j + (\text{các hạng tử bậc ít nhất } 2 \text{ theo các } y_j) . $$ {#eq:rlr-taylor}
Điều này đúng với các hằng số và với các $x_j$. Nếu nó đúng với $f$ và $g$, thì nó đúng với $f + g$, và đúng với $fg$ theo quy tắc tích. Vậy nó đúng với mọi đa thức. Phép đổi biến từ $x_j$ sang $y_j$ dời $a$ về gốc tọa độ, và phần tuyến tính của $f_i$ là hàng $i$ của $J(a)$. Bây giờ áp dụng @lem:rlr-linear.
:::

::: lean lem:rlr-rank
:::

Bổ đề cho phép iđêan bất kỳ, nhưng nó cần một điểm có tọa độ trong $k$. Nó mô tả một vế của phép so sánh. Vế kia là chiều của $A$.

## Tiêu chuẩn

Cho $k$ đóng đại số và $X \subseteq k^n$ là một đa tạp afin bất khả quy, có vành tọa độ $k[X] = P/I(X)$ và $d = \dim k[X]$. Vành địa phương của $X$ tại $a \in X$ là địa phương hóa của $k[X]$ tại iđêan tối đại $\mathfrak{m}_a$ gồm các hàm triệt tiêu tại $a$. Ta nói $X$ chính quy tại $a$ nếu vành này chính quy, và kỳ dị tại $a$ nếu vành này không chính quy.

::: theorem thm:rlr-jacobian (Tiêu chuẩn Jacobi)
Cho $k$ là một trường đóng đại số và $X \subseteq k^n$ là một đa tạp afin bất khả quy có chiều $d$. Cho $f_1, \dots, f_m$ sinh ra iđêan $I(X)$. Khi đó với mọi $a \in X$
$$ \operatorname{rank} J(a) \le n - d , $$
và $X$ chính quy tại $a$ khi và chỉ khi $\operatorname{rank} J(a) = n - d$.
:::

::: proof
Gọi $A$ là vành địa phương của $X$ tại $a$. Iđêan $I(X)$ là nguyên tố (@prop:nlst-varieties), nên $k[X]$ là một miền afin. Theo @thm:nlst-dimension, mọi xích tối đại các iđêan nguyên tố trong $k[X]$ có độ dài $d$. Một xích kết thúc tại $\mathfrak{m}_a$ và không thể làm mịn thêm là một xích tối đại, vì nó bắt đầu từ $0$ và $\mathfrak{m}_a$ là một iđêan tối đại. Vậy $\dim A = d$. Theo @lem:rlr-rank, $\operatorname{edim} A = n - \operatorname{rank} J(a)$. Bây giờ $d \le \operatorname{edim} A$ là khẳng định thứ nhất, và dấu bằng là tính chính quy.
:::

::: lean thm:rlr-jacobian
:::

Đây là **tiêu chuẩn Jacobi**. Không thể bỏ giả thiết về các $f_i$: chúng phải sinh ra toàn bộ iđêan $I(X)$, và các đa thức chỉ có tập không điểm $X$ thì chưa đủ. Phương trình $x^2 = 0$ trong $k^1$ có tập không điểm $X = \{0\}$, với chiều $0$. Đạo hàm $2x$ của nó triệt tiêu tại $0$, nên hạng là $0$ chứ không phải $n - d = 1$. Nhưng $I(X) = (x)$, và đạo hàm của $x$ là $1$. Phương trình $x^2$ mô tả vành $k[x]/(x^2)$, và vành này không chính quy. Nếu các đa thức $f_i$ có tập không điểm $X$ và có hạng $n - d$ tại $a$, thì $X$ vẫn chính quy tại $a$. Thêm chúng vào các phần tử sinh của $I(X)$ không làm giảm hạng. Chỉ có điều ngược lại là sai.

Với một đa tạp khả quy $X$, chiều phụ thuộc vào điểm. Cho $f_1, \dots, f_m$ sinh ra $I(X)$, và gọi $A$ là vành địa phương của $X$ tại $a$. Các iđêan nguyên tố tối tiểu của $A$ ứng với các thành phần của $X$ đi qua $a$, nên $\dim A$ là chiều lớn nhất của một thành phần như vậy. Theo @lem:rlr-rank, $A$ chính quy đúng khi $\operatorname{rank} J(a) = n - \dim A$. Chẳng hạn, cho $X$ là hợp của mặt phẳng $z = 0$ và trục $z$, với $I(X) = (z) \cap (x, y) = (xz, yz)$. Các hàng của $J$ là $(z, 0, x)$ và $(0, z, y)$. Hạng là $2 = 3 - 1$ tại $(0, 0, 1)$ và là $1 = 3 - 2$ tại $(1, 0, 0)$, nên $X$ chính quy tại cả hai điểm. Tại gốc tọa độ hạng là $0$, nhỏ hơn $3 - 2$, và $X$ kỳ dị ở đó.

::: example ex:rlr-cone (Đỉnh của nón)
Đa thức $xz - y^2$ bất khả quy: nó có bậc $1$ theo $x$, và các hệ số $z$ và $-y^2$ của nó không có nhân tử chung. Vậy nó sinh ra iđêan của nón $X \subset k^3$, với $n - d = 1$. Ma trận là
$$ J = \begin{pmatrix} z & -2y & x \end{pmatrix} . $$
Hạng của nó là $0$ đúng khi $x = z = 0$ và $2y = 0$. Trên nón, $x = 0$ buộc $y = 0$. Vậy gốc tọa độ là điểm kỳ dị duy nhất, trong mọi đặc số. @fig:rlr-cone cho thấy điểm ấy.
:::

::: figure fig:rlr-cone {fig=a7-rlr-cone width=0.5}
Nón $xz = y^2$ và ba đường thẳng trên nó đi qua đỉnh, với $(x, y, z)$ theo các phương $(1, 0, 0)$, $(0, 0, 1)$ và $(1, 1, 1)$. Các phương này độc lập tuyến tính, nên không mặt phẳng nào chứa cả ba. Điều này phù hợp với chiều nhúng $3$ tại đỉnh.
:::

::: example ex:rlr-twisted-cubic (Đường bậc ba xoắn)
Cho $X = \{(t, t^2, t^3)\} \subset k^3$. Ánh xạ $k[x, y, z] \to k[t]$ với $x \mapsto t$, $y \mapsto t^2$ và $z \mapsto t^3$ có hạt nhân $(y - x^2, z - x^3)$. Vậy đây là $I(X)$, và $d = 1$. Ma trận là
$$ J(a) = \begin{pmatrix} -2t & 1 & 0 \\ -3t^2 & 0 & 1 \end{pmatrix} . $$
Hai cột cuối cho hạng $2 = n - d$ tại mọi điểm, nên $X$ chính quy ở khắp nơi (@fig:rlr-jacobian).
:::

::: figure fig:rlr-jacobian {fig=a7-rlr-jacobian width=0.62}
Đường bậc ba xoắn tại $t = -1$, $0$ và $1$. Tại mỗi điểm, hai mũi tên là các hàng của ma trận Jacobi, tức gradient của $y - x^2$ (đậm) và của $z - x^3$ (xám), được co giãn về cùng một độ dài trong không gian. Chúng độc lập tuyến tính, và đường cong chạy theo phương duy nhất vuông góc với cả hai.
:::

::: algorithm alg:rlr-jacobian (Hạng của ma trận Jacobi)
Đầu vào: các đa thức $f_1, \dots, f_m$ trên $\mathbb{Q}$ của $n$ biến, và một không điểm chung $a \in \mathbb{Q}^n$. Đầu ra: $\operatorname{rank} J(a)$. Chiều nhúng tại $a$ là $n$ trừ đi hạng này. Như trong @alg:rlr-edim, chương trình nhận các hệ số nguyên.

```go file=examples/A7/regular/regular.go region=jacobian
m := make([][]*big.Rat, len(fs))
for i, f := range fs {
    m[i] = make([]*big.Rat, len(a))
    for j := range a {
        m[i][j] = Eval(Partial(f, j), a) // the entry df_i/dx_j at a
    }
}
return Rank(m) // by exact Gaussian elimination
```
:::

Các phép kiểm thử tìm ra hạng $2$ trên đường bậc ba xoắn tại mọi điểm $(t, t^2, t^3)$ mà chúng thử, và trên nón chúng tìm ra hạng $0$ chỉ tại đỉnh.

## Tập kỳ dị

::: corollary cor:rlr-singular-locus (Các điểm kỳ dị tạo thành một tập đóng)
Cho $X \subseteq k^n$ như trong @thm:rlr-jacobian. Các điểm mà tại đó $X$ kỳ dị tạo thành một tập con đóng của $X$. Đó là tập không điểm của $f_1, \dots, f_m$ và của mọi định thức con cấp $n - d$ của ma trận $(\partial f_i/\partial x_j)$. Đây là định thức của các ma trận con gồm $n - d$ hàng và $n - d$ cột của nó.
:::

::: proof
Theo @thm:rlr-jacobian, $X$ kỳ dị tại $a$ đúng khi $\operatorname{rank} J(a) < n - d$. Một ma trận trên một trường có hạng ít nhất $r$ đúng khi có $r$ hàng và $r$ cột tạo thành một ma trận khả nghịch, vì hạng theo hàng và hạng theo cột bằng nhau (A1, @thm:row-rank-column-rank). Vậy điều kiện trên nói rằng mọi định thức con cấp $n - d$ triệt tiêu tại $a$. Với $X = k^n$, số $n - d$ là $0$. Định thức con rỗng bằng $1$, nên không có điểm kỳ dị nào.
:::

::: lean cor:rlr-singular-locus
:::

::: example ex:rlr-umbrella (Một đường thẳng gồm các điểm kỳ dị)
Đa thức $x^2 - y^2z$ bất khả quy: nó có bậc $1$ theo $z$, và $x^2$ và $y^2$ không có nhân tử chung. Với mặt $x^2 = y^2z$ ta được $J = (2x, -2yz, -y^2)$. Nếu hàng này triệt tiêu, thì $y = 0$, và phương trình cho $x = 0$. Ngược lại, hàng này triệt tiêu tại mọi điểm $(0, 0, z)$. Vậy tập kỳ dị là trục $z$, trong mọi đặc số (@fig:rlr-singular-locus).
:::

::: figure fig:rlr-singular-locus {fig=a7-rlr-singular-locus width=0.55}
Mặt thực $x^2 = y^2z$. Khi $z > 0$, hai lá $x = \pm y\sqrt z$ cắt nhau dọc theo trục $z$, và khi $z < 0$ chỉ còn lại trục. Mọi điểm của trục đều kỳ dị. Phần chấm chấm của trục nằm sau một lá.
:::

Mọi điểm của một đa tạp có thể đều kỳ dị không? Một siêu mặt bất khả quy luôn có một điểm chính quy (@exr:rlr-hypersurface). G7 chứng minh rằng mọi đa tạp bất khả quy đều có một điểm như vậy.

Trên một trường không đóng đại số, @lem:rlr-rank vẫn dùng được tại các điểm có tọa độ trong $k$. Tại một iđêan tối đại khác, với trường thặng dư $\kappa$ và vành địa phương $A$, hãy lấy các lớp của các đạo hàm trong $\kappa$. Hạng $n - \dim A$ vẫn là điều kiện đủ, nhưng nó có thể không còn là điều kiện cần khi $\kappa$ không tách được trên $k$. @exr:rlr-zariski chứng minh khẳng định thứ nhất, và cho một vành địa phương chính quy nơi mọi đạo hàm đều triệt tiêu.

::: check chk:rlr-jacobian
1. Tìm các điểm kỳ dị của $xy = z^2$ trên một trường đóng đại số có đặc số $2$.
2. Tính $J$ cho $x^2 + y^2 - 1$. Trong đặc số nào thì hạng là $0$ tại mọi điểm của tập không điểm, và vì sao điều đó không mâu thuẫn với @thm:rlr-jacobian?
3. Đường cong $X$ trong $k^3$ có chiều $1$, và $I(X)$ cần ba phần tử sinh. @thm:rlr-jacobian cho phép $J(a)$ có những hạng nào?
:::
