---
title: Đỉnh cô lập và tính liên thông
source: content/D4-probabilistic-method/04-random-graphs/04-gnp-connectivity.md
source_hash: "52ac20d9"
translator: agent
reviewed_by: ""
---

Một đồ thị liên thông trên $n \ge 2$ đỉnh không có đỉnh cô lập, tức là không có đỉnh nào bậc 0. Chiều ngược lại nói chung sai, nhưng trong $G(n, p)$ gần $p = \ln n / n$ nó đúng whp.

## Mômen giai thừa

Một số đếm $X$ các biến cố hiếm thường dần tới một phân phối Poisson. Một cách chứng minh là so sánh các mômen giai thừa $\mathbb{E}[X^{\underline{r}}]$ với $\lambda^r$, tức các mômen giai thừa của phân phối Poisson với trung bình $\lambda$. Ở đây $X^{\underline{r}}$ đếm các bộ $r$ phần tử có thứ tự gồm các đối tượng phân biệt.

::: proposition prop:gnp-factorial-moments (Phương pháp mômen giai thừa) {lean="none: the method of moments for the Poisson law; the proof is long"}
Cho $\lambda > 0$, và cho $X_n$ là các biến ngẫu nhiên nhận giá trị trong $\{0, 1, 2, \dots\}$ và có các mômen hữu hạn. Nếu $\mathbb{E}[X_n^{\underline{r}}] \to \lambda^r$ với mọi số nguyên $r \ge 1$ thì $\mathbb{P}(X_n = k) \to e^{-\lambda} \lambda^k / k!$ với mọi $k \ge 0$.
:::

::: proof
Cố định $k \ge 0$ và một số nguyên $x \ge 0$. Với $t \ge 0$ đặt
$$ S_t(x) = \binom{x}{k} \sum_{j = 0}^{t} (-1)^j \binom{x - k}{j} , $$
với $S_t(x) = 0$ khi $x < k$. Nếu $x = k$ thì $S_t(x) = 1$. Nếu $x > k$ thì @lem:ie-partial-binomial với $m = x - k$ cho $S_t(x) = (-1)^t \binom{x}{k} \binom{x - k - 1}{t}$. Vậy $S_t(x) - \mathbf{1}[x = k]$ không âm khi $t$ chẵn và không dương khi $t$ lẻ, như trong @thm:bonferroni. Vì $\binom{x}{k} \binom{x - k}{j} = \binom{k + j}{k} \binom{x}{k + j}$ và $\binom{x}{r} = x^{\underline{r}} / r!$ nên
$$ S_t(x) = \sum_{j = 0}^{t} (-1)^j \binom{k + j}{k} \frac{x^{\underline{k + j}}}{(k + j)!} . $$
Thay $x = X_n$ và lấy kỳ vọng. Với $t$ chẵn,
$$ \mathbb{P}(X_n = k) \le \sum_{j = 0}^{t} (-1)^j \binom{k + j}{k} \frac{\mathbb{E}[X_n^{\underline{k + j}}]}{(k + j)!} \to \sum_{j = 0}^{t} (-1)^j \frac{\lambda^{k + j}}{k! \, j!} = \frac{\lambda^k}{k!} \sum_{j = 0}^{t} \frac{(-\lambda)^j}{j!} , $$
và với $t$ lẻ điều tương tự đúng với $\ge$. Cho $t \to \infty$ qua các giá trị chẵn và lẻ.
:::

## Đỉnh cô lập

::: theorem thm:gnp-isolated-poisson (Đỉnh cô lập) {lean="none: rests on prop:gnp-factorial-moments"}
Cho $c$ là một hằng số thực, cho $p = (\ln n + c)/n$, và gọi $X$ là số đỉnh cô lập của $G(n, p)$. Khi đó $\mathbb{E}[X^{\underline{r}}] \to e^{-cr}$ với mỗi $r \ge 1$, và $X$ hội tụ theo phân phối tới phân phối Poisson với trung bình $e^{-c}$. Nói riêng, $\mathbb{P}(X = 0) \to e^{-e^{-c}}$.
:::

::: proof
Cố định $r \ge 1$. Một bộ $r$ đỉnh phân biệt là cô lập khi không cặp nào trong $r(n - r) + \binom{r}{2} = rn - r(r + 1)/2$ cặp chạm tới nó là một cạnh. Vậy
$$ \mathbb{E}[X^{\underline{r}}] = n^{\underline{r}} \, (1 - p)^{rn - r(r + 1)/2} . $$ {#eq:gnp-isolated-moment}
Vì $\ln(1 - p) = -p + O(p^2)$ nên lôgarit của lũy thừa của $1 - p$ là
$$ -\Big( rn - \frac{r(r + 1)}{2} \Big) p + O(n p^2) = -r(\ln n + c) + O\Big( \frac{(\ln n)^2}{n} \Big) + O(p) = -r \ln n - rc + o(1) . $$
Vì $n^{\underline{r}} / n^r \to 1$ nên @eq:gnp-isolated-moment dần tới $e^{-cr}$, và @prop:gnp-factorial-moments với $\lambda = e^{-c}$ kết thúc chứng minh.
:::

@fig:gnp-isolated so sánh số đếm trong các mẫu với phân phối Poisson.

::: figure fig:gnp-isolated {fig=d4-gnp-isolated width=1}
Các đỉnh cô lập của $G(1000, (\ln n + c)/n)$ trong 1000 mẫu (hạt giống 2026), so với phân phối Poisson với trung bình $e^{-c}$ (các chấm). (a) $c = -1$: số đếm trung bình 2.70. (b) $c = 1$: số đếm trung bình 0.36.
:::

## Tính liên thông

::: theorem thm:gnp-connectivity (Tính liên thông của G(n, p)) {lean="none: rests on thm:gnp-isolated-poisson and a count of small components; the proof is long"}
Cho $c$ là một hằng số thực và $p = (\ln n + c)/n$. Khi đó
$$ \mathbb{P}(G(n, p) \text{ liên thông}) \to e^{-e^{-c}} . $$ {#eq:gnp-connectivity}
Nếu $c = c(n) \to \infty$ thì xác suất dần tới 1, và nếu $c = c(n) \to -\infty$ thì nó dần tới 0.
:::

::: proof
Gọi $X$ là số đỉnh cô lập. Nếu $X = 0$ và đồ thị không liên thông thì thành phần nhỏ nhất của nó có $k$ đỉnh với $2 \le k \le n/2$. Vậy
$$ \mathbb{P}(X = 0) - \mathbb{P}(\text{liên thông}) \le \sum_{k = 2}^{\lfloor n/2 \rfloor} T_k , $$
trong đó $T_k$ là số kỳ vọng các thành phần có $k$ đỉnh. Ta chỉ ra rằng tổng này dần tới 0.

Một tập $S$ gồm $k$ đỉnh là một thành phần khi nó chứa một cây khung, một trong $k^{k - 2}$ cây theo @thm:cayley-formula, và không cặp nào trong $k(n - k)$ cặp đi ra khỏi $S$ là một cạnh. Theo cận hợp trên các cây,
$$ T_k \le \binom{n}{k} k^{k - 2} p^{k - 1} (1 - p)^{k(n - k)} . $$
Với $\binom{n}{k} \le (en/k)^k$ và $(1 - p)^{k(n - k)} \le n^{-k} e^{-ck} e^{pk^2}$,
$$ T_k \le \frac{e^k n^k}{k^k} \, k^{k - 2} p^{k - 1} \, n^{-k} e^{-ck} e^{pk^2} = \frac{y_k^{\,k}}{k^2 p} , \qquad y_k = e^{1 - c} \, p \, e^{pk} . $$ {#eq:gnp-component-bound}

Thành phần nhỏ, $2 \le k \le \sqrt{n}$. Ở đây $pk \le (\ln n + c)/\sqrt{n} \to 0$, nên $e^{pk} \le 2$ với $n$ đủ lớn và $y_k \le Bp$ với $B = 2e^{1 - c}$. Khi đó
$$ \sum_{k = 2}^{\sqrt{n}} T_k \le \frac{1}{p} \sum_{k \ge 2} (Bp)^k = \frac{B^2 p}{1 - Bp} \to 0 . $$

Thành phần lớn, $\sqrt{n} < k \le n/2$. Ở đây $e^{pk} \le e^{c/2} \sqrt{n}$, nên $y_k \le n^{-1/3}$ với $n$ đủ lớn, và $1/(k^2 p) \le n$. Vậy tổng nhiều nhất là $n^2 \, n^{-\sqrt{n}/3} \to 0$.

Do đó $\mathbb{P}(\text{liên thông}) = \mathbb{P}(X = 0) + o(1) \to e^{-e^{-c}}$ theo @thm:gnp-isolated-poisson. Nếu $c(n) \to \infty$, so sánh nhờ tính đơn điệu với một $C$ cố định rồi cho $C \to \infty$. Nếu $c(n) \to -\infty$, dùng $\mathbb{P}(\text{liên thông}) \le \mathbb{P}(X = 0)$ theo cùng cách đó.
:::

Vậy whp một đồ thị không liên thông gồm một thành phần khổng lồ và các đỉnh cô lập. Trong quá trình đồ thị ngẫu nhiên, whp đồ thị trở nên liên thông đúng lúc đỉnh cô lập cuối cùng của nó nhận một cạnh [@bollobas2001].

## Ngưỡng sắc và ngưỡng thô

::: definition def:gnp-sharp-threshold (Ngưỡng sắc)
Cho $Q = (Q_n)$ là một tính chất tăng không tầm thường. Một hàm $p^* = p^*(n)$ nhận giá trị trong $(0, 1)$ là một **ngưỡng sắc** cho $Q$ nếu với mọi $\varepsilon > 0$:

1. nếu $p \le (1 - \varepsilon) p^*$ thì $\mathbb{P}_p(Q_n) \to 0$;
2. nếu $p \ge (1 + \varepsilon) p^*$ thì $\mathbb{P}_p(Q_n) \to 1$.

Một hàm ngưỡng mà, sai khác một thừa số hằng, không phải là ngưỡng sắc được gọi là một [ngưỡng thô]{.idx}.
:::

::: lean def:gnp-sharp-threshold
:::

::: corollary cor:gnp-connectivity-sharp (Tính liên thông có ngưỡng sắc) {lean="none: rests on thm:gnp-connectivity"}
Hàm $\ln n / n$ là một ngưỡng sắc cho tính liên thông, và cũng cho tính chất không có đỉnh cô lập.
:::

::: proof
Các giá trị $(1 \pm \varepsilon) \ln n / n$ có $c = \pm \varepsilon \ln n \to \pm \infty$ trong @thm:gnp-connectivity, và chứng minh của định lý đó cũng bao gồm $\mathbb{P}(X = 0)$.
:::

Xác suất liên thông đi từ $0.0006$ lên $0.98$ khi $c$ đi từ $-2$ tới $4$, tức là một thay đổi $6/n$ của $p$. Ngưỡng của một cạnh (@ex:gnp-has-edge) và của một tam giác là ngưỡng thô.

## Tính các thành phần

Một cấu trúc các tập rời nhau hợp hai lớp của một phân hoạch trong thời gian gần như hằng số.

::: algorithm alg:gnp-components (Các thành phần bằng union-find)
1. bắt đầu với $n$ lớp $\{0\}, \{1\}, \dots, \{n - 1\}$
2. với mỗi cạnh $\{u, v\}$, hợp lớp của $u$ và lớp của $v$
3. trả về kích thước của các lớp, lớn nhất trước
:::

Ở cuối, các lớp chính là các thành phần. Chương trình `Components` lưu kích thước của mỗi lớp tại gốc của lớp đó.

```go file=examples/D4/gnp/gnp.go region=components
d := NewDSU(n)
for _, e := range edges {
    d.Union(e.U, e.V)
}
var sizes []int
for v := 0; v < n; v++ {
    if d.Find(v) == v {
        sizes = append(sizes, d.size[v])
    }
}
slices.SortFunc(sizes, func(a, b int) int { return b - a })
```

@fig:gnp-connectivity so sánh @eq:gnp-connectivity với mô phỏng.

::: figure fig:gnp-connectivity {fig=d4-gnp-connectivity width=1}
Xác suất để $G(n, (\ln n + c)/n)$ liên thông theo $c$, với $n = 100$, $1000$ và $10\,000$ (400, 400 và 200 lần chạy, hạt giống 2026). Đường cong nét đứt là $e^{-e^{-c}}$.
:::

::: remark rem:gnp-gilbert-recursion (Công thức chính xác của Gilbert)
Gọi $C_n$ là xác suất để $G(n, p)$ liên thông. Thành phần chứa đỉnh 1 có $k$ đỉnh với xác suất $\binom{n - 1}{k - 1} C_k (1 - p)^{k(n - k)}$. Vậy
$$ C_n = 1 - \sum_{k = 1}^{n - 1} \binom{n - 1}{k - 1} C_k \, (1 - p)^{k(n - k)} , \qquad C_1 = 1 . $$
Gilbert đưa ra hệ thức truy hồi này năm 1959 [@gilbert1959]. Tại $p = \ln n / n$ nó cho $C_n = 0.3886$, $0.3785$ và $0.3740$ với $n = 100$, $400$ và $1000$.
:::

::: check chk:gnp-connectivity
1. Với $n = 10^6$ và $p = (\ln n + 2)/n$, xác suất giới hạn để $G(n, p)$ liên thông là bao nhiêu?
2. Tính $\mathbb{E}[X^{\underline{2}}]$ với $X$ là số đỉnh cô lập của $G(n, p)$, và tìm giới hạn của nó tại $p = \ln n / n$.
3. Dùng @rem:gnp-gilbert-recursion để tìm $C_2$ và $C_3$ dưới dạng đa thức theo $p$.
:::
