---
title: Lời giải
source: content/T1-elementary-number-theory/10-chebyshev-bertrand/solutions.md
source_hash: "616a1acb"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cheb-counting
1. $\pi(50) = 15$. $\theta(12) = \log(2 \cdot 3 \cdot 5 \cdot 7 \cdot 11) = \log 2310$, và $\psi(12) = \log(2^3 \cdot 3^2 \cdot 5 \cdot 7 \cdot 11) = \log 27720$.
2. Với $n = 6$: $722, 723, 724, 725, 726$. Dãy năm hợp số liên tiếp nhỏ nhất là $24, 25, 26, 27, 28$, nằm giữa hai số nguyên tố 23 và 29.
3. $\psi(x) - \theta(x)$ là tổng của $\log p$ trên các lũy thừa nguyên tố $p^k \leq x$ với $k \geq 2$. Một $p$ như vậy có $p \leq \sqrt x$, nên có nhiều nhất $\sqrt x$ số nguyên tố như thế. Mỗi số có nhiều nhất $\log x/\log p$ lũy thừa không vượt quá $x$, nên nó đóng góp nhiều nhất $\log x$.
:::

::: answer chk:cheb-legendre-formula
1. $33 + 11 + 3 + 1 = 48$. Trong cơ số 3, $100 = 10201_3$, nên $s_3(100) = 4$ và $(100 - 4)/2 = 48$.
2. $v_5(1000!) = 200 + 40 + 8 + 1 = 249$, và $v_2$ lớn hơn, nên có 249 chữ số 0.
3. $16 + 16 = 10000_2 + 10000_2$ có một lần nhớ, nên $v_2\binom{32}{16} = 1$. $9 + 9 = 100_3 + 100_3 = 200_3$ không có lần nhớ nào, nên $v_3\binom{18}{9} = 0$.
:::

::: answer chk:cheb-central
1. $184756 = 2^2 \cdot 11 \cdot 13 \cdot 17 \cdot 19$. (1) $2^2 \leq 20$. (2) Các số nguyên tố lớn hơn $\sqrt{20}$ xuất hiện nhiều nhất một lần. (3) Các số nguyên tố trong $(10, 20]$ là 11, 13, 17 và 19, mỗi số xuất hiện một lần. (4) Số nguyên tố 7 nằm trong $(20/3, 10]$ và không phải là ước.
2. $\binom{2n}{n} = \binom{2n - 1}{n - 1} + \binom{2n - 1}{n} = 2\binom{2n - 1}{n - 1}$, vì hai số hạng bằng nhau theo tính đối xứng.
3. Chỉ các số nguyên tố $p \leq 10$ mới có thể xuất hiện nhiều hơn một lần. Theo định lý Kummer, $v_2 = 3$, $v_3 = 4$, $v_5 = 0$ và $v_7 = 0$. Vậy đó là 2 và 3.
:::

::: answer chk:cheb-bounds
1. Với $n = 100$: $7.5 \leq 25 < 86.9$. Với $n = 1000$: $50.2 \leq 168 < 579.1$.
2. $\binom{3}{1} = 3 \leq 4$, $\binom{5}{2} = 10 \leq 16$ và $\binom{7}{3} = 35 \leq 64$.
3. $\pi(n)/n < 4/\log n$, và $4/\log n \to 0$.
:::

::: answer chk:cheb-bertrand
1. 11, 101 và 1009.
2. 1259, 2503 và 5003. Mỗi số đều là số nguyên tố, và $1259 < 1262$, $2503 < 2518$ và $5003 < 5006$.
3. Áp dụng định lý với $n = 10^{d - 1}$. Số nguyên tố nằm trong $(10^{d - 1}, 2 \cdot 10^{d - 1}]$, và các số này có $d$ chữ số.
:::

::: answer chk:cheb-reciprocals
1. $\sum_{p \leq 30} 1/p = 1.533$, trong khi $\log \log 30 - 1 = 0.224$ và $\log \log 30 + M = 1.486$.
2. Tích này bằng $1/P(x)$, và chứng minh cho thấy $P(x) > \log x$.
3. Mỗi số hạng không vượt quá $1/n^2$ với $n = p$, và $\sum 1/n^2$ hội tụ.
:::

::: answer chk:cheb-progressions
1. $\Phi_3 = x^2 + x + 1$, $\Phi_6 = x^2 - x + 1$ và $\Phi_8 = x^4 + 1$, có bậc lần lượt là $2 = \varphi(3)$, $2 = \varphi(6)$ và $4 = \varphi(8)$.
2. $\Phi_6(2) = 3$ và $\Phi_6(5) = 21 = 3 \cdot 7$. Số nguyên tố 7 thỏa $\equiv 1 \pmod 6$. Số nguyên tố 3 thì không, nhưng nó chia hết $n = 6$, và @prop:cheb-cyclotomic-divisors loại trừ các số nguyên tố như vậy.
3. $P = 4$ và $\Phi_4(4) = 17$, một số nguyên tố $\equiv 1 \pmod 4$.
:::

## Bài tập

::: solution exr:cheb-small-values
$\pi(30) = 10$. $\theta(30) = \log(2 \cdot 3 \cdots 29) = \log 6469693230$. Các lũy thừa nguyên tố $p^k \leq 30$ với $k \geq 2$ là $4, 8, 16, 9, 27, 25$, nên $\psi(30) = \log(2^4 \cdot 3^3 \cdot 5^2 \cdot 7 \cdot 11 \cdots 29) = \log 2329089562800$. Bội chung nhỏ nhất chứa mỗi số nguyên tố với lũy thừa cao nhất không vượt quá 30, và đó chính là tích trên.
:::

::: solution exr:cheb-legendre-guess
Với $x = 10^3$, $10^6$ và $10^9$, $x/\log x$ bằng $145$, $72382$ và $48254942$, còn biểu thức của Legendre cho $172$, $78543$ và $50917519$. Các giá trị thực sự là 168, 78498 và 50847534. Công thức của Legendre gần hơn. Tại $10^9$ nó lớn hơn $0.14$ phần trăm, còn $x/\log x$ nhỏ hơn $5.1$ phần trăm.
:::

::: solution exr:cheb-factorial-zeros
Theo @chk:cheb-legendre-formula, $1000!$ tận cùng bằng 249 chữ số 0. Tiếp theo, $v_7(1000!) = 142 + 20 + 2 = 164$. Trong cơ số 7, $1000 = 2626_7$, nên $s_7(1000) = 16$ và $(1000 - 16)/6 = 164$.
:::

::: solution exr:cheb-legendre-digits
Đặt $p = 2$ trong @thm:cheb-legendre-formula. Vì $s_2(n) \geq 1$ với $n \geq 1$, ta có $v_2(n!) \leq n - 1 < n$. Đẳng thức $v_2(n!) = n - 1$ nghĩa là $s_2(n) = 1$, tức là $n$ có một chữ số nhị phân 1 duy nhất, nên $n$ là một lũy thừa của 2.
:::

::: solution exr:cheb-kummer-rows
Theo @prop:cheb-kummer, $\binom{n}{k}$ lẻ khi $k + (n - k)$ không có lần nhớ nào trong cơ số 2. Điều này xảy ra khi và chỉ khi các chữ số nhị phân 1 của $k$ nằm trong số các chữ số 1 của $n$, và khi đó $n - k$ có các chữ số 1 còn lại. Vậy các phần tử lẻ tương ứng với các tập con của tập $s_2(n)$ chữ số 1 của $n$, và có $2^{s_2(n)}$ phần tử như vậy. Mọi phần tử đều lẻ khi $2^{s_2(n)} = n + 1$, tức là $n = 2^m - 1$. Hàng $30 = 11110_2$ có 16 phần tử lẻ, và hàng $31 = 11111_2$ có 32.
:::

::: solution exr:cheb-central-lower
Với $n = 1$ cả hai vế đều bằng 2. Tỉ số của hai số hạng liên tiếp là $\binom{2n + 2}{n + 1}/\binom{2n}{n} = (2n + 1)(2n + 2)/(n + 1)^2 = 2(2n + 1)/(n + 1)$. Chỉ cần tỉ số này ít nhất là $4\sqrt n/\sqrt{n + 1}$, tức là $(2n + 1)^2 \geq 4n(n + 1)$, và điều này chính là $1 \geq 0$. Cận này tốt hơn $4^n/(2n)$ một thừa số $\sqrt n$.
:::

::: solution exr:cheb-lcm
Số mũ của $p$ trong $\operatorname{lcm}(1, \dots, n)$ là số $k$ lớn nhất với $p^k \leq n$, cũng chính là số các $k \geq 1$ với $p^k \leq n$. Vậy $\log \operatorname{lcm}(1, \dots, n) = \sum_p \sum_{p^k \leq n} \log p = \psi(n)$. Theo @prop:cheb-central-primes (1), $p^{v_p(N)} \leq 2n$ với $N = \binom{2n}{n}$, nên $v_p(N)$ không vượt quá số mũ của $p$ trong $\operatorname{lcm}(1, \dots, 2n)$. Do đó $N$ chia hết số này, và $\psi(2n) \geq \log N \geq n \log 4 - \log 2n$ theo @prop:cheb-central-bounds.
:::

::: solution exr:cheb-theta-pi
Theo @chk:cheb-counting, $\theta(x) \leq \psi(x) \leq \theta(x) + \sqrt x \log x$, và $\sqrt x \log x / x \to 0$. Vậy $\theta(x)/x \to 1$ khi và chỉ khi $\psi(x)/x \to 1$. Tiếp theo, $\theta(x) \leq \pi(x) \log x$. Theo chiều ngược lại, gợi ý cho
$$
\frac{\theta(x)}{x} \geq (1 - \varepsilon) \Big( \frac{\pi(x) \log x}{x} - \frac{\log x}{x^{\varepsilon}} \Big) ,
$$
và $\log x / x^\varepsilon \to 0$. Nếu $\pi(x) \log x/x \to 1$, thì $\limsup \theta(x)/x \leq 1$ và $\liminf \theta(x)/x \geq 1 - \varepsilon$ với mọi $\varepsilon$, nên $\theta(x)/x \to 1$. Nếu $\theta(x)/x \to 1$, thì $\liminf \pi(x) \log x/x \geq 1$ và $\limsup \pi(x)\log x/x \leq 1/(1 - \varepsilon)$ với mọi $\varepsilon$.
:::

::: solution exr:cheb-nth-prime
Viết $p = p_k$, khi đó $\pi(p) = k$. Cận trên của @thm:cheb-bounds cho $k < 4p/\log p$. Vì $p \geq k$, ta có $p > \frac14 k \log p \geq \frac14 k \log k$. Cận dưới cho $k \geq c\, p/\log p$ với $c = \frac12 \log 2$. Vì $\log p \leq \sqrt p$, ta có $p/\log p \geq \sqrt p$, nên $\sqrt p \leq k/c$ và $\log p \leq 2 \log(k/c)$. Khi đó $p \leq (k/c) \log p \leq (2k/c) \log(k/c)$, và $\log(k/c) \leq \log k + \log(1/c) \leq 3 \log k$ với $k \geq 2$. Vậy $b = 6/c$ thỏa mãn.
:::

::: solution exr:cheb-factorial-square
Viết $n = 2m$ hoặc $n = 2m + 1$ với $m \geq 1$. Theo @thm:cheb-bertrand có một số nguyên tố $p$ với $m < p \leq 2m \leq n$. Khi đó $p \geq m + 1 > n/2$, nên $2p > n$ và $v_p(n!) = 1$. Số mũ 1 là số lẻ, nên $n!$ không phải là số chính phương.
:::

::: solution exr:cheb-harmonic-integer
Như trong @exr:cheb-factorial-square, có một số nguyên tố $p$ với $n/2 < p \leq n$. Nó là bội duy nhất của $p$ không vượt quá $n$. Đặt $L = \operatorname{lcm}(1, \dots, n)$, khi đó $v_p(L) = 1$. Trong $L \cdot H(n) = \sum_{k \leq n} L/k$, mọi số hạng với $k \neq p$ đều là bội của $p$, còn số hạng $L/p$ thì không. Vậy $p \nmid L \cdot H(n)$. Nếu $H(n)$ là số nguyên, thì $L \cdot H(n)$ sẽ là bội của $L$, do đó là bội của $p$.
:::

::: solution exr:cheb-erdos-reciprocals
Số các số $n \leq N$ chia hết cho $p_i$ là $\lfloor N/p_i \rfloor \leq N/p_i$. Lấy tổng theo $i > k$, có ít hơn $N/2$ số có một ước như vậy. Mọi số $n \leq N$ còn lại có dạng $n = r s^2$ với $r$ không có ước chính phương. Thừa số $r$ là tích của một số trong các số $p_1, \dots, p_k$, nên có nhiều nhất $2^k$ cách chọn, và $s \leq \sqrt N$. Vậy có nhiều nhất $2^k \sqrt N$ số $n$ như vậy. Do đó $N < N/2 + 2^k \sqrt N$, tức là $\sqrt N < 2^{k + 1}$. Với $N = 4^{k + 1}$ điều này sai.
:::

::: solution exr:cheb-cyclotomic-compute
$\Phi_8 = x^4 + 1$, $\Phi_9 = x^6 + x^3 + 1$, $\Phi_{10} = x^4 - x^3 + x^2 - x + 1$ và $\Phi_{12} = x^4 - x^2 + 1$. Khi đó $\Phi_3(x^3) = x^6 + x^3 + 1 = \Phi_9(x)$, và $\Phi_5(-x) = x^4 - x^3 + x^2 - x + 1 = \Phi_{10}(x)$.
:::

::: solution exr:cheb-run-proof
Với $n = 4$, $P = 4$ cho $\Phi_4(4) = 17$. Với danh sách $\{17\}$, $P = 68$ và $\Phi_4(68) = 4625 = 5^3 \cdot 37$. Cả 5 và 37 đều $\equiv 1 \pmod 4$ và đều mới. Với $n = 3$, $\Phi_3(3) = 13$. Với $n = 5$, $\Phi_5(5) = 781 = 11 \cdot 71$, và cả hai số đều $\equiv 1 \pmod 5$.
:::

::: solution exr:cheb-five-mod-six
Gọi $p_1, \dots, p_r$ là các số nguyên tố $\equiv 5 \pmod 6$, và đặt $N = 6 p_1 \cdots p_r - 1$. Khi đó $N \equiv 5 \pmod 6$, nên $N$ lẻ và không là bội của 3. Mọi ước nguyên tố của $N$ đều $\equiv 1$ hoặc $5 \pmod 6$. Nếu tất cả đều $\equiv 1$, thì $N \equiv 1$. Vậy có một ước nguyên tố $q \equiv 5 \pmod 6$, và $q \neq p_i$ vì $N \equiv -1 \pmod{p_i}$. Với lớp $1 \pmod 6$, một số $\equiv 1 \pmod 6$ có thể là tích của các số nguyên tố $\equiv 5 \pmod 6$, như $25 = 5 \cdot 5$, nên không có ước nào thuộc lớp cần tìm buộc phải xuất hiện.
:::

::: solution exr:cheb-chebyshev-source
Theo @ex:arf-mangoldt-inversion, $\log m = \sum_{d \mid m} \Lambda(d)$. Vậy $T(x) = \sum_{m \leq x} \sum_{d \mid m} \Lambda(d)$. Đếm các cặp $(d, n)$ với $dn \leq x$ theo $n$ trước, ta được $T(x) = \sum_{n \leq x} \psi(x/n)$. Khi đó $U(x) = \sum_n c_n \psi(x/n)$, với $c_n = 1 + [30 \mid n] - [2 \mid n] - [3 \mid n] - [5 \mid n]$. Các tổng riêng của $c_n$ bằng 0 hoặc 1, bằng 1 với $n \leq 5$ và bằng 0 với $n = 6$. Vì $\psi(x/n)$ giảm theo $n$, phép lấy tổng từng phần cho $\psi(x) - \psi(x/6) \leq U(x) \leq \psi(x)$. Công thức Stirling cho $T(x) = x \log x - x + O(\log x)$. Các số hạng trong $x \log x - x$ triệt tiêu, vì $1 + \frac{1}{30} - \frac12 - \frac13 - \frac15 = 0$, và phần còn lại là $Ax + O(\log x)$ với $A = 0.92129$. Vậy $\psi(x) \geq U(x) \geq Ax - O(\log x)$. Ngoài ra $\psi(x) - \psi(x/6) \leq Ax + O(\log x)$. Cộng bất đẳng thức này tại $x, x/6, x/36, \dots$ ta được $\psi(x) \leq \frac65 Ax + O(\log^2 x)$, và $\frac65 A = 1.10555$ [@chebyshev1852].
:::

::: solution exr:cheb-gaps-compute
$\pi(10^9) = 50847534$, và phần kiểm thử của gói kiểm tra giá trị này trong vài giây. Khoảng cách dài nhất dưới $10^6$ là 114, từ 492113 đến 492227. Tỉ số lớn nhất là $(1361 - 1327)/1327 = 34/1327 \approx 0.026$. Bertrand cho phép tỉ số lên tới 1, nên trong khoảng này cận đó còn rất xa mới chặt.
:::
