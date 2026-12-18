---
title: Ba cách làm mất khối lượng
source: content/N6-measure/06-convergence-theorems/01-mct-escape.md
source_hash: "095d98e0"
translator: agent
reviewed_by: ""
---

Trong chương này $(X, \mathcal{A}, \mu)$ là một không gian độ đo, và trên $\mathbb{R}$ hoặc $[0, \infty)$ độ đo là độ đo Lebesgue $m$. Ta viết $\int f$ thay cho $\int f \, d\mu$ khi độ đo đã rõ.

## Ba dãy

Lấy lại ba dãy của @fig:mct-opening:
$$ s_n = \mathbf{1}_{[n, n + 1]}, \qquad t_n = n \mathbf{1}_{(0, 1/n)}, \qquad w_n = \tfrac1n \mathbf{1}_{[0, n]} \qquad (n \ge 1). $$
Mỗi hàm có tích phân $1$: một hình chữ nhật rộng $1$ và cao $1$, rộng $\frac1n$ và cao $n$, và rộng $n$ và cao $\frac1n$. Mỗi dãy dần tới $0$ tại mọi điểm $x \ge 0$:

- $s_n(x) = 0$ ngay khi $n > x$;
- $t_n(0) = 0$, và với $x > 0$, $t_n(x) = 0$ ngay khi $\frac1n \le x$;
- $0 \le w_n(x) \le \frac1n$.

Vậy $\int \lim_n f_n = 0$ nhưng $\lim_n \int f_n = 1$ với mỗi dãy. Khối lượng đi ra vô cùng theo ba hướng khác nhau. Cái bướu chạy xa về bên phải, cái gai chạy lên trên, và cái bệ trải ra mỏng đến mức không điểm nào giữ lại chút khối lượng nào. Dãy thứ ba thậm chí hội tụ đều, vì $\sup w_n = \frac1n$. Vậy hội tụ đều, điều đủ cho tích phân Riemann trên $[a, b]$ (@prop:nsp-integral-limit), không đủ trên một tập có độ đo vô hạn.

## Hàm bao

Một hàm $g$ là một hàm bao của một dãy $(f_n)$ nếu $|f_n| \le g$ với mọi $n$. Hàm bao nhỏ nhất là $\sup_n |f_n|$. Nếu có một hàm bao khả tích thì hàm bao nhỏ nhất cũng khả tích, và @sec:mct-dominated chỉ ra rằng khi đó không có khối lượng nào có thể bị mất. Ba hàm bao trong ví dụ sau không khả tích, và @fig:mct-no-envelope trong @sec:mct-dominated vẽ hàm bao thứ ba.

::: example ex:mct-envelopes
1. Các bướu phủ $[0, \infty)$, nên $\sup_n s_n = 1$ trên $[0, \infty)$, với tích phân $\infty$.
2. Với $x \in (\frac{1}{k + 1}, \frac1k)$ ta có $t_n(x) = n$ khi $n \le k$ và $t_n(x) = 0$ khi $n > k$. Vậy $\sup_n t_n = k$ ở đó, và
$$ \int_{1/(K + 1)}^{1} \sup_n t_n \, dm = \sum_{k=1}^{K} k \Big(\frac1k - \frac1{k + 1}\Big) = \sum_{k=1}^{K} \frac{1}{k + 1}. $$
3. Với $x \in (k - 1, k]$ ta có $w_n(x) = \frac1n$ khi $n \ge k$ và $0$ khi $n < k$, nên $\sup_n w_n = \frac1k$ ở đó, và
$$ \int_0^K \sup_n w_n \, dm = \sum_{k=1}^{K} \frac1k. $$
:::

Trong phần 2 và 3 các tích phân là các tổng riêng của chuỗi điều hòa, nên chúng dần tới $\infty$ khi $K \to \infty$. Hàm bao nhỏ nhất của mỗi dãy có tích phân $\infty$.

::: algorithm alg:mct-escape (Tích phân hàm bao của ba dãy)
1. cho một mức cắt $K$
2. đặt $A = 0$ và $B = 0$
3. với $k = 1, 2, \dots, K$
4. | đặt $A = A + \frac1k$, hàm bao của các bệ trên $(k - 1, k]$
5. | đặt $B = B + k \big(\frac1k - \frac1{k + 1}\big)$, hàm bao của các gai trên $(\frac1{k + 1}, \frac1k)$
6. trả về $K$, $A$ và $B$, các tích phân hàm bao của các bướu trên $[0, K]$, của các bệ trên $[0, K]$ và của các gai trên $(\frac1{K + 1}, 1]$
:::

Các bước 3 đến 5 là các dòng sau của gói Go, tính bằng phân số chính xác.

```go file=examples/N6/limits/limits.go region=escape
spread, spike = new(big.Rat), new(big.Rat)
for j := int64(1); j <= int64(k); j++ {
    spread.Add(spread, big.NewRat(1, j))
    width := new(big.Rat).Sub(big.NewRat(1, j), big.NewRat(1, j+1))
    spike.Add(spike, width.Mul(width, big.NewRat(j, 1)))
}
```

Với $K = 4$ nó trả về $4$, $\frac{25}{12}$ và $\frac{77}{60}$, và với $K = 1000$ hai số sau xấp xỉ $7.49$ và $6.49$. Chúng tăng như $\ln K$, chậm, nhưng không bị chặn.

## Các định lý loại trừ điều gì

Mỗi định lý của chương này cấm một vài trong ba cách thoát. Hàng cuối dùng tính khả tích đều, được định nghĩa trong @sec:mct-uniform-integrability.

| Định lý | Giả thiết | Bướu | Gai | Bệ |
| --- | --- | --- | --- | --- |
| Hội tụ đơn điệu | $0 \le f_1 \le f_2 \le \cdots$ | không tăng | không tăng | không tăng |
| Hội tụ bị chặn | một hàm bao khả tích | hàm bao không khả tích | hàm bao không khả tích | hàm bao không khả tích |
| Vitali | khả tích đều, $\mu(X) < \infty$ | $\mu(X) = \infty$ | không khả tích đều | $\mu(X) = \infty$ |

Bổ đề Fatou cho phép cả ba. Nó nói rằng khối lượng có thể bị mất trong giới hạn nhưng không bao giờ được tạo ra.

::: check chk:mct-escape
1. Tìm $\int \lim_n f_n$ và $\lim_n \int f_n$ với $f_n = \mathbf{1}_{[n, 2n]}$ trên $[0, \infty)$, và tìm hàm bao nhỏ nhất.
2. Dãy $t_n = n \mathbf{1}_{(0, 1/n)}$ có hội tụ đều trên $(0, 1]$ không?
3. Cho $f_n = n^2 \mathbf{1}_{(0, 1/n)}$. Tìm $\lim_n \int f_n$. Khối lượng đi theo hướng nào?
:::
