---
title: Tính tới hạn
source: content/P4-stochastic-processes/08-branching-processes/02-brp-criticality.md
source_hash: "5e30d7cd"
translator: agent
reviewed_by: ""
---

::: definition def:brp-offspring (Phân phối số con)
Cho một quá trình phân nhánh. Phân phối $(p_k)_{k \ge 0}$ của số con $\xi$ của một cá thể là **phân phối số con** của quá trình. Ta viết
$$ f(s) = \sum_{k=0}^{\infty} p_k s^k \quad (0 \le s \le 1) , \qquad m = f'(1) = \mathbb{E}[\xi] \in [0, \infty] , \qquad \sigma^2 = \operatorname{Var}(\xi) \text{ nếu } m < \infty . $$
:::

::: lean def:brp-offspring
:::

Trong cả chương, dòng bắt đầu với một cá thể, $Z_0 = 1$, và $p_1 < 1$. Nếu $p_1 = 1$ thì mỗi thế hệ có đúng một thành viên, và không có gì để nghiên cứu. Phép lặp thứ $n$ của $f$ là $f_n$, với $f_0(s) = s$ và $f_{n+1} = f \circ f_n$. Nó là hàm sinh của $Z_n$, và $\mathbb{E}[Z_n] = m^n$ (@prop:gf-generation-pgf). Vậy $\mathbb{P}(Z_n = 0) = f_n(0)$, và các số này tăng tới [[extinction-probability|xác suất tuyệt chủng]] $q$, nghiệm nhỏ nhất của $f(s) = s$ trong $[0, 1]$ (@thm:extinction-probability).

Các kích thước tạo thành một xích Markov trên $\{0, 1, 2, \ldots\}$, trong đó $0$ là trạng thái hấp thụ. Ta luôn dùng một tính chất. Nếu thế hệ $j$ có $k$ thành viên thì các thế hệ sau đến từ $k$ dòng độc lập:
$$ \text{khi biết } Z_j = k, \text{ quá trình } (Z_{j+n})_{n \ge 0} \text{ là tổng của } k \text{ bản sao độc lập của } (Z_n)_{n \ge 0} . $$ {#eq:brp-property}
Vậy một thế hệ như thế rốt cuộc không còn con cháu nào sống với xác suất $q^k$. Đây là lý do của giới hạn trong @alg:brp-simulate.

::: definition def:brp-criticality (Ba trường hợp)
Ta gọi một quá trình phân nhánh là **quá trình phân nhánh dưới tới hạn** nếu $m < 1$, **quá trình phân nhánh tới hạn** nếu $m = 1$, và **quá trình phân nhánh trên tới hạn** nếu $m > 1$.
:::

::: lean def:brp-criticality
:::

::: theorem thm:brp-criticality (Tuyệt chủng hoặc tăng ra vô cùng) {lean="none: thư viện này chỉ có điểm bất động nhỏ nhất, chưa có quá trình và sự tuyệt chủng của nó"}
Cho $p_1 < 1$. Hầu chắc chắn, hoặc $Z_n = 0$ với mọi $n$ đủ lớn, hoặc $Z_n \to \infty$. Trường hợp thứ nhất có xác suất $q$. Trong trường hợp dưới tới hạn và trường hợp tới hạn, $q = 1$. Trong trường hợp trên tới hạn, $q < 1$.
:::

::: proof
Ta chứng tỏ rằng mỗi trạng thái $k \ge 1$ của xích là tạm thời. Nếu $p_0 > 0$, xích đi từ $k$ đến $0$ trong một bước với xác suất $p_0^k > 0$, và sau đó nó không bao giờ quay lại $k$. Nếu $p_0 = 0$ thì mỗi cá thể có ít nhất một con, nên các kích thước không bao giờ giảm. Xích rời $k$ trong một bước với xác suất $1 - p_1^k > 0$, và sau đó nó luôn ở trên $k$.

Một trạng thái tạm thời chỉ được thăm hữu hạn lần, hầu chắc chắn (@prop:markov-returns-geometric). Lấy hợp của các biến cố ngoại lệ theo $k = 1, 2, \ldots$. Hầu chắc chắn, với mỗi $K$, xích chỉ ở trong $\{1, \ldots, K\}$ hữu hạn lần. Nếu nó không bao giờ bằng $0$ thì với mỗi $K$ ta có $Z_n > K$ với mọi $n$ đủ lớn, tức là $Z_n \to \infty$. Các khẳng định còn lại là @thm:extinction-probability của P1.
:::

Vậy với mọi trung bình, không dòng nào sống mãi ở một kích thước vừa phải. Trong trường hợp tới hạn, kích thước trung bình bằng 1 ở mỗi thế hệ, thế mà dòng vẫn tuyệt chủng: một vài dòng lớn giữ cho trung bình bằng 1.

Với $m < 1$ sự kết thúc đến nhanh. Vì $Z_n$ là một số nguyên nên $\mathbb{P}(Z_n > 0) \le \mathbb{E}[Z_n] = m^n$.

## Tính xác suất tuyệt chủng

Định nghĩa của $q$ cũng là một phương pháp: bắt đầu tại $0$ và áp dụng $f$ cho đến khi không còn gì thay đổi (@fig:brp-fixed-point).

::: algorithm alg:brp-extinction (Phép lặp cho xác suất tuyệt chủng)

```go file=examples/P4/branching/branching.go region=extinction
// Extinction iterates s = f(s) from 0 until a step is below tol.
// It returns the last value and the number of steps.
func Extinction(f func(float64) float64, tol float64) (float64, int) {
    s := 0.0
    for n := 1; ; n++ {
        t := f(s)
        if t-s < tol {
            return t, n
        }
        s = t
    }
}
```
:::

::: lean alg:brp-extinction
:::

Với $p_0 = \frac14$ và $p_2 = \frac34$, nó trả về $0.3333$, và nghiệm đúng là $\frac13$ (@exr:brp-one-quarter). Với phân phối Lotka, nó cho $q = 0.8797$, giá trị trong bài báo của Lotka. Vậy trong 100 dòng họ, mỗi dòng có một người khởi đầu, khoảng 88 dòng tuyệt chủng, dù trung bình lớn hơn 1. Các bước đầu tiên là

| $n$ | 1 | 2 | 3 | 5 | 10 | 20 | 50 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\mathbb{P}(Z_n = 0)$ | 0.4981 | 0.6470 | 0.7187 | 0.7880 | 0.8465 | 0.8728 | 0.8796 |

::: figure fig:brp-fixed-point {fig=p4-brp-fixed-point width=1.0 panels=2}
(a) Hàm sinh $f$ của phân phối Lotka và đường chéo. Các bậc thang bắt đầu tại $0$ và leo giữa hai đường cong đến giao điểm tại $q = 0.8797$. (b) Góc trên bên phải được phóng to: gần $q$ khe giữa hai đường cong rất hẹp, nên các bước ngắn.
:::

Một bước nhỏ không có nghĩa là sắp đến đích. Với dung sai $10^{-3}$, chương trình dừng tại $0.8737$, và sai số gấp sáu lần dung sai. Hàm $f$ lồi, nên trên $[0, q]$ độ dốc của nó không vượt quá $c = f'(q)$. Nếu một bước đi từ $s$ đến $t = f(s)$ thì $q - t \le c (q - s) = c (q - t) + c (t - s)$. Với $c < 1$, điều này cho
$$ 0 \le q - t \le \frac{c}{1 - c} \, (t - s) . $$ {#eq:brp-stop}
Với phân phối Lotka, $c = 0.8712$, và hệ số là $6.76$. Tại trung bình tới hạn $m = 1$ ta có $q = 1$ và $c = 1$. Ở đó cận không nói lên điều gì, và phép lặp chậm. Mục tiếp theo tìm tốc độ của nó.

@fig:brp-regimes cho thấy $q$ với các phân phối Poisson. Đường cong rời giá trị 1 tại trung bình 1 với một góc nhọn. Một trung bình lớn hơn 1 một chút cho một cơ hội sống sót nhỏ: với trung bình $1.1$ nó là $0.176$.

::: figure fig:brp-regimes {fig=p4-brp-regimes width=0.8}
Xác suất tuyệt chủng với số con có phân phối Poisson, như một hàm của trung bình $m$. Đến $m = 1$ nó bằng 1. Sau đó nó giảm, qua $0.417$ tại $m = 1.5$ và $0.203$ tại $m = 2$.
:::

::: pitfall pit:brp-mean-growth (Trung bình không cho biết xác suất)
Cho $p_0 = 0.9$ và $p_{20} = 0.1$. Khi đó $m = 2$, và kích thước trung bình tăng gấp đôi sau mỗi thế hệ. Thế nhưng $q = 0.918$, và một dòng thường kết thúc ngay lập tức. Với phân phối Poisson cùng trung bình, $q = 0.203$. Nếu $p_1 < 1$, trung bình $m$ quyết định việc $q < 1$ hay không. Giá trị của $q$ phụ thuộc vào toàn bộ phân phối.
:::

::: check chk:brp-criticality
1. Cho $p_0 = 0$ và $p_1 < 1$. Định lý và định nghĩa của $q$ nói gì?
2. Một dòng trên tới hạn hôm nay có 10 thành viên, và $q = 0.8797$. Xác suất để nó tuyệt chủng là bao nhiêu?
3. Chứng minh của @thm:brp-criticality dùng $p_1 < 1$ ở đâu?
:::
