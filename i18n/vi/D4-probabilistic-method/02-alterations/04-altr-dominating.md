---
title: Tập thống trị
source: content/D4-probabilistic-method/02-alterations/04-altr-dominating.md
source_hash: "2af7136d"
translator: agent
reviewed_by: ""
---

Một công ty muốn đặt máy chủ tại một số nút của một mạng, sao cho mỗi nút có một máy chủ hoặc được nối với một nút có máy chủ. Cần ít nhất bao nhiêu máy chủ là đủ?

::: definition def:altr-dominating-set (Tập thống trị)
Một tập $D$ gồm các đỉnh của một đồ thị $G$ là một **tập thống trị** nếu mỗi đỉnh của $G$ nằm trong $D$ hoặc có một láng giềng trong $D$. [Số thống trị]{.idx} $\gamma(G)$ là cỡ nhỏ nhất của một tập thống trị của $G$.
:::

Tập mọi đỉnh là tập thống trị, nên $\gamma(G) \le n$. Cho $\Delta$ là bậc lớn nhất. Mỗi đỉnh thống trị nhiều nhất $\Delta + 1$ đỉnh, nên $\gamma(G) \ge n / (\Delta + 1)$. Một tập ngẫu nhiên thống trị phần lớn các đỉnh khi các đỉnh của nó có nhiều láng giềng, và một bước sửa thêm vào các đỉnh mà nó bỏ sót.

::: theorem thm:altr-dominating (Tập thống trị từ một tập ngẫu nhiên)
Cho $G$ là một đồ thị có $n$ đỉnh và bậc nhỏ nhất $\delta$. Khi đó
$$ \gamma(G) \le \frac{n \bigl( 1 + \ln(\delta + 1) \bigr)}{\delta + 1} . $$ {#eq:altr-dominating}
:::

::: proof
Cho $0 \le p \le 1$, và đưa mỗi đỉnh vào một tập $X$ với xác suất $p$, độc lập với các đỉnh khác. Cho $Y$ là tập các đỉnh không nằm trong $X$ và không có láng giềng nào trong $X$. Khi đó $X \cup Y$ thống trị $G$: một đỉnh nằm ngoài $X \cup Y$ thì không nằm trong $Y$, nên nó có một láng giềng trong $X$.

Trung bình của $\lvert X \rvert$ là $np$. Một đỉnh $v$ nằm trong $Y$ khi $v$ và $\deg(v)$ láng giềng của nó đều nằm ngoài $X$. Đây là $\deg(v) + 1 \ge \delta + 1$ đỉnh phân biệt, nên với $1 - p \le e^{-p}$,
$$ \mathbb{P}(v \in Y) = (1 - p)^{\deg(v) + 1} \le (1 - p)^{\delta + 1} \le e^{-p (\delta + 1)} . $$
Theo tính tuyến tính của kỳ vọng,
$$ \mathbb{E} \lvert X \cup Y \rvert \le \mathbb{E} \lvert X \rvert + \mathbb{E} \lvert Y \rvert \le np + n e^{-p (\delta + 1)} . $$
Lấy $p = \ln(\delta + 1) / (\delta + 1)$, số này nằm trong $[0, 1]$ vì $\ln x \le x$. Khi đó $e^{-p(\delta + 1)} = 1/(\delta + 1)$, và vế phải chính là cận @eq:altr-dominating. Có một kết cục với $\lvert X \cup Y \rvert$ nhiều nhất bằng trung bình, và đó là một tập thống trị có cỡ nhiều nhất bằng số đó.
:::

Giá trị của $p$ đến từ đạo hàm của $np + n e^{-p (\delta + 1)}$, đạo hàm này bằng không tại $p$ đó. Ở đây phép sửa đổi thêm đỉnh vào chứ không bỏ đỉnh đi. @fig:altr-dominating vẽ hai bước.

::: figure fig:altr-dominating {fig=d4-altr-dominating width=1}
Phương pháp ngẫu nhiên trên lưới $7 \times 7$, với $\delta = 2$ và $p = \ln 3 / 3 \approx 0.37$. (a) Tập ngẫu nhiên $X$, tô màu nhấn, và các đỉnh mà nó bỏ sót, vẽ rỗng. (b) Bước sửa thêm vào các đỉnh bị bỏ sót, và $X \cup Y$ thống trị lưới.
:::

::: example ex:altr-cube (Đồ thị khối lập phương)
Đồ thị khối lập phương $Q_7$ có $n = 128$ từ của $\{0, 1\}^7$ làm đỉnh, hai từ kề nhau khi chúng khác nhau tại một vị trí. Nó là 7-chính quy, nên @thm:altr-dominating cho
$$ \gamma(Q_7) \le \frac{128 (1 + \ln 8)}{8} \approx 49.3 , $$
và $\gamma(Q_7) \le 49$. Cận dưới là $n / (\Delta + 1) = 16$, và 16 là giá trị thực. Mã Hamming độ dài 7 có 16 từ mã, và mỗi từ của $\{0, 1\}^7$ có khoảng cách Hamming nhiều nhất 1 tới đúng một từ mã trong đó. Vậy phương pháp ngẫu nhiên mất một thừa số khoảng 3 trên đồ thị này, một đồ thị có nhiều cấu trúc hơn hẳn một đồ thị tổng quát.
:::

Phương pháp ngẫu nhiên cũng là một thuật toán. Nó có các bước của chứng minh.

::: algorithm alg:altr-dominating (Tập thống trị ngẫu nhiên)
1. đưa mỗi đỉnh vào $X$ với xác suất $p = \ln(\delta + 1)/(\delta + 1)$, một cách độc lập
2. cho $Y$ là tập các đỉnh nằm ngoài $X$ và không có láng giềng nào trong $X$
3. trả về $X \cup Y$
:::

```go file=examples/D4/deletion/deletion.go region=dominating
in := make([]bool, g.N)
for v := 0; v < g.N; v++ {
    if rng.Float64() < p {
        in[v] = true
        x = append(x, v)
    }
}
for v := 0; v < g.N; v++ {
    if in[v] {
        continue
    }
    covered := false
    for _, w := range g.Neighbors(v) {
        if in[w] {
            covered = true
            break
        }
    }
    if !covered {
        y = append(y, v)
    }
}
return x, y
```

Cỡ trung bình của kết quả nhiều nhất bằng cận, và một lần chạy cho tập lớn hơn có thể được chạy lại.

## Phương pháp tham lam

Phương pháp tham lam không cần lựa chọn ngẫu nhiên nào. Ở mỗi bước, nó thêm vào một đỉnh thống trị được nhiều đỉnh chưa bị thống trị nhất.

::: algorithm alg:altr-greedy-dominating (Tập thống trị tham lam)
1. cho $D$ là tập rỗng, và gọi mọi đỉnh là chưa bị thống trị
2. khi còn một đỉnh chưa bị thống trị: chọn một đỉnh $v$ sao cho $v$ và các láng giềng của nó chứa nhiều đỉnh chưa bị thống trị nhất, thêm $v$ vào $D$, và gọi $v$ cùng các láng giềng của nó là đã bị thống trị
3. trả về $D$
:::

```go file=examples/D4/deletion/deletion.go region=greedy-dominating
dominated := make([]bool, g.N)
left := g.N
var d []int
for left > 0 {
    best, gain := -1, -1
    for v := 0; v < g.N; v++ {
        c := 0
        if !dominated[v] {
            c++
        }
        for _, w := range g.Neighbors(v) {
            if !dominated[w] {
                c++
            }
        }
        if c > gain {
            best, gain = v, c
        }
    }
    d = append(d, best)
    for _, w := range append([]int{best}, g.Neighbors(best)...) {
        if !dominated[w] {
            dominated[w] = true
            left--
        }
    }
}
return d
```

::: proposition prop:altr-greedy-dominating (Cận của phương pháp tham lam)
Cho $G$ có $n$ đỉnh và bậc nhỏ nhất $\delta$. @alg:altr-greedy-dominating trả về một tập thống trị có ít hơn
$$ 1 + \frac{n \bigl( 1 + \ln(\delta + 1) \bigr)}{\delta + 1} $$
đỉnh.
:::

::: proof
Cho $u_i$ là số đỉnh chưa bị thống trị sau $i$ bước, nên $u_0 = n$. Với một đỉnh $v$, cho $c(v)$ là số đỉnh chưa bị thống trị trong số $v$ và các láng giềng của nó. Một đỉnh chưa bị thống trị $w$ được đếm trong $c(v)$ với $v = w$ và với mỗi láng giềng $v$ của $w$, tức là ít nhất $\delta + 1$ lần. Vậy tổng các $c(v)$ trên cả $n$ đỉnh ít nhất là $u_i (\delta + 1)$, và lựa chọn tham lam có $c(v) \ge u_i (\delta + 1)/n$. Do đó
$$ u_{i + 1} \le u_i \left( 1 - \frac{\delta + 1}{n} \right) , \qquad u_i \le n \left( 1 - \frac{\delta + 1}{n} \right)^i \le n e^{-i (\delta + 1)/n} . $$
Sau bước $i$, mỗi bước về sau thống trị ít nhất một đỉnh mới, nên phương pháp dừng sau nhiều nhất $i + u_i$ bước. Lấy $i = \lceil n \ln(\delta + 1)/(\delta + 1) \rceil$. Khi đó $u_i \le n/(\delta + 1)$, và cỡ của $D$ nhiều nhất là $i + u_i < 1 + n \ln(\delta + 1)/(\delta + 1) + n/(\delta + 1)$.
:::

Vậy phương pháp tham lam đạt cận của @thm:altr-dominating sai khác một đỉnh, và chứng minh gần với chứng minh ngẫu nhiên. Trong cả hai chứng minh, số hạng $n \ln(\delta + 1)/(\delta + 1)$ trả cho một tập thống trị mọi đỉnh trừ $n/(\delta + 1)$ đỉnh, và số hạng $n/(\delta + 1)$ trả cho phần còn lại. @fig:altr-dominating-greedy so sánh hai phương pháp trên các đồ thị ngẫu nhiên. Trên thực tế, các tập tham lam nhỏ hơn.

::: figure fig:altr-dominating-greedy {fig=d4-altr-dominating-greedy width=1}
Tập thống trị của các đồ thị $G(400, q)$, tính như một phần của $n$, theo bậc nhỏ nhất $\delta$. Đường cong là cận của @thm:altr-dominating. Các chấm rỗng cho cỡ trung bình của phương pháp ngẫu nhiên qua 20 lần chạy, và các chấm đặc cho cỡ của phương pháp tham lam. Các hạt giống được cố định trong chương trình của hình.
:::

## Cận là chặt

Với $\delta$ cố định, cận của @thm:altr-dominating gần với giá trị thực đối với một số đồ thị. N. Alon chứng minh điều này bằng một cách dựng ngẫu nhiên [@alon1990].

::: proposition prop:altr-dominating-sharp (Alon)
Với mỗi $\delta \ge 1$, có các đồ thị $G$ với bậc nhỏ nhất $\delta$, và với số đỉnh $n$ lớn tùy ý, sao cho
$$ \gamma(G) \ge (1 + o(1)) \frac{n \ln(\delta + 1)}{\delta + 1} , $$
trong đó $o(1)$ tiến về 0 khi $\delta \to \infty$.
:::

Ta không chứng minh mệnh đề này. Vậy thừa số $\ln(\delta + 1)$ là cần thiết, và phương pháp ngẫu nhiên lẫn phương pháp tham lam đều tốt nhất có thể sai khác một thừa số $1 + o(1)$.

::: check chk:altr-dominating
1. Tính cận của @thm:altr-dominating cho chu trình $C_{30}$, và so sánh với $\gamma(C_{30}) = 10$.
2. Vì sao chứng minh thêm tập $Y$ vào, mà không bỏ đỉnh đi như trong @sec:altr-independent?
3. Trong chứng minh của @prop:altr-greedy-dominating, vì sao mỗi bước về sau thống trị ít nhất một đỉnh mới?
:::
