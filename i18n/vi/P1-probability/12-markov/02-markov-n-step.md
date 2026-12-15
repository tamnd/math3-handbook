---
title: Các bước độ dài n
source: content/P1-probability/12-markov/02-markov-n-step.md
source_hash: "4bfbf96a"
translator: agent
reviewed_by: ""
---

Ma trận chuyển cho phân phối của một bước. Biết hôm nay nắng, khả năng mưa sau ba ngày là bao nhiêu? Câu trả lời là một tổng theo các đường đi độ dài 3 từ nắng đến mưa. Mục này sắp xếp các tổng như vậy.

Với $n \ge 0$ định nghĩa các số $P^n(i, j)$ bởi
$$ P^0(i, j) = \begin{cases} 1 & i = j , \\ 0 & i \ne j , \end{cases} \qquad P^{n+1}(i, j) = \sum_{k \in S} P^n(i, k) \, P(k, j) . $$ {#eq:markov-n-step}
Vậy $P^1 = P$. Khi $S$ đếm được, các tổng là các chuỗi số hạng không âm. Theo quy nạp chúng không vượt quá 1, và mỗi hàng của $P^n$ có tổng bằng 1: $\sum_j P^{n+1}(i, j) = \sum_k P^n(i, k) \sum_j P(k, j) = \sum_k P^n(i, k) = 1$. Thứ tự của hai tổng có thể đổi vì mọi số hạng đều không âm. Vậy $P^n$ là một ma trận chuyển.

Khai triển phép đệ quy và $P^n(i, j)$ trở thành một tổng theo các hành trình:
$$ P^n(i, j) = \sum_{k_1, \dots, k_{n-1} \in S} P(i, k_1) P(k_1, k_2) \cdots P(k_{n-1}, j) . $$ {#eq:markov-paths}
Mỗi số hạng là trọng số của một hành trình độ dài $n$ từ $i$ đến $j$ trong đồ thị chuyển. Một hành trình dùng một mũi tên không có mặt có trọng số 0.

::: theorem thm:chapman-kolmogorov (Các phương trình Chapman-Kolmogorov)
Cho $(X_n)$ là một xích Markov với phân phối ban đầu $\mu$ và ma trận chuyển $P$.

1. Với mọi $m, n \ge 0$ và các trạng thái $i, j$ với $\mathbb{P}(X_m = i) > 0$, $\mathbb{P}(X_{m+n} = j \mid X_m = i) = P^n(i, j)$.
2. Phân phối của $X_n$ là $\mu P^n$: $\mathbb{P}(X_n = j) = \sum_{i} \mu(i) P^n(i, j)$.
3. Với mọi $m, n \ge 0$ và các trạng thái $i, j$,
$$ P^{m+n}(i, j) = \sum_{k \in S} P^m(i, k) \, P^n(k, j) . $$ {#eq:markov-ck}
:::

::: proof
Phần 2. Biến cố $\{X_n = j\}$ là hợp rời của các biến cố $\{X_0 = i, X_1 = k_1, \dots, X_{n-1} = k_{n-1}, X_n = j\}$ theo mọi $i, k_1, \dots, k_{n-1}$. Cộng các xác suất của chúng từ @eq:markov-path, và dùng @eq:markov-paths:
$$ \mathbb{P}(X_n = j) = \sum_i \mu(i) \sum_{k_1, \dots, k_{n-1}} P(i, k_1) \cdots P(k_{n-1}, j) = \sum_i \mu(i) P^n(i, j) . $$

Phần 1. Theo @prop:markov-restart với $A = \{X_m = i\}$, xích sau thời điểm $m$ là xích bắt đầu tại $i$. Phần 2 cho xích này, với $\mu$ là khối lượng điểm tại $i$, cho $\mathbb{P}(X_{m+n} = j \mid X_m = i) = \mathbb{P}_i(X_n = j) = P^n(i, j)$.

Phần 3. Tách mỗi hành trình độ dài $m + n$ từ $i$ đến $j$ trong @eq:markov-paths tại trạng thái $k$ của nó sau $m$ bước. Các hành trình với một $k$ cho trước đóng góp tích của tổng theo $m$ bước đầu, là $P^m(i, k)$, và tổng theo $n$ bước cuối, là $P^n(k, j)$.
:::

Sydney Chapman viết các phương trình dạng này năm 1928 cho chuyển động của các hạt, và Andrey Kolmogorov biến chúng thành nền tảng cho lý thuyết các quá trình Markov của ông năm 1931. Nói bằng lời, @eq:markov-ck nói: để đi từ $i$ đến $j$ trong $m + n$ bước, phải ở đâu đó tại thời điểm $m$.

::: example ex:markov-weather-two (Hai ngày sau)
Trong xích thời tiết, đánh số các trạng thái nắng 0, nhiều mây 1, mưa 2. Hàng của nắng trong $P^2$ là
$$ P^2(0, j) = \sum_k P(0, k) P(k, j) = 0.7 \, P(0, j) + 0.2 \, P(1, j) + 0.1 \, P(2, j) . $$
Với $j = 0, 1, 2$ hàng này là
$$ 0.49 + 0.06 + 0.02 = 0.57 , \qquad 0.14 + 0.08 + 0.03 = 0.25 , \qquad 0.07 + 0.06 + 0.05 = 0.18 . $$
Mưa hai ngày sau một ngày nắng có xác suất 0.18, so với 0.1 cho mưa vào ngày hôm sau. Thêm một bước cho hàng $(0.510, 0.268, 0.222)$ của $P^3$, và sau 5 bước hàng là $(0.46848, 0.2794, 0.25212)$. @fig:n-step cho thấy các phân phối này. Chúng tiến đến phân phối $\left(\frac{21}{46}, \frac{13}{46}, \frac{12}{46}\right) \approx (0.4565, 0.2826, 0.2609)$, và sau 20 bước chúng trùng với nó đến 6 chữ số thập phân. Mục 6 và 7 giải thích giới hạn này.
:::

::: figure fig:n-step {fig=p1-n-step width=1}
Phân phối của thời tiết sau $n$ ngày, từ một ngày nắng 0, với $n = 1, 2, 5, 20$: hàng của nắng trong $P^n$, với S, C, R cho nắng, nhiều mây, mưa. Các vạch nét đứt đánh dấu phân phối $\frac{1}{46}(21, 13, 12)$. Các cột tiến đến các vạch nét đứt, và tại $n = 20$ khoảng cách lớn nhất nhỏ hơn $10^{-6}$.
:::

Phần 2 của định lý là cách tính phân phối của $X_n$ trên máy tính. Đừng lập $P^n$. Đẩy phân phối về phía trước từng bước một: $\mu P^{n+1} = (\mu P^n) P$. Mỗi bước tốn một lượt duyệt qua ma trận. Phương thức `Forward` của gói Go thực hiện một bước.

```go file=examples/P1/markov/markov.go region=forward
n := c.N()
next := make([]float64, n)
for i := 0; i < n; i++ {
    if mu[i] == 0 {
        continue
    }
    for j := 0; j < n; j++ {
        next[j] += mu[i] * c.P[i][j] // P(X_t = i) P(i -> j)
    }
}
return next
```

::: pitfall pit:markov-power-entry
Phần tử $P^n(i, j)$ không phải là lũy thừa $P(i, j)^n$. Trong xích thời tiết, $P(0, 2)^2 = 0.01$, nhưng $P^2(0, 2) = 0.18$. Lũy thừa $P(i, j)^n$ là xác suất của một đường đi, đường đi ở lại trên mũi tên $i \to j$; nó chỉ có nghĩa khi $i = j$, dưới dạng $P(i, i)^n$, xác suất ở lại $i$ trong $n$ bước. Phần tử $P^n(i, j)$ cộng tất cả các đường đi.
:::

## Ma trận chuyển như một ma trận {#sec:markov-matrix-link link=A1}

Mục này dùng ma trận từ A1, và phần còn lại của chương không phụ thuộc vào nó. Với một không gian trạng thái hữu hạn $S = \{1, \dots, m\}$, các số $P(i, j)$ tạo thành một [[matrix|ma trận]] $P$ cỡ $m \times m$. Phép đệ quy @eq:markov-n-step là [[matrix-product|tích ma trận]]: $P^{n+1} = P^n P$, nên $P^n$ là lũy thừa bậc $n$ của $P$, và @eq:markov-ck là quy tắc $P^{m+n} = P^m P^n$. Một phân phối $\mu$ là một vectơ hàng, và phân phối của $X_n$ là vectơ hàng $\mu P^n$.

A1 viết một xích Markov bằng các cột: [[stochastic-matrix|ma trận ngẫu nhiên]] của nó (@def:stochastic-matrix) có các cột với tổng bằng 1, và vectơ trạng thái là một cột $\mathbf{x}_{n+1} = A \mathbf{x}_n$. Hai dạng là chuyển vị của nhau: $A = P^{\mathsf T}$. Sách xác suất dùng hàng, như ở đây, vì một đường đi được đọc từ trái sang phải.

Hai sự kiện của A1 giải thích giới hạn trong @fig:n-step. Thứ nhất, 1 là một trị riêng của mỗi ma trận ngẫu nhiên (@thm:stochastic-eigenvalue). Trong dạng hàng, vectơ $\mathbf{1}$ gồm toàn số một thỏa mãn $P \mathbf{1} = \mathbf{1}$, vì phần tử $i$ của $P \mathbf{1}$ là tổng hàng $\sum_j P(i, j) = 1$. Thứ hai, nếu $P$ có một cơ sở gồm các vectơ riêng, thì các lũy thừa $P^n$ là một tổng các số hạng $\lambda^n$ nhân với các ma trận cố định. Ma trận thời tiết có các trị riêng
$$ 1 , \qquad \lambda_2 = \frac{3 + \sqrt 3}{10} \approx 0.4732 , \qquad \lambda_3 = \frac{3 - \sqrt 3}{10} \approx 0.1268 . $$
Vậy $P^n$ tiến đến ma trận ứng với phần của trị riêng 1, và sai số giảm như $0.4732^n$. Mỗi hàng của giới hạn là vectơ riêng trái $\pi$ với $\pi P = \pi$ và các phần tử có tổng bằng 1. Mục 6 tìm vectơ này mà không dùng ma trận, và Mục 7 chứng minh giới hạn mà không dùng trị riêng. Chứng minh bằng ma trận cần các trị riêng của $P$; chứng minh bằng ghép cặp đúng cho mọi xích hữu hạn tối giản không tuần hoàn.

::: check chk:markov-n-step
1. Trong xích của @ex:markov-three, hãy tính $P^2(1, j)$ với $j = 1, 2, 3$.
2. Trong xích thời tiết, hãy tìm $P^2(2, 0)$, xác suất nắng hai ngày sau một ngày mưa.
3. Hãy giải thích bằng @eq:markov-ck vì sao $P^{2n}(i, i) \ge P^n(i, j) P^n(j, i)$ với mọi trạng thái $i, j$.
:::
