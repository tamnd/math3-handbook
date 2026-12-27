---
title: "Bất đẳng thức Han"
source: content/P5-information-theory/03-entropy-inequalities/03-shea-han.md
source_hash: "70828ef1"
translator: agent
reviewed_by: ""
---

Trong mục mở đầu, ba cặp biến có tổng entropy ít nhất bằng hai lần entropy của bộ ba. Với $n$ biến, mỗi lần ta bỏ đi một biến. Khi đó mỗi biến có mặt trong $n - 1$ danh sách trên tổng số $n$ danh sách ngắn hơn.

Ta viết $X_{\setminus i}$ thay cho $X_{[n] \setminus \{i\}}$, tức là danh sách mọi biến trừ $X_i$.

::: theorem thm:shea-han (Bất đẳng thức Han) {lean="none: chưa có trong Mathlib"}
Cho $n \ge 1$, và cho $X_1, \ldots, X_n$ nhận giá trị trong các bảng chữ cái hữu hạn. Khi đó
$$ (n - 1) \, H(X_1, \ldots, X_n) \le \sum_{i=1}^n H(X_{\setminus i}) . $$ {#eq:shea-han}
:::

Đây là **bất đẳng thức Han**. Với $n = 1$, cả hai vế bằng 0. Với $n = 2$, đây là tính cộng tính dưới.

::: proof
Cố định $i$, và dùng phần 2 của @thm:shea-submodular cho $S = [i]$ và $T = [n] \setminus \{i\}$. Hợp là $[n]$ và giao là $[i - 1]$, nên
$$ H(X_{[n]}) + H(X_{[i-1]}) \le H(X_{[i]}) + H(X_{\setminus i}) . $$
Cộng $n$ bất đẳng thức này. Tổng của $H(X_{[i]}) - H(X_{[i-1]})$ theo $i = 1, \ldots, n$ là $H(X_{[n]}) - H(X_\emptyset) = H(X_{[n]})$. Vậy $n H(X_{[n]}) \le H(X_{[n]}) + \sum_i H(X_{\setminus i})$.
:::

::: example ex:shea-han-numbers (Ba bit)
Trong @ex:shea-table, mỗi cặp trong ba cặp có entropy 1.5, và $2 \cdot 2 \le 4.5$. Với các bit $X_1$, $X_2$ và $X_1 + X_2$ modulo 2, mỗi cặp có entropy 2 và bộ ba cũng vậy. Khi đó $2 \cdot 2 \le 6$. Nếu ba bit là độc lập và cân đối, thì cả hai vế bằng 6.
:::

## Trung bình trên mọi tập có cùng một cỡ

Bất đẳng thức Han so sánh các tập có cỡ $n$ với các tập có cỡ $n - 1$. Bước đó cũng dùng được giữa hai cỡ liên tiếp bất kỳ. Với $k = 1, \ldots, n$, đặt
$$ h_k = \frac1k \cdot \frac1{\binom nk} \sum_{|S| = k} H(X_S) , \qquad g_k = \frac1k \cdot \frac1{\binom nk} \sum_{|S| = k} H(X_S \mid X_{[n] \setminus S}) . $$ {#eq:shea-averages}
Các tổng lấy theo mọi tập $S \subseteq [n]$ có $k$ phần tử. Vậy $h_k$ là entropy trung bình *tính trên mỗi biến* của một tập ngẫu nhiên gồm $k$ biến. Số $g_k$ là trung bình tương tự khi đã biết mọi biến khác. Với $k = n$ thì không còn biến nào khác để biết, và $h_n = g_n = \frac1n H(X_1, \ldots, X_n)$.

::: theorem thm:shea-han-averages (Trung bình trên các tập) {lean="none: chưa có trong Mathlib"}
Cho $X_1, \ldots, X_n$ nhận giá trị trong các bảng chữ cái hữu hạn. Khi đó
$$ g_1 \le g_2 \le \cdots \le g_n = \frac{H(X_1, \ldots, X_n)}n = h_n \le h_{n-1} \le \cdots \le h_1 . $$
:::

::: proof
Cho $1 \le k < n$. Ta so sánh các tập có cỡ $k$ với các tập có cỡ $k + 1$.

*Các số $h_k$.* Cho $W$ là một tập có $k + 1$ phần tử. Bất đẳng thức Han cho các biến $X_i$ với $i \in W$ nói rằng $k H(X_W) \le \sum_{i \in W} H(X_{W \setminus \{i\}})$. Cộng bất đẳng thức này theo mọi $W$ như vậy. Một tập $S$ có cỡ $k$ xuất hiện dưới dạng $W \setminus \{i\}$ đúng $n - k$ lần, mỗi $i$ nằm ngoài $S$ cho một lần. Vậy
$$ k \sum_{|W| = k+1} H(X_W) \le (n - k) \sum_{|S| = k} H(X_S) . $$
Theo @eq:shea-averages, vế trái là $k (k + 1) \binom n{k+1} h_{k+1}$, và vế phải là $(n - k) \, k \binom nk h_k$. Các thừa số $(k + 1) \binom n{k+1}$ và $(n - k) \binom nk$ bằng nhau: cả hai đều đếm các cặp gồm một tập $W$ và một phần tử $i \in W$. Do đó $h_{k+1} \le h_k$.

*Các số $g_k$.* Cho $W$ là một tập có $k + 1$ phần tử, và đặt $Z = X_{[n] \setminus W}$. Với $i \in W$, quy tắc dây chuyền cho $H(X_{W \setminus \{i\}} \mid X_i, Z) = H(X_W \mid Z) - H(X_i \mid Z)$. Cộng đẳng thức này theo $i \in W$. Tính cộng tính dưới có điều kiện đã được phát biểu cho hai biến sau @cor:entr-subadditivity, và phép quy nạp cho tính chất đó với nhiều biến hơn. Tính chất này nói rằng $\sum_{i \in W} H(X_i \mid Z) \ge H(X_W \mid Z)$. Vậy
$$ \sum_{i \in W} H(X_{W \setminus \{i\}} \mid X_i, Z) \le (k + 1) H(X_W \mid Z) - H(X_W \mid Z) = k H(X_W \mid Z) . $$
Điều kiện $(X_i, Z)$ là danh sách mọi biến nằm ngoài $W \setminus \{i\}$. Cộng theo mọi $W$ và đếm như trước. Ta được $(n - k) \, k \binom nk g_k \le k (k + 1) \binom n{k+1} g_{k+1}$, và do đó $g_k \le g_{k+1}$.
:::

::: example ex:shea-averages (Hai bảng)
Với @ex:shea-table, ta có $h_1 = \frac13(0.811 + 1 + 0.811) = 0.874$, $h_2 = \frac12 \cdot 1.5 = 0.75$ và $h_3 = \frac23 = 0.667$. Từ phía trên, các số giảm dần đến $H(X_1, X_2, X_3)/3$. Từ phía dưới, ta có $g_1 = 2 - 1.5 = 0.5$, rồi $g_2 = \frac12 \cdot \frac13 (1.189 + 1 + 1.189) = 0.563$, và $g_3 = 0.667$.

@fig:shea-averages cho thấy $h_k$ và $g_k$ với hai phân phối của bốn bit. Trong phân phối thứ hai, ba bit là cân đối và độc lập, còn bit thứ tư là tổng của chúng modulo 2. Ba bit bất kỳ trong bốn bit đều trông như các bit cân đối độc lập, và trong các số $h_k$ chỉ có $h_4 = 0.75$ cho thấy rằng bốn bit không độc lập.
:::

::: figure fig:shea-averages {fig=p5-shea-averages width=1.0 panels=2}
Các trung bình $h_k$ (chấm tô đặc) và $g_k$ (chấm rỗng) cho bốn bit. Bên trái: một từ có phân phối đều trên $0000$, $0001$, $0011$, $0111$, $1111$. Bên phải: ba bit cân đối độc lập và tổng của chúng modulo 2. Trong cả hai hình, hai đường gặp nhau tại $k = 4$, ở giá trị $H(X_1, \ldots, X_4)/4$.
:::

Các trung bình này nói gì về một tệp dữ liệu? Cắt một văn bản thành các khối, và gọi $X_i$ là chữ cái ở vị trí $i$ của một khối ngẫu nhiên. Nếu bạn chỉ được giữ lại $k$ trong $n$ vị trí, được chọn ngẫu nhiên, thì tính trung bình bạn giữ lại ít nhất phần $\frac kn$ của entropy, vì $k h_k \ge \frac kn H(X_1, \ldots, X_n)$. Nếu bạn mất $k$ vị trí ngẫu nhiên, thì entropy của phần bị mất, khi biết phần bạn vẫn còn, tính trung bình là $k g_k \le \frac kn H(X_1, \ldots, X_n)$.

Hàm `Averages` trong `examples/P5/shearer` tính $h_k$ từ danh sách `h` của các entropy $H(X_S)$. Hàm `SubsetEntropies` cho `h` từ bảng của một phân phối, trong đó các bit của số `s` đánh dấu các phần tử của $S$.

```go file=examples/P5/shearer/shearer.go region=averages
// Averages returns h_1, ..., h_n: the mean of H(X_S) over the sets S with k
// elements, divided by k. The number h[s] is the entropy of the set s.
func Averages(h []float64) []float64 {
    n := bits.Len(uint(len(h))) - 1
    sum := make([]float64, n+1)
    sets := make([]float64, n+1)
    for s, value := range h {
        k := bits.OnesCount(uint(s))
        sum[k] += value
        sets[k]++
    }
    for k := 1; k <= n; k++ {
        sum[k] /= sets[k] * float64(k)
    }
    return sum[1:]
}
```

::: check chk:shea-han
1. Bốn biến có $H(X_{\setminus i}) = 3$ với mỗi $i$. Giá trị $H(X_1, \ldots, X_4)$ có thể lớn đến bao nhiêu?
2. Cho $X_1 = X_2$ là một bit cân đối, và cho $X_3$ là một bit cân đối khác, độc lập với $X_1$. Tìm $h_1, h_2, h_3$ và $g_1, g_2, g_3$.
3. Giả sử $h_1 = h_n$. Điều này nói gì về các biến?
:::
