---
title: Bảng các phân phối rời rạc
source: content/P1-probability/05-discrete-distributions/06-dl-table.md
source_hash: "011ece61"
translator: agent
reviewed_by: ""
---

Sáu phân phối của chương này đến từ cùng một mô hình, một dãy phép thử với thành công hoặc thất bại. Mục này tập hợp các công thức của chúng vào một bảng và cho thấy các phân phối liên hệ với nhau như thế nào. Mục kết thúc bằng một hướng dẫn chọn phân phối cho một bài toán.

## Bảng

Trong bảng, $0 < p < 1$ là xác suất thành công, $q = 1 - p$, và $\lambda > 0$. Với phân phối siêu bội, $p = K/N$.

| phân phối | giá trị $k$ | $\mathbb{P}(X = k)$ | $\mathbb{E}[X]$ | $\operatorname{Var}(X)$ |
|---|---|---|---|---|
| $\operatorname{Ber}(p)$ | $0, 1$ | $p^k q^{1-k}$ | $p$ | $pq$ |
| $\operatorname{Bin}(n, p)$ | $0, \ldots, n$ | $\binom{n}{k} p^k q^{n-k}$ | $np$ | $npq$ |
| $\operatorname{Geom}(p)$ | $1, 2, \ldots$ | $q^{k-1} p$ | $1/p$ | $q/p^2$ |
| $\operatorname{NegBin}(r, p)$ | $r, r+1, \ldots$ | $\binom{k-1}{r-1} p^r q^{k-r}$ | $r/p$ | $rq/p^2$ |
| $\operatorname{Hyp}(N, K, n)$ | $0, \ldots, n$ | $\binom{K}{k}\binom{N-K}{n-k} / \binom{N}{n}$ | $np$ | $npq \frac{N-n}{N-1}$ |
| $\operatorname{Poisson}(\lambda)$ | $0, 1, 2, \ldots$ | $e^{-\lambda} \lambda^k / k!$ | $\lambda$ | $\lambda$ |

Các kỳ vọng và phương sai đến từ @thm:binomial-mean-variance, @prop:dl-geometric-mean-variance, @prop:dl-negative-binomial-sum, @prop:dl-hypergeometric-mean-variance và @thm:poisson-mean-variance. Phương sai $rq/p^2$ của phân phối nhị thức âm cần đến phương sai của một tổng các biến độc lập, mà Chương 7 chứng minh. Chương 9 thêm một cột: hàm sinh của mỗi phân phối, cho tất cả các mômen cùng một lúc.

## Các phân phối liên hệ với nhau như thế nào

@fig:dl-law-table vẽ sáu phân phối và các liên hệ giữa chúng.

::: figure fig:dl-law-table {fig=p1-law-table width=1}
Sáu phân phối rời rạc kinh điển. Một mũi tên liền từ một phân phối tới một phân phối khác có nghĩa là “tổng của các bản sao độc lập của phân phối thứ nhất có phân phối thứ hai”. Một mũi tên nét đứt có nghĩa là “phân phối thứ nhất tiến tới phân phối thứ hai trong một giới hạn”. Một dấu bằng đánh dấu một trường hợp riêng.
:::

1. Một biến Bernoulli là trường hợp nhị thức $n = 1$: $\operatorname{Ber}(p) = \operatorname{Bin}(1, p)$. Tổng của $n$ biến $\operatorname{Ber}(p)$ độc lập có phân phối $\operatorname{Bin}(n, p)$.
2. Phân phối hình học là trường hợp nhị thức âm $r = 1$: $\operatorname{Geom}(p) = \operatorname{NegBin}(1, p)$. Các khoảng chờ giữa các lần thành công độc lập và có phân phối hình học, nên thời điểm của lần thành công thứ $r$ là tổng của $r$ biến $\operatorname{Geom}(p)$ độc lập.
3. Phân phối nhị thức và phân phối nhị thức âm mô tả cùng các phép thử từ hai phía. Với $X_n$ là số lần thành công trong $n$ phép thử và $T_r$ là thời điểm của lần thành công thứ $r$, các biến cố $\{X_n \ge r\}$ và $\{T_r \le n\}$ bằng nhau.
4. Phân phối siêu bội tiến tới phân phối nhị thức khi bình lớn dần và $K/N \to p$ (@prop:hypergeometric-binomial-limit).
5. Phân phối nhị thức tiến tới phân phối Poisson khi $n \to \infty$ và $np \to \lambda$ (@thm:poisson-limit).
6. Tổng của các biến Poisson độc lập lại có phân phối Poisson, với kỳ vọng là tổng các kỳ vọng. @exr:dl-poisson-sum chứng minh điều này.

Mục 3 biến một câu hỏi về thời gian chờ thành một câu hỏi về phép đếm. Chẳng hạn, mặt sáu thứ ba của một con xúc xắc xuất hiện chậm nhất ở lần gieo thứ mười khi và chỉ khi mười lần gieo cho ít nhất ba mặt sáu. Vậy $\mathbb{P}(T_3 \le 10) = \mathbb{P}(X_{10} \ge 3)$, với $X_{10} \sim \operatorname{Bin}(10, 1/6)$, và giá trị này khoảng 0.225.

## Chọn một phân phối

Trong một bài toán, bạn hãy đặt ba câu hỏi về phép thử.

1. Số phép thử cố định, hay ta chờ một lần thành công? Một số phép thử cố định gợi ý phân phối nhị thức. Một thời gian chờ gợi ý phân phối hình học hoặc phân phối nhị thức âm.
2. Các phép thử có độc lập với cùng một khả năng không? Các lần rút không hoàn lại từ một tổng thể nhỏ thì không, và chúng cho phân phối siêu bội.
3. Các phép thử có nhiều và các lần thành công có hiếm, đến mức chỉ biết kỳ vọng không? Khi đó hãy dùng phân phối Poisson.

::: pitfall pit:dl-wrong-law (Dùng một phân phối ngoài mô hình của nó)
Mỗi phân phối trong bảng là một định lý về một mô hình, không phải một mô tả dữ liệu. Số con trai trong các gia đình có 4 con không có đúng phân phối $\operatorname{Bin}(4, 1/2)$: khả năng sinh con trai gần 0.51, và nó có thể thay đổi từ gia đình này sang gia đình khác. Trước khi dùng một phân phối, bạn hãy kiểm tra xem mô hình của nó có phù hợp với phép thử không.
:::

::: check chk:dl-table
1. Phân phối nào mô tả mỗi số đếm sau? (a) Số lần gieo một con xúc xắc cho đến mặt sáu đầu tiên. (b) Số lá cơ trong một xấp 5 lá bài. (c) Số lỗi in trong một cuốn sách 300 trang. (d) Số mặt ngửa trong 20 lần tung một đồng xu.
2. Dùng mục 3 của danh sách trên để viết $\mathbb{P}(T_2 > 5)$, với $T_2$ là thời điểm của mặt ngửa thứ hai khi tung một đồng xu cân đối, thành một xác suất nhị thức, và tính nó.
3. Một biến có kỳ vọng 4 và phương sai 4. Nó có thể có những phân phối nào trong bảng?
:::
