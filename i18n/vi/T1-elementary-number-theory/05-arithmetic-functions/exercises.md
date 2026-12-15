---
title: Bài tập
source: content/T1-elementary-number-theory/05-arithmetic-functions/exercises.md
source_hash: "5e85a638"
translator: agent
reviewed_by: ""
---

::: exercise exr:arf-compute {level=1}
Tính $\tau(n)$, $\sigma(n)$, $\varphi(n)$ và $\mu(n)$ với $n = 210$, $1024$ và $2025$.
:::

::: exercise exr:arf-sigma-odd {level=1}
Chứng minh rằng $\sigma(n)$ lẻ khi và chỉ khi $n$ là số chính phương hoặc gấp đôi một số chính phương. Hãy xét $\sigma(p^a)$ với $p$ lẻ và với $p = 2$.
:::

::: exercise exr:arf-convolution-12 {level=2}
Tính $(\mu * \tau)(12)$ và $(\varphi * \sigma)(12)$ theo định nghĩa. Sau đó giải thích giá trị thứ nhất bằng @ex:arf-convolution-examples, và kiểm tra giá trị thứ hai bằng các giá trị tại 4 và 3.
:::

::: exercise exr:arf-amicable {level=2}
Thābit ibn Qurra, vào thế kỷ thứ chín, đã đưa ra quy tắc sau. Cho $k \geq 2$, và giả sử $p = 3 \cdot 2^{k-1} - 1$, $q = 3 \cdot 2^k - 1$ và $r = 9 \cdot 2^{2k-1} - 1$ đều là số nguyên tố. Chứng minh rằng $2^k p q$ và $2^k r$ tạo thành một cặp số thân thiết. Tìm các cặp với $k = 2$ và $k = 4$, và chứng tỏ rằng quy tắc không áp dụng được với $k = 3$.
:::

::: exercise exr:arf-inverse-completely {level=2}
Cho $f$ là hàm nhân tính. Chứng minh rằng $f$ nhân tính hoàn toàn khi và chỉ khi $f^{-1} = \mu f$, tích theo từng điểm. Suy ra nghịch đảo của $\lambda$ là $\mu^2$.
:::

::: exercise exr:arf-liouville-sum {level=2}
Chứng minh rằng $\sum_{d \mid n} \lambda(d)$ bằng 1 khi $n$ là số chính phương và bằng 0 trong trường hợp còn lại.
:::

::: exercise exr:arf-tau-bound {level=2}
Chứng minh rằng $\tau(n) < 2\sqrt{n}$ với mọi $n \geq 1$. Sau đó chứng minh rằng $\tau(n) \leq 4 n^{1/3}$ bằng cách chặn $(a + 1)/p^{a/3}$ với mỗi số nguyên tố $p$. Suy ra $\tau(n) > \sqrt{n}$ chỉ xảy ra với hữu hạn $n$. Một phép tìm kiếm bằng máy tính cho thấy số lớn nhất trong chúng là 1260.
:::

::: exercise exr:arf-even-perfect-digits {level=3}
Cho $n$ là một số hoàn hảo chẵn.

1. Chứng minh rằng chữ số tận cùng của $n$ là 6 hoặc 8.
2. Chứng minh rằng $n \equiv 1 \pmod 9$ với $n \neq 6$. Hãy dùng việc $p$ lẻ và $2^6 \equiv 1 \pmod 9$.
:::

::: exercise exr:arf-mu-floor {level=3}
Chứng minh rằng $\sum_{n \leq x} \mu(n) \lfloor x/n \rfloor = 1$ với mọi số thực $x \geq 1$. Hãy đếm các cặp $(n, m)$ có $nm \leq x$ theo tích của chúng. Suy ra $\big| \sum_{n \leq x} \mu(n)/n \big| \leq 1$.
:::

::: exercise exr:arf-irreducible {level=3}
Gọi $N_p(n)$ là số đa thức bất khả quy monic bậc $n$ modulo $p$, như trong @sec:arf-mobius.

1. Tính $N_2(n)$ với $n \leq 6$ và $N_3(2)$. Liệt kê các đa thức bất khả quy bậc 2 modulo 3.
2. Chứng minh rằng $n N_p(n) > p^n - 2 p^{n/2}$, và suy ra modulo $p$ có đa thức bất khả quy với mọi bậc.
3. Chứng tỏ rằng $n N_p(n)/p^n$ dần tới 1, nên cứ khoảng $n$ đa thức monic bậc $n$ thì có một đa thức bất khả quy.
:::

::: exercise exr:arf-odd-perfect {level=3}
Cho $n$ là một số hoàn hảo lẻ.

1. Chứng minh rằng $\sigma(p^a)/p^a < p/(p - 1)$ với mọi lũy thừa của số nguyên tố, và rằng $\sigma(n)/n < \prod_{p \mid n} p/(p - 1)$.
2. Suy ra $n$ có ít nhất ba ước nguyên tố phân biệt.
3. Giả sử $n$ có đúng ba ước nguyên tố phân biệt $p < q < r$. Chứng minh rằng $p = 3$, $q = 5$ và $r$ bằng 7, 11 hoặc 13.
:::

::: exercise exr:arf-lambert {level=4 source=mobius1832}
Bài tập này đi theo bài báo của Möbius về phép nghịch đảo chuỗi. Hãy làm việc với chuỗi lũy thừa hình thức, hoặc với $x$ thực trong $(0, 1)$ và các tổng hội tụ tuyệt đối. Cho $f(x) = \sum_{n \geq 1} a_n x^n$ và
$$
F(x) = \sum_{m \geq 1} f(x^m) .
$$

1. Chứng minh rằng $F(x) = \sum_{N \geq 1} b_N x^N$ với $b = a * \mathbf{1}$.
2. Chứng minh rằng $f(x) = \sum_{m \geq 1} \mu(m) \, F(x^m)$.
3. Chứng tỏ rằng $\sum_{m \geq 1} x^m/(1 - x^m) = \sum_N \tau(N) x^N$ và $\sum_{m \geq 1} \varphi(m) x^m/(1 - x^m) = x/(1 - x)^2$.
4. Chứng minh rằng $\sum_{m \geq 1} \mu(m) x^m/(1 - x^m) = x$.
:::

::: exercise exr:arf-dirichlet-divisor {level=4 source=hardy2008}
Hãy dùng kết quả từ N1 rằng $H(m) = \log m + \gamma + \delta(m)$ với $|\delta(m)| \leq 1/m$ cho mọi số nguyên $m \geq 1$.

1. Với @prop:arf-hyperbola và $s = \lfloor \sqrt{x} \rfloor$, chứng tỏ rằng $D(x) = 2x H(s) - s^2 + E_1$ với $|E_1| \leq 2s$.
2. Viết $s = \sqrt{x} - t$ với $0 \leq t < 1$. Chứng tỏ rằng $2x \log s = x \log x - 2t\sqrt{x} + E_2$ với $|E_2| \leq 2t^2$ khi $x \geq 4$, bằng cách dùng $|\log(1 - u) + u| \leq u^2$ với $0 \leq u \leq 1/2$.
3. Kết luận rằng $|D(x) - x \log x - (2\gamma - 1)x| \leq C\sqrt{x}$ với $x \geq 4$, với một hằng số $C$ tường minh.
:::

::: exercise exr:arf-abundant-compute {level=2 compute=true}
Viết một chương trình liệt kê các số dồi dào nhỏ hơn $10^5$ bằng một cái sàng cho $\sigma$, như trong @alg:arf-sieve. Kiểm tra rằng có 24794 số như vậy, số lẻ nhỏ nhất trong chúng là 945, và có 210 số lẻ. Sau đó in ra tỉ lệ các số dồi dào nhỏ hơn $10^k$ với $k = 2, \dots, 5$.
:::
