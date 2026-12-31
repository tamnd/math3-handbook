---
title: Các lần vượt lên
source: content/P3-probability-theory/11-martingale-convergence/02-mconv-upcrossings.md
source_hash: "9eefe004"
translator: agent
reviewed_by: ""
---

Một dãy số thực không hội tụ trong $[-\infty, \infty]$ khi và chỉ khi $\liminf$ của nó nhỏ hơn $\limsup$ của nó. Khi đó có các số hữu tỉ $a < b$ nằm giữa hai giá trị này, và dãy đi từ dưới $a$ lên trên $b$ vô hạn lần. Ý tưởng của Doob là đếm các lần vượt này và chỉ ra rằng một martingale chỉ thực hiện hữu hạn lần.

## Đếm các lần vượt lên

::: definition def:mconv-upcrossing (Các lần vượt lên)
Cho $a < b$ và cho $x_0, x_1, \ldots$ là các số thực. Đặt $\tau_0 = -1$ và, với $j \ge 1$,
$$ \sigma_j = \min\{k > \tau_{j-1} : x_k \le a\} , \qquad \tau_j = \min\{k > \sigma_j : x_k \ge b\} , $$
với $\min \emptyset = \infty$. Mỗi cặp $\sigma_j < \tau_j < \infty$ là một **lần vượt lên** khoảng $[a, b]$. Số lần vượt lên cho tới thời điểm $n$ là $U_n[a, b] = \max\{j : \tau_j \le n\}$, với $\max \emptyset = 0$.
:::

::: lean def:mconv-upcrossing
:::

Dãy $0, 1, 2, 1, 0, 2$ có hai lần vượt lên khoảng $[\frac12, 2]$, còn dãy $3, 0, 1, 0, 1$ không có lần nào. Với một quá trình thích nghi $(X_n)$, mỗi $\sigma_j$ và $\tau_j$ là một thời điểm dừng, vì thời điểm đầu tiên sau một thời điểm dừng mà $X$ đi vào một tập Borel là một thời điểm dừng. Hàm `Upcrossings` của `examples/P3/mconv` đếm chúng.

::: algorithm alg:mconv-upcrossings (Đếm các lần vượt lên) {lean="none: được các phép thử Go kiểm tra"}
```go file=examples/P3/mconv/mconv.go region=upcrossings
// Upcrossings counts the completed upcrossings of [a, b] by the path x. An
// upcrossing starts at a time when the path is at most a, and it ends at the
// first later time when the path is at least b.
func Upcrossings(x []float64, a, b float64) int {
    count, below := 0, false
    for _, v := range x {
        if !below && v <= a {
            below = true
        } else if below && v >= b {
            count++
            below = false
        }
    }
    return count
}

```
:::

## Chiến lược mua thấp

Hãy xem $X_n$ là giá của một cổ phiếu. Một nhà giao dịch mua một cổ phiếu khi giá nhiều nhất là $a$, và bán nó khi giá lần đầu đạt tới $b$. Sau đó cô ấy chờ giá giảm xuống $a$ một lần nữa. Lượng cổ phiếu cô nắm giữ tại thời điểm $k$ là
$$ H_k = \sum_{j \ge 1} \mathbf{1}\{\sigma_j < k \le \tau_j\} . $$
Biến cố $\{\sigma_j < k \le \tau_j\} = \{\sigma_j \le k - 1\} \setminus \{\tau_j \le k - 1\}$ nằm trong $\mathcal{F}_{k-1}$, nên $H$ khả đoán với giá trị trong $\{0, 1\}$. Mỗi lần vượt lên trọn vẹn mang lại lợi nhuận ít nhất $b - a$. Nếu cô còn giữ một cổ phiếu tại thời điểm $n$, thì giao dịch đang mở đã có lợi nhuận $X_n - X_{\sigma_j} \ge X_n - a$. Vậy
$$ (H \cdot X)_n \ge (b - a) \, U_n[a, b] - (X_n - a)^- . $$ {#eq:mconv-strategy}
@fig:mconv-upcrossings cho thấy một quỹ đạo cùng các lần vượt lên của nó và lợi nhuận của nhà giao dịch.

::: figure fig:mconv-upcrossings {fig=p3-mconv-upcrossings width=1.0 panels=2}
Chiến lược mua thấp trên một bước ngẫu nhiên công bằng gồm $200$ bước, từ hạt giống numpy $10$, với $a = -2$ và $b = 2$. (a) Quỹ đạo, với các thời gian lưu được tô đậm. Mỗi đoạn tô đậm kết thúc tại $b$ là một lần vượt lên. (b) Lợi nhuận $(H \cdot X)_n$ của nhà giao dịch (nét đậm) và cận dưới $(b - a) U_n - (X_n - a)^-$ của @eq:mconv-strategy (nét mảnh).
:::

## Bất đẳng thức lần vượt lên của Doob

Với một martingale, chiến lược có lợi nhuận trung bình bằng $0$ (@thm:mart-transform), nên @eq:mconv-strategy chặn số lần vượt lên trung bình bằng khoản lỗ trung bình của giao dịch đang mở.

::: theorem thm:mconv-upcrossing (Bất đẳng thức lần vượt lên của Doob)
Cho $(X_n)$ là một martingale dưới và $a < b$. Khi đó với mỗi $n$,
$$ (b - a) \, \mathbb{E}\big[U_n[a, b]\big] \le \mathbb{E}\big[(X_n - a)^+\big] - \mathbb{E}\big[(X_0 - a)^+\big] . $$ {#eq:mconv-upcrossing}
:::

::: proof
Đặt $Y_n = (X_n - a)^+$. Hàm $x \mapsto (x - a)^+$ lồi và không giảm, nên $(Y_n)$ là một martingale dưới (@prop:mart-convex). Quá trình $X$ nhiều nhất là $a$ khi và chỉ khi $Y = 0$, và ít nhất là $b$ khi và chỉ khi $Y \ge b - a$. Vậy $Y$ có cùng các thời điểm $\sigma_j, \tau_j$ đối với khoảng $[0, b - a]$, và cùng lượng nắm giữ $H$. Với $Y$, giao dịch đang mở đã có lợi nhuận $Y_n - Y_{\sigma_j} = Y_n \ge 0$, nên @eq:mconv-strategy cho $Y$ cho ta $(H \cdot Y)_n \ge (b - a) U_n[a, b]$.

Quá trình $1 - H$ khả đoán với giá trị trong $\{0, 1\}$, nên $((1 - H) \cdot Y)_n$ là một martingale dưới bắt đầu tại $0$ (@thm:mart-transform), và trung bình của nó $\ge 0$. Vì $(H \cdot Y)_n + ((1 - H) \cdot Y)_n = Y_n - Y_0$,
$$ (b - a) \, \mathbb{E}\big[U_n[a, b]\big] \le \mathbb{E}\big[(H \cdot Y)_n\big] \le \mathbb{E}[Y_n - Y_0] . $$
:::

::: lean thm:mconv-upcrossing
:::

Đây là **bất đẳng thức lần vượt lên**. Cận chỉ phụ thuộc vào điểm cuối $X_n$. Với bước ngẫu nhiên công bằng, $a = 0$ và $b = 2$, cận tại $n = 100$ là $\frac12 \mathbb{E}[S_{100}^+] = \frac14 \mathbb{E}\lvert S_{100} \rvert = 1.9897$, từ giá trị $7.9589$ của Chương 10. Hàm Go `WalkUpcrossings` chạy $200\,000$ bước ngẫu nhiên với hạt giống $4$ và tìm được trung bình $1.9875$. Ở đây cận là một đẳng thức. Bước ngẫu nhiên di chuyển theo các bước bằng $1$, nên nó không bao giờ nhảy qua $a$ hay $b$, và tại một thời điểm chẵn, một giao dịch đang mở kết thúc tại một điểm $\le 0$. Với $[-2, 2]$, trung bình là $0.7445$ so với cận $\frac14 \big(\mathbb{E}[(S_{100} + 2)^+] - 2\big) = 0.7648$. @fig:mconv-strategy cho thấy cả hai vế của chứng minh trên $10\,000$ bước ngẫu nhiên: lợi nhuận của chiến lược có trung bình $0$, và trung bình số lần vượt lên luôn nằm dưới cận tại mỗi $n$.

::: figure fig:mconv-strategy {fig=p3-mconv-strategy width=1.0 panels=2}
Chiến lược của @fig:mconv-upcrossings trên $10\,000$ bước ngẫu nhiên công bằng gồm $200$ bước, từ hạt giống numpy $11$, với $a = -2$ và $b = 2$. (a) Lợi nhuận cuối $(H \cdot X)_{200}$, với trung bình $0.02$ vẽ nét đứt. Mỗi lần vượt lên cộng thêm $4$, còn một giao dịch đang mở có thể lỗ nhiều hơn thế rất nhiều. (b) Trung bình của $U_n[-2, 2]$ sau mỗi $10$ bước (các chấm) và cận $\frac14 \big(\mathbb{E}[(S_n + 2)^+] - 2\big)$ (đường cong). Tại $n = 200$, chúng là $1.1509$ và $1.1728$.
:::

::: check chk:mconv-upcrossings
1. Đếm các lần vượt lên khoảng $[0, 1]$ của dãy $0, 2, -1, 1, 1, 0, 3, 1$.
2. Cho $(X_n)$ là một martingale với $\lvert X_n \rvert \le 1$. Chặn $\mathbb{E}\big[U_n[-\frac12, \frac12]\big]$ với mỗi $n$.
3. Vì sao chứng minh dùng $Y_n = (X_n - a)^+$ thay cho $X_n$?
:::
