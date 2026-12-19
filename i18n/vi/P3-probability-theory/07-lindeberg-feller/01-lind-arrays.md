---
title: Tổng các số hạng có phân phối khác nhau
source: content/P3-probability-theory/07-lindeberg-feller/01-lind-arrays.md
source_hash: "b5f1f6f5"
translator: agent
reviewed_by: ""
---

Các chu trình của một hoán vị ngẫu nhiên cho một tổng các số hạng độc lập có phân phối khác nhau. Mục này chứng minh điều đó, rồi dựng khung tổng quát: một mảng tam giác, với một hàng gồm các số hạng độc lập cho mỗi $n$.

## Chu trình và kỷ lục

Một hoán vị $\pi$ của $[n] = \{1, \ldots, n\}$ tách $[n]$ thành các chu trình (@def:cycle-decomposition). Cho $K_n$ là số chu trình của một hoán vị ngẫu nhiên đều. Theo @def:stirling-first, có đúng $c(n, k)$ trong số $n!$ hoán vị có $k$ chu trình, nên $\mathbb{P}(K_n = k) = c(n, k)/n!$. Với $n = 10$, chương trình Go cho
$$ c(10, 1), \ldots, c(10, 10) = 362880, \ 1026576, \ 1172700, \ 723680, \ 269325, \ 63273, \ 9450, \ 870, \ 45, \ 1 , $$
với tổng $3\,628\,800 = 10!$. Số chu trình có khả năng xảy ra cao nhất là $3$, với xác suất $1172700/10! = 0.3232$.

::: proposition prop:lind-cycles (Các chu trình như một tổng các biến chỉ thị)
Cho $I_1, \ldots, I_n$ độc lập, với $\mathbb{P}(I_k = 1) = 1/k = 1 - \mathbb{P}(I_k = 0)$. Khi đó $K_n$ có phân phối của $I_1 + \cdots + I_n$. Nói riêng,
$$ \mathbb{E} K_n = H_n = \sum_{k=1}^{n} \frac1k , \qquad \operatorname{Var} K_n = s_n^2 = \sum_{k=1}^{n} \frac1k \Big(1 - \frac1k\Big) = H_n - \sum_{k=1}^{n} \frac{1}{k^2} . $$
:::

::: proof
Hàm sinh của $K_n$ là $\sum_k \mathbb{P}(K_n = k) x^k = \frac{1}{n!} \sum_k c(n, k) x^k$. Theo @prop:ptn-rising-expansion, hàm này bằng
$$ \frac{x (x + 1) \cdots (x + n - 1)}{n!} = \prod_{k=1}^{n} \frac{x + k - 1}{k} = \prod_{k=1}^{n} \Big( 1 - \frac1k + \frac1k x \Big) . $$
Thừa số $1 - 1/k + x/k$ là hàm sinh của $I_k$. Theo @thm:pgf-sum-independent, tích là hàm sinh của $I_1 + \cdots + I_n$. Hai phân phối trên $\{0, \ldots, n\}$ có cùng đa thức sinh thì có cùng các khối lượng, nên hai phân phối trùng nhau. Kỳ vọng và phương sai cộng lại qua các số hạng độc lập.
:::

Phép chứng minh không nói gì về chu trình nào là chu trình nào, nhưng có một hình ảnh trực tiếp. Hãy dựng hoán vị bằng cách viết các chu trình của nó từng phần tử một. Ở bước $k$, khép chu trình hiện tại với xác suất $1/(n - k + 1)$. Số kỷ lục của @ex:clt-records có cùng phân phối, vì vị trí thứ $k$ là một kỷ lục với xác suất $1/k$, độc lập với các vị trí khác. Chương trình Go cũng đếm các kỷ lục trong $20\,000$ lần xáo ở đầu chương, và trung bình của chúng là $7.5049$, gần với $H_{1000} = 7.4855$.

Bảng cho kỳ vọng và độ lệch chuẩn chính xác, lấy từ phân phối do @alg:lind-cycles tính.

| $n$ | $10$ | $100$ | $1000$ | $10\,000$ |
| --- | --- | --- | --- | --- |
| $H_n$ | $2.9290$ | $5.1874$ | $7.4855$ | $9.7876$ |
| $s_n$ | $1.1744$ | $1.8848$ | $2.4169$ | $2.8536$ |

Hai đại lượng tăng như $\log n$ và $\sqrt{\log n}$, vì $H_n = \log n + 0.5772 + O(1/n)$ và $\sum 1/k^2 \to \pi^2/6$. Phương sai là tổng của $n$ số hạng, mỗi số hạng không quá $\frac14$, và nó tăng không bị chặn. Điều này làm cho một giới hạn chuẩn trở nên khả dĩ, nhưng sự tăng trưởng là chậm.

::: algorithm alg:lind-cycles (Phân phối chính xác của một tổng các biến chỉ thị)
Cho $n$, bắt đầu với phân phối $p = (1)$ của tổng rỗng. Với $k = 1, \ldots, n$, thay $p_j$ bằng $(1 - q) p_j + q p_{j-1}$ với $q = 1/k$, đi từ chỉ số cao nhất xuống. Trả về $p_0, \ldots, p_n$, phân phối của $I_1 + \cdots + I_n$.

```go file=examples/P3/clt/clt.go region=cycles
p := make([]float64, n+1)
p[0] = 1
for k := 1; k <= n; k++ {
    q := 1 / float64(k)
    for j := k; j >= 1; j-- {
        p[j] = (1-q)*p[j] + q*p[j-1]
    }
    p[0] *= 1 - q
}
return p
```
:::

Vòng lặp tốn $O(n^2)$ phép tính. Hàm `CycleCount` trong cùng tệp mô phỏng một lần xáo: nó đi theo mỗi chu trình, đánh dấu các phần tử của chu trình là đã thăm, và đếm các chu trình.

## Mảng tam giác

Số chu trình đã chuẩn hóa là $(K_n - H_n)/s_n = \sum_k (I_k - 1/k)/s_n$. Các số hạng của nó phụ thuộc vào $n$ thông qua $s_n$. Vậy khung thích hợp có một hàng số hạng mới cho mỗi $n$.

::: definition def:lind-array (Mảng tam giác)
Một **mảng tam giác** là một họ các biến ngẫu nhiên $X_{n,k}$, với $n \ge 1$ và $1 \le k \le k_n$, sao cho với mỗi $n$, hàng $X_{n,1}, \ldots, X_{n,k_n}$ là độc lập, và
$$ \mathbb{E} X_{n,k} = 0 , \qquad \sigma_{n,k}^2 = \mathbb{E} X_{n,k}^2 < \infty , \qquad \sum_{k=1}^{k_n} \sigma_{n,k}^2 = 1 . $$
Tổng theo hàng là $S_n = X_{n,1} + \cdots + X_{n,k_n}$, có kỳ vọng $0$ và phương sai $1$.
:::

Các số hạng của các hàng khác nhau không cần độc lập, và chúng có thể nằm trên các không gian xác suất khác nhau, vì chỉ phân phối của mỗi $S_n$ là quan trọng. Trong trường hợp thường gặp, một dãy $Y_1, Y_2, \ldots$ các biến độc lập có kỳ vọng $\mu_k$ và phương sai $v_k$ cho mảng
$$ X_{n,k} = \frac{Y_k - \mu_k}{s_n} , \qquad s_n^2 = \sum_{k=1}^{n} v_k , \qquad k_n = n . $$ {#eq:lind-sequence-array}
Sau đây là các mảng của chương này.

1. Chu trình: $Y_k = I_k$, với $\mu_k = 1/k$ và $v_k = (1/k)(1 - 1/k)$.
2. Dấu có trọng số: $Y_k = a_k \varepsilon_k$ với các dấu cân đối $\varepsilon_k = \pm 1$ và các trọng số thực $a_k$, nên $\mu_k = 0$ và $v_k = a_k^2$.
3. Một số hạng nặng: hàng $n$ có $n$ dấu cân đối nhân với $1/(2\sqrt{n})$, cùng nhau có phương sai $\frac14$, và thêm một dấu cân đối nhân với $\sqrt{3}/2$, có phương sai $\frac34$.
4. Giá trị lớn hiếm: $Y_k = \pm k$, mỗi giá trị với xác suất $1/(2k^2)$, và $Y_k = 0$ trong trường hợp còn lại. Mỗi $Y_k$ có kỳ vọng $0$ và phương sai $1$, nên $s_n = \sqrt{n}$.

Mảng 3 không có dạng @eq:lind-sequence-array: hàng $n$ của nó có $n + 1$ số hạng, và các số hạng nhỏ co lại khi $n$ tăng. @fig:lind-array so sánh các mảng.

::: figure fig:lind-array {fig=p3-lind-array width=1.0 panels=2}
(a) Hàm phân phối của $(K_n - H_n)/s_n$ với $n = 10$ và $n = 1000$ (các bậc thang), so với $\Phi$ (nét đứt). (b) Phần lớn nhất $\max_k \sigma_{n,k}^2$ của phương sai, theo $\log_{10} n$, cho các chu trình, các dấu với $a_k = k$, và mảng có một số hạng nặng. Chỉ đường cuối cùng là còn cách xa $0$.
:::

::: example ex:lind-shares (Tỉ phần lớn nhất của phương sai)
Với các chu trình, $v_1 = 0$, và $v_k$ lớn nhất là $v_2 = \frac14$, nên tỉ phần lớn nhất là $1/(4 s_n^2)$. Nó bằng $0.181$ với $n = 10$ và $0.043$ với $n = 1000$, và nó tiến tới $0$ như $1/(4 \log n)$. Với các dấu có $a_k = k$, phần lớn nhất là $n^2 / \sum_k k^2 = 6n/((n + 1)(2n + 1))$, gần với $3/n$. Với mảng nặng, phần lớn nhất là $\frac34$ với mọi $n$. Với các giá trị hiếm, mỗi phần bằng $1/n$.
:::

::: check chk:lind-arrays
1. Dùng @prop:lind-cycles để tính $\mathbb{P}(K_3 = k)$ với $k = 1, 2, 3$, và kiểm tra các giá trị bằng cách liệt kê $6$ hoán vị của $[3]$.
2. Viết mảng chu trình với $n = 3$ dưới dạng @eq:lind-sequence-array. Số hạng nào bằng $0$?
3. Trong mảng 4, chứng minh rằng $\operatorname{Var} Y_k = 1$, và chứng minh rằng $\mathbb{P}(Y_k \ne 0 \text{ với một } k > m) \le 1/m$.
:::
