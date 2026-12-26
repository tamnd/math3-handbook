---
title: "Đồng nhất thức Vaughan"
source: content/T3-analytic-number-theory/09-exponential-sums/06-anex-vaughan.md
source_hash: "9b214f01"
translator: agent
reviewed_by: ""
---

Thừa số $\Lambda(n)$ không trơn, nên ta không thể so sánh các số hạng kề nhau. Nhưng $\Lambda(n) = \sum_{d \mid n} \mu(d) \log \frac nd$ (@ex:arf-mangoldt-inversion). Với một ước nhỏ $d$, các số $m = \frac nd$ lấp đầy một khoảng dài, và tổng theo $m$ là tổng của một cấp số nhân. Với $d$ gần $N$ chỉ có vài giá trị $m$, và phương pháp này thất bại. Đồng nhất thức Vaughan thay phần có $d$ lớn bằng một tổng có cấu trúc khác.

## Đồng nhất thức

Với một hàm số học $f$ và một số $U \ge 1$, đặt $f_{\le U}(n) = f(n)$ khi $n \le U$ và bằng 0 khi $n > U$, rồi đặt $f_{> U} = f - f_{\le U}$.

::: theorem thm:anex-vaughan (Đồng nhất thức Vaughan)
Cho $U, V \ge 1$. Với mọi số nguyên $n \ge 1$
$$ \Lambda(n) = \Lambda_{\le U}(n) + \sum_{\substack{d \mid n \\ d \le V}} \mu(d) \log \frac nd - \sum_{\substack{md \mid n \\ m \le U, \ d \le V}} \Lambda(m) \mu(d) + \sum_{\substack{mk = n \\ m > U, \ k > V}} \Lambda(m) \sum_{\substack{d \mid k \\ d > V}} \mu(d) . $$ {#eq:anex-vaughan}
:::

::: proof
Tích chập có tính giao hoán và kết hợp (@prop:arf-convolution-rules), và $\mu * \mathbf 1 = \delta$, hàm có $\delta(1) = 1$ và $\delta(n) = 0$ với $n > 1$. Vì $\log = \mathbf 1 * \Lambda_{\le U} + \mathbf 1 * \Lambda_{> U}$, hàm $\mu_{\le V} * \log$ bằng $\mu_{\le V} * \mathbf 1 * \Lambda_{\le U} + \mu_{\le V} * \mathbf 1 * \Lambda_{> U}$. Ở đây $\mu_{\le V} * \mathbf 1 = \delta - \mu_{> V} * \mathbf 1$. Vậy số hạng cuối là $\Lambda_{> U} - \mu_{> V} * \mathbf 1 * \Lambda_{> U}$. Giải ra $\Lambda_{> U}$ rồi cộng thêm $\Lambda_{\le U}$:
$$ \Lambda = \Lambda_{\le U} + \mu_{\le V} * \log - \Lambda_{\le U} * \mu_{\le V} * \mathbf 1 + \Lambda_{> U} * (\mu_{> V} * \mathbf 1) . $$
Đây là @eq:anex-vaughan. Hàm $\mu_{> V} * \mathbf 1$ bằng 0 tại mọi $k \le V$, nên trong tổng cuối chỉ có các $k > V$ xuất hiện.
:::

Đây là **đồng nhất thức Vaughan**. Các số $U$ và $V$ được chọn tùy ý. Với $n > U$, số hạng thứ nhất bằng 0. Với $n \le U$, số hạng thứ nhất là $\Lambda(n)$, và ba số hạng kia có tổng bằng 0. Chẳng hạn, cho $U = 3$, $V = 4$ và $n = 25$. Số hạng thứ hai là $\log 25$, vì ước 5 quá lớn đối với nó. Số hạng thứ ba bằng 0, và số hạng thứ tư là $\Lambda(5) \mu(5) = -\log 5$. Tổng là $\log 5 = \Lambda(25)$.

Đồng nhất thức cho $\mu$ có dạng khác.

::: lemma lem:anex-vaughan-mobius (Đồng nhất thức cho hàm Möbius)
Cho $U, V \ge 1$. Với mọi số nguyên $n \ge 1$
$$ \mu(n) = \mu_{\le U}(n) + \mu_{\le V}(n) - \sum_{\substack{md \mid n \\ m \le U, \ d \le V}} \mu(m) \mu(d) + \sum_{\substack{mk = n \\ m > U, \ k > V}} \mu(m) \sum_{\substack{d \mid k \\ d > V}} \mu(d) . $$ {#eq:anex-vaughan-mobius}
:::

::: proof
Khai triển $(\mu - \mu_{\le U}) * (\mu - \mu_{\le V}) * \mathbf 1$ và dùng $\mu * \mathbf 1 = \delta$. Ta được $\mu - \mu_{\le V} - \mu_{\le U} + \mu_{\le U} * \mu_{\le V} * \mathbf 1$. Vế trái là $\mu_{> U} * (\mu_{> V} * \mathbf 1)$.
:::

Ở đây không có lôgarit, và với $n > \max(U, V)$ chỉ còn lại hai số hạng cuối.

## Hai loại tổng

Nhân @eq:anex-vaughan với $e(n\alpha)$ và cộng theo $n \le N$. Kết quả là tổng của bốn tổng. Tổng thứ hai và tổng thứ ba có dạng
$$ \sum_{d \le D} a_d \sum_{m \le N/d} g(m) \, e(dm\alpha) $$ {#eq:anex-type-one}
với $g = \log$ và $D = V$, hoặc với $g = 1$ và $D = UV$. Đây là một **tổng loại I**. Tổng thứ tư có dạng
$$ \sum_{\substack{mn \le N \\ m > U, \ n > V}} a_m b_n \, e(mn\alpha) $$ {#eq:anex-type-two}
với các số $a_m$ và $b_n$ tùy ý. Đây là một **tổng loại II**. Cả hai biến đều lớn. @fig:anex-type-sums cho thấy hai miền này.

::: figure fig:anex-type-sums {fig=t3-anex-type-sums width=0.9}
Các điểm nằm dưới hypebol $mn \le N$. Trái: trong một tổng loại I, biến $d$ nhỏ, và mỗi hàng là một khoảng dài theo $m$. Phải: trong một tổng loại II, $m > U$ và $n > V$, và các dải là những khối $M < m \le 2M$.
:::

::: lemma lem:anex-type-one (Loại I)
Cho $|\alpha - \frac aq| \le \frac{1}{q^2}$ với các số nguyên $a$ và $q \ge 1$ sao cho $\gcd(a, q) = 1$. Cho $N, D \ge 1$ là các số nguyên, và cho $a_1, \dots, a_D$ là các số phức với $|a_d| \le A$. Khi đó
$$ \sum_{d \le D} |a_d| \, \Big|\sum_{m \le N/d} e(dm\alpha) \Big| \le 6A \Big( \frac Nq + D + q \Big) \log 8qD . $$ {#eq:anex-type-one-bound}
Khi thay $e(dm\alpha)$ bằng $\log m \; e(dm\alpha)$, cận này được nhân thêm thừa số $2 \log N$.
:::

::: proof
Theo @lem:anex-geometric, tổng bên trong có giá trị tuyệt đối không vượt quá $\min(\frac Nd, \frac{1}{2 \lVert d\alpha \rVert})$. Dùng @lem:anex-sum-minima (b) với $X = N$ và $M = D$. Với thừa số $\log m$, ta dùng phép lấy tổng từng phần. Nếu $|\sum_{m \le y} z_m| \le Z$ với mọi $y \le Y$, thì $|\sum_{m \le Y} z_m \log m| \le 2 Z \log Y$, vì $\log m$ tăng từ 0 tới nhiều nhất là $\log Y$.
:::

::: lemma lem:anex-type-two (Loại II)
Cho $\alpha$, $a$ và $q$ như trong @lem:anex-type-one. Cho $M$ và $N$ là các số nguyên với $1 \le M \le N$. Cho $a_m$ với $M < m \le 2M$ và $b_n$ với $1 \le n \le \frac NM$ là các số phức. Khi đó
$$ \Big|\sum_{M < m \le 2M} \ \sum_{n \le N/m} a_m b_n \, e(mn\alpha) \Big|^2 \le 3 \sum_m |a_m|^2 \sum_n |b_n|^2 \Big( \frac Nq + M + \frac NM + q \Big) \log 8q . $$ {#eq:anex-type-two-bound}
:::

::: proof
Theo bất đẳng thức Cauchy-Schwarz đối với $m$, vế trái không vượt quá
$$ \sum_m |a_m|^2 \sum_{M < m \le 2M} \Big|\sum_{n \le N/m} b_n \, e(mn\alpha) \Big|^2 = \sum_m |a_m|^2 \sum_{n, n'} b_n \overline{b_{n'}} \sum_{m \in I(n, n')} e(m (n - n') \alpha) . $$
Ở đây $I(n, n')$ là tập các số nguyên thỏa mãn $M < m \le \min(2M, \frac Nn, \frac{N}{n'})$. Đó là một khoảng, và điều kiện $mn \le N$ chỉ có tác dụng như vậy. Theo @lem:anex-geometric, tổng bên trong có giá trị tuyệt đối không vượt quá $\min(M, \frac{1}{2 \lVert (n - n') \alpha \rVert})$. Bây giờ $|b_n b_{n'}| \le \frac12 |b_n|^2 + \frac12 |b_{n'}|^2$, và cận này đối xứng theo $n$ và $n'$. Vậy tổng bội ba không vượt quá
$$ \sum_n |b_n|^2 \cdot \max_n \sum_{n' \le N/M} \min\Big( M, \frac{1}{2 \lVert (n - n') \alpha \rVert} \Big) \le \sum_n |b_n|^2 \Big( \frac{N}{Mq} + 1 \Big) (3M + q \log 8q) $$
theo @lem:anex-sum-minima (a). Khai triển rồi dùng $\log 8q \ge 1$.
:::

Bổ đề chỉ cần các trung bình bình phương của $a_m$ và $b_n$. Nhưng cận này là tầm thường nếu $M$ gần 1 hoặc gần $N$. Đó là lý do ta cần $m > U$ và $n > V$.

::: pitfall pit:anex-hyperbola-condition
Một tổng loại II không phải là tích của hai tổng, vì $mn \le N$ ràng buộc hai biến với nhau. Trong @lem:anex-type-two, điều kiện này chỉ làm một khoảng ngắn đi. Nhưng ta không được bỏ điều kiện đó, cũng không được thay nó bằng $n \le \frac NM$ với mọi $m$ trong khối.
:::

Bốn tổng cộng lại phải bằng $\sum_{n \le N} \Lambda(n) e(n\alpha)$, và đây là một phép thử tốt cho một chương trình.

::: algorithm alg:anex-vaughan-split (Bốn phần của một tổng theo các số nguyên tố)
**Đầu vào:** các số nguyên $N, U, V \ge 1$ và một số thực $\alpha$.

1. Tính $\Lambda(n)$ và $\mu(n)$ với $n \le N$ bằng một sàng.
2. Với $d \le V$, cộng $\mu(d) \log m$ vào phần thứ hai tại $n = dm$, với mọi $m \le \frac Nd$.
3. Với $m \le U$ và $d \le V$, cộng dồn $c(r) = \sum_{md = r} \Lambda(m) \mu(d)$. Trừ $c(r)$ khỏi phần thứ ba tại mọi bội của $r$.
4. Với $k > V$, đặt $g(k) = \sum_{d \mid k, \, d > V} \mu(d)$. Với $m > U$, cộng $\Lambda(m) g(k)$ vào phần thứ tư tại $n = mk$.
5. Phần thứ nhất là $\Lambda(n)$ với $n \le U$. Nhân mỗi phần với $e(n\alpha)$ và cộng theo $n$.

**Đầu ra:** bốn số phức có tổng bằng $\sum_{n \le N} \Lambda(n) e(n\alpha)$.
:::

::: check chk:anex-vaughan
1. Tìm bốn số hạng của @eq:anex-vaughan với $n = 6$ và $U = V = 2$.
2. Với các hệ số bị chặn, giá trị $M$ nào cho cận tốt nhất trong @lem:anex-type-two?
:::
