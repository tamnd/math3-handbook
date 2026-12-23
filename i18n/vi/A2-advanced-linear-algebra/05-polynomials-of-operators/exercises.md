---
title: Bài tập
source: content/A2-advanced-linear-algebra/05-polynomials-of-operators/exercises.md
source_hash: "1d6e1120"
translator: agent
reviewed_by: ""
---

::: exercise exr:minp-divide {level=1}
1. Chia $x^5 - 3x^3 + x + 2$ cho $x^2 - 1$ trên $\mathbb{Q}$.
2. Tìm $\gcd(x^4 + x^3 + 2x^2 + x + 1, \; x^3 - 1)$ trên $\mathbb{Q}$ bằng thuật toán Euclid, và các đa thức $s$ và $t$ với $s a + t b = \gcd(a, b)$.
3. Chia $x^3 + x + 1$ cho $x + 1$ trên $\mathbb{F}_2$.
:::

::: exercise exr:minp-small-matrices {level=1}
Tìm đa thức tối tiểu của mỗi ma trận, và so sánh nó với đa thức đặc trưng.
$$ \begin{bmatrix} 3 & 0 \\ 0 & 3 \end{bmatrix}, \quad \begin{bmatrix} 3 & 1 \\ 0 & 3 \end{bmatrix}, \quad \begin{bmatrix} 1 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 1 \end{bmatrix}, \quad \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}, \quad \begin{bmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{bmatrix}. $$
:::

::: exercise exr:minp-inverse {level=1}
Cho $A = \begin{bmatrix} 1 & 2 & 0 \\ 0 & 1 & 1 \\ 1 & 0 & 1 \end{bmatrix}$. Tìm $\chi_A$, và dùng định lý Cayley-Hamilton để viết $A^{-1}$ thành một đa thức của $A$. Tính $A^{-1}$ theo cách này và kiểm tra lại.
:::

::: exercise exr:minp-irreducible {level=1}
1. Đa thức nào trong các đa thức $x^2 + 1$, $x^2 + x + 1$, $x^3 + x + 1$ và $x^4 + 1$ bất khả quy trên $\mathbb{F}_2$?
2. Chứng tỏ rằng mọi đa thức thực bậc $2$ không có nghiệm thực đều bất khả quy trên $\mathbb{R}$, và mọi đa thức thực bậc ít nhất $3$ thì không. Hãy dùng các nghiệm phức, chúng đi theo từng cặp liên hợp.
:::

::: exercise exr:minp-special {level=2}
1. Cho $P$ là một phép chiếu với $P \neq 0$ và $P \neq I$. Chứng tỏ rằng $m_P = x^2 - x$.
2. Cho $N$ lũy linh trên một không gian số chiều $n$, với $N^{n-1} \neq 0$. Chứng tỏ rằng $m_N = x^n$.
3. Cho $C$ là ma trận đồng hành của đa thức chuẩn hóa $p = x^n + a_{n-1} x^{n-1} + \dots + a_0$: ma trận cỡ $n \times n$ có các số một ngay phía dưới đường chéo, cột cuối là $(-a_0, -a_1, \dots, -a_{n-1})$, và các số không ở mọi chỗ khác. Chứng tỏ rằng $C^k e_1 = e_{k+1}$ với $k < n$, và rằng $m_{C, e_1} = p$. Kết luận rằng $m_C = \chi_C = p$.
:::

::: exercise exr:minp-power {level=2}
Cho $A = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$ và $B = \begin{bmatrix} 0 & 1 \\ -2 & 3 \end{bmatrix}$. Tìm $A^{100}$ và $B^{100}$ bằng cách chia $x^{100}$ cho đa thức tối tiểu.
:::

::: exercise exr:minp-invertible {level=2}
Chứng tỏ rằng $T$ khả nghịch đúng khi hạng tử tự do của $m_T$ khác $0$, và khi đó $T^{-1}$ là một đa thức của $T$ có bậc nhỏ hơn $\deg m_T$. Chứng tỏ rằng một toán tử giao hoán với $T$ thì giao hoán với $T^{-1}$.
:::

::: exercise exr:minp-same-factors {level=2}
1. Chứng tỏ rằng các ma trận đồng dạng có cùng đa thức tối tiểu.
2. Tìm hai ma trận lũy linh cỡ $4 \times 4$ có cùng đa thức tối tiểu $x^2$ và cùng đa thức đặc trưng $x^4$ nhưng không đồng dạng.
3. Chứng tỏ rằng mỗi nhân tử bất khả quy của $\chi_T$ chia hết $m_T$. Với $F = \mathbb{C}$, điều này suy ra từ các nghiệm. Trong trường hợp tổng quát, hãy quy nạp theo $\dim V$: lấy không gian con bất biến $W$ sinh bởi một dãy Krylov, và dùng phần 3 của @exr:minp-special cùng với dạng tam giác khối của Chương 4.
:::

::: exercise exr:minp-krylov-compute {level=2 compute=true}
Cho $A = \begin{bmatrix} 1 & 1 & 0 & 0 \\ -1 & 3 & 0 & 0 \\ 0 & 0 & 2 & 0 \\ 1 & 0 & 0 & 2 \end{bmatrix}$.

1. Dùng @alg:minp-krylov, hoặc hàm `MinPoly` của `examples/A2/minpoly`, để tìm $m_A$. So sánh nó với `CharPoly`.
2. Tìm $m_{A, v}$ với $v = e_1$, $e_3$ và $e_4$, và kiểm tra rằng bội chung nhỏ nhất của chúng là $m_A$.
3. $A$ có chéo hóa được không? Hãy dùng @prop:minp-squarefree.
:::

::: exercise exr:minp-lean {level=2 lean=true}
Trong Lean với Mathlib, định lý Cayley-Hamilton cho một ma trận vuông $M$ trên một vành giao hoán là `Matrix.aeval_self_charpoly M`, nói rằng `aeval M M.charpoly = 0`. Hãy dùng nó để chứng tỏ rằng mọi ma trận $A$ cỡ $2 \times 2$ trên $\mathbb{Q}$ thỏa $A^2 - (\operatorname{tr} A) A + (\det A) I = 0$. Bổ đề `Matrix.charpoly_fin_two` cho đa thức đặc trưng của một ma trận cỡ $2 \times 2$.
:::

::: lean exr:minp-lean
:::

::: exercise exr:minp-derivative {level=2}
1. Tìm đa thức tối tiểu của phép lấy đạo hàm $D$ trên $\mathcal{P}_n$ trên $\mathbb{R}$, và của ánh xạ $p(x) \mapsto p(x + 1)$ trên $\mathcal{P}_n$.
2. Trên $\mathbb{F}_p$, tìm đa thức tối tiểu của $D$ trên $\mathcal{P}_n$ với $n \geq p$. Lưu ý rằng $D x^p = 0$.
:::

::: exercise exr:minp-primary-proof {level=3}
Cho $T$ tác động trên $V$ với $m_T = fg$, trong đó $f$ và $g$ nguyên tố cùng nhau và chuẩn hóa. Hãy chứng minh các sự kiện sau mà không dùng @thm:minp-primary-decomposition: $V = \ker f(T) \oplus \ker g(T)$, $\ker f(T) = \operatorname{im} g(T)$, và đa thức tối tiểu của $T$ trên $\ker f(T)$ là $f$.
:::

::: exercise exr:minp-block-lcm {level=3}
Cho $A = \begin{bmatrix} B & 0 \\ 0 & C \end{bmatrix}$ với các khối vuông $B$ và $C$. Chứng tỏ rằng $m_A$ là bội chung nhỏ nhất của $m_B$ và $m_C$. Với một ma trận tam giác khối $A = \begin{bmatrix} B & X \\ 0 & C \end{bmatrix}$, chứng tỏ rằng $m_A$ chia hết $m_B m_C$, và cho một ví dụ trong đó nó không phải là bội chung nhỏ nhất.
:::

::: exercise exr:minp-roots-of-unity {level=3}
1. Cho $A$ là một ma trận phức với $A^k = I$ với một $k \geq 1$ nào đó. Chứng tỏ rằng $A$ chéo hóa được, và các trị riêng của nó là các căn bậc $k$ của đơn vị.
2. Tìm một ma trận thực cỡ $2 \times 2$ với $A^3 = I$ không chéo hóa được trên $\mathbb{R}$.
3. Tìm một ma trận trên $\mathbb{F}_3$ với $A^3 = I$ không chéo hóa được trên bất kỳ trường nào chứa $\mathbb{F}_3$.
:::

::: exercise exr:minp-field-extension {level=3}
Cho $A$ là một ma trận có các phần tử hữu tỉ. Chứng tỏ rằng đa thức tối tiểu của nó trên $\mathbb{Q}$ chính là đa thức tối tiểu của nó trên $\mathbb{C}$. Hãy dùng dãy Krylov, hoặc hệ tuyến tính mà các hệ số của $m_A$ là nghiệm.
:::

::: exercise exr:minp-semisimple-real {level=3}
1. Chứng tỏ rằng một ma trận vuông thực là nửa đơn đúng khi nó chéo hóa được trên $\mathbb{C}$.
2. Chứng tỏ rằng một toán tử nửa đơn trên $\mathbb{R}$ có một phần bù bất biến cho mỗi không gian con bất biến. Hãy bắt đầu với trường hợp $m_T$ bất khả quy.
:::

::: exercise exr:minp-ch-ring {level=4 source=lang2002}
Cho $R$ là một vành giao hoán và $A$ là một ma trận cỡ $n \times n$ trên $R$. Chứng minh rằng $\chi_A(A) = 0$, trong đó $\chi_A = \det(xI - A)$ được tính trong $R[x]$. Kiểm tra rằng chứng minh của @thm:minp-cayley-hamilton chỉ dùng các quy tắc của một vành giao hoán, và áp dụng nó cho các ma trận nguyên và các ma trận có phần tử là đa thức.
:::

::: exercise exr:minp-nilpotent-count {level=4 source=fine1958}
Cho $q$ là một số nguyên tố và $\mathbb{F}_q$ là trường có $q$ phần tử. Fine và Herstein đã chứng minh rằng số ma trận lũy linh cỡ $n \times n$ trên $\mathbb{F}_q$ là $q^{n^2 - n}$.

1. Kiểm tra công thức với $n = 2$ bằng cách liệt kê các ma trận lũy linh cỡ $2 \times 2$ trên $\mathbb{F}_2$, và với $n = 2$ và $q$ bất kỳ bằng cách đếm các ma trận có vết và định thức bằng $0$.
2. Giải thích vì sao xác suất để một ma trận ngẫu nhiên cỡ $n \times n$ trên $\mathbb{F}_q$ là lũy linh bằng $q^{-n}$. Một chương trình kiểm tra trường hợp $n = 3$ trên $\mathbb{F}_2$ trong chưa đầy một giây, và tìm được $64$ ma trận như vậy.
:::
