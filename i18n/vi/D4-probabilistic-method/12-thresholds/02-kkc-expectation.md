---
title: "Ngưỡng kỳ vọng"
source: content/D4-probabilistic-method/12-thresholds/02-kkc-expectation.md
source_hash: "b0e137d3"
translator: agent
reviewed_by: ""
---

Cận dưới dễ nhất cho một ngưỡng là phương pháp mômen bậc nhất của Chương 4. Nếu số trung bình các phần tử tối tiểu nằm trong $X_p$ nhiều nhất là $1/2$ thì theo bất đẳng thức Markov $\mu_p(\mathcal{F}) \le 1/2$, và do đó $p \le p_c(\mathcal{F})$. Phần mở đầu đã cho thấy cận này có thể yếu. Một đỉnh không nằm trong bộ ba được chọn nào đã ngăn một cặp ghép hoàn hảo từ rất lâu trước khi số trung bình các cặp ghép đạt tới $1$. Cách sửa là đếm những tập khác, chứ không đếm các phần tử tối tiểu.

## Phủ

::: definition def:kkc-cover (Phủ, $p$-nhỏ, ngưỡng kỳ vọng)
Cho $\mathcal{F}$ là một họ tăng không tầm thường gồm các tập con của một tập hữu hạn $X$, với họ các phần tử tối tiểu $\mathcal{H}$. Một *phủ* của $\mathcal{F}$ là một họ $\mathcal{G}$ các tập con của $X$ sao cho mỗi $S \in \mathcal{H}$ chứa một phần tử của $\mathcal{G}$. *Chi phí* của nó tại $p$ là $\sum_{T \in \mathcal{G}} p^{|T|}$. Họ tăng là *$p$-nhỏ* khi nó có một phủ với chi phí tại $p$ nhiều nhất là $1/2$. **Ngưỡng kỳ vọng** $q(\mathcal{F})$ là số $p \in [0, 1]$ lớn nhất mà tại đó $\mathcal{F}$ là $p$-nhỏ.
:::

::: lean def:kkc-cover
:::

Chi phí là một giá trị trung bình: vì $\mathbb{P}(T \subseteq X_p) = p^{|T|}$, chi phí của $\mathcal{G}$ tại $p$ là số trung bình các phần tử của $\mathcal{G}$ nằm trong $X_p$. Vậy $\mathcal{F}$ là $p$-nhỏ khi có một họ sao cho mỗi phần tử của $\mathcal{F}$ chứa một phần tử của họ đó, với số đếm trung bình nhiều nhất là $1/2$. Họ $\mathcal{H}$ là một phủ, và chi phí của nó là cận mômen bậc nhất của phần mở đầu. Xem như các tập có kích thước $1$, $N$ điểm của $X$ cũng tạo thành một phủ, vì mỗi phần tử tối tiểu đều khác rỗng.

Ta kiểm tra rằng số $p$ lớn nhất đó tồn tại. Một phần tử của một phủ không nằm trong phần tử tối tiểu nào thì không phủ gì cả và có thể bỏ đi. Vậy ta có thể chỉ xét các phủ có các phần tử nằm trong các phần tử tối tiểu. Có hữu hạn phủ như vậy, và chi phí của mỗi phủ là một đa thức theo $p$ không giảm trên $[0, 1]$. Vậy chi phí nhỏ nhất $c(p)$ tại $p$ liên tục và không giảm. Tại $p = 0$, phủ $\mathcal{H}$ có chi phí $0$, vì mỗi $S \in \mathcal{H}$ đều khác rỗng. Tại $p = 1$, mỗi phủ có chi phí ít nhất là $1$. Vậy $\mathcal{F}$ là $p$-nhỏ đúng với các $p$ trong một khoảng đóng $[0, q]$ với $0 < q < 1$, và số $q$ này là $q(\mathcal{F})$.

::: theorem thm:kkc-q-le-pc (Ngưỡng kỳ vọng là một cận dưới)
Cho $\mathcal{F}$ là một họ tăng không tầm thường. Nếu $\mathcal{F}$ là $p$-nhỏ thì $\mu_p(\mathcal{F}) \le 1/2$. Nói riêng, $q(\mathcal{F}) \le p_c(\mathcal{F})$.
:::

::: proof
Cho $\mathcal{G}$ là một phủ có chi phí tại $p$ nhiều nhất là $1/2$. Nếu $X_p \in \mathcal{F}$ thì $X_p$ chứa một phần tử tối tiểu $S$, và $S$ chứa một phần tử $T$ của $\mathcal{G}$. Vậy biến cố $X_p \in \mathcal{F}$ nằm trong hợp của các biến cố $T \subseteq X_p$ theo $T \in \mathcal{G}$. Theo cận hợp (@thm:union-bound),
$$ \mu_p(\mathcal{F}) \le \sum_{T \in \mathcal{G}} \mathbb{P}(T \subseteq X_p) = \sum_{T \in \mathcal{G}} p^{|T|} \le \frac{1}{2} . $$
Họ tăng là $q$-nhỏ tại $q = q(\mathcal{F})$, nên $\mu_q(\mathcal{F}) \le 1/2 = \mu_{p_c}(\mathcal{F})$. Vì $\mu_p(\mathcal{F})$ tăng ngặt theo $p$, điều này cho $q(\mathcal{F}) \le p_c(\mathcal{F})$.
:::

::: lean thm:kkc-q-le-pc
:::

::: example ex:kkc-q-small (Ngưỡng kỳ vọng của ba họ tăng)
Xét các họ tăng của @ex:kkc-three-families. Với $\mathcal{F}_1$, phần tử tối tiểu là $\{1, 2\}$, và các phủ cần thử là $\{\{1, 2\}\}$, $\{\{1\}\}$, $\{\{2\}\}$ và $\{\emptyset\}$. Chi phí nhỏ nhất là $p^2$, nên $q(\mathcal{F}_1) = 1/\sqrt{2} = p_c(\mathcal{F}_1)$. Với $\mathcal{F}_2$, các phần tử tối tiểu là $\{1\}$, $\{2\}$ và $\{3\}$, và một phủ có chi phí dưới $1$ phải chứa cả ba. Chi phí của nó là $3p$, nên $q(\mathcal{F}_2) = 1/6$, nhỏ hơn $p_c(\mathcal{F}_2) \approx 0.2063$. Với $\mathcal{F}_3$, ba cặp ghép hoàn hảo của $K_4$ rời nhau. Một phủ rẻ lấy chính mỗi cặp ghép, với chi phí $p^2$, hoặc một cạnh của nó, với chi phí $p$. Khi $p < 1$, các cặp ghép rẻ hơn, nên chi phí nhỏ nhất là $3 p^2$ khi $3 p^2 \le 1$, và $q(\mathcal{F}_3) = 1/\sqrt{6} \approx 0.4082$.
:::

Trong ví dụ, tỉ số $p_c/q$ nhiều nhất là $1.24$. Khoảng cách tăng theo kích thước của các phần tử tối tiểu. Hai dòng cuối của bảng dùng họ tăng gồm các tập con của một lưới giao với mọi hàng, mà ta nghiên cứu ở cuối mục này. Chương trình ở phần tiếp theo tìm các giá trị của $q$, trừ dòng cuối, nơi có $27$ phần tử tối tiểu. Ở đó, chứng minh của @prop:kkc-log-gap cho thấy mỗi phủ có $\sum_T 3^{-|T|} \ge 1$. Ta có thể lấy $|T| \le 3$, nên khi $p \le 1/3$ chi phí ít nhất là $(3p)^3$, và $q = 54^{-1/3}$. @fig:kkc-cover vẽ hai phủ của họ tăng này.

| Họ tăng | $\ell$ | $q$ | $p_c$ |
|---|---|---|---|
| chứa $\{1, 2\}$ | $2$ | $0.7071$ | $0.7071$ |
| giao với $\{1, 2, 3\}$ | $1$ | $0.1667$ | $0.2063$ |
| cặp ghép hoàn hảo của $K_4$ | $2$ | $0.4082$ | $0.4542$ |
| cặp ghép hoàn hảo của $K_6$ | $3$ | $0.3218$ | $0.3857$ |
| giao với cả hai hàng của lưới $2 \times 2$ | $2$ | $0.3536$ | $0.4588$ |
| giao với mọi hàng của lưới $3 \times 3$ | $3$ | $0.2646$ | $0.4092$ |

::: figure fig:kkc-cover {fig=d4-kkc-cover width=1}
Hai bản sao của lưới $3 \times 3$, với các hàng đóng khung, cho họ tăng gồm các tập giao với mọi hàng. Bên trái là một phần tử tối tiểu: một điểm trên mỗi hàng. Có $27$ phần tử như vậy, và phủ gồm tất cả chúng có chi phí $27 p^3$, nhiều nhất là $1/2$ khi $p \le 54^{-1/3} \approx 0.2646$. Bên phải là phủ gồm ba điểm của hàng trên cùng: mỗi phần tử tối tiểu chứa một trong các điểm đó, và chi phí là $3p$, nhiều nhất là $1/2$ khi $p \le 1/6$.
:::

## Tính $q$

Một chương trình tìm chi phí nhỏ nhất $c(p)$ bằng quy hoạch động trên các tập phần tử tối tiểu. Cho $\mathcal{H} = \{h_0, \dots, h_{m-1}\}$. Theo nhận xét trước @thm:kkc-q-le-pc, ta có thể lấy mỗi phần tử $T$ của một phủ nằm trong một $h_j$ nào đó. Với một tập $T$ như vậy, gọi $\mathrm{cov}(T)$ là tập các chỉ số $i$ có $T \subseteq h_i$.

::: algorithm alg:kkc-expectation-threshold (Chi phí nhỏ nhất của một phủ)
1. với mỗi $j < m$ và mỗi $T \subseteq h_j$, lưu cặp $\big( \mathrm{cov}(T), p^{|T|} \big)$ vào danh sách của $j$
2. đặt $[m] = \{0, \dots, m - 1\}$, đặt $best[\emptyset] = 0$, và đặt $best[c] = \infty$ với mỗi $c \subseteq [m]$ khác
3. với mỗi $c \ne [m]$, theo thứ tự tăng như một số nhị phân: gọi $j$ là chỉ số nhỏ nhất không thuộc $c$; với mỗi cặp $(d, w)$ trong danh sách của $j$, đặt $best[c \cup d] = \min(best[c \cup d], best[c] + w)$
4. trả về $best[[m]]$
:::

Vì $j \in d$ và $j \notin c$, tập $c \cup d$ lớn hơn $c$ khi xem như số nhị phân. Vậy mỗi $best[c]$ đã là giá trị cuối cùng khi bước 3 đến $c$. Mỗi giá trị hữu hạn $best[c]$ là chi phí của một họ nào đó phủ các $h_i$ với $i \in c$, nên kết quả ít nhất là $c(p)$. Ngược lại, cho $\mathcal{G}$ là một phủ có chi phí nhỏ nhất với các phần tử nằm trong các phần tử tối tiểu. Bắt đầu từ $c = \emptyset$, và ở mỗi bước gọi $j$ là chỉ số nhỏ nhất không thuộc $c$. Một $T \in \mathcal{G}$ nào đó nằm trong $h_j$, và $T$ chưa được dùng, vì $j \notin c$. Bước 3 đi từ $c$ đến $c \cup \mathrm{cov}(T)$ với chi phí $p^{|T|}$. Đường đi này kết thúc tại $[m]$ sau khi dùng các phần tử khác nhau của $\mathcal{G}$, nên $best[[m]] \le c(p)$.

```go file=examples/D4/thresholds/thresholds.go region=cover-dp
type piece struct {
    cov  int     // the minimal elements that contain T
    cost float64 // p^|T|
}
pieces := make([][]piece, m) // pieces[j]: the sets T inside h[j]; one of them covers h[j]
for j, s := range h {
    for t := s; ; t = (t - 1) & s {
        cov := 0
        for i, u := range h {
            if t&^u == 0 {
                cov |= 1 << i
            }
        }
        pieces[j] = append(pieces[j], piece{cov, math.Pow(p, float64(size(t)))})
        if t == 0 {
            break
        }
    }
}
full := 1<<m - 1
best := make([]float64, full+1) // best[c]: the least cost of a family that covers the members in c
for c := 1; c <= full; c++ {
    best[c] = math.Inf(1)
}
for c := 0; c < full; c++ {
    j := bits.TrailingZeros(uint(^c)) // the first member that c does not cover
    for _, pc := range pieces[j] {
        d := c | pc.cov
        best[d] = min(best[d], best[c]+pc.cost)
    }
}
```

Chương trình tốn nhiều nhất $2^m \sum_j 2^{|h_j|}$ bước, nên nó hợp với các họ nhỏ. Khi đó $q(\mathcal{F})$ là nghiệm của $c(p) = 1/2$, và phương pháp chia đôi của @alg:kkc-critical tìm ra nó, vì $c$ liên tục và không giảm. Các phép kiểm thử so sánh kết quả với một phép tìm kiếm trên mọi phủ, trên $40$ họ ngẫu nhiên.

## Cặp ghép hoàn hảo của $K_n$

Cho $n$ chẵn, và cho $\mathcal{F}$ là họ tăng gồm các tập cạnh của $K_n$ chứa một cặp ghép hoàn hảo. Hai phủ cho các cận dưới của $q(\mathcal{F})$. Mỗi cặp ghép hoàn hảo có một cạnh tại đỉnh $1$, nên $n - 1$ cạnh tại $1$ tạo thành một phủ có chi phí $(n - 1) p$. Có $(n - 1)!! = (n - 1)(n - 3) \cdots 1$ cặp ghép hoàn hảo, và chúng tạo thành một phủ có chi phí $(n - 1)!! \, p^{n/2}$. Vậy
$$ q(\mathcal{F}) \ge \max \Big\{ \frac{1}{2(n - 1)} , \big( 2 (n - 1)!! \big)^{-2/n} \Big\} . $$ {#eq:kkc-pm-q-low}
Theo công thức Stirling, $\big( (n - 1)!! \big)^{2/n}$ gần $n/e$ khi $n$ lớn, nên cận thứ hai gần $e/n$. Trong @sec:kkc-conjecture ta chứng minh $q(\mathcal{F}) < \big( (n - 1)!! \big)^{-2/n}$. Các cận trong công thức Stirling cho $(n - 1)!! > (n/e)^{n/2}$, nên $n \, q(\mathcal{F})$ luôn nhỏ hơn $e$.

Xác suất tới hạn lớn hơn một thừa số cỡ $\ln n$. Một đồ thị có một đỉnh cô lập thì không có cặp ghép hoàn hảo. Tại $p = \ln n / n$, xác suất để $G(n, p)$ không có đỉnh cô lập dần tới $e^{-1}$ (@thm:gnp-isolated-poisson với $c = 0$). Vì $e^{-1} < 1/2$, ta được $\mu_p(\mathcal{F}) < 1/2$ tại $p = \ln n / n$ với mọi $n$ đủ lớn, và do đó $p_c(\mathcal{F}) > \ln n / n$. Theo @prop:gnp-hamilton, $n \, p_c(\mathcal{F}) - \ln n$ dần tới $-\ln \ln 2 \approx 0.367$. @fig:kkc-gap so sánh hai ngưỡng này.

::: figure fig:kkc-gap {fig=d4-kkc-gap width=1}
Hai ngưỡng của các cặp ghép hoàn hảo của $K_n$, nhân với $n$, theo $n$. Dải chứa $n \, q$: cạnh dưới của nó là $n \big( 2(n - 1)!! \big)^{-2/n}$ từ @eq:kkc-pm-q-low, và cạnh trên là $n \big( (n - 1)!! \big)^{-2/n}$ từ @sec:kkc-conjecture. Cả hai đều nằm dưới $e$, đường chấm chấm. Các chấm chỉ $n \, p_c$: chính xác tại $n = 4$ ($1.82$) và $n = 6$ ($2.31$), còn với $n = 8, \dots, 20$ là trung vị của $4000$ mẫu (hạt giống 2026), đạt $3.56$ tại $n = 20$. Đường cong nét đứt là giới hạn $\ln n - \ln \ln 2$.
:::

## Một khoảng cách cỡ $\log \ell$

Ví dụ tiếp theo cho thấy tỉ số $p_c / q$ có thể tăng như $\ln \ell$. Vậy thừa số lôgarit trong định lý của @sec:kkc-park-pham không thể bỏ đi.

::: proposition prop:kkc-log-gap (Các hàng của một lưới) {lean="none: real estimates of `q` and `p_c` for the grid; the proof is long"}
Cho $n \ge 2$, cho $X = [n] \times [n]$, và cho $\mathcal{F}_n$ là họ tăng gồm các tập con của $X$ giao với mỗi hàng $\{i\} \times [n]$. Khi đó $\ell(\mathcal{F}_n) = n$,
$$ \frac{1}{2n} \le q(\mathcal{F}_n) < \frac{1}{n} , \qquad \frac{L}{n + L} \le p_c(\mathcal{F}_n) \le \frac{\ln (2n / \ln 2)}{n} , \qquad L = \ln \frac{n}{\ln 2} . $$
Nói riêng, $p_c(\mathcal{F}_n) / q(\mathcal{F}_n) > n L / (n + L)$, và vế phải tăng như $\ln n$.
:::

::: proof
Các phần tử tối tiểu là các *tập ngang*, tức là $n^n$ tập có một điểm trên mỗi hàng. Vậy $\ell(\mathcal{F}_n) = n$.

Số $n$ điểm của hàng đầu tiên tạo thành một phủ có chi phí $np$, nên $q(\mathcal{F}_n) \ge 1/(2n)$. Với cận trên, cho $S$ là một tập ngang ngẫu nhiên đều: trên mỗi hàng chọn một trong $n$ điểm, đều và độc lập. Cho $T \subseteq X$. Nếu $T$ có hai điểm trên cùng một hàng thì $\mathbb{P}(T \subseteq S) = 0$. Ngược lại, các điểm của $T$ nằm trên $|T|$ hàng khác nhau, và $\mathbb{P}(T \subseteq S) = n^{-|T|}$. Bây giờ cho $\mathcal{G}$ là một phủ bất kỳ. Mỗi tập ngang chứa một phần tử của $\mathcal{G}$, nên
$$ 1 \le \mathbb{E}\big[ \#\{ T \in \mathcal{G} : T \subseteq S \} \big] = \sum_{T \in \mathcal{G}} \mathbb{P}(T \subseteq S) \le \sum_{T \in \mathcal{G}} n^{-|T|} . $$
Vậy mỗi phủ có chi phí ít nhất là $1$ tại $p = 1/n$. Chi phí nhỏ nhất không giảm theo $p$, nên $\mathcal{F}_n$ không là $p$-nhỏ khi $p \ge 1/n$, và $q(\mathcal{F}_n) < 1/n$.

Các hàng rời nhau, nên $\mu_p(\mathcal{F}_n) = \big( 1 - (1 - p)^n \big)^n$. Do đó $p = p_c$ là nghiệm của $(1 - p)^n = a$, trong đó $a = 1 - 2^{-1/n} = 1 - e^{-x}$ với $x = (\ln 2)/n$. Từ $x/(1 + x) \le 1 - e^{-x} \le x$ ta được
$$ \frac{\ln 2}{2n} \le \frac{\ln 2}{n + \ln 2} \le a \le \frac{\ln 2}{n} , $$
trong đó bước đầu tiên dùng $\ln 2 < n$. Từ $(1 - p)^n \le e^{-np}$ ta được $a \le e^{-n p_c}$, nên $p_c \le \ln(1/a)/n \le \ln(2n/\ln 2)/n$. Từ $\ln(1 - p) \ge -p/(1 - p)$ ta được $a \ge e^{-n p_c / (1 - p_c)}$. Vậy $n p_c / (1 - p_c) \ge \ln(1/a) \ge L$, và từ đó $p_c \ge L/(n + L)$. Cận cho tỉ số suy ra từ $q < 1/n$.
:::

Cận trên cho $q$ dùng ý tưởng của @sec:kkc-conjecture: một phần tử tối tiểu ngẫu nhiên không ưu tiên tập nhỏ nào làm cho mỗi phủ đều đắt. Cận dưới cho $p_c$ là bài toán người sưu tầm phiếu (@prop:coupon-collector), với các hàng đóng vai các phiếu. Cùng chứng minh đó cho $p_c(\mathcal{F}_n) \le 2 q(\mathcal{F}_n) \ln(2n/\ln 2)$, vì $q \ge 1/(2n)$. Vậy với họ tăng này, $p_c$ và $q \ln \ell$ có cùng cấp.

::: check chk:kkc-expectation
1. Cho $\mathcal{F}$ là họ các tập con của $\{1, 2, 3\}$ có ít nhất $2$ điểm. Tìm $q(\mathcal{F})$ và $p_c(\mathcal{F})$.
2. Vì sao một phủ có tập rỗng là một phần tử không bao giờ cho thấy $\mathcal{F}$ là $p$-nhỏ?
3. Chứng minh rằng $q(\mathcal{F}) \ge 1/(2N)$ với mỗi họ tăng không tầm thường trên một tập $N$ điểm.
:::
