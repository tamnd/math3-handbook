---
title: Biến cố khả hoán và luật Hewitt-Savage
source: content/P3-probability-theory/03-independence-zero-one/06-indep-hewitt-savage.md
source_hash: "5dd10c25"
translator: agent
reviewed_by: ""
---

Luật Kolmogorov bao quát các biến cố không nhìn thấy các số hạng đầu của một dãy. Có những biến cố nhìn thấy mọi số hạng mà vẫn có xác suất $0$ hoặc $1$. Bước ngẫu nhiên $S_n = X_1 + \cdots + X_n$ là ví dụ chính: việc nó quay lại $0$ vô hạn lần hay không phụ thuộc vào từng bước, nhưng không phụ thuộc vào thứ tự của các bước đầu.

::: example ex:indep-walk-returns (Các lần quay lại của một bước ngẫu nhiên)
Cho các bước $X_n$ độc lập, bằng $+1$ với xác suất $p$ và bằng $-1$ với xác suất $1 - p$. Chương trình chạy $10000$ bước ngẫu nhiên, mỗi bước ngẫu nhiên gồm $10^4$ bước, và ghi lại xem mỗi bước ngẫu nhiên có quay lại $0$ tại một thời điểm nào đó không, và có quay lại tại một thời điểm nào đó từ bước $1000$ trở đi không.

Với $p = 0.6$ và hạt giống $6$, tỉ lệ các bước ngẫu nhiên quay lại $0$ ít nhất một lần là $0.7955$, gần với giá trị chính xác $1 - |2p - 1| = 0.8$ cho bước ngẫu nhiên vô hạn. Tỉ lệ quay lại từ bước $1000$ trở đi là $0$, và số lần quay lại trung bình là $3.91$, gần với giá trị chính xác $1/|2p - 1| - 1 = 4$. Với $p = \frac12$ và hạt giống $7$, tỉ lệ quay lại ít nhất một lần là $0.9918$, tỉ lệ quay lại từ bước $1000$ trở đi là $0.7978$, và số lần quay lại trung bình là $77.96$. Kỳ vọng chính xác cho $10^4$ bước là $\sum_{k \le 5000} \mathbb{P}(S_{2k} = 0) = 78.79$, và nó tăng như $\sqrt{n}$.

Biến cố “bước ngẫu nhiên quay lại $0$ vô hạn lần” trông như một biến cố có xác suất $0$ khi $p = 0.6$ và có xác suất $1$ khi $p = \frac12$. Nó không phải là một biến cố đuôi của các bước: đổi $X_1$ từ $+1$ thành $-1$, và mọi tổng về sau dịch đi $2$. Nếu bước ngẫu nhiên thăm $0$ vô hạn lần thì bước ngẫu nhiên mới thăm $-2$ vô hạn lần, và nó không nhất thiết thăm $0$ lần nào. Do đó luật Kolmogorov không áp dụng được.
:::

```go file=examples/P3/zeroone/zeroone.go region=walk
var e, l, r int
for range m {
    s, first, last := 0, 0, 0
    for t := 1; t <= n; t++ {
        if rng.Float64() < p {
            s++
        } else {
            s--
        }
        if s == 0 {
            r++
            last = t
            if first == 0 {
                first = t
            }
        }
    }
    if first > 0 {
        e++
    }
    if last >= k {
        l++
    }
}
return float64(e) / float64(m), float64(l) / float64(m), float64(r) / float64(m)
```

Một hoán vị của $n$ bước đầu tiên không làm thay đổi $S_m$ với $m \ge n$. Do đó nó không làm thay đổi biến cố $\{S_m = 0 \text{ với vô hạn } m\}$. Lớp biến cố thích hợp là lớp các biến cố không thay đổi dưới những hoán vị như vậy.

@fig:indep-exchange cho thấy một hoán vị như vậy và các tổng dưới tác động của nó.

::: figure fig:indep-exchange {fig=p3-indep-exchange width=1.0}
Một hoán vị hữu hạn của một dãy. Ở trên là các bước $X_1, \ldots, X_{12}$ của một bước ngẫu nhiên với hạt giống $2$ và các tổng $S_n$ bên dưới chúng. Ở dưới là cùng các bước đó sau hoán vị đảo ngược các vị trí từ $1$ đến $5$. Các tổng $S_n$ với $n \ge 5$ không thay đổi, nên các biến cố như $\{S_n = 0 \text{ vô hạn lần}\}$ không thay đổi.
:::

## Biến cố khả hoán

Một hoán vị hữu hạn của $\mathbb{N} = \{1, 2, \ldots\}$ là một song ánh $\pi$ của $\mathbb{N}$ với $\pi(i) = i$ với mọi $i$ nằm ngoài một tập hữu hạn. Nó tác động lên các dãy theo quy tắc $(x \circ \pi)_i = x_{\pi(i)}$.

::: definition def:indep-exchangeable (σ-đại số khả hoán)
Cho $X = (X_1, X_2, \ldots)$ là một dãy biến ngẫu nhiên thực, tức là một phần tử ngẫu nhiên của $\mathbb{R}^{\mathbb{N}}$ với σ-đại số tích. Một tập $B$ của σ-đại số tích là đối xứng nếu $x \circ \pi \in B$ khi và chỉ khi $x \in B$, với mọi hoán vị hữu hạn $\pi$ và mọi $x \in \mathbb{R}^{\mathbb{N}}$. Một biến cố $\{X \in B\}$ với $B$ là một tập đối xứng là một biến cố khả hoán. Các biến cố này lập thành **σ-đại số khả hoán** của $X$.
:::

Các tập đối xứng lập thành một σ-đại số, vì các điều kiện được bảo toàn qua phần bù và hợp đếm được. Do đó các biến cố khả hoán lập thành một σ-đại số. Mỗi biến cố đuôi đều khả hoán. Thật vậy, với mỗi $n$, một biến cố đuôi $A$ có dạng $\{X \in B_n\}$ với $B_n$ thuộc $\sigma(x_{n+1}, x_{n+2}, \ldots)$, σ-đại số của các tọa độ sau $n$. Tập $B_n$ có thể thay đổi theo $n$, nên ta đặt $B = \limsup_n B_n$. Khi đó $A = \limsup_n \{X \in B_n\} = \{X \in B\}$, và $B = \limsup_{n \ge m} B_n$ thuộc $\sigma(x_{m+1}, x_{m+2}, \ldots)$ với mỗi $m$. Một hoán vị hữu hạn $\pi$ giữ nguyên mọi vị trí sau một $m$ nào đó, và $B$ chỉ phụ thuộc vào các vị trí này. Do đó $x \circ \pi \in B$ khi và chỉ khi $x \in B$.

σ-đại số khả hoán lớn hơn. Sau đây là các biến cố khả hoán không phải là biến cố đuôi:

1. $\{S_n = 0 \text{ với vô hạn } n\}$, và $\{S_n > 0 \text{ với vô hạn } n\}$;
2. $\{\limsup_n S_n > 0\}$, và biến $\limsup_n S_n$;
3. $\{S_n \in C \text{ với vô hạn } n\}$ với một tập Borel bị chặn $C$ như $[-1, 1]$.

Trong mỗi trường hợp, một hoán vị của $k$ vị trí đầu tiên không làm thay đổi $S_n$ với $n \ge k$.

## Luật 0-1 Hewitt-Savage

Chứng minh xấp xỉ một biến cố khả hoán bằng một biến cố của $n$ bước đầu tiên. Bổ đề sau đây nói rằng mỗi biến cố của $\sigma(X_1, X_2, \ldots)$ đều có những xấp xỉ như vậy.

::: lemma lem:indep-approximation (Xấp xỉ bằng một phần hữu hạn)
Cho $\mathcal{F}_1 \subseteq \mathcal{F}_2 \subseteq \cdots$ là các σ-đại số, và cho $A \in \sigma\big(\bigcup_n \mathcal{F}_n\big)$. Với mỗi $\varepsilon > 0$ có $n$ và $A_n \in \mathcal{F}_n$ với $\mathbb{P}(A \mathbin{\triangle} A_n) < \varepsilon$.
:::

::: proof
Gọi $\mathcal{G}$ là lớp các biến cố $A$ có tính chất này. Nó chứa mỗi $\mathcal{F}_n$, với $A_n = A$. Ta chỉ ra rằng $\mathcal{G}$ là một σ-đại số, và khi đó $\mathcal{G}$ chứa $\sigma\big(\bigcup_n \mathcal{F}_n\big)$.

Lớp này chứa $\Omega$. Nó đóng với phép lấy phần bù, vì $A^c \mathbin{\triangle} A_n^c = A \mathbin{\triangle} A_n$. Cho $A^{(1)}, A^{(2)}, \ldots$ thuộc $\mathcal{G}$, có hợp là $A$. Theo tính liên tục, có $K$ với $\mathbb{P}\big(A \setminus \bigcup_{k \le K} A^{(k)}\big) < \varepsilon / 2$. Với mỗi $k \le K$, lấy $n_k$ và $B_k \in \mathcal{F}_{n_k}$ với $\mathbb{P}(A^{(k)} \mathbin{\triangle} B_k) < \varepsilon / (2K)$. Đặt $n = \max_k n_k$ và $B = \bigcup_{k \le K} B_k \in \mathcal{F}_n$. Một điểm của $A \mathbin{\triangle} B$ nằm trong $A \setminus \bigcup_{k \le K} A^{(k)}$ hoặc trong một $A^{(k)} \mathbin{\triangle} B_k$ nào đó, nên $\mathbb{P}(A \mathbin{\triangle} B) < \varepsilon / 2 + K \cdot \varepsilon / (2K) = \varepsilon$.
:::

Bây giờ ta có thể chứng minh **luật 0-1 Hewitt-Savage**, luật 0-1 cho các biến cố khả hoán.

::: theorem thm:indep-hewitt-savage (Luật 0-1 Hewitt-Savage)
Cho $X_1, X_2, \ldots$ độc lập và cùng phân phối. Khi đó mỗi biến cố khả hoán có xác suất $0$ hoặc $1$.
:::

::: proof
Cho $A = \{X \in B\}$ với $B$ là một tập đối xứng. Ta chỉ ra rằng $A$ độc lập với chính nó, sai khác một lượng tiến tới $0$.

1. Theo @lem:indep-approximation với $\mathcal{F}_n = \sigma(X_1, \ldots, X_n)$, có các tập Borel $C_n \subseteq \mathbb{R}^n$ sao cho các biến cố $A_n = \{(X_1, \ldots, X_n) \in C_n\}$ thỏa $\varepsilon_n = \mathbb{P}(A \mathbin{\triangle} A_n) \to 0$.
2. Gọi $\pi_n$ là hoán vị hữu hạn đổi chỗ các vị trí $1, \ldots, n$ với các vị trí $n + 1, \ldots, 2n$: $\pi_n(i) = i + n$ và $\pi_n(i + n) = i$ với $i \le n$. Đặt $A'_n = \{(X_{n+1}, \ldots, X_{2n}) \in C_n\}$. Các dãy $X$ và $X \circ \pi_n$ có cùng phân phối, vì cả hai đều là dãy độc lập cùng phân phối, với cùng một phân phối cho mỗi số hạng (@thm:pspace-law-unique). Tập $B$ đối xứng, nên $\{X \circ \pi_n \in B\} = A$. Do đó
$$ \mathbb{P}(A \mathbin{\triangle} A'_n) = \mathbb{P}\big( \{X \circ \pi_n \in B\} \mathbin{\triangle} \{(X \circ \pi_n)_{1..n} \in C_n\} \big) = \mathbb{P}\big( \{X \in B\} \mathbin{\triangle} \{X_{1..n} \in C_n\} \big) = \varepsilon_n , $$
trong đó bước ở giữa dùng việc biến cố là cùng một hàm của $X \circ \pi_n$ như vế phải là hàm của $X$.
3. Các biến cố $A_n$ và $A'_n$ dùng các khối rời nhau $\{1, \ldots, n\}$ và $\{n + 1, \ldots, 2n\}$, nên chúng độc lập theo @thm:indep-grouping, và chúng có cùng xác suất. Do đó $\mathbb{P}(A_n \cap A'_n) = \mathbb{P}(A_n)^2$.
4. Ta có $|\mathbb{P}(A) - \mathbb{P}(A_n)| \le \varepsilon_n$ và $|\mathbb{P}(A) - \mathbb{P}(A_n \cap A'_n)| \le \mathbb{P}(A \mathbin{\triangle} A_n) + \mathbb{P}(A \mathbin{\triangle} A'_n) = 2 \varepsilon_n$. Cho $n \to \infty$ trong bước 3: $\mathbb{P}(A) = \mathbb{P}(A)^2$.
:::

Luật này cần một phân phối chung cho mọi số hạng. Trong bước 2, hoán vị không được làm thay đổi phân phối của dãy. @exr:indep-hewitt-savage-iid đưa ra các số hạng độc lập với các phân phối khác nhau và một biến cố khả hoán có xác suất $\frac12$.

## Bước ngẫu nhiên

::: proposition prop:indep-walk-return-01 (Các luật 0-1 cho một bước ngẫu nhiên)
Cho $S_n = X_1 + \cdots + X_n$ với các bước thực $X_n$ độc lập cùng phân phối.

1. $\mathbb{P}(S_n = 0 \text{ với vô hạn } n)$ bằng $0$ hoặc $1$.
2. $\limsup_n S_n$ hầu chắc chắn bằng một hằng số $c \in [-\infty, \infty]$. Nếu $X_1$ không hầu chắc chắn bằng $0$ thì $c = +\infty$ hoặc $c = -\infty$.
3. Nếu $X_1$ có phân phối đối xứng, tức là $X_1$ và $-X_1$ có cùng phân phối, và $X_1$ không hầu chắc chắn bằng $0$, thì $\limsup_n S_n = +\infty$ và $\liminf_n S_n = -\infty$ hầu chắc chắn.
:::

::: proof
Phần 1 và khẳng định thứ nhất của phần 2 là @thm:indep-hewitt-savage, cùng với @prop:indep-tail-constant cho σ-đại số khả hoán thay cho σ-đại số đuôi. Chứng minh của mệnh đề đó chỉ dùng việc mỗi biến cố $\{Y \le y\}$ có xác suất $0$ hoặc $1$.

Với khẳng định thứ hai của phần 2, viết $S_n = X_1 + S'_n$ với $S'_n = X_2 + \cdots + X_n$. Dãy $(X_2, X_3, \ldots)$ có cùng phân phối với $(X_1, X_2, \ldots)$, nên cũng có $\limsup_n S'_n = c$ hầu chắc chắn. Nếu $c$ hữu hạn thì $c = \limsup_n S_n = X_1 + c$, và $X_1 = 0$ hầu chắc chắn. Do đó $c$ không hữu hạn.

Với phần 3, bước ngẫu nhiên $-S_n$ có các bước với cùng phân phối, nên $\limsup_n (-S_n) = -\liminf_n S_n$ có cùng giá trị hằng $c$. Nếu $c = -\infty$ thì $\liminf_n S_n = +\infty$, lớn hơn $\limsup_n S_n = -\infty$. Điều này không thể xảy ra, nên $c = +\infty$, và $\liminf_n S_n = -c = -\infty$.
:::

Với [[simple-random-walk|bước ngẫu nhiên đơn giản]] có các bước $\pm 1$, phần 3 nói rằng bước ngẫu nhiên vượt lên trên mọi mức và xuống dưới mọi mức vô hạn lần. Một bước ngẫu nhiên với các bước $\pm 1$ không thể nhảy qua $0$, nên nó thăm $0$ vô hạn lần, với xác suất $1$. Đây là tính hồi quy của bước ngẫu nhiên trong P1, Chương 12, với một chứng minh không cần đếm đường đi. Với $p = 0.6$, luật mạnh cho $S_n / n \to 0.2$, nên $S_n \to \infty$ và bước ngẫu nhiên chỉ thăm $0$ hữu hạn lần.

::: pitfall pit:indep-ever-returns (Không phải mọi câu hỏi về một bước ngẫu nhiên đều có câu trả lời 0 hoặc 1)
Biến cố “bước ngẫu nhiên quay lại $0$ ít nhất một lần” có xác suất $0.8$ khi $p = 0.6$, như trong @ex:indep-walk-returns. Nó không khả hoán. Các bước $+1, -1, +1, +1, +1, \ldots$, với $+1$ từ vị trí $3$ trở đi, cho một bước ngẫu nhiên quay lại $0$ tại thời điểm $2$. Đổi chỗ các vị trí $2$ và $3$: các bước $+1, +1, -1, +1, +1, \ldots$ cho các tổng $1, 2, 1, 2, 3, \ldots$, và bước ngẫu nhiên không bao giờ quay lại. Các luật 0-1 không nói gì về biến cố này.
:::

::: check chk:indep-hewitt-savage
1. $\{S_n = 0 \text{ với ít nhất một } n \ge 100\}$ có phải là một biến cố khả hoán không? Còn $\{S_n = 0 \text{ với vô hạn } n\}$ thì sao?
2. Cho các bước có phân phối đều trên $\{-1, 0, 1\}$. @prop:indep-walk-return-01 nói gì về $\limsup_n S_n$?
3. Trong bước 2 của chứng minh @thm:indep-hewitt-savage, vì sao hoán vị phải đổi chỗ cả các khối, chứ không chỉ chuyển vị trí $1$ tới vị trí $n + 1$?
:::
