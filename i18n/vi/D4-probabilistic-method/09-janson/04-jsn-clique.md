---
title: Đuôi dưới của số clique
source: content/D4-probabilistic-method/09-janson/04-jsn-clique.md
source_hash: "69a113f5"
translator: agent
reviewed_by: ""
---

Chương 3 đã tìm ra hai giá trị của số clique $\omega(G(n, 1/2))$. Cận mà chương đó cho biến cố $\omega < k$ chỉ là một lũy thừa của $n$. Với dạng mở rộng, ta chứng minh rằng xác suất để không có clique nào với kích thước thấp hơn $k_0$ một chút có bậc $e^{-n^{2 - o(1)}}$.

## Nhắc lại hai giá trị

Như trong Chương 3, gọi $f(k) = \binom{n}{k} 2^{-\binom{k}{2}}$ là số trung bình các clique có $k$ đỉnh trong $G(n, 1/2)$, và gọi $k_0$ là số $k$ lớn nhất với $f(k) \ge 1$. Theo @thm:smm-clique-two-point, whp số clique nằm trong $\{k, k + 1\}$ với một $k \in \{k_0 - 1, k_0\}$. Theo @prop:smm-clique-k0, $k_0 = 2 \log_2 n - O(\log_2 \log_2 n)$. @fig:jsn-clique cho thấy số clique của các đồ thị lấy mẫu.

::: figure fig:jsn-clique {fig=d4-jsn-clique width=1}
Số clique của các đồ thị $G(n, 1/2)$ lấy mẫu (hạt giống 11), cột tại $k_0$ tô màu xanh lam. (a) $n = 50$, $1000$ đồ thị: có $2$, $526$, $443$ và $29$ đồ thị với $\omega = 6, 7, 8, 9$, và $k_0 = 8$. (b) $n = 100$, $400$ đồ thị: có $4$, $310$ và $86$ đồ thị với $\omega = 8, 9, 10$, và $k_0 = 9$. (c) $n = 200$, $100$ đồ thị: có $2$, $94$ và $4$ đồ thị với $\omega = 10, 11, 12$, và $k_0 = 11$.
:::

Chứng minh của @lem:smm-clique-variance chặn $\mathbb{P}(\omega < k)$ bởi $2/f(k) + 4k^4/n$. Số hạng $4k^4/n$ đến từ các cặp clique có chung hai đỉnh, và nó không nhỏ đi ở dưới $k_0$. Bất đẳng thức Janson trả giá cho các cặp đó trong số mũ.

## Cận cho đuôi

::: theorem thm:jsn-clique-tail (Đuôi dưới của số clique) {lean="none: rests on thm:jsn-extended"}
Với mọi $n$ đủ lớn,
$$ \mathbb{P}\big( \omega(G(n, 1/2)) < k_0 - 3 \big) \le \exp\Big( -\frac{n^2}{6 (2 \log_2 n + 1)^8} \Big) . $$ {#eq:jsn-clique-tail}
:::

::: proof
Đặt $k = k_0 - 3$. Cho $\Omega$ là tập các cặp đỉnh, $R$ là tập cạnh, và với mỗi tập $S$ gồm $k$ đỉnh, gọi $B_S$ là tập các cặp nằm trong $S$. Khi đó $A_S$ là biến cố $S$ là một clique, và $\omega < k$ là biến cố không có $A_S$ nào xảy ra. Hai tập $B_S$ và $B_T$ giao nhau khi $\lvert S \cap T \rvert \ge 2$. Vậy $\mu = f(k)$, và $\Delta$ là tổng trong chứng minh của @lem:smm-clique-variance:
$$ \frac{\Delta}{\mu^2} = \sum_{i=2}^{k-1} h(i) , \qquad h(i) = \frac{\binom{k}{i} \binom{n - k}{k - i}}{\binom{n}{k}} \, 2^{\binom{i}{2}} . $$
Theo @prop:smm-clique-k0, với $n$ lớn ta có $\frac32 \log_2 n \le k < 2 \log_2 n + 1$ và $2^{k} > n^2 / (32 \log_2^2 n)$. Chọn $n$ đủ lớn để thêm nữa $k \ge \log_2 n \ge 8$ và các điều kiện trong chứng minh của @lem:smm-clique-variance được thỏa mãn.

Trước hết ta chặn dưới $\mu$. Cho $k \le j < k_0$. Khi đó $j + 1 \ge \log_2 n$ và $2^j \ge 2^k$, nên @eq:smm-clique-ratio cho
$$ \frac{f(j)}{f(j + 1)} = \frac{(j + 1) \, 2^j}{n - j} > \frac{\log_2 n}{n} \cdot \frac{n^2}{32 \log_2^2 n} = \frac{n}{32 \log_2 n} . $$
Với $f(k_0) \ge 1$ và ba bước như vậy, $\mu = f(k) > n^3 / (32768 \log_2^3 n)$.

Tiếp theo ta chặn $\Delta / \mu^2$. Chứng minh của @lem:smm-clique-variance cho thấy, với $2 \le i \le k/2$,
$$ h(i) \le \frac{1}{i!} \Big( \frac{k^2 \, 2^{(i-1)/2}}{n - k} \Big)^i \le \frac{b^i}{i!} , \qquad b = 2 k^2 n^{-1/2} \le \frac12 . $$
Với $n - k \ge n/2$, cận thứ nhất cho $h(2) \le 4k^4/n^2$ và $h(3) \le (64/6) \, k^6/n^3$. Cận thứ hai cho $\sum_{i \ge 4} b^i / i! \le b^4 e^b / 24 \le b^4/12 = 4k^8 / (3n^2)$. Vì $k^4 \ge 12$ và $k^2 n \ge 32$, các phần giao nhỏ đóng góp không quá $2k^8/n^2$. Cũng chứng minh đó chặn các phần giao lớn, $k/2 < i \le k - 1$, bởi $1/f(k)$. Từ $k \ge \log_2 n \ge 8$ ta được $k^8 \ge 2^{15} \log_2^3 n$, nên $1/f(k) < 32768 \log_2^3 n / n^3 \le k^8/n^2$. Do đó $\Delta/\mu^2 \le 3k^8/n^2$.

Bây giờ @eq:jsn-combined cho $\mathbb{P}(\omega < k) \le \exp\big( -\frac12 \min(\mu, \mu^2/\Delta) \big)$. Ở đây $\mu^2/\Delta \ge n^2/(3k^8)$, và cũng có $\mu > n^3/(2^{15} \log_2^3 n) \ge n^2/(3k^8)$. Vậy xác suất không quá $e^{-n^2/(6k^8)}$, và $k < 2 \log_2 n + 1$ cho @eq:jsn-clique-tail.
:::

Chứng minh giữ lại cận của Chương 3 cho các phần giao lớn. Nó cần cách đếm tinh hơn cho các phần giao nhỏ, vì $\Delta / \mu^2$ đi vào số mũ. Với $k = k_0 - 3$, trung bình $\mu$ lớn hơn $n^3 / (32 \log_2 n)^3$, và các cặp có chung hai đỉnh cho một $\Delta$ có bậc $\mu^2 k^4 / n^2$. Vậy $\mu^2 / \Delta$ có bậc $n^2 / k^4$, và chứng minh mất thêm một thừa số $k^4$ trong cận của nó cho $i \ge 4$.

@fig:jsn-tail so sánh các cận với $n = 200$, khi đó $k_0 = 11$. Với $k \le 10$ ta có $\Delta \ge \mu$, nên ở đó dạng mở rộng cho đường cong Janson. Tại $k = 8 = k_0 - 3$, nó cho $\mathbb{P}(\omega < 8) \le 10^{-2.46}$, trong khi mômen bậc hai chỉ cho $10^{-1.05}$.

::: figure fig:jsn-tail {fig=d4-jsn-tail width=1}
Các cận cho $\log_{10} \mathbb{P}(\omega(G(200, 1/2)) < k)$ với $k = 5, \dots, 12$. Cận Janson (xanh lam) giảm từ $-0.009$ tại $k = 12$ xuống $-21.25$ tại $k = 5$, và bằng $-2.46$ tại đường nét đứt $k = 8 = k_0 - 3$. Cận $1/\mu + \Delta/\mu^2$ của mômen bậc hai (cam) chỉ giảm xuống $-1.99$, và bằng $0$ khi $k \ge 11$, vì khi đó $1/\mu + \Delta/\mu^2 \ge 1$. Các chấm rỗng là cận dưới Harris, bằng $-4.67$ tại $k = 11$ và $-0.036$ tại $k = 12$; với $k \le 10$ nó nằm dưới $-22$.
:::

## Số độc lập

Đồ thị bù của $G(n, 1/2)$ vẫn là $G(n, 1/2)$, và phép lấy bù biến các tập độc lập của một đồ thị thành các clique của đồ thị bù. Vậy số độc lập $\alpha(G(n, 1/2))$ có cùng phân phối với $\omega(G(n, 1/2))$.

::: corollary cor:jsn-independence-number (Số độc lập của G(n, 1/2)) {lean="none: rests on thm:jsn-clique-tail"}
Với mọi $n$ đủ lớn,
$$ \mathbb{P}\big( k_0 - 3 \le \alpha(G(n, 1/2)) \le k_0 + 1 \big) \ge 1 - n^{-1/2} - \exp\Big( -\frac{n^2}{6 (2 \log_2 n + 1)^8} \Big) . $$
Nói riêng, whp $\alpha(G(n, 1/2)) < 2 \log_2 n + 2$.
:::

::: proof
Theo mômen bậc nhất, $\mathbb{P}(\alpha \ge k_0 + 2) \le f(k_0 + 2)$. Phần 1 của @prop:smm-clique-k0 áp dụng được tại $k_0 + 1 \ge \frac32 \log_2 n$, nên $f(k_0 + 2) \le n^{-1/2} f(k_0 + 1) < n^{-1/2}$. Phía dưới là @thm:jsn-clique-tail áp dụng cho đồ thị bù. Khẳng định cuối suy ra từ $k_0 < 2 \log_2 n + 1$.
:::

Phía trên chỉ có một cận đa thức. Một clique lớn hơn $k_0$ chỉ cần một tập hiếm, và mômen bậc nhất là chặt cho nó. Việc thiếu clique đòi hỏi cả khoảng $n^3$ tập đều thất bại, và bất đẳng thức Janson cho thấy điều này khó xảy ra hơn nhiều.

::: check chk:jsn-clique
1. Với $n = 200$, chương trình của @fig:jsn-tail thấy $\Delta \ge \mu$ tại $k = 8$. Nó dùng dạng nào của cận ở đó?
2. Hãy chứng minh rằng đồ thị bù của $G(n, 1/2)$ có phân phối của $G(n, 1/2)$.
3. Trong chứng minh của @thm:jsn-clique-tail, tại sao $k = k_0 - 3$ cho $\mu$ lớn hơn so với $k = k_0$?
:::
