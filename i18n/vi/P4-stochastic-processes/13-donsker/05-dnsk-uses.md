---
title: "Cực đại và các luật arcsin"
source: content/P4-stochastic-processes/13-donsker/05-dnsk-uses.md
source_hash: "28ef3ac2"
translator: agent
reviewed_by: ""
---

@cor:dnsk-functionals có thể đọc theo hai chiều. Nếu ta biết phân phối của $h(B)$, ta được giới hạn cho mọi bước ngẫu nhiên. Nếu ta tính được giới hạn cho một bước ngẫu nhiên, ta được phân phối của $h(B)$, và từ đó giới hạn cho mọi bước ngẫu nhiên khác. Cực đại là một ví dụ cho chiều thứ nhất, thời gian ở trên $0$ là ví dụ cho chiều thứ hai.

## Cực đại

::: proposition prop:dnsk-maximum (Cực đại của một bước ngẫu nhiên) {lean="none: chứng minh dựa vào giới hạn của các phiếm hàm của bước ngẫu nhiên và phân phối của cực đại của chuyển động Brown, mà Lean chưa có"}
Cho các bước độc lập cùng phân phối với trung bình $0$ và phương sai $\sigma^2 \in (0, \infty)$. Khi đó $\max_{0 \le k \le n} S_k / (\sigma \sqrt n)$ tiến tới $\lvert B_1 \rvert$ theo phân phối. Vậy với mỗi $a \ge 0$
$$ \mathbb{P}\big(\max_{0 \le k \le n} S_k \le a \sigma \sqrt n\big) \to 2 \Phi(a) - 1 , $$
trong đó $\Phi$ là hàm phân phối của $N(0, 1)$.
:::

::: proof
Phiếm hàm $x \mapsto \max_t x(t)$ liên tục trên $C[0, 1]$. Một quỹ đạo tuyến tính giữa các thời điểm $\frac kn$ đạt cực đại tại một trong các thời điểm đó. Vậy $\max_{k \le n} S_k / (\sigma \sqrt n) = \max_t \widetilde{W}_n(t) \Rightarrow \max_{t \le 1} B_t$. Giới hạn có phân phối của $\lvert B_1 \rvert$ theo @cor:ctm-maximum. Hàm phân phối $2 \Phi(a) - 1$, $a \ge 0$, của nó liên tục, nên @prop:wconv-cdf cho khẳng định cuối cùng.
:::

Với các bước $\pm 1$, đây là @eq:brown-walk-max-limit, kết quả đến từ một phép phản xạ chính xác của bước ngẫu nhiên. Một bước ngẫu nhiên với các bước tổng quát nhảy qua mức, và không thể có một phép phản xạ chính xác. Định lý cho thấy rằng ở giới hạn, cú nhảy ấy không ảnh hưởng gì (@fig:dnsk-maximum).

Trung bình cũng hội tụ. Theo bất đẳng thức Doob trong $L^2$ (@thm:mart-doob-lp), $\mathbb{E}[\max_k S_k^2] \le 4 n \sigma^2$. Vậy các cực đại sau khi co giãn là khả tích đều, và $\mathbb{E}[\max_{k \le n} S_k] / (\sigma \sqrt n) \to \sqrt{2/\pi} = 0.7979$ (@prop:wconv-ui-means).

::: example ex:dnsk-passage (Bao lâu thì bước ngẫu nhiên đạt tới một mức)
Cho các bước có phương sai $1$, và gọi $T$ là $k$ đầu tiên với $S_k \ge 10$. Hai biến cố $\{T \le m\}$ và $\{\max_{k \le m} S_k \ge 10\}$ là một. Với $a = 10 / \sqrt m$, mệnh đề gợi ý rằng
$$ \mathbb{P}(T \le m) \approx 2 \big(1 - \Phi(10 / \sqrt m)\big) . $$
Với $m = 100$, giá trị này là $0.317$. Nó bằng $\frac12$ khi $10 / \sqrt m = 0.6745$, tức là khi $m \approx 220$. Vậy khoảng một nửa số bước ngẫu nhiên cần hơn $220$ bước. Đầu kia của phân phối thì kéo dài: $\mathbb{P}(T > 10000) \approx 2 \Phi(0.1) - 1 = 0.080$.

Với các bước $\pm 1$, các giá trị chính xác là $\mathbb{P}(T \le 100) = 0.320$, $\mathbb{P}(T \le 220) = 0.501$ và $\mathbb{P}(T > 10000) = 0.080$. Xấp xỉ này chỉ dùng phương sai của các bước. Nó tốt nếu mức lớn so với các bước, vì bước ngẫu nhiên nhảy qua mức nhiều nhất chừng một bước.
:::

::: example ex:dnsk-looks (Một kiểm định với nhiều lần nhìn)
Một kiểm định cho giả thuyết “trung bình bằng $0$” lấy $n$ quan sát với phương sai $\sigma^2$ đã biết, và bác bỏ nếu $\lvert S_n \rvert \ge 1.96 \, \sigma \sqrt n$. Với $n$ lớn, xác suất bác bỏ sai là $0.05$. Bây giờ giả sử người quan sát nhìn vào $S_k$ sau mỗi quan sát, và bác bỏ ngay khi $\lvert S_k \rvert \ge 1.96 \, \sigma \sqrt n$ với một $k \le n$ nào đó. Phiếm hàm $\max_t \lvert x(t) \rvert$ liên tục, nên xác suất tiến tới $\mathbb{P}(\max_{t \le 1} \lvert B_t \rvert \ge a)$ với $a = 1.96$.

Quỹ đạo đạt tới $a$ với xác suất $2 \, \mathbb{P}(B_1 \ge a)$, và đạt tới $-a$ với cùng xác suất đó. Nếu nó đạt tới cả hai mức, thì quỹ đạo được phản xạ tại lần đầu tiên trong hai lần chạm đó sẽ đạt tới $3a$ hoặc $-3a$. Điều này có xác suất nhiều nhất $4 \, \mathbb{P}(B_1 \ge 3a) < 10^{-7}$. Vậy giới hạn là $4 \, \mathbb{P}(B_1 \ge 1.96) = 0.100$ đến ba chữ số thập phân. Các lần nhìn làm số lần bác bỏ sai tăng gấp đôi, bất kể các quan sát có phân phối nào.
:::

::: figure fig:dnsk-maximum {fig=p4-dnsk-maximum width=1.0 panels=2}
Cực đại của $\widetilde{W}_n$ trong $20000$ bước ngẫu nhiên mô phỏng với các bước $E - 1$, từ hạt giống numpy $6$, với $n = 10$ và $n = 1000$, so với mật độ của $\lvert B_1 \rvert$. Trong (a), cột đầu tiên cao hơn gấp đôi đường cong, vì nhiều bước ngẫu nhiên không có giá trị dương nào. Cột này bị cắt ở mép trên.
:::

## Thời gian ở trên số không

Bước ngẫu nhiên ở trên $0$ trong bao lâu? Đặt $A(x) = \lambda\{t \in [0, 1] : x(t) > 0\}$ như trong @ex:dnsk-functionals. Với bước ngẫu nhiên đơn giản, ta có thể đếm. Gọi $u_{2k} = \binom{2k}{k} 2^{-2k}$ là xác suất để bước ngẫu nhiên đơn giản ở tại $0$ vào thời điểm $2k$.

::: lemma lem:dnsk-simple-walk (Thời gian ở trên số không của bước ngẫu nhiên đơn giản) {lean="none: luật arcsin rời rạc cần một chứng minh tổ hợp dài mà Lean chưa có"}
Cho các bước là $\pm 1$, mỗi giá trị với xác suất $\frac12$. Với $0 \le k \le n$,
$$ \mathbb{P}\big(A(\widetilde{W}_{2n}) = \tfrac kn\big) = u_{2k} \, u_{2n - 2k} . $$ {#eq:dnsk-discrete-arcsine}
:::

::: proof
Mỗi đoạn của đồ thị của $S$ nằm ở trên hoặc ở dưới trục. Vậy $2n A(\widetilde{W}_{2n})$ là số đoạn nằm ở trên trục. Gọi $b_{k,n}$ là xác suất để $2k$ trong số $2n$ đoạn nằm ở trên.

Với $k = 0$ không có đoạn nào ở trên, nên $\max_{j \le 2n} S_j = 0$. Theo @thm:brown-walk-reflection, xác suất này là $\mathbb{P}(S_{2n} = 0) + \mathbb{P}(S_{2n} = 1) = u_{2n}$. Với $k = n$, ta dùng tính đối xứng.

Cho $1 \le k \le n - 1$, và giả sử khẳng định đúng với mọi $n$ nhỏ hơn. Có các đoạn ở cả hai phía, nên bước ngẫu nhiên quay lại $0$. Gọi $f_{2r}$ là xác suất để lần quay lại đầu tiên xảy ra vào thời điểm $2r$. Trước đó mọi đoạn đều ở một phía, mỗi phía với xác suất $\frac12$, và sau đó bước ngẫu nhiên bắt đầu lại từ đầu. Vậy
$$ b_{k,n} = \frac12 \sum_{r=1}^k f_{2r} \, b_{k-r, n-r} + \frac12 \sum_{r=1}^{n-k} f_{2r} \, b_{k, n-r} = \frac12 u_{2n-2k} \sum_{r=1}^k f_{2r} u_{2k-2r} + \frac12 u_{2k} \sum_{r=1}^{n-k} f_{2r} u_{2n-2k-2r} . $$
Một bước ngẫu nhiên ở tại $0$ vào thời điểm $2k \ge 2$ thì đã có lần quay lại đầu tiên, nên $\sum_{r=1}^k f_{2r} u_{2k-2r} = u_{2k}$. Điều tương tự đúng với $n - k$. Vậy cả hai số hạng đều bằng $\frac12 u_{2k} u_{2n-2k}$.
:::

::: proposition prop:dnsk-arcsine (Các luật arcsin) {lean="none: chứng minh dựa vào giới hạn của các phiếm hàm của bước ngẫu nhiên, mà Lean chưa có"}
1. Thời gian $A(B)$ mà một chuyển động Brown ở trên $0$ cho đến thời điểm $1$ tuân theo luật arcsin.
2. Cho các bước độc lập cùng phân phối với trung bình $0$ và phương sai trong $(0, \infty)$. Gọi $N_n$ là số các $k \in \{1, \ldots, n\}$ với $S_k > 0$, và gọi $L_n$ là số $k \in \{1, \ldots, n\}$ lớn nhất với $S_{k-1} S_k \le 0$. Khi đó $A(\widetilde{W}_n)$, $N_n / n$ và $L_n / n$ tiến tới luật arcsin theo phân phối.
:::

::: proof
*Phiếm hàm $A$ liên tục tại $B$ hầu chắc chắn.* Cho $x$ là một quỹ đạo có tập không điểm với độ đo $0$, và cho $\lVert x_n - x \rVert_\infty \to 0$. Nếu $x(t) \ne 0$, thì $x_n(t)$ cùng dấu với $x(t)$ với mọi $n$ đủ lớn. Theo định lý hội tụ bị trội, $A(x_n) \to A(x)$. Hầu chắc chắn tập không điểm của $B$ có độ đo $0$ (@prop:bpth-zero-set). Ngoài ra $A(x)$ là giới hạn của các phiếm hàm liên tục $\int_0^1 \min(1, j \max(x(t), 0)) \, dt$ khi $j \to \infty$, nên $A$ là hàm Borel. Theo @cor:dnsk-functionals, $A(\widetilde{W}_n) \Rightarrow A(B)$ với mọi loại bước trong phần 2.

*Phân phối của $A(B)$.* Dùng bước ngẫu nhiên đơn giản với $2n$ bước. Cho $0 < a < b < 1$. Theo công thức Stirling (@thm:stirling), $u_{2k} \sqrt{\pi k} \to 1$ khi $k \to \infty$. Với $an < k \le bn$, cả $k$ và $n - k$ đều ít nhất là $\min(a, 1 - b) \, n$. Vậy tích trong @eq:dnsk-discrete-arcsine bằng $\frac{1 + o(1)}{\pi \sqrt{k (n - k)}}$, đều theo các $k$ này, và
$$ \mathbb{P}\big(a < A(\widetilde{W}_{2n}) \le b\big) = (1 + o(1)) \sum_{an < k \le bn} \frac1n \cdot \frac{1}{\pi \sqrt{\frac kn (1 - \frac kn)}} \longrightarrow \int_a^b \frac{ds}{\pi \sqrt{s (1 - s)}} , $$
vì các tổng này là tổng Riemann của một hàm liên tục trên $[a, b]$. Nếu $a$ và $b$ không phải là nguyên tử của phân phối của $A(B)$, thì vế trái tiến tới $\mathbb{P}(a < A(B) \le b)$. Mọi $a, b$, trừ đếm được giá trị, đều thuộc loại này. Vậy trên $(0, 1)$, phân phối của $A(B)$ có mật độ arcsin. Tích phân của mật độ này bằng $1$, nên không còn khối lượng nào cho các điểm $0$ và $1$.

*Số $N_n$.* Đặt $\eta_n = \max_{k \le n} \lvert \xi_k \rvert / (\sigma \sqrt n)$. Đoạn của $\widetilde{W}_n$ từ $\frac{k-1}{n}$ đến $\frac kn$ đóng góp cùng một lượng vào $N_n / n$ và vào $A(\widetilde{W}_n)$, trừ khi một trong hai số $S_{k-1}, S_k$ dương còn số kia thì không. Trong trường hợp này $\lvert \widetilde{W}_n \rvert \le \eta_n$ trên cả đoạn. Vậy
$$ \Big\lvert \frac{N_n}{n} - A(\widetilde{W}_n) \Big\rvert \le \lambda\{t \le 1 : \lvert \widetilde{W}_n(t) \rvert \le \eta_n\} , $$
và với mỗi $\varepsilon > 0$, trung bình của vế trái nhiều nhất là $\mathbb{P}(\eta_n > \varepsilon) + \int_0^1 \mathbb{P}(\lvert \widetilde{W}_n(t) \rvert \le \varepsilon) \, dt$. Số hạng thứ nhất tiến tới $0$ theo @lem:dnsk-fdd. Với $t > 0$ cố định, $\mathbb{P}(\lvert \widetilde{W}_n(t) \rvert \le \varepsilon) \to \mathbb{P}(\lvert B_t \rvert \le \varepsilon) \le 2 \varepsilon / \sqrt{2 \pi t}$. Theo định lý hội tụ bị chặn, giới hạn trên của tích phân nhiều nhất là $4 \varepsilon / \sqrt{2 \pi}$. Cho $\varepsilon \to 0$. Vậy hiệu tiến tới $0$ theo xác suất, và @lem:dnsk-close cho giới hạn của $N_n / n$.

*Số $L_n$.* Gọi $g$ là không điểm cuối cùng, như trong @ex:dnsk-functionals. Đoạn thứ $L_n$ là đoạn cuối cùng chứa một không điểm của $\widetilde{W}_n$. Vậy $\lvert g(\widetilde{W}_n) - L_n / n \rvert \le \frac1n$. Theo @prop:ctm-arcsine-last-zero, $g(B)$ tuân theo [[arcsine-law|luật arcsin]]. Vậy chỉ cần chứng minh rằng $g$ là hàm Borel, và liên tục tại $B$ hầu chắc chắn. Với $c > 0$, tập $\{g \ge c\}$ gồm các quỹ đạo có không điểm trong $[c, 1]$ là tập đóng, nên $g$ là hàm Borel. Ta gọi $x$ là tốt nếu $x(0) = 0$, $x(1) \ne 0$, và với mọi số hữu tỉ $0 < p < q < 1$, cả cực tiểu lẫn cực đại của $x$ trên $[p, q]$ đều khác $0$. Quỹ đạo $B$ là tốt hầu chắc chắn. Thật vậy, cực tiểu trên $[p, q]$ bằng $B_p$ cộng với cực tiểu của $B_{p+s} - B_p$ trên $s \le q - p$. Cực tiểu sau độc lập với $B_p$, và $B_p$ có mật độ.

Cho $x$ là tốt và $\lVert x_n - x \rVert_\infty \to 0$, đặt $g = g(x) < 1$, và cho $0 < \eta < 1 - g$. Trên $[g + \eta, 1]$, hàm $\lvert x \rvert$ có giá trị nhỏ nhất dương. Vậy với $n$ đủ lớn, quỹ đạo $x_n$ không triệt tiêu ở đó, và $g(x_n) \le g + \eta$. Nếu $g > 0$, chọn các số hữu tỉ $p, q \in (0, 1)$ với $g - \eta < p < g < q < g + \eta$. Vì $x(g) = 0$ và $x$ là tốt, $x$ nhận một giá trị âm và một giá trị dương trong $[p, q]$. Với $n$ đủ lớn, $x_n$ cũng vậy. Do đó $x_n$ có một không điểm ở đó, và $g(x_n) \ge p > g - \eta$. Vậy $g(x_n) \to g(x)$.
:::

Chứng minh của phần 1 dùng bước ngẫu nhiên đơn giản để tìm một phân phối cho chuyển động Brown, rồi phần 2 chuyển nó sang mọi loại bước khác. Paul Lévy đã tìm ra phân phối của $A(B)$ [@levy1948].

Mật độ arcsin nhỏ nhất tại $\frac12$ và tiến tới vô cùng tại $0$ và $1$ (@fig:dnsk-arcsine). Vậy trong một trò chơi công bằng kéo dài, một người chơi có nhiều khả năng dẫn trước trong phần lớn thời gian hoặc bị dẫn trong phần lớn thời gian. Khả năng thời gian được chia đều là nhỏ. Một thế dẫn kéo dài không phải là bằng chứng chống lại tính công bằng của trò chơi.

::: figure fig:dnsk-arcsine {fig=p4-dnsk-arcsine width=1.0 panels=2}
Số $N_n / n$ trong $20000$ bước ngẫu nhiên mô phỏng với $n = 500$, từ hạt giống numpy $9$, chia thành $20$ lớp, so với mật độ arcsin. (a) Các bước $\pm 1$. (b) Các bước $E - 1$.
:::

::: algorithm alg:dnsk-functionals (Ba phiếm hàm của một đường gấp khúc)
```go file=examples/P4/donsker/donsker.go region=functionals
// Functionals returns the maximum, the time spent above 0 and the last zero
// of the path that joins the values w[k] at the times k/n by lines.
func Functionals(w []float64) (top, positive, last float64) {
    for k := 1; k < len(w); k++ {
        x, y := w[k-1], w[k]
        top = max(top, y)
        if x != y { // the share of the edge above 0
            positive += (max(y, 0) - max(x, 0)) / (y - x)
        } else if x > 0 {
            positive++
        }
        if y == 0 {
            last = float64(k)
        } else if x*y < 0 {
            last = float64(k-1) + x/(x-y)
        }
    }
    n := float64(len(w) - 1)
    return top, positive / n, last / n
}
```
:::

::: lean alg:dnsk-functionals
:::

Với các bước ngẫu nhiên có các bước $E - 1$, $20000$ lần chạy cho mỗi $n$ với hạt giống $2$ cho các tỉ lệ và các trung bình sau.

| | trung bình của $\max_k S_k / \sqrt n$ | $N_n / n \le \frac1{10}$ | $g(\widetilde{W}_n) \le \frac1{10}$ |
| --- | --- | --- | --- |
| $n = 10$ | 0.6093 | 0.3432 | 0.3733 |
| $n = 100$ | 0.7347 | 0.2356 | 0.2615 |
| $n = 1000$ | 0.7838 | 0.2147 | 0.2250 |
| giới hạn | 0.7979 | 0.2048 | 0.2048 |

Trong bảng này các sai số giảm xấp xỉ như $1 / \sqrt n$. Định lý không cho tốc độ nào.

::: check chk:dnsk-uses
1. Hãy tìm giới hạn của $\mathbb{P}(\max_{k \le n} \lvert S_k \rvert \ge \sigma \sqrt n)$ dưới dạng một xác suất cho chuyển động Brown. Phiếm hàm có liên tục không?
2. Hãy tính các xác suất trong @eq:dnsk-discrete-arcsine với $n = 2$, và kiểm tra rằng tổng của chúng bằng $1$.
3. Trong một trò chơi công bằng có nhiều ván, xác suất để một người chơi dẫn trong hơn $90$ phần trăm thời gian là bao nhiêu?
:::
