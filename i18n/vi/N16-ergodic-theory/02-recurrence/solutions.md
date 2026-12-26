---
title: "Lời giải"
source: content/N16-ergodic-theory/02-recurrence/solutions.md
source_hash: "af0dcd2e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:prc-opening
1. Theo modulo $2$ ma trận là $A = \begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix}$, và $A^2 = \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$, $A^3 = I$. Chu kỳ là $3$.
2. Bức ảnh trở lại khi mỗi điểm ảnh nằm ở một chỗ vốn có cùng màu. Các điểm ảnh không nhất thiết ở đúng chỗ của chúng. Một bức ảnh chỉ có một màu trở lại sau một bước.
:::

::: answer chk:prc-poincare
1. Ở bước $N\mu(B) \le 1$. Với $\mu(X) = \infty$, các tập rời nhau có độ đo bằng nhau không cho cận nào.
2. Mỗi điểm trở lại tại mỗi thời điểm $n \ge 1$, và $B = \emptyset$.
3. Không có điểm nào như vậy. Điểm $T^n x$ thuộc $[0, \frac12)$ khi và chỉ khi chữ số nhị phân thứ $n + 1$ của $x$ là $0$. Nếu quỹ đạo của $x \in [0, \frac12)$ không bao giờ quay lại thì các chữ số của $x$ sẽ là $0, 1, 1, 1, \dots$ Khi đó $x = \frac12$, một điểm không thuộc tập đã cho.
:::

::: answer chk:prc-return
1. Ánh xạ $T^4$ là ánh xạ đồng nhất, và $A$ rời với $T^{-n}A$ khi $n = 1, 2, 3$. Vậy $r_A = 4$ trên $A$, và tích phân là $4 \cdot \frac18 = \frac12$. Các điểm có lúc đi vào $A$ là các điểm của bốn khoảng $[\frac j4, \frac j4 + \frac18)$, với độ đo $\frac12$.
2. Với $00$ ta có $e_0 = 1 + \frac12 e_1 + \frac12 e_0$ và $e_1 = 1 + \frac12 e_0$, nên $e_0 = 6$. Với $01$ ta chờ trung bình $2$ lần tung tới số $0$ đầu tiên, rồi $2$ lần tới số $1$ đầu tiên, tổng cộng $4$. Thời gian quay lại trung bình là $4$ cho cả hai từ.
3. Theo định lý Kac, $\int_A \big( \frac{1}{\mu(A)} - r_A \big) \, d\mu = 1 - 1 = 0$. Hàm dưới dấu tích phân không âm, nên nó bằng $0$ hầu khắp nơi trên $A$.
:::

::: answer chk:prc-towers
1. Lấy $B = [0, \frac14) \cup [\frac12, \frac34)$, và khi đó $T^{-1}B$ là phần còn lại của đường tròn. Định lý không áp dụng được vì phép quay theo $\frac14$ không ergodic.
2. Với $k = 0$ tập $B$ sẽ chứa $A = E_0$. Một điểm $x$ của $A$ có thể lại đi vào $B$ sau ít hơn $n$ bước, chẳng hạn nếu $Tx \in A$. Khi đó $B$ và $T^{-1}B$ không rời nhau.
:::

::: answer chk:prc-return-bounds
1. Không. Các số có $2j + 1$ chữ số, gồm $9 \cdot 10^{2j}$ số, là một khối không chứa phần tử nào của tập, và $j$ lớn tùy ý.
2. Với ánh xạ nhân đôi, $\mu(A \cap T^{-n}A) = \frac14$ với mỗi $n \ge 1$, vì tập này được cho bởi hai chữ số nhị phân. Vậy $R_A$ chứa mọi $n \ge 1$. Trong trường hợp thứ hai, $T^{-n}A = A$ với $n$ chẵn, và $T^{-n}A$ rời với $A$ khi $n$ lẻ. Vậy $R_A$ gồm các số chẵn.
:::

::: answer chk:prc-vdw
1. Khoảng cách giữa $T^{jn}x$ và $x$ là khoảng cách từ $jn\alpha$ tới số nguyên gần nhất. Nó không phụ thuộc vào $x$. Vậy mọi điểm đều thỏa mãn điều kiện với cùng các $n$, đó là những số mà $jn\alpha$ cách một số nguyên ít hơn $\varepsilon$ với mọi $1 \le j \le k$. Chỉ cần $n\alpha$ cách một số nguyên ít hơn $\frac\varepsilon k$ là đủ.
2. Ta có $W(r, 2) = r + 1$, vì hai số cùng màu là một cấp số cộng, và $r$ số có thể có các màu khác nhau. Còn $W(1, k) = k$.
:::

::: answer chk:prc-infinite
1. Ta có $D = \{ y \ne 0 \}$, sai khác một tập không, và $C$ là một tập không. Với $y \ne 0$ ánh xạ chuyển điểm đi một đoạn $y$ trong hàng của nó. Các tập $\{ 0 \le x < y \}$ và $\{ y < x \le 0 \}$ là các tập lang thang, và các ảnh của chúng dưới mọi $T^n$ lấp đầy $\{ y \ne 0 \}$.
2. Có. Với $0 \le i < j$ ta có $T^{-i}W \cap T^{-j}W = T^{-i}(W \cap T^{-(j-i)}W) = \emptyset$.
:::

::: answer chk:prc-computing
1. Sau $01$ trạng thái là $01$. Tại $t = 1$ một nửa khối lượng ở $10$ và một nửa ở $11$. Tại $t = 2$ trạng thái $10$ gửi $\frac14$ tới $00$ và $\frac14$ tới $01$, còn $11$ gửi $\frac14$ tới $10$ và $\frac14$ tới $11$. Vậy $P(r = 2) = \frac14$, và khối lượng này được lấy ra. Tại $t = 3$ mỗi trạng thái $00$ và $10$ gửi $\frac18$ tới $01$, nên $P(r = 3) = \frac14$.
2. Cách tô màu $1, \dots, m$ là tốt, nên mỗi cấp số cộng trong đó có hai màu. Một cấp số cộng mới phải chứa $m + 1$, và đây là số hạng cuối của nó.
:::

## Lời giải

::: solution exr:prc-permutation
Cho $\ell$ là độ dài của chu trình chứa $x \in A$. Khi đó $T^{j\ell}x = x$ với mọi $j \ge 1$, nên $x$ quay lại $A$ vô hạn lần. Không cần tập không nào.

Với $A = \{x\}$ ta có $r_A(x) = \ell$. Tích phân trong @eq:prc-kac là $\ell \cdot \frac1n$. Các điểm có lúc đi vào $A$ là $\ell$ điểm của chu trình, với độ đo $\frac{\ell}{n}$. Với một điểm của chu trình nằm ngoài $A$, $r_A$ là số bước để tới $x$, và bên ngoài chu trình $r_A = \infty$.
:::

::: solution exr:prc-doubling
Cho $x \in A$ có các chữ số nhị phân $0, d_2, d_3, \dots$ Khi đó $T^n x \in A$ khi và chỉ khi $d_{n+1} = 0$. Vậy $r_A(x) = n$ khi và chỉ khi $d_2 = \dots = d_n = 1$ và $d_{n+1} = 0$. Đó là $n$ điều kiện trên các chữ số độc lập, nên $\mu_A(r_A = n) = 2^{-n}$. Trung bình là $\sum_{n \ge 1} n 2^{-n} = 2 = 1/m(A)$, đúng như định lý Kac nói.
:::

::: solution exr:prc-integers
Các tập $T^{-n}B$ vẫn rời nhau và có cùng độ đo như $B$. Bước $N \mu(B) \le \mu(X)$ không cho gì khi $\mu(X) = \infty$. Tập $A = \{0\}$ là một phản ví dụ: điểm $0$ không bao giờ quay lại.

Quỹ đạo của $x$ là $x, x + 1, x + 2, \dots$ Vậy $x$ quay lại $A$ vô hạn lần khi và chỉ khi $A$ có vô hạn phần tử lớn hơn $x$. Điều này đúng với mỗi $x \in A$ khi và chỉ khi $A$ rỗng hoặc không bị chặn từ phía trên.
:::

::: solution exr:prc-cat-square
Theo @thm:prc-kac trung bình là $1/m(S) = 16$.

Với $(x, y) \in S$ ta có $2x + y < \frac34$ và $x + y < \frac12$, nên không có gì phải rút gọn theo modulo $1$. Do đó $T(x, y) \in S$ khi và chỉ khi $2x + y < \frac14$, và khi đó cũng có $x + y < \frac14$. Các điểm này tạo thành một tam giác vuông với hai cạnh góc vuông $\frac18$ và $\frac14$. Diện tích của nó là $\frac{1}{64}$, bằng một phần tư của $m(S) = \frac{1}{16}$. Vậy trung bình $16$ đến từ nhiều lần quay lại sớm và một số lần quay lại muộn.
:::

::: solution exr:prc-soon-sharp
Cho $X = \mathbb{Z}/N$, cho mỗi điểm độ đo $\frac1N$, và cho $Tx = x + 1$ và $A = \{0\}$. Khi đó $T^{-n}A = \{-n\}$, và tập này rời với $A$ khi $1 \le n < N$. Vậy số $n$ đầu tiên trong @prop:prc-soon có thể lớn bằng $1/\mu(A)$.
:::

::: solution exr:prc-induced-ergodic
Cho $E \subseteq A$ có độ đo dương, và cho $T_A^{-1}E = E$, sai khác một tập không. Ta chứng minh rằng $\mu_A(E) = 1$. Cho $F = \bigcup_{n \ge 0} E_n(E)$ là tập các điểm đi vào $A$ lần đầu tại một điểm của $E$. Phần đầu của @lem:prc-entry cho
$$ T^{-1}F = \bigcup_{n \ge 1} E_n(E) \cup T_A^{-1}E , \qquad F = \bigcup_{n \ge 1} E_n(E) \cup E . $$
Vậy $T^{-1}F = F$, sai khác một tập không. Hệ là ergodic, nên $\mu(F)$ là $0$ hoặc $1$ theo @thm:mps-ergodic-forms. Vì $E \subseteq F$, nó là $1$. Các tập $E_n(E)$ với $n \ge 1$ không gặp $A$, nên $F \cap A = E$. Do đó $\mu(E) = \mu(F \cap A) = \mu(A)$.
:::

::: solution exr:prc-differences
Chọn $N$ với $N \mu(A) > 1$. Các tập $T^{-n_1}A, \dots, T^{-n_N}A$ đều có độ đo $\mu(A)$. Nếu chúng đôi một giao nhau theo các tập không thì hợp của chúng sẽ có độ đo $N\mu(A) > 1$. Vậy có $i < j$ sao cho $T^{-n_i}A \cap T^{-n_j}A = T^{-n_i}(A \cap T^{-(n_j - n_i)}A)$ có độ đo dương. Đó là độ đo của $A \cap T^{-(n_j - n_i)}A$.
:::

::: solution exr:prc-vdw-finite
Giả sử với một $r$ và một $k$ nào đó, mỗi $N$ có một cách tô màu $c_N$ của $1, \dots, N$ không có cấp số cộng $k$ số hạng nào cùng một màu. Vô hạn cách tô trong các $c_N$ cho số $1$ cùng một màu. Trong số đó, vô hạn cách tô cho số $2$ cùng một màu, và cứ thế tiếp tục. Cho $c(m)$ là màu tìm được ở bước $m$. Đây là một cách tô màu mọi số nguyên dương. Với mỗi $m$, có một $c_N$ nào đó với $N \ge m$ trùng với $c$ trên $1, \dots, m$.

Theo @thm:prc-vdw cách tô màu $c$ có một cấp số cộng $k$ số hạng cùng một màu. Cho $m$ là số hạng cuối của nó. Một cách tô màu $c_N$ trùng với $c$ trên $1, \dots, m$ có cùng cấp số cộng ấy, và đây là một mâu thuẫn.
:::

::: solution exr:prc-colorings
Cho $c_i$ là màu của $i$. Sau khi đổi chỗ hai màu nếu cần, ta có $c_5 = \mathrm{R}$.

*Trường hợp $c_4 = \mathrm{R}$.* Các cấp số cộng $3, 4, 5$ và $4, 5, 6$ buộc $c_3 = c_6 = \mathrm{B}$. Còn lại bốn điều kiện: $c_2, c_8$ không cùng là R (từ $2, 5, 8$), $c_1, c_7$ không cùng là R (từ $1, 4, 7$), $c_7, c_8$ không cùng là B (từ $6, 7, 8$), và $c_1, c_2$ không cùng là B (từ $1, 2, 3$). Nếu $c_8 = \mathrm{R}$ thì $c_2 = \mathrm{B}$, $c_1 = \mathrm{R}$ và $c_7 = \mathrm{B}$. Nếu $c_8 = \mathrm{B}$ thì $c_7 = \mathrm{R}$, $c_1 = \mathrm{B}$ và $c_2 = \mathrm{R}$. Ta được RBBRRBBR và BRBRRBRB.

*Trường hợp $c_4 = \mathrm{B}$.* Nếu $c_3 = \mathrm{R}$ thì $1, 3, 5$ và $3, 5, 7$ buộc $c_1 = c_7 = \mathrm{B}$, và $1, 4, 7$ đều là B. Vậy $c_3 = \mathrm{B}$. Khi đó $c_2 = \mathrm{R}$ (từ $2, 3, 4$), $c_8 = \mathrm{B}$ (từ $2, 5, 8$), $c_6 = \mathrm{R}$ (từ $4, 6, 8$), $c_7 = \mathrm{B}$ (từ $5, 6, 7$) và $c_1 = \mathrm{R}$ (từ $1, 4, 7$). Ta được RRBBRRBB.

Kiểm tra $12$ cấp số cộng trong $1, \dots, 8$ cho thấy cả ba cách tô màu đều tốt. Kể cả việc đổi chỗ hai màu thì có sáu cách.
:::

::: solution exr:prc-waiting
Với $n \ge 1$ và $x \in X$, ta có $r_A(x) = n$ khi và chỉ khi quỹ đạo của $Tx$ đi vào $A$ lần đầu tại thời điểm $n - 1$. Vậy $\{ x \in X : r_A(x) = n \} = T^{-1}E_{n-1}$. Theo @eq:prc-kac-tail độ đo của nó là $\mu(E_{n-1}) = \mu(A \cap \{ r_A \ge n \})$. Vì hệ là ergodic, $r_A < \infty$ hầu khắp nơi (@thm:mps-ergodic-forms). Do đó
$$ \int_X r_A \, d\mu = \sum_{n \ge 1} n \, \mu( A \cap \{ r_A \ge n \} ) = \int_A \sum_{n = 1}^{r_A} n \, d\mu = \frac12 \int_A r_A (r_A + 1) \, d\mu . $$
Các số hạng không âm, nên có thể đổi thứ tự tổng và tích phân (@prop:mct-series). Cả hai vế có thể là $\infty$.

Với từ $000$ vế phải là $12$. Bây giờ hãy bắt đầu đếm sau lần tung đầu tiên của $x$. Khi đó từ hoàn thành sau $r_A + 2$ lần tung, và điều này cho $14$ lần tung của @ex:prc-coin.
:::

::: solution exr:prc-aperiodic
*Các tập $F_i$.* Vì không gian là chuẩn, ta có thể lấy $X$ là một tập con Borel của một không gian mêtric compact (@def:mps-standard). Cho $U_1, U_2, \dots$ là một cơ sở đếm được của các tập mở của nó. Chọn $N > \frac{n}{\varepsilon}$ và đặt
$$ F_i = U_i \setminus \bigcup_{1 \le j < N} T^{-j}U_i . $$
Với $x \in F_i$ và $1 \le j < N$, điểm $T^j x$ không thuộc $U_i$, nên $F_i \cap T^{-j}F_i = \emptyset$. Nếu $x$ không tuần hoàn thì các điểm $Tx, \dots, T^{N-1}x$ khác $x$. Vậy có một $U_i$ chứa $x$ và không chứa điểm nào trong số đó, và $x \in F_i$. Do đó các $F_i$ phủ hầu hết $X$.

*Một tập nhỏ mà hầu mọi quỹ đạo đi vào.* Cho $i(x)$ là số $i$ nhỏ nhất sao cho $T^m x \in F_i$ với vô hạn $m$. Hầu mọi $x$ thuộc một $F_i$ nào đó và quay lại nó vô hạn lần (@thm:prc-poincare), nên $i(x)$ tồn tại hầu khắp nơi. Ta cũng có $i(Tx) = i(x)$. Đặt
$$ A = \bigcup_{i \ge 1} \{ x \in F_i : i(x) = i \} . $$
Cho $0 \le a < b < N$, và giả sử $x \in T^{-a}A \cap T^{-b}A$. Với $i = i(x) = i(T^a x) = i(T^b x)$, cả $T^a x$ và $T^b x$ đều thuộc $F_i$. Nhưng $F_i \cap T^{-(b-a)}F_i = \emptyset$. Vậy $A, T^{-1}A, \dots, T^{-(N-1)}A$ đôi một rời nhau, và $\mu(A) \le \frac1N < \frac\varepsilon n$. Nếu $i(x) = i$ thì quỹ đạo của $x$ ghé thăm $F_i$ vô hạn lần, và mỗi lần như vậy là một lần ghé thăm $A$. Vậy hầu mọi $x$ đi vào $A$.

*Tháp.* Chứng minh của @thm:prc-rokhlin chỉ dùng hai điều về $A$: rằng $\mu(A) < \frac{\varepsilon}{n}$, và rằng hầu mọi điểm đi vào $A$. Vậy nó cho tháp mà không cần thay đổi gì.
:::

::: solution exr:prc-conservative
*Phần 1.* Cho $T$ không tiêu tán và $A \in \mathcal{B}$. Tập $B = A \setminus \bigcup_{n \ge 1} T^{-n}A$ là tập lang thang, như chứng minh của @thm:prc-poincare cho thấy. Vậy $\mu(B) = 0$. Một điểm của $A$ chỉ quay lại hữu hạn lần thì thuộc $\bigcup_{n \ge 0} T^{-n}B$, một tập không. Với chiều ngược lại, cho $W$ là tập lang thang. Không điểm nào của $W$ quay lại $W$. Theo giả thiết hầu mọi điểm của $W$ quay lại, nên $\mu(W) = 0$.

*Phần 2.* Cho $T$ khả nghịch. Với $E \in \mathcal{B}$ đặt $O(E) = \bigcup_{n \in \mathbb{Z}} T^n E$. Tập này thỏa mãn $T O(E) = O(E)$. Cho $D$ là hợp của các tập lang thang $W_1, W_2, \dots$, và đặt
$$ P_i = W_i \setminus \bigcup_{j < i} O(W_j) , \qquad W = \bigcup_{i \ge 1} P_i . $$

Các tập $T^n W$ đôi một rời nhau. Để có điều này, chỉ cần không $x \in W$ nào có $T^n x \in W$ với $n \ge 1$. Cho $x \in P_i$ và $T^n x \in P_j$. Nếu $i = j$ thì $x$ và $T^n x$ thuộc tập lang thang $W_i$, điều không thể xảy ra. Nếu $i < j$ thì $T^n x \in O(W_i)$, và nếu $i > j$ thì $x \in O(W_j)$. Định nghĩa của $P_j$ và $P_i$ loại trừ điều này.

Hợp của các $T^n W$ là $O(W)$. Nó chứa $D$: nếu $W_j \subseteq O(W)$ với mọi $j < i$ thì $O(W_j) \subseteq O(W)$ với các $j$ này, và $W_i \subseteq P_i \cup \bigcup_{j < i} O(W_j) \subseteq O(W)$. Với bao hàm thức còn lại, ta có $W \subseteq D$, và $T^{-1}D = D$, sai khác một tập không, theo phần 1 của định lý. Các ánh xạ $T$ và $T^{-1}$ đưa các tập không thành các tập không, nên $T^n D = D$, sai khác các tập không, với mọi $n \in \mathbb{Z}$. Do đó $O(W) \subseteq D$, sai khác một tập không.
:::

::: solution exr:prc-divergence
Cho $W$ là tập lang thang và $0 \le n \le N$. Ánh xạ $T^{N-n}$ bảo toàn $\mu$, nên
$$ \int_W f(T^n x) \, d\mu = \int_X (1_W \cdot f \circ T^n) \circ T^{N-n} \, d\mu = \int_{T^{-(N-n)}W} f(T^N x) \, d\mu . $$
Các tập $T^{-(N-n)}W$ với $0 \le n \le N$ rời nhau. Cộng các đẳng thức này, ta được
$$ \int_W \sum_{n=0}^{N} f(T^n x) \, d\mu \le \int_X f(T^N x) \, d\mu = \int_X f \, d\mu < \infty . $$
Khi $N \to \infty$, tổng ở vế trái tăng tới $\infty$ hầu khắp nơi. Theo định lý hội tụ đơn điệu (@thm:mct-monotone), vế trái sẽ dần tới $\infty$ nếu $\mu(W) > 0$. Vậy $\mu(W) = 0$. Ánh xạ không cần khả nghịch.
:::

::: solution exr:prc-cat-period
Ta tính với các ma trận modulo $N$. Ma trận $A$ có vết $3$ và định thức $1$, nên $A^2 = 3A - I$. Bằng quy nạp, mỗi lũy thừa của $A$ thuộc tập $R = \{ aI + bA : a, b \in \mathbb{Z}/N \}$. Tập này có không quá $N^2$ phần tử, và một trong số đó là ma trận không. Một lũy thừa của $A$ khả nghịch và $N \ge 2$, nên nó khác ma trận không.

Cho $p$ là chu kỳ. Các lũy thừa $A, A^2, \dots, A^p$ khác nhau, vì $A^i = A^j$ với $i < j$ cho $A^{j-i} = I$ và do đó $j - i \ge p$. Vậy $p \le N^2 - 1$.
:::

::: solution exr:prc-boshernitzan
Cho $H = \mathcal{H}^\beta(X) < \infty$. Với mỗi $\delta > 0$ không gian có một phủ đếm được gồm các tập có đường kính không quá $\delta$, nên nó khả li. Do đó $x \mapsto d(T^n x, x)$ là một hàm Borel. Cho $Z$ là tập các $x$ có $n^{1/\beta} d(T^n x, x) \to \infty$, và giả sử $\mu(Z) > 0$. Chọn $K > 0$ với $K^{-\beta}(H + 1) < \frac13 \mu(Z)$.

*Một phần tốt của $Z$.* Với $x \in Z$ có một $p$ sao cho $n^{1/\beta} d(T^n x, x) \ge K$ với mọi $n \ge p$. Tập các $x \in Z$ mà một $p$ cho trước dùng được tăng dần tới $Z$ khi $p \to \infty$. Vậy có một $p$ mà tập $A$ tương ứng có $\mu(A) \ge \frac12 \mu(Z)$. Không điểm nào của $Z$ là điểm tuần hoàn, vì một điểm tuần hoàn có $d(T^n x, x) = 0$ với vô hạn $n$. Vậy với mỗi $x \in A$ các khoảng cách $d(T^n x, x)$ với $1 \le n < p$ có giá trị nhỏ nhất dương. Do đó có một $\delta > 0$ sao cho tập $A'$ các $x \in A$ có $d(T^n x, x) \ge \delta$ với $1 \le n < p$ thỏa mãn $\mu(A') \ge \frac13 \mu(Z)$.

*Một phủ.* Theo định nghĩa của $\mathcal{H}^\beta$, có một phủ của $X$ bằng các tập $U_1, U_2, \dots$ với các đường kính $\rho_i < \delta$ và $\sum_i \rho_i^\beta \le H + 1$. Ta có thể lấy các tập đóng, vì một tập và bao đóng của nó có cùng đường kính. Cho $B_i = A' \cap U_i$.

*Định lý Kac.* Giả sử $\mu(B_i) > 0$. Theo @thm:prc-kac tích phân trên $B_i$ của thời gian quay lại $r$ của $B_i$ không quá $1$. Vậy có một điểm $x \in B_i$ với $r = r(x) \le 1/\mu(B_i)$. Cả $x$ và $T^r x$ đều thuộc $U_i$, nên $d(T^r x, x) \le \rho_i < \delta$. Theo cách chọn $A'$, điều này loại trừ $r < p$. Vậy $r \ge p$, và
$$ K \le r^{1/\beta} d(T^r x, x) \le \mu(B_i)^{-1/\beta} \rho_i . $$
Do đó $\mu(B_i) \le K^{-\beta} \rho_i^\beta$. Điều này cũng đúng nếu $\mu(B_i) = 0$. Cộng theo $i$, ta được $\mu(A') \le K^{-\beta}(H + 1) < \frac13 \mu(Z)$, một mâu thuẫn. Vậy $\mu(Z) = 0$.
:::

::: solution exr:prc-gallai
*Phần 1.* Ta đi theo chứng minh của @lem:prc-minimal-return, với một nhóm thay cho các lũy thừa của $T$. Cho $G$ là nhóm gồm mọi tích của các lũy thừa của các $T_j$, với số mũ trong $\mathbb{Z}$. Nhóm này đếm được, và các phần tử của nó giao hoán với nhau.

*Một tập cực tiểu cho $G$.* Cho $U_1, U_2, \dots$ là một cơ sở đếm được của các tập mở của $X$, và $Y_0 = X$. Cho $Y_i = Y_{i-1} \setminus \bigcup_{g \in G} gU_i$ nếu tập này khác rỗng, và $Y_i = Y_{i-1}$ nếu không. Các tập $Y_i$ đóng, khác rỗng và giảm dần, và $gY_i = Y_i$ với $g \in G$. Vậy $M = \bigcap_i Y_i$ cũng có các tính chất này. Với $x \in M$ quỹ đạo $Gx$ trù mật trong $M$: giả sử nó không gặp $U_i$. Khi đó $x$ nằm trong $Y_{i-1} \setminus \bigcup_g gU_i$, nên $M \subseteq Y_i$ cũng không gặp $U_i$.

Cho $U \subseteq M$ mở trong $M$ và khác rỗng. Mỗi quỹ đạo gặp $U$, nên các tập $g^{-1}U$ phủ $M$. Theo tính compact có $g_1, \dots, g_q \in G$ với $M = g_1^{-1}U \cup \dots \cup g_q^{-1}U$.

*Khẳng định.* Với $l \ge 0$, với $R_1, \dots, R_l \in G$ và với mỗi tập mở khác rỗng $U \subseteq M$, có một $n \ge 1$ sao cho $U \cap R_1^{-n}U \cap \dots \cap R_l^{-n}U$ khác rỗng.

Ta quy nạp theo $l$, và với $l = 0$ không có gì phải chứng minh. Cho $l \ge 1$, và cho $S_j = R_j R_l^{-1}$ với $1 \le j < l$. Ta dựng các tập mở khác rỗng $V_s$, các số $n_s \ge 1$ và $a_s \in \{ g_1, \dots, g_q \}$ sao cho $V_s \subseteq a_s^{-1}U$ với $s \ge 0$, và $R_j^{n_s}V_s \subseteq V_{s-1}$ với $s \ge 1$ và $1 \le j \le l$. Cho $V_0 = g_1^{-1}U$ và $a_0 = g_1$. Nếu đã có $V_{s-1}$, khẳng định cho $S_1, \dots, S_{l-1}$ cho một $n_s \ge 1$ sao cho
$$ W = V_{s-1} \cap S_1^{-n_s}V_{s-1} \cap \dots \cap S_{l-1}^{-n_s}V_{s-1} $$
khác rỗng. Tập mở $R_l^{-n_s}W$ gặp một $a_s^{-1}U$ nào đó. Cho $V_s$ là giao của chúng. Với $y \in V_s$, điểm $w = R_l^{n_s}y$ thuộc $W \subseteq V_{s-1}$, và $R_j^{n_s}y = S_j^{n_s}w$ thuộc $V_{s-1}$ với $j < l$.

Trong $a_0, \dots, a_q$ có hai phần tử bằng nhau, chẳng hạn $a_s = a_t = a$ với $s < t$. Cho $n = n_{s+1} + \dots + n_t$ và $y \in V_t$. Khi đó $R_j^n y \in V_s \subseteq a^{-1}U$ với $1 \le j \le l$, và $y \in a^{-1}U$. Vậy $z = ay$ thuộc $U$, và $R_j^n z = a R_j^n y$ thuộc $U$ với mọi $j$. Điều này chứng minh khẳng định.

Bây giờ cho $U$ là một hình cầu trong $M$ có bán kính $\frac\varepsilon2$. Khẳng định cho $T_1, \dots, T_l$ cho một $x \in U$ và một $n \ge 1$ sao cho $T_j^n x \in U$ với mọi $j$. Vậy $d(T_j^n x, x) < \varepsilon$.

*Phần 2.* Cho $F = \{ f_1, \dots, f_l \}$. Một cách tô màu là một điểm $c$ của không gian $\Sigma$ gồm mọi hàm từ $\mathbb{Z}^d$ vào một tập gồm $r$ ký hiệu. Với $s \ne s'$ trong $\Sigma$ đặt $d(s, s') = 2^{-m}$, trong đó $m$ là giá trị nhỏ nhất của $\max_i |v_i|$ trên các điểm $v$ có $s(v) \ne s'(v)$. Đây là một mêtric mà trong đó sự hội tụ nghĩa là ký hiệu tại mỗi vị trí không đổi kể từ một lúc nào đó. Bằng một dãy đường chéo ta thấy $\Sigma$ compact. Hơn nữa $d(s, s') < 1$ khi và chỉ khi $s(0) = s'(0)$.

Với $f \in \mathbb{Z}^d$ đặt $(T_f s)(v) = s(v + f)$. Các ánh xạ này là các phép đồng phôi của $\Sigma$ giao hoán với nhau. Cho $X$ là bao đóng của $\{ T_a c : a \in \mathbb{Z}^d \}$. Tập này compact, và mỗi $T_f$ ánh xạ nó lên chính nó. Phần 1 cho $T_{f_1}, \dots, T_{f_l}$ trên $X$ và $\varepsilon = 1$ cho $x \in X$ và $n \ge 1$ với
$$ x(nf_j) = (T_{f_j}^n x)(0) = x(0) , \qquad 1 \le j \le l . $$
Có một $T_a c$ trùng với $x$ tại hữu hạn vị trí $nf_1, \dots, nf_l$. Vậy $c(a + nf_j) = x(nf_j) = x(0)$ với mọi $j$, và $a + nF$ chỉ có một màu.
:::

::: solution exr:prc-vdw-compute
Hàm `Longest` của gói kéo dài một cách tô màu như trong @alg:prc-vdw. Nó chỉ đưa ra một màu mới theo thứ tự $0, 1, 2, \dots$, và nhờ đó loại các cách tô màu chỉ khác nhau ở tên các màu. Phép kiểm tra một màu mới là phần này của chương trình:

```go file=examples/N16/recurrence/recurrence.go region=ends
n := len(c)
for d := 1; (k-1)*d < n; d++ {
    j := 1
    for j < k && c[n-1-j*d] == c[n-1] {
        j++
    }
    if j == k {
        return true
    }
}
return false
```

Các cách tô màu dài nhất có $8$, $26$ và $34$ vị trí, nên $W(2, 3) = 9$, $W(3, 3) = 27$ và $W(2, 4) = 35$. Với $r = 2$ và $k = 3$ chúng là RRBBRRBB, RBRBBRBR và RBBRRBBR, như trong @exr:prc-colorings. Với $r = k = 3$ có $8$ cách, chẳng hạn RRBBRRBGBGGRGRRBRBBGRGGBGB. Với $r = 2$ và $k = 4$ có $14$ cách, chẳng hạn RRBRRRBBBRBRRBRRRBBBRBRRBRRRBBBRBB.

Với các độ dài khác nhau thì tên các màu có ý nghĩa, nên hàm `Mixed` thử cả hai màu cho mỗi số, và kiểm tra R với $3$ và B với $k$. Số $N$ nhỏ nhất là $18$ với $k = 4$, $22$ với $k = 5$ và $32$ với $k = 6$.
:::

::: solution exr:prc-lean
Các hoán vị của một tập hữu hạn tạo thành một nhóm hữu hạn. Vậy $\sigma$ có cấp hữu hạn $n \ge 1$, và $\sigma^n$ là phép đồng nhất. Số $n$ này dùng được cho mọi $x$ cùng một lúc.

```lean
import Mathlib.GroupTheory.OrderOfElement
import Mathlib.Data.Fintype.Perm

theorem exists_return {α : Type*} [Finite α] (σ : Equiv.Perm α) (x : α) :
    ∃ n : ℕ, 1 ≤ n ∧ (σ ^ n) x = x :=
  ⟨orderOf σ, orderOf_pos σ, by rw [pow_orderOf_eq_one, Equiv.Perm.one_apply]⟩
```

Đoạn mã đã được kiểm tra bằng Lean 4.36.0 và Mathlib.
:::
