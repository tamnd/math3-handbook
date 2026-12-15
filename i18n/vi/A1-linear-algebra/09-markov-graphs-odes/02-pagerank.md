---
title: Xếp hạng các trang web
source: content/A1-linear-algebra/09-markov-graphs-odes/02-pagerank.md
source_hash: "1ac19e04"
translator: agent
reviewed_by: ""
---

Một công cụ tìm kiếm tìm được hàng nghìn trang cho một truy vấn, và nó phải quyết định hiện trang nào trước. Năm 1998, Sergey Brin và Lawrence Page đề xuất xếp hạng các trang theo các liên kết giữa chúng [@brin1998]. Một liên kết từ trang $j$ tới trang $i$ là một lá phiếu của $j$ cho $i$. Nhưng lá phiếu từ một trang quan trọng phải có giá trị hơn lá phiếu từ một trang vô danh. Vậy thứ hạng của một trang phụ thuộc vào thứ hạng của các trang liên kết tới nó, và các thứ hạng được xác định bởi một hệ phương trình. Mục này chỉ ra rằng hệ đó đòi tìm trạng thái dừng của một xích Markov, và phương pháp lũy thừa tìm ra nó.

## Ma trận liên kết

Đánh số các trang là $1, \dots, n$, và giả sử trang $j$ có $d_j$ liên kết tới các trang khác. Trang $j$ chia đều thứ hạng của mình cho các trang mà nó liên kết tới. Khi đó các thứ hạng $r_1, \dots, r_n$ phải thỏa
$$ r_i = \sum_{j \text{ liên kết tới } i} \frac{r_j}{d_j} \qquad \text{với mỗi } i . $$
Dưới dạng ma trận, hệ này là $\mathbf{r} = M\mathbf{r}$, trong đó [ma trận liên kết]{.idx} $M$ có phần tử $m_{ij} = 1/d_j$ nếu trang $j$ liên kết tới trang $i$, và bằng 0 nếu không. Cột $j$ của $M$ có $d_j$ phần tử bằng $1/d_j$, nên có tổng bằng 1. Nếu mỗi trang có ít nhất một liên kết thì $M$ là một ma trận ngẫu nhiên, và một vectơ thứ hạng có tổng bằng 1 là một trạng thái dừng của $M$.

Xích của $M$ có một hình ảnh trực quan. Một [người lướt web ngẫu nhiên]{.idx} bắt đầu ở một trang nào đó và, ở mỗi bước, đi theo một liên kết ngẫu nhiên của trang đang xem. Thành phần thứ $i$ của $M^k\mathbf{x}_0$ là xác suất để người đó ở trang $i$ sau $k$ lần nhấp chuột. Trạng thái dừng cho biết tỉ lệ thời gian mà một người nhấp chuột rất lâu dành cho mỗi trang.

::: example ex:mk-four-pages (Một mạng gồm bốn trang)
Trang 1 liên kết tới các trang 2 và 3, trang 2 liên kết tới trang 3, trang 3 liên kết tới trang 1, và trang 4 liên kết tới các trang 1 và 3. Khi đó
$$ M = \begin{bmatrix} 0 & 0 & 1 & \tfrac12 \\ \tfrac12 & 0 & 0 & 0 \\ \tfrac12 & 1 & 0 & \tfrac12 \\ 0 & 0 & 0 & 0 \end{bmatrix} . $$
Các phương trình $M\mathbf{r} = \mathbf{r}$ là $r_4 = 0$, $r_2 = r_1/2$, $r_1 = r_3 + r_4/2$ và $r_3 = r_1/2 + r_2 + r_4/2$. Vậy $r_4 = 0$, $r_3 = r_1$, và $\mathbf{r} = (0.4, 0.2, 0.4, 0)$. Các trang 1 và 3 đồng hạng nhất, còn trang 4, không được trang nào liên kết tới, không nhận được gì.
:::

Ma trận liên kết của một mạng web thực tế có ba nhược điểm. Thứ nhất, một trang không có liên kết nào cho một cột bằng không, và $M$ không phải ma trận ngẫu nhiên. Thứ hai, một nhóm trang chỉ liên kết với nhau sẽ giữ chân người lướt web, và các trang khác nhận thứ hạng 0, như trang 4. Nếu mạng có hai nhóm như vậy thì trạng thái dừng không duy nhất, như với ma trận đơn vị trong @ex:mk-non-convergent. Thứ ba, người lướt web có thể chạy vòng quanh một chu trình, và khi đó $M^k\mathbf{x}_0$ không nhất thiết hội tụ. Brin và Page khắc phục cả ba nhược điểm bằng một thay đổi duy nhất.

## Giảm chấn

Ở mỗi bước, với xác suất $\alpha$, người lướt web đi theo một liên kết ngẫu nhiên, và với xác suất $1 - \alpha$, người đó nhảy tới một trang chọn ngẫu nhiên trong cả $n$ trang. Brin và Page lấy $\alpha = 0.85$. Ở một trang không có liên kết, người lướt web luôn nhảy, nên trước hết ta thay mỗi cột bằng không của $M$ bởi cột $\mathbf{1}/n$. Khi đó $M$ là ma trận ngẫu nhiên, và xích của người lướt web có ma trận
$$ G = \alpha M + \frac{1 - \alpha}{n} J , $$ {#eq:mk-google}
trong đó $J = \mathbf{1}\mathbf{1}^{\mathsf T}$ là ma trận cỡ $n \times n$ có mọi phần tử bằng 1. Số $\alpha$ là [hệ số giảm chấn]{.idx}. **PageRank** của mạng web là trạng thái dừng của $G$.

Mỗi cột của $G$ bằng $\alpha$ nhân một vectơ xác suất cộng $(1 - \alpha)$ nhân vectơ xác suất $\mathbf{1}/n$, nên $G$ là ma trận ngẫu nhiên, và mỗi phần tử của $G$ ít nhất bằng $(1 - \alpha)/n > 0$. Theo @thm:perron-positive, $G$ có đúng một trạng thái dừng $\mathbf{r}$, mọi thành phần của nó đều dương, và xích của $G$ hội tụ tới $\mathbf{r}$ từ mọi điểm xuất phát. Giảm chấn khắc phục cả ba nhược điểm cùng lúc. Nó còn kiểm soát được tốc độ.

::: proposition prop:mk-pagerank-rate (Trị riêng thứ hai của $G$)
Cho $M$ là một ma trận ngẫu nhiên, $0 \le \alpha < 1$, và $G$ như trong @eq:mk-google. Mỗi trị riêng $\lambda \ne 1$ của $G$ đều thỏa $|\lambda| \le \alpha$.
:::

::: proof
Giả sử $G\mathbf{v} = \lambda\mathbf{v}$ với $\mathbf{v} \ne \mathbf{0}$ và $\lambda \ne 1$. Vì $\mathbf{1}^{\mathsf T}G = \mathbf{1}^{\mathsf T}$, ta có $\lambda\,\mathbf{1}^{\mathsf T}\mathbf{v} = \mathbf{1}^{\mathsf T}G\mathbf{v} = \mathbf{1}^{\mathsf T}\mathbf{v}$, và do đó $\mathbf{1}^{\mathsf T}\mathbf{v} = 0$. Khi đó $J\mathbf{v} = \mathbf{1}(\mathbf{1}^{\mathsf T}\mathbf{v}) = \mathbf{0}$, và $\lambda\mathbf{v} = G\mathbf{v} = \alpha M\mathbf{v}$. Nếu $\lambda = 0$ thì không có gì phải chứng minh. Nếu không, $\alpha \ne 0$, và $\mathbf{v}$ là một vectơ riêng của $M$ ứng với trị riêng $\lambda/\alpha$. Theo @thm:stochastic-eigenvalue, $|\lambda/\alpha| \le 1$.
:::

::: lean prop:mk-pagerank-rate
:::

Theo @eq:mk-expansion, phương pháp lũy thừa trên $G$ giảm sai số ít nhất theo hệ số $\alpha$ sau mỗi bước, bất kể mạng web ra sao. Với $\alpha = 0.85$, năm mươi bước giảm sai số đi $0.85^{50} \approx 3 \cdot 10^{-4}$ lần, và 142 bước giảm đi $10^{-10}$ lần. Điều này đúng cho một mạng tám trang cũng như cho một mạng hàng tỉ trang.

::: example ex:mk-four-damped (Bốn trang có giảm chấn)
Với mạng của @ex:mk-four-pages và $\alpha = 0.85$, mỗi phần tử của $G$ là $0.85\,m_{ij} + 0.0375$. Phương pháp lũy thừa xuất phát từ $\mathbf{1}/4$ cho
$$ \mathbf{r} = (0.3797,\ 0.1989,\ 0.3839,\ 0.0375) . $$
Trang 4 giờ có thứ hạng $0.0375 = 0.15/4$: không trang nào liên kết tới nó, nên người lướt web chỉ tới được nó bằng một bước nhảy. Trang 3 giờ xếp trên trang 1 một chút, vì nó nhận liên kết từ ba trang.
:::

## Thuật toán

::: algorithm alg:pagerank (PageRank)
1. lập $G$ từ các liên kết: mỗi phần tử bằng $(1 - \alpha)/n$; cộng $\alpha/d_j$ vào cột $j$ với mỗi liên kết của trang $j$, hoặc cộng $\alpha/n$ vào mọi vị trí của cột $j$ nếu trang $j$ không có liên kết nào
2. bắt đầu với $\mathbf{x} = \mathbf{1}/n$
3. lặp xích $\mathbf{x} \gets G\mathbf{x}$ theo @alg:markov-iterate cho đến khi hai bước liên tiếp trùng nhau
:::

```go file=examples/A1/markov/pagerank.go region=matrix
g := make(Matrix, n)
for i := range g {
    g[i] = make([]float64, n)
}
for j := range n {
    for i := range n {
        g[i][j] = (1 - alpha) / float64(n) // the jump to a random page
    }
    if len(links[j]) == 0 { // a page with no links: jump anywhere
        for i := range n {
            g[i][j] += alpha / float64(n)
        }
        continue
    }
    for _, i := range links[j] {
        g[i][j] += alpha / float64(len(links[j]))
    }
}
return g
```

```go file=examples/A1/markov/pagerank.go region=power
n := len(g)
x := make([]float64, n)
for i := range x {
    x[i] = 1 / float64(n) // start with the uniform vector
}
return Iterate(g, x, tol, max) // the entries stay positive and add up to 1
```

@fig:pagerank-web vẽ một mạng tám trang cùng các thứ hạng của nó. @fig:pagerank-convergence đo tốc độ của phương pháp với ba hệ số giảm chấn. Với mạng này, trị riêng thứ hai của $G$ có độ lớn đúng bằng $\alpha$, vì các trang 5 đến 8 chỉ liên kết với nhau và người lướt web ở trong nhóm đó luân phiên giữa trang 5 và các trang còn lại. Vậy cận của @prop:mk-pagerank-rate là cận chặt.

::: figure fig:pagerank-web {fig=a1-pagerank-web width=0.75}
Một mạng tám trang. Mỗi mũi tên là một liên kết, và diện tích của mỗi hình tròn tỉ lệ với PageRank của trang đó khi $\alpha = 0.85$. Các trang 5 đến 8 chỉ liên kết với nhau; trang 5 nhận liên kết từ các trang 4, 6, 7 và 8 và có thứ hạng lớn nhất, 0.31.
:::

::: figure fig:pagerank-convergence {fig=a1-pagerank-convergence width=0.7}
Sai số $\sum_i |x_i - r_i|$ của phương pháp lũy thừa trên ma trận $G$ của mạng trong @fig:pagerank-web, theo thang lũy thừa của 10, với các hệ số giảm chấn 0.85, 0.95 và 0.99. Mỗi đường đi xuống với độ dốc $\log_{10} \alpha$: sau 100 bước, sai số nhỏ hơn $10^{-7}$ khi $\alpha = 0.85$, nhưng vẫn vào khoảng $0.1$ khi $\alpha = 0.99$.
:::

Một mạng web thực tế có hàng tỉ trang, và $G$ không có phần tử nào bằng không, nên không máy tính nào lưu được nó. Nhưng tích $G\mathbf{x}$ không cần đến $G$. Với một vectơ xác suất $\mathbf{x}$, ta có $J\mathbf{x} = \mathbf{1}$, nên
$$ G\mathbf{x} = \alpha M\mathbf{x} + \frac{1 - \alpha}{n}\mathbf{1} . $$
Ma trận $M$ có một phần tử cho mỗi liên kết, và tích $M\mathbf{x}$ tốn một phép nhân cho mỗi liên kết. Các trang không có liên kết cộng cùng một lượng vào mọi thành phần, và chương trình cộng lượng đó trong một lượt.

::: pitfall pit:mk-damping ($\alpha$ lớn hơn không có nghĩa là tốt hơn)
Với $\alpha$ gần 1, ma trận $G$ gần với các liên kết của mạng hơn, nhưng phương pháp chậm hơn, và các thứ hạng thay đổi nhiều khi $\alpha$ thay đổi. Với mạng của @fig:pagerank-web, thứ hạng của trang 1 là $0.12$ khi $\alpha = 0.85$ và $0.03$ khi $\alpha = 0.99$. Nhóm các trang 5 đến 8 giữ lại gần như toàn bộ thứ hạng, như xích không giảm chấn của @ex:mk-four-pages đã giữ thứ hạng tránh xa trang 4.
:::

::: check chk:mk-pagerank
1. Viết ma trận liên kết $M$ của một mạng ba trang trong đó mỗi trang liên kết tới hai trang kia. PageRank của nó là gì, với mỗi $\alpha$?
2. Trong @eq:mk-google, $G$ bằng gì khi $\alpha = 0$, và trạng thái dừng của nó là gì?
3. Vì sao @thm:perron-positive không đủ để chứng tỏ phương pháp hội tụ khi $\alpha = 1$?
:::
