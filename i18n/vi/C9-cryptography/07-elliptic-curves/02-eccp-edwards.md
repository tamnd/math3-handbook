---
title: "Các công thức đầy đủ"
source: content/C9-cryptography/07-elliptic-curves/02-eccp-edwards.md
source_hash: "92235e85"
translator: agent
reviewed_by: ""
---

Các công thức dây cung và tiếp tuyến của T4 có nhiều trường hợp. Một công thức cộng hai điểm khác nhau, một công thức khác nhân đôi một điểm, và điểm $O$ cùng với một tổng $P + (-P)$ cần những phép kiểm tra riêng. Một chương trình rẽ nhánh theo các trường hợp này có thể chạy với thời gian khác nhau trong mỗi trường hợp, và trường hợp xảy ra có thể phụ thuộc vào số vô hướng bí mật. Khi đó một kẻ tấn công đo thời gian sẽ biết được các chữ số của khóa. Mục này đưa ra một đường cong trên đó một công thức cộng được mọi cặp điểm, kể cả các phép nhân đôi, và một dạng thứ hai của cùng đường cong đó, trên đó thang Montgomery chỉ cần một tọa độ.

::: definition def:eccp-edwards (Đường cong Edwards)
Cho $p$ là một số nguyên tố lẻ và cho $d \in \mathbb{F}_p$ với $d \ne 0, 1$. **Đường cong Edwards** $E_d$ là đường cong
$$ x^2 + y^2 = 1 + d x^2 y^2 . $$ {#eq:eccp-edwards}
Với hai điểm $P_1 = (x_1, y_1)$ và $P_2 = (x_2, y_2)$ của $E_d(\mathbb{F}_p)$ có $d x_1 x_2 y_1 y_2 \ne \pm 1$, *tổng Edwards* của hai điểm là
$$ P_1 + P_2 = \left( \frac{x_1 y_2 + y_1 x_2}{1 + d x_1 x_2 y_1 y_2},\ \frac{y_1 y_2 - x_1 x_2}{1 - d x_1 x_2 y_1 y_2} \right) . $$ {#eq:eccp-edwards-add}
:::

Với $d = 0$, phương trình là đường tròn $x^2 + y^2 = 1$, và @eq:eccp-edwards-add là phép cộng góc: với $x = \sin \alpha$ và $y = \cos \alpha$, tổng là $(\sin(\alpha + \beta), \cos(\alpha + \beta))$. Đường cong Edwards uốn cong đường tròn, như @fig:eccp-edwards cho thấy, và công thức giữ nguyên dạng của luật cộng. Điểm $(0, 1)$ là phần tử trung hòa, và phần tử đối của $(x, y)$ là $(-x, y)$ (@exr:eccp-edwards-identity). Không có điểm ở vô cực nào phải xử lý riêng, và một bội đôi $2P$ là tổng $P + P$ theo cùng công thức.

::: figure fig:eccp-edwards {fig=c9-eccp-edwards width=0.62}
Đường cong Edwards thực $x^2 + y^2 = 1 - 30x^2y^2$, với hai điểm $P_1$ và $P_2$, tổng Edwards $P_1 + P_2$ của chúng và phần tử trung hòa $(0, 1)$. Đường tròn nét đứt là trường hợp $d = 0$. Vì số $d < 0$ không phải là một số chính phương trong $\mathbb{R}$, công thức đúng với mọi cặp điểm thực.
:::

::: theorem thm:eccp-edwards-complete (Luật cộng Edwards là đầy đủ)
Cho $p > 3$ là một số nguyên tố và cho $d \in \mathbb{F}_p$ không phải là một số chính phương. Khi đó:

1. Với mọi điểm $P_1, P_2 \in E_d(\mathbb{F}_p)$, ta có $d x_1 x_2 y_1 y_2 \ne \pm 1$. Vậy @eq:eccp-edwards-add cho một tổng với mọi cặp điểm, kể cả khi hai điểm bằng nhau.
2. Tổng nằm trên $E_d$, và $E_d(\mathbb{F}_p)$ với tổng này là một nhóm abel, với phần tử trung hòa $(0, 1)$ và $-(x, y) = (-x, y)$.
:::

::: proof
Phần 1. Giả sử rằng $\varepsilon = d x_1 x_2 y_1 y_2$ bằng $1$ hoặc $-1$. Khi đó các số $x_1, x_2, y_1, y_2$ khác 0, và $d x_1^2 y_1^2 \cdot d x_2^2 y_2^2 = \varepsilon^2 = 1$. Dùng @eq:eccp-edwards cho $P_2$, ta có
$$ d x_1^2 y_1^2 (x_2^2 + y_2^2) = d x_1^2 y_1^2 (1 + d x_2^2 y_2^2) = d x_1^2 y_1^2 + 1 = x_1^2 + y_1^2 , $$
trong đó bước cuối là @eq:eccp-edwards cho $P_1$. Vì $2 \varepsilon x_1 y_1 = 2 d x_1^2 y_1^2 x_2 y_2$, ta cộng hoặc trừ đại lượng này ở cả hai vế và được
$$ (x_1 + \varepsilon y_1)^2 = d x_1^2 y_1^2 (x_2 + y_2)^2 , \qquad (x_1 - \varepsilon y_1)^2 = d x_1^2 y_1^2 (x_2 - y_2)^2 . $$
Hai số $x_2 + y_2$ và $x_2 - y_2$ không thể cùng bằng 0, vì tổng $2x_2$ của chúng khác 0. Nếu $x_2 + y_2 \ne 0$, đẳng thức thứ nhất cho $d = \bigl( (x_1 + \varepsilon y_1) / (x_1 y_1 (x_2 + y_2)) \bigr)^2$, còn trong trường hợp ngược lại, đẳng thức thứ hai cũng cho $d$ là một số chính phương theo cùng cách. Cả hai điều đều mâu thuẫn với cách chọn $d$.

Phần 2 suy ra từ phần 1 của @prop:eccp-montgomery-form dưới đây. Ở đó, một song ánh $\psi$ từ $E_d(\mathbb{F}_p)$ lên nhóm của một đường cong Montgomery chuyển @eq:eccp-edwards-add thành luật nhóm của đường cong đó, nên $P_1 + P_2 = \psi^{-1}(\psi(P_1) + \psi(P_2))$ nằm trên $E_d$. Mỗi tiên đề nhóm chuyển qua $\psi^{-1}$: chẳng hạn, $(P_1 + P_2) + P_3$ và $P_1 + (P_2 + P_3)$ có cùng ảnh $\psi(P_1) + \psi(P_2) + \psi(P_3)$, nên hai điểm này bằng nhau. Phần tử trung hòa là $\psi^{-1}(O) = (0, 1)$, và phần tử đối của $P$ là $\psi^{-1}(-\psi(P))$, tức là $(-x, y)$.
:::

Giả thiết về $d$ là cần thiết. Với một số chính phương $d$, có những cặp điểm làm cho một mẫu số của @eq:eccp-edwards-add bằng 0 (@exr:eccp-square-d). Với mọi số nguyên tố lẻ $p$ đều có một số $d$ không phải là số chính phương, vì một nửa số phần tử khác không của $\mathbb{F}_p$ không phải là số chính phương.

## Dạng Montgomery

Một đường cong Montgomery là một đường cong $M_{A,B}$ ở **dạng Montgomery của đường cong**, tức là có phương trình
$$ B v^2 = u^3 + A u^2 + u , \qquad B \ne 0,\ A \ne \pm 2 . $$ {#eq:eccp-montgomery}
Các nghiệm của $u^3 + Au^2 + u = u(u^2 + Au + 1)$ đôi một khác nhau, vì đa thức $u^2 + Au + 1$ có biệt thức $A^2 - 4 \ne 0$ và khác không tại 0. Với $p > 3$, phép thế $u = Bs - A/3$, $v = Bt$ biến @eq:eccp-montgomery thành phương trình Weierstrass
$$ t^2 = s^3 + \frac{3 - A^2}{3B^2} s + \frac{2A^3 - 9A}{27B^3} , $$
và phương trình này không kỳ dị vì các nghiệm vẫn đôi một khác nhau. Phép thế biến đường thẳng thành đường thẳng, nên luật dây cung và tiếp tuyến của @thm:glaw-group-law dùng được trên $M_{A,B}$, với điểm $O$ ở vô cực. Với các điểm $P_1 \ne -P_2$ khác $O$, luật này có dạng
$$ u_3 = B\lambda^2 - A - u_1 - u_2 , \qquad v_3 = \lambda (u_1 - u_3) - v_1 , $$ {#eq:eccp-montgomery-add}
với $\lambda = (v_2 - v_1)/(u_2 - u_1)$ khi $u_1 \ne u_2$ và $\lambda = (3u_1^2 + 2Au_1 + 1)/(2Bv_1)$ khi $P_1 = P_2$. Thật vậy, đường thẳng $v = v_1 + \lambda(u - u_1)$ cắt đường cong tại các điểm có $u^3 + (A - B\lambda^2) u^2 + \dots = 0$, nên tổng của ba nghiệm là $B\lambda^2 - A$. Ngoài ra $-(u, v) = (u, -v)$.

::: proposition prop:eccp-montgomery-form (Dạng Edwards và dạng Montgomery)
Cho $p > 3$ là một số nguyên tố, cho $d \in \mathbb{F}_p$ không phải là một số chính phương, và đặt $A = 2(1 + d)/(1 - d)$ và $B = 4/(1 - d)$.

1. Ánh xạ $\psi$ với $\psi(0, 1) = O$, $\psi(0, -1) = (0, 0)$ và
$$ \psi(x, y) = \left( \frac{1 + y}{1 - y},\ \frac{1 + y}{(1 - y)x} \right) \quad \text{với } x \ne 0 $$ {#eq:eccp-psi}
là một song ánh từ $E_d(\mathbb{F}_p)$ lên $M_{A,B}(\mathbb{F}_p)$. Với mọi $P_1, P_2 \in E_d(\mathbb{F}_p)$, tổng Edwards nằm trên $E_d$ và $\psi(P_1 + P_2) = \psi(P_1) + \psi(P_2)$.

2. Ký hiệu $u(P)$ là tọa độ thứ nhất của một điểm $P \ne O$ của $M_{A,B}$. Nếu $P, Q \ne O$, $P \ne \pm Q$ và $P - Q \ne (0, 0)$, thì
$$ u(P + Q)\, u(P - Q) = \left( \frac{u(P) u(Q) - 1}{u(P) - u(Q)} \right)^2 . $$ {#eq:eccp-xadd}
Nếu $2P \ne O$, thì $u(2P) = (u(P)^2 - 1)^2 / \bigl( 4u(P)(u(P)^2 + Au(P) + 1) \bigr)$.
:::

::: proof
Ta chứng minh phần 1; phần 2 là @exr:eccp-montgomery-proof. Cho $(x, y) \in E_d$ với $x \ne 0$. Khi đó $y \ne 1$, vì thay $y = 1$ vào @eq:eccp-edwards ta được $x^2 = dx^2$. Đặt $u = (1 + y)/(1 - y)$ và $v = u/x$. Một phép tính ngắn với các giá trị của $A$ và $B$ cho
$$ u^2 + Au + 1 = \frac{(1 + y)^2 + A(1 - y^2) + (1 - y)^2}{(1 - y)^2} = \frac{B(1 - dy^2)}{(1 - y)^2} . $$
Khi đó đẳng thức $Bv^2 = u^3 + Au^2 + u$ có nghĩa là $Bu/x^2 = u^2 + Au + 1$, tức là $(1 + y)(1 - y) = x^2(1 - dy^2)$, và đây chính là @eq:eccp-edwards. Vậy $\psi$ biến $E_d$ vào $M_{A,B}$. Ngược lại, $M_{A,B}$ không có điểm nào với $u = -1$: tại đó $Bv^2 = A - 2 = 4d/(1 - d)$, nên $v^2 = d$. Và $(0, 0)$ là điểm duy nhất của $M_{A,B}$ có $v = 0$, vì đa thức $u^2 + Au + 1$ có biệt thức $A^2 - 4 = 16d/(1 - d)^2$, không phải là số chính phương. Vậy mọi điểm $(u, v)$ khác đều có $u \ne 0, -1$ và $v \ne 0$, và $(x, y) = (u/v, (u - 1)/(u + 1))$ là điểm duy nhất có ảnh $(u, v)$, theo cùng phép tính đọc theo chiều ngược lại. Cùng với $(0, \pm 1) \mapsto O, (0, 0)$, điều này cho thấy $\psi$ là một song ánh.

Với các tổng, gọi $S$ là tổng Edwards của $P_1 = (x_1, y_1)$ và $P_2 = (x_2, y_2)$; tổng này tồn tại theo phần 1 của @thm:eccp-edwards-complete. Bốn trường hợp có lời giải ngắn. Nếu $P_2 = (0, 1)$, thì $S = P_1$. Nếu $P_2 = (-x_1, y_1)$, thì $S = (0, (y_1^2 + x_1^2)/(1 + dx_1^2y_1^2)) = (0, 1)$, và $\psi(P_2) = (u_1, -v_1) = -\psi(P_1)$. Nếu $P_2 = (0, -1)$ và $x_1 \ne 0$, thì $S = (-x_1, -y_1)$ và $\psi(S) = (1/u_1, -v_1/u_1^2)$, còn @eq:eccp-montgomery-add cho $(0, 0) + (u_1, v_1)$ cho $\lambda = v_1/u_1$, $u_3 = (u_1^2 + Au_1 + 1)/u_1 - A - u_1 = 1/u_1$ và $v_3 = -v_1/u_1^2$. Nếu $P_2 = (x_1, -y_1)$ với $x_1 \ne 0$, thì $S = (0, -1)$, và $\psi(P_2) = \psi((-x_1, y_1) + (0, -1)) = -\psi(P_1) + (0, 0)$ theo hai trường hợp trước. Công thức đối xứng theo $P_1$ và $P_2$, nên các trường hợp $P_1 = (0, \pm 1)$ cũng như vậy. Trong mọi trường hợp còn lại, ta có $x_1 x_2 \ne 0$. Khi đó $P_1 = P_2$ hoặc $y_1 \ne y_2$, và tổng $\psi(P_1) + \psi(P_2)$ là một điểm $(u_3, v_3)$ với $v_3 \ne 0$. Ta cũng có thể giả sử $y_1 \ne 0$. Thật vậy, luật cộng đối xứng theo hai điểm, và nếu $y_1 = y_2 = 0$ thì $P_2 = (\pm x_1, 0)$, một trường hợp mà các trường hợp ngắn đã xét. Viết hệ số góc theo các tọa độ của $E_d$,
$$ \lambda = \frac{x_1 (1 - y_1)(1 + y_2) - x_2 (1 + y_1)(1 - y_2)}{2 x_1 x_2 (y_2 - y_1)} \quad (y_1 \ne y_2), $$
thay hệ số góc này vào @eq:eccp-montgomery-add, và thay $d$ bằng $(x_1^2 + y_1^2 - 1)/(x_1^2 y_1^2)$ lấy từ @eq:eccp-edwards. Sau phép thế này, phương trình đường cong của $P_2$, nhân với $x_1^2 y_1^2$, là $H = 0$ với
$$ H = x_1^2 y_1^2 (x_2^2 + y_2^2 - 1) - (x_1^2 + y_1^2 - 1)\, x_2^2 y_2^2 . $$
Đặt $(U, V) = \psi(S)$, tính từ @eq:eccp-psi và @eq:eccp-edwards-add. Các hiệu $u_3 - U$ và $v_3 - V$ là các hàm hữu tỉ của $x_1, y_1, x_2, y_2$. Viết mỗi hiệu thành một phân thức. Khi đó tử số là một bội đa thức của $H$, nên tử số bằng 0 tại hai điểm đang xét, và $\psi(S) = (u_3, v_3)$. Khi $P_1 = P_2$, hệ số góc của tiếp tuyến $(3u_1^2 + 2Au_1 + 1)/(2Bv_1)$ thay cho $\lambda$, chỉ có $P_1$ xuất hiện, và cả hai hiệu đều đồng nhất bằng 0, xét như hàm hữu tỉ. Các phép khai triển này dài nhưng chỉ là tính toán máy móc. Ta đã thực hiện các phép khai triển này bằng một hệ đại số máy tính, và chương trình `examples/C9/curves/testdata/montgomery_check.py` làm lại các phép khai triển đó: chương trình chia mỗi tử số cho $H$ và kiểm tra rằng phần dư bằng 0. Bernstein và Lange chứng minh cùng sự tương ứng này với cùng cách chia trường hợp, và họ cũng để các trường hợp tổng quát cho một phép tính trên máy tính [@bernsteinlange2007, Định lý 3.2]. Vậy $\psi^{-1}(\psi(P_1) + \psi(P_2)) = S$, và điều này chứng minh cả hai khẳng định.
:::

Gói Go kiểm tra đẳng thức $\psi(P_1 + P_2) = \psi(P_1) + \psi(P_2)$ cho tất cả $1004^2$ cặp điểm của ví dụ tiếp theo, và kiểm tra khẳng định của phần 1 của @thm:eccp-edwards-complete cho cùng các cặp đó.

::: example ex:eccp-edwards-table (Một đường cong Edwards trên $\mathbb{F}_{1019}$)
Lấy $p = 1019$. Vì $p \equiv 3 \pmod 8$, số 2 không phải là số chính phương, và số $34 = 2 \cdot 17$ cũng không phải là số chính phương, vì $(17/1019) = 1$. Đường cong $E_{34} : x^2 + y^2 = 1 + 34x^2y^2$ có $1004 = 4 \cdot 251$ điểm. Các điểm của đường cong với $0 \le x \le 4$ là

| $x$ | 0 | 0 | 1 | 2 | 2 | 3 | 3 | 4 | 4 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $y$ | 1 | 1018 | 0 | 138 | 881 | 348 | 671 | 200 | 819 |
| cấp | 1 | 2 | 4 | 1004 | 1004 | 502 | 251 | 1004 | 1004 |

và mỗi điểm $(x, y)$ với $x \ne 0$ có điểm đi cặp $(-x, y)$. Công thức không cần chia trường hợp: tổng $(2, 138) + (3, 671)$ có $dx_1x_2y_1y_2 = 789$ và bằng $(642, 467)$, còn $(3, 671) + (3, 671) = (620, 94)$. Cộng thêm $(1, 0)$ biến $(x, y)$ thành $(y, -x)$, một phép quay một phần tư vòng, như trên đường tròn.
:::

Dạng Montgomery của đường cong này có $A = 2 \cdot 35/(-33)$ và $B = 4/(-33)$ trong $\mathbb{F}_{1019}$, tức là $A = -33$ và $B = -31$. Vậy $E_{34}$ là đường cong $-31v^2 = u^3 - 33u^2 + u$ trong các tọa độ khác, và $\psi(3, 671) = (72, 24)$.

## Thang Montgomery trên một tọa độ

Phần 2 của @prop:eccp-montgomery-form là điều làm cho dạng Montgomery chạy nhanh. Thang Montgomery của @alg:eccr-ladder giữ hai điểm $R_0 = mP$ và $R_1 = (m + 1)P$, nên hiệu của hai điểm này luôn là điểm đầu vào $P$. Khi đó @eq:eccp-xadd cho $u(R_0 + R_1)$ chỉ từ $u(R_0)$, $u(R_1)$ và $u(P)$, và công thức thứ hai cho $u(2R_0)$ và $u(2R_1)$. Tọa độ $v$ không bao giờ cần đến. Để tránh phép nghịch đảo, ta viết $u = X/Z$ và giữ cặp $(X : Z)$:
$$ X_{2} = (X^2 - Z^2)^2, \quad Z_{2} = 4XZ(X^2 + AXZ + Z^2) , $$ {#eq:eccp-xdbl}
$$ X_{+} = \bigl( (X_0 - Z_0)(X_1 + Z_1) + (X_0 + Z_0)(X_1 - Z_1) \bigr)^2, \quad Z_{+} = u(P) \bigl( (X_0 - Z_0)(X_1 + Z_1) - (X_0 + Z_0)(X_1 - Z_1) \bigr)^2 . $$ {#eq:eccp-xadd-proj}
Tổng và hiệu trong @eq:eccp-xadd-proj là $2(X_0X_1 - Z_0Z_1)$ và $2(X_0Z_1 - Z_0X_1)$, nên $X_+/Z_+$ là nghiệm $u(R_0 + R_1)$ của @eq:eccp-xadd. Điểm $O$ là $(1 : 0)$, và mỗi bước của thang làm cùng các phép toán trên trường, dù chữ số là gì. Một điểm $Q$ và điểm $-Q$ có cùng $u$, nên thang tính $u(nP)$, và đây là tất cả những gì một cuộc trao đổi khóa cần. @fig:eccp-ladder theo dõi $n = 11$ trên đường cong của @ex:eccp-edwards-table.

::: figure fig:eccp-ladder {fig=c9-eccp-ladder width=0.9}
Thang Montgomery cho $n = 11 = 1011_2$ trên $-31v^2 = u^3 - 33u^2 + u$ trên $\mathbb{F}_{1019}$, bắt đầu từ điểm $P$ có $u(P) = 72$. Mỗi cột cho thấy $u(R_0)$ và $u(R_1)$ sau một chữ số: $(72, 503)$, $(503, 310)$, $(962, 544)$ và $(1005, 47)$, ứng với các bội $(1, 2)$, $(2, 3)$, $(5, 6)$ và $(11, 12)$. Hiệu $R_1 - R_0$ bằng $P$ trong mọi cột, và đó là điều @eq:eccp-xadd cần.
:::

```go file=examples/C9/curves/edwards.go region=xladder
// XLadder is u(nP) from u = u(P) by the ladder on one coordinate. The
// registers hold R0 = mP and R1 = (m+1)P as pairs (X : Z), and every digit
// costs one doubling and one addition. It returns ok = false if nP = O.
func (M Montgomery) XLadder(n, u int64) (un int64, ok bool) {
    p, a := M.P, M.A
    dbl := func(x, z int64) (int64, int64) {
        s, t := Mod(x*x-z*z, p), Mod(x*x+a*x%p*z+z*z, p)
        return s * s % p, 4 * x % p * z % p * t % p
    }
    add := func(x0, z0, x1, z1 int64) (int64, int64) {
        f := Mod(x0-z0, p) * Mod(x1+z1, p) % p
        g := Mod(x0+z0, p) * Mod(x1-z1, p) % p
        return (f + g) * (f + g) % p, u * Mod(f-g, p) % p * Mod(f-g, p) % p
    }
    x0, z0, x1, z1 := int64(1), int64(0), Mod(u, p), int64(1)
    for i := 62; i >= 0; i-- {
        if n>>uint(i)&1 == 0 {
            x1, z1 = add(x0, z0, x1, z1)
            x0, z0 = dbl(x0, z0)
        } else {
            x0, z0 = add(x0, z0, x1, z1)
            x1, z1 = dbl(x1, z1)
        }
    }
    if z0 == 0 {
        return 0, false
    }
    return x0 * Inv(z0, p) % p, true
}
```

Curve25519 là đường cong Montgomery $v^2 = u^3 + 486662u^2 + u$ trên $\mathbb{F}_p$ với $p = 2^{255} - 19$, và cuộc trao đổi khóa X25519 chạy thang này trên $u$ [@bernstein2006]. NIST liệt kê đường cong này, cùng với đường cong Edwards xoắn Edwards25519, có phương trình $-x^2 + y^2 = 1 + dx^2y^2$ với $d = -121665/121666$, là các đường cong có 128 bit an toàn [@sp800186, Bảng 1]. Tiêu chuẩn chuyển đường cong này sang đường cong kia bằng các công thức của @eq:eccp-psi, với một hằng số nhân $\alpha$, $\alpha^2 = -486664$, ở tọa độ thứ hai, vì ở đây hệ số của $x^2$ là $-1$ chứ không phải 1 [@sp800186, Phụ lục B.1]. Tiêu chuẩn cũng ghi chú rằng $d$ không phải là số chính phương [@sp800186, Mục 3.2.3.1]. Edwards25519 là đường cong của lược đồ chữ ký EdDSA, mà Chương 8 sẽ xây dựng.

Một chương trình chạy trong thời gian hằng số theo nghĩa của mật mã khi dãy các phép toán của chương trình và địa chỉ của các lần truy cập bộ nhớ không phụ thuộc vào dữ liệu bí mật. Khi đó thời gian chạy không cho thông tin nào về khóa. Một công thức đầy đủ loại bỏ các nhánh theo các trường hợp của luật nhóm. Thang Montgomery loại bỏ nhánh theo chữ số, nếu chương trình đổi chỗ $R_0$ và $R_1$ bằng phép tính trên mặt nạ chứ không bằng một lệnh `if`. Phép tính trên trường cũng phải tránh rẽ nhánh, chẳng hạn trong phép rút gọn modulo $p$. Mã minh họa của chương này không chạy trong thời gian hằng số. Để dùng thật, gói Go `crypto/ecdh` cung cấp X25519.

::: pitfall pit:eccp-ladder-twist (Thang Montgomery chấp nhận mọi $u$)
Thang Montgomery không bao giờ dùng $v$, nên thang không bao giờ kiểm tra rằng $u^3 + Au^2 + u$ chia cho $B$ là một số chính phương. Với khoảng một nửa số giá trị của $u$, thương này không phải là số chính phương, và khi đó $u$ thuộc về một điểm của xoắn bậc hai, tức là đường cong $B'v^2 = u^3 + Au^2 + u$ với $B'/B$ không phải là số chính phương. Thang tính $u(nP)$ trên xoắn bậc hai mà không có cảnh báo nào. Vậy cấp của xoắn bậc hai cũng phải có một ước nguyên tố lớn, như trường hợp của Curve25519: xoắn bậc hai của đường cong này có cấp bằng 4 lần một số nguyên tố [@sp800186, Mục 3.2.2.1]. @sec:eccp-opening cho thấy điều gì xảy ra nếu điều kiện này không được đáp ứng.
:::

::: check chk:eccp-edwards
1. Chỉ ra rằng $(1, 0)$ nằm trên mọi đường cong Edwards, và tính $2(1, 0)$ và $4(1, 0)$ bằng @eq:eccp-edwards-add.
2. Trên $E_{34}$ trên $\mathbb{F}_{1019}$, vì sao không điểm nào có thể có $y = 1$ và $x \ne 0$?
3. Thang Montgomery cho một số vô hướng 255 bit làm bao nhiêu phép nhân đôi và bao nhiêu phép cộng theo @eq:eccp-xdbl và @eq:eccp-xadd-proj?
:::
