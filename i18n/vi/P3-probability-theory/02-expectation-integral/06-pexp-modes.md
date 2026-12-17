---
title: Các kiểu hội tụ
source: content/P3-probability-theory/02-expectation-integral/06-pexp-modes.md
source_hash: "29c01619"
translator: agent
reviewed_by: ""
---

P1 đã so sánh ba kiểu hội tụ: [[almost-sure-convergence]], [[convergence-in-probability]] và [[convergence-in-distribution]]. Có tích phân, ta thêm được kiểu thứ tư, hội tụ theo trung bình, và hoàn thiện sơ đồ. Một mô phỏng bốn dãy cho thấy từng kiểu hội tụ và từng trường hợp không hội tụ.

::: example ex:pexp-four-sequences (Bốn dãy trên nhiều đường đi)
Chương trình mô phỏng $20\,000$ đường đi của mỗi dãy trong bốn dãy, với các hạt giống từ $20$ đến $23$:

- các gai $X_n = n \, \mathbf{1}\{U < 1/n\}$, với giới hạn $0$;
- dãy máy chữ của P1 (@ex:lln-typewriter), đánh chỉ số từ $n = 1$: với $n = 2^k + j$, trong đó $0 \le j < 2^k$, $X_n$ là hàm chỉ thị của $[j 2^{-k}, (j + 1) 2^{-k})$, với giới hạn $0$;
- các biến chỉ thị độc lập với $\mathbb{P}(X_n = 1) = 1/n$, với giới hạn $0$;
- phép lật của P1 (@ex:lln-flip): $X_n = 1 - X$ với một đồng xu cân đối $X \in \{0, 1\}$, với giới hạn $X$.

Với mỗi $n$, chương trình báo cáo tỉ lệ các đường đi có $|X_n - X| > \frac12$, trung bình mẫu của $|X_n - X|$, và tỉ lệ các đường đi có $|X_k - X| \le \frac12$ với mọi $k$ từ $n$ đến $4n$.

| dãy | $n$ | $\mathbb{P}(\lvert X_n - X\rvert > \frac12)$ | $\mathbb{E}\lvert X_n - X\rvert$ | ổn định trên $[n, 4n]$ |
| --- | --- | --- | --- | --- |
| gai | $16$ | $0.0652$ | $1.0432$ | $0.9348$ |
| gai | $256$ | $0.0037$ | $0.9600$ | $0.9962$ |
| máy chữ | $16$ | $0.0646$ | $0.0646$ | $0$ |
| máy chữ | $256$ | $0.0040$ | $0.0040$ | $0$ |
| độc lập | $16$ | $0.0622$ | $0.0622$ | $0.2312$ |
| độc lập | $256$ | $0.0039$ | $0.0039$ | $0.2503$ |
| phép lật | $16$ | $1$ | $1$ | $0$ |
| phép lật | $256$ | $1$ | $1$ | $0$ |

Các gai hội tụ theo xác suất và hầu chắc chắn, nhưng khoảng cách trung bình của chúng vẫn gần $1$. Dãy máy chữ và các biến chỉ thị độc lập hội tụ theo xác suất và theo trung bình, nhưng chúng không ổn định. Phép lật hoàn toàn không hội tụ theo xác suất.
:::

## Hội tụ theo trung bình

::: definition def:pexp-convergence-mean (Hội tụ theo trung bình)
Cho $p \ge 1$, và cho $X_1, X_2, \ldots$ và $X$ là các biến ngẫu nhiên trên cùng một không gian xác suất, có mômen bậc $p$ hữu hạn. Khi đó $X_n \to X$ trong $L^p$, hay theo trung bình bậc $p$, khi
$$ \mathbb{E}|X_n - X|^p \to 0 . $$
Với $p = 1$, đây là **hội tụ theo trung bình**, và với $p = 2$, đây là hội tụ theo trung bình bình phương.
:::

Theo ngôn ngữ của N6, đây là sự hội tụ theo chuẩn của không gian $L^p$ của không gian xác suất. Trên một không gian xác suất, các kiểu hội tụ này có thứ tự: theo bất đẳng thức Lyapunov (@prop:pexp-lyapunov), hội tụ trong $L^p$ kéo theo hội tụ trong $L^q$ với mọi $q < p$.

Bốn kiểu hội tụ gặp nhau trong một sơ đồ. @fig:pexp-modes vẽ sơ đồ đó, cùng với điều kiện cho mỗi chiều ngược lại và phản ví dụ cho thấy điều kiện ấy là cần.

::: figure fig:pexp-modes {fig=p3-pexp-modes width=1.0}
Các kiểu hội tụ. Mỗi mũi tên liền là một phép kéo theo của @thm:pexp-modes. Ghi chú cạnh mũi tên cho biết khi nào có thể đảo ngược mũi tên, và nêu tên dãy trong @ex:pexp-four-sequences cho thấy mũi tên ngược không đúng trong trường hợp tổng quát. Các mũi tên nét đứt giữa hội tụ hầu chắc chắn và hội tụ trong $L^p$ không đúng theo cả hai chiều.
:::

::: theorem thm:pexp-modes (Các kiểu hội tụ)
Cho $X_1, X_2, \ldots$ và $X$ là các biến ngẫu nhiên trên cùng một không gian xác suất, và cho $p \ge 1$.

1. Nếu $X_n \to X$ hầu chắc chắn thì $X_n \to X$ theo xác suất.
2. Nếu $X_n \to X$ trong $L^p$ thì $X_n \to X$ theo xác suất.
3. Nếu $X_n \to X$ theo xác suất thì $X_n \to X$ theo phân phối.
4. Nếu $X_n \to X$ theo xác suất thì có một dãy con hội tụ hầu chắc chắn.
5. Nếu $X_n \to X$ theo xác suất và $(|X_n|^p)$ khả tích đều thì $X_n \to X$ trong $L^p$.
6. Nếu $X_n \to c$ theo phân phối với một hằng số $c$ thì $X_n \to c$ theo xác suất.

Ngoài ra không có phép kéo theo nào khác đúng trong trường hợp tổng quát. Các gai hội tụ hầu chắc chắn nhưng không hội tụ trong $L^1$; dãy máy chữ hội tụ trong mọi $L^p$ nhưng không hội tụ hầu chắc chắn; phép lật hội tụ theo phân phối nhưng không hội tụ theo xác suất.
:::

::: proof
Phần 1 là @prop:as-implies-probability của P1, và phần 3 là @prop:lln-probability-implies-distribution. Với phần 2, bất đẳng thức Markov áp dụng cho $|X_n - X|^p$ cho
$$ \mathbb{P}(|X_n - X| > \varepsilon) \le \frac{\mathbb{E}|X_n - X|^p}{\varepsilon^p} \to 0 . $$
Phần 4 là @prop:pexp-subsequence dưới đây.

Với phần 5, trước hết xét $p = 1$: đây là định lý Vitali (@thm:pexp-vitali). Với $p > 1$, đặt $Y_n = |X_n - X|^p$. Khi đó $Y_n \to 0$ theo xác suất. Dọc theo một dãy con, $X_{n_k} \to X$ hầu chắc chắn, nên $|X|^p$ khả tích theo bổ đề Fatou, như trong chứng minh của @thm:pexp-vitali. Vì $Y_n \le 2^{p - 1}(|X_n|^p + |X|^p)$ do tính lồi của $x \mapsto x^p$, họ $(Y_n)$ khả tích đều theo phần 2 của @prop:pexp-ui-forms. Định lý Vitali cho $\mathbb{E}[Y_n] \to 0$.

Với phần 6, lấy $\varepsilon > 0$. Hàm phân phối của hằng số $c$ liên tục tại $c - \varepsilon$ và tại $c + \varepsilon$, nên
$$ \mathbb{P}(|X_n - c| > \varepsilon) \le F_n(c - \varepsilon) + 1 - F_n(c + \varepsilon) \to 0 + 1 - 1 = 0 . $$

Các phản ví dụ: các gai có $\mathbb{E}|X_n| = 1$, và chúng tiến tới $0$ hầu chắc chắn. Với dãy máy chữ, $\mathbb{E}|X_n|^p = 2^{-k} \to 0$, và mỗi điểm bị chạm đúng một lần trong mỗi khối $2^k \le n < 2^{k + 1}$, nên $X_n(\omega)$ không hội tụ với bất kỳ $\omega$ nào. Phép lật có $|X_n - X| = 1$ và $X_n$ có cùng phân phối với $X$.
:::

@fig:pexp-typewriter vẽ dãy máy chữ thành một hình của không gian mẫu theo $n$. Đường nét đứt là một điểm mẫu $\omega$, và nó gặp một thanh trong mỗi khối.

::: figure fig:pexp-typewriter {fig=p3-pexp-typewriter width=1.0}
Dãy máy chữ với $n = 1, \ldots, 63$. Cột $n$ là khoảng các $\omega$ mà tại đó $X_n = 1$, có độ dài $2^{-k}$ khi $2^k \le n < 2^{k + 1}$. Các khoảng quét qua $[0, 1)$ một lần trong mỗi khối. Điểm $\omega = 0.3$ (nét đứt) bị chạm một lần trong mỗi khối trong sáu khối, tại các chấm, nên $X_n(0.3) = 1$ với vô hạn $n$.
:::

Mô phỏng của @ex:pexp-four-sequences làm theo thuật toán dưới đây. Nó cần cả đường đi, không chỉ phân phối của mỗi $X_n$, vì hội tụ hầu chắc chắn là một tính chất của đường đi.

::: algorithm alg:pexp-modes (Mô phỏng các kiểu hội tụ)
Đầu vào: một cách rút một đường đi $n \mapsto X_n(\omega)$ cùng giới hạn $X(\omega)$ của nó, một chỉ số $n$, một số $m$ các đường đi và một dung sai $\varepsilon$.

1. Đặt ba bộ đếm far, mean và settled bằng $0$.
2. Lặp lại $m$ lần: rút một đường đi. Đặt $d = |X_n(\omega) - X(\omega)|$. Cộng $d$ vào mean, và cộng $1$ vào far nếu $d > \varepsilon$. Cộng $1$ vào settled nếu $|X_k(\omega) - X(\omega)| \le \varepsilon$ với mọi $k$ từ $n$ đến $4n$.
3. Trả về far$/m$, mean$/m$ và settled$/m$, lần lượt là các ước lượng của $\mathbb{P}(|X_n - X| > \varepsilon)$, của $\mathbb{E}|X_n - X|$ và của xác suất để đường đi luôn ở gần giới hạn trên $[n, 4n]$.
:::

```go file=examples/P3/integrability/integrability.go region=modes
var st ModeStats
for range m {
    x := md.Path(rng)
    lim := 0.0
    if md.Name == "flip" {
        lim = 1 - x(1) // the coin x itself
    }
    d := math.Abs(x(n) - lim)
    st.Mean += d
    if d > eps {
        st.Far++
    }
    settled := true
    for k := n; k <= 4*n && settled; k++ {
        settled = math.Abs(x(k)-lim) <= eps
    }
    if settled {
        st.Settled++
    }
}
fm := float64(m)
return ModeStats{st.Far / fm, st.Mean / fm, st.Settled / fm}
```

Cột “ổn định” cần được đọc cẩn thận. Một cửa sổ $[n, 4n]$ là hữu hạn, còn hội tụ hầu chắc chắn nói về mọi $k \ge n$. Với các biến chỉ thị độc lập, xác suất để không có $X_k$ nào với $n \le k \le 4n$ bằng $1$ là
$$ \prod_{k = n}^{4n} \Big(1 - \frac1k\Big) = \frac{n - 1}{4n} , $$
theo một tích thu gọn, bằng $0.2344$ khi $n = 16$ và $0.2490$ khi $n = 256$, gần các giá trị mô phỏng. Trên cửa sổ $[n, N]$, tích này bằng $(n - 1)/N$, tiến tới $0$ khi $N \to \infty$. Vậy hầu hết mọi đường đi đều có một giá trị $1$ sau mỗi chỉ số, và dãy không hội tụ hầu chắc chắn. Chương 3 chứng minh điều này bằng bổ đề thứ hai của Borel và Cantelli.

## Dãy con

Hội tụ theo xác suất không kéo theo hội tụ hầu chắc chắn, nhưng kéo theo hội tụ hầu chắc chắn dọc theo một dãy con. Chứng minh chọn dãy con tiến nhanh đến mức áp dụng được bổ đề thứ nhất của Borel và Cantelli (N6, @prop:mct-borel-cantelli). N6 chứng minh cùng kết quả này cho hội tụ theo độ đo (@prop:lsp-riesz-subsequence).

::: proposition prop:pexp-subsequence (Có một dãy con hội tụ hầu chắc chắn)
1. Nếu $X_n \to X$ theo xác suất thì có các chỉ số $n_1 < n_2 < \cdots$ với $X_{n_k} \to X$ hầu chắc chắn.
2. $X_n \to X$ theo xác suất khi và chỉ khi mỗi dãy con của $(X_n)$ lại có một dãy con hội tụ hầu chắc chắn về $X$.
:::

::: proof
1. Chọn $n_k > n_{k - 1}$ với $\mathbb{P}(|X_{n_k} - X| > 2^{-k}) < 2^{-k}$. Tổng các xác suất này hữu hạn, nên theo bổ đề Borel và Cantelli, hầu chắc chắn chỉ có hữu hạn biến cố trong số đó xảy ra. Trên biến cố có xác suất $1$ này, $|X_{n_k} - X| \le 2^{-k}$ với mọi $k$ đủ lớn, nên $X_{n_k} \to X$.

2. Nếu $X_n \to X$ theo xác suất thì mọi dãy con cũng vậy, và phần 1 áp dụng được cho dãy con đó. Ngược lại, giả sử $X_n$ không tiến tới $X$ theo xác suất. Khi đó có $\varepsilon > 0$, $\eta > 0$ và một dãy con với $\mathbb{P}(|X_{n_j} - X| > \varepsilon) \ge \eta$ với mọi $j$. Một dãy con của dãy con này hội tụ hầu chắc chắn, do đó hội tụ theo xác suất theo phần 1 của @thm:pexp-modes, và điều này mâu thuẫn với chặn $\eta$.
:::

Với dãy máy chữ, dãy con $n_k = 2^k$ cho các khoảng $[0, 2^{-k})$, và $X_{2^k}(\omega) = 0$ ngay khi $2^{-k} \le \omega$. Vậy $X_{2^k} \to 0$ tại mọi $\omega > 0$.

Phần 2 là một tính chất mà mọi sự hội tụ trong một không gian mêtric đều có: một dãy hội tụ về $x$ nếu mỗi dãy con của nó lại có một dãy con hội tụ về $x$. Thật ra hội tụ theo xác suất đến từ một khoảng cách.

::: proposition prop:pexp-metric-probability (Một khoảng cách cho hội tụ theo xác suất)
Với các biến ngẫu nhiên $X$ và $Y$, đặt $d(X, Y) = \mathbb{E}\big[\min(|X - Y|, 1)\big]$. Khi đó $d$ là một khoảng cách trên tập các biến ngẫu nhiên, nếu ta đồng nhất các biến bằng nhau hầu chắc chắn, và $X_n \to X$ theo xác suất khi và chỉ khi $d(X_n, X) \to 0$.
:::

::: proof
Hàm $t \mapsto \min(t, 1)$ không giảm và nửa cộng tính trên $[0, \infty)$, nên $\min(|X - Z|, 1) \le \min(|X - Y|, 1) + \min(|Y - Z|, 1)$, và lấy kỳ vọng hai vế ta được bất đẳng thức tam giác. Nếu $d(X, Y) = 0$ thì $X = Y$ hầu chắc chắn. Với $0 < \varepsilon < 1$,
$$ \varepsilon \, \mathbb{P}(|X - Y| > \varepsilon) \le d(X, Y) \le \varepsilon + \mathbb{P}(|X - Y| > \varepsilon) . $$
Bất đẳng thức bên trái là bất đẳng thức Markov cho $\min(|X - Y|, 1)$, còn bất đẳng thức bên phải có được bằng cách tách kỳ vọng theo biến cố $\{|X - Y| > \varepsilon\}$. Cả hai chiều của sự tương đương được suy ra từ đó.
:::

Không có khoảng cách như vậy cho hội tụ hầu chắc chắn. Trong một không gian mêtric, một dãy hội tụ khi mỗi dãy con của nó lại có một dãy con với cùng giới hạn. Vậy theo phần 2 của @prop:pexp-subsequence, một khoảng cách như vậy sẽ làm dãy máy chữ hội tụ hầu chắc chắn về $0$. @exr:pexp-metric-probability yêu cầu bạn làm chi tiết điều này.

::: pitfall pit:pexp-flip (Hội tụ theo phân phối không nói về các giá trị)
Phép lật $X_n = 1 - X$ có cùng phân phối với $X$ với mọi $n$, nên nó hội tụ theo phân phối về $X$, và cũng về $1 - X$ và về mọi đồng xu cân đối khác trên bất kỳ không gian nào. Một giới hạn theo phân phối là một phân phối, không phải một biến ngẫu nhiên. Chỉ có phần 6 của @thm:pexp-modes đi theo chiều ngược lại, và chỉ khi giới hạn là một hằng số.
:::

::: check chk:pexp-modes
1. Cho $X_n = \sqrt{n} \, \mathbf{1}\{U < 1/n\}$. $X_n \to 0$ theo những kiểu nào trong bốn kiểu hội tụ? Hãy kiểm tra $L^1$ và $L^2$.
2. Với dãy máy chữ, $X_{2^k} \to 0$ tại mọi $\omega > 0$. Điều gì xảy ra tại $\omega = 0$? Hãy tìm một dãy con tiến tới $0$ tại mọi $\omega \in [0, 1)$.
3. Hãy tính $d(X_n, 0)$ cho các gai, với $d$ từ @prop:pexp-metric-probability.
:::
