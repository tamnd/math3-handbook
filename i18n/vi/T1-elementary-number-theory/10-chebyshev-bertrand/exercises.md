---
title: Bài tập
source: content/T1-elementary-number-theory/10-chebyshev-bertrand/exercises.md
source_hash: "aa199dd8"
translator: agent
reviewed_by: ""
---

::: exercise exr:cheb-small-values {level=1}
Tính $\pi(30)$, $\theta(30)$ và $\psi(30)$, trong đó $\theta$ và $\psi$ được viết dưới dạng lôgarit của các số nguyên. Kiểm tra rằng $e^{\psi(30)}$ là bội chung nhỏ nhất của $1, 2, \dots, 30$.
:::

::: exercise exr:cheb-legendre-guess {level=1}
So sánh $\pi(x)$ với $x/\log x$ và với biểu thức $x/(\log x - 1.08366)$ của Legendre khi $x = 10^3$, $10^6$ và $10^9$, dùng các giá trị ở @sec:cheb-counting. Biểu thức nào gần hơn, và các sai số tương đối tại $10^9$ là bao nhiêu?
:::

::: exercise exr:cheb-factorial-zeros {level=1}
Số $1000!$ tận cùng bằng bao nhiêu chữ số 0? Tính $v_7(1000!)$ bằng cả hai dạng của @thm:cheb-legendre-formula.
:::

::: exercise exr:cheb-legendre-digits {level=2}
Chứng minh rằng $v_2(n!) = n - s_2(n)$. Từ đó suy ra $2^n \nmid n!$ với $n \geq 1$, và $v_2(n!) = n - 1$ khi và chỉ khi $n$ là một lũy thừa của 2.
:::

::: exercise exr:cheb-kummer-rows {level=2}
Dùng @prop:cheb-kummer để chứng minh rằng hàng $n$ của tam giác Pascal có đúng $2^{s_2(n)}$ phần tử lẻ. Những hàng nào chỉ gồm các phần tử lẻ? Kiểm tra các số đếm của hàng 30 và hàng 31 trên @fig:cheb-kummer.
:::

::: exercise exr:cheb-central-lower {level=2}
Chứng minh bằng quy nạp rằng $\binom{2n}{n} \geq 4^n/(2\sqrt n)$ với $n \geq 1$. So sánh với @prop:cheb-central-bounds.
:::

::: exercise exr:cheb-lcm {level=2}
Chứng minh rằng $\psi(n) = \log \operatorname{lcm}(1, 2, \dots, n)$ với $n \geq 1$. Sau đó dùng @prop:cheb-central-primes để chứng minh rằng $\binom{2n}{n}$ chia hết $\operatorname{lcm}(1, \dots, 2n)$, và suy ra $\psi(2n) \geq n \log 4 - \log 2n$.
:::

::: exercise exr:cheb-theta-pi {level=3}
Chứng minh rằng ba mệnh đề $\pi(x) \log x / x \to 1$, $\theta(x)/x \to 1$ và $\psi(x)/x \to 1$ là tương đương. Gợi ý: với $0 < \varepsilon < 1$, các số nguyên tố trong $(x^{1 - \varepsilon}, x]$ cho $\theta(x) \geq (1 - \varepsilon) \log x \, \bigl(\pi(x) - x^{1 - \varepsilon}\bigr)$.
:::

::: exercise exr:cheb-nth-prime {level=3}
Gọi $p_k$ là số nguyên tố thứ $k$. Dùng @thm:cheb-bounds để chứng minh rằng có các hằng số $a, b > 0$ sao cho $a\, k \log k \leq p_k \leq b\, k \log k$ với mọi $k \geq 2$.
:::

::: exercise exr:cheb-factorial-square {level=2}
Dùng @thm:cheb-bertrand để chứng minh rằng $n!$ không phải là số chính phương với $n \geq 2$.
:::

::: exercise exr:cheb-harmonic-integer {level=2}
Chứng minh rằng $1 + \frac12 + \cdots + \frac1n$ không phải là số nguyên với $n \geq 2$. Gợi ý: lấy một số nguyên tố $p$ với $n/2 < p \leq n$, và nhân với $\operatorname{lcm}(1, \dots, n)$.
:::

::: exercise exr:cheb-erdos-reciprocals {level=3}
Đây là chứng minh của Erdős rằng $\sum 1/p$ phân kỳ [@erdos1938]. Giả sử chuỗi này hội tụ, và chọn $k$ sao cho $\sum_{i > k} 1/p_i < 1/2$. Chứng minh rằng có ít hơn $N/2$ số $n \leq N$ có một ước nguyên tố $p_i$ với $i > k$. Chứng minh rằng có nhiều nhất $2^k \sqrt N$ số $n \leq N$ có mọi ước nguyên tố nằm trong số $p_1, \dots, p_k$, bằng cách viết $n = r s^2$ với $r$ không có ước chính phương. Đi đến mâu thuẫn với $N = 4^{k + 1}$.
:::

::: exercise exr:cheb-cyclotomic-compute {level=1}
Tính $\Phi_8$, $\Phi_9$, $\Phi_{10}$ và $\Phi_{12}$. Kiểm tra rằng $\Phi_9(x) = \Phi_3(x^3)$ và $\Phi_{10}(x) = \Phi_5(-x)$.
:::

::: exercise exr:cheb-run-proof {level=1}
Chạy chứng minh của @thm:cheb-primes-one-mod-n với $n = 4$, bắt đầu từ danh sách rỗng, qua hai bước với $k = 1$. Sau đó chạy một bước với $n = 3$ và với $n = 5$.
:::

::: exercise exr:cheb-five-mod-six {level=2}
Chứng minh rằng có vô số số nguyên tố $p \equiv 5 \pmod 6$. Gợi ý: xét $6 p_1 \cdots p_r - 1$. Vì sao lập luận này không dùng được cho lớp $1 \pmod 6$?
:::

::: exercise exr:cheb-chebyshev-source {level=4 source=chebyshev1852}
Chebyshev làm việc với $T(x) = \log \lfloor x \rfloor !$ và với $U(x) = T(x) + T(x/30) - T(x/2) - T(x/3) - T(x/5)$. Chứng minh rằng $T(x) = \sum_{n \leq x} \psi(x/n)$. Giải thích vì sao $\psi(x) - \psi(x/6) \leq U(x) \leq \psi(x)$. Chỉ ra cách ước lượng $U(x) = Ax + O(\log x)$, với $A = \log\bigl(2^{1/2} 3^{1/3} 5^{1/5} 30^{-1/30}\bigr)$, cho ra các hằng số của @rem:cheb-chebyshev-constants.
:::

::: exercise exr:cheb-gaps-compute {level=2 compute=true}
Dùng hàm Go `Pi` để tính $\pi(10^9)$. Sau đó tìm khoảng cách dài nhất giữa hai số nguyên tố liên tiếp nhỏ hơn $10^6$. Với mỗi $n$ thỏa $1000 \leq n \leq 10^6$, gọi $p$ là số nguyên tố nhỏ nhất với $p > n$. Tìm giá trị lớn nhất của $(p - n)/n$, và so sánh nó với cận $p \leq 2n$ của định đề Bertrand.
:::
