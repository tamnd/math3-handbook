---
title: "Điểm kép"
source: content/G7-algebraic-varieties/06-plane-curves/05-pcrv-double.md
source_hash: "8d7514c2"
translator: agent
reviewed_by: ""
---


## Tọa độ cho bởi chuỗi lũy thừa

Điểm nút $y^2 = x^2 + x^3$ và cặp đường thẳng $y^2 = x^2$ nên có cùng một loại kỳ dị tại gốc tọa độ. Nếu $\operatorname{char} k \ne 2$ thì $1 + x$ có một căn bậc hai trong $k[[x]]$. Với $X = x\sqrt{1 + x}$ phương trình của điểm nút trở thành $y^2 = X^2$. Vì vậy ta cho phép các chuỗi lũy thừa làm tọa độ.

Đặt $M = (x, y)$ là iđêan tối đại của $k[[x, y]]$. Các phần tử khả nghịch là các chuỗi lũy thừa có số hạng hằng khác $0$. Cho $X, Y \in M$ có các phần tuyến tính độc lập tuyến tính. Khi đó phép thế $\varphi(g) = g(X, Y)$ là một tự đẳng cấu của vành $k[[x, y]]$. Thật vậy, theo @prop:pcrv-invariant, mà phần thứ ba có cùng chứng minh cho chuỗi lũy thừa, $\varphi$ giữ nguyên cấp của mọi $g$, vậy nó là đơn ánh. Nó là toàn ánh: cho $h$ có cấp ít nhất $j$, một tổ hợp tuyến tính $g$ của các đơn thức bậc $j$ thỏa mãn $h - \varphi(g) \in M^{j + 1}$, vì các phần tuyến tính của $X$ và $Y$ độc lập. Ta lặp lại việc này và cộng các số hạng $g$. Ánh xạ ngược cũng giữ nguyên cấp, vậy nó cũng là một phép thế. Ta gọi $\varphi$ là một *phép đổi tọa độ hình thức*.

::: definition def:pcrv-equivalent (Tương đương hình thức)
Cho $f$ và $g$ là các đa thức khác không với $f(p) = 0$ và $g(q) = 0$. Dời $p$ và $q$ về gốc tọa độ. Các điểm $p$ của $f$ và $q$ của $g$ là **các kỳ dị tương đương hình thức** nếu có một phép đổi tọa độ hình thức $\varphi$ và một phần tử khả nghịch $u \in k[[x, y]]$ với $\varphi(f) = ug$.
:::

::: lean def:pcrv-equivalent
:::

Đây là một quan hệ tương đương, vì các phép đổi tọa độ hình thức có thể được hợp thành và lấy nghịch đảo. Theo @prop:pcrv-invariant các điểm tương đương hình thức có cùng bội, và các phần thấp nhất sai khác một phép đổi tuyến tính và một nhân tử hằng. Vậy chúng có số tiếp tuyến bằng nhau.

## Bổ sung thành bình phương

Cho $\operatorname{char} k \ne 2$, và cho $f$ có bội $2$ tại gốc tọa độ. Trong $y^2 + by + c$ phép thế $y = u - b/2$ làm mất số hạng tuyến tính, và $-b/2$ là không điểm của đạo hàm. Ta làm điều tương tự với các hệ số trong $k[[x]]$.

::: lemma lem:pcrv-square (Bổ sung thành bình phương) {lean="none: the solution a of f_y(x, a(x)) = 0 needs the implicit function theorem for formal power series, which Mathlib does not have"}
Cho $\operatorname{char} k \ne 2$, và cho $f \in k[x, y]$ có bội $2$ tại gốc tọa độ, với một số hạng $cy^2$, $c \ne 0$. Có đúng một $a \in k[[x]]$ với $a(0) = 0$ và $f_y(x, a(x)) = 0$, trong đó $f_y = \partial f/\partial y$. Với $a$ này,
$$ f(x, a(x) + u) = g(x) + e(x, u)\,u^2 , \qquad g(x) = f(x, a(x)) , $$ {#eq:pcrv-square}
trong đó $g \in k[[x]]$ là $0$ hoặc có cấp ít nhất $2$, và $e$ là một phần tử khả nghịch của $k[[x, u]]$.
:::

::: proof
Vành $A = k[[x]]$ là một vành địa phương đầy đủ với iđêan tối đại $(x)$ (@prop:acmp-power-series và @prop:acmp-local). Xem $f_y$ như một đa thức theo $y$ trên $A$. Vì $f$ có bội $2$, đạo hàm $f_y$ của nó không có hạng tử tự do, vậy $f_y(x, 0) \in (x)$. Đạo hàm của $f_y$ theo $y$ có tại gốc tọa độ giá trị $2c \ne 0$. Vậy @prop:acmp-hensel cho đúng một $a \in A$ với $f_y(x, a) = 0$ và $a \in (x)$.

Khai triển đa thức $f(x, a + u) \in A[u]$ theo các lũy thừa của $u$. Hạng tử tự do là $g = f(x, a)$ và hệ số của $u$ là $f_y(x, a) = 0$. Vậy @eq:pcrv-square đúng với $e \in A[u]$. Mọi số hạng của $f$ có bậc ít nhất $2$, và $a \in (x)$, vậy $g \in (x^2)$. Modulo $x$ ta có $a = 0$, vậy $f(0, u) = g(0) + e(0, u)u^2$, và hệ số của $u^2$ cho $e(0, 0) = c$. Vậy $e$ khả nghịch.
:::

::: theorem thm:pcrv-double-points (Điểm kép) {lean="none: Mathlib has no formal implicit function theorem and no Weierstrass preparation in two variables, which the normal forms of double points need"}
Cho $\operatorname{char} k \ne 2$, cho $f \in k[x, y]$ khác không, và cho $p$ là một điểm với $m_p(f) = 2$.

1. Nếu không nhân tử bội nào của $f$ triệt tiêu tại $p$ thì có đúng một $n \ge 1$ sao cho $p$ tương đương hình thức với gốc tọa độ trên $y^2 = x^{n + 1}$.
2. Nếu một nhân tử bội của $f$ triệt tiêu tại $p$ thì $p$ tương đương hình thức với gốc tọa độ trên $y^2 = 0$, và không tương đương hình thức với gốc tọa độ trên đường cong $y^2 = x^{n + 1}$ nào với $n \ge 1$.
:::

::: definition def:pcrv-type (Các kiểu $A_n$)
Trong trường hợp thứ nhất của định lý $p$ là một **điểm kép kiểu $A_n$**, hay một điểm $A_n$ của $f$. Một điểm kiểu $A_2$ được gọi là một *điểm lùi*, và một điểm kiểu $A_3$ là một *điểm tự tiếp xúc*.
:::

::: lean def:pcrv-type
:::

@fig:pcrv-double cho thấy bốn kiểu đầu tiên.

::: figure fig:pcrv-double {fig=g7-pcrv-double width=0.95}
Các đường cong $y^2 = x^{n + 1}$ với $n = 1, 2, 3, 4$. Với $n$ lẻ có hai nhánh, $y = x^{(n + 1)/2}$ và $y = -x^{(n + 1)/2}$. Với $n$ chẵn có một nhánh.
:::

::: proof
Dời $p$ về gốc tọa độ. Phần thấp nhất $f_2$ là một dạng bậc hai khác không. Sau một phép đổi tọa độ tuyến tính hệ số của nó tại $y^2$ khác $0$. Lấy $a$, $g$ và $e$ từ @lem:pcrv-square.

*Bước 1: các dạng chuẩn.* Phép thế $x$ và $a(x) + y$ là một phép đổi tọa độ hình thức, và nó đưa $f$ đến $g(x) + e(x, y)y^2$. Nếu $g = 0$ thì đây là một phần tử khả nghịch nhân $y^2$. Nếu $g \ne 0$, đặt $n + 1 \ge 2$ là cấp của nó và viết $g = -wx^{n + 1}$ với một phần tử khả nghịch $w \in k[[x]]$. Khi đó
$$ g + ey^2 = w\,(s^2y^2 - x^{n + 1}) , \qquad s^2 = \frac{e}{w} . $$ {#eq:pcrv-normal}
Phần tử khả nghịch $e/w$ có một căn bậc hai $s$ trong $k[[x, y]]$: số hạng hằng của nó có một căn bậc hai trong $k$, và @prop:acmp-hensel nâng nghiệm đơn này của $T^2 - e/w$, vì $2 \ne 0$. Phép thế $x$ và $sy$ là một phép đổi tọa độ hình thức đưa $y^2 - x^{n + 1}$ đến $s^2y^2 - x^{n + 1}$. Vậy $p$ tương đương hình thức với gốc tọa độ trên $y^2 = x^{n + 1}$.

*Bước 2: $n$ được xác định.* Đặt $q = y^2 - x^r$ với $r \ge 2$. Ta chứng tỏ rằng $r$ là số $j$ lớn nhất sao cho
$$ q \in (v^2) + M^j \qquad \text{với một } v \in M \setminus M^2 . $$ {#eq:pcrv-invariant-n}
Số này như nhau với các điểm tương đương hình thức, vì các phần tử khả nghịch và các phép đổi tọa độ hình thức giữ nguyên các tập $M^j$ và $M \setminus M^2$. Với $j = r$ lấy $v = y$. Bây giờ giả sử $q = cv^2 + h$ với $h \in M^{r + 1}$ và $c \in k[[x, y]]$ bất kỳ. Đạo hàm theo $y$ là
$$ 2y = v\,(2c\,v_y + c_y\,v) + h_y , \qquad h_y \in M^r . $$
Vậy $y = bv + h'$ với $h' \in M^r$ và một $b$ nào đó. Vì $r \ge 2$, phần tuyến tính $y$ của vế trái là $b(0)$ nhân phần tuyến tính của $v$. Vậy $b$ khả nghịch và $v = b^{-1}(y - h')$. Khi đó $v^2 - b^{-2}y^2 \in M^{r + 1}$, vì $yh'$ và $h'^2$ nằm ở đó. Suy ra $y^2 - x^r - cb^{-2}y^2 \in M^{r + 1}$. Nhưng số hạng $x^r$ của vế trái không thể bị khử. Đây là một mâu thuẫn.

*Bước 3: các nhân tử bội.* Trước hết cho $h$ là một nhân tử bội của $f$ với $h(p) = 0$, và giả sử $g \ne 0$. Theo bước 1 một phép đổi tọa độ hình thức và phép nhân với một phần tử khả nghịch đưa $f$ đến $q = y^2 - x^r$ với $r \geq 2$. Chúng đưa $h$ đến một $H \in M$ nào đó với $q = H^2t$. Đạo hàm theo $y$ cho thấy $H$ chia hết $2y$. Vậy $2y = Hb$. Cấp của $y$ là $1$ và cấp của $H$ ít nhất là $1$, vậy $b$ khả nghịch. Do đó $y^2$ chia hết $q$, và $y = 0$ cho $x^r = 0$, một mâu thuẫn. Vậy $g = 0$, và $p$ tương đương hình thức với gốc tọa độ trên $y^2 = 0$. Nó không tương đương với gốc tọa độ trên $y^2 = x^r$ nào: với $y^2$ điều kiện @eq:pcrv-invariant-n đúng với mọi $j$.

Bây giờ giả sử không nhân tử bội nào của $f$ triệt tiêu tại $p$. Ta phải chứng tỏ $g \ne 0$. Đặt $f_0$ là tích các nhân tử bất khả quy của $f$ triệt tiêu tại $p$. Khi đó $f = f_0f_1$ với $f_1(p) \ne 0$, và $f_0$ không có nhân tử bội. Theo @prop:pcrv-finite-singular các đa thức $f_0$, $\partial f_0/\partial x$, $\partial f_0/\partial y$ chỉ có hữu hạn không điểm chung. Đặt $J$ là iđêan mà chúng sinh ra. Chọn một đa thức $c$ với $c(p) \ne 0$ triệt tiêu tại các không điểm chung khác $p$. Khi đó $cx$ và $cy$ triệt tiêu trên $V(J)$. Theo Nullstellensatz (@thm:nlst-strong) có một $N$ với $(cx)^N, (cy)^N \in J$. Vì $c$ là một phần tử khả nghịch của $k[[x, y]]$, $x^N$ và $y^N$ nằm trong $J\,k[[x, y]]$.

Giả sử $g = 0$. Khi đó bước 1 cho $f_0 = tv^2$ với một phần tử khả nghịch $t$ và một phần tử $v \in M \setminus M^2$. Vậy $v$ chia hết $f_0$ và hai đạo hàm của nó, và do đó chia hết $x^N$ và $y^N$. Một phép đổi tọa độ hình thức đưa $y$ đến $v$. Vậy $k[[x, y]]/(v)$ đẳng cấu với $k[[x, y]]/(y) \cong k[[x]]$, một miền nguyên. Trong miền nguyên này $x^N$ và $y^N$ bằng $0$, vậy $x$ và $y$ bằng $0$. Điều này nghĩa là $M = (v)$, nhưng $M/M^2$ có số chiều $2$. Mâu thuẫn này chứng minh $g \neq 0$.
:::

Ta đã cần một căn bậc hai và không cần căn nào khác. Vậy định lý cũng đúng khi đặc số chia hết $n + 1$.

## Đọc ra kiểu

Một điểm nút là một điểm kiểu $A_1$, vì số các tiếp tuyến là một bất biến. Với $n \ge 2$ có một tiếp tuyến, và $y^2 = x^{n + 1}$ có tiếp tuyến $y = 0$ hai lần.

::: example ex:pcrv-tacnode (Một điểm kiểu $A_3$)
Cho $\operatorname{char} k \ne 2$ và $f = y^2 - x^4 - x^5$. Ở đây $f_y = 2y$, vậy $a = 0$ và $g = -x^4(1 + x)$ có cấp $4$. Gốc tọa độ là một điểm kiểu $A_3$, một điểm tự tiếp xúc. Trong $k[[x, y]]$ phương trình tách thành $(y - x^2\sqrt{1 + x})(y + x^2\sqrt{1 + x})$. Đây là hai nhánh trơn có cùng tiếp tuyến, mặc dù $f$ bất khả quy trong $k[x, y]$.

Với đa thức $f = (y - x^2)^2 + y^3$ của @ex:pcrv-hidden ta được $f_y = 2(y - x^2) + 3y^2$. Không điểm là $a = x^2 - \frac{3}{2}x^4 + \cdots$. Khi đó $g = (a - x^2)^2 + a^3 = x^6 + \cdots$, và kiểu là $A_5$.
:::

Trên $\mathbb{R}$ phần tử khả nghịch $e/w$ có thể âm, và khi đó nó không có căn bậc hai. Vậy có hai dạng thực với $n$ lẻ: $y^2 = x^{n + 1}$ và $y^2 = -x^{n + 1}$. Dạng thứ hai có một điểm thực cô lập, như trong @fig:pcrv-real-node.

::: figure fig:pcrv-real-node {fig=g7-pcrv-real-node width=0.8}
Các điểm nút của $y^2 = x^3 + x^2$ và $y^2 = x^3 - x^2$. Các tiếp tuyến của đường thứ hai là $y = \pm ix$, và hình thực chỉ cho thấy một điểm cô lập. Trên $\mathbb{C}$ cả hai điểm đều có kiểu $A_1$.
:::

## Một chương trình tìm kiểu

Bổ đề cũng là một thuật toán, nếu ta tính modulo $x^N$. Cho $\tilde{a} \in (x)$ trùng với $a$ modulo $x^j$. Vì $f_y(x, y) - f_y(x, a)$ là $y - a$ nhân một chuỗi lũy thừa có số hạng hằng $2c$, chuỗi $\tilde{a} - f_y(x, \tilde{a})/(2c)$ trùng với $a$ modulo $x^{j + 1}$.

::: algorithm alg:pcrv-double-type (Kiểu của một điểm kép)
*Đầu vào:* $f \in k[x, y]$ có bội $2$ tại gốc tọa độ, $\operatorname{char} k \ne 2$, và một số $N \geq 3$. *Đầu ra:* số $n$ nếu $n + 1 < N$. Nếu không thì câu trả lời là $0$, nghĩa là $n + 1 \ge N$ hoặc một nhân tử bội triệt tiêu tại gốc tọa độ.

1. Nếu hệ số của $y^2$ là $0$, thay $x$ bằng $x + ty$ với một $t \in k$ làm cho nó khác $0$. Đặt $c$ là hệ số này.
2. Bắt đầu với $a = 0$ và thay $a$ bằng $a - f_y(x, a)/(2c)$ modulo $x^N$, tất cả $N$ lần.
3. Tính $g = f(x, a)$ modulo $x^N$. Nếu $g \ne 0$, trả về $\operatorname{ord}(g) - 1$, và nếu không thì trả về $0$.
:::

```go file=examples/G7/curves/curves.go region=type
half := inverse(2*f.at(0, 2), p) // f has a term c y^2 with c != 0
fy := f.derivativeY(p)
a := make([]int, prec) // the power series a(x) modulo x^prec
for range prec {
    for i, c := range fy.series(a, p) { // the coefficients of f_y(x, a(x))
        a[i] = mod(a[i]-half*c, p)
    }
}
for i, c := range f.series(a, p) { // the coefficients of f(x, a(x))
    if c != 0 {
        return i - 1
    }
}
return 0
```

Với $f = (y - x^2)^2 + y^3$ trên $\mathbb{F}_7$ chương trình tìm được $a = x^2 + 2x^4 + \cdots$ và kiểu $A_5$. Điều này khớp với tính toán bằng tay, vì $-\frac{3}{2} = 2$ trong $\mathbb{F}_7$.

::: check chk:pcrv-double
1. Tìm kiểu của gốc tọa độ trên $y^2 = x^2y + x^3$ và trên $y^2 = 2x^3y$, trong đó $\operatorname{char} k \ne 2$.
2. Vì sao phần tử khả nghịch $u$ trong @def:pcrv-equivalent có ích trong chứng minh của định lý?
3. Cho $\operatorname{char} k = 2$. Chứng tỏ rằng gốc tọa độ trên $xy = 0$ không tương đương hình thức với gốc tọa độ trên bất kỳ đường cong $y^2 = x^{n + 1}$ nào với $n \ge 1$. Bước nào trong chứng minh của định lý thất bại?
:::
