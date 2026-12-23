---
title: "Phép dịch"
source: content/N16-ergodic-theory/01-measure-preserving/04-mps-shifts.md
source_hash: "c71ca82f"
translator: agent
reviewed_by: ""
---

Hãy tung một đồng xu nhiều lần liên tiếp và ghi lại các kết quả. Khi một ngày đã qua, danh sách bắt đầu muộn hơn một vị trí, và phân phối của nó vẫn như cũ. Đây là một ánh xạ bảo toàn độ đo.

Gọi $\Sigma_k$ là không gian các dãy $x = (x_0, x_1, x_2, \dots)$ với các ký hiệu trong $\{0, \dots, k - 1\}$. Gọi $\Sigma_k^{\pm}$ là không gian các dãy hai phía $(x_i)_{i \in \mathbb{Z}}$. [[shift-map|Phép dịch]] là $(\sigma x)_i = x_{i+1}$ trên cả hai không gian. Với một từ $w = w_0 w_1 \dots w_{n-1}$, [[cylinder-set|tập trụ]] $[w]$ là tập các $x$ thỏa mãn $x_i = w_i$ với mọi $0 \le i < n$. Cả hai không gian là các không gian mêtric compact. Trong $\Sigma_k$ hai tập trụ rời nhau, hoặc tập này chứa tập kia. Vậy các tập trụ và $\emptyset$ tạo thành một π-hệ, và chúng sinh ra các tập Borel.

::: lemma lem:mps-cylinders (Một độ đo từ các giá trị trên các tập trụ)
Với mỗi từ $w$ có độ dài ít nhất $1$ cho một số $c(w) \ge 0$, sao cho
$$ \sum_j c(j) = 1 \qquad \text{và} \qquad \sum_j c(wj) = c(w) \text{ với mọi } w . $$ {#eq:mps-right-sum}

1. Có đúng một độ đo xác suất $\mu$ trên $\Sigma_k$ sao cho $\mu[w] = c(w)$ với mọi $w$.
2. Phép dịch bảo toàn $\mu$ khi và chỉ khi $\sum_j c(jw) = c(w)$ với mọi $w$.
3. Trong trường hợp đó có đúng một độ đo xác suất trên $\Sigma_k^{\pm}$ mà phép dịch bảo toàn và có giá trị $c(w)$ trên mỗi $[w]$.
:::

::: proof
1. Với $n \ge 1$ gọi $\nu_n$ là độ đo xác suất trên $\mathbb{R}^n$ đặt khối lượng $c(w)$ vào điểm $w$, với mỗi từ $w$ có độ dài $n$. Theo @eq:mps-right-sum các độ đo xác suất này tương thích với nhau, và @thm:indep-kolmogorov-extension cho một độ đo xác suất trên không gian các dãy số thực. Hầu chắc chắn mỗi tọa độ là một ký hiệu, nên độ đo tập trung trên $\Sigma_k$. Tính duy nhất suy ra từ @thm:salg-uniqueness.
2. Tập $\sigma^{-1}[w]$ là hợp rời của các tập trụ $[jw]$. Vậy $\sigma$ bảo toàn độ đo của mọi tập trụ khi và chỉ khi $\sum_j c(jw) = c(w)$, và @prop:mps-pi-system làm phần còn lại.
3. Hai đẳng thức về tổng cho thấy các số $c(w)$ với $w$ có độ dài $2n + 1$ cho các phân phối tương thích của các tọa độ $x_{-n}, \dots, x_n$ với $n = 0, 1, 2, \dots$. Hãy viết các tọa độ theo thứ tự $0, -1, 1, -2, 2, \dots$ và áp dụng định lý mở rộng. Trong độ đo nhận được, biến cố $x_s = w_0, \dots, x_{s+n-1} = w_{n-1}$ có độ đo $c(w)$ với mọi $s \in \mathbb{Z}$. Các biến cố này, cùng với $\emptyset$ và toàn bộ không gian, chứa một π-hệ sinh ra các tập Borel: các biến cố cố định mọi ký hiệu từ $-n$ tới $n$. Vậy phép dịch bảo toàn độ đo, và độ đo là duy nhất.
:::

::: definition def:mps-bernoulli (Phép dịch Bernoulli)
Cho $p = (p_0, \dots, p_{k-1})$ là một vectơ xác suất. Độ đo xác suất $\mu_p$ với $\mu_p[w] = p_{w_0} p_{w_1} \cdots p_{w_{n-1}}$ làm cho các ký hiệu độc lập với nhau, mỗi ký hiệu có phân phối $p$. Hệ $(\Sigma_k, \mu_p, \sigma)$ là **phép dịch Bernoulli** một phía của $p$. Trên $\Sigma_k^{\pm}$ đó là phép dịch hai phía.
:::

Cả hai tổng của @lem:mps-cylinders là $c(w) \sum_j p_j = c(w)$. Phép dịch hai phía là một phép đồng phôi, nên hệ của nó khả nghịch. Giả sử $p_0 > 0$ và $p_1 > 0$. Khi đó phép dịch một phía không khả nghịch. Nếu $\mu_p(X') = 1$, thì với hầu mọi $y$ cả hai dãy $0y$ và $1y$ đều nằm trong $X'$, và phép dịch đưa cả hai tới $y$.

::: definition def:mps-markov (Phép dịch Markov)
Cho $P$ là một ma trận ngẫu nhiên cỡ $k \times k$: $P_{ij} \ge 0$, và mỗi hàng có tổng bằng $1$. Với một vectơ xác suất $p$ gọi $\mu_{p,P}$ là độ đo xác suất trên $\Sigma_k$ với
$$ \mu_{p,P}[w] = p_{w_0} P_{w_0 w_1} P_{w_1 w_2} \cdots P_{w_{n-2} w_{n-1}} . $$ {#eq:mps-markov}
Cho $\pi$ là một phân phối dừng, $\pi P = \pi$. Hệ $(\Sigma_k, \mu_{\pi,P}, \sigma)$ là **phép dịch Markov** của $P$ và $\pi$.
:::

Đây là phân phối của xích Markov có phân phối ban đầu $p$ và ma trận chuyển $P$. Nếu mỗi hàng của $P$ là $p$, nó là phép dịch Bernoulli của $p$. Một ma trận bất khả quy $P$ có đúng một phân phối dừng, và mọi thành phần của phân phối đó đều dương (@thm:stationary-exists-unique). Trong A1 các cột của một ma trận ngẫu nhiên có tổng bằng $1$ (@def:steady-state), nên các ma trận ở đó là chuyển vị của các ma trận của ta.

::: theorem thm:mps-stationary (Phân phối dừng và phân phối bất biến)
Cho $P$ là một ma trận ngẫu nhiên và $p$ là một vectơ xác suất. Phép dịch bảo toàn $\mu_{p,P}$ khi và chỉ khi $pP = p$.
:::

::: proof
Các hàng của $P$ có tổng bằng $1$, nên @eq:mps-right-sum đúng. Với một từ $w$,
$$ \sum_j \mu_{p,P}[jw] = \Big( \sum_j p_j P_{j w_0} \Big) P_{w_0 w_1} \cdots P_{w_{n-2} w_{n-1}} . $$
Nếu $pP = p$, tổng trong ngoặc là $p_{w_0}$ và vế phải là $\mu_{p,P}[w]$. Theo @lem:mps-cylinders phép dịch bảo toàn độ đo. Ngược lại, giả sử phép dịch bảo toàn nó. Từ $w = i$ có độ dài $1$ cho $(pP)_i = p_i$.
:::

::: example ex:mps-markov (Hai trạng thái)
Cho $P$ có các hàng $(0.9, 0.1)$ và $(0.5, 0.5)$. Phương trình $\pi P = \pi$ cho $0.1 \, \pi_0 = 0.5 \, \pi_1$, nên $\pi = (\frac56, \frac16)$. Tập trụ của $010$ có độ đo $\frac56 \cdot \frac1{10} \cdot \frac12 = \frac1{24}$. @fig:mps-markov cho thấy mọi từ có độ dài $3$.

```go file=examples/N16/systems/systems.go region=cylinder
// Cylinder returns the measure of the cylinder [w] of the Markov shift.
func Cylinder(pi []float64, p [][]float64, w []int) float64 {
    c := pi[w[0]]
    for i := 1; i < len(w); i++ {
        c *= p[w[i-1]][w[i]]
    }
    return c
}
```
:::

::: figure fig:mps-markov {fig=n16-mps-markov width=0.95}
Xích của @ex:mps-markov. Trái: đồ thị của xích với các xác suất chuyển. Phải: hình vuông đơn vị, được cắt thành các tập trụ có độ dài $3$. Diện tích của một ô là độ đo của tập trụ tương ứng.
:::

## Từ đồng xu tới ánh xạ nhân đôi

Với $x \in \Sigma_2$ đặt $h(x) = \sum_{i \ge 0} x_i 2^{-i-1} \bmod 1$, điểm của đường tròn có các chữ số nhị phân $x$.

::: proposition prop:mps-digits (Các chữ số)
Cho $\mu$ là độ đo của phép dịch Bernoulli một phía của $(\frac12, \frac12)$, và cho $T$ là ánh xạ nhân đôi. Khi đó $h \circ \sigma = T \circ h$ và $h_*\mu = m$. Bên ngoài tập đếm được các dãy hằng từ một vị trí nào đó trở đi, $h$ là đơn ánh.
:::

::: proof
Từ $2 \sum_i x_i 2^{-i-1} = x_0 + \sum_i x_{i+1} 2^{-i-1}$ ta được $T(h(x)) = h(\sigma x)$. Đặt $J = [a 2^{-n}, (a+1) 2^{-n})$ với $0 \le a < 2^n$, và gọi $w$ là từ gồm $n$ chữ số nhị phân của $a$. Tập $h^{-1}(J)$ khác $[w]$ ở nhiều nhất hai dãy, và mỗi dãy đơn lẻ có độ đo $0$. Vậy $\mu(h^{-1}J) = 2^{-n} = m(J)$. Các khoảng này và $\emptyset$ tạo thành một π-hệ sinh ra các tập Borel, và @prop:mps-pi-system cho $h_*\mu = m$. Một điểm có hai khai triển nhị phân có dạng $a / 2^n$, và cả hai khai triển của nó là hằng từ một vị trí nào đó trở đi.
:::

Vậy ánh xạ nhân đôi và phép dịch của đồng xu là cùng một hệ, sai khác các tập không. Chương 9 gọi những hệ như vậy là đẳng cấu.

::: check chk:mps-shifts
1. Tìm $\mu_{p,P}(\sigma^{-1}[0])$ với ma trận của @ex:mps-markov và $p = (1, 0)$.
2. Hãy nêu một ma trận ngẫu nhiên cỡ $2 \times 2$ có nhiều hơn một phân phối dừng.
3. Ánh xạ $h$ tạo ra độ đo xác suất nào trên $[0, 1)$ từ phép dịch Bernoulli của $(1, 0)$? Ánh xạ nhân đôi có bảo toàn độ đo đó không?
:::
