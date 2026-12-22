---
title: "Định lý Beck và Fiala"
source: content/D4-probabilistic-method/10-discrepancy/05-dsc-beck-fiala.md
source_hash: "c2ef6aa6"
translator: agent
reviewed_by: ""
---

Các cận cho đến giờ phụ thuộc vào số điểm. Một số hệ là thưa: mỗi điểm chỉ nằm trong vài tập, tuy các tập có thể lớn. Bậc của một điểm là số tập chứa nó. Beck và Fiala tìm ra một cận chỉ phụ thuộc vào bậc lớn nhất $t$. Chứng minh di chuyển một vectơ có các phần tử thực trong $[-1, 1]^n$ đến một đỉnh của hình lập phương, và nó dùng đại số tuyến tính thay cho xác suất.

::: theorem thm:dsc-beck-fiala (Beck và Fiala) {lean="none: iterative rounding with linear algebra; the proof is long"}
Cho $t \ge 1$, và cho $\mathcal{S} = (S_1, \dots, S_m)$ là một hệ tập trên $[n]$ trong đó mỗi điểm nằm trong không quá $t$ tập. Khi đó $\operatorname{disc}(\mathcal{S}) \le 2t - 1$.
:::

::: proof
Một phép tô màu thả nổi là một vectơ $x \in [-1, 1]^n$, với $x(S) = \sum_{j \in S} x_j$. Một điểm $j$ là nổi nếu $\lvert x_j \rvert < 1$, và cố định nếu $x_j = \pm 1$. Một tập là hoạt động nếu nó có nhiều hơn $t$ điểm nổi. Ta bắt đầu tại $x = 0$ và giữ quy tắc sau: mọi tập hoạt động có $x(S) = 0$. Lúc đầu quy tắc đúng, vì $x = 0$.

Giả sử có một điểm nổi. Gọi $F$ là tập các điểm nổi, $p = \lvert F \rvert \ge 1$, và gọi $a$ là số tập hoạt động. Ta đếm các cặp gồm một điểm nổi và một tập hoạt động chứa nó. Mỗi tập hoạt động cho nhiều hơn $t$ cặp, và mỗi điểm nổi cho không quá $t$. Vậy $a (t + 1) \le t p$, và $a < p$. Xét hệ thuần nhất với các ẩn $z_j$, $j \in F$, có một phương trình $\sum_{j \in S \cap F} z_j = 0$ cho mỗi tập hoạt động $S$. Nó có $a$ phương trình và $p > a$ ẩn, nên nó có một nghiệm $z \ne 0$ (@cor:more-unknowns). Đặt $z_j = 0$ với $j \notin F$.

Di chuyển $x$ đến $x + \tau z$, với $\tau > 0$ lớn nhất giữ mọi phần tử trong $[-1, 1]$. Các điểm cố định không di chuyển, và ít nhất một điểm nổi trở thành cố định. Mỗi tập hoạt động trước bước di chuyển giữ nguyên tổng của nó, vì $z(S) = 0$; vậy quy tắc vẫn đúng sau bước di chuyển. Một tập có thể thôi hoạt động, nhưng nó không bao giờ hoạt động trở lại, vì các điểm không bao giờ nổi trở lại. Mỗi bước di chuyển cố định ít nhất một điểm, nên sau không quá $n$ bước, mọi điểm đều cố định, và $x$ là một phép tô màu $\chi$.

Lấy một tập $S$, và xét thời điểm đầu tiên mà $S$ không hoạt động. Đó là lúc bắt đầu, hoặc lúc kết thúc bước di chuyển mà sau đó $S$ có không quá $t$ điểm nổi. Tại thời điểm đó $x(S) = 0$: lúc bắt đầu là vì $x = 0$, còn nếu không thì vì $S$ hoạt động trong bước di chuyển. Từ đó trở đi chỉ có các điểm nổi, không quá $t$ điểm, của $S$ thay đổi. Mỗi điểm đi từ một giá trị trong $(-1, 1)$ đến $\pm 1$, nên nó thay đổi ít hơn 2. Do đó $\lvert \chi(S) \rvert < 2t$. Vì $\chi(S)$ là một số nguyên, $\lvert \chi(S) \rvert \le 2t - 1$.
:::

@fig:dsc-beck-fiala cho thấy các bước di chuyển trên một hệ 12 điểm. Trong các bước đầu có nhiều tập hoạt động, và các đường cong di chuyển cùng nhau, vì nghiệm $z$ phải cân bằng nhiều tổng.

::: figure fig:dsc-beck-fiala {fig=d4-dsc-beck-fiala width=1}
Phép tô màu thả nổi của @thm:dsc-beck-fiala trên 12 điểm và 8 tập, với mỗi điểm nằm trong đúng $t = 5$ tập (hạt giống 1). Mỗi đường cong là một tọa độ $x_j$ theo số thứ tự bước $k$. Mỗi bước thay đổi các tọa độ một cách tuyến tính cho đến khi thêm một điểm đạt đến $+1$ hoặc $-1$. Sau 11 bước mọi điểm đều cố định, và độ lệch là 6, dưới $2t - 1 = 9$.
:::

## Phép tô màu thả nổi dưới dạng chương trình

::: algorithm alg:dsc-beck-fiala (Tô màu thả nổi)
1. đặt $x = 0$ trong $\mathbb{R}^n$, và gọi $t$ là bậc lớn nhất
2. chừng nào còn điểm nổi: gọi $F$ là tập các điểm nổi, và tìm $z \ne 0$ trên $F$ với $\sum_{j \in S \cap F} z_j = 0$ với mỗi tập $S$ có nhiều hơn $t$ điểm nổi
3. đặt $x \leftarrow x + \tau z$ với $\tau > 0$ lớn nhất giữ $x$ trong $[-1, 1]^n$, và đánh dấu các điểm với $x_j = \pm 1$ là cố định
4. trả về $x$
:::

Hàm `BeckFiala` trong `examples/D4/discrepancy` tìm $z$ bằng phép khử Gauss với phép chọn trụ từng phần. Một điểm được coi là cố định khi $\lvert x_j \rvert$ cách 1 không quá $10^{-9}$, và khi đó giá trị của nó được đặt đúng bằng $\pm 1$.

```go file=examples/D4/discrepancy/discrepancy.go region=beckfiala
var rows [][]float64
for _, set := range s.Sets {
    row := make([]float64, len(fl))
    k := 0
    for _, j := range set {
        if !fixed[j] {
            row[pos[j]] = 1
            k++
        }
    }
    if k > t {
        rows = append(rows, row)
    }
}
y := kernel(rows, len(fl))
step, hit := math.Inf(1), -1
for k, j := range fl {
    if y[k] > 1e-12 && (1-x[j])/y[k] < step {
        step, hit = (1-x[j])/y[k], j
    } else if y[k] < -1e-12 && (-1-x[j])/y[k] < step {
        step, hit = (-1-x[j])/y[k], j
    }
}
for k, j := range fl {
    x[j] += step * y[k]
}
```

Bài kiểm thử lấy 100 hệ ngẫu nhiên gồm 30 tập trên 30 điểm, mỗi cặp là một quan hệ liên thuộc với xác suất $0.1$. Với mỗi hệ, nó kiểm tra rằng kết quả là một phép tô màu có độ lệch không quá $2t - 1$.

## Các hệ thưa và các hệ dày

Định lý này tốt nhất cho các hệ thưa: với $t = 3$, cận là 5 với mọi $n$. Với một hệ dày thì nó yếu. Trong một hệ ngẫu nhiên gồm $n$ tập trên $n$ điểm với $p = 1/2$, bậc $t$ vào khoảng $n/2$, và cận $2t - 1$ vào khoảng $n$, kém hơn một phép tô màu ngẫu nhiên.

::: remark rem:dsc-beck-fiala-conjecture (Giả thuyết Beck và Fiala)
Beck và Fiala đưa ra giả thuyết rằng $\operatorname{disc}(\mathcal{S}) \le C \sqrt{t}$ với mọi hệ có bậc lớn nhất $t$, với một hằng số tuyệt đối $C$. Giả thuyết này còn mở. Banaszczyk chứng minh một cận cỡ $\sqrt{t \log n}$ cho các hệ trên $n$ điểm [@banaszczyk1998]. Cận tốt nhất đã biết chỉ theo $t$ vẫn có cỡ $t$.
:::

::: check chk:dsc-beck-fiala
1. Trong chứng minh, vì sao $a < p$ khi $t = 1$? Định lý nói gì với $t = 1$, và vì sao điều này rõ ràng mà không cần chứng minh?
2. Một tập có không quá $t$ điểm thì không bao giờ hoạt động. Chứng minh cho cận nào cho tổng của nó, và cận nào tốt hơn suy ra từ kích thước của nó?
3. Với một hệ có $t = 4$, chứng minh có thể cho những giá trị nào của $\lvert \chi(S) \rvert$ với một tập $S$ có đúng 3 điểm?
:::
