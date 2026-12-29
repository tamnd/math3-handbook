---
title: "Tìm các hệ số lớn bằng các câu hỏi"
source: content/D9-boolean-functions/05-testing-and-learning/08-tlrn-goldreich-levin.md
source_hash: "b127cf88"
translator: agent
reviewed_by: ""
---

Theo @prop:tlrn-large-coefficients, một hàm Boole có nhiều nhất là $1/\theta^2$ hệ số có giá trị tuyệt đối ít nhất là $\theta$. Thuật toán bậc thấp chỉ tìm được các hệ số này nếu ta biết trước một họ nhỏ chứa chúng. Trong mục này, ta được hỏi $f(x)$ tại các điểm do ta chọn. Với các câu hỏi như vậy, ta có thể tìm mọi hệ số lớn, dù chúng nằm ở đâu, bằng một số câu hỏi là đa thức theo $n$ và $1/\theta$. Phương pháp này là của Goldreich và Levin [@goldreichlevin1989]; ta theo cách trình bày trong [@odonnell2014, Section 3.5], với các hằng số của riêng ta.

## Trọng lượng của các tiền tố

Cố định $k$ với $0 \le k \le n$. Viết một điểm dưới dạng $(y, z)$, trong đó $y \in \{-1, 1\}^k$ chứa các tọa độ $1, \dots, k$ và $z$ chứa các tọa độ $k + 1, \dots, n$. Với một tập $S \subseteq [k]$, đặt

$$ W_{S \mid k}[f] = \sum_{T \subseteq \{k+1, \dots, n\}} \hat{f}(S \cup T)^2 . $$

Đây là trọng lượng của tất cả các tập có phần nằm trong $[k]$ là $S$. Ta gọi $S$ là một *tiền tố* ở mức $k$.

::: lemma lem:tlrn-prefix (Trọng lượng của các tiền tố) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \{-1, 1\}$, $0 \le k \le n$ và $S \subseteq [k]$.

1. $W_{S \mid k}[f] = \mathbb{E}\big[ f(y, z) \chi_S(y) f(y', z) \chi_S(y') \big]$, trong đó $y, y'$ có phân phối đều trên $\{-1, 1\}^k$, $z$ có phân phối đều trên $\{-1, 1\}^{n-k}$, và ba biến này độc lập.
2. $W_{\emptyset \mid 0}[f] = 1$, và $W_{S \mid n}[f] = \hat{f}(S)^2$.
3. Với $k < n$, $W_{S \mid k}[f] = W_{S \mid k+1}[f] + W_{S \cup \{k+1\} \mid k+1}[f]$.
4. $\sum_{S \subseteq [k]} W_{S \mid k}[f] = 1$.
:::

::: proof
Phần 1. Cố định $z$, và đặt $g_z(y) = f(y, z)$, một hàm trên $k$ bit. Hệ số của nó tại $S$ là $\hat{g}_z(S) = \mathbb{E}_y[f(y, z) \chi_S(y)]$. Vì $y$ và $y'$ độc lập, trung bình theo $y$ và $y'$ của tích trong phần 1 là $\hat{g}_z(S)^2$. Theo @prop:wcub-restriction với $J = [k]$, trung bình của $\hat{g}_z(S)^2$ theo $z$ là $\sum_{T} \hat{f}(S \cup T)^2$, lấy trên $T \subseteq \{k+1, \dots, n\}$.

Phần 2. Với $k = 0$, tổng chạy trên mọi tập, và đẳng thức Parseval cho $1$. Với $k = n$, tập $T$ duy nhất là $\emptyset$.

Phần 3. Chia các tập $T \subseteq \{k+1, \dots, n\}$ theo việc chúng có chứa $k + 1$ hay không. Các tập không chứa $k + 1$ cho $W_{S \mid k+1}$, và các tập chứa nó cho $W_{S \cup \{k+1\} \mid k+1}$.

Phần 4. Mỗi tập $U \subseteq [n]$ là $S \cup T$ với đúng một $S \subseteq [k]$, đó là $S = U \cap [k]$. Vậy tổng là $\sum_U \hat{f}(U)^2 = 1$.
:::

Theo phần 1, một mẫu của $W_{S \mid k}[f]$ tốn hai câu hỏi, tại $(y, z)$ và tại $(y', z)$, và tích của hai giá trị với $\chi_S(y) \chi_S(y')$ bằng $1$ hoặc $-1$. Nếu $\lvert \hat{f}(U) \rvert \ge \theta$, thì mỗi tiền tố $U \cap [k]$ có $W_{U \cap [k] \mid k}[f] \ge \hat{f}(U)^2 \ge \theta^2$. Theo phần 4, ở một mức có ít hơn $4/\theta^2$ tiền tố có trọng lượng lớn hơn $\frac{\theta^2}{4}$.

## Phép tìm kiếm

**Thuật toán Goldreich-Levin**, mà ta gọi là phép tìm kiếm, đi xuống một cây nhị phân. Một đỉnh ở mức $k$ là một tiền tố $S \subseteq [k]$, và hai đỉnh con của nó là $S$ và $S \cup \{k + 1\}$ ở mức $k + 1$. Phép tìm kiếm giữ lại các tiền tố có trọng lượng ước lượng lớn.

::: theorem thm:tlrn-goldreich-levin (Goldreich và Levin) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Cho $n \ge 1$, $0 < \theta \le 1$, $0 < \eta < 1$ và

$$ m = \Big\lceil \frac{32}{\theta^4} \ln \frac{16 n}{\theta^2 \eta} \Big\rceil . $$

Chạy phép tìm kiếm sau với các câu hỏi tới $f \colon \{-1, 1\}^n \to \{-1, 1\}$. Giữ $\emptyset$ ở mức $0$. Với $k = 1, \dots, n$, lấy mỗi đỉnh con $S'$ ở mức $k$ của một tiền tố được giữ ở mức $k - 1$. Ước lượng $W_{S' \mid k}[f]$ bằng trung bình của $m$ mẫu độc lập như trong @lem:tlrn-prefix, và giữ $S'$ nếu ước lượng ít nhất là $\frac{\theta^2}{2}$. Nếu có nhiều hơn $4/\theta^2$ tiền tố được giữ ở một mức, hãy dừng và báo thất bại. Ở cuối, đưa ra danh sách $L$ gồm các tập được giữ ở mức $n$. Khi đó, với xác suất ít nhất là $1 - \eta$:

1. không có thất bại, và mọi $U$ có $\lvert \hat{f}(U) \rvert \ge \theta$ đều nằm trong $L$;
2. mọi $U \in L$ đều có $\lvert \hat{f}(U) \rvert > \frac{\theta}{2}$, và $\lvert L \rvert < 4/\theta^2$.

Phép tìm kiếm làm nhiều nhất là $8n/\theta^2$ ước lượng và đặt nhiều nhất là $(16 n / \theta^2) \, m$ câu hỏi. Nó chạy trong $O(n)$ bước cho mỗi câu hỏi.
:::

::: proof
Kế hoạch: trên biến cố mà mỗi ước lượng cách trọng lượng của nó không quá $\frac{\theta^2}{4}$, các khẳng định suy ra từ @lem:tlrn-prefix. Giới hạn trên số tiền tố được giữ chặn số ước lượng. Cận hợp trên các ước lượng này chặn xác suất của biến cố xấu.

*Các phép đếm.* Mỗi mức có nhiều nhất là $4/\theta^2$ tiền tố được giữ trước khi phép tìm kiếm dừng, nên mỗi mức làm nhiều nhất là $8/\theta^2$ ước lượng, và $n$ mức làm nhiều nhất là $8n/\theta^2$ ước lượng. Mỗi ước lượng dùng $2m$ câu hỏi.

*Một ước lượng.* Một ước lượng là trung bình của $m$ giá trị độc lập $\pm 1$ có trung bình $W_{S' \mid k}[f]$. Với điều kiện biết mọi lựa chọn ngẫu nhiên trước đó, các mẫu của ước lượng thứ $j$ là các mẫu mới. Vậy theo @thm:hoeffding với $\gamma = \frac{\theta^2}{4}$, ước lượng thứ $j$ là xấu, tức là lệch ít nhất $\frac{\theta^2}{4}$, với xác suất nhiều nhất là

$$ 2 \exp\Big( -\frac{m \theta^4}{32} \Big) \le 2 \cdot \frac{\theta^2 \eta}{16 n} = \frac{\theta^2 \eta}{8 n} , $$

theo cách chọn $m$. Cho $B_j$ là biến cố mà ước lượng thứ $j$ được thực hiện và là xấu. Khi đó $\Pr[B_j] \le \theta^2 \eta / (8n)$. Có nhiều nhất là $8n/\theta^2$ ước lượng, nên theo cận hợp, biến cố $G$, trong đó không có ước lượng nào xấu, có xác suất ít nhất là $1 - \eta$.

*Trên $G$.* Một tiền tố được giữ có ước lượng ít nhất là $\frac{\theta^2}{2}$, nên trọng lượng thật của nó lớn hơn $\frac{\theta^2}{4}$. Theo @lem:tlrn-prefix, phần 4, ở một mức có ít hơn $4/\theta^2$ tiền tố có trọng lượng như vậy, nên phép tìm kiếm không bao giờ thất bại. Bây giờ cho $\lvert \hat{f}(U) \rvert \ge \theta$. Ta chỉ ra bằng quy nạp theo $k$ rằng $U \cap [k]$ được giữ. Với $k = 0$, tập này là $\emptyset$. Nếu $U \cap [k-1]$ được giữ, thì đỉnh con $U \cap [k]$ của nó được ước lượng, trọng lượng của nó ít nhất là $\theta^2$, và ước lượng của nó lớn hơn $\frac{3\theta^2}{4} \ge \frac{\theta^2}{2}$. Vậy nó được giữ. Ở mức $n$, một tập $U$ được giữ có $\hat{f}(U)^2 = W_{U \mid n}[f] > \frac{\theta^2}{4}$, theo phần 2 của bổ đề.

*Thời gian.* Một mẫu rút $2k + (n - k) \le 2n$ bit ngẫu nhiên cân đối, đặt hai câu hỏi và tính hai đặc trưng, trong $O(n)$ bước.
:::

Phép tìm kiếm không biết $f$. Nó chỉ dùng các giá trị mà nó hỏi, và cận cho số câu hỏi đúng với mọi $f$. Danh sách cho các tập nhưng không cho dấu của các hệ số của chúng. Với $U \in L$, thêm một ước lượng của $\hat{f}(U)$ từ các ví dụ ngẫu nhiên sẽ cho dấu (@lem:tlrn-one-coefficient).

```go file=examples/D9/learn/learn.go region=search
for k := 1; k <= n; k++ {
    low := 1<<k - 1
    var next []int
    est := map[int]float64{}
    for _, s := range live {
        for _, child := range []int{s, s | 1<<(k-1)} {
            var t int64
            for j := 0; j < m; j++ {
                z := rng.IntN(1<<n) &^ low
                y, y2 := rng.IntN(1<<k), rng.IntN(1<<k)
                t += query(y|z) * walsh.Chi(child, y) * query(y2|z) * walsh.Chi(child, y2)
            }
            res.Queries += 2 * m
            res.Estimates++
            e := float64(t) / float64(m)
            est[child] = e
            if e >= theta*theta/2 {
                next = append(next, child)
            }
        }
    }
    res.Levels = append(res.Levels, next)
    res.Weights = append(res.Weights, est)
    if len(next) > limit {
        res.Failed = true
        return res
    }
    live = next
}
```

## Một ví dụ trên ba bit

::: example ex:tlrn-search (Một phép tìm kiếm trên ba bit)
Cho $f$ là $\mathrm{Maj}_3$ với giá trị tại $(1, 1, -1)$ đổi thành $-1$. Các hệ số của nó là

| Tập | $\emptyset$ | $\{1\}$ | $\{2\}$ | $\{1, 2\}$ | $\{3\}$ | $\{1, 3\}$ | $\{2, 3\}$ | $\{1, 2, 3\}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\hat{f}$ | $-\frac{1}{4}$ | $\frac{1}{4}$ | $\frac{1}{4}$ | $-\frac{1}{4}$ | $\frac{3}{4}$ | $\frac{1}{4}$ | $\frac{1}{4}$ | $-\frac{1}{4}$ |

Ở mức $1$, các trọng lượng là $W_{\emptyset \mid 1} = \frac{3}{4}$ và $W_{\{1\} \mid 1} = \frac{1}{4}$. Ở mức $2$, $W_{\emptyset \mid 2} = \frac{5}{8}$, và ba tiền tố còn lại mỗi tiền tố có $\frac{1}{8}$. Ở mức $3$, trọng lượng của $\{3\}$ là $\frac{9}{16}$, và các tập còn lại mỗi tập có $\frac{1}{16}$. Lấy $\theta = 0.6$ và $\eta = 0.1$. Khi đó $\frac{\theta^2}{2} = 0.18$, $m = 1777$, và cận cho số câu hỏi là $236{,}933$. Một lần chạy với hạt giống $(3, 6)$ giữ $\emptyset$ và $\{1\}$ ở mức $1$, chỉ giữ $\emptyset$ ở mức $2$, và chỉ giữ $\{3\}$ ở mức $3$. Nó trả về $L = [\{3\}]$ sau $8$ ước lượng và $28{,}432$ câu hỏi.
:::

@fig:tlrn-search vẽ cây của phép tìm kiếm này. Ví dụ có $n = 3$, nên bảng có $8$ giá trị, và phép tìm kiếm hỏi nhiều hơn thế rất nhiều. Phép tìm kiếm có ích khi $n$ lớn. Với $\mathrm{Maj}_3(x_1, x_5, x_9)$ trên $12$ bit, với $\theta = 0.5$ và $\eta = 0.1$, lần chạy với hạt giống $(12, 12)$ trả về bốn tập $\{1\}$, $\{5\}$, $\{9\}$ và $\{1, 5, 9\}$, mỗi tập có $\lvert \hat{f} \rvert = \frac{1}{2}$. Nó làm $74$ ước lượng, so với cận $384$, với $m = 4581$ và $677{,}988$ câu hỏi. Bảng chỉ có $4096$ giá trị, nhưng cận tăng như $n \log n$, còn bảng tăng như $2^n$.

::: figure fig:tlrn-search {fig=d9-tlrn-search width=0.8}
Cây các tiền tố của @ex:tlrn-search. Mỗi đỉnh là một tiền tố cùng với trọng lượng chính xác $W_{S \mid k}$ của nó. Phép tìm kiếm ước lượng trọng lượng của các đỉnh màu đen và giữ các đỉnh trong các khung tô bóng, là các đỉnh có ước lượng đạt $\frac{\theta^2}{2} = 0.18$. Phép tìm kiếm bắt đầu tại gốc, có trọng lượng $1$. Các đỉnh màu xám không bao giờ được ước lượng. Phép tìm kiếm kết thúc với một tập duy nhất $\{3\}$.
:::

::: check chk:tlrn-goldreich-levin

1. Tính $W_{\{1\} \mid 1}$ cho hàm độc tài $x_1$ trên $n$ bit.
2. Vì sao trên biến cố $G$, phép tìm kiếm không bao giờ giữ nhiều hơn $4/\theta^2$ tiền tố?
3. Hãy nêu số $m$ của định lý với $n = 10$, $\theta = 1$ và $\eta = 0.1$.
:::
