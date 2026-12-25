---
title: "Đa giác Newton"
source: content/T5-local-fields/05-extensions/05-lext-newton-polygon.md
source_hash: "133797f9"
translator: agent
reviewed_by: ""
---

Cho $K$ là một trường có giá trị tuyệt đối phi Archimedes với định giá $v$, và cho
$$ g(x) = a_0 + a_1x + \dots + a_nx^n \in K[x] , \qquad a_0 \neq 0 , \quad a_n \neq 0 . $$ {#eq:lext-polynomial}
Ta có thể đọc được độ lớn của các nghiệm của $g(x)$ từ độ lớn của các hệ số của nó.

::: definition def:lext-newton-polygon (Đa giác Newton)
**Đa giác Newton** của $g(x)$ là biên dưới của bao lồi của các điểm $(i, v(a_i))$ với $a_i \neq 0$. Nó là đồ thị của hàm lồi lớn nhất $h$ trên $[0, n]$ thỏa mãn $h(i) \leq v(a_i)$ với mọi $i$. Các *cạnh* của nó là các đoạn thẳng cực đại của đồ thị. Mỗi cạnh có một *hệ số góc* và một *độ dài*, tức là độ dài của hình chiếu của nó lên trục hoành.
:::

::: lean def:lext-newton-polygon
:::

Các hệ số góc tăng từ trái sang phải, và tổng các độ dài bằng $n$. Các đầu mút của các cạnh được gọi là các *đỉnh*. Mỗi đỉnh là một trong các điểm $(i, v(a_i))$.

::: theorem thm:lext-newton-polygon (Các cạnh và các nghiệm) {lean="none: chứng minh cần các hệ số góc của đa giác Newton, mà Mathlib không có"}
Cho $L$ là một mở rộng của $K$ mà trong đó $g(x)$ là tích của các nhân tử bậc nhất, với một giá trị tuyệt đối thác triển giá trị tuyệt đối của $K$. Nếu đa giác Newton của $g(x)$ có một cạnh với hệ số góc $-m$ và độ dài $l$ thì đúng $l$ nghiệm của $g(x)$ trong $L$ có định giá $m$, kể cả bội. Mọi nghiệm đều có định giá thuộc loại này.
:::

::: proof
Phép chia cho $a_n$ dời đa giác theo phương thẳng đứng, nên ta có thể giả sử $a_n = 1$. Gọi $\alpha_1, \dots, \alpha_n$ là các nghiệm với $v(\alpha_1) \leq \dots \leq v(\alpha_n)$, và đặt
$$ s_i = v(\alpha_1) + \dots + v(\alpha_i) , \qquad s_0 = 0 . $$
Hệ số $a_{n - i}$, sai khác dấu, là tổng của mọi tích của $i$ nghiệm khác nhau. Mỗi tích như vậy có định giá ít nhất là $s_i$, nên $v(a_{n - i}) \geq s_i$. Nếu $i = n$ hoặc $v(\alpha_i) < v(\alpha_{i + 1})$ thì đúng một tích có định giá $s_i$, và mọi tích khác có định giá lớn hơn. Vậy khi đó $v(a_{n - i}) = s_i$. Điều này cũng đúng với $i = 0$.

Gọi $h$ là hàm trên $[0, n]$ với $h(n - i) = s_i$ và tuyến tính giữa các số nguyên. Hệ số góc của nó giữa $n - i$ và $n - i + 1$ là $-v(\alpha_i)$. Các hệ số góc này tăng từ trái sang phải, nên $h$ lồi. Mọi điểm $(i, v(a_i))$ đều nằm trên hoặc phía trên đồ thị của $h$, và chúng nằm trên đồ thị ở hai đầu và tại mỗi điểm mà hệ số góc thay đổi. Vậy đồ thị của $h$ là đa giác Newton. Số các $i$ với $v(\alpha_i) = m$ là độ dài của cạnh có hệ số góc $-m$.
:::

Định lý này không cần một trường đầy đủ. Nếu $K$ đầy đủ thì đa giác còn cho biết $g(x)$ phân tích trên $K$ như thế nào.

::: corollary cor:lext-slopes (Một nhân tử cho mỗi hệ số góc) {lean="none: chứng minh cần định lý về các cạnh và các nghiệm, mà thư viện này chưa phát biểu"}
Cho $K$ đầy đủ, và cho đa giác của $g(x)$ có các cạnh với các hệ số góc $-m_1, \dots, -m_r$ và các độ dài $l_1, \dots, l_r$. Khi đó $g = a_n g_1 \cdots g_r$ với các đa thức $g_j \in K[x]$ có bậc $l_j$ và có hệ số cao nhất 1, và mọi nghiệm của $g_j(x)$ đều có định giá $m_j$. Nói riêng, đa giác của một đa thức bất khả quy chỉ có một cạnh.
:::

::: proof
Phân tích $g(x)$ trên $K$ thành các đa thức bất khả quy. Các nghiệm của cùng một nhân tử bất khả quy là liên hợp, nên chúng có cùng định giá (@cor:lext-conjugates). Gọi $g_j(x)$ là tích của các nhân tử bất khả quy có hệ số cao nhất 1 mà các nghiệm có định giá $m_j$, kể cả bội. Theo định lý, bậc của nó là $l_j$.
:::

::: example ex:lext-polygon-cubic (Các nghiệm có hai độ lớn)
Xét $g(x) = x^3 + 2x^2 + 2x + 8$ trên $\mathbb{Q}_2$. Các điểm là $(0, 3)$, $(1, 1)$, $(2, 1)$ và $(3, 0)$. Trong @fig:lext-newton-polygon, đa giác có các đỉnh $(0, 3)$, $(1, 1)$ và $(3, 0)$, còn điểm $(2, 1)$ nằm phía trên nó. Vậy một nghiệm có định giá $2$, và hai nghiệm có định giá $\frac12$. Theo hệ quả, nghiệm thứ nhất nằm trong $\mathbb{Q}_2$. Hai nghiệm còn lại là các nghiệm của một đa thức bậc hai trên $\mathbb{Q}_2$. Đa thức này bất khả quy, vì không có phần tử nào của $\mathbb{Q}_2$ có định giá $\frac12$, và nó cho một mở rộng với $e = 2$.
:::

::: figure fig:lext-newton-polygon {fig=t5-lext-newton-polygon width=0.75}
Đa giác Newton của $x^3 + 2x^2 + 2x + 8$ trên $\mathbb{Q}_2$. Cạnh có hệ số góc $-2$ có độ dài $1$, ứng với một nghiệm có định giá $2$. Cạnh có hệ số góc $-\frac12$ có độ dài $2$, ứng với hai nghiệm có định giá $\frac12$. Điểm $(2, 1)$ nằm phía trên đa giác.
:::

::: pitfall pit:lext-one-side (Có một cạnh không có nghĩa là bất khả quy)
Đa giác của $x^2 - 1$ trên $\mathbb{Q}_p$ có một cạnh với hệ số góc $0$, và đa thức này khả quy. Đa giác chỉ nhận ra định giá của các nghiệm. Mệnh đề tiếp theo xét cả các lớp thặng dư của chúng.
:::

::: corollary cor:lext-product (Đa giác của một tích) {lean="none: phát biểu dùng các cạnh của đa giác Newton, mà Mathlib không có"}
Cho $g, h \in K[x]$ với $g(0)h(0) \neq 0$. Các cạnh của đa giác Newton của $g(x)h(x)$ là các cạnh của hai đa giác, xếp theo thứ tự của các hệ số góc. Hai cạnh có cùng hệ số góc được nối thành một cạnh.
:::

::: proof
Giá trị tuyệt đối của $K$ thác triển lên một trường $L$ mà trong đó $g(x)h(x)$ là tích của các nhân tử bậc nhất: ta lấy bao đóng đại số của bổ sung đầy đủ của $K$ (@cor:lext-conjugates). Các nghiệm của $g(x)h(x)$ là các nghiệm của $g(x)$ cùng với các nghiệm của $h(x)$. Theo định lý, độ dài của cạnh có hệ số góc $-m$ là số nghiệm có định giá $m$, và các số này được cộng lại.
:::

Đây là định lý của Dumas [@dumas1906]. Định lý đúng trên một trường $K$ không đầy đủ, nên cũng đúng trên $\mathbb{Q}$ với một số nguyên tố $p$. Nó nói rằng một phép phân tích của một đa thức cắt đa giác của nó thành các phần. Mỗi phần có các đầu mút với tọa độ nguyên. Vậy một cạnh không có điểm tọa độ nguyên nào nằm giữa hai đầu mút thì không thể bị cắt, và độ dài của nó là bậc nhỏ nhất của một nhân tử dùng tới nó. Ta có thể dùng nhiều số nguyên tố cùng lúc.

::: example ex:lext-two-primes (Kết hợp hai số nguyên tố)
Ta chứng tỏ rằng $g(x) = x^5 + 6x^2 + 12x + 36$ bất khả quy trên $\mathbb{Q}$.

- Với $p = 2$, các điểm là $(0, 2)$, $(1, 2)$, $(2, 1)$, $(5, 0)$. Đa giác có một cạnh với hệ số góc $-\frac12$ và độ dài $2$, và một cạnh với hệ số góc $-\frac13$ và độ dài $3$. Không cạnh nào có thể bị cắt. Vậy mỗi nhân tử của $g(x)$ trên $\mathbb{Q}$ có bậc $2$, $3$ hoặc $5$.
- Với $p = 3$, các điểm là $(0, 2)$, $(1, 1)$, $(2, 1)$, $(5, 0)$. Đa giác có một cạnh với hệ số góc $-1$ và độ dài $1$, và một cạnh với hệ số góc $-\frac14$ và độ dài $4$. Vậy mỗi nhân tử trên $\mathbb{Q}$ có bậc $1$, $4$ hoặc $5$.

Chỉ có bậc $5$ là khả dĩ đồng thời đối với cả hai số nguyên tố. Trên $\mathbb{Q}_2$ và trên $\mathbb{Q}_3$, đa thức này khả quy theo @cor:lext-slopes. Vậy chỉ một trong hai số nguyên tố thì không đủ để kết luận.
:::

## Đa thức thặng dư

Cho định giá của $K$ là rời rạc với $v = v_K$, và cho $S$ là một cạnh có hệ số góc $-m$, có đầu mút trái $(i_0, v(a_{i_0}))$ và độ dài $l$. Ta viết $m = \frac he$ dưới dạng phân số tối giản với $e \geq 1$. Các điểm của $S$ có hoành độ nguyên $i_0 + i$ và độ cao nguyên là các điểm với $e \mid i$, nên $e \mid l$. *Đa thức thặng dư* của $S$ là
$$ r(y) = \sum_{j = 0}^{l/e} \overline{\pi^{jh - v(a_{i_0})}a_{i_0 + je}} \; y^j \in k[y] . $$ {#eq:lext-residual}
Lớp của $\pi^{jh - v(a_{i_0})}a_{i_0 + je}$ khác $0$ khi và chỉ khi điểm ứng với $a_{i_0 + je}$ nằm trên $S$. Vậy $r(y)$ có bậc $l/e$, và $r(0) \neq 0$.

::: proposition prop:lext-residual (Các nghiệm trên một cạnh) {lean="none: phát biểu dùng các cạnh của đa giác Newton, mà Mathlib không có"}
Cho $K$ đầy đủ với một định giá rời rạc, và gọi $\alpha_1, \dots, \alpha_l$ là các nghiệm của $g(x)$ có định giá $m = \frac he$. Gọi $\beta_i \in \bar k$ là lớp của $\alpha_i^e/\pi^h$ trong trường thặng dư của $\bar K$.

1. Ta có $\prod_{i = 1}^{l}(y - \beta_i) = c\,r(y)^e$ với một hằng số $c \in k^\times$.
2. Cho $r_1(y)$ là một nhân tử bất khả quy của $r(y)$ có bậc $d$ và chỉ chia hết $r(y)$ một lần. Khi đó $ed$ nghiệm $\alpha_i$ mà $\beta_i$ là một nghiệm của $r_1(y)$ là các nghiệm của một nhân tử bất khả quy của $g(x)$ trên $K$. Nhân tử này cho một mở rộng của $K$ có chỉ số phân nhánh $e$ và bậc thặng dư $d$.
:::

::: proof
1. Cho $\rho \in \bar K$ với $\rho^e = \pi^h$, nên $v(\rho) = m$. Hệ số của $z^{i_0 + i}$ trong $g(\rho z)$ là $a_{i_0 + i}\rho^{i_0 + i}$. Định giá của nó là $v(a_{i_0 + i}) + (i_0 + i)m$. Định giá này ít nhất là $M = v(a_{i_0}) + i_0m$, và dấu bằng xảy ra đúng với các điểm trên $S$. Vậy ta chia $g(\rho z)$ cho $a_{i_0}\rho^{i_0}$ rồi rút gọn, và ta được
$$ z^{i_0} \cdot c_1 \cdot r(z^e) , \qquad c_1 \in k^\times , $$
vì $\rho^{je} = \pi^{jh}$. Các nghiệm khác $0$ của đa thức này là các lớp của $\alpha_1/\rho, \dots, \alpha_l/\rho$, kể cả bội. Thật vậy, $g(\rho z)$ là một hằng số nhân với một tích có một thừa số cho mỗi nghiệm $\alpha$ của $g(x)$. Ta lấy thừa số $z - \alpha/\rho$ nếu $v(\alpha) \geq m$, và $1 - z\rho/\alpha$ nếu $v(\alpha) < m$. Với $v(\alpha) > m$, rút gọn của thừa số là $z$, và với $v(\alpha) < m$, rút gọn của thừa số là $1$. Lũy thừa bậc $e$ của lớp của $\alpha_i/\rho$ là $\beta_i$. Nếu $r(y) = c_2\prod_j(y - \gamma_j)$ thì $r(z^e) = c_2\prod_j(z^e - \gamma_j)$. Với mỗi $j$, $e$ nghiệm của $z^e - \gamma_j$ có lũy thừa bậc $e$ bằng $\gamma_j$. Vậy mỗi $\gamma_j$ xuất hiện $e$ lần trong số các $\beta_i$.
2. Theo phần 1, có $ed$ nghiệm như vậy, kể cả bội. Một tự đẳng cấu của $\bar K$ trên $K$ giữ nguyên định giá của một nghiệm $\alpha_i$, và biến đổi lớp $\beta_i$ bằng một tự đẳng cấu trên $k$. Vậy nếu một nghiệm của một nhân tử bất khả quy của $g(x)$ ứng với $r_1(y)$ thì mọi nghiệm của nhân tử đó cũng vậy. Gọi $\alpha$ là một trong $ed$ nghiệm này, và đặt $E = K(\alpha)$. Nhóm giá trị của $E$ chứa $\frac he$ với $\gcd(h, e) = 1$, nên $e$ là ước của $e(E/K)$. Trường thặng dư của $E$ chứa một nghiệm của $r_1(y)$, nên $d$ là ước của $f(E/K)$. Do đó $[E : K] \geq ed$. Đa thức tối tiểu của $\alpha$ có mọi nghiệm nằm trong tập gồm $ed$ nghiệm này, nên $[E : K] = ed$, $e(E/K) = e$ và $f(E/K) = d$.
:::

Nếu $e = 1$ và $h = 0$ thì phần 2 là bổ đề Hensel cho một nhân tử đơn của $\bar g(x)$. Đa thức thặng dư mở rộng bổ đề này cho các cạnh khác. Năm 1928, Ore dùng các đa thức này để tìm các iđêan nguyên tố nằm trên $p$ trong một trường số [@ore1928].

::: example ex:lext-three-slopes (Ba hệ số góc)
Xét $g(x) = x^5 + x^4 + x^3 + 2x + 16$ trên $\mathbb{Q}_2$. @fig:lext-slopes cho thấy đa giác với các đỉnh $(0, 4)$, $(1, 1)$, $(3, 0)$, $(5, 0)$. Các đa thức thặng dư là $1 + y$, $1 + y$ và $1 + y + y^2$, và cả ba đều bất khả quy trên $\mathbb{F}_2$. Vậy $g = g_1g_2g_3$ với các nhân tử bất khả quy.

- Nhân tử $g_1(x)$ có bậc $1$ và có một nghiệm với định giá $3$ trong $\mathbb{Q}_2$.
- Nhân tử $g_2(x)$ có bậc $2$ và cho một trường với $e = 2$ và $f = 1$.
- Nhân tử $g_3(x)$ có bậc $2$ và cho một trường với $e = 1$ và $f = 2$.
:::

::: figure fig:lext-slopes {fig=t5-lext-slopes width=0.95}
Đa giác Newton của $x^5 + x^4 + x^3 + 2x + 16$ trên $\mathbb{Q}_2$. Ba cạnh có các hệ số góc $-3$, $-\frac12$ và $0$ và các độ dài $1$, $2$ và $2$. Mỗi cạnh ứng với một nhân tử bất khả quy trên $\mathbb{Q}_2$, và bảng cho biết $e$ và $f$ của trường tương ứng.
:::

Đa giác được tính rất nhanh, vì các điểm đã được cho theo thứ tự của hoành độ.

::: algorithm alg:lext-newton-polygon (Đa giác Newton)
Đầu vào: một đa thức $g \in \mathbb{Z}[x]$ với $g(0) \neq 0$, và một số nguyên tố $p$. Đầu ra: các cạnh của đa giác Newton của $g(x)$ trên $\mathbb{Q}_p$, từ trái sang phải.

1. Lấy các điểm $(i, v_p(a_i))$ với $a_i \neq 0$ từ trái sang phải, và giữ một danh sách các điểm, tức là các đỉnh của đa giác của những điểm đã xét.
2. Với một điểm mới $c$, gọi $a$, $b$ là hai điểm cuối của danh sách. Chừng nào $b$ còn không nằm phía dưới đoạn thẳng từ $a$ đến $c$, hãy bỏ $b$ khỏi danh sách. Sau đó thêm $c$ vào cuối.
3. Hai điểm liền nhau trong danh sách là hai đầu mút của một cạnh.

```go file=examples/T5/newton/newton.go region=polygon
// Polygon returns the sides of the Newton polygon of g over Q_p, from left to
// right. The coefficient of x^i is g[i], and the first and the last are not 0.
func Polygon(g []*big.Int, p int64) []Side {
    type point struct{ i, v int }
    var hull []point
    for i, a := range g {
        if a.Sign() == 0 {
            continue
        }
        c := point{i, Valuation(a, p)}
        for len(hull) >= 2 {
            a, b := hull[len(hull)-2], hull[len(hull)-1]
            if (b.v-a.v)*(c.i-a.i) < (c.v-a.v)*(b.i-a.i) {
                break // b is below the segment from a to c
            }
            hull = hull[:len(hull)-1]
        }
        hull = append(hull, c)
    }
    var sides []Side
    for j := 1; j < len(hull); j++ {
        a, b := hull[j-1], hull[j]
        d := gcd(a.v-b.v, b.i-a.i)
        sides = append(sides, Side{a.i, a.v, b.i - a.i, (a.v - b.v) / d, (b.i - a.i) / d})
    }
    return sides
}
```
:::

Mỗi điểm được đưa vào danh sách một lần và bị bỏ ra nhiều nhất một lần. Vậy khi đã biết các định giá, thuật toán thực hiện nhiều nhất $2(n + 1)$ phép so sánh. Phép kiểm tra trong bước 2 so sánh hai hệ số góc, và nó chỉ dùng các số nguyên.

::: check chk:lext-newton-polygon
1. Tìm định giá của các nghiệm của $x^4 + 2x^3 + 4x + 4$ trên $\mathbb{Q}_2$.
2. Cho $g(x) = x^n + \dots + a_0$ có các hệ số thuộc $\mathcal{O}_K$, với một định giá rời rạc $v = v_K$ và $v(a_0) = 1$. Có một trường hợp mà đa giác chỉ có một cạnh, với hệ số góc $-\frac1n$. Đó là trường hợp nào?
3. Tìm đa thức thặng dư của $x^2 - 5$ trên $\mathbb{Q}_2$ cho cạnh duy nhất của nó. @prop:lext-residual nói gì, và mệnh đề đó nói gì sau phép thế $x = 2z + 1$?
:::
