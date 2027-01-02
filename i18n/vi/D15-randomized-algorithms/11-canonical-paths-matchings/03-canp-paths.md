---
title: "Các đường chính tắc"
source: content/D15-randomized-algorithms/11-canonical-paths-matchings/03-canp-paths.md
source_hash: "9ec8483d"
translator: agent
reviewed_by: ""
---

Cho $P$ là một ma trận chuyển tối giản, khả nghịch trên một tập hữu hạn $S$ với phân phối dừng $\pi$ và các luồng $Q(x, y) = \pi(x) P(x, y)$. Một *bước chuyển* là một cặp có thứ tự $t = (z, z')$ gồm hai trạng thái khác nhau với $P(z, z') > 0$, và chúng ta viết $Q(t) = Q(z, z')$.

::: definition def:canp-canonical-path (Đường chính tắc) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, as a List of states with List.Nodup and a chain condition"}
Một hệ **đường chính tắc** cho $P$ cho, với mỗi cặp có thứ tự $(x, y)$ gồm hai trạng thái khác nhau, một dãy
$$
\Gamma_{xy} = (x = z_0, z_1, \dots, z_k = y)
$$
gồm các trạng thái đôi một khác nhau sao cho mỗi $(z_{i-1}, z_i)$ là một bước chuyển. Chúng ta viết $t \in \Gamma_{xy}$ nếu $t = (z_{i-1}, z_i)$ với một $i$ nào đó, và $|\Gamma_{xy}| = k$ là *độ dài* của đường. Chúng ta viết $\ell = \max_{x \ne y} |\Gamma_{xy}|$.
:::

Các trạng thái của một đường đôi một khác nhau, nên một đường dùng mỗi bước chuyển nhiều nhất một lần. Chúng ta viết $\Gamma_{xy}$ chứ không viết $\gamma_{xy}$ như một số sách, vì $\gamma$ là khe phổ.

::: definition def:canp-congestion (Độ tắc nghẽn của các đường chính tắc) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, as a Finset.sup over the transitions"}
**Độ tắc nghẽn** của các đường chính tắc $\Gamma$ là
$$
\rho = \max_{t} \frac{1}{Q(t)} \sum_{(x, y) \, : \, t \in \Gamma_{xy}} \pi(x) \pi(y) ,
$$
với giá trị lớn nhất lấy trên mọi bước chuyển $t$, và tổng lấy trên các cặp có thứ tự gồm hai trạng thái khác nhau mà đường của cặp đó dùng $t$.
:::

Hãy coi $\pi(x) \pi(y)$ là lượng hàng hóa mà $x$ gửi đến $y$, và coi $Q(t)$ là sức chứa của bước chuyển $t$. Khi đó $\rho$ là tỉ số xấu nhất giữa tải và sức chứa. @fig:canp-paths cho thấy tải trên một bước chuyển.

::: figure fig:canp-paths {fig=d15-canp-paths width=0.9}
Bốn đường chính tắc từ các trạng thái bên trái đến các trạng thái bên phải dùng cùng một bước chuyển $t = (z, z')$. Tải trên $t$ là tổng của $\pi(x) \pi(y)$ trên các cặp này, và độ tắc nghẽn so sánh tải đó với luồng $Q(t)$.
:::

::: theorem thm:canp-canonical-paths (Các đường chính tắc chặn khe phổ) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, from Finset.sum_mul_sq_le_sq_mul_sq and Finset.sum_comm"}
Cho $P$ tối giản và khả nghịch, và cho $\Gamma$ là một hệ đường chính tắc với độ tắc nghẽn $\rho$ và độ dài lớn nhất $\ell$. Khi đó
$$
\frac{1}{\gamma} \le \rho \, \ell .
$$
:::

Kế hoạch của chứng minh như sau. Chúng ta chặn $\operatorname{Var}_\pi(f)$ bởi $\rho \ell \, \mathcal{E}(f)$ với mọi $f$, rồi áp dụng @prop:canp-variational. Chúng ta viết mỗi hiệu $f(y) - f(x)$ thành một tổng các hiệu dọc theo đường $\Gamma_{xy}$, và chặn bình phương của nó bằng bất đẳng thức Cauchy-Schwarz. Sau đó chúng ta đổi thứ tự của hai tổng, để tổng trên các cặp đi qua mỗi bước chuyển xuất hiện.

::: proof
Với một bước chuyển $t = (z, z')$, đặt $df(t) = f(z') - f(z)$. Với $x \ne y$, các hiệu dọc theo $\Gamma_{xy}$ có tổng bằng $f(y) - f(x)$. Theo bất đẳng thức Cauchy-Schwarz cho $|\Gamma_{xy}|$ số hạng,
$$
\big(f(x) - f(y)\big)^2 = \Big(\sum_{t \in \Gamma_{xy}} df(t)\Big)^2
    \le |\Gamma_{xy}| \sum_{t \in \Gamma_{xy}} df(t)^2
    \le \ell \sum_{t \in \Gamma_{xy}} df(t)^2 .
$$
Chúng ta đặt điều này vào @eq:canp-variance, trong đó các cặp với $x = y$ cho $0$. Mỗi đường dùng một bước chuyển nhiều nhất một lần, nên chúng ta có thể đổi thứ tự của các tổng:
$$
\begin{aligned}
    2 \operatorname{Var}_\pi(f)
    &\le \ell \sum_{x \ne y} \pi(x) \pi(y) \sum_{t \in \Gamma_{xy}} df(t)^2
    = \ell \sum_{t} df(t)^2 \sum_{(x, y) \, : \, t \in \Gamma_{xy}} \pi(x) \pi(y) \\
    &\le \ell \rho \sum_{t} Q(t) \, df(t)^2
    \le \ell \rho \sum_{z, z' \in S} Q(z, z') \big(f(z) - f(z')\big)^2
    = 2 \ell \rho \, \mathcal{E}(f) .
\end{aligned}
$$
Bất đẳng thức thứ hai là định nghĩa của $\rho$. Bất đẳng thức thứ ba đúng vì tổng trên mọi cặp $(z, z')$ chứa tổng trên các bước chuyển, và các số hạng khác của nó không âm. Vậy $\mathcal{E}(f) / \operatorname{Var}_\pi(f) \ge 1/(\rho \ell)$ với mỗi $f$ không là hằng, và @prop:canp-variational cho $\gamma \ge 1/(\rho \ell)$.
:::

Nếu $P$ cũng lười thì @eq:canp-lazy-mixing biến định lý thành
$$
t_{\mathrm{mix}}(\varepsilon) \le \Big\lceil \rho \, \ell \, \ln \frac{1}{\varepsilon \, \pi_{\min}} \Big\rceil \qquad (0 < \varepsilon < \tfrac12) .
$$ {#eq:canp-paths-mixing}
Chứng minh chỉ dùng độ dài của mỗi đường đi qua $t$. Vậy cận vẫn đúng khi thay $\rho \ell$ bằng giá trị lớn nhất trên $t$ của $\frac{1}{Q(t)} \sum \pi(x) \pi(y) |\Gamma_{xy}|$, trong đó tổng lấy trên các cặp mà đường của cặp đó dùng $t$. Số này không quá $\rho \ell$, và định lý được phát biểu dưới dạng này trong [@jerrum2003, Theorem 5.2] và [@sinclair1992, Theorem 5]. Dạng với $\rho \ell$ là [@sinclair1992, Corollary 6].

::: example ex:canp-cube (Cận trên hình lập phương)
Lấy bước ngẫu nhiên lười trên $\{0, 1\}^d$: nó ở lại với xác suất $\frac12$, và nếu không thì nó lật một bit ngẫu nhiên. Vậy $\pi(x) = 2^{-d}$ và $Q(t) = 2^{-d} / (2d)$ với mỗi bước chuyển. Hãy dùng các lộ trình của @ex:canp-cube-loads. Mỗi bước chuyển mang $2^{d-1}$ lộ trình, mỗi lộ trình có trọng số $4^{-d}$, nên
$$
\rho = \frac{2^{d-1} \cdot 4^{-d}}{2^{-d} / (2d)} = d , \qquad \ell = d , \qquad \frac{1}{\gamma} \le d^2 .
$$
Giá trị thật là $\gamma = 1/d$ theo @prop:mixt-eigenvalues. Vậy ở đây phương pháp mất một thừa số $d$, và @eq:canp-paths-mixing với $\pi_{\min} = 2^{-d}$ cho $t_{\mathrm{mix}}(\varepsilon) \le \lceil d^2 (d \ln 2 + \ln(1/\varepsilon)) \rceil$, lớn hơn cận từ khe phổ thật một thừa số $d$. Sự mất mát đến từ bước Cauchy-Schwarz. Bước đó chặn bình phương của một tổng gồm $d$ hiệu bởi $d$ lần tổng các bình phương của chúng, và cận này chỉ chặt khi $d$ hiệu đó bằng nhau.
:::

Chương trình tính các độ tắc nghẽn một cách chính xác bằng các số hữu tỉ. Hàm `Congestion` của nó định lộ trình cho mọi cặp, cộng trọng số $\pi(x) \pi(y)$ vào mỗi bước chuyển của đường, và chia cho luồng.

```go file=examples/D15/matchings/paths.go region=congestion
// Congestion routes each pair (I, F) with I a state of c, F in targets and
// I != F along its canonical path, and returns the maximum over the
// transitions t of (1/Q(t)) sum pi(I)pi(F), the sum over the pairs whose
// path uses t, and the length of the longest path.
func (g *Graph) Congestion(c *Chain, targets []uint64, pathsFirst bool) Load {
    load := map[[2]uint64]*big.Rat{}
    var l Load
    for a, i := range c.States {
        for _, f := range targets {
            if f == i {
                continue
            }
            w := new(big.Rat).Mul(c.Pi[a], c.Pi[c.Index[f]])
            st := g.CanonicalPath(i, f, pathsFirst)
            if len(st) > l.Length {
                l.Length = len(st)
            }
            for _, s := range st {
                k := [2]uint64{s.From, s.To}
                if x, ok := load[k]; ok {
                    x.Add(x, w)
                } else {
                    load[k] = new(big.Rat).Set(w)
                }
            }
        }
    }
    l.Rho = new(big.Rat)
    for k, x := range load {
        r := new(big.Rat).Quo(x, c.Q(c.Index[k[0]], c.Index[k[1]]))
        if r.Cmp(l.Rho) > 0 {
            l.Rho, l.Worst = r, k
        }
    }
    return l
}
```

Đối số `targets` cho phép cùng một hàm chỉ định lộ trình đến một số trạng thái. @sec:canp-broder cần điều này.

## Các đường và độ dẫn

Các đường chính tắc cũng chặn độ dẫn (@def:mixt-conductance). Cho $0 < \pi(A) \le \frac12$. Mỗi đường từ một trạng thái $x \in A$ đến một trạng thái $y \notin A$ rời khỏi $A$ tại một bước chuyển nào đó từ $A$ sang $A^c$. Vậy
$$
\pi(A) \, \pi(A^c) \le \sum_{t \text{ từ } A \text{ sang } A^c} \ \sum_{(x, y) \, : \, t \in \Gamma_{xy}} \pi(x) \pi(y) \le \rho \, Q(A, A^c) ,
$$
và $\Phi(A) \ge \pi(A^c) / \rho \ge 1/(2\rho)$. Cùng với @thm:mixt-cheeger, điều này cho $\gamma \ge \Phi_*^2 / 2 \ge 1/(8 \rho^2)$. Cận này không phụ thuộc vào $\ell$. Nó yếu hơn @thm:canp-canonical-paths khi $\ell < 8 \rho$, và đây là trường hợp của mọi ví dụ của chúng ta. Sinclair đưa ra con đường qua độ dẫn này trước cận trực tiếp của ông [@sinclair1992, Theorem 3 and Corollary 4].

::: check chk:canp-paths

1. Chứng minh cần các trạng thái của một đường đôi một khác nhau. Bước nào dùng điều này?
2. Với hình lập phương và $d = 10$, hãy so sánh các cận $1/(\rho \ell)$ và $1/(8 \rho^2)$ với khe phổ thật.
:::
