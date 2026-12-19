---
title: Các biến cố hiếm theo thời gian
source: content/P1-probability/05-discrete-distributions/05-dl-rare-events.md
source_hash: "34431a18"
translator: agent
reviewed_by: ""
---

Các cuộc gọi đến một tổng đài hỗ trợ vào những thời điểm ngẫu nhiên, khoảng 3 cuộc mỗi phút. Không ai quyết định khi nào các cuộc gọi đến, và mỗi người gọi hành động độc lập với những người khác. Có bao nhiêu cuộc gọi đến trong hai phút, và ta phải chờ bao lâu cho cuộc gọi tiếp theo? Mục này dựng một mô hình cho những thời điểm ngẫu nhiên như vậy từ phân phối nhị thức, rồi quay lại số liệu ngựa đá.

## Một mô hình với các khe thời gian nhỏ

Cắt trục thời gian thành các khe có độ dài $1/n$, với $n$ lớn. Trong mỗi khe, một biến cố (một cuộc gọi) xảy ra với xác suất $\lambda / n$, độc lập với các khe khác. Ta bỏ qua khả năng có hai biến cố trong một khe, khả năng này nhỏ khi $n$ lớn. Vậy các biến cố của các khe là mô hình tung đồng xu vô hạn lần với $\mathbb{P}(\text{mặt ngửa}) = \lambda / n$, như trong @thm:cp-coin-tossing, và số $\lambda$ là số biến cố trung bình trong một đơn vị thời gian.

Gọi $N_n(t)$ là số biến cố trong $\lfloor nt \rfloor$ khe đầu tiên, tức là cho đến thời điểm $t$. Gọi $T_n$ là thời điểm của biến cố đầu tiên: $T_n = j / n$ khi biến cố đầu tiên nằm trong khe $j$.

::: proposition prop:dl-slots-limit (Số đếm và thời gian chờ trong mô hình khe)
Cho $\lambda > 0$ và $t > 0$.

1. $N_n(t) \sim \operatorname{Bin}(\lfloor nt \rfloor, \lambda / n)$, và $\mathbb{P}(N_n(t) = k) \to e^{-\lambda t} (\lambda t)^k / k!$ với mỗi $k$, khi $n \to \infty$.
2. $n T_n \sim \operatorname{Geom}(\lambda / n)$, và $\mathbb{P}(T_n > t) \to e^{-\lambda t}$ khi $n \to \infty$.
3. Số biến cố trong các khoảng thời gian rời nhau là độc lập.
:::

::: proof
1. Số đếm là số mặt ngửa trong $\lfloor nt \rfloor$ phép thử độc lập, mỗi phép thử có xác suất $\lambda / n$. Vì $nt - 1 < \lfloor nt \rfloor \le nt$, tích $\lfloor nt \rfloor \cdot \lambda / n$ tiến tới $\lambda t$. Bây giờ áp dụng @thm:poisson-limit dọc theo các số $m = \lfloor nt \rfloor$.
2. Khe của biến cố đầu tiên là số thứ tự của phép thử có mặt ngửa đầu tiên, có phân phối $\operatorname{Geom}(\lambda / n)$. Theo @eq:dl-geometric-tail, $\mathbb{P}(T_n > t) = \mathbb{P}(n T_n > \lfloor nt \rfloor) = (1 - \lambda / n)^{\lfloor nt \rfloor}$. Như trong chứng minh của @thm:poisson-limit, $\lfloor nt \rfloor \log(1 - \lambda / n) \to -\lambda t$, nên đại lượng này tiến tới $e^{-\lambda t}$.
3. Các khoảng thời gian rời nhau chứa các tập khe rời nhau, không kể các khe ở hai đầu của chúng. Các biến cố xác định bởi các khối phép thử độc lập rời nhau là độc lập, theo @exr:cp-blocks.
:::

::: lean prop:dl-slots-limit
:::

Vậy trong giới hạn, số biến cố trong một khoảng có độ dài $t$ có phân phối $\operatorname{Poisson}(\lambda t)$, số đếm trong các khoảng rời nhau là độc lập, và thời gian chờ biến cố đầu tiên có đuôi $e^{-\lambda t}$. Giới hạn này là quá trình Poisson. Chương 6 lấy giới hạn của thời gian chờ và tìm ra phân phối mũ, phân phối liên tục tương ứng với phân phối hình học (@prop:exponential-geometric-limit). Tính không nhớ của phân phối hình học vẫn còn sau khi qua giới hạn.

Với tổng đài hỗ trợ, $\lambda = 3$ mỗi phút. Số cuộc gọi trong hai phút có phân phối $\operatorname{Poisson}(6)$, với kỳ vọng 6. Khả năng không có cuộc gọi nào trong 20 giây là $e^{-3/3} = e^{-1} \approx 0.37$. Trong mô hình khe với $n = 10$ khe mỗi phút, khả năng này là $(1 - 0.3)^{3} \approx 0.343$, và với $n = 100$ nó là $0.97^{33} \approx 0.366$.

## Số liệu ngựa đá

Quay lại số liệu của Bortkiewicz ở đầu chương [@bortkiewicz1898]. Một quân đoàn có hàng nghìn binh sĩ, và mỗi người có một khả năng nhỏ bị ngựa đá chết trong một năm. Nếu các binh sĩ gần như độc lập, số người chết trong một quân đoàn-năm phải gần với phân phối Poisson. Bảng dưới đây cho các số đếm của 200 quân đoàn-năm.

| số người chết $k$ | 0 | 1 | 2 | 3 | 4 | tổng |
|---|---|---|---|---|---|---|
| số quân đoàn-năm | 109 | 65 | 22 | 3 | 1 | 200 |

Để khớp một phân phối Poisson, ta lấy tham số của nó bằng trung bình mẫu, vì $\mathbb{E}[X] = \lambda$ (@thm:poisson-mean-variance). Chương trình dưới đây tính số quan sát, trung bình mẫu và phương sai mẫu của một bảng số đếm.

```go file=examples/P1/horsekick/horsekick.go region=fit
s, s2 := 0.0, 0.0
for k, c := range counts {
    n += c
    s += float64(k * c)      // the total number of events
    s2 += float64(k * k * c) // the sum of the squares
}
mean = s / float64(n)
variance = s2/float64(n) - mean*mean
```

Tổng số người chết là $65 + 2 \cdot 22 + 3 \cdot 3 + 4 \cdot 1 = 122$, nên trung bình là $122 / 200 = 0.61$. Tổng các bình phương là $65 + 4 \cdot 22 + 9 \cdot 3 + 16 \cdot 1 = 196$, nên phương sai mẫu là $196 / 200 - 0.61^2 = 0.6079$. Trung bình và phương sai gần bằng nhau, đúng như phân phối Poisson đòi hỏi.

Tiếp theo ta tính các số đếm mà $\operatorname{Poisson}(0.61)$ dự đoán trong 200 quân đoàn-năm. Ô cuối cùng gom mọi giá trị từ $m - 1$ trở lên, để tổng các số đếm dự đoán bằng 200.

```go file=examples/P1/horsekick/horsekick.go region=expected
rest := float64(n)
for k := 0; k < m-1; k++ {
    e[k] = float64(n) * Poisson(lambda, k) // n times P(X = k)
    rest -= e[k]
}
e[m-1] = rest // n times P(X >= m-1)
```

| số người chết $k$ | 0 | 1 | 2 | 3 | 4 trở lên |
|---|---|---|---|---|---|
| quan sát | 109 | 65 | 22 | 3 | 1 |
| dự đoán | 108.67 | 66.29 | 20.22 | 4.11 | 0.71 |

Sự phù hợp rất sát ở mọi ô. Một giáo trình thống kê đo nó bằng tổng của $(\text{quan sát} - \text{dự đoán})^2 / \text{dự đoán}$ trên các ô. Khi gộp các ô ứng với 3 người chết trở lên, để mỗi số đếm dự đoán gần 5 hoặc lớn hơn, tổng này vào khoảng 0.32. Một tổng nhỏ như vậy là điển hình khi mô hình đúng. @fig:dl-rare-events cho thấy cùng phép so sánh đó.

Phép khớp không chứng minh rằng các cú đá là độc lập. Nó cho thấy dữ liệu phù hợp với một mô hình gồm nhiều khả năng nhỏ độc lập, và kỳ vọng là đủ để mô tả chúng. Đây là ý nghĩa của tên cuốn sách của Bortkiewicz, “luật số nhỏ”.

::: pitfall pit:dl-fit-not-proof (Khớp tốt không phải là cơ chế)
Nhiều mô hình có kỳ vọng 0.61 và nhiều khả năng nhỏ độc lập cho gần như cùng một phân phối. Vậy phép khớp Poisson không thể cho biết liệu mỗi binh sĩ có cùng một khả năng, hay các khả năng thay đổi từ quân đoàn này sang quân đoàn khác nhưng vẫn nhỏ. Điều mà phép khớp loại trừ được là sự gom nhóm mạnh: khi đó phương sai sẽ vượt quá kỳ vọng.
:::

::: check chk:dl-rare-events
1. Các lỗi trong một văn bản dài xuất hiện với cường độ 0.5 lỗi mỗi trang, như trong mô hình khe. Tìm xác suất 4 trang không có lỗi nào, và kỳ vọng của số lỗi trên 4 trang đó.
2. Trong mô hình khe, giải thích vì sao số đếm trên $[0, 1]$ và trên $[1, 2]$ độc lập, còn số đếm trên $[0, 2]$ và trên $[1, 3]$ thì không.
3. Dùng phân phối đã khớp $\operatorname{Poisson}(0.61)$ để dự đoán số quân đoàn-năm có ít nhất 2 người chết. So sánh với dữ liệu.
:::
