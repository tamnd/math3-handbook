---
title: Nhiều biến
source: content/A4-rings/05-polynomial-rings/03-pring-several.md
source_hash: "6d3cfb3d"
translator: agent
reviewed_by: ""
---

Đường tròn $x^2 + y^2 = 1$, đường cong $y^2 = x^3$ và mặt phẳng $x + y + z = 0$ được cho bởi các đa thức hai hoặc ba biến. Mục này dựng các vành của những đa thức như vậy từ vành đa thức một biến, và chỉ ra khác biệt lớn đầu tiên so với $F[x]$: một iđêan cần hai phần tử sinh.

## Đa thức hai biến

Cho $R$ là một vành giao hoán. Vành $R[x]$ lại là một vành giao hoán, nên nó có vành đa thức của riêng nó. **Vành đa thức nhiều biến** được dựng theo cách này:
$$ R[x, y] = (R[x])[y] , \qquad R[x_1, \dots, x_n] = (R[x_1, \dots, x_{n-1}])[x_n] . $$
Một phần tử của $R[x, y]$ là một đa thức theo $y$ có các hệ số là đa thức theo $x$. Nhân ra, và nó là một tổng hữu hạn
$$ f = \sum_{i, j} a_{ij} x^i y^j , \qquad a_{ij} \in R , $$
với các hệ số $a_{ij}$ duy nhất. Các tích $x^i y^j$ là các đơn thức. Bậc toàn phần của $x^i y^j$ là $i + j$, và bậc toàn phần của $f \neq 0$ là bậc toàn phần lớn nhất của một đơn thức có $a_{ij} \neq 0$. Chẳng hạn, $x^3 y + 2xy^2 - 5$ có bậc toàn phần $4$. @fig:pring-monomials vẽ các đơn thức thành các điểm của mặt phẳng.

Ta cũng có thể dựng $(R[y])[x]$, với các đa thức theo $x$ có hệ số là đa thức theo $y$. Hai vành là cùng một tập các tổng hữu hạn $\sum a_{ij} x^i y^j$ với cùng các phép toán, nên thứ tự các biến không quan trọng. Theo ngôn ngữ của @prop:pring-universal, đồng cấu $(R[x])[y] \to (R[y])[x]$ là đồng nhất trên $R$ và gửi $x$ tới $x$ và $y$ tới $y$ có một nghịch đảo cùng loại.

::: figure fig:pring-monomials {fig=a4-pring-monomials width=0.6}
Các đơn thức $x^i y^j$ hai biến như các điểm $(i, j)$ của mặt phẳng. Các đơn thức có bậc toàn phần không quá $4$ lấp đầy một tam giác gồm $15$ điểm. Các điểm trên mỗi đường xiên có cùng bậc toàn phần, từ $0$ ở góc đến $4$ trên cạnh dài.
:::

@fig:pring-monomials biểu diễn các đơn thức như các điểm của mặt phẳng. Có $d + 1$ đơn thức hai biến có bậc toàn phần đúng bằng $d$, và $\binom{d + 2}{2}$ đơn thức có bậc toàn phần không quá $d$. Với $n$ biến, các đơn thức là các điểm của $\{0, 1, 2, \dots\}^n$.

Tính chất phổ dụng chuyển sang nhiều biến, mỗi lần một biến. Một đồng cấu $\varphi : R \to S$ vào một vành giao hoán và các phần tử $s_1, \dots, s_n$ của $S$ cho đúng một đồng cấu $R[x_1, \dots, x_n] \to S$ mở rộng $\varphi$ và gửi $x_i$ tới $s_i$. Phép lấy giá trị tại một điểm $(c_1, \dots, c_n)$ của $R^n$ là trường hợp $S = R$.

## Miền nguyên và phần tử khả nghịch

::: proposition prop:pring-several-domain (Nhiều biến trên một miền nguyên)
Cho $R$ là một miền nguyên. Khi đó $R[x_1, \dots, x_n]$ là một miền nguyên, và các phần tử khả nghịch của nó là các phần tử khả nghịch của $R$.
:::

::: proof
Bằng quy nạp theo $n$. Trường hợp $n = 1$ là @prop:pring-degree và @prop:pring-units. Vành $R[x_1, \dots, x_n]$ là vành đa thức theo $x_n$ trên $R[x_1, \dots, x_{n-1}]$, vốn là một miền nguyên với các phần tử khả nghịch của $R$, theo quy nạp. Trường hợp $n = 1$ áp dụng cho vành này cho khẳng định.
:::

::: lean prop:pring-several-domain
:::

Trên một miền nguyên, bậc toàn phần của một tích là tổng các bậc toàn phần. Viết $f = f_d + (\text{các số hạng có bậc toàn phần thấp hơn})$, trong đó $f_d$ là tổng các số hạng có bậc toàn phần $d = \deg f$, và tương tự cho $g$ với $g_e$. Các số hạng có bậc toàn phần $d + e$ trong $fg$ là $f_d g_e$, và $f_d g_e \neq 0$ vì $R[x, y]$ là một miền nguyên.

## Một iđêan không phải iđêan chính

Trong $F[x]$ mọi iđêan đều là iđêan chính (@cor:ufd-polynomial-field). Thêm một biến là đủ để mất tính chất này.

::: proposition prop:pring-not-principal (Iđêan (x, y) không phải iđêan chính)
Cho $F$ là một trường. Iđêan $(x, y)$ của $F[x, y]$ là tập các đa thức có hệ số tự do bằng $0$. Nó là tối đại, và nó không phải iđêan chính.
:::

::: proof
Mọi phần tử $xg + yh$ của $(x, y)$ đều có hệ số tự do bằng $0$. Ngược lại, trong một đa thức có hệ số tự do bằng $0$, mọi đơn thức đều có $x$ hoặc $y$ làm nhân tử. Vậy nó thuộc $(x, y)$. Tập này là hạt nhân của phép lấy giá trị tại $(0, 0)$, vốn là toàn ánh lên $F$. Vậy $F[x, y]/(x, y) \cong F$ là một trường, và $(x, y)$ là tối đại theo @thm:rquo-prime-maximal.

Cho $(x, y) = (h)$. Khi đó $h$ chia hết $x$, chẳng hạn $x = hk$. Các bậc toàn phần cho $\deg h + \deg k = 1$. Nếu $\deg h = 0$, thì $h$ là một hằng số khác không, nên nó khả nghịch, và $(h) = F[x, y]$. Nhưng $1$ có hệ số tự do $1$, nên $1 \notin (x, y)$. Nếu $\deg h = 1$, thì $k$ là một hằng số khác không và $h = k^{-1}x$. Khi đó $h$ chia hết $y$, chẳng hạn $y = k^{-1}x \, l$. Đặt $x = 0$: điều này cho $y = 0$ trong $F[y]$, điều này sai. Vậy không có $h$ nào như vậy.
:::

::: lean prop:pring-not-principal
:::

@fig:pring-not-principal biểu diễn iđêan $(x, y)$ trong hình các đơn thức. Mọi điểm trừ góc $(0, 0)$ đều là một đơn thức của iđêan. Các bội của $x$ lấp đầy các cột bên phải trục $i = 0$, các bội của $y$ lấp đầy các hàng phía trên trục $j = 0$, và hai tập này cùng nhau phủ phần còn lại. Iđêan chính $(x)$ chỉ chứa các đơn thức của một bản sao dịch chuyển của góc phần tư, và $(y)$ cũng vậy. Không bản sao nào phủ cả hai trục.

::: figure fig:pring-not-principal {fig=a4-pring-not-principal width=0.85}
Trái: các đơn thức của iđêan $(x, y)$ trong $F[x, y]$, mọi điểm trừ góc. Các bội của $x$ có $i \geq 1$, các bội của $y$ có $j \geq 1$, và hai miền tô bóng chồng lên nhau trong góc phần tư $i, j \geq 1$. Phải: các đơn thức của iđêan chính $(x)$, một góc phần tư dịch chuyển, bỏ sót các điểm $(0, j)$.
:::

Cùng chứng minh đó chỉ ra rằng $(2, x)$ không phải iđêan chính trong $\mathbb{Z}[x]$ (@exr:pring-two-x). Ở đây số nguyên tố $2$ đóng vai trò của biến thứ hai. Cả $F[x, y]$ và $\mathbb{Z}[x]$ đều là các miền nguyên cùng loại: chúng không phải PID, nhưng @sec:pring-ufd chỉ ra rằng chúng là UFD.

::: example ex:pring-several (Iđêan và vành thương hai biến)
1. Iđêan $(y - x^2)$ của $\mathbb{R}[x, y]$ là hạt nhân của ánh xạ $\mathbb{R}[x, y] \to \mathbb{R}[x]$ là đồng nhất trên $\mathbb{R}[x]$ và gửi $y$ tới $x^2$. Để thấy điều này, chia cho $y - x^2$ như một đa thức monic theo $y$ trên $\mathbb{R}[x]$ (@thm:pring-division). Số dư là một đa thức theo $x$, và nó bằng không khi $f(x, x^2) = 0$. Vậy $\mathbb{R}[x, y]/(y - x^2) \cong \mathbb{R}[x]$. Về mặt hình học, các hàm đa thức trên parabol $y = x^2$ là các đa thức theo $x$.
2. Iđêan $(x - a, y - b)$ là hạt nhân của phép lấy giá trị tại $(a, b)$, bằng cùng phép chia đó hai lần. Vậy nó là tối đại. Đây là các điểm của mặt phẳng, được đọc như các iđêan.
:::

::: check chk:pring-several
1. Viết $(x + y)^3 - (x - y)^3$ thành tổng các đơn thức, và cho biết bậc toàn phần của nó.
2. Có bao nhiêu đơn thức ba biến có bậc toàn phần đúng bằng $3$?
3. $x^2 + xy$ có thuộc iđêan $(x, y)$ không? $1 + xy$ thì sao?
:::
