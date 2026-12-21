---
title: Phương trình Legendre
source: content/N4-ordinary-differential-equations/06-series-solutions/02-frob-legendre.md
source_hash: "71b89bda"
translator: agent
reviewed_by: ""
---

Phương trình
$$ (1 - t^2) y'' - 2t y' + \lambda y = 0 $$ {#eq:frob-legendre}
với một tham số thực $\lambda$ là **phương trình Legendre**. Nó xuất phát từ phương trình Laplace trong tọa độ cầu, trong đó $t = \cos \theta$ là cosin của góc với trục, và N9 suy ra nó ở đó. Các điểm $\pm 1$ của nó là kỳ dị, đó là hai cực của mặt cầu. Tại $0$ nó có điểm thường theo @def:frob-ordinary-point, và mục này giải nó ở đó bằng một chuỗi.

## Hệ thức truy hồi

Với $y = \sum_k a_k t^k$, bốn số hạng của @eq:frob-legendre đóng góp tại $t^k$ các hệ số $(k + 2)(k + 1) a_{k+2}$, $-k(k - 1) a_k$, $-2k a_k$ và $\lambda a_k$. Vậy
$$ a_{k+2} = \frac{k(k + 1) - \lambda}{(k + 2)(k + 1)} \, a_k . $$ {#eq:frob-legendre-recurrence}
Hệ thức truy hồi chỉ nối $a_k$ với $a_{k+2}$. Cách chọn $a_0 = 1$, $a_1 = 0$ cho một nghiệm chẵn và $a_0 = 0$, $a_1 = 1$ cho một nghiệm lẻ. Các hệ số $p = -2t/(1 - t^2)$ và $q = \lambda/(1 - t^2)$ có chuỗi với bán kính $1$, nên theo @thm:frob-analytic cả hai chuỗi hội tụ khi $|t| < 1$.

Viết $\lambda = n(n + 1)$. Mỗi số thực $\lambda \ge -\frac14$ có dạng này với một số thực $n \ge -\frac12$, và khi đó tử số của @eq:frob-legendre-recurrence phân tích thành
$$ k(k + 1) - n(n + 1) = (k - n)(k + n + 1) . $$
Nếu $n$ là một số nguyên không âm thì $a_{n+2} = 0$, và mọi hệ số sau đó cùng tính chẵn lẻ đều bằng không. Một trong hai chuỗi là một đa thức bậc $n$. Nếu $\lambda$ không có dạng như vậy thì không hệ số nào bằng không, tỉ số $a_{k+2}/a_k$ dần tới $1$, và cả hai chuỗi có bán kính đúng bằng $1$.

::: example ex:frob-legendre-zero (Trường hợp $n = 0$)
Với $\lambda = 0$, chuỗi chẵn là hằng số $1$. Chuỗi lẻ có $a_{k+2} = \frac{k}{k + 2} a_k$, nên $a_{2m+1} = \frac{1}{2m + 1}$ và
$$ y(t) = t + \frac{t^3}{3} + \frac{t^5}{5} + \cdots = \frac12 \ln \frac{1 + t}{1 - t} . $$
Nghiệm thứ hai này dần tới vô cùng ở cả hai đầu của $(-1, 1)$. Nó là $Q_0$, người bạn đồng hành của hàm $Q_1$ trong @ex:lvar-legendre-q.
:::

Ví dụ cho thấy quy luật chung. Nếu chuỗi không dừng, các hệ số của nó khi $k$ lớn hành xử như một hằng số nhân $1/k$, và nghiệm có một kỳ dị loga tại $1$ hoặc tại $-1$. Ở đây ta không chứng minh điều này. Trong các ứng dụng, $t = \cos \theta$ chạy khắp $[-1, 1]$, và chỉ các nghiệm đa thức là bị chặn ở đó. Chương 8 quay lại điều này như một bài toán trị riêng: các giá trị $\lambda = n(n + 1)$ là các trị riêng.

## Các đa thức Legendre

Nghiệm đa thức không có không điểm tại $t = 1$. Để thấy điều này, lấy đạo hàm @eq:frob-legendre $m$ lần bằng quy tắc Leibniz. Điều này cho
$$ (1 - t^2) y^{(m+2)} - 2(m + 1) t \, y^{(m+1)} + (n - m)(n + m + 1) \, y^{(m)} = 0 , $$
và tại $t = 1$ số hạng đầu bằng không. Vậy $y^{(m+1)}(1)$ là một bội của $y^{(m)}(1)$ với mỗi $m$. Nếu $y(1) = 0$ thì mọi đạo hàm đều bằng không tại $1$, và một đa thức có tính chất này là $0$. Do đó ta có thể cố định thừa số bằng giá trị tại $1$.

::: definition def:frob-legendre-poly (Đa thức Legendre)
Với $n = 0, 1, 2, \dots$, các **đa thức Legendre** $P_n$ là các nghiệm đa thức của @eq:frob-legendre với $\lambda = n(n + 1)$ và $P_n(1) = 1$.
:::

::: lean def:frob-legendre-poly
:::

Sáu đa thức đầu tiên là
$$ \begin{aligned} P_0 &= 1 , & P_1 &= t , & P_2 &= \tfrac12 (3t^2 - 1) , \\ P_3 &= \tfrac12 (5t^3 - 3t) , & P_4 &= \tfrac18 (35 t^4 - 30 t^2 + 3) , & P_5 &= \tfrac18 (63 t^5 - 70 t^3 + 15 t) . \end{aligned} $$
$P_n$ có cùng tính chẵn lẻ với $n$ và có bậc $n$. @fig:frob-legendre vẽ các đa thức này. Mỗi $P_n$ có $n$ không điểm trong $(-1, 1)$, và $|P_n| \le 1$ ở đó.

::: figure fig:frob-legendre {fig=n4-frob-legendre width=0.9}
Các đa thức Legendre từ $P_0$ tới $P_5$ trên $[-1, 1]$. Tất cả có giá trị $1$ tại $t = 1$ và giá trị $(-1)^n$ tại $t = -1$. $P_n$ có $n$ không điểm đơn trong $(-1, 1)$, và các không điểm của $P_n$ và $P_{n+1}$ xen kẽ nhau.
:::

Các hệ số là số hữu tỉ, và một chương trình có thể tính chúng chính xác. Hàm `Legendre` của gói `series` chạy @eq:frob-legendre-recurrence trong số học hữu tỉ, từ $a_0 = 1$ hoặc $a_1 = 1$, rồi chia cho tổng các hệ số, tức giá trị tại $1$:

```go file=examples/N4/series/series.go region=legendre
a[n%2].SetInt64(1)
for k := n % 2; k+2 <= n; k += 2 {
    r := big.NewRat(int64((k-n)*(k+n+1)), int64((k+2)*(k+1)))
    a[k+2].Mul(a[k], r)
}
sum := new(big.Rat)
for _, c := range a {
    sum.Add(sum, c)
}
for _, c := range a {
    c.Quo(c, sum)
}
```

Bài kiểm thử của nó kiểm tra $P_5$ ở trên và $P_4(0) = \frac38$.

## Công thức Rodrigues

Có một dạng đóng của $P_n$ dưới dạng một đạo hàm.

::: proposition prop:frob-rodrigues (Công thức Rodrigues)
Với $n \ge 0$,
$$ P_n(t) = \frac{1}{2^n \, n!} \, \frac{d^n}{dt^n} (t^2 - 1)^n . $$ {#eq:frob-rodrigues}
:::

::: proof
Đặt $u = (t^2 - 1)^n$. Khi đó $u' = 2n t (t^2 - 1)^{n-1}$, nên
$$ (t^2 - 1) \, u' = 2n t \, u . $$
Lấy đạo hàm hai vế $n + 1$ lần bằng quy tắc Leibniz. Chỉ ba số hạng đầu ở vế trái và hai số hạng đầu ở vế phải còn lại, vì $(t^2 - 1)''' = 0$ và $t'' = 0$:
$$ (t^2 - 1) u^{(n+2)} + 2(n + 1) t \, u^{(n+1)} + n(n + 1) u^{(n)} = 2n t \, u^{(n+1)} + 2n(n + 1) u^{(n)} . $$
Với $v = u^{(n)}$, đây là $(t^2 - 1) v'' + 2t v' - n(n + 1) v = 0$, tức @eq:frob-legendre với $\lambda = n(n + 1)$ nhân với $-1$. Vậy $v$ là một nghiệm đa thức bậc $n$. Không gian các nghiệm đa thức có số chiều $1$, vì một trong hai chuỗi của @eq:frob-legendre-recurrence không dừng, nên $v$ là một bội của $P_n$. Để tìm thừa số, viết $u = (t - 1)^n (t + 1)^n$. Trong đạo hàm cấp $n$ theo quy tắc Leibniz, mọi số hạng trừ một số hạng đều giữ một thừa số $t - 1$. Số hạng còn lại là $n! \, (t + 1)^n$, nên $v(1) = 2^n n!$.
:::

## Tính trực giao

Số hạng $(1 - t^2) y'' - 2t y'$ là đạo hàm $\big( (1 - t^2) y' \big)'$, nên phương trình Legendre có thể viết thành
$$ \big( (1 - t^2) P_n' \big)' + n(n + 1) P_n = 0 . $$ {#eq:frob-legendre-selfadjoint}
Dạng này cho một hệ thức tích phân giữa các $P_n$ khác nhau.

::: theorem thm:frob-legendre-orthogonal (Tính trực giao của các đa thức Legendre)
Với $m \ne n$,
$$ \int_{-1}^{1} P_m(t) P_n(t) \, dt = 0 . $$
:::

::: proof
Nhân @eq:frob-legendre-selfadjoint với $P_m$, nhân cùng phương trình đó cho $P_m$ với $P_n$, rồi trừ:
$$ \big( (1 - t^2) P_n' \big)' P_m - \big( (1 - t^2) P_m' \big)' P_n = \big( m(m + 1) - n(n + 1) \big) P_m P_n . $$
Theo quy tắc tích, vế trái là đạo hàm của $(1 - t^2)(P_n' P_m - P_m' P_n)$. Lấy tích phân trên $[-1, 1]$. Thừa số $1 - t^2$ bằng không ở cả hai đầu, nên vế trái cho $0$. Vì $m(m + 1) \ne n(n + 1)$ khi $m \ne n \ge 0$, tích phân của $P_m P_n$ bằng $0$.
:::

::: lean thm:frob-legendre-orthogonal
:::

Với công thức Rodrigues và tích phân từng phần, ta tìm được các chuẩn,
$$ \int_{-1}^{1} P_n(t)^2 \, dt = \frac{2}{2n + 1} , $$ {#eq:frob-legendre-norm}
trong @exr:frob-legendre-norm. Theo ngôn ngữ của A2, các $P_n$ là một cơ sở trực giao của các đa thức với tích trong $\langle f, g \rangle = \int_{-1}^1 f g \, dt$. Các $P_n$ thu được từ $1, t, t^2, \dots$ bằng quá trình Gram-Schmidt, sai khác các thừa số, vì $P_n$ có bậc $n$ và trực giao với mọi đa thức bậc thấp hơn. Một đa thức $f$ bậc $N$ bằng $\sum_{n \le N} c_n P_n$ với $c_n = \frac{2n + 1}{2} \int_{-1}^1 f P_n \, dt$.

::: check chk:frob-legendre
1. Dùng @eq:frob-legendre-recurrence để tìm $P_3$ từ $a_1 = 1$, và chuẩn hóa nó.
2. Kiểm tra trực tiếp $\int_{-1}^1 P_1 P_3 \, dt = 0$.
3. Viết $t^2$ thành một tổ hợp của $P_0$ và $P_2$.
:::
