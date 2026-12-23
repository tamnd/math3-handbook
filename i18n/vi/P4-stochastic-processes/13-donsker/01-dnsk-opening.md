---
title: "Bước ngẫu nhiên nhìn từ rất xa"
source: content/P4-stochastic-processes/13-donsker/01-dnsk-opening.md
source_hash: "5591727f"
translator: agent
reviewed_by: ""
---

Hai trò chơi là công bằng theo nghĩa tiền lãi trung bình của một ván bằng $0$. Trong trò chơi thứ nhất, một ván trả $+1$ hoặc $-1$, mỗi giá trị với xác suất $\frac12$. Trong trò chơi thứ hai, một ván trả $E - 1$, trong đó $E$ có phân phối mũ với trung bình $1$. Vậy người chơi trò thứ hai thua một ít trong phần lớn các ván và thắng nhiều trong vài ván. Cả hai loại tiền lãi đều có phương sai $1$.

Sau mười ván, bạn có thể nhìn đồ thị của tổng tiền lãi mà biết trò chơi nào đã được chơi. Sau $10^4$ ván, vẽ trên cùng một tờ giấy, bạn không thể biết được nữa (@fig:dnsk-opening). Điều này có đúng với mọi phân phối của tiền lãi không?

::: definition def:dnsk-rescaled-walk (Bước ngẫu nhiên co giãn)
Cho $\xi_1, \xi_2, \ldots$ độc lập cùng phân phối với trung bình $0$ và phương sai $\sigma^2 \in (0, \infty)$, và đặt $S_k = \xi_1 + \cdots + \xi_k$, $S_0 = 0$. Bước ngẫu nhiên co giãn $\widetilde{W}_n$ là hàm liên tục trên $[0, 1]$ với
$$ \widetilde{W}_n\big(\tfrac kn\big) = \frac{S_k}{\sigma \sqrt n} , \qquad k = 0, 1, \ldots, n , $$ {#eq:dnsk-rescaled}
và tuyến tính trên mỗi khoảng $[\frac{k-1}{n}, \frac kn]$. Ta gọi các $\xi_k$ là các bước và $S$ là bước ngẫu nhiên.
:::

::: lean def:dnsk-rescaled-walk
:::

Thời gian co lại $n$ lần và độ cao co lại $\sigma \sqrt n$ lần. Vậy $\widetilde{W}_n(1)$ có phương sai $1$ với mọi $n$, và định lý giới hạn trung tâm nói rằng phân phối của nó tiến tới $N(0, 1)$.

::: algorithm alg:dnsk-rescale (Co giãn một bước ngẫu nhiên)
```go file=examples/P4/donsker/donsker.go region=rescale
// Rescale returns the values at the times k/n, k = 0, ..., n, of the rescaled
// walk with the given n steps. Between these times the path is linear.
func Rescale(steps []float64, sigma float64) []float64 {
    w := make([]float64, len(steps)+1)
    scale := sigma * math.Sqrt(float64(len(steps)))
    sum := 0.0
    for k, x := range steps {
        sum += x
        w[k+1] = sum / scale
    }
    return w
}
```
:::

::: lean alg:dnsk-rescale
:::

## Hai câu hỏi về quỹ đạo

Khả năng tổng tiền lãi đạt tới $\sigma \sqrt n$ tại một thời điểm nào đó không muộn hơn $n$ là bao nhiêu? Và khả năng $\widetilde{W}_n$ ở trên $0$ trong nhiều nhất một phần mười thời gian là bao nhiêu? Cả hai câu hỏi đều nói về toàn bộ quỹ đạo. Định lý giới hạn trung tâm tại một thời điểm không trả lời được chúng. Bảng sau cho các tỉ lệ trong $20000$ trò chơi mô phỏng, từ hạt giống $1$ cho các bước $\pm 1$ và hạt giống $2$ cho các bước $E - 1$.

| | đạt tới $\sigma \sqrt n$: $\pm 1$ | đạt tới $\sigma \sqrt n$: $E - 1$ | ở trên $0$ nhiều nhất $\frac1{10}$ thời gian: $\pm 1$ | ở trên $0$ nhiều nhất $\frac1{10}$ thời gian: $E - 1$ |
| --- | --- | --- | --- | --- |
| $n = 10$ | 0.2313 | 0.2341 | 0.2480 | 0.3000 |
| $n = 100$ | 0.3220 | 0.2874 | 0.2199 | 0.2306 |
| $n = 1000$ | 0.3134 | 0.3148 | 0.2070 | 0.2142 |
| Chuyển động Brown | 0.3173 | 0.3173 | 0.2048 | 0.2048 |

Hàng cuối thuộc về một [[brownian-motion|chuyển động Brown]] $B$ trên $[0, 1]$. Số thứ nhất của hàng này là $\mathbb{P}(\max_{t \le 1} B_t \ge 1)$ theo @cor:ctm-maximum. Số thứ hai đến từ [[arcsine-law|luật arcsin]] tại $\frac1{10}$, theo @prop:dnsk-arcsine ở dưới. Các hàng tiến gần tới hàng cuối, với cả hai trò chơi.

Với các bước $\pm 1$, P3 đã chứng minh rằng các giá trị tại hữu hạn thời điểm hội tụ (@prop:brown-walk-fdd). P3 cũng phát biểu mà không chứng minh rằng toàn bộ quỹ đạo hội tụ, với mọi bước có phương sai hữu hạn (@prop:brown-donsker). Chương này chứng minh phát biểu đó và sử dụng nó. Giới hạn không phụ thuộc vào phân phối của các bước, nên ta có thể tính nó với loại bước nào dễ tính nhất.

Có hai con đường đến định lý. Con đường thứ nhất làm việc với các phân phối. Nó cần một không gian các quỹ đạo (@sec:dnsk-space), một điều kiện để có tính compact ở đó (@sec:dnsk-tightness), và định lý giới hạn trung tâm (@sec:dnsk-donsker). Sau đó @sec:dnsk-uses tìm các phân phối giới hạn của cực đại, của thời gian ở trên $0$ và của không điểm cuối cùng. Con đường thứ hai tìm thấy bước ngẫu nhiên bên trong quỹ đạo Brown (@sec:dnsk-skorokhod). Nó còn chuyển được cả những phát biểu đúng hầu chắc chắn, chẳng hạn luật lôgarit lặp (@sec:dnsk-lil).

::: check chk:dnsk-opening
1. Độ dốc của $\widetilde{W}_n$ trên $[\frac{k-1}{n}, \frac kn]$ là bao nhiêu? Một độ dốc điển hình thay đổi ra sao khi $n \to \infty$?
2. Hãy tìm xác suất chính xác để trò chơi thứ nhất đạt tới $\sqrt n$ không muộn hơn thời điểm $n = 4$. So với $0.3173$ thì nó thế nào?
3. Giả sử các bước có trung bình $m \ne 0$. Với $t > 0$, đại lượng $S_{\lfloor nt \rfloor} / \sqrt n$ diễn biến ra sao khi $n \to \infty$?
:::
