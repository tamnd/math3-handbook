---
title: "Đường bậc ba"
source: content/G7-algebraic-varieties/06-plane-curves/07-pcrv-cubics.md
source_hash: "ed256cc6"
translator: agent
reviewed_by: ""
---


## Đường bậc ba với ba số hạng

Một đường bậc ba có mười hệ số, và một ma trận khả nghịch có chín phần tử. Vậy ta chờ đợi còn dư một số, và các đường bậc ba không có một dạng chuẩn duy nhất, khác với các đường conic trơn. Ta có thể đạt đến dạng nào?

::: example ex:pcrv-fermat-weierstrass (Đường bậc ba Fermat ở một dạng khác)
Cho $\operatorname{char} k \ne 2, 3$ và $F = x^3 + y^3 + z^3$. Điểm $[1 : -1 : 0]$ là một điểm uốn với tiếp tuyến $x + y = 0$. Đặt $u = x + y$ và $v = x - y$. Khi đó $x^3 + y^3 = \frac{1}{4}(u^3 + 3uv^2)$, vậy
$$ F = \tfrac{3}{4}uv^2 + \tfrac{1}{4}u^3 + z^3 . $$
Với $u = -\frac{4}{3}w$ biểu thức này trở thành $F = -\bigl(v^2w - z^3 + \frac{16}{27}w^3\bigr)$. Vậy đường cong là $v^2w = z^3 - \frac{16}{27}w^3$. Điểm uốn đã dời ra vô cực.
:::

::: theorem thm:pcrv-cubics (Dạng chuẩn của các đường bậc ba) {lean="none: thư viện này chỉ có một chiều của tiêu chuẩn trơn, chưa có dạng chuẩn"}
Cho $\operatorname{char} k \ne 2, 3$. Cho $F$ là một đường bậc ba bất khả quy.

1. Sau một phép đổi tọa độ xạ ảnh và một phép nhân với hằng số,
$$ F = y^2z - x^3 - axz^2 - bz^3 \qquad \text{với } a, b \in k . $$ {#eq:pcrv-normal-cubic}
2. Với mọi $a, b \in k$ dạng @eq:pcrv-normal-cubic là bất khả quy. Nó trơn khi và chỉ khi $4a^3 + 27b^2 \ne 0$.
3. Một đường bậc ba bất khả quy không trơn có đúng một điểm kỳ dị, là một điểm nút hoặc một điểm lùi. Nếu đó là một điểm nút thì $F$ trở thành $y^2z - x^3 - x^2z$ sau một phép đổi tọa độ và một phép nhân với hằng số. Nếu đó là một điểm lùi thì $F$ trở thành $y^2z - x^3$ theo cách này.
:::

@fig:pcrv-cubics cho thấy các hình dạng thực có thể có.

::: figure fig:pcrv-cubics {fig=g7-pcrv-cubics width=0.95}
Bốn đường bậc ba thực $y^2 = x^3 + ax + b$ với các giá trị của $4a^3 + 27b^2$. Từ trái sang $(a, b)$ là $(-3, 1)$, $(-3, 3)$, $(-3, 2)$ và $(0, 0)$. Hai đường đầu trơn, đường thứ ba có một điểm nút và đường cuối có một điểm lùi.
:::

::: proof
*Trường hợp trơn của 1.* Cho $F$ trơn. Theo @cor:pcrv-flex nó có một điểm uốn. Chọn tọa độ sao cho điểm uốn là $[0 : 1 : 0]$ và tiếp tuyến của nó là $z = 0$. Vì $F$ bất khả quy, $z$ không chia hết $F$. Vậy $F(x, y, 0)$ là một dạng khác không bậc $3$ có một không điểm cấp $3$ tại $x = 0$, tức là $F(x, y, 0) = cx^3$ với $c \ne 0$. Mọi số hạng khác đều chứa $z$. Trong phần afin $y = 1$ phần tuyến tính của $F$ tại gốc tọa độ là một bội của $z$ và khác $0$. Vậy số hạng $y^2z$ có một hệ số $\alpha \ne 0$, và
$$ F = \alpha y^2z + yz(\beta x + \gamma z) + cx^3 + c_1x^2z + c_2xz^2 + c_3z^3 . $$
Thay $y$ bằng $y - (\beta x + \gamma z)/(2\alpha)$. Việc này làm mất các số hạng chứa $yz$ và chỉ thay đổi $c_1, c_2, c_3$. Thay $x$ bằng $x - c_1z/(3c)$. Việc này làm mất số hạng $x^2z$. Bây giờ $F = \alpha y^2z + cx^3 + c_2'xz^2 + c_3'z^3$. Thay $z$ bằng $-(c/\alpha)z$ và chia cho $-c$. Điều này cho @eq:pcrv-normal-cubic.

*Chứng minh 2.* Một phân tích của @eq:pcrv-normal-cubic cho một phân tích của $f = y^2 - x^3 - ax - b$, vì $z$ không chia hết dạng này (@lem:pvar-homogenization). Xem như một đa thức theo $y$ trên $k[x]$, $f$ là monic bậc $2$. Một phân tích không tầm thường sẽ là $(y - g)(y + g)$ với $g \in k[x]$ và $g^2 = x^3 + ax + b$. Nhưng $g^2$ có bậc chẵn. Vậy dạng này bất khả quy.

Với $z = 0$ ta được $x^3 = 0$, vậy $[0 : 1 : 0]$ là điểm duy nhất ở vô cực. Nó trơn vì có số hạng $y^2z$. Trong mặt phẳng afin đặt $c(x) = x^3 + ax + b$. Các đạo hàm của $f$ là $2y$ và $-c'(x)$. Vậy một điểm kỳ dị là một điểm $(r, 0)$ với $c(r) = c'(r) = 0$, tức là với một nghiệm bội $r$ của $c$. Nếu $r$ là một nghiệm bội thì $c = (x - r)^2(x + 2r)$, vì tổng các nghiệm là $0$. Vậy
$$ a = -3r^2 , \qquad b = 2r^3 , \qquad 4a^3 + 27b^2 = -108r^6 + 108r^6 = 0 . $$ {#eq:pcrv-multiple-root}
Ngược lại, cho $4a^3 + 27b^2 = 0$. Nếu $a = 0$ thì $b = 0$ và $r = 0$ là một nghiệm bội. Nếu $a \ne 0$, đặt $r = -3b/(2a)$. Khi đó $r^2 = 9b^2/(4a^2) = -a/3$ vì $27b^2 = -4a^3$, và $2r^3 = 2r \cdot r^2 = b$. Vậy $a = -3r^2$ và $b = 2r^3$, và $r$ là một nghiệm bội của $c = (x - r)^2(x + 2r)$. Điều này chứng minh 2.

*Chứng minh 3.* Cho $F$ kỳ dị tại $p$. Nếu $q$ là một điểm kỳ dị thứ hai thì đường thẳng đi qua $p$ và $q$ sẽ là một thành phần theo @prop:pcrv-lines, vì $2 + 2 > 3$. Nhưng $F$ bất khả quy bậc $3$. Vậy $p$ là điểm kỳ dị duy nhất. Đặt $p$ tại $[0 : 0 : 1]$. Các số hạng $z^3$, $xz^2$, $yz^2$ không xuất hiện, vậy
$$ F = z\,Q(x, y) + B(x, y) , \qquad \deg Q = 2 , \quad \deg B = 3 . $$
Nếu $Q = 0$ thì $F = B$ là một tích của ba dạng tuyến tính (@prop:pvar-line-hypersurface), một mâu thuẫn. Vậy $p$ là một điểm kép. Dạng $Q$ có hai nhân tử tuyến tính khác nhau hoặc một nhân tử kép, và sau một phép đổi tuyến tính của $x$ và $y$ nó là $xy$ hoặc $y^2$.

Cho $Q = xy$ và $B = \alpha x^3 + \beta x^2y + \gamma xy^2 + \delta y^3$. Thay $z$ bằng $z - \beta x - \gamma y$. Khi đó $F = xyz + \alpha x^3 + \delta y^3$. Ở đây $\alpha \ne 0$ và $\delta \ne 0$, vì nếu không thì $y$ hoặc $x$ chia hết $F$. Chia $x$ và $y$ cho các căn bậc ba của $\alpha$ và $\delta$ và đổi tỉ lệ $z$, ta được $F = xyz + x^3 + y^3$. Vậy mọi đường bậc ba bất khả quy có một điểm nút là cùng một đường cong, sai khác một phép đổi tọa độ. Đường bậc ba $y^2z - x^3 - x^2z$ là một trong số đó: nó bất khả quy như trong 2, và phần thấp nhất của nó tại $[0 : 0 : 1]$ là $y^2 - x^2$.

Cho $Q = y^2$ và $B$ như trước. Khi đó $\alpha \ne 0$, vì nếu không thì $y$ chia hết $F$. Thay $x$ bằng $x - \beta y/(3\alpha)$. Việc này làm mất số hạng $x^2y$. Thay $z$ bằng $z$ trừ đi một tổ hợp tuyến tính của $x$ và $y$. Việc này làm mất $xy^2$ và $y^3$. Vậy $F = y^2z + \alpha x^3$, và với $-\alpha z$ thay cho $z$ ta được $-\alpha(y^2z - x^3)$. Trong phần afin $z = 1$ đây là $y^2 = x^3$, vậy $p$ là một điểm lùi.

*Trường hợp kỳ dị của 1.* Đường bậc ba có điểm lùi có dạng @eq:pcrv-normal-cubic với $a = b = 0$. Trong $y^2z - x^3 - x^2z$ thay $x$ bằng $x - \frac{1}{3}z$. Vì
$$ \left(x - \tfrac{1}{3}\right)^3 + \left(x - \tfrac{1}{3}\right)^2 = x^3 - \tfrac{1}{3}x + \tfrac{2}{27} , $$ {#eq:pcrv-node-normal}
ta được dạng chuẩn với $a = -\frac{1}{3}$ và $b = \frac{2}{27}$.
:::

Để kiểm tra, các số của @eq:pcrv-node-normal cho $4a^3 + 27b^2 = -\frac{4}{27} + \frac{4}{27} = 0$. Vậy một dạng chuẩn bao gồm cả hai đường bậc ba kỳ dị: nó có một điểm lùi với $a = b = 0$ và một điểm nút với mọi $a, b$ khác có $4a^3 + 27b^2 = 0$, vì khi đó $r \ne 0$ trong @eq:pcrv-multiple-root và $y^2 = 3ru^2 + u^3$ với $u = x - r$.

Số $-(4a^3 + 27b^2)$ là biệt thức của đa thức $x^3 + ax + b$ (@def:cgal-discriminant). Với ba nghiệm thực khác nhau nó dương, và đường cong thực có hai mảnh, như trong hình đầu tiên của @fig:pcrv-cubics.

## Điều dạng chuẩn không nói

Các số $a$ và $b$ không được đường cong xác định. Thay $x$ bằng $s^2x$ và $y$ bằng $s^3y$ với $s \ne 0$ và chia cho $s^6$. Việc này biến $(a, b)$ thành $(a/s^4, b/s^6)$. Chẳng hạn, $s = \frac{1}{3}$ biến số $-\frac{16}{27}$ của @ex:pcrv-fermat-weierstrass thành $-432$. Vậy $x^3 + y^3 + z^3 = 0$ cũng là đường cong $y^2 = x^3 - 432$. Với một đường bậc ba trơn tỉ số $a^3 / (4a^3 + 27b^2)$ không đổi dưới một phép thay như vậy. Người ta có thể chứng tỏ rằng nó chỉ phụ thuộc vào đường cong. Đó là con số mà ta chờ đợi còn dư lại, và ở đây ta không cần biết thêm về nó.

::: check chk:pcrv-cubics
1. Với những $b \in k$ nào thì $y^2 = x^3 - 3x + b$ trơn, trong đó $\operatorname{char} k \ne 2, 3$?
2. $y^2z = x^3 + x^2z + z^3$ có trơn với $k = \mathbb{C}$ không?
3. Những đường bậc ba khả quy nào có một điểm kép nhưng không có điểm bội ba? Cho hai ví dụ không tương đương xạ ảnh.
:::
