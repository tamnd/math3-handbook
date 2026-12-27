---
title: Hàm nhân tính
source: content/T1-elementary-number-theory/05-arithmetic-functions/02-arf-multiplicative.md
source_hash: "4995befc"
translator: agent
reviewed_by: ""
---

F1 đã chứng minh rằng $\varphi(mn) = \varphi(m) \varphi(n)$ khi $\gcd(m, n) = 1$ (@prop:pc-phi-multiplicative). Nhiều hàm số học có chung quy tắc này, và đó là lý do chúng dễ tính.

::: definition def:arf-multiplicative (Hàm nhân tính)
Một hàm số học $f$ là nhân tính nếu $f(1) = 1$ và
$$
f(mn) = f(m) f(n) \quad \text{whenever } \gcd(m, n) = 1 .
$$
Nó là nhân tính hoàn toàn nếu $f(1) = 1$ và $f(mn) = f(m) f(n)$ với mọi $m$ và $n$.
:::

::: lean def:arf-multiplicative
:::

Một hàm $f$ như vậy là một **hàm nhân tính**, hay một **hàm nhân tính hoàn toàn** trong trường hợp thứ hai. Điều kiện $f(1) = 1$ chỉ loại trừ hàm không: nếu $f(mn) = f(m) f(n)$ với $m, n$ nguyên tố cùng nhau và $f(n) \neq 0$ với một $n$ nào đó, thì $f(n) = f(n \cdot 1) = f(n) f(1)$ buộc $f(1) = 1$.

Cho $f$ nhân tính và $n = p_1^{a_1} \cdots p_r^{a_r}$ với các số nguyên tố phân biệt $p_i$. Các lũy thừa nguyên tố $p_i^{a_i}$ đôi một nguyên tố cùng nhau, nên
$$
f(n) = f(p_1^{a_1}) f(p_2^{a_2}) \cdots f(p_r^{a_r}) .
$$
Vậy một hàm nhân tính được xác định bởi các giá trị của nó tại các lũy thừa nguyên tố, và mọi cách chọn các giá trị này đều cho một hàm như vậy. Một hàm nhân tính hoàn toàn được xác định bởi các giá trị của nó tại các số nguyên tố, vì khi đó $f(p^a) = f(p)^a$.

Các ví dụ cho đến giờ được xếp như sau.

- Nhân tính hoàn toàn: $\mathbf{1}$, $\mathrm{id}$, các lũy thừa $n^k$, $\varepsilon$ và $\lambda$. Với $\lambda$, điều này đúng vì $\Omega(mn) = \Omega(m) + \Omega(n)$ với mọi $m$ và $n$.
- Nhân tính nhưng không hoàn toàn: $\varphi$ và $\mu$, và các hàm $\tau$ và $\sigma_k$ (theo @prop:arf-tau-sigma-formulas ở dưới). Với $\mu$, một tích $mn$ của các số nguyên tố cùng nhau không có ước chính phương cũng không có ước chính phương, với $\omega(mn) = \omega(m) + \omega(n)$, và nếu $m$ hoặc $n$ có ước chính phương lớn hơn 1, thì $mn$ cũng vậy.
- Không nhân tính: $\omega$, $\Omega$ và $\Lambda$, cả ba đều bằng 0 tại 1.

::: pitfall pit:arf-coprime-needed (Quy tắc cần các thừa số nguyên tố cùng nhau)
Với một hàm nhân tính, $f(mn) = f(m) f(n)$ có thể sai khi $m$ và $n$ có chung một số nguyên tố. Chẳng hạn $\tau(4) = 3$, trong khi $\tau(2) \tau(2) = 4$; và $\varphi(4) = 2 \neq \varphi(2)^2$. Luôn tách $n$ thành các lũy thừa nguyên tố của nó trước khi nhân.
:::

## Tổng trên các ước

Định lý tiếp theo tạo ra các hàm nhân tính mới từ các hàm cũ. Nó dựa trên một sự kiện về các ước.

::: lemma lem:arf-divisor-split (Ước của một tích)
Cho $\gcd(m, n) = 1$. Mỗi ước dương $d$ của $mn$ viết được theo đúng một cách dưới dạng $d = d_1 d_2$ với $d_1 \mid m$ và $d_2 \mid n$. Hơn nữa, $\gcd(d_1, d_2) = 1$.
:::

::: proof
Các số nguyên tố của $m$ và của $n$ khác nhau. Theo @prop:pc-divisors, một ước $d$ của $mn$ là một tích các lũy thừa của các số nguyên tố này, với số mũ không vượt quá số mũ trong $mn$. Gọi $d_1$ là tích các lũy thừa của các số nguyên tố của $m$, và $d_2$ là tích các lũy thừa của các số nguyên tố của $n$. Khi đó $d_1 \mid m$, $d_2 \mid n$ và $d = d_1 d_2$. Mỗi phân tích $d = d_1 d_2$ loại này phải chia các số nguyên tố theo cách này, nên nó là duy nhất. Hai thừa số không có số nguyên tố chung.
:::

::: theorem thm:arf-multiplicative-sum (Tổng trên các ước vẫn nhân tính)
Nếu $f$ nhân tính, thì hàm sau cũng nhân tính:
$$
F(n) = \sum_{d \mid n} f(d) .
$$
:::

::: proof
Trước hết, $F(1) = f(1) = 1$. Cho $\gcd(m, n) = 1$. Theo @lem:arf-divisor-split, khi $d$ chạy qua các ước của $mn$, cặp $(d_1, d_2)$ chạy qua mọi cặp gồm một ước của $m$ và một ước của $n$, mỗi cặp một lần. Vì $d_1$ và $d_2$ nguyên tố cùng nhau, $f(d) = f(d_1) f(d_2)$. Vậy
$$
F(mn) = \sum_{d_1 \mid m} \sum_{d_2 \mid n} f(d_1) f(d_2) = \Big( \sum_{d_1 \mid m} f(d_1) \Big) \Big( \sum_{d_2 \mid n} f(d_2) \Big) = F(m) F(n) .
$$
:::

::: lean thm:arf-multiplicative-sum
:::

Với $f = \mathbf{1}$, định lý cho thấy $\tau$ nhân tính, và với $f(n) = n^k$, nó cho thấy điều tương tự với $\sigma_k$. Các giá trị tại lũy thừa nguyên tố dễ tìm: các ước của $p^a$ là $1, p, \dots, p^a$.

::: proposition prop:arf-tau-sigma-formulas (Công thức cho tau và sigma)
Cho $n = p_1^{a_1} \cdots p_r^{a_r}$ với các số nguyên tố phân biệt $p_i$. Khi đó
$$
\tau(n) = \prod_{i=1}^{r} (a_i + 1), \qquad \sigma(n) = \prod_{i=1}^{r} \frac{p_i^{a_i + 1} - 1}{p_i - 1}, \qquad \sigma_k(n) = \prod_{i=1}^{r} \frac{p_i^{k(a_i + 1)} - 1}{p_i^k - 1} \quad (k \geq 1).
$$
:::

::: proof
Theo @thm:arf-multiplicative-sum, mỗi hàm đều nhân tính, nên chỉ cần xét $n = p^a$. Các ước của nó là $p^j$ với $0 \leq j \leq a$. Có $a + 1$ ước như vậy, và tổng các lũy thừa bậc $k$ của chúng là tổng cấp số nhân $1 + p^k + \dots + p^{ka} = (p^{k(a+1)} - 1)/(p^k - 1)$.
:::

::: lean prop:arf-tau-sigma-formulas
:::

@fig:arf-divisor-lattice cho thấy vì sao tổng phân tích được thành tích. Các ước của $72 = 2^3 \cdot 3^2$ tạo thành một lưới, mỗi hàng ứng với một lũy thừa của 3. Mỗi hàng là một lũy thừa của 3 nhân với hàng $1, 2, 4, 8$, nên tổng các hàng là $15$, $45$ và $135$, và $\sigma(72) = 15 \cdot (1 + 3 + 9) = 195$.

::: figure fig:arf-divisor-lattice {fig=t1-arf-divisor-lattice width=0.7}
12 ước của $72 = 2^3 \cdot 3^2$. Ước $2^i 3^j$ nằm ở cột $i$ và hàng $j$; một bước sang phải nhân với 2, một bước lên trên nhân với 3. Tổng các hàng là $15$, $3 \cdot 15$ và $9 \cdot 15$, nên $\sigma(72) = 15 \cdot 13 = 195$ và $\tau(72) = 4 \cdot 3 = 12$.
:::

Cùng lập luận này cho công thức của F1 cho $\varphi$, và hơn thế. Áp dụng @thm:arf-multiplicative-sum cho chính $\varphi$: hàm $n \mapsto \sum_{d \mid n} \varphi(d)$ nhân tính, và tại $p^a$ nó bằng $1 + (p - 1) + (p^2 - p) + \dots + (p^a - p^{a-1}) = p^a$. Đây là một chứng minh thứ hai của @thm:ord-sum-phi.

## Lập bảng giá trị

Các quy tắc trên gợi ý một cách lập bảng $\varphi$, $\mu$, $\tau$ và $\sigma$ đến $N$ mà không cần phân tích ra thừa số. Sàng tuyến tính tìm ước nguyên tố nhỏ nhất $\ell(m)$ của mỗi $m \leq N$. Nó viết mỗi hợp số $m$ đúng một lần, dưới dạng $m = ip$ với $p = \ell(m)$. Khi $p$ không chia hết $i$, các thừa số $i$ và $p$ nguyên tố cùng nhau, và các giá trị nhân với nhau. Khi $p$ chia hết $i$, chỉ lũy thừa của $p$ tăng lên, và sàng lưu lũy thừa này cho mỗi $m$.

::: algorithm alg:arf-sieve (Sàng tuyến tính cho các hàm số học)
1. cho $N$; đặt $\ell(m) = 0$ với $2 \leq m \leq N$, danh sách số nguyên tố rỗng, và các giá trị tại 1 bằng 1
2. với $i = 2, 3, \dots, N$
3. | nếu $\ell(i) = 0$, thì $i$ là số nguyên tố: đặt $\ell(i) = i$, thêm $i$ vào danh sách, và đặt các giá trị tại $i$
4. | với mỗi số nguyên tố $p$ trong danh sách với $p \leq \ell(i)$ và $ip \leq N$
5. | | đặt $\ell(ip) = p$
6. | | nếu $p = \ell(i)$, tính các giá trị tại $ip$ từ các giá trị tại $i$, với số mũ của $p$ tăng thêm một
7. | | ngược lại, nhân mỗi giá trị tại $i$ với giá trị tại $p$
:::

Ở bước 6, viết $i = p^a r$ với $p \nmid r$. Khi đó $\varphi(ip) = p \varphi(i)$, $\mu(ip) = 0$, $\tau(ip) = \tau(i) (a + 2)/(a + 1)$ và $\sigma(ip) = p \sigma(i) + \sigma(r)$. Quy tắc cuối đúng vì $\sigma(p^{a+1}) = p \sigma(p^a) + 1$. Mỗi $m \leq N$ được đi tới đúng một lần, nên sàng cần khoảng $N$ bước. Gói `arith` cài đặt nó; các phép kiểm thử của nó so sánh bảng với các phép đếm trực tiếp đến 2000.

```go file=examples/T1/arith/sieve.go region=sieve
    for i := 2; i <= n; i++ {
        if t.LP[i] == 0 { // i is prime
            t.LP[i], primes = i, append(primes, i)
            t.Phi[i], t.Mu[i], t.Tau[i], t.Sigma[i] = int64(i-1), -1, 2, int64(i+1)
            exp[i], pw[i] = 1, int64(i)
        }
        for _, p := range primes {
            m := i * p
            if p > t.LP[i] || m > n {
                break
            }
            t.LP[m] = p
            if p == t.LP[i] { // p already divides i
                exp[m], pw[m] = exp[i]+1, pw[i]*int64(p)
                t.Phi[m] = t.Phi[i] * int64(p)
                t.Mu[m] = 0
                t.Tau[m] = t.Tau[i] / int64(exp[i]+1) * int64(exp[i]+2)
                t.Sigma[m] = t.Sigma[i]*int64(p) + t.Sigma[i/int(pw[i])]
            } else { // gcd(i, p) = 1: multiply the values
                exp[m], pw[m] = 1, int64(p)
                t.Phi[m] = t.Phi[i] * int64(p-1)
                t.Mu[m] = -t.Mu[i]
                t.Tau[m] = t.Tau[i] * 2
                t.Sigma[m] = t.Sigma[i] * int64(p+1)
            }
        }
    }
```

::: check chk:arf-multiplicative
1. Hãy tính $\tau(1000)$, $\sigma(1000)$ và $\sigma_2(12)$ bằng @prop:arf-tau-sigma-formulas.
2. $f(n) = 2^{\omega(n)}$ có nhân tính không? Nó có nhân tính hoàn toàn không?
3. Hãy chứng minh rằng $\sum_{d \mid n} \mu(d)^2 = 2^{\omega(n)}$.
:::
