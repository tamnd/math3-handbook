---
title: "Lời giải"
source: content/N24-integral-equations/10-toeplitz-szego/solutions.md
source_hash: "a9121211"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tplz-opening
1. Ở đây $a_1 = 1$, $a_{-2} = 3$, và mọi hệ số khác đều bằng 0. Vậy
$$ T_3(a) = \begin{pmatrix} 0 & 0 & 3 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix} . $$
2. Lôgarit là $b = \log c$, nên $G = c$, và $b_k = 0$ với $k \ne 0$. Giới hạn là $e^0 = 1$. Vì $T_n(a) = cI$, ta có $D_n = c^n = G^n$, và kết quả đúng với mỗi $n$.
3. Ta có $D_1 = 2$, $D_2 = 3$, $D_3 = 4$. Các thương $\frac32$ và $\frac43$ thuộc về dãy $D_n = n + 1$. Chúng tiến tới 1, nhưng $D_n$ không có giới hạn hữu hạn. Ký hiệu $2 - 2\cos\theta$ bằng 0 tại $\theta = 0$, và lôgarit của nó không bị chặn ở đó.
:::

::: answer chk:tplz-hardy
1. Đó là $z^2$ và $\frac{1}{1 - z/2} = \sum_{k \ge 0} 2^{-k} z^k$. Hai hàm còn lại có hệ số 1 tại $k = -1$.
2. Hàm này bằng 0 trên một tập có độ đo dương. Theo @thm:tplz-log-integrable, một hàm trong $H^2$ có tính chất này là hàm 0. Hàm thứ hai tồn tại: lấy $u = 0$ trên một nửa và $u = -\log 2$ trên nửa còn lại trong @prop:tplz-outer.
3. Có. Theo @ex:tplz-one-minus-z, trung bình của $\log |3(1 + \frac z3)|$ là $\log 3 = \log |f(0)|$. Hàm $z + \frac13$ không phải là hàm ngoài. Hàm này có một không điểm trong đĩa, trung bình của lôgarit của nó là $\log \frac13 + \log 3 = 0$, và $\log \frac13 < 0$.
:::

::: answer chk:tplz-toeplitz
1. Ta có $T(z^{-1}) f = 2 + 3z$. Trong trường hợp thứ hai, $af = z^{-2} + 2z^{-1} + 3 + z + 2z^2 + 3z^3$, nên $T(a) f = 3 + z + 2z^2 + 3z^3$.
2. Ta có $T(a)^* = T(\overline{a})$, và @prop:tplz-product với $b = a \in H^\infty$ cho $T(\overline{a}) T(a) = T(\overline{a} a)$.
3. Ký hiệu là $2\cos\theta$. Theo @cor:tplz-real-symbol, phổ là $[-2, 2]$. Phổ này chứa 0, nên $T(a)$ không có nghịch đảo bị chặn.
:::

::: answer chk:tplz-hankel
1. Phần tử bằng 1 khi $j + k = 2$ và bằng 0 ở mọi vị trí khác. Vậy có ba phần tử 1, ở các hàng khác nhau và các cột khác nhau. Hạng là 3, và chuẩn Hilbert-Schmidt là $\sqrt3$.
2. Ta có $\sum_{k \ge 1} k \, 4^{-k} = \frac{1/4}{(3/4)^2} = \frac49$, nên chuẩn là $\frac23$. Một ma trận hạng 1 chỉ có một giá trị kỳ dị khác 0. Vậy hai chuẩn bằng nhau, và $\lVert H(a) \rVert = \frac23$.
3. Có. Hàm $a$ liên tục, và điều này là đủ trong phần 1 của @cor:tplz-product-error.
:::

::: answer chk:tplz-first-szego
1. Ta có $a_0 = 5$ và $a_{\pm 1} = 2$. Vậy $D_1 = 5$, $D_2 = 25 - 4 = 21$ và $\frac{D_2}{D_1} = 4.2$. Trung bình của $\log |2 + z|^2 = \log 4 + 2 \log |1 + \frac z2|$ là $\log 4$, nên $G(a) = 4$.
2. Trung bình của $\log a$ là $\frac12 \log 2 - \frac12 \log 2 = 0$, nên giới hạn là 1. Vị trí không quan trọng, vì chỉ tích phân của $\log a$ có vai trò ở đây.
3. Ta được phép dùng đa thức $q = 1$ trong @lem:tplz-least, và đa thức này cho $a_0$. Theo bất đẳng thức Jensen cho hàm mũ, $G(a) = e^{\int \log a \, dm} \le \int a \, dm = a_0$.
:::

::: answer chk:tplz-eigenvalues
1. Khoảng 250. Theo @cor:tplz-count với $c = \frac12$, tỉ lệ các trị riêng thuộc $(-\infty, \frac12]$ tiến tới $m\{a = 0\} = \frac34$.
2. Tiến tới $\int 4\cos^2\theta \, dm = 2$. Vết của $T_n(a)^2$ là tổng các bình phương của mọi phần tử. Có $2(n-1)$ phần tử 1, nên trung bình là $2 - \frac2n$.
3. Với một hàm thực $a$, ma trận $T_n(a)$ tự liên hợp. Vậy các trị riêng của nó là số thực và nằm trong một đoạn $[\alpha, \beta]$ không phụ thuộc vào $n$. Trên một đoạn, ta áp dụng được định lý Weierstrass, và các đa thức xấp xỉ được mỗi hàm liên tục $F$.
:::

::: answer chk:tplz-exponentials
1. Khi đổi chỗ $X$ và $Y$, định lý cho $e^{\operatorname{tr}(XY - YX)}$. Đây là nghịch đảo của định thức thứ nhất. Để kiểm tra, đặt $A = e^{-X} e^{Y} e^{X} e^{-Y}$ và $C = e^{-Y} e^{X}$. Khi đó $A^{-1} = e^{Y} e^{-X} C$, và toán tử mới là $C \, e^{Y} e^{-X} = C A^{-1} C^{-1}$. Viết $A^{-1} = I + UV$ với các toán tử Hilbert-Schmidt $U$ và $V$. Theo phần 3 của @thm:fdet-trace-class-determinant, dùng hai lần, $\det(I + CU \cdot VC^{-1}) = \det(I + VU) = \det(I + UV)$. Theo phần 2, $\det A \cdot \det A^{-1} = 1$.
2. Toán tử $YX - XY = xy(S^* S - S S^*)$ có vết $xy$, nên định thức là $e^{xy}$.
3. Cả $XY$ và $YX$ đều là toán tử lớp vết, và các vết của chúng bằng nhau theo @prop:fdet-trace. Vậy $\operatorname{tr}(YX - XY) = 0$, và định thức là $e^0 = 1$.
:::

::: answer chk:tplz-strong-szego
1. Ta có $D_n(a) \to e^{xy}$, vì $b_1 = x$, $b_{-1} = y$ và $G = 1$. Giới hạn bằng 1 khi và chỉ khi $xy$ là một bội nguyên của $2\pi i$, chẳng hạn khi $y = 0$.
2. Ma trận của $T(a_+)$ là tam giác dưới. Hai tích của các góc là
$$ \begin{pmatrix} 1 & -\frac12 \\ 0 & 1 \end{pmatrix} \begin{pmatrix} 1 & 0 \\ -\frac12 & 1 \end{pmatrix} = \begin{pmatrix} \frac54 & -\frac12 \\ -\frac12 & 1 \end{pmatrix} , \qquad \begin{pmatrix} 1 & 0 \\ -\frac12 & 1 \end{pmatrix} \begin{pmatrix} 1 & -\frac12 \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} 1 & -\frac12 \\ -\frac12 & \frac54 \end{pmatrix} . $$
Ma trận $\frac12 T_2(a)$ có $\frac54$ ở cả hai vị trí trên đường chéo. Vậy không có tích nào trong hai tích này bằng nó.
3. Không. Ở đây $b_k = - \frac{1}{|k|}$ với $k \ne 0$, và $\sum_k |k| \, |b_k|^2 = \infty$.
:::

::: answer chk:tplz-singular
1. Trong trường hợp thứ nhất, $\alpha = 2$, và lũy thừa là $n^4$. Trong trường hợp thứ hai, $\alpha = - \frac14$, và lũy thừa là $n^{1/16}$.
2. Ta có $|1 - z^2|^2 = |1 - z|^2 \, |1 + z|^2$. Các điểm kỳ dị là $1$ và $-1$, cả hai đều có $\alpha_j = 1$ và $\beta_j = 0$. Vậy $\delta = 2$, và định lý cho lũy thừa $n^2$. Điều này phù hợp với $\big( \frac n2 + 1 \big)^2$, số này gần với $\frac{n^2}{4}$.
3. Ta có $z = e^{i\theta} = - e^{i(\theta - \pi)} = - \omega_{0, 1}(z)$. Vậy $\alpha = 0$ và $\beta = 1$, và $\alpha - \beta = -1$ là một số nguyên âm.
:::

## Bài tập

::: solution exr:tplz-matrices
1. Phần tử của $T(z^2)$ bằng 1 khi $j - k = 2$, và phần tử của $T(z^{-1})$ bằng 1 khi $k = j + 1$. Bốn hàng đầu và bốn cột đầu là
$$ T(z^2): \begin{pmatrix} 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \end{pmatrix} , \qquad T(z^{-1}): \begin{pmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 \end{pmatrix} . $$
Toán tử thứ nhất cho $0, 0, f_0, f_1, \dots$. Toán tử thứ hai cho $f_1, f_2, f_3, \dots$ và bỏ đi $f_0$.
2. Tích $T(z^{-1}) T(z^2)$ chuyển các hệ số sang phải hai bước rồi sang trái một bước. Không có hệ số nào bị mất, nên tích này là $T(z)$. Theo thứ tự ngược lại, $f_0$ bị mất, và $T(z^2) T(z^{-1}) f = z(f - f_0)$. Trong ma trận của tích này, phần tử ở hàng 1 và cột 0 bằng 0, nhưng phần tử ở hàng 2 và cột 1 bằng 1. Vậy đây không phải là một toán tử Toeplitz.
:::

::: solution exr:tplz-triangular
1. Ma trận là tam giác dưới với số 3 trên đường chéo, nên $D_n = 3^n$. Để dùng định lý, ta viết $3 + z = 3(1 + \frac z3)$. Khi đó $b = \log 3 + \log(1 + \frac z3)$ có $b_0 = \log 3$ và $b_{-k} = 0$ với $k \ge 1$. Vậy $G = 3$, và giới hạn của $D_n / G^n$ là $e^0 = 1$.
2. Ma trận là tam giác dưới với số 1 trên đường chéo, nên $D_n = 1$. Định lý giới hạn mạnh cần $a = e^b$ với $b$ liên tục. Ở đây $1 + 3z = 3z \, (1 + \frac{1}{3z})$. Nhân tử thứ hai có một lôgarit liên tục, nhưng $z$ thì không (@pit:tplz-no-log). Vậy định lý không áp dụng được. Định lý giới hạn thứ nhất cần $a \ge 0$, và điều này cũng không đúng.
:::

::: solution exr:tplz-self-adjoint
1. Khi và chỉ khi $a$ thực hầu khắp nơi. Theo @eq:tplz-adjoint, $T(a)^* = T(\overline{a})$, và theo @thm:tplz-brown-halmos, toán tử xác định ký hiệu của nó. Vậy $T(a) = T(a)^*$ có nghĩa là $a = \overline{a}$.
2. Với $f \in H^2$, ta có $\langle f, T(a) f \rangle = \langle f, af \rangle = \int a |f|^2 \, dm$. Vậy điều kiện đúng nếu $a \ge 0$. Ngược lại, giả sử $\langle f, T(a) f \rangle \ge 0$ với mọi $f$. Khi đó số này là số thực với mọi $f$ trong một không gian Hilbert phức, nên $T(a)$ tự liên hợp, và phổ của nó là thực. Với $\lambda < 0$, ta có $\langle f, (T(a) - \lambda) f \rangle \ge |\lambda| \, \lVert f \rVert^2$, nên toán tử tự liên hợp $T(a) - \lambda$ khả nghịch. Do đó phổ là tập con của $[0, \infty)$. Theo @thm:tplz-hartman-wintner, miền giá trị cốt yếu của $a$ là tập con của phổ. Vậy $a \ge 0$ hầu khắp nơi.
:::

::: solution exr:tplz-hankel-polynomial
1. Ma trận của $H(a)$ chỉ chứa các hệ số $a_1, a_2, \dots$. Với một đa thức theo $z^{-1}$, tất cả các hệ số này đều bằng 0.
2. Khi và chỉ khi $a_k = 0$ với mọi $k \ge 1$, tức là khi $\overline{a} \in H^\infty$.
3. Hạng là $d$. Phần tử $a_{j+k+1}$ bằng 0 khi $j + k \ge d$, nên chỉ góc cỡ $d$ khác 0. Trong góc này, các phần tử với $j + k = d - 1$ là $a_d$, và các phần tử với $j + k \ge d$ bằng 0. Nếu ta lấy các hàng của góc theo thứ tự ngược lại, ta được một ma trận tam giác với $a_d \ne 0$ trên đường chéo. Vậy góc này khả nghịch.
:::

::: solution exr:tplz-zero
1. Các phần tử của $T(a)$ là các số $a_{j-k}$ với $j, k \ge 0$. Mỗi số nguyên đều là một hiệu $j - k$, nên mọi hệ số của $a$ đều bằng 0. Theo đẳng thức Parseval, $a = 0$.
2. Ở đây $S = T(z)$, và $z \in H^\infty$. Vậy @prop:tplz-product cho $T(a) S = T(az)$ và
$$ S \, T(a) = T(z) \, T(a) = T(za) - H(z) H(\tilde a) . $$
Hai toán tử này bằng nhau khi và chỉ khi $H(z) H(\tilde a) = 0$. Ma trận của $H(z)$ có một số 1 ở hàng 0 và cột 0, và mọi phần tử khác đều bằng 0. Vậy tích có hàng đầu tiên của $H(\tilde a)$ ở hàng 0, và có số 0 ở mọi hàng khác. Hàng đầu tiên này là $a_{-1}, a_{-2}, a_{-3}, \dots$. Nó bằng 0 khi và chỉ khi $a \in H^\infty$.
:::

::: solution exr:tplz-geometric
1. Trên đường tròn, $\overline{z} = z^{-1}$, nên
$$ a = \frac{1}{(1 - cz)(1 - \overline{c} z^{-1})} = \sum_{i, l \ge 0} c^i \, \overline{c}^{\,l} z^{i - l} , \qquad a_k = \sum_{l \ge 0} c^{k + l} \, \overline{c}^{\,l} = \frac{c^k}{1 - |c|^2} \quad (k \ge 0) , $$
và $a_{-k} = \overline{a_k}$.
2. Ta biến đổi các hàng từ hàng cuối đến hàng 1. Với $j \ge 1$, phần tử mới là $a_{j-k} - c \, a_{j-1-k}$. Với $k \le j - 1$, phần tử này bằng 0. Với $k \ge j$, nó bằng
$$ \frac{\overline{c}^{\,k-j} - c \, \overline{c}^{\,k-j+1}}{1 - |c|^2} = \overline{c}^{\,k-j} . $$
Vậy ma trận mới là tam giác trên với đường chéo $\frac{1}{1 - |c|^2}, 1, \dots, 1$, và $D_n(a) = \frac{1}{1 - |c|^2}$ với mỗi $n \ge 1$.
3. *Định lý thứ nhất.* Trung bình của $\log a = - 2 \log |1 - cz|$ bằng 0, nên $G(a) = 1$, và các thương $\frac{D_{n+1}}{D_n}$ giảm về 1. Với $n \ge 1$, ta được phép dùng đa thức $q = 1 - cz$ trong @lem:tplz-least, với $\int |q|^2 a \, dm = 1$. Vậy mỗi thương với $n \ge 1$ đều bằng 1, và $D_n = D_1 = a_0$. *Định lý mạnh.* Từ $b = - \log(1 - cz) - \log(1 - \overline{c} z^{-1})$, ta được $b_k = \frac{c^k}{k}$ và $b_{-k} = \frac{\overline{c}^{\,k}}{k}$. Giới hạn là $\exp \sum_{k \ge 1} \frac{|c|^{2k}}{k} = e^{- \log(1 - |c|^2)} = \frac{1}{1 - |c|^2}$.
:::

::: solution exr:tplz-mean-polynomial
1. Với $w \ne 0$, ta có $|z - w| = |w| \, |1 - \frac zw|$, và @ex:tplz-one-minus-z cho
$$ \int \log |z - w| \, dm = \log |w| + \log \max \Big( 1, \frac{1}{|w|} \Big) = \log \max(1, |w|) . $$
Với $w = 0$, cả hai vế đều bằng 0. Ta cộng các số này cho mọi nhân tử của $p$, rồi lấy hàm mũ của $2 \int \log |p| \, dm$.
2. Ta có $2z^2 - 5z + 2 = 2(z - 2)(z - \frac12)$. Vậy giới hạn là $G(a) = 4 \cdot 2^2 \cdot 1 = 16$.
3. Khi và chỉ khi $p$ không có không điểm trong đĩa mở. Không điểm tại 0 bị loại trừ, vì một hàm ngoài có $p(0) \ne 0$. Nếu $p(0) \ne 0$, thì $\log |p(0)| = \log |c_d| + \sum_j \log |w_j|$, và trung bình của $\log |p|$ là $\log |c_d| + \sum_j \log \max(1, |w_j|)$. Hai số này bằng nhau khi và chỉ khi $|w_j| \ge 1$ với mọi $j$. Một không điểm trên đường tròn là được phép.
4. Số $|c_d|$ là một số nguyên dương, nên $|c_d| \ge 1$, và các nhân tử khác trong phần 1 không nhỏ hơn 1.
:::

::: solution exr:tplz-weight-one
1. Với $p = z^n + \sum_{k < n} c_k z^k$, ta có $\int |p|^2 \, dm = 1 + \sum_{k < n} |c_k|^2$. Giá trị nhỏ nhất là 1, và chỉ $p = z^n$ đạt được giá trị này. Điều này phù hợp với $D_{n+1} = D_n = 1$.
2. Cho $q = \sum_{k=0}^{n} q_k z^k$, và đặt $N_n = \sum_{k=0}^{n} |w|^{2k}$, trong đó $|w|^0 = 1$. Theo bất đẳng thức Cauchy-Schwarz,
$$ 1 = \Big| \sum_{k=0}^{n} q_k w^k \Big|^2 \le \int |q|^2 \, dm \cdot N_n . $$
Dấu bằng xảy ra khi $q_k = \frac{\overline{w}^{\,k}}{N_n}$. Vậy giá trị nhỏ nhất là $\frac{1}{N_n}$. Với $|w| < 1$, giá trị này tiến tới $1 - |w|^2$. Với $|w| \ge 1$, nó tiến tới 0.
:::

::: solution exr:tplz-shifted-norm
Hàm $g = af$ thuộc $L^2(\mathbb{T})$. Hàm $z^n g$ có hệ số $g_{k-n}$ tại $k$, và $P$ giữ lại các hệ số với $k \ge 0$. Vậy
$$ \lVert T(a) z^n f \rVert_2^2 = \sum_{k \ge 0} |g_{k-n}|^2 = \sum_{l \ge -n} |g_l|^2 \longrightarrow \sum_{l \in \mathbb{Z}} |g_l|^2 = \lVert af \rVert_2^2 . $$
Với $f = 1$, giới hạn là $\lVert a \rVert_2$. Số $\lVert T(a) z^n \rVert_2$ là chuẩn của cột $n$ của ma trận. Khi $n$ lớn, cột này chứa gần như mọi hệ số của $a$.
:::

::: solution exr:tplz-two-factors
1. Các hệ số là $a_0 = 1 + \frac16 = \frac76$, $a_1 = - \frac12$ và $a_{-1} = - \frac13$. Khai triển theo hàng đầu tiên cho
$$ D_n = \tfrac76 D_{n-1} - \tfrac16 D_{n-2} , \qquad D_0 = 1 , \quad D_1 = \tfrac76 . $$
Phương trình $x^2 - \frac76 x + \frac16 = 0$ có các nghiệm 1 và $\frac16$. Vậy $D_n = \frac{6 - 6^{-n}}{5}$, và giới hạn là $\frac65$. Các giá trị đầu tiên là $\frac76$, $\frac{43}{36}$ và $\frac{259}{216}$, tức là 1.16667, 1.19444 và 1.19907.
2. Lôgarit $b = \log(1 - \frac z2) + \log(1 - \frac{1}{3z})$ có $b_0 = 0$, $b_k = - \frac{2^{-k}}{k}$ và $b_{-k} = - \frac{3^{-k}}{k}$ với $k \ge 1$. Vậy giới hạn là $\exp \sum_{k \ge 1} \frac{6^{-k}}{k} = e^{- \log(1 - 1/6)} = \frac65$.
3. Bây giờ $a_0 = 1 + cd$, $a_1 = -c$ và $a_{-1} = -d$. Vậy $D_n = (1 + cd) D_{n-1} - cd \, D_{n-2}$ với $D_0 = 1$ và $D_1 = 1 + cd$. Dãy $\frac{1 - (cd)^{n+1}}{1 - cd}$ có cùng hai giá trị đầu tiên. Dãy này thỏa mãn hệ thức truy hồi, vì 1 và $cd$ là các nghiệm của $x^2 - (1 + cd)x + cd = 0$. Với $c = 2$ và $d = \frac13$, các định thức khi $n = 1, 2, 3, 4$ là 1.6667, 2.1111, 2.4074 và 2.6049, và giới hạn là 3. Ở đây $1 - 2z = - 2z(1 - \frac{1}{2z})$ quay một vòng quanh 0, nên $a$ không có lôgarit liên tục, và giả thiết của định lý không đúng. Số $\exp \int \log |a| \, dm = 2$ không mô tả sự tăng của $D_n$.
:::

::: solution exr:tplz-second-difference
1. Ma trận $T_n(a - \lambda)$ có $2\cos\varphi$ trên đường chéo và $-1$ trên hai đường chéo bên cạnh. Vậy $D_n = 2\cos\varphi \, D_{n-1} - D_{n-2}$, với $D_0 = 1$ và $D_1 = 2\cos\varphi = \frac{\sin 2\varphi}{\sin\varphi}$. Công thức có đúng các giá trị đầu tiên này. Nó thỏa mãn hệ thức truy hồi, vì $\sin(n+1)\varphi + \sin(n-1)\varphi = 2 \cos\varphi \sin n\varphi$. Định thức bằng 0 khi và chỉ khi $\varphi = \frac{j\pi}{n+1}$ với $j = 1, \dots, n$. Ta được $n$ số $\lambda$ khác nhau giữa 0 và 4. Một ma trận cỡ $n$ có nhiều nhất $n$ trị riêng, nên đây là tất cả các trị riêng, phù hợp với @eq:tplz-second-difference.
2. Tích của các trị riêng $4 \sin^2 \frac{j\pi}{2(n+1)}$ là $D_n(a) = n + 1$, theo @prop:tplz-singular-example.
3. Các hệ số của $c$ là $c_l = 4^l a_l$. Gọi $R$ là ma trận đường chéo với các phần tử $1, 4, \dots, 4^{n-1}$. Phần tử của $R \, T_n(a) R^{-1}$ là $4^{j-k} a_{j-k} = c_{j-k}$. Vậy $T_n(c) = R \, T_n(a) R^{-1}$ có cùng các trị riêng với $T_n(a)$. Với $n = 5$, chúng là 0.26795, 1, 2, 3 và 3.73205. Chúng không ở gần đường cong
$$ c(e^{i\theta}) = 2 - \tfrac{17}{4} \cos\theta - \tfrac{15}{4} \, i \sin\theta . $$
Đây là một elip có tâm 2, các bán trục $\frac{17}{4}$ và $\frac{15}{4}$, và các tiêu điểm 0 và 4, vì $\big( \frac{17}{4} \big)^2 - \big( \frac{15}{4} \big)^2 = 4$. Các khoảng cách từ một điểm $w$ của đường cong đến hai tiêu điểm có tổng $\frac{17}{2}$. Một trị riêng $\lambda$ nằm giữa hai tiêu điểm. Bất đẳng thức tam giác cho cả hai tiêu điểm cho ta $2|w - \lambda| \ge \frac{17}{2} - 4$. Vậy mỗi trị riêng cách đường cong ít nhất $\frac94$.
:::

::: solution exr:tplz-no-compact
Ta chứng minh phần 2. Phần 1 suy ra với $K = -T(a)$, vì khi đó $\lVert a \rVert_\infty \le 0$.

Cho $q$ là một đa thức lượng giác, và cho $m$ đủ lớn để $f = z^m q \in H^2$. Với $g \in H^2$, các số $\langle g, z^n f \rangle$ tiến tới 0. Điều này đúng với một đa thức $g$, vì tích trong bằng 0 khi $n$ lớn. Từ đó điều này đúng với mỗi $g$, vì tập các đa thức trù mật và $\lVert z^n f \rVert_2 = \lVert f \rVert_2$. Vậy $z^n f$ hội tụ yếu tới 0, và $\lVert K z^n f \rVert_2 \to 0$ theo @prop:fred-weak-to-norm. Cùng với @exr:tplz-shifted-norm, ta được
$$ \lVert af \rVert_2 = \lim_{n \to \infty} \lVert (T(a) + K) z^n f \rVert_2 \le \lVert T(a) + K \rVert \, \lVert f \rVert_2 . $$
Vì $|z^m| = 1$, điều này nói rằng $\lVert aq \rVert_2 \le \lVert T(a) + K \rVert \, \lVert q \rVert_2$ với mọi $q$. Theo @lem:tplz-multiplication, $|a| \le \lVert T(a) + K \rVert$ hầu khắp nơi.
:::

::: solution exr:tplz-analytic-inverse
1. Giả sử $\frac1a \in H^\infty$. Khi đó @prop:tplz-product cho $T(a) T(\frac1a) = T(1) = I$ và $T(\frac1a) T(a) = I$. Ngược lại, giả sử $T(a)$ khả nghịch. Khi đó 0 không thuộc phổ, và theo @thm:tplz-hartman-wintner, 0 không thuộc miền giá trị cốt yếu. Vậy $\frac1a$ bị chặn. Gọi $f \in H^2$ là nghiệm của $T(a) f = 1$. Vì $a \in H^\infty$, điều này có nghĩa là $af = 1$. Vậy $\frac1a = f \in H^2 \cap L^\infty(\mathbb{T}) = H^\infty$.

2. Cho $\lambda$ nằm ngoài bao đóng của $a(\mathbb{D})$. Khi đó có một số $\delta > 0$ sao cho $|a(w) - \lambda| \ge \delta$ với mọi $w \in \mathbb{D}$. Hàm $\frac{1}{a - \lambda}$ chỉnh hình trên $\mathbb{D}$ với cận $\frac1\delta$. Theo @prop:tplz-boundary, hàm này ứng với một hàm $g \in H^2$. Các hàm $g_r$ hội tụ tới $g$ trong $L^2(\mathbb{T})$, và một dãy các hàm trong số đó hội tụ hầu khắp nơi. Vậy $|g| \le \frac1\delta$, và $g \in H^\infty$. Tích $g(a - \lambda)$ thuộc $H^2$, và hàm của nó trong đĩa là 1. Vậy $g(a - \lambda) = 1$ trên đường tròn, và $\frac{1}{a - \lambda} \in H^\infty$. Theo phần 1, $T(a) - \lambda = T(a - \lambda)$ khả nghịch.

Bây giờ cho $\lambda = a(w)$ với $w \in \mathbb{D}$, và giả sử $T(a - \lambda)$ khả nghịch. Theo phần 1, có một hàm $g \in H^\infty$ với $g(a - \lambda) = 1$. Cùng phương trình này đúng trong đĩa, nhưng tại $w$ vế trái bằng 0. Vậy $a(\mathbb{D})$ là tập con của phổ. Phổ là tập đóng, nên nó chứa bao đóng này.

3. Với một đa thức, bao đóng của $a(\mathbb{D})$ là $a(\overline{\mathbb{D}})$. Giả sử $z + \frac14 z^4 = -1$ với $|z| \le 1$. Khi đó $|z + 1| = \frac14 |z|^4 \le \frac14$. Đặt $z = -1 + h$ với $|h| \le \frac14$. Phương trình $z^4 + 4z + 4 = 0$ trở thành
$$ 1 + 6h^2 - 4h^3 + h^4 = 0 . $$
Nhưng $|6h^2 - 4h^3 + h^4| \le \frac{6}{16} + \frac{4}{64} + \frac{1}{256} < 0.45$. Đây là một mâu thuẫn, nên $-1$ không thuộc phổ.

Mặt khác, $a(-1) = - \frac34$. Đặt $z = e^{4\pi i/5}$. Khi đó $z^4 = e^{6\pi i/5}$, và cả hai số đều có phần thực $\cos \frac{4\pi}{5} = -0.80902$. Vậy $\operatorname{Re} a(z) = \frac54 \cos \frac{4\pi}{5} = -1.01127$. Đây là trung điểm của $a(z)$ và $a(\overline{z})$, nên nó thuộc bao lồi. Số $-1$ nằm giữa $-1.01127$ và $- \frac34$, nên số này cũng thuộc bao lồi.
:::

::: solution exr:tplz-hilbert-norm
1. Hàm $\frac{1}{\sqrt x (j + x)}$ giảm với $x > 0$, nên tổng không nhỏ hơn tích phân của hàm này từ 1 đến $n + 1$. Với $x = jt^2$, tích phân là
$$ \int_1^{n+1} \frac{dx}{\sqrt x \, (j + x)} = \frac{2}{\sqrt j} \Big( \arctan \sqrt{\tfrac{n+1}{j}} - \arctan \sqrt{\tfrac1j} \, \Big) = \frac{2}{\sqrt j} \Big( \frac\pi2 - \arctan \sqrt{\tfrac{j}{n+1}} - \arctan \sqrt{\tfrac1j} \, \Big) . $$
Vì $\arctan t \le t$ với $t \ge 0$, số này không nhỏ hơn vế phải của khẳng định.

2. Ta đếm các hàng và các cột từ 1. Khi đó các phần tử của $H$ là $\frac{1}{j + k - 1} \ge \frac{1}{j + k}$. Theo phần 1,
$$ \langle f_n, H f_n \rangle \ge \sum_{j=1}^{n} \frac{1}{\sqrt j} \sum_{k=1}^{n} \frac{1}{\sqrt k \, (j + k)} \ge \pi h_n - \frac{2}{\sqrt{n+1}} \sum_{j=1}^{n} \frac{1}{\sqrt j} - 2 \sum_{j=1}^{n} \frac{1}{j^{3/2}} . $$
So sánh với các tích phân, ta được $\sum_{j \le n} j^{-1/2} \le 2\sqrt n$ và $\sum_{j \le n} j^{-3/2} \le 3$. Vậy vế phải không nhỏ hơn $\pi h_n - 4 - 6$. Vì $\lVert f_n \rVert_2^2 = h_n$, ta được $\lVert H \rVert \ge \pi - \frac{10}{h_n}$ với mỗi $n$, và $h_n \to \infty$. Cận còn lại, $\lVert H \rVert \le \pi$, có trong @ex:tplz-hilbert. Sự hội tụ này chậm. Các thương $\frac{\langle f_n, H f_n \rangle}{h_n}$ với $n = 10$, $100$ và $1000$ là 1.7038, 2.1292 và 2.3897.

3. Toán tử $H(b)$ chỉ chứa các hệ số $b_k$ với $k \ge 1$. Vậy $H(b) = H$, và $\pi = \lVert H(b) \rVert \le \lVert b \rVert_\infty$.
:::

::: solution exr:tplz-winding-one
1. Các hệ số là $a_k = c_{k-1}$. Vậy phần tử của $T_n(a)$ ở hàng $j$ và cột $k$ là $c_{j - (k+1)}$. Đây là phần tử của $T_{n+1}(c)$ ở hàng $j$ và cột $k + 1$, và ở đây $0 \le j \le n - 1$ và $1 \le k + 1 \le n$. Vậy cột 0 và hàng $n$ của $T_{n+1}(c)$ bị thiếu. Theo công thức tính nghịch đảo bằng các phần bù đại số, phần tử của $T_{n+1}(c)^{-1}$ ở hàng 0 và cột $n$ là $(-1)^n$ nhân với định thức khi bỏ hàng $n$ và cột 0, chia cho $D_{n+1}(c)$. Vậy phần tử này là $\frac{(-1)^n D_n(a)}{D_{n+1}(c)}$.

2. Với $c = \frac52 - z - \frac1z$, các phần tử của $T_n(a)$ là $c_{j-k-1}$. Trên đường chéo ta có $c_{-1} = -1$, và ở phía trên đường chéo ta có $c_{-2} = c_{-3} = \dots = 0$. Ma trận là tam giác dưới, và $D_n(a) = (-1)^n$.

3. Đặt $N = n + 1$. Ta viết phần tử này của $T_N(c)^{-1}$ thành tích trong của một vectơ hội tụ và vectơ $z^n$, là vectơ hội tụ yếu tới 0.

Đặt $L = T(c_+^{-1})$ và $U = T(c_-^{-1})$ như trong chứng minh của @thm:tplz-strong-szego, với $c$ ở vị trí của $a$. Gọi $L_N$, $U_N$ và $A_N$ là các góc cỡ $N$ của $L$, $U$ và $A$. Bước 2 của chứng minh đó nói rằng $A_N = \frac1G L_N T_N(c) U_N$. Toán tử $A - I$ là một tích $VW$ của hai toán tử Hilbert-Schmidt. Đặt $B_N = I + \Pi_N V W \Pi_N$. Toán tử này là $A_N$ trên không gian các đa thức bậc nhỏ hơn $N$, và là $I$ trên phần bù trực giao. Vì $\Pi_N V \to V$ và $W \Pi_N \to W$ theo chuẩn Hilbert-Schmidt, ta có $B_N \to A$ theo chuẩn toán tử. Toán tử $A$ là một tích của các hàm mũ, nên nó khả nghịch. Do đó $B_N$ khả nghịch khi $N$ lớn, và $B_N^{-1} \to A^{-1}$ theo chuẩn. Với các $N$ này,
$$ T_N(c)^{-1} = \frac1G \, U_N A_N^{-1} L_N . $$
Ma trận $L_N$ là tam giác dưới với số 1 trên đường chéo, nên $L_N z^n = z^n$, trong đó $n = N - 1$ là chỉ số cuối cùng. Đặt $u = U^* 1$. Khi đó
$$ \big( T_N(c)^{-1} \big)_{0, n} = \frac1G \langle 1, U_N A_N^{-1} z^n \rangle = \frac1G \langle \Pi_N u, B_N^{-1} z^n \rangle = \frac1G \langle v_N, z^n \rangle , \qquad v_N = (B_N^{-1})^* \, \Pi_N u . $$
Các vectơ $v_N$ hội tụ trong $H^2$ tới $v = (A^{-1})^* u$. Vậy $|\langle v_N, z^n \rangle| \le \lVert v_N - v \rVert_2 + |\langle v, z^n \rangle| \to 0$. Phần 1 cho
$$ \frac{D_n(a)}{G^n} = (-1)^n \, \frac{D_{n+1}(c)}{G^{n+1}} \, \langle v_N, z^n \rangle . $$
Thương ở vế phải hội tụ theo @thm:tplz-strong-szego, nên tích tiến tới 0.

Một ví dụ là $c = e^{z + 1/z}$ với $G = 1$. Với $n = 1, \dots, 7$, chương trình cho các định thức 1.59064, 0.95961, 0.35051, 0.09241, 0.01914, 0.00327 và 0.000476 của $a = zc$.
:::

::: solution exr:tplz-arc
1. Theo phần 2 của @prop:fejr-fejer-formula, $F_N = 1 + 2 \sum_{k=1}^{N} \big( 1 - \frac{k}{N+1} \big) \cos k\theta = 1 + \operatorname{Re} h$. Theo phần 3 của cùng mệnh đề đó, $F_N(\theta) \le \frac{1}{(N+1) \sin^2(\delta/2)}$ với $\delta \le |\theta| \le \pi$. Khi $N$ lớn, số này không vượt quá $\frac12$, và khi đó $\operatorname{Re} h \le - \frac12$ ở ngoài cung.

2. Hàm $e^h$ chỉnh hình trên $\mathbb{C}$, với giá trị $e^{h(0)} = 1$ tại 0. Ở ngoài cung, $|e^h| = e^{\operatorname{Re} h} \le e^{-1/2}$. Cho $\rho$ là một số với $e^{-1/2} < \rho < 1$. Các tổng riêng của chuỗi lũy thừa của $e^h$ hội tụ đều trên đường tròn, và mỗi tổng riêng có giá trị 1 tại 0. Vậy ta có thể lấy $q$ là một tổng riêng có bậc $d \ge 1$ đủ lớn.

3. Gọi $m$ là số nguyên lớn nhất với $md \le n$. Khi đó $q^m$ là một đa thức có bậc không vượt quá $n$ với $q^m(0) = 1$, và $a = 0$ trên cung. Theo @lem:tplz-least,
$$ \frac{D_{n+1}(a)}{D_n(a)} \le \int |q|^{2m} a \, dm \le \rho^{2m} a_0 . $$
Vì $m \ge \frac nd - 1$, số này không vượt quá $C \kappa^n$ với $\kappa = \rho^{2/d}$ và $C = \rho^{-2} a_0$. Tích của $n$ thương đầu tiên là $D_n(a) \le C^n \kappa^{n(n-1)/2}$. Vì $\kappa < 1$, định thức $D_n$ tiến tới 0 nhanh hơn mỗi $r^n$ với $r > 0$. Với $\delta = \frac\pi2$ và $a = 1$ ở ngoài cung, chương trình cho các thương 0.5, 0.2974, 0.1593, 0.0822, 0.0418, 0.0211 và 0.0106 khi $n = 0, \dots, 6$. Mỗi thương xấp xỉ một nửa thương đứng trước nó.
:::

::: solution exr:tplz-largest-eigenvalue
Đặt $g = M - a \ge 0$ và $\mu_n = M - \lambda_n$. Đây là trị riêng nhỏ nhất của $T_n(g) = M I - T_n(a)$. Ta có thể lấy $\theta_0 = 0$. Thật vậy, hàm $a(\theta + \theta_0)$ có các hệ số $a_k e^{ik\theta_0}$, và ma trận của nó là $R^{-1} T_n(a) R$, trong đó $R$ là ma trận đường chéo unita có các phần tử $e^{-ik\theta_0}$. Vậy các trị riêng không thay đổi. Đặt $\kappa = \frac12 |a''(0)|$.

1. Thương $r = \frac gs$ liên tục và dương với $\theta \ne 0$. Theo công thức Taylor, $g(\theta) = \kappa \theta^2 + o(\theta^2)$ và $s(\theta) = \theta^2 + o(\theta^2)$. Vậy $r$ trở thành liên tục trên cả đường tròn với $r(0) = \kappa > 0$. Giá trị nhỏ nhất và giá trị lớn nhất của $r$ là các hằng số $c_1$ và $c_2$.

2. Với một vectơ đơn vị $x \in \mathbb{C}^n$ và $p = \sum_k x_k z^k$, số $\int g |p|^2 \, dm$ là $\langle x, T_n(g) x \rangle$, theo @eq:tplz-quadratic-form. Vậy phần 1 cho
$$ c_1 \langle x, T_n(s) x \rangle \le \langle x, T_n(g) x \rangle \le c_2 \langle x, T_n(s) x \rangle . $$
Giá trị nhỏ nhất trên mọi vectơ đơn vị là trị riêng nhỏ nhất. Với $T_n(s)$, trị riêng này là $4 \sin^2 \frac{\pi}{2(n+1)}$, theo @eq:tplz-second-difference.

3. Cho $\varepsilon > 0$. Ở gần 0, ta có $r \le \kappa + \varepsilon$. Trên phần còn lại của đường tròn, $s$ có một cận dưới dương. Vậy có một hằng số $C_\varepsilon$ với $r \le \kappa + \varepsilon + C_\varepsilon s$ ở mọi nơi, tức là $g \le (\kappa + \varepsilon) s + C_\varepsilon s^2$. Đặt $x_k = \sqrt{\frac{2}{n+1}} \sin \frac{k\pi}{n+1}$ với $0 \le k \le n + 1$. Vectơ $(x_1, \dots, x_n)$ là vectơ riêng đơn vị của $T_n(s)$ ứng với trị riêng nhỏ nhất $\nu = 4 \sin^2 \frac{\pi}{2(n+1)}$. Gọi $p$ là đa thức của vectơ này. Khi đó $\int s |p|^2 \, dm = \nu$. Hàm $sp$ có các hệ số $\nu x_k$ với $1 \le k \le n$, và thêm hai hệ số ở hai đầu, là $-x_1$ và $-x_n$. Vì $x_n = x_1 \le \sqrt{\frac{2}{n+1}} \cdot \frac{\pi}{n+1}$,
$$ \int s^2 |p|^2 \, dm = \nu^2 + 2x_1^2 \le \nu^2 + \frac{4\pi^2}{(n+1)^3} . $$
Vậy $n^2 \mu_n \le n^2 \int g |p|^2 \, dm \le (\kappa + \varepsilon) n^2 \nu + C_\varepsilon n^2 \big( \nu^2 + \frac{4\pi^2}{(n+1)^3} \big)$. Vế phải tiến tới $(\kappa + \varepsilon) \pi^2$. Điều này đúng với mỗi $\varepsilon > 0$.

4. Ta chỉ ra rằng $\liminf_n n^2 \mu_n \ge \kappa \pi^2$. Ý tưởng là xem các vectơ riêng đơn vị ở thang $\frac1n$. Một dãy con hội tụ tới một hàm trên $[0, 1]$, và bài toán trở thành một bất đẳng thức cho hàm này.

*Một hàm giới hạn.* Gọi $y_0, \dots, y_{n-1}$ là các phần tử của một vectơ riêng đơn vị của $T_n(g)$ ứng với $\mu_n$, đặt $y_k = 0$ với mọi $k \in \mathbb{Z}$ khác, và đặt $p = \sum_k y_k z^k$. Theo các phần 1 và 2,
$$ \sum_{k \in \mathbb{Z}} |y_{k+1} - y_k|^2 = \int s |p|^2 \, dm \le \frac{\mu_n}{c_1} \le \frac{C}{n^2} $$
với một hằng số $C$. Gọi $v_n$ là hàm liên tục trên $\mathbb{R}$ với $v_n(\frac kn) = \sqrt n \, y_k$ và tuyến tính giữa các điểm này. Đạo hàm của nó trên một khoảng như vậy là $n^{3/2} (y_{k+1} - y_k)$, nên $\int |v_n'|^2 \, dx \le C$. Theo bất đẳng thức Cauchy-Schwarz, $|v_n(x) - v_n(x')| \le \sqrt{C |x - x'|}$. Ngoài ra, $v_n = 0$ ở ngoài $[-\frac1n, 1]$. Theo @thm:asc-arzela-ascoli, một dãy con hội tụ đều tới một hàm liên tục $u$, và hàm này bằng 0 ở ngoài $[0, 1]$. Ta chọn dãy con sao cho $n^2 \mu_n$ cũng tiến tới giới hạn dưới của nó. Hàm bậc thang $u_n(x) = \sqrt n \, y_k$ với $\frac kn \le x < \frac{k+1}{n}$ khác $v_n$ không quá $\sqrt{C/n}$. Vậy cũng có $u_n \to u$ đều, và $\int |u|^2 \, dx = \lim \int |u_n|^2 \, dx = 1$.

*Biến đổi Fourier.* Với $\hat u_n(\xi) = \int u_n(x) e^{-2\pi i x\xi} \, dx$, ta cộng các tích phân trên từng bậc thang:
$$ \hat u_n(\xi) = \frac{1}{\sqrt n} \, p \big( e^{-2\pi i \xi/n} \big) \int_0^1 e^{-2\pi i t\xi/n} \, dt , \qquad |\hat u_n(\xi)|^2 \le \frac1n \big| p \big( e^{-2\pi i\xi/n} \big) \big|^2 . $$
Ta đặt $\theta = - \frac{2\pi\xi}{n}$ trong tích phân cho $\mu_n$ và được
$$ n^2 \mu_n = n^2 \int g |p|^2 \, dm \ge \int_{-n/2}^{n/2} n^2 g \Big( - \frac{2\pi\xi}{n} \Big) \, |\hat u_n(\xi)|^2 \, d\xi . $$
Với mỗi $\xi$ cố định, ta có $n^2 g(- \frac{2\pi\xi}{n}) \to 4\pi^2 \kappa \, \xi^2$ và $\hat u_n(\xi) \to \hat u(\xi)$ dọc theo dãy con. Theo bổ đề Fatou (@thm:mct-fatou),
$$ \liminf_{n \to \infty} n^2 \mu_n \ge \kappa \int_{-\infty}^{\infty} 4\pi^2 \xi^2 \, |\hat u(\xi)|^2 \, d\xi . $$

*Bất đẳng thức cho $u$.* Còn phải chỉ ra rằng tích phân ở vế phải không nhỏ hơn $\pi^2$. Cho $N \ge 1$ và $h = \frac1N$. Vì $|2\pi\xi| \ge \frac1h |e^{2\pi i h\xi} - 1|$, và $u(x + h) - u(x)$ có biến đổi Fourier $(e^{2\pi i h\xi} - 1) \hat u(\xi)$, định lý Plancherel (@thm:plch-plancherel) cho
$$ \int_{-\infty}^{\infty} 4\pi^2 \xi^2 \, |\hat u|^2 \, d\xi \ge \frac{1}{h^2} \int_{-\infty}^{\infty} |u(x + h) - u(x)|^2 \, dx = \frac{1}{h^2} \int_0^h \sum_{k \in \mathbb{Z}} \big| u(t + kh + h) - u(t + kh) \big|^2 \, dt . $$
Với một $t \in (0, h)$ cố định, chỉ $N$ số $u(t + kh)$ với $0 \le k < N$ có thể khác 0. Theo trị riêng nhỏ nhất của $T_N(s)$, tổng này không nhỏ hơn $4 \sin^2 \frac{\pi}{2(N+1)} \sum_k |u(t + kh)|^2$. Ta lấy tích phân theo $t$. Tích phân của tổng cuối cùng là $\int |u|^2 \, dx = 1$, nên vế trái không nhỏ hơn $4N^2 \sin^2 \frac{\pi}{2(N+1)}$ với mỗi $N$. Khi $N \to \infty$, số này tiến tới $\pi^2$.

Cùng với phần 3, giới hạn tồn tại, và bằng $\kappa \pi^2 = \frac{\pi^2}{2} |a''(\theta_0)|$. Với $a = 2\cos\theta$, giới hạn là $\pi^2 = 9.8696$, và chương trình cho $n^2 \mu_n = 9.5466$, $9.7714$ và $9.8450$ khi $n = 60$, $200$ và $800$. Với $a = 2\cos\theta + \cos 2\theta$, ta có $a''(0) = -6$. Giới hạn là $3\pi^2 = 29.609$, và các số tương ứng là 28.234, 29.190 và 29.504.
:::

::: solution exr:tplz-jump-power
1. Với mỗi số nguyên $k$, ta có $\beta - k \ne 0$, và
$$ a_k = \frac{e^{-i\pi\beta}}{2\pi} \int_0^{2\pi} e^{i(\beta - k)\theta} \, d\theta = \frac{e^{-i\pi\beta} \, (e^{2\pi i\beta} - 1)}{2\pi i (\beta - k)} = \frac{\sin \pi\beta}{\pi(\beta - k)} . $$

2. Trong ma trận cỡ $n + 1$, với mỗi $j < n$, ta lấy hàng $j$ trừ đi $\frac{x_n + y_n}{x_j + y_n}$ lần hàng cuối cùng. Phần tử mới ở cột $k$ là
$$ \frac{1}{x_j + y_k} - \frac{x_n + y_n}{(x_j + y_n)(x_n + y_k)} = \frac{(x_n - x_j)(y_n - y_k)}{(x_j + y_k)(x_j + y_n)(x_n + y_k)} . $$
Với $k = n$, phần tử này bằng 0. Vậy định thức là $\frac{1}{x_n + y_n}$ nhân với định thức của $n$ hàng đầu và $n$ cột đầu. Ở đó, hàng $j$ có nhân tử chung $\frac{x_n - x_j}{x_j + y_n}$, và cột $k$ có nhân tử chung $\frac{y_n - y_k}{x_n + y_k}$. Phần còn lại là ma trận $\big( \frac{1}{x_j + y_k} \big)$ cỡ $n$.

3. Theo phần 1, $a_{j-k} = \frac{\sin \pi\beta}{\pi} \cdot \frac{1}{(\beta - j) + k}$. Ta dùng phần 2 với $x_j = \beta - j$ và $y_k = k$, và đặt $m = n - j$. Khi đó $x_n - x_j = -m$, $y_n - y_j = m$, $x_n + y_j = \beta - m$, $x_j + y_n = \beta + m$ và $x_n + y_n = \beta$. Vậy
$$ \frac{D_{n+1}(a)}{D_n(a)} = \frac{\sin \pi\beta}{\pi\beta} \prod_{m=1}^{n} \frac{-m^2}{\beta^2 - m^2} = \frac{\sin \pi\beta}{\pi\beta} \prod_{m=1}^{n} \Big( 1 - \frac{\beta^2}{m^2} \Big)^{-1} = \prod_{m=n+1}^{\infty} \Big( 1 - \frac{\beta^2}{m^2} \Big) . $$
Bước cuối cùng là công thức tích của hàm sin (@thm:ent-sine-product). Không có nhân tử nào bằng 0, vì $\beta$ không phải là số nguyên. Khi $n$ lớn, lôgarit của thương là
$$ - \beta^2 \sum_{m > n} \frac{1}{m^2} + O \Big( \sum_{m > n} \frac{1}{m^4} \Big) = - \frac{\beta^2}{n} + O \Big( \frac{1}{n^2} \Big) . $$
Ta cộng các số này từ một chỉ số cố định đến $n - 1$. Tổng của các số hạng thứ nhất là $- \beta^2 \log n$ cộng một dãy hội tụ, và tổng của các sai số hội tụ. Vậy $D_n(a) \, n^{\beta^2}$ là một hằng số $\ne 0$ nhân với hàm mũ của một dãy hội tụ, và giới hạn của nó khác 0.

4. Các hàm `Jump` và `Det` của gói cho bốn số đầu tiên của mỗi hàng. Cột cuối cùng là $n^{\beta^2} D_n$ với $n = 256$.

| $\beta$ | $D_4$ | $D_{16}$ | $D_{64}$ | $D_{256}$ | $256^{\beta^2} D_{256}$ |
| --- | --- | --- | --- | --- | --- |
| $\frac14$ | 0.82865 | 0.76009 | 0.69702 | 0.63917 | 0.90392 |
| $\frac12$ | 0.45565 | 0.32248 | 0.22804 | 0.16125 | 0.64500 |
| $\frac34$ | 0.13990 | 0.064222 | 0.029448 | 0.013502 | 0.30552 |
| $\frac i2$ | 2.03294 | 2.87073 | 4.05944 | 5.74088 | 1.43522 |

Các hệ số góc giữa $n = 64$ và $n = 128$ là $-0.062499$, $-0.249996$, $-0.562495$ và $0.249993$. Các số mũ dự đoán $-\beta^2$ là $-0.0625$, $-0.25$, $-0.5625$ và $0.25$. Với $\beta = \frac i2$, hàm này là $a = e^{-(\theta - \pi)/2}$. Hàm này dương và có một bước nhảy từ $e^{-\pi/2}$ đến $e^{\pi/2}$ tại $\theta = 0$. Vậy với một ký hiệu dương có bước nhảy, các định thức tăng khi $G = 1$.
:::

::: solution exr:tplz-lean-tridiagonal
Như trong @prop:tplz-singular-example, khai triển theo hàng đầu tiên rồi theo cột đầu tiên cho $\det A_{n+2} = 2 \det A_{n+1} - \det A_n$. Phép quy nạp được thực hiện đồng thời cho hai giá trị liên tiếp.

```lean
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Tactic.Ring

open Matrix

/-- The matrix with 2 on the diagonal and -1 on the two neighboring diagonals. -/
def tri (n : ℕ) : Matrix (Fin n) (Fin n) ℤ := fun j k =>
  if j.val = k.val then 2 else if j.val = k.val + 1 ∨ k.val = j.val + 1 then -1 else 0

theorem tri_rec (n : ℕ) :
    (tri (n + 2)).det = 2 * (tri (n + 1)).det - (tri n).det := by
  rw [det_succ_row_zero, Fin.sum_univ_succ, Fin.sum_univ_succ, Finset.sum_eq_zero]
  · have h0 : (tri (n + 2)).submatrix Fin.succ (Fin.succAbove 0) = tri (n + 1) := by
      ext j k; simp [tri]
    have h1 : ((tri (n + 2)).submatrix Fin.succ (Fin.succAbove (Fin.succ 0))).det
        = -(tri n).det := by
      rw [det_succ_column_zero, Fin.sum_univ_succ, Finset.sum_eq_zero]
      · have h2 : ((tri (n + 2)).submatrix Fin.succ (Fin.succAbove (Fin.succ 0))).submatrix
            (Fin.succAbove 0) Fin.succ = tri n := by
          ext j k; simp [tri, Fin.succAbove]
        rw [h2]; simp [tri]
      · intro j _
        simp [tri]
    rw [h0, h1]
    simp [tri]
    ring
  · intro k _
    simp [tri]

theorem tri_det (n : ℕ) : (tri n).det = n + 1 ∧ (tri (n + 1)).det = n + 2 := by
  induction n with
  | zero => simp [tri]
  | succ n ih =>
    refine ⟨by rw [ih.2]; push_cast; ring, ?_⟩
    rw [tri_rec, ih.1, ih.2]; push_cast; ring

theorem det_tri (n : ℕ) : (tri n).det = n + 1 := (tri_det n).1
```
:::
