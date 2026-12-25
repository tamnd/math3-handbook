---
title: Đường bậc ba kỳ dị và không kỳ dị
source: content/T4-elliptic-curves/01-plane-cubics/04-cubc-singular.md
source_hash: "64c30be2"
translator: agent
reviewed_by: ""
---

@sec:cubc-intersection đã gặp các điểm mà tại đó gradient bằng không, khiến mọi đường thẳng qua chúng cắt đường cong hai lần. Quy tắc dây cung và tiếp tuyến thất bại tại một điểm như vậy. Mục này tìm các điểm đó, và cho biết khi nào một đường bậc ba $y^2 = f(x)$ không có điểm nào như thế.

## Điểm kỳ dị

::: definition def:cubc-singular (Điểm kỳ dị)
Cho $C : F = 0$ là một đường cong phẳng xạ ảnh trên $K$. Một điểm $R$ của $C$ trên một trường chứa $K$ là một **điểm kỳ dị của đường cong** $C$ nếu $F_X(R) = F_Y(R) = F_Z(R) = 0$. Đường cong $C$ là một **đường cong không kỳ dị** nếu nó không có điểm kỳ dị nào trên một bao đóng đại số $\overline{K}$ của $K$.
:::

Điều kiện này không phụ thuộc vào tọa độ của $R$, vì mỗi đạo hàm riêng đều thuần nhất. Tại một điểm không kỳ dị $R$, đường cong có một tiếp tuyến duy nhất $F_X(R)X + F_Y(R)Y + F_Z(R)Z = 0$. Một điểm kỳ dị có thể có tọa độ nằm ngoài $K$, vì thế mới cần $\overline{K}$. Trong bản đồ afin, hai đạo hàm là đủ.

::: theorem thm:cubc-singular-test (Phép thử gradient trong bản đồ afin)
Cho $C : F = 0$ là một đường cong bậc $d$ và $f(x, y) = F(x, y, 1)$. Một điểm $(a, b)$ của bản đồ là một điểm kỳ dị của $C$ khi và chỉ khi $f(a, b) = f_x(a, b) = f_y(a, b) = 0$. Nếu $(a, b)$ là một điểm không kỳ dị của $C$, tiếp tuyến tại đó là $f_x(a, b)(x - a) + f_y(a, b)(y - b) = 0$.
:::

Chứng minh dùng đồng nhất thức Euler của @lem:cubc-taylor để khôi phục $F_Z$ (@exr:cubc-singular-test-proof). Khẳng định thứ hai là tiếp tuyến của giải tích, với hệ số góc $-f_x/f_y$ khi $f_y \neq 0$.

::: example ex:cubc-singular-e1 (Đường cong thứ nhất trên các trường nhỏ)
Cho $f = y^2 - x^3 + 2$, nên $f_x = -3x^2$ và $f_y = 2y$. Trên $\mathbb{Q}$, $f_y = 0$ buộc $y = 0$ và $f_x = 0$ buộc $x = 0$, nhưng $f(0, 0) = 2 \neq 0$. Điểm $O$ không kỳ dị theo @ex:cubc-o-flex. Vậy đường cong không kỳ dị trên $\mathbb{Q}$, và trên $\mathbb{F}_p$ với $p \geq 5$ theo cùng lập luận đó.

Trên $\mathbb{F}_3$, đạo hàm $f_x$ bằng 0 ở mọi nơi, $f_y = 0$ cho $y = 0$, và $x^3 = 2$ cho $x = 2$. Vậy $(2, 0)$ là điểm kỳ dị. Trên $\mathbb{F}_2$, $f_y$ bằng 0 ở mọi nơi, và $f_x = x^2 = 0$ cùng $f = 0$ cho điểm kỳ dị $(0, 0)$. Biệt thức $-108 = -2^2 \cdot 3^3$ của $x^3 - 2$ giải thích hai số nguyên tố này (@prop:cubc-weierstrass-smooth).
:::

## Điểm nút và điểm lùi

Hãy dời một điểm kỳ dị $R$ của một đường bậc ba phẳng về gốc tọa độ. Theo phép thử gradient, $f$ không có hạng tử tự do và hạng tử tuyến tính, nên $f = f_2 + f_3$ với $f_i$ thuần nhất bậc $i$. Một đường thẳng $y = mx$ cho $f(x, mx) = x^2(f_2(1, m) + x f_3(1, m))$, nên nó cắt $C$ tại $R$ ít nhất ba lần khi $f_2(1, m) = 0$, và đúng hai lần trong trường hợp ngược lại.

::: definition def:cubc-node-cusp (Điểm nút và điểm lùi)
Cho $R$ là một điểm kỳ dị của một đường bậc ba phẳng $C$, được dời về gốc tọa độ, với $f = f_2 + f_3$ như trên và $f_2 \neq 0$. Khi đó $R$ là một **điểm nút của đường bậc ba** nếu $f_2$ là tích của hai dạng tuyến tính trên $\overline{K}$ không tỉ lệ với nhau. Nó là một **điểm lùi của đường bậc ba** nếu $f_2$ là một hằng số nhân với bình phương của một dạng tuyến tính. Các nhân tử tuyến tính của $f_2$ cho các tiếp tuyến tại $R$.
:::

Nếu $f_2 = 0$ thì $C$ là ba đường thẳng qua $R$. Trong trường hợp ngược lại, $f_2$ phân tích được trên $\overline{K}$, nên $R$ là một điểm nút hoặc một điểm lùi.

::: proposition prop:cubc-node-cusp (Điểm nút và điểm lùi)
Cho $K$ là một trường với $2 \neq 0$.

1. Đường cong $y^2 = x^3 + x^2$ có một điểm nút tại $(0, 0)$, với các tiếp tuyến $y = x$ và $y = -x$, và không có điểm kỳ dị nào khác. Ánh xạ $t \mapsto (t^2 - 1, t^3 - t)$ gửi $K$ lên các điểm afin của đường cong trên $K$. Nó gửi $1$ và $-1$ tới $(0, 0)$ và là đơn ánh trên các giá trị còn lại của $t$.
2. Đường cong $y^2 = x^3$ có một điểm lùi tại $(0, 0)$, với tiếp tuyến $y = 0$, và không có điểm kỳ dị nào khác. Ánh xạ $t \mapsto (t^2, t^3)$ là một song ánh từ $K$ lên các điểm afin của đường cong trên $K$.
:::

::: proof
Ta chứng minh phần 2; phần 1 là @exr:cubc-node-param. Cho $f = y^2 - x^3$, nên $f_x = -3x^2$ và $f_y = 2y$. Tại một điểm kỳ dị, $f_y = 0$ cho $y = 0$, rồi $f = 0$ cho $x = 0$. Vậy $(0, 0)$ là điểm kỳ dị duy nhất trong bản đồ, và $O$ không kỳ dị. Ở đây $f_2 = y^2$, bình phương của $y$, nên gốc tọa độ là một điểm lùi với tiếp tuyến $y = 0$.

Điểm $(t^2, t^3)$ nằm trên đường cong. Nếu $(x, y) \neq (0, 0)$ nằm trên đường cong thì $x \neq 0$. Đặt $t = y/x$. Khi đó $t^2 = x^3/x^2 = x$ và $t^3 = tx = y$, và $t = t^3/t^2$ là $t$ duy nhất như vậy. Chỉ có $t = 0$ đi tới $(0, 0)$.
:::

@fig:cubc-node-cusp cho thấy hai đường cong này.

::: figure fig:cubc-node-cusp {fig=t4-cubc-node-cusp width=0.9}
Trái: điểm nút $y^2 = x^3 + x^2$, với các tiếp tuyến $y = x$ và $y = -x$ tại gốc tọa độ. Vòng khép kín nằm trên $-1 \leq x \leq 0$. Phải: điểm lùi $y^2 = x^3$, với tiếp tuyến duy nhất $y = 0$ tại gốc tọa độ.
:::

## Đường bậc ba Weierstrass

Với các đường bậc ba Weierstrass của cuốn sách này, phép thử quy về biệt thức của A5 (@def:cgal-discriminant), $\Delta(f) = c^4\prod_{i<j}(\alpha_i-\alpha_j)^2$, trong đó $\alpha_1, \alpha_2, \alpha_3$ là các nghiệm của $f$ trong $\overline{K}$ và $c$ là hệ số cao nhất của nó. Biệt thức bằng 0 khi và chỉ khi $f$ có một nghiệm bội.

::: proposition prop:cubc-weierstrass-smooth (Đường bậc ba Weierstrass)
Cho $K$ là một trường với $2 \neq 0$ và cho $f \in K[x]$ là một đa thức bậc ba với hệ số cao nhất bằng 1. Đường cong $y^2 = f(x)$ không kỳ dị khi và chỉ khi $f$ không có nghiệm bội trong $\overline{K}$, tức là khi và chỉ khi $\Delta(f) \neq 0$. Với $f = x^3 + ax + b$, $\Delta(f) = -4a^3 - 27b^2$.
:::

Chứng minh là @exr:cubc-weierstrass-smooth-proof, dùng @thm:sepn-multiple-root của A5; công thức là @prop:cgal-cubic-formula. Các đường cong xuyên suốt cho các số sau.

| đường cong | $f(x)$ | $\Delta(f)$ |
|---|---|---|
| $y^2 = x^3 - 2$ | $x^3 - 2$ | $-108$ |
| $y^2 = x^3 + 1$ | $x^3 + 1$ | $-27$ |
| $y^2 = x^3 - x$ | $x^3 - x$ | $4$ |
| $y^2 + y = x^3 - x$ | $x^3 - x + 1/4$ | $37/16$ |

Đường cong thứ tư là $(y + 1/2)^2 = x^3 - x + 1/4$. Cả bốn đều không kỳ dị trên $\mathbb{Q}$. Một số nguyên tố $p \geq 3$ không chia hết tử số của $\Delta$ giữ cho đường cong không kỳ dị trên $\mathbb{F}_p$. Đường cong thứ hai kỳ dị trên $\mathbb{F}_3$, tại $(2, 0)$, và đường cong thứ tư kỳ dị trên $\mathbb{F}_{37}$.

::: pitfall pit:cubc-char-two (Đặc số 2)
Trên một trường có $2 = 0$, mọi đường cong $y^2 = f(x)$ đều kỳ dị. Ở đó $f_y = 0$, nên hãy lấy $x_0$ trong $\overline{\mathbb{F}_2}$ với $f'(x_0) = 0$ và $y_0$ là căn bậc hai của $f(x_0)$. Đường cong thứ ba kỳ dị trên $\mathbb{F}_2$ tại $(1, 0)$. Các số hạng $a_1xy$ và $a_3y$ của phương trình Weierstrass tổng quát tránh được điều này. Đường cong thứ tư $y^2 + y = x^3 - x$ có $f_y = 2y + 1 = 1$ trên $\mathbb{F}_2$, nên nó không kỳ dị ở đó.
:::

## Tìm điểm kỳ dị trên một trường hữu hạn

::: algorithm alg:cubc-singular (Tìm điểm kỳ dị bằng gradient)
1. đầu vào: một đa thức bậc ba thuần nhất $F$ và một số nguyên tố $p$
2. với mỗi điểm $[x : y : z]$ của $\mathbb{P}^2(\mathbb{F}_p)$, liệt kê như trong @alg:cubc-proj
3. | nếu $F$, $F_X$, $F_Y$ và $F_Z$ đều bằng không tại $(x, y, z)$ trong $\mathbb{F}_p$ thì xuất $[x : y : z]$
:::

Hàm `SingularPoints` của gói làm việc này. Phép thử của nó tìm ra $[2 : 0 : 1]$ trên đường cong thứ nhất trên $\mathbb{F}_3$, $[1 : 0 : 1]$ trên đường cong thứ ba trên $\mathbb{F}_2$, và không có điểm nào trên đường cong thứ tư trên $\mathbb{F}_2$. Với $y^2 = f(x)$ và $p$ lẻ, không điểm nào bị bỏ sót, vì một nghiệm bội của một đa thức bậc ba trên $\mathbb{F}_p$ nằm trong $\mathbb{F}_p$ (@exr:cubc-weierstrass-smooth-proof).

Biệt thức cũng cho biết hình dạng của các điểm thực, là các điểm nằm trên tập mà $f(x) \geq 0$. Với ba nghiệm thực, $\Delta(f) > 0$, và tập này là $[\alpha_1, \alpha_2] \cup [\alpha_3, \infty)$: một ôvan và một nhánh không bị chặn. Với một nghiệm thực $\alpha$ và các nghiệm $\beta$, $\bar\beta$, nhân tử $(\beta - \bar\beta)^2$ âm, nên $\Delta(f) < 0$, và đường cong chỉ có một nhánh (@fig:cubc-shapes).

::: figure fig:cubc-shapes {fig=t4-cubc-shapes width=1}
Các điểm thực của bốn đường cong xuyên suốt. Hai đường cong đầu, với $\Delta < 0$, có một nhánh. Đường cong thứ ba và thứ tư, với $\Delta > 0$, có một ôvan và một nhánh không bị chặn. Đường cong thứ tư được vẽ dưới dạng $(y + 1/2)^2 = x^3 - x + 1/4$, đối xứng qua đường thẳng $y = -1/2$.
:::

::: check chk:cubc-singular
1. Tìm các điểm kỳ dị của $y^2 = x^3 - 3x + 2$ trên $\mathbb{Q}$, và cho biết mỗi điểm là điểm nút hay điểm lùi.
2. Với những số nguyên tố $p$ nào thì $y^2 = x^3 - x$ kỳ dị trên $\mathbb{F}_p$?
3. Đường bậc ba $y^2 = x^3 + 1$ có điểm kỳ dị trên $\mathbb{F}_2$ không? Tìm nó bằng phép thử gradient.
:::
