---
title: "Chuẩn hóa Noether"
source: content/A7-commutative-algebra/06-nullstellensatz/05-nlst-normalization.md
source_hash: "c2d7c70c"
translator: agent
reviewed_by: ""
---

Mục này chứng minh rằng mọi đại số afin khác không đều hữu hạn trên một vành đa thức.

## Vì sao một số phép chiếu không thành công

Cho $k$ đóng đại số, và xét hai đường cong nằm trên trục $x$.

Đường cong có điểm lùi $y^2 = x^3$ có vành $A = k[x, y]/(y^2 - x^3)$. Phương trình là monic theo $y$, nên mọi đa thức đều rút gọn được về dạng $p(x) + q(x)y$, và $A$ hữu hạn trên $k[x]$ với cơ sở $1, y$. Phép chiếu $(x, y) \mapsto x$ gửi đường cong này lên đường thẳng. Trên $x = 0$ có một điểm, và trên mỗi $x \neq 0$ có hai điểm nếu đặc số của $k$ khác $2$ (@fig:nlst-normalization).

::: figure fig:nlst-normalization {fig=a7-nlst-normalization width=0.6}
Các điểm thực của đường cong có điểm lùi $y^2 = x^3$, chiếu xuống trục $x$. Trên mỗi $x > 0$ có hai điểm thực, và trên $x = 0$ có một điểm. Với $x < 0$, hai điểm nằm trên $x$ không thực, nên chúng không có trong hình.
:::

Hypebol $xy = 1$ hành xử khác. Ở đây $A = k[x, 1/x]$, và $1/x$ không nguyên trên vành đóng nguyên $k[x]$ (@prop:intx-ufd-normal). Vậy $A$ không hữu hạn trên $k[x]$, và không có điểm nào nằm trên $x = 0$. Bây giờ ta chiếu theo $u = x - y$. Với $x = y + u$, phương trình trở thành
$$ y^2 + uy - 1 = 0 , $$ {#eq:nlst-hyperbola}
một phương trình monic theo $y$. Vậy $A = k[u, y]$ hữu hạn trên $k[u]$, với cơ sở $1, y$, và trên mỗi giá trị của $u$ đều có một điểm (@fig:nlst-bad-projection).

::: figure fig:nlst-bad-projection {fig=a7-nlst-bad-projection width=0.95}
Hai phép chiếu của hypebol $xy = 1$, được vẽ qua các điểm thực của nó. Bên trái, hypebol được chiếu xuống trục $x$ dọc theo các đường thẳng đứng, và không có điểm nào nằm trên $x = 0$. Bên phải, cùng đường cong ấy được vẽ trong các tọa độ $u = x - y$ và $y$, trong đó phương trình của nó là $y^2 + uy - 1 = 0$. Lúc này trên mỗi giá trị thực của $u$ có đúng hai điểm thực.
:::

Phép đổi biến đã làm cho đa thức trở thành monic theo $y$. Điều này luôn làm được.

::: lemma lem:nlst-monic (Làm cho một đa thức trở thành monic)
Cho $f \in P = k[x_1, \dots, x_n]$ là một đa thức khác không, có bậc toàn phần $e$.

1. Nếu $k$ vô hạn thì có $c_1, \dots, c_{n-1} \in k$ sao cho phép thế $x_i \mapsto x_i + c_i x_n$ với $i < n$, $x_n \mapsto x_n$, biến $f$ thành $c\,x_n^e + (\text{các hạng tử bậc thấp hơn theo } x_n)$ với một hằng số $c \in k$, $c \neq 0$.
2. Với mọi trường $k$, cho $r$ là một số nguyên lớn hơn mọi số mũ trong $f$. Phép thế $x_i \mapsto x_i + x_n^{r^i}$ với $i < n$, $x_n \mapsto x_n$, biến $f$ thành $c\,x_n^s + (\text{các hạng tử bậc thấp hơn theo } x_n)$ với một $s \geq 0$ nào đó và một hằng số $c \in k$, $c \neq 0$.
:::

::: proof
1. Cho $f_e$ là tổng các hạng tử của $f$ có bậc toàn phần $e$. Sau phép thế, bậc toàn phần vẫn không quá $e$. Hệ số của $x_n^e$ chỉ đến từ $f_e$, và nó bằng $f_e(c_1, \dots, c_{n-1}, 1)$. Đa thức $f_e(x_1, \dots, x_{n-1}, 1)$ khác không, vì các đơn thức bậc $e$ khác nhau vẫn khác nhau khi ta đặt $x_n$ bằng $1$. Một đa thức khác không trên một trường vô hạn có một giá trị khác không. Điều này suy ra bằng quy nạp theo số biến, vì một đa thức một biến khác không trên một miền nguyên chỉ có hữu hạn nghiệm (A4, @thm:pring-roots). Vậy ta có thể chọn các $c_i$ với $c = f_e(c_1, \dots, c_{n-1}, 1) \neq 0$.
2. Một đơn thức $x_1^{\alpha_1} \cdots x_n^{\alpha_n}$ trở thành một đa thức monic theo $x_n$, có bậc
$$ \alpha_n + \alpha_1 r + \alpha_2 r^2 + \dots + \alpha_{n-1} r^{n-1} . $$
Vì $0 \leq \alpha_i < r$, các số mũ $\alpha_n, \alpha_1, \dots, \alpha_{n-1}$ là các chữ số của số này trong cơ số $r$. Vậy các đơn thức khác nhau của $f$ cho các bậc khác nhau. Bậc lớn nhất $s$ chỉ xuất hiện ở một đơn thức, và hệ số của đơn thức đó trong $f$ là hằng số $c$.
:::

::: lean lem:nlst-monic
:::

::: algorithm alg:nlst-normalize (Một phép đổi biến tuyến tính làm cho $f$ monic theo $x_n$)
Đầu vào: một đa thức khác không $f \in \mathbb{Q}[x_1, \dots, x_n]$ có bậc toàn phần $e$, với $n \leq 4$. Đầu ra: các số nguyên $c_1, \dots, c_{n-1}$ và đa thức $g$ mà phép thế $x_i \mapsto x_i + c_i x_n$ tạo ra từ $f$, với hệ số hằng tại $x_n^e$.

```go file=examples/A7/nullstellensatz/nullstellensatz.go region=normalize
e := f.Degree()
c := make([]int64, n-1)
for {
    g := f.Substitute(c)          // x_i -> x_i + c_i x_n for i < n
    if g.Lead(n, e).Sign() != 0 { // the coefficient of x_n^e, equal to f_e(c, 1)
        return c, g
    }
    next(c, int64(e)) // the next vector with entries 0, 1, ..., e
}
```
:::

Các giá trị $0, 1, \dots, e$ là đủ, vì $f_e(x_1, \dots, x_{n-1}, 1)$ có bậc không quá $e$ theo mỗi biến. Như trong phần 1 của bổ đề, có một cách chọn trong các giá trị đó cho một giá trị khác không. Với $xy - 1$, các bài kiểm thử trong `examples/A7/nullstellensatz` tìm được $c_1 = 1$. Phép thế $x \mapsto x + y$ cho $y^2 + xy - 1$, chính là @eq:nlst-hyperbola với $x$ thay cho $u$.

## Định lý

Phép **chuẩn hóa Noether** lặp lại phép đổi biến này cho đến khi không còn quan hệ nào.

::: theorem thm:nlst-noether-normalization (Chuẩn hóa Noether)
Cho $k$ là một trường vô hạn và $A = k[a_1, \dots, a_n]$ là một đại số afin với $A \neq 0$. Có các phần tử $y_1, \dots, y_d \in A$ với $0 \leq d \leq n$, độc lập đại số trên $k$, sao cho $A$ là một đại số hữu hạn trên vành đa thức $k[y_1, \dots, y_d]$. Có thể chọn các $y_j$ là các tổ hợp tuyến tính của $a_1, \dots, a_n$ với hệ số trong $k$.
:::

::: proof
Ta quy nạp theo $n$. Với $n = 0$ ta có $A = k$ và $d = 0$. Cho $n \geq 1$. Nếu $a_1, \dots, a_n$ độc lập đại số thì lấy $y_i = a_i$ và $d = n$. Nếu không, có một đa thức khác không $f \in k[x_1, \dots, x_n]$ với $f(a_1, \dots, a_n) = 0$. Đa thức này khác hằng, vì $A \neq 0$. Cho $e \geq 1$ là bậc toàn phần của nó. Chọn $c_1, \dots, c_{n-1}$ theo phần 1 của @lem:nlst-monic, và đặt
$$ b_i = a_i - c_i a_n \quad (i < n) , \qquad A' = k[b_1, \dots, b_{n-1}] . $$
Khi đó $a_i = b_i + c_i a_n$, nên
$$ 0 = f(b_1 + c_1 a_n, \dots, b_{n-1} + c_{n-1} a_n, a_n) = c\,a_n^e + (\text{các hạng tử bậc thấp hơn theo } a_n) , $$
với hệ số trong $A'$. Chia cho $c$, ta thấy $a_n$ nguyên trên $A'$. Vậy $A = A'[a_n]$ là một đại số hữu hạn trên $A'$. Theo giả thiết quy nạp, $A'$ hữu hạn trên một vành đa thức $k[y_1, \dots, y_d]$ với $d \leq n - 1$, trong đó các $y_j$ là tổ hợp tuyến tính của các $b_i$, do đó của các $a_i$. Một đại số hữu hạn trên một đại số hữu hạn là hữu hạn, nên $A$ hữu hạn trên $k[y_1, \dots, y_d]$.
:::

::: lean thm:nlst-noether-normalization
:::

::: proposition prop:nlst-finite-field-normalization (Chuẩn hóa trên một trường bất kỳ)
Cho $k$ là một trường bất kỳ và $A = k[a_1, \dots, a_n]$ là một đại số afin với $A \neq 0$. Có các phần tử $y_1, \dots, y_d \in A$ với $0 \leq d \leq n$, độc lập đại số trên $k$, sao cho $A$ là một đại số hữu hạn trên $k[y_1, \dots, y_d]$.
:::

::: proof
Lặp lại chứng minh của định lý với phần 2 của @lem:nlst-monic. Trong bước quy nạp, đặt $b_i = a_i - a_n^{r^i}$ với $i < n$. Quan hệ $f(a_1, \dots, a_n) = 0$ trở thành một phương trình cho $a_n$ với hệ số trong $A' = k[b_1, \dots, b_{n-1}]$ và hệ số cao nhất là một hằng số khác không $c$. Bậc $s$ của nó theo $a_n$ là dương, vì $c \neq 0$ trong $A$. Phần còn lại không đổi, chỉ khác là các $y_j$ là các đa thức theo các $a_i$ và không nhất thiết tuyến tính.
:::

::: lean prop:nlst-finite-field-normalization
:::

::: example ex:nlst-f2 (Không có phép chuẩn hóa tuyến tính trên $\mathbb{F}_2$)
Cho $A = \mathbb{F}_2[x, y]/(xy(x + y))$, vành của ba đường thẳng qua gốc tọa độ. Giả sử $A$ hữu hạn trên $\mathbb{F}_2[y_1, \dots, y_d]$, với các $y_j$ là các tổ hợp tuyến tính của $x$ và $y$, độc lập đại số. Khi đó $d \neq 0$, vì $A$ không phải là một tập hữu hạn. Ta cũng có $d \neq 2$, vì khi đó $x$ và $y$ sẽ độc lập đại số trong $A$. Vậy $d = 1$, và $y_1$ là một trong các phần tử $x$, $y$, $x + y$. Ba phần tử này là mọi tổ hợp tuyến tính khác không trên $\mathbb{F}_2$. Vì $y_1$ chia hết $xy(x + y)$, vành $A/(y_1)$ là $\mathbb{F}_2[x, y]/(y_1)$, một vành đa thức một biến. Nhưng $A/(y_1)$ là một đại số hữu hạn trên $\mathbb{F}_2[y_1]/(y_1) = \mathbb{F}_2$, mâu thuẫn. Mệnh đề trên tìm được chẳng hạn một phép chuẩn hóa với $y_1 = x + y^3$. Ở đây $r = 3$ lớn hơn mọi số mũ của $x^2 y + x y^2$, và $\mathbb{F}_2[x, y] = \mathbb{F}_2[y_1, y]$.
:::

## Ý nghĩa hình học

::: proposition prop:nlst-projection (Phép chiếu hữu hạn)
Cho $k$ là một trường đóng đại số và $X \subseteq k^n$ là một đa tạp afin khác rỗng. Có các dạng tuyến tính $\ell_1, \dots, \ell_d$ theo $x_1, \dots, x_n$ sao cho ánh xạ
$$ \pi : X \to k^d , \qquad \pi(a) = (\ell_1(a), \dots, \ell_d(a)) $$
là toàn ánh, và mỗi điểm của $k^d$ chỉ có hữu hạn nghịch ảnh.
:::

::: proof
Trường $k$ là vô hạn (nếu nó hữu hạn thì $1 + \prod_{c \in k}(x - c)$ không có nghiệm trong $k$, trái với A5, @def:aclo-closed). Theo @thm:nlst-noether-normalization, $A = k[X]$ hữu hạn trên một vành đa thức $P' = k[y_1, \dots, y_d]$, trong đó $y_j$ là lớp của một dạng tuyến tính $\ell_j$. Cho $b \in k^d$, và cho $\mathfrak{n}_b \subseteq P'$ là iđêan tối đại của nó. Các điểm $a \in X$ là các iđêan tối đại của $A$, và giao của iđêan tối đại của $a$ với $P'$ gồm các đa thức triệt tiêu tại $\pi(a)$. Vậy các điểm nằm trên $b$ là các iđêan tối đại của $A$ nằm trên $\mathfrak{n}_b$. Theo @thm:intx-lying-over có một iđêan nguyên tố của $A$ nằm trên $\mathfrak{n}_b$, và nó là tối đại theo @prop:intx-field. Vậy $\pi$ là toàn ánh. Các iđêan tối đại nằm trên $\mathfrak{n}_b$ là các iđêan tối đại của $A/\mathfrak{n}_b A$. Đây là một đại số hữu hạn trên $P'/\mathfrak{n}_b = k$, nên nó có hữu hạn iđêan tối đại, theo @prop:nart-finite-algebra.
:::

::: lean prop:nlst-projection
:::

::: check chk:nlst-normalization
1. Vành $k[x, y]/(y^2 - x^3)$ có hữu hạn trên $k[y]$ không? Nếu có, hãy cho một cơ sở.
2. Tìm một phép đổi biến tuyến tính làm cho $x^2 y + x y^2 + 1$ trở thành monic theo $y$ trên $\mathbb{Q}$.
3. Tìm một phép chuẩn hóa Noether của $k[x, y]/(x^2 - x)$. Có bao nhiêu điểm nằm trên mỗi điểm của $k^d$?
:::
