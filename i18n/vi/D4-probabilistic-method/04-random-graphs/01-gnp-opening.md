---
title: Hai mô hình đồ thị ngẫu nhiên
source: content/D4-probabilistic-method/04-random-graphs/01-gnp-opening.md
source_hash: "5e6993a1"
translator: agent
reviewed_by: ""
---

D3, Chương 5 đã dựng một đồ thị ngẫu nhiên từ một đồng xu cho mỗi cặp trong $N = \binom{n}{2}$ cặp của $[n] = \{1, \dots, n\}$. Theo @lem:vcol-random-pairs, một tập cố định gồm $f$ cặp đều là cạnh với xác suất $p^f$. Ở đây không gian này là đối tượng chính, cùng với một mô hình thứ hai cố định số cạnh.

::: definition def:gnp-model (Đồ thị ngẫu nhiên nhị thức và đồ thị ngẫu nhiên đều)
Cho $n \ge 1$ và $N = \binom{n}{2}$.

1. Cho $0 \le p \le 1$. **Đồ thị ngẫu nhiên nhị thức** $G(n, p)$ là đồ thị ngẫu nhiên trên $[n]$ trong đó mỗi cặp trong $N$ cặp là một cạnh với xác suất $p$, độc lập với các cặp khác.
2. Cho $m$ là một số nguyên với $0 \le m \le N$. **Đồ thị ngẫu nhiên đều** $G(n, m)$ là một đồ thị được chọn một cách đều từ $\binom{N}{m}$ đồ thị trên $[n]$ có $m$ cạnh.

Một tính chất của các đồ thị trên $[n]$ là một tập $Q$ gồm các đồ thị có tập đỉnh $[n]$. Ta viết $\mathbb{P}_p(Q) = \mathbb{P}(G(n, p) \in Q)$.
:::

::: lean def:gnp-model
:::

Mô hình nhị thức thuộc về E. N. Gilbert, còn mô hình đều thuộc về P. Erdős và A. Rényi. Tên gọi [đồ thị ngẫu nhiên Erdős-Rényi]{.idx} thường chỉ mô hình thứ nhất, trong đó các cặp độc lập.

## Số cạnh

Số cạnh $e(G(n, p))$ là một tổng của $N$ biến chỉ thị độc lập có trung bình $p$, nên
$$ \mathbb{E}\, e(G(n, p)) = pN , \qquad \operatorname{Var} e(G(n, p)) = N p (1 - p) . $$ {#eq:gnp-edges}
Khi $pN$ lớn, độ lệch chuẩn nhỏ so với trung bình, và $G(n, p)$ trông giống $G(n, m)$ với $m$ gần $pN$.

::: lemma lem:gnp-conditional (Mô hình nhị thức khi biết số cạnh) {lean="none: conditional laws of `G(n, p)`; Mathlib has no API for them"}
Với $0 < p < 1$ và $0 \le m \le N$, phân phối của $G(n, p)$ với điều kiện $e(G(n, p)) = m$ là phân phối của $G(n, m)$.
:::

::: proof
Mỗi đồ thị có $m$ cạnh có xác suất $p^m (1 - p)^{N - m}$ trong $G(n, p)$, như nhau với mọi đồ thị như vậy.
:::

::: example ex:gnp-edge-count (Các cạnh của G(100, 0.05))
Cho $n = 100$ và $p = 0.05$. Khi đó $N = 4950$, số cạnh trung bình là $247.5$, và phương sai là $4950 \cdot 0.05 \cdot 0.95 = 235.125$, nên độ lệch chuẩn vào khoảng $15.3$. Theo bất đẳng thức Chebyshev (@thm:chebyshev-inequality),
$$ \mathbb{P}\big( \lvert e(G(100, 0.05)) - 247.5 \rvert \ge 50 \big) \le \frac{235.125}{50^2} < 0.095 . $$
Vậy hơn 90 phần trăm các mẫu có từ 198 đến 297 cạnh. Xấp xỉ chuẩn cho khoảng 95 phần trăm nằm giữa 218 và 277.
:::

## Các phát biểu tiệm cận

Các định lý nói về $n \to \infty$, với $p = p(n)$ và $m = m(n)$. Một biến cố xảy ra với xác suất cao, hay whp, khi xác suất của nó dần tới 1. Khi đó một tính chất $Q$ là một dãy các tính chất $Q_n$.

Hai mô hình có thể không khớp nhau: “có đúng $m$ cạnh” đúng trong $G(n, m)$ với xác suất 1, và trong $G(n, p)$ với $pN = m$ với xác suất khoảng $1 / \sqrt{2 \pi m (1 - p)}$. Chúng khớp nhau với các tính chất $Q$ tăng: thêm cạnh vào một đồ thị trong $Q$ cho một đồ thị trong $Q$.

::: lemma lem:gnp-process (Thêm một cạnh) {lean="none: the random graph process is not modeled"}
Cho $0 \le m < N$, và cho $G'$ là $G(n, m)$ cộng thêm một cạnh, được chọn một cách đều từ $N - m$ cặp không phải là cạnh. Khi đó $G'$ có phân phối của $G(n, m + 1)$. Do đó $\mathbb{P}(G(n, m) \in Q) \le \mathbb{P}(G(n, m + 1) \in Q)$ với mọi tính chất tăng $Q$.
:::

::: proof
Một đồ thị $F$ có $m + 1$ cạnh xuất hiện từ $m + 1$ đồ thị có $m$ cạnh. Mỗi đồ thị đó là $G(n, m)$ với xác suất $1 / \binom{N}{m}$, và sau đó cạnh còn thiếu được chọn với xác suất $1/(N - m)$. Vậy
$$ \mathbb{P}(G' = F) = \frac{m + 1}{\binom{N}{m} (N - m)} = \frac{1}{\binom{N}{m + 1}} , $$
như nhau với mọi $F$. Vì $G'$ chứa $G(n, m)$, nên với $Q$ tăng, $G(n, m) \in Q$ kéo theo $G' \in Q$.
:::

Chứng minh này đặt $G(n, m)$ bên trong $G(n, m + 1)$ trên cùng một không gian xác suất, tức một [[coupling|phép ghép cặp]] (@def:coupling).

::: proposition prop:gnp-models (Từ mô hình này sang mô hình kia) {lean="none: asymptotic comparison of the two models; the proof is long"}
Cho $\omega = \omega(n) \to \infty$, và cho $Q = (Q_n)$ là một dãy các tính chất.

1. Cho $0 < p < 1$ phụ thuộc vào $n$. Nếu $\mathbb{P}(G(n, k) \in Q_n) \to 1$ đều theo các số nguyên $k$ với $\lvert k - pN \rvert \le \omega \sqrt{pN}$ thì $\mathbb{P}_p(Q_n) \to 1$.
2. Cho $Q$ tăng, và cho $m = m(n)$ thỏa mãn $\omega \le \sqrt{m}$ và $m < N$. Đặt $p = (m - \omega \sqrt{m})/N$. Nếu $\mathbb{P}_p(Q_n) \to 1$ thì $\mathbb{P}(G(n, m) \in Q_n) \to 1$.
:::

::: proof
Đặt $X = e(G(n, p))$. Theo @lem:gnp-conditional và công thức xác suất toàn phần,
$$ \mathbb{P}_p(Q_n) = \sum_{k = 0}^{N} \mathbb{P}(X = k) \, \mathbb{P}(G(n, k) \in Q_n) . $$ {#eq:gnp-total}

Phần 1. Gọi $W$ là tập các $k$ với $\lvert k - pN \rvert \le \omega \sqrt{pN}$, và gọi $\mu$ là giá trị nhỏ nhất của $\mathbb{P}(G(n, k) \in Q_n)$ trên $k \in W$. Theo giả thiết, $\mu \to 1$. Theo @eq:gnp-total và bất đẳng thức Chebyshev,
$$ \mathbb{P}_p(Q_n) \ge \mu \, \mathbb{P}(X \in W) \ge \mu \Big( 1 - \frac{N p (1 - p)}{\omega^2 p N} \Big) \ge \mu \Big( 1 - \frac{1}{\omega^2} \Big) \to 1 . $$

Phần 2. Theo @lem:gnp-process, $\mathbb{P}(G(n, k) \in Q_n) \le \mathbb{P}(G(n, m) \in Q_n)$ với $k \le m$. Tách @eq:gnp-total tại $k = m$:
$$ \mathbb{P}_p(Q_n) \le \mathbb{P}(G(n, m) \in Q_n) + \mathbb{P}(X > m) . $$
$X$ có trung bình $m - \omega \sqrt{m}$ và phương sai không vượt quá $m$, nên $\mathbb{P}(X > m) \le 1/\omega^2$ theo bất đẳng thức Chebyshev. Vậy $\mathbb{P}(G(n, m) \in Q_n) \ge \mathbb{P}_p(Q_n) - 1/\omega^2 \to 1$.
:::

Từ đây trở đi ta làm việc trong $G(n, p)$, và phần 2 chuyển các kết quả sang $G(n, m)$.

## Lấy mẫu G(n, p)

Một đồng xu cho mỗi cặp tốn thời gian $N$. Khi $p = c/n$, chỉ có khoảng $cn/2$ cạnh, nên ta nhảy qua các cặp không phải là cạnh. Theo một thứ tự cố định của các cặp, số $J$ các cặp không phải là cạnh đứng trước cạnh tiếp theo có phân phối $\mathbb{P}(J = j) = (1 - p)^j p$, một cách độc lập sau mỗi cạnh. Nếu $U$ có phân phối đều trên $(0, 1]$ thì $\lfloor \ln U / \ln(1 - p) \rfloor$ có phân phối này, vì
$$ \mathbb{P}\Big( \Big\lfloor \frac{\ln U}{\ln (1 - p)} \Big\rfloor \ge j \Big) = \mathbb{P}\big( U \le (1 - p)^j \big) = (1 - p)^j . $$

::: algorithm alg:gnp-sample (Lấy mẫu G(n, p) bằng các bước nhảy hình học)
1. liệt kê các cặp dưới dạng $\{w, v\}$ với $0 \le w < v < n$, theo thứ tự của $v$ rồi của $w$, và bắt đầu trước cặp đầu tiên
2. lặp lại: rút $U$ đều trên $(0, 1]$ và bỏ qua $\lfloor \ln U / \ln (1 - p) \rfloor$ cặp; nếu còn cặp, lấy cặp tiếp theo làm một cạnh, nếu không thì dừng
3. trả về các cạnh
:::

Chương trình `Sample` giữ vị trí dưới dạng cặp $\{w, v\}$; khi $w$ vượt quá $v - 1$, nó chuyển sang $v$ tiếp theo. Nó dùng `Log1p`, để một $p$ rất nhỏ không cho $\ln(1 - p) = 0$, và nó dừng khi một bước nhảy vượt qua mọi cặp.

```go file=examples/D4/gnp/gnp.go region=sample
lq := math.Log1p(-p)
pairs := float64(n) * float64(n-1) / 2
v, w := 1, -1
for v < n {
    r := 1 - rng.Float64() // r lies in (0, 1]
    s := math.Floor(math.Log(r) / lq)
    if s >= pairs { // the skip passes the last pair
        break
    }
    w += 1 + int(s)
    for w >= v && v < n {
        w -= v
        v++
    }
    if v < n {
        edges = append(edges, Edge{w, v})
    }
}
```

Mỗi lượt của vòng lặp trong làm tăng $v$, và mỗi lượt khác của vòng lặp ngoài cho một cạnh, nên thời gian vào khoảng $n + pN$: với $n = 10^6$ và $p = 2/n$, khoảng $2 \cdot 10^6$ bước thay vì $5 \cdot 10^{11}$.

::: check chk:gnp-opening
1. Xác suất để $G(4, 1/2)$ không có cạnh nào là bao nhiêu? Xác suất để $G(4, 3)$ là một tam giác là bao nhiêu?
2. Tính chất “đồ thị có nhiều nhất 10 cạnh” có tăng không? Phần nào của @prop:gnp-models áp dụng được cho nó?
3. Trong @alg:gnp-sample với $p = 1/2$, xác suất để hai cặp đầu tiên bị bỏ qua và cặp thứ ba là một cạnh là bao nhiêu?
:::
