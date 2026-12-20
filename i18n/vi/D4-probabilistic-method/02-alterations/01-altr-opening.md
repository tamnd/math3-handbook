---
title: Số Ramsey bằng phép xóa
source: content/D4-probabilistic-method/02-alterations/01-altr-opening.md
source_hash: "35237eae"
translator: agent
reviewed_by: ""
---

Tô mỗi cạnh của $K_n$ màu đỏ hoặc màu xanh, mỗi màu với xác suất $1/2$, độc lập với các cạnh khác. Erdős dùng cách tô ngẫu nhiên này để chứng minh $R(k, k) > 2^{k/2}$ với $k \ge 3$ (@thm:erdos-lower-bound). Lập luận của ông đòi hỏi số bản sao [[monochromatic|đơn sắc]] trung bình của $K_k$ nhỏ hơn 1. Bây giờ ta cho phép trung bình lớn hơn và sửa cách tô về sau.

::: theorem thm:altr-ramsey-deletion (Số Ramsey bằng phép xóa)
Với mọi số nguyên $n \ge 1$ và $k \ge 2$,
$$ R(k, k) > n - \binom{n}{k} 2^{1 - \binom{k}{2}} . $$ {#eq:altr-ramsey-deletion}
:::

::: proof
Lấy cách tô ngẫu nhiên của $K_n$. Với một tập $S$ gồm $k$ đỉnh, gọi $X_S$ là [[indicator-variable|biến chỉ thị]] của biến cố mọi cạnh nằm trong $S$ có cùng màu. Tập $S$ chứa $\binom{k}{2}$ cạnh. Chúng đều đỏ với xác suất $2^{-\binom{k}{2}}$, và đều xanh với cùng xác suất đó, nên $\mathbb{E}[X_S] = 2^{1 - \binom{k}{2}}$. Gọi $X$ là tổng các $X_S$ trên mọi tập $k$ phần tử. Theo tính tuyến tính của kỳ vọng (@thm:linearity-expectation-finite),
$$ \mathbb{E}[X] = \binom{n}{k} 2^{1 - \binom{k}{2}} . $$
Một biến ngẫu nhiên nhận một giá trị không vượt quá trung bình của nó với xác suất dương, nên ta có thể cố định một cách tô với $X \le \mathbb{E}[X]$.

Bây giờ bỏ một đỉnh khỏi mỗi tập $k$ phần tử đơn sắc của cách tô này. Có nhiều nhất $X$ đỉnh bị bỏ, nên còn lại ít nhất $n - X$ đỉnh. Mỗi tập $k$ phần tử đơn sắc đã mất một đỉnh, nên cách tô của đồ thị đầy đủ trên các đỉnh còn lại không có $K_k$ đơn sắc nào. Theo định nghĩa của $R(k, k)$, điều này cho $R(k, k) > n - X \ge n - \mathbb{E}[X]$.
:::

Chứng minh có hai bước. Thứ nhất, trung bình một đối tượng ngẫu nhiên có vài phần xấu. Thứ hai, một thay đổi sau lựa chọn ngẫu nhiên loại bỏ các phần xấu, và trung bình chặn chi phí của thay đổi đó. Đây là **phương pháp xóa**, còn gọi là [phương pháp sửa đổi]{.idx}. Trong phương pháp mômen bậc nhất của Chương 1, bước thứ hai là rỗng: trung bình của các phần xấu nhỏ hơn 1, nên có một đối tượng không có phần xấu nào.

## Cận này lớn đến đâu?

Vế phải của @eq:altr-ramsey-deletion là một hàm của $n$. Với $n$ nhỏ, trung bình bị trừ đi rất nhỏ và cận gần bằng $n$. Với $n$ lớn, trung bình tăng như $n^k$ và cận trở thành âm. @fig:altr-ramsey-bound cho thấy hàm này với $k = 10$.

::: figure fig:altr-ramsey-bound {fig=d4-altr-ramsey-bound width=1}
Cận $n - \binom{n}{10} 2^{-44}$ của @thm:altr-ramsey-deletion với $k = 10$. Giá trị lớn nhất của nó là $115.1$, tại $n = 127$. Đường nét đứt đánh dấu $n = 100$, giá trị $n$ lớn nhất mà tại đó số $K_{10}$ đơn sắc trung bình nhỏ hơn 1.
:::

::: example ex:altr-ramsey-k10 (Trường hợp $k = 10$)
Với $k = 10$, số $K_{10}$ đơn sắc trung bình là $\binom{n}{10} 2^{-44}$. Nó bằng $0.98$ với $n = 100$ và lớn hơn 1 với $n = 101$, nên phương pháp mômen bậc nhất cho $R(10, 10) > 100$. Cận của @thm:altr-ramsey-deletion lớn nhất tại $n = 127$. Tại đó trung bình là $11.9$, và cận là $127 - 11.9 = 115.1$. Vậy $R(10, 10) \ge 116$. Trung bình một cách tô ngẫu nhiên của $K_{127}$ có khoảng 12 tập xấu. Phép xóa bỏ đi khoảng 12 đỉnh, và 27 đỉnh thêm vào thừa sức bù cho chúng. Cận $2^{k/2}$ của Erdős chỉ cho $R(10, 10) > 32$.
:::

Với $k$ lớn, $n$ tốt nhất cho một cận lớn hơn cận của phương pháp mômen bậc nhất một thừa số $\sqrt{2}$.

::: corollary cor:altr-ramsey-asymptotic (Bậc của cận)
Khi $k \to \infty$,
$$ R(k, k) > (1 + o(1)) \frac{k \, 2^{k/2}}{e} . $$
:::

::: proof
Cho $k \ge 3$, và cho $n_0 > 0$ là số thực thỏa
$$ n_0^{k - 1} = (k - 1)! \, 2^{\binom{k}{2} - 1} . $$ {#eq:altr-n0}
Vì $\binom{n}{k} \le n^k / k!$, trung bình trong @eq:altr-ramsey-deletion không vượt quá $n^k 2^{1 - \binom{k}{2}} / k!$. Đại lượng này tăng theo $n$, và tại $n = n_0$ nó bằng $n_0 / k$ theo @eq:altr-n0. Lấy $n = \lfloor n_0 \rfloor$. Khi đó trung bình không vượt quá $n_0 / k$, và @thm:altr-ramsey-deletion cho
$$ R(k, k) > n - \frac{n_0}{k} \ge n_0 \left( 1 - \frac{1}{k} \right) - 1 . $$
Chuỗi $e^m = \sum_j m^j / j!$ có số hạng $m^m / m!$, nên $m! \ge (m / e)^m$. Với $m = k - 1$ và $\binom{k}{2} - 1 = (k - 1) k / 2 - 1$, @eq:altr-n0 cho
$$ n_0 \ge \frac{k - 1}{e} \, 2^{k/2} \, 2^{-1/(k - 1)} . $$
Cả $(k - 1)(1 - 1/k)/k$ và $2^{-1/(k - 1)}$ đều dần tới 1, còn $1 / (k \, 2^{k/2})$ dần tới 0. Vậy $R(k, k) > (1 + o(1)) k \, 2^{k/2} / e$.
:::

Phương pháp mômen bậc nhất cần một trung bình nhỏ hơn 1. Chương 1 chỉ ra rằng điều này cho $R(k, k) > (1 + o(1)) k \, 2^{k/2} / (e \sqrt{2})$. Phép xóa thu được thừa số $\sqrt{2}$, và bổ đề địa phương của Chương 5 thu được một thừa số $\sqrt{2}$ thứ hai. Hiện nay chưa có phương pháp nào cải thiện được cơ số $\sqrt{2}$ của số hạng hàm mũ.

## Phép sửa chữa dưới dạng chương trình

Chứng minh chuyển được thành một chương trình. Chương trình tô màu ngẫu nhiên, liệt kê các tập $k$ phần tử đơn sắc, và bỏ một đỉnh khỏi mỗi tập vẫn còn đủ mọi đỉnh của nó.

::: algorithm alg:altr-ramsey-repair (Sửa chữa một cách tô ngẫu nhiên)
1. tô mỗi cạnh của $K_n$ màu đỏ hoặc màu xanh, mỗi màu với xác suất $1/2$, một cách độc lập
2. với mỗi tập $k$ phần tử $S$ theo thứ tự từ điển: nếu $S$ đơn sắc và chưa đỉnh nào của $S$ bị bỏ, bỏ đỉnh lớn nhất của $S$
3. trả về các đỉnh không bị bỏ
:::

Chương trình `RamseyRepair` trong `examples/D4/deletion` làm theo các bước này. Nó kiểm tra cả $\binom{n}{k}$ tập, nên nó hợp với $k$ nhỏ.

```go file=examples/D4/deletion/deletion.go region=ramsey-repair
color = RandomColoring(n, rng)
deleted := make([]bool, n)
subsets(n, k, func(s []int) {
    if !Monochromatic(color, s) {
        return
    }
    bad++
    for _, v := range s {
        if deleted[v] {
            return // this k-set has lost a vertex already
        }
    }
    deleted[s[k-1]] = true
})
for v := 0; v < n; v++ {
    if !deleted[v] {
        kept = append(kept, v)
    }
}
return color, kept, bad
```

Phép thử của chương trình kiểm tra mười hạt giống với $n = 10$ và $k = 4$, khi đó cận $10 - 210/32 \approx 3.4$ của @thm:altr-ramsey-deletion là dương. Lần nào các đỉnh được giữ lại cũng không tạo thành $K_4$ đơn sắc nào, và có ít nhất $n - X$ đỉnh được giữ lại. Chương trình bỏ nhiều nhất một đỉnh cho mỗi tập xấu, và không bỏ đỉnh nào khi một lần bỏ trước đó đã chạm vào tập.

::: check chk:altr-opening
1. Vì sao chứng minh cố định một cách tô với $X \le \mathbb{E}[X]$, mà không phải một cách tô với $X = 0$?
2. Hai tập $k$ phần tử đơn sắc có chung một đỉnh. Bước sửa phải bỏ bao nhiêu đỉnh cho chúng?
3. Với $k = 4$, tìm $n$ làm cho $n - \binom{n}{4} / 32$ lớn nhất, và cận cho $R(4, 4)$ mà nó cho.
:::
