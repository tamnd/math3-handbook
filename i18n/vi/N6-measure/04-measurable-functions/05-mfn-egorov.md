---
title: Định lý Egorov
source: content/N6-measure/04-measurable-functions/05-mfn-egorov.md
source_hash: "e0e190c5"
translator: agent
reviewed_by: ""
---

Hội tụ từng điểm thì yếu, còn [[uniform-convergence|hội tụ đều]] (@def:uniform-convergence) thì mạnh. Định lý Egorov nói rằng trên một tập có độ đo hữu hạn, khoảng cách giữa hai loại này là nhỏ: một dãy hội tụ từng điểm sẽ hội tụ đều khi ta bỏ đi một tập có độ đo nhỏ.

## Một trường hợp cụ thể

Cho $f_n(x) = x^n$ trên $[0, 1]$. Tại mỗi $x < 1$, $f_n(x) \to 0$, và $f_n(1) = 1$. Sự hội tụ trên $[0, 1)$ không đều: với mỗi $n$, điểm $x = 2^{-1/n}$ có $f_n(x) = \frac12$. Các điểm xấu dồn về phía $1$.

Bỏ đi một khoảng ngắn gần $1$. Trên $[0, 1 - \delta]$,
$$ \sup_{0 \le x \le 1 - \delta} |f_n(x)| = (1 - \delta)^n \to 0 , $$
nên sự hội tụ ở đó là đều. Tập $(1 - \delta, 1]$ mà ta đã bỏ có độ dài $\delta$, nhỏ tùy ý. @fig:mfn-egorov minh họa điều này.

::: figure fig:mfn-egorov {fig=n6-mfn-egorov width=0.8}
Các hàm $x^n$ trên $[0, 1]$ với $n = 1, 2, 4, 8, 16, 32$. Các chấm đánh dấu các giá trị $0.9^n$ tại $x = 0.9$. Bên ngoài khoảng tô bóng $(0.9, 1]$, mỗi hàm không vượt quá $0.9^n$, nên với $n \ge 22$ nó nằm dưới đường nét đứt ở độ cao $0.1$.
:::

Ta không thể bỏ đi một tập không thay vào đó. Ngoài bất kỳ tập không $Z$ nào, vẫn còn các điểm của $(1 - \delta, 1)$ với mỗi $\delta > 0$. Vậy $\sup_{x \notin Z, x < 1} x^n = 1$ với mỗi $n$, và sự hội tụ ở đó không đều.

## Định lý

::: definition def:mfn-almost-uniform (Hội tụ hầu đều)
Cho $(X, \mathcal{A}, \mu)$ là một không gian độ đo. Các hàm $f_n$ hội tụ hầu đều tới $f$ nếu với mỗi $\varepsilon > 0$ có một tập $E \in \mathcal{A}$ với $\mu(E) < \varepsilon$ sao cho $f_n \to f$ đều trên $X \setminus E$. Đây là **hội tụ hầu đều**.
:::

Hội tụ hầu đều kéo theo hội tụ h.k.n. Lấy các tập $E_k$ với $\mu(E_k) < 1/k$ mà ngoài chúng $f_n \to f$ đều. Khi đó $f_n \to f$ tại mỗi điểm ngoài $Z = \bigcap_k E_k$, và $\mu(Z) = 0$. Định lý Egorov cho chiều ngược lại trên một không gian có độ đo hữu hạn.

::: theorem thm:mfn-egorov (Egorov)
Cho $(X, \mathcal{A}, \mu)$ là một không gian độ đo với $\mu(X) < \infty$. Cho $f_n$ và $f$ là các hàm thực đo được trên $X$ với $f_n \to f$ hầu khắp nơi. Khi đó $f_n \to f$ hầu đều.
:::

::: proof
Với các số nguyên $k, N \ge 1$ đặt
$$ E_{k, N} = \bigcup_{n \ge N} \big\{ |f_n - f| \ge 1/k \big\} , $$
là tập các điểm mà tại đó có một $f_n$ với $n \ge N$ vẫn cách $f$ ít nhất $1/k$. Các tập này đo được và, với $k$ cố định, giảm theo $N$. Một điểm nằm trong tất cả chúng có $|f_n(x) - f(x)| \ge 1/k$ với vô hạn $n$, nên $f_n(x) \not\to f(x)$. Vậy $\bigcap_N E_{k, N}$ nằm trong một tập không. Vì $\mu(X) < \infty$, @thm:salg-continuity cho $\mu(E_{k, N}) \to 0$ khi $N \to \infty$.

Cố định $\varepsilon > 0$. Với mỗi $k$ chọn $N_k$ với $\mu(E_{k, N_k}) < \varepsilon 2^{-k}$, và đặt $E = \bigcup_k E_{k, N_k}$. Khi đó $\mu(E) < \sum_k \varepsilon 2^{-k} = \varepsilon$. Một điểm $x \notin E$ nằm ngoài mỗi $E_{k, N_k}$, nên $|f_n(x) - f(x)| < 1/k$ với mọi $n \ge N_k$. Cận này không phụ thuộc vào $x$, nên $f_n \to f$ đều trên $X \setminus E$.
:::

Với $x^n$, các tập trong chứng minh là tường minh: $x^n \ge 1/k$ với một $n \ge N$ nào đó đúng khi $x^N \ge 1/k$, nên $E_{k, N} = [k^{-1/N}, 1]$.

## Tính các tập xấu

Độ đo $\mu(E_{k, N})$ là thứ chứng minh cần. Gói `examples/N6/simple` ước lượng nó trên một lưới gồm $M$ ô, mỗi ô có độ đo $1/M$.

::: algorithm alg:mfn-egorov (Tập mà trên đó một dãy vẫn còn xa giới hạn của nó)
1. cho $f_k$ và $f$ tại các trung điểm $x_1, \dots, x_M$ của $M$ ô của $[0, 1]$, một dung sai $\varepsilon$ và các chỉ số $N \le K$
2. đếm các điểm $x_i$ có $|f_k(x_i) - f(x_i)| \ge \varepsilon$ với một $k$ nào đó thỏa $N \le k \le K$
3. trả về số đếm chia cho $M$
:::

```go file=examples/N6/simple/simple.go region=slow
bad := 0
for _, x := range Midpoints(m) {
    for k := n; k <= kmax; k++ {
        if math.Abs(fk(k, x)-f(x)) >= eps {
            bad++
            break
        }
    }
}
return float64(bad) / float64(m)
```

Với $f_k(x) = x^k$, $\varepsilon = 0.1$ và $M = 100\,000$, nó trả về $0.9$, $0.206$ và $0.023$ với $N = 1$, $10$ và $100$. Các số này khớp với $1 - 0.1^{1/N}$ tới ba chữ số.

## Độ đo vô hạn

Định lý cần $\mu(X) < \infty$. Trên $\mathbb{R}$ với độ đo Lebesgue, cho $f_n = \mathbf{1}_{[n, n + 1]}$, cái bướu trượt của @fig:mfn-sliding-bump. Tại mỗi $x$, $f_n(x) = 0$ khi $n > x$, nên $f_n \to 0$ khắp nơi. Cho $E$ là một tập đo được bất kỳ với $m(E) < 1$. Khi đó $[n, n + 1] \not\subseteq E$ với mỗi $n$, nên có một $x \notin E$ với $f_n(x) = 1$. Sự hội tụ ngoài $E$ không đều. Trong chứng minh, mọi tập $E_{1, N} = [N, \infty)$ đều có độ đo vô hạn.

::: figure fig:mfn-sliding-bump {fig=n6-mfn-sliding-bump width=0.85}
Các bướu $f_n = \mathbf{1}_{[n, n + 1]}$ với $n = 0, 1, 2, 3, 4$, mỗi bướu một màu. Mọi bướu đều có độ cao $1$, nhưng tại một $x$ cố định ta có $f_n(x) = 0$ ngay khi $n > x$.
:::

::: check chk:mfn-egorov
1. Với $f_n(x) = x^n$ trên $[0, 1]$, tìm $N$ sao cho $x^n < 0.01$ với mọi $n \ge N$ và $x \le 0.95$.
2. Cho $f_n = n \mathbf{1}_{(0, 1/n)}$ trên $[0, 1]$. Chứng minh rằng $f_n \to 0$ khắp nơi, và tìm các tập $E$ có độ đo nhỏ mà ngoài chúng sự hội tụ là đều.
:::
