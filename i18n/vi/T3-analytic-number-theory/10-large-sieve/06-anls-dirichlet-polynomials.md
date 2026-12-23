---
title: "Đa thức Dirichlet"
source: content/T3-analytic-number-theory/10-large-sieve/06-anls-dirichlet-polynomials.md
source_hash: "7b0dccb0"
translator: agent
reviewed_by: ""
---

Các số $n^{-it}$ là các sóng theo biến $t$, với các tần số $\log n$. Khe ngay sau $\log n$ vào khoảng $\frac1n$. Đây là lý do của các trọng số trong phần 2 của @thm:anls-hilbert.

## Giá trị trung bình

Một **đa thức Dirichlet** là một tổng hữu hạn $D(s) = \sum_{n \le N} a_n n^{-s}$ với các hệ số phức. Ta xét nó trên đường thẳng $s = it$. Một đường thẳng khác $s = \sigma + it$ đổi $a_n$ thành $a_n n^{-\sigma}$.

::: theorem thm:anls-mean-value (Giá trị trung bình của một đa thức Dirichlet)
Với mọi số phức $a_1, \dots, a_N$, mọi số thực $T_0$ và mọi $T > 0$ ta có
$$ \Big| \int_{T_0}^{T_0 + T} \Big| \sum_{n \le N} a_n n^{-it} \Big|^2 dt - T \sum_{n \le N} |a_n|^2 \Big| \le 4\pi \sum_{n \le N} (n + 1) |a_n|^2 . $$ {#eq:anls-mean-value}
Vậy tích phân là $\sum_{n \le N} |a_n|^2 (T + O(n))$ với một hằng số tuyệt đối.
:::

::: proof
Hãy nhân ra. Các số hạng với $m = n$ cho $T \sum |a_n|^2$. Với $m \ne n$, tích phân của $a_m \overline{a_n} \, e^{-it(\log m - \log n)}$ là
$$ i \, \frac{a_m \overline{a_n} \, e^{-iT_1(\log m - \log n)} - a_m \overline{a_n} \, e^{-iT_0(\log m - \log n)}}{\log m - \log n} , \qquad T_1 = T_0 + T . $$
Vậy tổng của các số hạng này là một hiệu của hai dạng như trong @thm:anls-hilbert, với $\lambda_n = \log n$ và các hệ số $a_n n^{-iT_1}$ và $a_n n^{-iT_0}$. Với $m > n$ ta có $\log m - \log n \ge \log(1 + \frac1n) \ge \frac1{n + 1}$. Vậy ta có thể lấy $\delta_n = \frac1{n + 1}$. Theo phần 2, mỗi dạng có giá trị tuyệt đối không vượt quá $2\pi \sum (n + 1)|a_n|^2$.
:::

## Trung bình bình phương của ζ trên đường tới hạn

Chương 2 tìm trung bình của $|\zeta(\sigma + it)|^2$ với $\sigma > \frac12$. Trên đường thẳng $\sigma = \frac12$, tổng $\sum \frac1n$ phân kỳ, và trung bình tăng lên.

::: theorem thm:anls-zeta-mean-square (Trung bình bình phương trên đường tới hạn)
Với $T \ge 2$ ta có $\int_0^T |\zeta(\frac12 + it)|^2 \, dt = T \log T + O(T)$ với một hằng số tuyệt đối.
:::

::: proof
Cho $T \ge 1$ và $T \le t \le 2T$. Theo @lem:anzf-approximation với $x = T$, ta có
$$ \zeta(\tfrac12 + it) = D(t) + E(t) , \quad D(t) = \sum_{n \le T} n^{-1/2 - it} , \quad E(t) = \frac{T^{1/2 - it}}{-\frac12 + it} + O(T^{-1/2}) . $$
Vì $|{-\frac12} + it| \ge T$, ta có $E(t) = O(T^{-1/2})$ trên cả khoảng. Theo @thm:anls-mean-value và @prop:ands-basic-sums,
$$ \int_T^{2T} |D(t)|^2 \, dt = \sum_{n \le T} \frac1n (T + O(n)) = T \log T + O(T) . $$
Ngoài ra $\int_T^{2T} |E|^2 = O(1)$. Theo bất đẳng thức Cauchy-Schwarz, các số hạng hỗn hợp là $O((T \log 2T)^{1/2}) = O(T)$. Vậy
$$ \int_T^{2T} |\zeta(\tfrac12 + it)|^2 \, dt = T \log T + O(T) \quad\text{với } T \ge 1 . $$ {#eq:anls-dyadic}
Bây giờ cho $T \ge 2$, và gọi $J$ là số nguyên với $1 \le 2^{-J} T < 2$. Ta dùng @eq:anls-dyadic cho $2^{-1}T, 2^{-2}T, \dots, 2^{-J}T$. Tích phân trên $[2^{-J}T, T]$ là
$$ \sum_{j = 1}^J \big(2^{-j} T (\log T - j \log 2) + O(2^{-j} T)\big) = T \log T + O(T) , $$
vì $\sum_{j \le J} 2^{-j} = 1 - 2^{-J}$ với $2^{-J} T < 2$, và $\sum j 2^{-j}$ hội tụ. Tích phân trên phần còn lại của $[0, T]$ bị chặn.
:::

| $T$ | $\int_0^T \lvert \zeta(\frac12 + it) \rvert^2 \, dt$ | $T \log T$ | $T (\log \frac T{2\pi} + 2\gamma - 1)$ |
| --- | --- | --- | --- |
| 100 | 295.6 | 460.5 | 292.2 |
| 500 | 2276.4 | 3107.3 | 2265.6 |
| 1000 | 5212.5 | 6907.8 | 5224.3 |

Ta thấy rõ sai số $O(T)$. Cột cuối có thêm số hạng tiếp theo của công thức tiệm cận. Ta trích dẫn số hạng này từ [@titchmarsh1986, Chương 7]. @fig:anls-mean-square cho thấy cả hai.

::: figure fig:anls-mean-square {fig=t3-anls-mean-square width=0.85}
Nét liền: tích phân của $|\zeta(\frac12 + it)|^2$ từ 0 đến $T$. Nét đứt: số hạng chính $T \log T$. Chấm chấm: số hạng chính cùng với số hạng tiếp theo, $T(\log \frac T{2\pi} + 2\gamma - 1)$. Đường nét liền và đường chấm chấm gần như trùng nhau.
:::

::: check chk:anls-dirichlet-polynomials
1. Với những độ dài $N$ nào của đa thức thì @thm:anls-mean-value cho một công thức tiệm cận khi $a_n = 1$?
2. Trong chứng minh của @thm:anls-zeta-mean-square, vì sao ta không lấy $x = T$ trên cả khoảng $[0, T]$?
:::
