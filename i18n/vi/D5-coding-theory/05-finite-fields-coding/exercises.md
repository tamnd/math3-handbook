---
title: "Bài tập"
source: content/D5-coding-theory/05-finite-fields-coding/exercises.md
source_hash: "2f809803"
translator: agent
reviewed_by: ""
---

::: exercise exr:ffc-log-f8 {level=1}
Cho $g^3 = g + 1$ trong $\mathbb{F}_8$. Hãy lập bảng lôgarit của mọi phần tử khác không. Dùng bảng đó để tìm $(g^2 + 1)(g^2 + g)$ và nghịch đảo của $g + 1$.
:::

::: exercise exr:ffc-cosets-nine {level=1}
Tìm các lớp kề chia đường tròn của 2 modulo 9 và phép phân tích $x^9 - 1$ thành nhân tử trên $\mathbb{F}_2$. Trường nhỏ nhất nào làm cho $x^9 - 1$ phân rã thành các nhân tử tuyến tính?
:::

::: exercise exr:ffc-trace-f4 {level=1}
Tìm vết trên $\mathbb{F}_2$ của mỗi phần tử của $\mathbb{F}_4$, và của mỗi phần tử của $\mathbb{F}_8$ theo ký hiệu của @exr:ffc-log-f8.
:::

::: exercise exr:ffc-primitive-three {level=1}
Tìm mọi đa thức nguyên thủy bậc 2 trên $\mathbb{F}_3$ bằng @alg:ffc-primitive-test.
:::

::: exercise exr:ffc-primitive-mersenne {level=2}
Cho $2^m - 1$ là số nguyên tố. Chứng minh rằng mọi đa thức bất khả quy bậc $m$ trên $\mathbb{F}_2$ đều nguyên thủy. Dùng hai phép đếm với $m = 11$, hãy chỉ ra rằng chỉ riêng việc $m$ là số nguyên tố thì chưa đủ.
:::

::: exercise exr:ffc-coset-count {level=2}
Cho $\gcd(n, q) = 1$. Chứng minh rằng số lớp kề chia đường tròn của $q$ modulo $n$ bằng tổng của $\varphi(d)/e_d$ trên mọi $d$ chia hết $n$. Ở đây $e_d$ là cấp của $q$ modulo $d$. Đa thức $x^{63} - 1$ có bao nhiêu nhân tử bất khả quy trên $\mathbb{F}_2$?
:::

::: exercise exr:ffc-trace-kernel {level=2}
Cho $\operatorname{Tr}$ là vết từ $\mathbb{F}_{q^m}$ xuống $\mathbb{F}_q$. Chứng minh rằng $\operatorname{Tr}(a) = 0$ đúng khi $a = b^q - b$ với một $b \in \mathbb{F}_{q^m}$ nào đó. Suy ra rằng $x^2 + x + c$ có nghiệm trong $\mathbb{F}_{2^m}$ đúng khi $c$ có vết 0 trên $\mathbb{F}_2$.
:::

::: exercise exr:ffc-reciprocal {level=2}
Cho $f$ monic bậc $m \ge 1$ trên $\mathbb{F}_q$ với $f(0) \ne 0$. Chứng minh rằng $f^{*} = x^m f(1/x)/f(0)$ nguyên thủy đúng khi $f$ nguyên thủy. Dãy $u$ của @eq:ffc-recurrence, khi đọc ngược, thỏa mãn hệ thức truy hồi nào? Chứng minh rằng với $m \ge 3$, số đa thức nguyên thủy bậc $m$ trên $\mathbb{F}_2$ là số chẵn.
:::

::: exercise exr:ffc-fourier-product {level=2}
Cho $U$ và $V$ là biến đổi của $u$ và $v$ trong $F^n$. Chứng minh rằng từ có các chữ cái $u_i v_i$ có biến đổi với các thành phần $\frac{1}{n} \sum_{k=0}^{n-1} U_k V_{j-k}$. Biến đổi của $V$ là gì?
:::

::: exercise exr:ffc-m-sequence {level=2}
Cho $f$ nguyên thủy bậc $m$ trên $\mathbb{F}_2$, và cho dãy $u$ thỏa mãn @eq:ffc-recurrence và khác 0. Chứng minh rằng trong một chu kỳ độ dài $2^m - 1$, chữ cái 1 xuất hiện $2^{m-1}$ lần.
:::

::: exercise exr:ffc-repeated-roots {level=3}
Cho $q$ là một lũy thừa của số nguyên tố $p$, và cho $n = p^a n'$ với $p$ không chia hết $n'$. Tìm phép phân tích $x^n - 1$ thành nhân tử trên $\mathbb{F}_q$ và số ước monic của nó. Áp dụng kết quả cho $n = 14$ và $q = 2$.
:::

::: exercise exr:ffc-dual-power-basis {level=3}
Cho $\alpha \in \mathbb{F}_{q^m}$ có đa thức tối tiểu $f$ bậc $m$ trên $\mathbb{F}_q$, và cho $f(x)/(x - \alpha) = b_0 + b_1 x + \dots + b_{m-1} x^{m-1}$. Chứng minh rằng cơ sở đối ngẫu theo vết của $1, \alpha, \dots, \alpha^{m-1}$ gồm các phần tử $b_i/f'(\alpha)$. Hãy kiểm tra điều này với $\mathbb{F}_4$.
:::

::: exercise exr:ffc-idempotents {level=3}
Cho $n$ lẻ. Chứng minh rằng số từ $v \in \mathbb{F}_2^n$ với $v * v = v$ bằng $2^s$, trong đó $s$ là số lớp kề chia đường tròn của 2 modulo $n$. Tìm các từ này với $n = 7$.
:::

::: exercise exr:ffc-zech-large {level=4 source=lidl1997}
Cho $g$ sinh ra $\mathbb{F}_q^\times$ với $q = 2^m$, và cho $i \ne 0$ modulo $q - 1$.

1. Chứng minh rằng $Z(Z(i)) = i$, $Z(2i) = 2Z(i)$ và $Z(-i) = Z(i) - i$.
2. Cho $q = 32$ và $g^5 = g^2 + 1$. Chứng tỏ rằng $Z(1) = 18$, và chỉ một giá trị này xác định toàn bộ bảng. Tìm $Z(3)$.
3. Ba quy tắc trên gộp các thặng dư $i \ne 0$ thành các lớp, và chỉ cần một giá trị cho mỗi lớp. Hãy đếm số lớp bằng chương trình với $q = 64$, $256$ và $2^{11}$.
:::

::: exercise exr:ffc-degree-eight {level=2 compute=true}
Liệt kê 30 đa thức bất khả quy bậc 8 trên $\mathbb{F}_2$ cùng cấp của $x$ modulo mỗi đa thức. Những cấp nào xuất hiện, và mỗi cấp xuất hiện bao nhiêu lần?
:::

::: exercise exr:ffc-lean-pow-card {level=2 lean=true}
Trong Lean 4 với Mathlib, hãy chứng minh rằng mọi phần tử $a$ của một trường hữu hạn có $q$ phần tử đều thỏa mãn $a^q = a$. Hãy dùng `FiniteField.pow_card`. Sau đó chứng minh lại điều này từ `FiniteField.pow_card_sub_one_eq_one`, với một trường hợp riêng cho $a = 0$.
:::
