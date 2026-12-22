---
title: Số ước nguyên tố
source: content/D4-probabilistic-method/03-second-moment/03-smm-hardy-ramanujan.md
source_hash: "af127487"
translator: agent
reviewed_by: ""
---

Phương pháp mômen bậc hai cũng dùng được trong lý thuyết số. Chọn một số nguyên $n$ một cách đều từ $[N] = \{1, \dots, N\}$. Với các [[prime|số nguyên tố]] $p$ phân biệt, các biến cố $p \mid n$ gần như độc lập.

## Hai số đếm ước nguyên tố

Trong mục này, $\omega(n)$ là số các số nguyên tố phân biệt chia hết $n$, và $\Omega(n)$ là số ước nguyên tố của $n$ tính cả bội. Nếu $n = p_1^{a_1} \cdots p_r^{a_r}$ là [[prime-factorization|phân tích ra thừa số nguyên tố]] của $n$ thì $\omega(n) = r$ và $\Omega(n) = a_1 + \dots + a_r$. Chẳng hạn, $720 = 2^4 \cdot 3^2 \cdot 5$ có $\omega(720) = 3$ và $\Omega(720) = 7$, và $\omega(1) = \Omega(1) = 0$. Ở những chỗ khác trong chương, $\omega(G)$ là số clique của một đồ thị $G$.

@fig:smm-prime-factors cho thấy các số đếm với $N = 10^6$. Chúng tụ lại gần $\ln \ln N \approx 2.63$.

::: figure fig:smm-prime-factors {fig=d4-smm-prime-factors width=1}
Tỉ lệ các số nguyên $n \le 10^6$ có $\Omega(n) = k$ (cột) và có $\omega(n) = k$ (chấm), với $k = 0, \dots, 12$. Đường nét đứt đánh dấu $\ln \ln 10^6 = 2.63$. Trung bình của $\Omega(n)$ là $3.627$ và trung bình của $\omega(n)$ là $2.854$.
:::

Ta cần một ước lượng từ lý thuyết số. F. Mertens chứng minh năm 1874 [@mertens1874] rằng, với $x \ge 2$,
$$ \sum_{p \le x} \frac{1}{p} = \ln \ln x + M + O\Bigl(\frac{1}{\ln x}\Bigr) , $$ {#eq:smm-mertens}
trong đó tổng lấy trên các số nguyên tố $p \le x$ và $M \approx 0.2615$ là một hằng số [@hardy2008]. Ta dùng nó mà không chứng minh, ở dạng yếu hơn $\sum_{p \le x} 1/p = \ln \ln x + O(1)$ với $x \ge 3$.

## Chứng minh của Turán

::: theorem thm:smm-hardy-ramanujan (Hardy và Ramanujan) {lean="none: needs Mertens' estimate that the sum of 1/p over the primes p ≤ N is ln ln N + O(1), which is not in Mathlib"}
Cho $g(N) \to \infty$ khi $N \to \infty$, và cho $n$ có phân phối đều trong $[N]$. Khi đó
$$ \mathbb{P}\Bigl( \lvert \omega(n) - \ln \ln N \rvert > g(N) \sqrt{\ln \ln N} \Bigr) \to 0 , $$
và điều tương tự đúng với $\Omega(n)$ thay cho $\omega(n)$.
:::

::: proof
Đặt $L = \ln \ln N$ và $K = N^{1/10}$. Với một số nguyên tố $p$, gọi $X_p$ là biến chỉ thị của biến cố $p \mid n$, và gọi $X = \sum_{p \le K} X_p$ là số ước nguyên tố của $n$ không vượt quá $K$.

Trước hết ta so sánh $X$ với $\omega(n)$. Số $X$ đếm một số trong các ước nguyên tố phân biệt của $n$, nên $X \le \omega(n)$. Tích của 10 số nguyên tố lớn hơn $K$ thì lớn hơn $K^{10} = N \ge n$. Vậy $n$ có nhiều nhất 9 ước nguyên tố phân biệt lớn hơn $K$, và $\omega(n) - 9 \le X \le \omega(n)$.

Tiếp theo là trung bình. Có đúng $\lfloor N/p \rfloor$ số nguyên trong $[N]$ là bội của $p$, nên $1/p - 1/N \le \mathbb{E} X_p = \lfloor N/p \rfloor / N \le 1/p$. Có nhiều nhất $K$ số nguyên tố không vượt quá $K$, và $K/N \le 1$. Theo @eq:smm-mertens, với $\ln \ln K = L - \ln 10$, ta được $\mathbb{E} X = \sum_{p \le K} 1/p + O(1) = L + O(1)$.

Sau đó là phương sai. Mỗi $\operatorname{Var} X_p \le \mathbb{E} X_p \le 1/p$. Với các số nguyên tố phân biệt $p$ và $q$, cả hai chia hết $n$ đúng khi $pq \mid n$, nên $\mathbb{E}[X_p X_q] = \lfloor N/(pq) \rfloor / N \le 1/(pq)$. Cùng với cận dưới cho các trung bình,
$$ \operatorname{Cov}(X_p, X_q) \le \frac{1}{pq} - \Bigl(\frac{1}{p} - \frac{1}{N}\Bigr)\Bigl(\frac{1}{q} - \frac{1}{N}\Bigr) \le \frac{1}{N} \Bigl(\frac{1}{p} + \frac{1}{q}\Bigr) \le \frac{2}{N} . $$
Có nhiều nhất $K^2$ cặp có thứ tự $(p, q)$, nên tổng các hiệp phương sai không vượt quá $2K^2/N = 2N^{-4/5}$. Theo @thm:variance-of-sum, $\operatorname{Var} X \le \sum_{p \le K} 1/p + 2 N^{-4/5} = L + O(1)$.

Chọn một hằng số $C$ với $\lvert \mathbb{E} X - L \rvert \le C$ với mọi $N$ đủ lớn. Nếu $\lvert \omega(n) - L \rvert > g \sqrt{L}$, với $g = g(N)$, thì
$$ \lvert X - \mathbb{E} X \rvert \ge \lvert \omega(n) - L \rvert - 9 - C > g \sqrt{L} - 9 - C \ge \tfrac12 g \sqrt{L} $$
với mọi $N$ đủ lớn. Bất đẳng thức Chebyshev chặn xác suất của biến cố này bởi $4 \operatorname{Var} X / (g^2 L) \le 4 (L + O(1)) / (g^2 L) \to 0$.

Với $\Omega(n)$, để ý rằng $\Omega(n) - \omega(n) = \sum_p \sum_{a \ge 2} \mathbf{1}[p^a \mid n]$, và $\mathbb{P}(p^a \mid n) \le p^{-a}$. Vậy $\mathbb{E}[\Omega(n) - \omega(n)] \le \sum_p \sum_{a \ge 2} p^{-a} = \sum_p 1/(p (p - 1)) \le \sum_{m \ge 2} 1/(m (m - 1)) = 1$. Theo bất đẳng thức Markov (@thm:markov-inequality), $\mathbb{P}(\Omega(n) - \omega(n) > \frac12 g \sqrt{L}) \le 2/(g \sqrt{L}) \to 0$. Cùng với khẳng định cho $\omega(n)$, với $g/2$ thay cho $g$, điều này chứng minh khẳng định cho $\Omega(n)$.
:::

G. H. Hardy và S. Ramanujan chứng minh định lý này năm 1917 [@hardyramanujan1917], và P. Turán đưa ra chứng minh ở trên năm 1934 [@turan1934].

## Phân phối chuẩn

Phân phối của $\omega(n)$ có hình dạng của [[normal-distribution|phân phối chuẩn]], với trung bình và phương sai $\ln \ln N$.

::: proposition prop:smm-erdos-kac (Erdős và Kac) {lean="none: a central limit theorem for `ω(n)`, far beyond Mathlib"}
Cho $n$ có phân phối đều trong $[N]$. Với mọi số thực $x$,
$$ \mathbb{P}\Bigl( \frac{\omega(n) - \ln \ln N}{\sqrt{\ln \ln N}} \le x \Bigr) \to \Phi(x) = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^{x} e^{-t^2/2} \, dt \quad \text{khi } N \to \infty . $$
Điều tương tự đúng với $\Omega(n)$.
:::

P. Erdős và M. Kac chứng minh nó năm 1940 [@erdoskac1940], và ta không chứng minh nó. Các biến cố $p \mid n$ hành xử giống các biến cố độc lập với các xác suất $1/p$, và định lý giới hạn trung tâm đúng cho tổng của các biến chỉ thị như vậy.

## Một cái sàng cho các số đếm

Hình vẽ đến từ một cái sàng đếm các ước nguyên tố của mọi $n \le N$ cùng một lúc.

::: algorithm alg:smm-prime-factors (Ước nguyên tố bằng sàng)
1. đặt $\Omega(m) = \omega(m) = 0$ với $m = 0, \dots, N$
2. với $p = 2, \dots, N$: nếu $\omega(p) = 0$ thì $p$ là số nguyên tố; cộng 1 vào $\omega(m)$ với mỗi bội $m \le N$ của $p$, và cộng 1 vào $\Omega(m)$ với mỗi bội $m \le N$ của mỗi lũy thừa $p^a \le N$
3. trả về các bảng $\Omega$ và $\omega$
:::

Một số $p \ge 2$ có $\omega(p) = 0$ khi vòng lặp đến nó thì không có ước nguyên tố nào nhỏ hơn $p$, nên nó là số nguyên tố. Số $m$ nhận 1 từ $p^a$ với mỗi $a$ mà $p^a \mid m$, nên tổng cộng nó nhận $\Omega(m)$.

```go file=examples/D4/secondmoment/secondmoment.go region=prime-factors
for p := 2; p <= N; p++ {
    if small[p] != 0 {
        continue
    }
    for m := p; m <= N; m += p {
        small[m]++
    }
    for q := p; q <= N; q *= p {
        for m := q; m <= N; m += q {
            big[m]++
        }
        if q > N/p {
            break
        }
    }
}
```

Hàm `PrimeFactors` trả về hai bảng. Khối lượng công việc là khoảng $N \sum_{p \le N} 1/p \approx N \ln \ln N$ bước. Phép thử kiểm tra $\Omega(720) = 7$ và $\omega(720) = 3$, và kiểm tra rằng trung bình của $\Omega(n)$ với $n \le 10^6$ cách $\ln \ln 10^6 + 1.03$ không quá 0.1. Hằng số $1.03$ là $M + \sum_p 1/(p(p - 1)) \approx 1.035$.

::: check chk:smm-hardy-ramanujan
1. Tính $\omega(n)$ và $\Omega(n)$ với $n = 360$ và với $n = 1024$.
2. Trong chứng minh của @thm:smm-hardy-ramanujan, vì sao tổng lấy trên các số nguyên tố không vượt quá $N^{1/10}$ mà không phải không vượt quá $N$?
3. Vì sao hiệp phương sai của $X_p$ và $X_q$ không bằng không, trong khi các biến cố $p \mid n$ và $q \mid n$ có vẻ độc lập?
:::
