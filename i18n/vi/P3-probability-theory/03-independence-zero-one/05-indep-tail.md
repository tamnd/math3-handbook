---
title: Biến cố đuôi và luật 0-1 Kolmogorov
source: content/P3-probability-theory/03-independence-zero-one/05-indep-tail.md
source_hash: "86af4752"
translator: agent
reviewed_by: ""
---

Trong mục trước, mỗi câu hỏi có câu trả lời $0$ hoặc $1$: vô hạn chuỗi liên tiếp xảy ra với xác suất $1$ hoặc với xác suất $0$, và $L_n / \log_2 n$ tiến tới $1$ với xác suất $1$. Không biến cố nào trong số đó thay đổi khi vài lần tung đầu tiên thay đổi. Mục này chỉ ra rằng những biến cố như vậy luôn có xác suất $0$ hoặc $1$.

::: example ex:indep-change-start (Thay đổi các lần tung đầu tiên)
Lấy một dãy lần tung đồng xu cân đối với hạt giống $3$, và tạo một dãy thứ hai từ nó bằng cách đổi mỗi lần tung trong $8$ lần tung đầu tiên, mặt ngửa thành mặt sấp và mặt sấp thành mặt ngửa. Sau vị trí $8$, hai dãy trùng nhau. Số mặt ngửa trong $n$ lần tung đầu tiên của hai dãy chênh nhau không quá $8$, nên tần suất mặt ngửa chênh nhau không quá $8/n$. Do đó tần suất của dãy thứ nhất tiến tới $\frac12$ khi và chỉ khi tần suất của dãy thứ hai cũng vậy.

Điều tương tự đúng cho mọi câu hỏi về phần cuối xa của dãy. Có vô hạn chuỗi $10$ mặt ngửa liên tiếp không? Chuỗi $\sum_n X_n / n$ có hội tụ không, với $X_n = \pm 1$ theo các lần tung? Chuỗi liên tiếp dài nhất $L_n$ có thỏa $L_n / \log_2 n \to 1$ không? Mỗi câu trả lời đều như nhau cho hai dãy. Một câu hỏi như “lần tung đầu tiên có ra mặt ngửa không?” hay “số mặt ngửa trong $100$ lần tung đầu tiên có chẵn không?” thì có thể có câu trả lời khác nhau.
:::

@fig:indep-tail cho thấy hai dãy chỉ khác nhau ở $8$ lần tung đầu tiên, cùng với tần suất mặt ngửa của chúng.

::: figure fig:indep-tail {fig=p3-indep-tail width=1.0 panels=2}
(a) $40$ vị trí đầu tiên của hai dãy lần tung với hạt giống $3$. Hàng thứ hai có $8$ lần tung đầu tiên bị đổi và trùng với hàng thứ nhất sau vị trí $8$. (b) Tần suất mặt ngửa trong $n$ lần tung đầu tiên của cả hai dãy, với $n \le 2000$. Hai đường cong chênh nhau không quá $8/n$, và chúng gặp nhau.
:::

## σ-đại số đuôi

Cho $X_1, X_2, \ldots$ là các biến ngẫu nhiên. σ-đại số $\sigma(X_{n+1}, X_{n+2}, \ldots)$ chứa các biến cố không phụ thuộc vào $X_1, \ldots, X_n$. Một biến cố nằm trong tất cả các σ-đại số này thì không phụ thuộc vào bất kỳ phần hữu hạn nào của dãy.

::: definition def:indep-tail (σ-đại số đuôi)
**σ-đại số đuôi** của dãy $X_1, X_2, \ldots$ là
$$ \mathcal{T} = \bigcap_{n \ge 1} \sigma(X_{n+1}, X_{n+2}, \ldots) . $$
Một biến cố của $\mathcal{T}$ là một **biến cố đuôi**, và một biến ngẫu nhiên nhận giá trị trong $[-\infty, \infty]$ đo được đối với $\mathcal{T}$ là một biến đuôi. Với một dãy σ-đại số $\mathcal{F}_1, \mathcal{F}_2, \ldots$, σ-đại số đuôi là $\bigcap_n \sigma\big( \bigcup_{k > n} \mathcal{F}_k \big)$.
:::

Giao của các σ-đại số là một σ-đại số, nên $\mathcal{T}$ là một σ-đại số. Sau đây là các biến cố đuôi và các biến đuôi của một dãy biến ngẫu nhiên thực:

1. $\{\lim_n X_n \text{ tồn tại}\}$, cùng với $\limsup_n X_n$ và $\liminf_n X_n$. Với mỗi $n$, $\limsup_k X_k = \limsup_k X_{n+k}$ là một hàm của $X_{n+1}, X_{n+2}, \ldots$.
2. $\{\sum_n X_n \text{ hội tụ}\}$, vì sự hội tụ không phụ thuộc vào $n$ số hạng đầu tiên. Tổng của chuỗi không phải là một biến đuôi: nó thay đổi khi $X_1$ thay đổi.
3. $\{\frac1n (X_1 + \cdots + X_n) \to 0\}$ và $\limsup_n \frac1n (X_1 + \cdots + X_n)$. $k$ số hạng đầu tiên đóng góp $\frac1n (X_1 + \cdots + X_k)$, và đại lượng này tiến tới $0$.
4. $\limsup_n A_n = \{A_n \text{ vô hạn lần}\}$ với các biến cố $A_n \in \sigma(X_n)$, hay tổng quát hơn với $A_n \in \sigma(X_n, \ldots, X_{n + r})$ cho một $r$ cố định.

Các biến cố chuỗi liên tiếp $A_n$ của @ex:indep-run-events dùng các cửa sổ $[n, n + r_n - 1]$, bắt đầu tại $n$. Do đó $\bigcup_{k \ge n} A_k$ nằm trong $\sigma(X_n, X_{n+1}, \ldots)$, và $\limsup_k A_k = \bigcap_n \bigcup_{k \ge n} A_k$ là một biến cố đuôi của các lần tung.

## Luật 0-1 Kolmogorov

Định lý sau đây là **luật 0-1 Kolmogorov**. Nó nói rằng các biến cố chuỗi liên tiếp ở trên, và mọi biến cố đuôi của các biến độc lập, hoặc chắc chắn xảy ra hoặc không thể xảy ra.

::: theorem thm:indep-kolmogorov-01 (Luật 0-1 Kolmogorov)
Cho $X_1, X_2, \ldots$ là các phần tử ngẫu nhiên độc lập. Khi đó mỗi biến cố đuôi $A$ có $\mathbb{P}(A) = 0$ hoặc $\mathbb{P}(A) = 1$. Điều tương tự đúng cho σ-đại số đuôi của các σ-đại số độc lập $\mathcal{F}_1, \mathcal{F}_2, \ldots$.
:::

::: proof
Kế hoạch là chỉ ra rằng $\mathcal{T}$ độc lập với chính nó. Khi đó một biến cố đuôi $A$ thỏa $\mathbb{P}(A) = \mathbb{P}(A \cap A) = \mathbb{P}(A)^2$, và do đó $\mathbb{P}(A)$ bằng $0$ hoặc $1$.

1. Cố định $n$. Các σ-đại số $\mathcal{G}_n = \sigma(X_1, \ldots, X_n)$ và $\sigma(X_{n+1}, X_{n+2}, \ldots)$ độc lập, theo @thm:indep-grouping với các khối $\{1, \ldots, n\}$ và $\{n + 1, n + 2, \ldots\}$. σ-đại số thứ hai chứa $\mathcal{T}$, nên $\mathcal{G}_n$ và $\mathcal{T}$ độc lập.
2. Hợp $\mathcal{P} = \bigcup_n \mathcal{G}_n$ là một π-hệ, vì các $\mathcal{G}_n$ tăng: hai biến cố của $\mathcal{P}$ cùng nằm trong một $\mathcal{G}_n$, và giao của chúng cũng vậy. Theo bước 1, các lớp $\mathcal{P}$ và $\mathcal{T}$ độc lập. Theo @thm:indep-pi-system, $\sigma(\mathcal{P}) = \sigma(X_1, X_2, \ldots)$ và $\mathcal{T}$ độc lập.
3. $\mathcal{T} \subseteq \sigma(X_1, X_2, \ldots)$. Do đó mỗi $A \in \mathcal{T}$ độc lập với chính nó.

Với các σ-đại số $\mathcal{F}_k$, cùng chứng minh đó vẫn đúng, với $\sigma(\mathcal{F}_1 \cup \cdots \cup \mathcal{F}_n)$ đóng vai trò $\mathcal{G}_n$.
:::

Như vậy bổ đề thứ hai của Borel và Cantelli cho các biến cố độc lập toàn phần có một dạng yếu hơn không cần tính toán: $\mathbb{P}(\limsup A_n)$ bằng $0$ hoặc $1$. Luật 0-1 không nói là giá trị nào. Đó là việc của các bổ đề, của luật mạnh hoặc của chương sau.

::: proposition prop:indep-tail-constant (Các biến đuôi là hằng số)
Cho $Y$ là một biến đuôi của một dãy độc lập, nhận giá trị trong $[-\infty, \infty]$. Khi đó có một hằng số $c \in [-\infty, \infty]$ với $Y = c$ hầu chắc chắn.
:::

::: proof
Với mỗi $y \in \mathbb{R}$, biến cố $\{Y \le y\}$ là một biến cố đuôi, nên $F(y) = \mathbb{P}(Y \le y)$ bằng $0$ hoặc $1$. Hàm $F$ không giảm. Đặt $c = \inf\{y \in \mathbb{R} : F(y) = 1\}$, với $\inf \varnothing = \infty$. Nếu $c$ hữu hạn thì $F(y) = 0$ với $y < c$ và $F(y) = 1$ với $y > c$. Do đó $\mathbb{P}(Y \le c - 1/k) = 0$ và $\mathbb{P}(Y \le c + 1/k) = 1$ với mỗi $k$, và theo tính liên tục, $\mathbb{P}(Y < c) = 0$ và $\mathbb{P}(Y \le c) = 1$. Vậy $Y = c$ hầu chắc chắn. Nếu $c = \infty$ thì $\mathbb{P}(Y \le k) = 0$ với mỗi $k$, và $Y = \infty$ hầu chắc chắn. Nếu $c = -\infty$ thì $\mathbb{P}(Y \le -k) = 1$ với mỗi $k$, và $Y = -\infty$ hầu chắc chắn.
:::

Với một dãy độc lập, $\limsup_n X_n$ và $\limsup_n \frac1n (X_1 + \cdots + X_n)$ là các hằng số. Mỗi hằng số đó có thể bằng $\pm \infty$. Chuỗi liên tiếp dài nhất của @prop:indep-longest-run cho biến đuôi $\lim_n L_n / \log_2 n$, ở những nơi giới hạn tồn tại, và mệnh đề chỉ nói rằng nó là một hằng số. Các bổ đề nói rằng hằng số đó bằng $1$.

## Bán kính của một chuỗi lũy thừa ngẫu nhiên

Một chuỗi lũy thừa $\sum_n a_n z^n$ có bán kính hội tụ $R = 1 / \limsup_n |a_n|^{1/n}$, theo công thức Cauchy-Hadamard ([[radius-of-convergence]]). Với các hệ số ngẫu nhiên $X_n$, bán kính là một biến đuôi của dãy, như trong mục 1 của danh sách trên. Vì vậy nếu các $X_n$ độc lập thì mọi mẫu đều cho cùng một bán kính. Một mô phỏng và một phép tính cho thấy đó là bán kính nào.

::: example ex:indep-radius (Các hệ số chuẩn)
Cho $X_1, X_2, \ldots$ là các biến chuẩn tắc độc lập. Chương trình ước lượng bán kính bằng $R_N = 1 / \max_{N/2 < j \le N} |X_j|^{1/j}$, giá trị lớn nhất trên nửa sau của các số hạng. Với $N = 10^4$ và hai mươi hạt giống từ $101$ đến $120$, các ước lượng nằm giữa $0.9997$ và $0.9998$. Hình vẽ $R_N$ theo $\log_{10} N$ cho hai mươi mẫu.
:::

```go file=examples/P3/zeroone/zeroone.go region=radius
best := 0.0
for j := 1; j <= nmax; j++ {
    x := math.Abs(rng.NormFloat64())
    if 2*j > nmax {
        best = max(best, math.Log(x)/float64(j)) // log |X_j|^{1/j}
    }
}
return math.Exp(-best)
```

@fig:indep-radius vẽ ước lượng $R_N$ cho hai mươi mẫu.

::: figure fig:indep-radius {fig=p3-indep-radius width=0.8}
Ước lượng $R_N$ của bán kính hội tụ của $\sum_n X_n z^n$ với các hệ số chuẩn tắc độc lập, theo $\log_{10} N$, cho hai mươi mẫu. Các mẫu phân tán khi $N$ nhỏ, và tất cả chúng đều dồn về bán kính $1$.
:::

::: proposition prop:indep-radius (Bán kính của một chuỗi lũy thừa ngẫu nhiên)
Cho $X_1, X_2, \ldots$ độc lập, có cùng một phân phối, và không hầu chắc chắn bằng $0$. Gọi $R$ là bán kính hội tụ của $\sum_n X_n z^n$.

1. Nếu $\mathbb{E}[\log^+ |X_1|] < \infty$ thì $R = 1$ hầu chắc chắn.
2. Nếu $\mathbb{E}[\log^+ |X_1|] = \infty$ thì $R = 0$ hầu chắc chắn.

Ở đây $\log^+ t = \max(\log t, 0)$.
:::

::: proof
Với phần 1, ta chỉ ra rằng $\limsup_n |X_n|^{1/n} = 1$ hầu chắc chắn. Cố định $\varepsilon > 0$ và đặt $Z = \log^+ |X_1| / \varepsilon$. Với $t \le n$, $\mathbb{P}(Z > n) \le \mathbb{P}(Z > t)$, nên công thức đuôi cho kỳ vọng (@prop:fub-tail-formula, đã dùng trong Chương 2) cho
$$ \sum_{n \ge 1} \mathbb{P}\big( |X_n| > e^{\varepsilon n} \big) = \sum_{n \ge 1} \mathbb{P}(Z > n) \le \int_0^\infty \mathbb{P}(Z > t) \, dt = \mathbb{E}[Z] < \infty . $$
Theo bổ đề thứ nhất, $|X_n| \le e^{\varepsilon n}$ với mọi $n$ lớn, hầu chắc chắn, nên $\limsup_n |X_n|^{1/n} \le e^{\varepsilon}$. Lấy $\varepsilon = 1/k$ với mọi $k$: limsup không vượt quá $1$. Với chiều còn lại, có $\delta > 0$ với $p = \mathbb{P}(|X_1| > \delta) > 0$, vì $X_1$ không hầu chắc chắn bằng $0$. Các biến cố $\{|X_n| > \delta\}$ độc lập và có tổng các xác suất bằng $\infty$. Theo bổ đề thứ hai, $|X_n| > \delta$ với vô hạn $n$, và với các $n$ này, $|X_n|^{1/n} > \delta^{1/n} \to 1$. Do đó limsup ít nhất bằng $1$.

Với phần 2, cố định $K > 0$ và đặt $Z = \log^+ |X_1| / K$. Khi đó $\mathbb{E}[Z] = \infty$. Ta có $\mathbb{P}(Z > n) \ge \mathbb{P}(Z > t)$ với $t \ge n$, nên $\sum_{n \ge 0} \mathbb{P}(Z > n) \ge \int_0^\infty \mathbb{P}(Z > t) \, dt = \infty$. Theo bổ đề thứ hai, $|X_n| > e^{K n}$ với vô hạn $n$, hầu chắc chắn. Do đó $\limsup_n |X_n|^{1/n} \ge e^K$ với mỗi $K$, và $R = 0$.
:::

Phân phối chuẩn tắc có $\mathbb{E}[\log^+ |X_1|] \le \mathbb{E}|X_1| < \infty$, nên $R = 1$, đúng như mô phỏng cho thấy. Phân phối Cauchy cũng cho $R = 1$, mặc dù nó không có kỳ vọng. Một phân phối có đuôi $\mathbb{P}(|X_1| > t) = 1 / \log t$ với $t \ge e$ cho $R = 0$ (@exr:indep-radius-laws).

::: check chk:indep-tail
1. Biến cố nào trong số sau là biến cố đuôi của một dãy $X_1, X_2, \ldots$: $\{X_n > 0 \text{ với mọi } n\}$; $\{X_n > 0 \text{ với mọi chỉ số lớn } n\}$; $\{\sup_n X_n < 1\}$; $\{\sum_n X_n^2 < \infty\}$?
2. Cho $X_n = X$ với mọi $n$, với một biến ngẫu nhiên $X$. σ-đại số đuôi là gì? Vì sao điều này không mâu thuẫn với luật 0-1?
3. Cho $A_n$ là các biến cố độc lập. Dùng luật 0-1, không dùng các bổ đề, hãy chỉ ra rằng $\mathbb{P}(A_n \text{ vô hạn lần})$ bằng $0$ hoặc $1$.
:::
