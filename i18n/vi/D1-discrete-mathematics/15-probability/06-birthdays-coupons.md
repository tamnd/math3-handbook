---
title: Phép thử, ngày sinh và phiếu thưởng
source: content/D1-discrete-mathematics/15-probability/06-birthdays-coupons.md
source_hash: "3a1a1252"
translator: agent
reviewed_by: ""
---

Mục này áp dụng các công cụ của chương cho bốn phép thử kinh điển. Các phép thử độc lập cho phân phối nhị thức và phân phối hình học. Bài toán ngày sinh và bài toán người sưu tầm phiếu là hai câu hỏi về các lần rút ngẫu nhiên có lặp lại, và cả hai đều có câu trả lời làm phần lớn mọi người bất ngờ.

## Phân phối nhị thức

Lấy $n$ phép thử độc lập, mỗi phép thử có xác suất thành công $q$, trong không gian tích của Mục 3. Gọi $X$ là số lần thành công.

::: proposition prop:dp-binomial (Phân phối nhị thức)
Với $k = 0, 1, \dots, n$,
$$ \mathbb{P}(X = k) = \binom{n}{k} q^k (1 - q)^{n - k} . $$
Trung bình của $X$ là $nq$ và phương sai của nó là $nq(1 - q)$.
:::

::: proof
Một kết cục là một từ độ dài $n$ trên $\{0, 1\}$, và một từ có $k$ chữ số một có trọng số $q^k (1 - q)^{n - k}$. Theo @thm:count-subsets, có $\binom{n}{k}$ từ như vậy. Trung bình và phương sai lấy từ @ex:dp-variance-trials.
:::

::: lean prop:dp-binomial
:::

Các xác suất có tổng bằng $(q + (1 - q))^n = 1$ theo định lý nhị thức. Phân phối này là phân phối nhị thức $\operatorname{Bin}(n, q)$, và @fig:binomial-bars vẽ nó với $n = 10$.

::: figure fig:binomial-bars {fig=d1-binomial-bars width=1.0}
Các phân phối nhị thức với $n = 10$ và các xác suất thành công $q = 0.2$, $0.5$ và $0.8$. Mỗi cột là $\mathbb{P}(X = k)$. Đỉnh nằm gần trung bình $nq$, được đánh dấu bằng một tam giác. Trường hợp $q = 0.8$ là trường hợp $q = 0.2$ qua gương, vì thành công và thất bại đổi chỗ cho nhau.
:::

## Chờ một lần thành công

Bây giờ gọi $W$ là số thứ tự của phép thử có lần thành công đầu tiên, trong một chuỗi dài các phép thử. Lần thành công đầu tiên đến sau phép thử $k$ đúng khi $k$ phép thử đầu tiên đều thất bại, nên
$$ \mathbb{P}(W > k) = (1 - q)^k \qquad \text{và} \qquad \mathbb{P}(W = k) = (1 - q)^{k - 1} q . $$ {#eq:dp-geometric}
Đây là phân phối hình học. Trong một không gian gồm $n$ phép thử, $W$ chỉ được định nghĩa khi có một phép thử nào đó thành công. Vì vậy ta xét $W_n = \min(W, n + 1)$, bằng $n + 1$ khi cả $n$ phép thử đều thất bại. Một tổng các biến chỉ thị cho trung bình của nó.

::: proposition prop:dp-tail-sum (Trung bình từ các đuôi)
Một biến ngẫu nhiên $Y$ với các giá trị trong $\{0, 1, \dots, m\}$ có $\mathbb{E}[Y] = \sum_{k=0}^{m-1} \mathbb{P}(Y > k)$. Đặc biệt
$$ \mathbb{E}[W_n] = \sum_{k=0}^{n} (1 - q)^k = \frac{1 - (1 - q)^{n+1}}{q} . $$
:::

::: proof
Tại mỗi kết cục, $Y = \sum_{k=0}^{m-1} \chi_{\{Y > k\}}$, vì đúng $Y$ biến chỉ thị bằng 1: những biến có $k < Y$. Lấy kỳ vọng theo tính tuyến tính. Với $W_n$, với $m = n + 1$, biến cố $\{W_n > k\}$ là “$k$ phép thử đầu tiên thất bại” khi $k \le n$, và tổng cấp số nhân cho dạng đóng.
:::

::: lean prop:dp-tail-sum
:::

Khi $n$ tăng, $\mathbb{E}[W_n]$ tăng tới $1/q$. Vậy về lâu dài, bạn chờ $1/q$ phép thử để có một lần thành công với xác suất $q$: trung bình 6 lần gieo xúc xắc để được một mặt 6. Một không gian có vô hạn kết cục chứa được toàn bộ dãy phép thử và cho đúng $\mathbb{E}[W] = 1/q$. P1 xây dựng các không gian như vậy, và ta dùng giá trị $1/q$ ở dưới.

## Bài toán ngày sinh

Cần bao nhiêu người trong một phòng để nhiều khả năng có hai người trong số đó trùng ngày sinh? Giả sử có $N$ ngày sinh đồng khả năng, $N = 365$, và mọi người độc lập với nhau. $n$ ngày sinh tạo thành một từ độ dài $n$ trên $N$ chữ cái, mọi từ có cùng trọng số $N^{-n}$.

::: proposition prop:birthday (Bài toán ngày sinh)
Xác suất để $n$ người có $n$ ngày sinh khác nhau là
$$ q_n = \frac{N (N - 1) \cdots (N - n + 1)}{N^n} = \prod_{i=0}^{n-1} \Bigl(1 - \frac{i}{N}\Bigr) \le \exp\Bigl(-\frac{n(n - 1)}{2N}\Bigr) . $$ {#eq:dp-birthday}
Số cặp người trùng ngày sinh kỳ vọng là $\binom{n}{2} / N$.
:::

::: proof
Các từ có $n$ chữ cái khác nhau là các đơn ánh từ $n$ người vào $N$ ngày, và theo @thm:count-injections có $N^{\underline{n}}$ đơn ánh như vậy. Chia cho $N^n$. Với cận, dùng $1 - x \le e^{-x}$ cho mỗi thừa số, và $0 + 1 + \dots + (n - 1) = n(n - 1)/2$. Với các cặp, gọi $A_{ij}$ là biến cố người $i$ và người $j$ trùng ngày sinh. Xác suất của nó là $1/N$, và @eq:dp-count-mean cộng $\binom{n}{2}$ số hạng như vậy.
:::

::: lean prop:birthday
:::

Với $N = 365$, xác suất $1 - q_n$ có một cặp trùng ngày sinh vượt $1/2$ tại $n = 23$, khi đó nó vào khoảng $0.507$. Với 23 người có $\binom{23}{2} = 253$ cặp, và mỗi cặp trùng nhau với xác suất $1/365$, nên trung bình có $0.69$ cặp trùng. @fig:birthday-curve cho thấy toàn bộ đường cong, và nó tăng nhanh: với 50 người, gần như chắc chắn có một cặp trùng ngày sinh. Cận cho thấy lý do. Một lần trùng trở nên nhiều khả năng ngay khi $n^2$ so sánh được với $N$, nên sau khoảng $\sqrt{N}$ lần rút, chứ không phải $N$.

::: figure fig:birthday-curve {fig=d1-birthday-curve width=0.9}
Xác suất $1 - q_n$ để trong $n$ người có hai người trùng ngày sinh, với $N = 365$. Đường nét đứt, cận dưới $1 - \exp(-n(n-1)/730)$ lấy từ @eq:dp-birthday, gần như nằm trên nó. Các chấm là các ước lượng từ @alg:simulate-finite với $T = 20\,000$ lần chạy. Xác suất vượt $1/2$ tại $n = 23$.
:::

Mô phỏng rút các ngày sinh cho đến khi có một ngày lặp lại:

```go file=examples/D1/simulate/simulate.go region=birthday
seen := make([]bool, days)
for i := 0; i < n; i++ {
    d := r.IntN(days) // the birthday of person i
    if seen[d] {
        return true
    }
    seen[d] = true
}
return false
```

## Người sưu tầm phiếu

Mỗi hộp ngũ cốc chứa một trong $n$ loại phiếu, mỗi loại với xác suất $1/n$, một cách độc lập. Trung bình bạn phải mua bao nhiêu hộp để sưu tầm đủ cả $n$ loại? Gọi $T$ là số hộp này. Ta viết $H_n = 1 + \frac{1}{2} + \dots + \frac{1}{n}$ cho số điều hòa thứ $n$.

::: proposition prop:coupon-collector (Người sưu tầm phiếu) {lean="none: Lean chỉ cộng các kỳ vọng của n thời gian chờ, vì không gian các dãy hộp vô hạn và biến ngẫu nhiên T chưa được dựng"}
Số hộp kỳ vọng là $\mathbb{E}[T] = n H_n$.
:::

::: proof
Chia các hộp thành các giai đoạn. Giai đoạn $i$, với $i = 0, 1, \dots, n - 1$, bắt đầu khi bạn có $i$ loại và kết thúc với hộp mang đến một loại mới. Gọi $T_i$ là số hộp trong giai đoạn $i$, nên $T = T_0 + T_1 + \dots + T_{n-1}$. Trong giai đoạn $i$, mỗi hộp mang đến một loại mới với xác suất $(n - i)/n$, độc lập với các hộp trước đó. Vậy $T_i$ là một thời gian chờ một lần thành công với xác suất này, và trung bình của nó là $n/(n - i)$. Theo tính tuyến tính,
$$ \mathbb{E}[T] = \sum_{i=0}^{n-1} \frac{n}{n - i} = n \Bigl(\frac{1}{n} + \frac{1}{n - 1} + \dots + \frac{1}{1}\Bigr) = n H_n . $$
:::

Các giai đoạn cuối là các giai đoạn chậm: riêng loại cuối cùng đã cần trung bình $n$ hộp. Chương 16 chỉ ra rằng $H_n$ nằm giữa $\ln n$ và $\ln n + 1$, nên $\mathbb{E}[T]$ gần với $n \ln n$. Với $n = 50$ loại, $\mathbb{E}[T] = 50 H_{50} \approx 225$. @fig:coupon-collector so sánh công thức với một mô phỏng.

::: figure fig:coupon-collector {fig=d1-coupon-collector width=0.9}
(a) Số hộp kỳ vọng $n H_n$ với $n$ loại phiếu (nét liền), đường cong $n \ln n$ (nét đứt), và trung bình mô phỏng của 2000 lần chạy (các chấm). (b) Với $n = 10$, các trung bình $10/(10 - i)$ của mười giai đoạn, có tổng bằng $10 H_{10} \approx 29.3$; giai đoạn cuối là dài nhất.
:::

Mô phỏng đếm số lần rút cho đến khi mọi loại đều đã xuất hiện:

```go file=examples/D1/simulate/simulate.go region=coupons
have := make([]bool, n)
kinds, draws := 0, 0
for kinds < n {
    c := r.IntN(n) // the kind of the next coupon
    draws++
    if !have[c] {
        have[c] = true
        kinds++
    }
}
return draws
```

::: check chk:dp-trials
1. Một đồng xu cân đối được tung 6 lần. Tìm xác suất được đúng 3 lần mặt ngửa, và xác suất được ít nhất một lần mặt ngửa.
2. Cần bao nhiêu người để số cặp trùng ngày sinh kỳ vọng ít nhất bằng 1?
3. Tìm $\mathbb{E}[T]$ cho bài toán người sưu tầm phiếu với $n = 4$.
:::
