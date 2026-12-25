---
title: Các điểm tăng
source: content/P4-stochastic-processes/11-brownian-paths/06-bpth-increase.md
source_hash: "c5d1adf6"
translator: agent
reviewed_by: ""
---

Một quỹ đạo không đi lên trên bất kỳ khoảng nào. Liệu nó có thể có một thời điểm riêng lẻ mà tại đó nó chuyển từ các giá trị thấp hơn sang các giá trị cao hơn không?

::: definition def:bpth-point-of-increase (Điểm tăng)
Một thời điểm $t > 0$ là một **điểm tăng** của hàm $f \colon [0, \infty) \to \mathbb{R}$ nếu có $\varepsilon \in (0, t]$ sao cho
$$ f(u) \le f(t) \text{ với } u \in [t - \varepsilon, t] \qquad \text{và} \qquad f(t) \le f(v) \text{ với } v \in [t, t + \varepsilon] . $$
:::

::: lean def:bpth-point-of-increase
:::

Hầu chắc chắn một thời điểm cố định $t > 0$ không phải là điểm tăng của $B$, vì các giá trị nhỏ hơn $B_t$ xuất hiện ngay sau $t$. Như trong @ex:bpth-exceptional, điều này không loại trừ các điểm tăng ngẫu nhiên. Mục trước cũng không loại trừ chúng.

::: example ex:bpth-one-point (Không đâu đơn điệu nhưng có một điểm tăng)
Lấy một quỹ đạo của $B$ như trong @prop:bpth-nowhere-monotone, và đặt $f(1 + t) = \lvert B_t \rvert$ với $t \ge 0$ và $f(1 - t) = - \lvert B_t \rvert$ với $0 \le t \le 1$. Hàm $f$ liên tục, và $1$ là một điểm tăng. Nhưng $f$ không đơn điệu trên bất kỳ khoảng nào: mỗi khoảng chứa một khoảng nhỏ hơn trên đó $B$ không có không điểm, và ở đó $\lvert B \rvert$ bằng $B$ hoặc $-B$. Vậy một chứng minh phải dùng nhiều hơn việc không có khoảng đơn điệu.
:::

::: proposition prop:bpth-no-increase (Không có điểm tăng) {lean="none: chứng minh của Dvoretzky, Erdős và Kakutani là dài và Lean chưa có"}
Hầu chắc chắn quỹ đạo của một chuyển động Brown không có điểm tăng nào.
:::

Đây là một định lý của Dvoretzky, Erdős và Kakutani [@dvoretzky1961]. Phần còn lại của mục này trình bày phác thảo một chứng minh bằng bước ngẫu nhiên [@morters2010, Section 5.2]. Đó không phải là một chứng minh đầy đủ. @exr:bpth-dvoretzky1961 bổ sung các bước cho bước ngẫu nhiên và thừa nhận một sự kiện về chuyển động Brown.

Trên một lưới gồm $n$ bước, xét các giá trị $S_k = B_{k/n}$. Gọi $k$ là một điểm tăng của $S_0, \ldots, S_n$ nếu $S_i \le S_k$ với mọi $i \le k$ và $S_k \le S_j$ với mọi $j \ge k$. Ý tưởng đầu tiên là đếm trung bình số điểm này. Trung bình đó không dần về $0$.

::: lemma lem:bpth-one-on-average (Trung bình một điểm tăng) {lean="none: chứng minh cần một bổ đề tổ hợp cho các bước đi khả hoán, mà Lean chưa có"}
Cho $S_0 = 0$ và cho $S_k$ là tổng của $k$ bước độc lập có phân phối $N(0, \sigma^2)$, $\sigma > 0$. Với mỗi $n$, kỳ vọng của số điểm tăng của $S_0, \ldots, S_n$ bằng $1$.
:::

::: proof
Đặt $A_k = \{S_i \le S_k \text{ với } i \le k\}$ và $C_k = \{S_j \ge S_k \text{ với } j \ge k\}$. Chúng phụ thuộc vào các tập bước rời nhau, nên $k$ là điểm tăng với xác suất $\mathbb{P}(A_k) \, \mathbb{P}(C_k)$. Các bước đối xứng, nên $\mathbb{P}(C_k) = \mathbb{P}(S_j \le S_k \text{ với } j \ge k)$. Do đó tích này là xác suất để giá trị lớn nhất của $S_0, \ldots, S_n$ đạt được tại $k$. Hầu chắc chắn giá trị lớn nhất đạt được tại đúng một $k$, vì không có hai giá trị nào bằng nhau. Vậy tổng các xác suất bằng $1$.
:::

Vậy đếm trung bình không chứng minh được gì. Ý tưởng thứ hai là các điểm tăng xuất hiện theo nhóm. Giả sử bước ngẫu nhiên có một điểm tăng, và gọi $k$ là điểm tăng đầu tiên. Sau $k$, bước ngẫu nhiên là một bước ngẫu nhiên nằm trên $S_k$. Một thời điểm muộn hơn $l$ cũng là một điểm tăng nếu bước ngẫu nhiên nằm dưới $S_l$ từ $k$ đến $l$, và nằm trên $S_l$ sau $l$. Xác suất có điều kiện của điều này ít nhất bằng một hằng số nhân $1/(l - k)$. Vậy một khi có một điểm tăng trong nửa đầu, thì trung bình có ít nhất $c \log n$ điểm tăng. Vì trung bình trên mọi bước ngẫu nhiên bằng $1$, xác suất có một điểm tăng trong nửa đầu không vượt quá $1/(c \log n)$. Nửa sau tương tự nhờ đảo thời gian. Vậy một bước ngẫu nhiên gồm $n$ bước có điểm tăng với xác suất không vượt quá $C / \log n$.

Ý tưởng thứ ba chuyển điều này sang $B$. Giữa hai thời điểm lưới, một điểm tăng của quỹ đạo không nhất thiết sinh ra một điểm tăng của các giá trị lưới. Vì lý do này, chứng minh xét $B$ tại các thời điểm liên tiếp mà tại đó nó đã dịch chuyển thêm một lượng nhỏ $r > 0$. Các giá trị này tạo thành một bước ngẫu nhiên đơn giản, và một điểm tăng của $B$ sinh ra một điểm tăng của bước ngẫu nhiên đó. Khi $r \downarrow 0$, số bước dần ra vô cùng và cận $C / \log n$ dần về $0$.

@alg:bpth-increase tìm các điểm tăng của một bước ngẫu nhiên trong một lượt duyệt. Nó lưu các thời điểm mà không giá trị nào trước đó loại trừ, và xóa một thời điểm như vậy khi theo sau có một giá trị nhỏ hơn. Các giá trị tại những thời điểm được lưu không bao giờ giảm, nên giá trị nhỏ hơn chỉ xóa các thời điểm ở cuối danh sách.

::: algorithm alg:bpth-increase (Các điểm tăng của một bước ngẫu nhiên) {lean="none: thư viện này chỉ có một phần của tính đúng đắn của thuật toán"}
```go file=examples/P4/bmpaths/bmpaths.go region=increase
// PointsOfIncrease returns the times k with b[i] <= b[k] for i <= k and
// b[k] <= b[j] for j >= k.
func PointsOfIncrease(b []float64) []int {
    var keep []int
    top := math.Inf(-1)
    for k, x := range b {
        for len(keep) > 0 && b[keep[len(keep)-1]] > x {
            keep = keep[:len(keep)-1]
        }
        if x >= top {
            keep, top = append(keep, k), x
        }
    }
    return keep
}
```
:::

::: example ex:bpth-increase-count (Bước ngẫu nhiên có điểm tăng hiếm đến mức nào?)
Phép thử Go mô phỏng $10\,000$ bước ngẫu nhiên với các bước chuẩn cho mỗi độ dài $n$ trong ba độ dài. Bảng cho tỉ lệ các bước ngẫu nhiên có ít nhất một điểm tăng, số điểm tăng trung bình trên mọi bước ngẫu nhiên, và trung bình trên các bước ngẫu nhiên có điểm tăng.

| $n$ | tỉ lệ có điểm tăng | trung bình, mọi bước ngẫu nhiên | trung bình, bước ngẫu nhiên có điểm tăng |
| --- | --- | --- | --- |
| $2^4$ | $0.339$ | $0.989$ | $2.91$ |
| $2^8$ | $0.239$ | $0.988$ | $4.13$ |
| $2^{12}$ | $0.179$ | $0.995$ | $5.56$ |

Cột thứ ba khớp với @lem:bpth-one-on-average. Cột cuối tăng theo $\log n$, như ý tưởng thứ hai nói, và tỉ lệ giảm. Tỉ lệ giảm chậm: $\log n$ tăng gấp ba từ hàng đầu đến hàng cuối, còn tỉ lệ chỉ giảm còn khoảng một nửa. Vậy một mô phỏng trên một lưới không thể cho thấy $B$ không có điểm tăng.
:::

@fig:bpth-increase cho thấy một điểm tăng trên một lưới thô bị mất đi trên một lưới mịn hơn.

::: figure fig:bpth-increase {fig=p4-bpth-increase width=1.0 panels=2}
Một quỹ đạo mô phỏng từ hạt giống numpy $1617$ trên $[0, 1]$. (a) Trên lưới với bước lưới $2^{-5}$, thời điểm được đánh dấu $0.5625$ là một điểm tăng của $33$ giá trị. Không giá trị nào trước đó cao hơn, và không giá trị nào sau đó thấp hơn. (b) Trên lưới với bước lưới $2^{-12}$, nó không còn là điểm tăng. Ở các đoạn tô đậm, quỹ đạo nằm trên mức nét đứt trước thời điểm được đánh dấu và nằm dưới mức đó sau thời điểm này. Lưới mịn hơn này không có điểm tăng nào.
:::

::: check chk:bpth-increase
1. Một cực tiểu địa phương ngặt của $f$ có phải là một điểm tăng không? Thời điểm $t = 1$ có phải là điểm tăng của $f(t) = (t - 1)^3$ không?
2. Kỳ vọng của số điểm giảm của bước ngẫu nhiên $S_0, \ldots, S_n$ bằng bao nhiêu?
3. Hãy viết ra bước ngẫu nhiên với $n = 1$, và kiểm tra @lem:bpth-one-on-average cho nó.
:::
