---
title: Dạng giải tích
source: content/N7-functional-analysis/04-hahn-banach/02-hahn-analytic.md
source_hash: "7dd7a3dd"
translator: agent
reviewed_by: ""
---

Chuẩn của một mở rộng được kiểm soát bởi bất đẳng thức $F(x) \le \lVert f \rVert \lVert x \rVert$. Vế phải không tuyến tính theo $x$, nhưng nó vẫn có hai tính chất của một hàm tuyến tính: nó dưới cộng tính, và thuần nhất với các hệ số dương. Hahn và Banach nhận ra rằng chứng minh chỉ cần hai tính chất này. Phần ghi chú của N3 đã hứa hẹn các định lý của Hahn và Banach, và mục này chứng minh định lý đầu tiên trong số đó.

## Phiếm hàm dưới tuyến tính

::: definition def:hahn-sublinear (Phiếm hàm dưới tuyến tính)
Cho $X$ là một không gian vectơ thực. Một **phiếm hàm dưới tuyến tính** trên $X$ là một ánh xạ $p \colon X \to \mathbb{R}$ với
$$ p(x + y) \le p(x) + p(y) \quad \text{và} \quad p(t x) = t \, p(x) $$
với mọi $x, y \in X$ và mọi số thực $t \ge 0$.
:::

::: lean def:hahn-sublinear
:::

Một nửa chuẩn trên $X$ là một ánh xạ $p \colon X \to [0, \infty)$ với $p(x + y) \le p(x) + p(y)$ và $p(t x) = |t| \, p(x)$. Nó giống một chuẩn, nhưng cho phép $p(x) = 0$ với $x \ne 0$. Mỗi nửa chuẩn là dưới tuyến tính, nên mỗi chuẩn là dưới tuyến tính. Mỗi phiếm hàm tuyến tính là dưới tuyến tính. Trên $\mathbb{R}^n$, ánh xạ $p(x) = \max(x_1, \dots, x_n)$ là dưới tuyến tính, và nó nhận các giá trị âm. Trên $\ell^\infty$, ánh xạ $p(x) = \limsup_k x_k$ là dưới tuyến tính, vì giới hạn trên của một tổng không vượt quá tổng các giới hạn trên. Tổng của hai phiếm hàm dưới tuyến tính là dưới tuyến tính, và giá trị lớn nhất của chúng cũng vậy.

Mỗi $p$ dưới tuyến tính có $p(0) = 0$, bằng cách lấy $t = 0$. Từ $0 = p(x - x) \le p(x) + p(-x)$, ta được $-p(-x) \le p(x)$. Một $F$ tuyến tính với $F \le p$ cũng có $F(x) = -F(-x) \ge -p(-x)$. Vậy
$$ -p(-x) \le F(x) \le p(x) \quad \text{với mọi } x . $$
Với một chuẩn, điều này nói rằng $|F(x)| \le \lVert x \rVert$. Đồ thị của một $p$ dưới tuyến tính trên $\mathbb{R}^2$ là một nón lồi có đỉnh tại gốc tọa độ. Một $F$ tuyến tính với $F \le p$ có đồ thị là một mặt phẳng qua gốc tọa độ, và mặt phẳng này nằm dưới nón, như trong @fig:hahn-sublinear.

::: figure fig:hahn-sublinear {fig=n7-hahn-sublinear width=0.6}
Đồ thị của phiếm hàm dưới tuyến tính $p(x, y) = \lVert (x, y) \rVert_2$ là một nón, và đồ thị của phiếm hàm tuyến tính $F(x, y) = 0.5 x + 0.3 y$ là một mặt phẳng. Mặt phẳng nằm dưới nón, vì $F(x, y) \le \sqrt{0.34} \, \lVert (x, y) \rVert_2$, và hai đồ thị chỉ gặp nhau tại gốc tọa độ.
:::

## Một bước mở rộng

Chứng minh mở rộng $f$ thêm từng chiều một. Mệnh đề tiếp theo tìm mọi giá trị mà một bước có thể cho.

::: proposition prop:hahn-one-step (Một bước)
Cho $p$ là một phiếm hàm dưới tuyến tính trên một không gian vectơ thực $X$, $M$ là một không gian con, và $f$ là một phiếm hàm tuyến tính trên $M$ với $f \le p$ trên $M$. Cho $x_0 \in X$ với $x_0 \notin M$, và đặt
$$ a = \sup_{y \in M} \big( f(y) - p(y - x_0) \big) , \qquad b = \inf_{z \in M} \big( p(z + x_0) - f(z) \big) . $$
Khi đó $a$ và $b$ là các số thực với $a \le b$. Với $c$ thực, phiếm hàm $F(m + t x_0) = f(m) + t c$ trên $M + \mathbb{R} x_0$ có $F \le p$ đúng khi $a \le c \le b$.
:::

::: proof
Cho $y, z \in M$. Khi đó
$$ f(y) + f(z) = f(y + z) \le p(y + z) = p\big( (y - x_0) + (z + x_0) \big) \le p(y - x_0) + p(z + x_0) . $$
Vậy $f(y) - p(y - x_0) \le p(z + x_0) - f(z)$. Vế trái không phụ thuộc vào $z$, và vế phải không phụ thuộc vào $y$. Lấy cận trên đúng theo $y$ và cận dưới đúng theo $z$. Mỗi vế bị chặn bởi một giá trị thực của vế kia, nên $a$ và $b$ là số thực, và $a \le b$.

Mỗi vectơ của $M + \mathbb{R} x_0$ có đúng một dạng $m + t x_0$ với $m \in M$, vì $x_0 \notin M$. Vậy $F$ xác định tốt và tuyến tính. Điều kiện $F \le p$ nói rằng $f(m) + t c \le p(m + t x_0)$ với mọi $m \in M$ và mọi số thực $t$. Với $t = 0$, đây là $f \le p$ trên $M$, điều này đúng. Với $t > 0$, chia cho $t$ và đặt $z = m/t$. Điều kiện trở thành $f(z) + c \le p(z + x_0)$ với mọi $z \in M$, tức là $c \le b$. Với $t < 0$, chia cho $s = -t > 0$ và đặt $y = m/s$. Điều kiện trở thành $f(y) - c \le p(y - x_0)$ với mọi $y \in M$, tức là $c \ge a$. Vậy $F \le p$ đúng khi $a \le c \le b$.
:::

::: lean prop:hahn-one-step
:::

Với ví dụ mở đầu, lấy $X = \mathbb{R}^2$, $M$ là trục thứ nhất, $f(t, 0) = t$, $x_0 = (0, 1)$ và $p$ là chuẩn. Với $z = y = (t, 0)$, hai cận là
$$ b = \inf_t \big( p(t, 1) - t \big) , \qquad a = \sup_t \big( t - p(t, -1) \big) . $$
Với $\lVert \cdot \rVert_1$, ta được $p(t, 1) - t = |t| + 1 - t \ge 1$, với dấu bằng khi $t \ge 0$, nên $b = 1$, và tương tự $a = -1$. Với $\lVert \cdot \rVert_2$, ta được $\sqrt{t^2 + 1} - t > 0$, với giới hạn $0$ khi $t \to \infty$, nên $b = 0$. Tương tự $a = 0$. @fig:hahn-one-step cho thấy hai đường cong.

::: figure fig:hahn-one-step {fig=n7-hahn-one-step width=0.95}
Đường cong trên là $p(t, 1) - t$ và đường cong dưới là $t - p(t, -1)$, với $\lVert \cdot \rVert_1$ ở bên trái và $\lVert \cdot \rVert_2$ ở bên phải. Các giá trị được phép của $c$ nằm trên đường cong dưới và dưới đường cong trên với mọi $t$. Với $\lVert \cdot \rVert_1$, chúng lập thành dải $[-1, 1]$. Với $\lVert \cdot \rVert_2$, hai đường cong tiến tới $0$ từ hai phía, và chỉ còn lại $c = 0$.
:::

## Tính một bước

Trong $\mathbb{R}^n$, một phiếm hàm dưới tuyến tính có dạng $p(x) = \max_j \langle u_j, x \rangle$ với hữu hạn vectơ $u_1, \dots, u_r$ được gọi là đa diện. Các chuẩn $\lVert \cdot \rVert_1$ và $\lVert \cdot \rVert_\infty$ là đa diện. Chẳng hạn, $\lVert x \rVert_1$ trên $\mathbb{R}^2$ là giá trị lớn nhất của $\pm x_1 \pm x_2$. Với một $p$ đa diện và một đường thẳng $M = \mathbb{R} m$, khoảng của @prop:hahn-one-step có một công thức hữu hạn.

Đặt $f(t m) = t \varphi$. Đặt $a_j = \langle u_j, m \rangle - \varphi$ và $b_j = \langle u_j, x_0 \rangle$. Khi đó
$$ p(t m + x_0) - t \varphi = \max_j (a_j t + b_j) , \qquad t \varphi - p(t m - x_0) = - \max_j (a_j t - b_j) . $$
Vậy cả hai đầu mút của khoảng đều là giá trị nhỏ nhất của một hàm $g(t) = \max_j (a_j t + \beta_j)$, với $\beta_j = b_j$ cho $b$ và $\beta_j = -b_j$ cho $-a$. Điều kiện $f \le p$ trên $M$ nói rằng $t \varphi \le \max_j \langle u_j, m \rangle t$ với mọi số thực $t$. Vậy có một $a_j \ge 0$ và có một $a_k \le 0$.

Hàm $g$ lồi và tuyến tính từng khúc, với độ dốc lớn nhất $\ge 0$ và độ dốc nhỏ nhất $\le 0$. Vậy nó bị chặn dưới và đạt giá trị nhỏ nhất tại một điểm $t_*$ nào đó. Tại $t_*$, trong các khúc đạt giá trị $g(t_*)$ có một khúc có độ dốc $\ge 0$ và một khúc có độ dốc $\le 0$, vì nếu không thì một dịch chuyển nhỏ của $t$ sẽ làm $g$ giảm. Nếu một trong hai khúc có độ dốc $0$, thì $g(t_*) = \beta_j$. Nếu không, một khúc đi lên $j$ và một khúc đi xuống $k$ cắt nhau tại $t_*$, và $g(t_*)$ là giá trị chung của chúng
$$ v_{jk} = \frac{a_j \beta_k - a_k \beta_j}{a_j - a_k} . $$
Ngược lại, $g \ge \beta_j$ với mỗi $j$ có $a_j = 0$, và $g \ge v_{jk}$ với mỗi cặp có $a_j > 0 > a_k$, vì giá trị lớn nhất của hai khúc nhỏ nhất tại giao điểm của chúng. Vậy $\min g$ là số lớn nhất trong các số này.

::: algorithm alg:hahn-one-step (Một bước với một phiếm hàm dưới tuyến tính đa diện)
1. cho các vectơ $u_1, \dots, u_r$ trong $\mathbb{R}^n$, một vectơ $m \ne 0$, một số $\varphi$ với $\min_j \langle u_j, m \rangle \le \varphi \le \max_j \langle u_j, m \rangle$, và $x_0 \notin \mathbb{R} m$
2. đặt $a_j = \langle u_j, m \rangle - \varphi$ và $b_j = \langle u_j, x_0 \rangle$ với mỗi $j$
3. với các số $\beta_j$, cho $\mu(\beta)$ là số lớn nhất trong các $\beta_j$ có $a_j = 0$ và các $v_{jk}$ có $a_j > 0 > a_k$
4. trả về khoảng $[-\mu(-b), \mu(b)]$
:::

```go file=examples/N7/hahnbanach/hahnbanach.go region=infmax
best := math.Inf(-1)
for j := range a {
    if a[j] == 0 {
        best = math.Max(best, b[j])
    }
    for k := range a {
        if a[j] > 0 && a[k] < 0 {
            // the value where the rising piece j meets the falling piece k
            best = math.Max(best, (a[j]*b[k]-a[k]*b[j])/(a[j]-a[k]))
        }
    }
}
return best
```

```go file=examples/N7/hahnbanach/hahnbanach.go region=onestep
a := make([]float64, len(u))
b := make([]float64, len(u))
nb := make([]float64, len(u))
for j, uj := range u {
    var um, ux float64
    for i := range uj {
        um += uj[i] * m[i]
        ux += uj[i] * x0[i]
    }
    a[j], b[j], nb[j] = um-phi, ux, -ux
}
hi = infMax(a, b)   // inf over t of p(t m + x0) - t phi
lo = -infMax(a, nb) // sup over t of t phi - p(t m - x0)
return lo, hi
```

Với ví dụ mở đầu và $\lVert \cdot \rVert_1$, bốn vectơ $(\pm 1, \pm 1)$, $m = (1, 0)$, $\varphi = 1$ và $x_0 = (0, 1)$ cho khoảng $[-1, 1]$. Với $\lVert \cdot \rVert_\infty$, bốn vectơ $(\pm 1, 0)$ và $(0, \pm 1)$ cho $[0, 0]$. Cả hai đều khớp với @ex:hahn-plane. Chương trình dùng mỗi cặp khúc một lần, nên nó cần khoảng $r^2$ bước.

## Định lý

Bước mở rộng không bao giờ thất bại, vì khoảng của nó không bao giờ rỗng. Để đi tới toàn bộ $X$, nói chung ta cần vô hạn bước, và bổ đề Zorn (@thm:fld-zorn) ghép chúng lại với nhau.

::: theorem thm:hahn-dominated (Định lý Hahn-Banach)
Cho $p$ là một phiếm hàm dưới tuyến tính trên một không gian vectơ thực $X$, $M$ là một không gian con của $X$, và $f$ là một phiếm hàm tuyến tính trên $M$ với $f \le p$ trên $M$. Khi đó có một phiếm hàm tuyến tính $F$ trên $X$ với $F = f$ trên $M$ và $F \le p$ trên $X$.
:::

::: proof
Cho $\mathcal{P}$ là tập các cặp $(N, g)$, trong đó $N$ là một không gian con với $M \subseteq N$, và $g$ là một phiếm hàm tuyến tính trên $N$ với $g = f$ trên $M$ và $g \le p$ trên $N$. Viết $(N, g) \preceq (N', g')$ khi $N \subseteq N'$ và $g' = g$ trên $N$. Đây là một thứ tự bộ phận trên $\mathcal{P}$, và $(M, f) \in \mathcal{P}$.

Cho $\mathcal{C}$ là một xích trong $\mathcal{P}$. Nếu $\mathcal{C}$ rỗng, $(M, f)$ là một cận trên. Nếu không, cho $N_1$ là hợp của các không gian con $N$ của các cặp trong $\mathcal{C}$. Hai vectơ bất kỳ của $N_1$ nằm trong cùng một không gian con $N$ của xích, vì xích được sắp thứ tự toàn phần. Vậy $N_1$ là một không gian con. Với $x \in N_1$, đặt $g_1(x) = g(x)$ với một cặp $(N, g)$ bất kỳ của xích có $x \in N$. Hai cặp như vậy so sánh được, nên chúng cho cùng một giá trị. Tương tự, $g_1$ tuyến tính, $g_1 = f$ trên $M$, và $g_1 \le p$. Vậy $(N_1, g_1) \in \mathcal{P}$ là một cận trên của $\mathcal{C}$.

Theo bổ đề Zorn, $\mathcal{P}$ có một phần tử tối đại $(N, g)$. Giả sử $N \ne X$, và cho $x_0 \in X$ với $x_0 \notin N$. @prop:hahn-one-step mở rộng $g$ lên $N + \mathbb{R} x_0$ mà vẫn nằm dưới $p$. Điều này cho một phần tử lớn hơn của $\mathcal{P}$, mâu thuẫn với tính tối đại. Vậy $N = X$, và $F = g$ là phiếm hàm cần tìm.
:::

::: lean thm:hahn-dominated
:::

@thm:hahn-dominated là **định lý Hahn-Banach** ở dạng giải tích. Chứng minh không cho công thức nào cho $F$, và nói chung $F$ không duy nhất.

## Không gian khả li

Khi $X$ là một không gian định chuẩn khả li, đếm được bước là đủ, và không cần bổ đề Zorn.

::: proposition prop:hahn-separable-case (Không gian khả li)
Cho $X$ là một không gian định chuẩn khả li, $M$ là một không gian con, và $f \in M^*$. Khi đó có một $F \in X^*$ với $F = f$ trên $M$ và $\lVert F \rVert = \lVert f \rVert$. Chứng minh không dùng dạng nào của tiên đề chọn.
:::

::: proof
Đặt $p(x) = \lVert f \rVert \lVert x \rVert$. Khi đó $p$ dưới tuyến tính và $f \le p$ trên $M$. Cho $(x_n)_{n \ge 1}$ là một dãy trù mật trong $X$. Đặt $M_0 = M$ và $f_0 = f$, và đặt $M_n = M_{n-1} + \mathbb{R} x_n$. Nếu $x_n \in M_{n-1}$, đặt $f_n = f_{n-1}$. Nếu không, cho $f_n$ là mở rộng của @prop:hahn-one-step với $c = b$, đầu mút trên của khoảng. Khi đó $f_n \le p$ trên $M_n$, và $f_n = f_{n-1}$ trên $M_{n-1}$.

Hợp $D$ của các không gian con $M_n$ là một không gian con, và các $f_n$ xác định một phiếm hàm tuyến tính $F_0$ duy nhất trên $D$ với $F_0 \le p$. Vậy $|F_0(x)| \le \lVert f \rVert \lVert x \rVert$ trên $D$. Không gian con $D$ chứa mọi $x_n$, nên nó trù mật trong $X$. Theo Mục 4.1, $F_0$ có một mở rộng $F \in X^*$ với $\lVert F \rVert = \lVert F_0 \rVert \le \lVert f \rVert$. Ngoài ra $\lVert F \rVert \ge \lVert f \rVert$, vì $F$ mở rộng $f$. Mỗi bước dùng một quy tắc, không dùng một sự lựa chọn, nên không có dạng nào của tiên đề chọn tham gia vào.
:::

::: lean prop:hahn-separable-case
:::

## Không gian phức

Trên một không gian vectơ phức, một phiếm hàm tuyến tính phức được xác định bởi phần thực của nó. Với ý tưởng này, Bohnenblust và Sobczyk đã chuyển định lý sang các không gian phức [@bohnenblustsobczyk1938]. Ở đây $p$ phải là một nửa chuẩn, để $p(\lambda x) = |\lambda| p(x)$ với mọi $\lambda$ phức.

::: theorem thm:hahn-complex (Định lý Hahn-Banach phức)
Cho $X$ là một không gian vectơ phức, $p$ là một nửa chuẩn trên $X$, $M$ là một không gian con, và $f$ là một phiếm hàm tuyến tính phức trên $M$ với $|f| \le p$ trên $M$. Khi đó có một phiếm hàm tuyến tính phức $F$ trên $X$ với $F = f$ trên $M$ và $|F| \le p$ trên $X$.
:::

::: proof
Xem $X$ và $M$ như các không gian vectơ thực. Phần thực $u = \operatorname{Re} f$ là tuyến tính thực trên $M$, và $u \le |f| \le p$. Theo @thm:hahn-dominated, có một $U$ tuyến tính thực trên $X$ với $U = u$ trên $M$ và $U \le p$. Đặt
$$ F(x) = U(x) - i \, U(i x) . $$

Ánh xạ $F$ cộng tính và thuần nhất thực, vì $U$ có các tính chất đó. Ngoài ra $F(i x) = U(i x) - i U(-x) = i \big( U(x) - i U(i x) \big) = i F(x)$. Vậy $F$ tuyến tính phức. Với $x \in M$, phần ảo của $f(x)$ là $\operatorname{Im} f(x) = - \operatorname{Re} \big( i f(x) \big) = - u(i x)$. Vậy $f(x) = u(x) - i u(i x) = F(x)$.

Cho $x \in X$, và viết $F(x) = |F(x)| e^{i \theta}$ với $\theta$ thực. Khi đó $F(e^{-i \theta} x) = |F(x)|$ là số thực, nên nó bằng phần thực $U(e^{-i \theta} x)$ của nó. Do đó
$$ |F(x)| = U(e^{-i \theta} x) \le p(e^{-i \theta} x) = p(x) . $$
:::

::: lean thm:hahn-complex
:::

Mọi kết quả của các mục tiếp theo đều có dạng phức, với cùng các chứng minh và định lý này thay cho @thm:hahn-dominated. Ta chỉ dùng vô hướng thực.

::: check chk:hahn-analytic
1. Những ánh xạ nào sau đây trên $\mathbb{R}^2$ là dưới tuyến tính: $|x| + 2|y|$, $\max(x, 0)$, $x^2 + y^2$, $|x - y| - x$?
2. Cho $p(x, y) = \max(x, y)$ trên $\mathbb{R}^2$, $M$ là trục thứ nhất, và $f(t, 0) = \varphi t$. Với những $\varphi$ nào thì $f \le p$ trên $M$? Với $\varphi = \frac12$ và $x_0 = (0, 1)$, tìm khoảng của @prop:hahn-one-step.
3. Trong chứng minh của @thm:hahn-dominated, ta dùng điều $\mathcal{C}$ là một xích ở đâu?
:::
