---
title: Đảo thời gian và các mạng
source: content/P4-stochastic-processes/06-chains-queues/08-ctq-networks.md
source_hash: "7cf5f9a8"
translator: agent
reviewed_by: ""
---

Thời gian đảo ngược cho thấy phân phối của các lần rời đi khỏi một hàng đợi: một lần rời đi là một lần đến trong cuộn phim chiếu ngược.

## Các xích đảo thời gian {#sec:ctq-reversal}

::: definition def:ctq-reversal (Đảo thời gian)
Cho $Q$ tối giản và hồi quy dương với phân phối dừng $\pi$. Ma trận Q đảo thời gian có các phần tử
$$ \hat q(x, y) = \frac{\pi(y) \, q(y, x)}{\pi(x)} \quad (x, y \in S) . $$
Cho $X_0 \sim \pi$ và $T > 0$. **Đảo thời gian của xích** trên $[0, T]$ là quá trình $\hat X_t = \lim_{s \uparrow T - t} X_s$ với $0 \le t < T$, và $\hat X_T = X_0$.
:::

::: lean def:ctq-reversal
:::

Các giới hạn trái làm cho quỹ đạo của $\hat X$ liên tục phải. Tại một thời điểm cố định $t$, chúng không thay đổi gì, vì xác suất có một bước nhảy tại một thời điểm cố định bằng $0$.

::: proposition prop:ctq-reversal (Xích đảo thời gian) {lean="none: thư viện này chỉ có các tốc độ, chưa có phân phối của quá trình đảo ngược"}
Ma trận $\hat Q$ là một ma trận Q tối giản với $\hat q(x) = q(x)$ và $\pi \hat Q = 0$, và nó không bùng nổ. Quá trình $\hat X$ là xích tối tiểu với ma trận Q là $\hat Q$ và phân phối ban đầu $\pi$ trên $[0, T]$. Nói riêng, nếu [[detailed-balance|cân bằng chi tiết]] $\pi(x) q(x, y) = \pi(y) q(y, x)$ đúng với mọi $x \ne y$, thì $\hat X$ có cùng phân phối với $X$ trên $[0, T]$.
:::

::: proof
Phương trình cân bằng @eq:ctq-balance cho $\sum_{y \ne x} \hat q(x, y) = \sum_{y \ne x} \pi(y) q(y, x) / \pi(x) = q(x)$, và số này bằng $-\hat q(x, x)$. Vậy $\hat Q$ là một ma trận Q với $\hat q(x) = q(x)$. Ngoài ra $\sum_x \pi(x) \hat q(x, y) = \pi(y) \sum_x q(y, x) = 0$. Một đường đi với các tốc độ dương đối với $Q$ là một đường đi như vậy đối với $\hat Q$ theo chiều ngược lại, nên $\hat Q$ tối giản.

Lấy các trạng thái $y_0, \ldots, y_n$ và các thời điểm $0 = t_0 < t_1 < \cdots < t_n < t_{n+1} = T$. Như trong @eq:ctq-path-weight, quỹ đạo của $X$ thăm các trạng thái này và nhảy tại $t_1, \ldots, t_n$ có mật độ
$$ \pi(y_0) \prod_{k=1}^{n} q(y_{k-1}, y_k) \, \exp\Big( -\sum_{k=0}^{n} q(y_k) (t_{k+1} - t_k) \Big) . $$
Khi đó quỹ đạo của $\hat X$ thăm $y_n, \ldots, y_0$ với các bước nhảy tại $T - t_n < \cdots < T - t_1$. Xích với ma trận $\hat Q$ xuất phát từ phân phối $\pi$ gán cho quỹ đạo đảo ngược này mật độ có $\pi(y_n) \prod_k \hat q(y_k, y_{k-1})$ thay cho $\pi(y_0) \prod_k q(y_{k-1}, y_k)$ và cùng thừa số mũ, vì $\hat q(x) = q(x)$. Theo định nghĩa, $\pi(y_k) \hat q(y_k, y_{k-1}) = \pi(y_{k-1}) q(y_{k-1}, y_k)$. Ta dùng đẳng thức này với $k = n, n - 1, \ldots, 1$, và hai mật độ bằng nhau. Vậy $\hat X$ và xích với ma trận $\hat Q$ gán cùng một xác suất cho mỗi biến cố có hữu hạn bước nhảy cho đến $T$. Với $\hat X$, các xác suất này có tổng bằng $1$, vì $X$ không bùng nổ. Vậy chúng có tổng bằng $1$ đối với xích kia, và xích này không bùng nổ trước $T$ khi xuất phát từ phân phối $\pi$. Ở đây $\pi > 0$ và $T$ tùy ý, nên $\hat Q$ không bùng nổ.
:::

Một xích sinh tử có phân phối dừng thì thỏa mãn cân bằng chi tiết (@eq:mkv-detailed-balance). Vậy một hàng đợi M/M/c dừng trông giống nhau theo cả hai chiều thời gian. @fig:ctq-reversal cho thấy điều này với một người phục vụ.

::: figure fig:ctq-reversal {fig=p4-ctq-reversal width=1.0 panels=2}
(a) Một quỹ đạo của hàng đợi M/M/1 dừng với $\lambda = 2$ và $\mu = 3$ trên $[0, 10]$, với hạt giống numpy $5$, các lần rời đi của nó được đánh dấu trên trục. (b) Cùng quỹ đạo đó trong thời gian đảo ngược. Các dấu bây giờ là các lần đến.
:::

## Định lý Burke {#sec:ctq-burke}

::: lemma lem:ctq-arrivals (Các lần đến của một hàng đợi) {lean="none: chứng minh cần sự kiện các lần đến Poisson nhìn thấy trung bình theo thời gian trong thời gian liên tục, mà Lean chưa có"}
Cho $X$ là một xích sinh tử không bùng nổ, có cùng tốc độ sinh $\lambda_k = \lambda > 0$ ở mọi trạng thái. Khi đó các thời điểm của các bước nhảy lên của nó tạo thành một quá trình Poisson cường độ $\lambda$ độc lập với $X_0$.
:::

::: proof
Ta xây dựng xích với hai loại đồng hồ. Một đồng hồ reo cho các lần sinh, với các khoảng cách độc lập có phân phối $\operatorname{Exp}(\lambda)$, và nó không phụ thuộc vào $X_0$. Khi xích đi vào một trạng thái $k \ge 1$, một đồng hồ mới với phân phối $\operatorname{Exp}(\mu_k)$ bắt đầu chạy cho một lần chết. Xích nhảy khi đồng hồ đầu tiên trong hai đồng hồ reo. Theo tính không nhớ, tại mỗi thời điểm nhảy, phần còn lại của đồng hồ sinh có phân phối $\operatorname{Exp}(\lambda)$ và độc lập với quá khứ. Vậy thời gian lưu ở $k$ là giá trị nhỏ nhất của các biến độc lập với các phân phối $\operatorname{Exp}(\lambda)$ và $\operatorname{Exp}(\mu_k)$. Xác suất để nó vượt quá $s$ và sau đó kết thúc bằng một lần sinh là $\int_s^\infty \lambda e^{-(\lambda + \mu_k) u} \, du = e^{-(\lambda + \mu_k) s} \frac{\lambda}{\lambda + \mu_k}$. Vậy thời gian lưu có phân phối $\operatorname{Exp}(\lambda + \mu_k)$, và nó độc lập với hướng của bước nhảy. Đây là các quy tắc của xích tối tiểu. Các lần sinh đến từ đồng hồ sinh, và đồng hồ này là một quá trình Poisson (@thm:mkv-poisson-increments).
:::

::: theorem thm:ctq-burke (Định lý Burke) {lean="none: chứng minh cần tính Markov của xích tối tiểu, mà Lean chưa có"}
Cho $X$ là một hàng đợi M/M/c dừng với cường độ đến $\lambda$, trong đó $\rho < 1$ hoặc $c = \infty$. Gọi $D_t$ là số lần rời đi trong $(0, t]$. Khi đó $(D_t)$ là một quá trình Poisson cường độ $\lambda$, và với mỗi $t$, các lần rời đi $(D_s)_{s \le t}$ cho đến $t$ độc lập với $X_t$.
:::

::: proof
Cố định $T$. Theo @prop:ctq-reversal và cân bằng chi tiết, $\hat X$ trên $[0, T]$ có phân phối của cùng hàng đợi dừng đó. Một lần rời đi của $X$ tại thời điểm $s$ là một bước nhảy lên của $\hat X$ tại thời điểm $T - s$. Theo @lem:ctq-arrivals, các bước nhảy lên của $\hat X$ tạo thành một quá trình Poisson cường độ $\lambda$ trên $[0, T]$, độc lập với $\hat X_0$. Thời gian đảo ngược vẫn giữ cho số điểm trong các khoảng rời nhau độc lập và có phân phối Poisson, nên $D$ là một quá trình Poisson trên $[0, T]$. Sai khác một biến cố có xác suất không, $\hat X_0 = X_T$. Vậy $(D_s)_{s \le T}$ độc lập với $X_T$. Vì $T$ tùy ý, định lý được chứng minh.
:::

Ta gọi kết quả này là **định lý Burke**. Cường độ của các lần rời đi không phụ thuộc vào $\mu$.

::: pitfall pit:ctq-burke (Các lần rời đi trong quá khứ, không phải trong tương lai)
Các lần rời đi sau $t$ không độc lập với $X_t$: từ một hàng đợi trống, lần rời đi tiếp theo đến muộn hơn. Trong một mô phỏng hàng đợi M/M/1 với $\lambda = 2$ và $\mu = 3$, với hạt giống $1$, ta đếm số lần rời đi trong khoảng $80\,000$ khoảng thời gian độ dài $5$. Hệ số tương quan giữa số đếm và trạng thái ở cuối khoảng là $0.0002$. Với trạng thái ở đầu khoảng, hệ số này là $0.516$.
:::

Bây giờ cho các lần rời đi của một hàng đợi dừng đi vào một hàng đợi thứ hai, có các lần phục vụ độc lập riêng. Theo định lý Burke, hàng đợi thứ hai có các lần đến Poisson cường độ $\lambda$. Theo @exr:ctq-series, số khách trong hai hàng đợi tại cùng một thời điểm độc lập với nhau, mặc dù mỗi khách hàng của hàng đợi thứ hai đều đến từ hàng đợi thứ nhất.

## Các mạng Jackson {#sec:ctq-jackson}

Trong một mạng (@fig:ctq-jackson), khách hàng cũng có thể quay lại một trạm trước đó. Định lý Burke không bao quát trường hợp này, nhưng dạng tích vẫn còn đúng.

::: definition def:ctq-jackson (Mạng Jackson)
Một **mạng Jackson** có các trạm $1, \ldots, N$. Trạm $i$ có $c_i$ người phục vụ với tốc độ phục vụ $\mu_i$, và nhận khách hàng từ bên ngoài theo một quá trình Poisson cường độ $\alpha_i \ge 0$. Một khách hàng đã xong ở $i$ đi đến trạm $j \ne i$ với xác suất $r_{ij}$, và rời khỏi mạng với xác suất $r_{i0} = 1 - \sum_j r_{ij}$. Mọi lần đến, lần phục vụ và lộ trình đều độc lập. Mạng là mạng mở nếu từ mỗi trạm, một khách hàng có thể rời khỏi mạng, có thể sau vài lần di chuyển.
:::

::: lean def:ctq-jackson
:::

Trạng thái là $x = (x_1, \ldots, x_N)$, số khách hàng ở các trạm. Ta đặt $r_{ii} = 0$ và viết $\mu_i(k) = \mu_i \min(k, c_i)$, và $e_i$ cho vectơ đơn vị thứ $i$. Các tốc độ là
$$ q(x, x + e_i) = \alpha_i, \quad q(x, x - e_i + e_j) = \mu_i(x_i) r_{ij}, \quad q(x, x - e_i) = \mu_i(x_i) r_{i0} . $$ {#eq:ctq-jackson-rates}
Nếu mạng ở trạng thái cân bằng, khách hàng đi qua trạm $i$ với cường độ $\lambda_i$ thỏa mãn
$$ \lambda_j = \alpha_j + \sum_{i=1}^{N} \lambda_i r_{ij} \quad (j = 1, \ldots, N) . $$ {#eq:ctq-traffic}
Đây là các phương trình lưu lượng. Trong một mạng mở, chúng có đúng một nghiệm. Thật vậy, đặt $R = (r_{ij})$. Từ mỗi trạm, sau $N$ lần di chuyển, một khách hàng đã rời khỏi mạng với một xác suất dương. Vậy các tổng hàng của $R^N$ nhỏ hơn $1$, và $R^n \to 0$ nhanh theo cấp số nhân. Khi đó $I - R$ khả nghịch, và $\lambda = \alpha (I - R)^{-1} = \alpha \sum_n R^n \ge 0$.

::: proposition prop:ctq-jackson (Dạng tích) {lean="none: dạng tích cần các phương trình lưu lượng và một phép kiểm tra dài các phương trình cân bằng, mà Lean chưa có"}
Cho một mạng Jackson mở, và cho nghiệm của @eq:ctq-traffic thỏa mãn $0 < \lambda_i < c_i \mu_i$ với mỗi $i$. Khi đó xích với các tốc độ @eq:ctq-jackson-rates tối giản, không bùng nổ và hồi quy dương. Phân phối dừng của nó là
$$ \pi(x) = \prod_{i=1}^{N} \pi_i(x_i) , $$
trong đó $\pi_i$ là phân phối dừng của hàng đợi M/M/$c_i$ với cường độ đến $\lambda_i$ và tốc độ phục vụ $\mu_i$.
:::

::: proof
Các tốc độ không vượt quá $\sum_i (\alpha_i + c_i \mu_i)$, nên không có sự bùng nổ. Từ mỗi trạng thái, mạng có thể trở nên trống, vì các khách hàng có thể lần lượt rời đi. Từ trạng thái trống, mạng có thể đến được mỗi $x$. Thật vậy, vì $\lambda_i > 0$, một khách hàng từ bên ngoài có thể đến được trạm $i$, và các khách hàng có thể lần lượt được đưa vào. Vậy xích tối giản. Theo @thm:ctq-invariant, chỉ còn phải chứng minh $\pi Q = 0$.

Ta đoán xích đảo thời gian. Gọi $\hat q$ là các tốc độ @eq:ctq-jackson-rates của mạng có cùng các trạm và $\hat \alpha_i = \lambda_i r_{i0}$, $\hat r_{ij} = \lambda_j r_{ji} / \lambda_i$ và $\hat r_{i0} = \alpha_i / \lambda_i$. Theo @eq:ctq-traffic, $\hat r_{i0} + \sum_j \hat r_{ij} = 1$. Ta kiểm tra rằng với mọi $x \ne y$
$$ \pi(x) q(x, y) = \pi(y) \hat q(y, x) . $$ {#eq:ctq-kelly}
Theo @eq:ctq-mmc-law, $\pi_i(k) \mu_i(k) = \lambda_i \pi_i(k - 1)$ với $k \ge 1$. Vậy với một trạng thái $w$, ta có $\pi(w + e_i) \, \mu_i(w_i + 1) = \lambda_i \pi(w)$. Có ba loại bước nhảy.

- Từ $w$ đến $w + e_i$: vế trái là $\pi(w) \alpha_i$, và vế phải là $\pi(w + e_i) \mu_i(w_i + 1) \hat r_{i0} = \lambda_i \pi(w) \alpha_i / \lambda_i$.
- Từ $w + e_i$ đến $w$: vế trái là $\lambda_i \pi(w) r_{i0}$, và vế phải là $\pi(w) \hat \alpha_i$.
- Từ $w + e_i$ đến $w + e_j$: vế trái là $\lambda_i \pi(w) r_{ij}$, và vế phải là $\lambda_j \pi(w) \hat r_{ji} = \pi(w) \lambda_i r_{ij}$.

Tổng các tốc độ rời khỏi $x$ cũng bằng nhau. Chúng là $\sum_i \alpha_i + \sum_i \mu_i(x_i)$ đối với $q$ và $\sum_i \lambda_i r_{i0} + \sum_i \mu_i(x_i)$ đối với $\hat q$, và tổng của @eq:ctq-traffic theo $j$ cho $\sum_i \lambda_i r_{i0} = \sum_i \alpha_i$. Tổng của @eq:ctq-kelly theo $x \ne y$ cho $\sum_{x \ne y} \pi(x) q(x, y) = \pi(y) \hat q(y) = \pi(y) q(y)$, chính là $\pi Q = 0$.
:::

::: algorithm alg:ctq-jackson (Các phương trình lưu lượng và dạng tích) {lean="none: chứng minh rằng bộ giải đúng cần các phương trình lưu lượng và ma trận nghịch đảo, mà Lean chưa có"}
```go file=examples/P4/queues/queues.go region=jackson
// Traffic solves the traffic equations l[j] = alpha[j] + sum over i of l[i] r[i][j] of an open network by iteration.
func Traffic(alpha []float64, r [][]float64) []float64 {
    l := append([]float64(nil), alpha...)
    for change := 1.0; change > 1e-14; {
        change = 0
        for j := range l {
            v := alpha[j]
            for i := range l {
                v += l[i] * r[i][j]
            }
            change = max(change, math.Abs(v-l[j])/(1+v))
            l[j] = v
        }
    }
    return l
}

// ProductForm is the stationary probability of the state x of the network with the rates l, mu and c servers.
func ProductForm(l, mu []float64, c, x []int) float64 {
    p := 1.0
    for i := range x {
        p *= MMC(c[i], l[i]/mu[i], x[i])
    }
    return p
}
```
:::

Hàm `Traffic` bắt đầu tại $\alpha$ và lặp lại @eq:ctq-traffic, còn `MMC` cho phân phối @eq:ctq-mmc-law. Với hai trạm nối tiếp, với cường độ $3$ từ bên ngoài vào trạm thứ nhất, hàm trả về $3$ cho cả hai trạm.

::: figure fig:ctq-jackson {fig=p4-ctq-jackson width=1.0}
Một mạng gồm ba trạm, với các cường độ tính theo giờ. Các mũi tên chỉ các dòng chảy giữa các trạm, từ bên ngoài vào và ra khỏi mạng.
:::

::: example ex:ctq-jackson (Một tổng đài hỗ trợ với hai trạm nữa)
Trong @fig:ctq-jackson, các cường độ từ bên ngoài tính theo giờ là $\alpha = (36, 0, 3)$, và $r_{12} = \frac14$, $r_{23} = \frac12$ và $r_{31} = \frac12$. Các phương trình lưu lượng có nghiệm $\lambda = (40, 10, 8)$. Trạm $1$ là tổng đài hỗ trợ với ba nhân viên, mỗi người phục vụ $20$ cuộc gọi một giờ. Các trạm còn lại có mỗi trạm một nhân viên, với các tốc độ $15$ và $16$ một giờ. Vậy các mức tải đưa đến là $2$, $\frac23$ và $\frac12$, đều nhỏ hơn số nhân viên. Xác suất để không có ai trong mạng là $\frac19 \cdot \frac13 \cdot \frac12 = \frac{1}{54}$. Ở trạm $1$, số trung bình bằng số nhân viên bận trung bình cộng với số người gọi đang chờ trung bình, $a + C(3, a) \frac{\rho}{1 - \rho} = 2 + \frac89 = \frac{26}{9}$. Ở hai trạm kia, số này là $2$ và $1$.

Mã Go chạy mạng bằng `Run` trong $10\,000$ giờ, với hạt giống $1$. Các số trung bình là $2.89$, $2.07$ và $1.01$. Trong tỉ lệ $0.301$ của thời gian, mọi nhân viên của trạm $1$ đều bận và trạm $2$ không trống. Dạng tích cho $\frac49 \cdot \frac23 \approx 0.2963$.
:::

Tính độc lập chỉ đúng cho số khách tại một thời điểm, như trong @exr:ctq-series.

::: check chk:ctq-networks
1. Một xích trên ba trạng thái có các tốc độ $q(1, 2) = q(2, 3) = q(3, 1) = 1$ và không có tốc độ nào khác. Hãy tìm $\pi$ và $\hat Q$.
2. Một hàng đợi M/M/2 dừng có $\lambda = 3$ và $\mu = 2$. Xác suất để không có ai rời đi trong một khoảng thời gian độ dài $1$ là bao nhiêu?
3. Trong @ex:ctq-jackson, trạm $2$ phục vụ với tốc độ $10$ một giờ. Điều gì thay đổi?
:::
