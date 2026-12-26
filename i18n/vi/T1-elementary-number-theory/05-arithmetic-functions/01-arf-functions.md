---
title: Hàm số học
source: content/T1-elementary-number-theory/05-arithmetic-functions/01-arf-functions.md
source_hash: "9e2c91a1"
translator: agent
reviewed_by: ""
---

$n$ có bao nhiêu ước, tổng của chúng bằng bao nhiêu, có bao nhiêu số không vượt quá $n$ nguyên tố cùng nhau với $n$? Mỗi câu hỏi cho một hàm của $n$.

::: definition def:arf-arithmetic-function (Hàm số học)
Một **hàm số học** là một hàm $f$ từ tập các số nguyên dương vào tập các số phức.
:::

::: lean def:arf-arithmetic-function
:::

Phần lớn các hàm của ta nhận giá trị nguyên. Trong chương này, $d \mid n$ dưới một dấu tổng hay dấu tích nghĩa là $d$ chạy qua các ước dương của $n$, và $p$ luôn chỉ một số nguyên tố.

## Các hàm ước

Các ví dụ đầu tiên đếm và cộng các ước của $n$. **Hàm số ước** $\tau(n)$ là số các ước dương của $n$, và **hàm tổng các ước** $\sigma(n)$ là tổng của chúng:
$$
\tau(n) = \sum_{d \mid n} 1, \qquad \sigma(n) = \sum_{d \mid n} d, \qquad \sigma_k(n) = \sum_{d \mid n} d^k .
$$
Hàm thứ ba cộng các lũy thừa bậc $k$, nên $\tau = \sigma_0$ và $\sigma = \sigma_1$. Ví dụ, các ước của 12 là $1, 2, 3, 4, 6, 12$, nên $\tau(12) = 6$, $\sigma(12) = 28$ và $\sigma_2(12) = 1 + 4 + 9 + 16 + 36 + 144 = 210$. Một số sách viết $d(n)$ thay cho $\tau(n)$.

Theo @prop:pc-divisors, các ước của $n = p_1^{a_1} \cdots p_r^{a_r}$ là các tích $p_1^{b_1} \cdots p_r^{b_r}$ với $0 \leq b_i \leq a_i$. Vậy $\tau(n) = (a_1 + 1) \cdots (a_r + 1)$, như F1 đã yêu cầu bạn chứng minh trong @exr:pc-divisor-count. @sec:arf-multiplicative chứng minh công thức này và công thức cho $\sigma$ theo một cách dùng được cho nhiều hàm cùng lúc.

## Đếm các thừa số nguyên tố

Hai hàm đếm các thừa số nguyên tố của $n$. Gọi $\omega(n)$ là số các số nguyên tố phân biệt chia hết $n$, và $\Omega(n)$ là số các thừa số nguyên tố tính cả bội. Với $n = p_1^{a_1} \cdots p_r^{a_r}$,
$$
\omega(n) = r, \qquad \Omega(n) = a_1 + \dots + a_r .
$$
Vậy $\omega(12) = 2$ và $\Omega(12) = 3$, vì $12 = 2 \cdot 2 \cdot 3$. Luôn có $\omega(n) \leq \Omega(n)$, và dấu bằng xảy ra khi và chỉ khi không có số chính phương nào lớn hơn 1 chia hết $n$. Một số $n$ như vậy được gọi là không có ước chính phương. Các số $1, 2, 3, 5, 6, 7, 10, 11$ không có ước chính phương, còn $4, 8, 9, 12$ thì có.

## Các hàm Möbius, Liouville và von Mangoldt

Ba hàm tiếp theo thoạt nhìn có vẻ lạ. Công dụng của chúng sẽ rõ trong @sec:arf-mobius và trong Chương 10.

::: definition def:arf-mobius (Hàm Möbius)
Với một số nguyên dương $n$, đặt
$$
\mu(n) = \begin{cases} 1 & \text{if } n = 1, \\ (-1)^r & \text{if } n = p_1 p_2 \cdots p_r \text{ with distinct primes } p_i, \\ 0 & \text{if } p^2 \mid n \text{ for some prime } p. \end{cases}
$$
:::

::: lean def:arf-mobius
:::

Hàm $\mu$ này là **hàm Möbius**. Nó bằng 0 trên các số có ước chính phương lớn hơn 1, và trên một số $n$ không có ước chính phương, nó bằng $(-1)^{\omega(n)}$. Vậy $\mu(2) = \mu(3) = -1$, $\mu(6) = 1$, $\mu(4) = 0$ và $\mu(30) = -1$. @fig:arf-mobius trong @sec:arf-mobius cho thấy các giá trị của nó đến 100.

**Hàm Liouville** là $\lambda(n) = (-1)^{\Omega(n)}$. Nó trùng với $\mu$ trên các số không có ước chính phương, nhưng nó không bao giờ bằng 0: $\lambda(4) = 1$ và $\lambda(12) = -1$. **Hàm von Mangoldt** là
$$
\Lambda(n) = \begin{cases} \log p & \text{if } n = p^k \text{ for a prime } p \text{ and some } k \geq 1, \\ 0 & \text{otherwise.} \end{cases}
$$
Ở đây $\log$ là lôgarit tự nhiên. Vậy $\Lambda(8) = \log 2$, $\Lambda(9) = \log 3$ và $\Lambda(12) = 0$. Tổng của $\Lambda(n)$ trên $n \leq x$ đo các số nguyên tố đến $x$, và Chương 10 dùng nó để chứng minh các cận của Chebyshev.

Bảng sau liệt kê các hàm của mục này với $n \leq 12$.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\tau(n)$ | 1 | 2 | 2 | 3 | 2 | 4 | 2 | 4 | 3 | 4 | 2 | 6 |
| $\sigma(n)$ | 1 | 3 | 4 | 7 | 6 | 12 | 8 | 15 | 13 | 18 | 12 | 28 |
| $\varphi(n)$ | 1 | 1 | 2 | 2 | 4 | 2 | 6 | 4 | 6 | 4 | 10 | 4 |
| $\omega(n)$ | 0 | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 2 | 1 | 2 |
| $\Omega(n)$ | 0 | 1 | 1 | 2 | 1 | 2 | 1 | 3 | 2 | 2 | 1 | 3 |
| $\mu(n)$ | 1 | $-1$ | $-1$ | 0 | $-1$ | 1 | $-1$ | 0 | 0 | 1 | $-1$ | 0 |
| $\lambda(n)$ | 1 | $-1$ | $-1$ | 1 | $-1$ | 1 | $-1$ | $-1$ | 1 | 1 | $-1$ | $-1$ |
| $\Lambda(n)$ | 0 | $\log 2$ | $\log 3$ | $\log 2$ | $\log 5$ | 0 | $\log 7$ | $\log 2$ | $\log 3$ | 0 | $\log 11$ | 0 |

Ba hàm nữa tuy đơn giản nhưng hữu ích trong @sec:arf-convolution. Viết $\mathbf{1}$ cho hàm hằng $\mathbf{1}(n) = 1$, $\mathrm{id}$ cho hàm đồng nhất $\mathrm{id}(n) = n$, và $\varepsilon$ cho hàm với $\varepsilon(1) = 1$ và $\varepsilon(n) = 0$ với $n > 1$.

::: example ex:arf-360 (Mọi hàm tại 360)
Lấy $n = 360 = 2^3 \cdot 3^2 \cdot 5$. Các ước là $2^a 3^b 5^c$ với $a \leq 3$, $b \leq 2$, $c \leq 1$, nên $\tau(360) = 4 \cdot 3 \cdot 2 = 24$. Khai triển tích $(1 + 2 + 4 + 8)(1 + 3 + 9)(1 + 5)$ cho mỗi ước đúng một lần, nên $\sigma(360) = 15 \cdot 13 \cdot 6 = 1170$. Hơn nữa, $\varphi(360) = 360 \cdot \frac12 \cdot \frac23 \cdot \frac45 = 96$, $\omega(360) = 3$, $\Omega(360) = 6$, $\mu(360) = 0$ vì $4 \mid 360$, $\lambda(360) = 1$, và $\Lambda(360) = 0$ vì 360 không phải là lũy thừa của một số nguyên tố.
:::

Để lập bảng các hàm này đến $N$, @alg:arf-sieve trong mục sau tránh việc phân tích từng $n$ ra thừa số.

::: check chk:arf-functions
1. Hãy tính $\tau$, $\sigma$, $\mu$ và $\lambda$ tại 30, 32 và 45.
2. Hãy chứng minh rằng $\mu(n) = \lambda(n)$ khi $n$ không có ước chính phương, và rằng $\mu(n)^2 = 1$ chỉ trong trường hợp này.
3. Với những $n$ nào thì $\Lambda(n) = \log n$?
:::
