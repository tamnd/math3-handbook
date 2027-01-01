---
title: "Mã của một mặt phẳng"
source: content/G25-incidence-geometry-and-buildings/05-finite-planes/07-fnpl-code.md
source_hash: "a910625f"
translator: agent
reviewed_by: ""
---

Định lý của Bruck và Ryser dùng ma trận $A$ trên các số hữu tỉ. Trên một trường hữu hạn, cùng ma trận đó mang nhiều thông tin hơn. Các hàng của ma trận sinh ra một không gian vectơ gồm các từ. Các từ có trọng số nhỏ nhất là các đường thẳng và các bội của chúng, và với $p = 2$, mỗi siêu oval trực giao với mọi từ của không gian. Đây là công cụ mà cuộc tìm kiếm bằng máy tính cho mặt phẳng cấp $10$ đã dùng. Trong mục này, $\Pi$ là một mặt phẳng xạ ảnh cấp $n$ với các điểm $P_1, \dots, P_v$, $v = n^2 + n + 1$, và $p$ là một số nguyên tố.

## Từ, trọng số và mã

Ta làm việc trong không gian vectơ $\mathbb{F}_p^v$. Các phần tử của không gian này là các *từ*, và các tọa độ được đánh chỉ số bởi các điểm của $\Pi$. Một *mã tuyến tính* là một không gian con của $\mathbb{F}_p^v$. *Trọng số* $\mathrm{wt}(c)$ của một từ $c$ là số tọa độ khác $0$ của $c$, và *giá* của $c$ là tập các điểm tại đó $c$ khác $0$. Tích vô hướng là $c \cdot c' = \sum_i c_i c'_i$, và *mã đối ngẫu* của một mã $C$ là $C^\perp = \{c' : c \cdot c' = 0 \text{ với mọi } c \in C\}$. Vì tích vô hướng không suy biến, $\dim C + \dim C^\perp = v$.

Với một tập $S$ gồm các điểm, cho $\chi_S$ là từ có phần tử $1$ tại các điểm của $S$ và $0$ tại các điểm khác. Vậy từ $\chi_L$ của một đường thẳng $L$ là hàng của $L$ trong ma trận liên thuộc $A$, đọc modulo $p$.

::: definition def:fnpl-code (Mã của một mặt phẳng) {lean="none: this library has not stated it yet"}
**Mã của mặt phẳng xạ ảnh** $\Pi$ trên $\mathbb{F}_p$ là không gian con $C_p(\Pi) \subseteq \mathbb{F}_p^v$ sinh bởi các từ $\chi_L$ của các đường thẳng $L$. Số chiều của mã này là hạng của $A$ trên $\mathbb{F}_p$, gọi là *$p$-hạng* của $\Pi$.
:::

Với $c = \sum_L a_L \chi_L$ và một đường thẳng $M$, ta có
$$ c \cdot \chi_M = \sum_L a_L |L \cap M| = \sum_{L \ne M} a_L + (n + 1) a_M = \sigma + n a_M , \qquad \sigma = \sum_L a_L . $$ {#eq:fnpl-code-dot}
Nếu $p$ chia hết $n$, thì $c \cdot \chi_M = \sigma$ với mọi đường thẳng $M$. Khi đó $\sigma$ chỉ phụ thuộc vào $c$, và không phụ thuộc vào cách chọn các $a_L$. Ta viết $\sigma(c)$. Ánh xạ $c \mapsto \sigma(c)$ là tuyến tính, và $\sigma(\chi_L) = 1$.

Chỉ các số nguyên tố chia hết $n$ mới cho các mã đáng quan tâm. Nếu $p$ không chia hết $n (n + 1)$, thì theo @prop:fnpl-matrix, $\det A = \pm (n + 1) n^{n(n + 1)/2}$ không chia hết cho $p$, nên $A$ khả nghịch trên $\mathbb{F}_p$ và $C_p(\Pi) = \mathbb{F}_p^v$. @exr:fnpl-rank-coprime xét cả các số nguyên tố chia hết $n + 1$.

::: example ex:fnpl-code-two (Mã nhị phân của mặt phẳng Fano)
Cho $\Pi$ là mặt phẳng cấp $2$ và $p = 2$. Chương trình tìm được rằng $C_2(\Pi)$ có số chiều $4$, nên mã này có $16$ từ. Các trọng số của chúng là: $0$ một lần, $3$ bảy lần (các đường thẳng), $4$ bảy lần (các phần bù của các đường thẳng) và $7$ một lần (từ có mọi phần tử bằng $1$). Thật vậy, cho $L$, $M$ và $N$ là ba đường thẳng đi qua một điểm $X$. Mỗi điểm khác $X$ nằm trên đúng một trong ba đường thẳng đó, và $X$ nằm trên cả ba. Vậy $\chi_L + \chi_M + \chi_N = \mathbf{1}$, từ có mọi phần tử bằng $1$, và $\chi_L + \chi_M = \mathbf{1} + \chi_N$ là từ của phần bù của $N$. Ở đây $n = 2$, và $\sigma(c) = c \cdot \chi_M$ bằng $1$ với các từ có trọng số $3$ và $7$, và bằng $0$ với các từ có trọng số $0$ và $4$.
:::

## Số chiều

Để phát biểu định lý chính, ta thêm một tọa độ. Cho $\infty$ là một chỉ số mới, và trang bị cho $\mathbb{F}_p^{v + 1}$ dạng song tuyến tính đối xứng
$$ \langle (x, x_\infty), (y, y_\infty) \rangle = x \cdot y - x_\infty y_\infty . $$ {#eq:fnpl-form}
Ma trận của dạng này là ma trận đường chéo với các phần tử $\pm 1$, nên dạng này không suy biến, và $\dim U + \dim U^\perp = v + 1$ với mỗi không gian con $U$. Với một đường thẳng $L$, đặt $\hat\chi_L = (\chi_L, 1)$. *Mã mở rộng* $\hat C_p(\Pi)$ là không gian sinh bởi các từ $\hat\chi_L$.

Đây là kế hoạch của chứng minh.

1. Hai từ mở rộng của đường thẳng trực giao với nhau đối với @eq:fnpl-form, và mỗi từ cũng trực giao với chính nó. Vậy $\hat C \subseteq \hat C^\perp$, và $\dim \hat C \le (v + 1)/2$.
2. Bỏ tọa độ $\infty$ không làm giảm số chiều, nên $\dim C = \dim \hat C$.
3. Trên các số nguyên, $A$ có một dạng chuẩn Smith, và $p$-hạng là số phần tử trên đường chéo của dạng đó mà $p$ không chia hết.
4. Lũy thừa của $p$ trong $\det A$ là $p^{n(n + 1)/2}$. Vậy nhiều nhất $n(n + 1)/2$ phần tử trên đường chéo chia hết cho $p$, và $\dim C \ge v - n(n + 1)/2 = (v + 1)/2$.

::: theorem thm:fnpl-code ($p$-hạng khi $p$ chia hết $n$ đúng một lần) {lean="none: Mathlib has no codes of planes; the tie waits for Math3/G25/Ch05FinitePlanes.lean"}
Cho $\Pi$ là một mặt phẳng xạ ảnh cấp $n$, và cho $p$ là một số nguyên tố với $p \mid n$ và $p^2 \nmid n$. Đặt $C = C_p(\Pi)$ và $\hat C = \hat C_p(\Pi)$.

1. Khi đó $\dim C = (n^2 + n + 2)/2$.
2. Mã mở rộng là tự đối ngẫu đối với @eq:fnpl-form: $\hat C^\perp = \hat C$.
3. Mã đối ngẫu là $C^\perp = \{c \in C : \sigma(c) = 0\}$. Nói riêng, $C^\perp \subseteq C$.
:::

::: proof
*Bước 1.* Với các đường thẳng $L \ne M$, ta có $\langle \hat\chi_L, \hat\chi_M \rangle = |L \cap M| - 1 = 0$. Ngoài ra $\langle \hat\chi_L, \hat\chi_L \rangle = (n + 1) - 1 = n = 0$ trong $\mathbb{F}_p$. Dạng này là song tuyến tính, nên $\hat C \subseteq \hat C^\perp$. Khi đó $2 \dim \hat C \le \dim \hat C + \dim \hat C^\perp = v + 1$.

*Bước 2.* Ánh xạ $(x, x_\infty) \mapsto x$ biến $\hat C$ lên $C$. Giả sử $\sum_L a_L \hat\chi_L$ thuộc hạt nhân của ánh xạ này, nên $\sum_L a_L \chi_L = 0$. Khi đó @eq:fnpl-code-dot cho $0 = \sigma + n a_M = \sigma$. Tọa độ $\infty$ của $\sum_L a_L \hat\chi_L$ là $\sigma = 0$. Vậy hạt nhân là $0$, và $\dim \hat C = \dim C$. Cùng với Bước 1, $\dim C \le (v + 1)/2 = (n^2 + n + 2)/2$.

*Bước 3.* Theo @thm:snf-smith, có các ma trận nguyên $U, W$ có định thức $\pm 1$ sao cho $U A W = \Delta$ là ma trận đường chéo, $\Delta = \mathrm{diag}(d_1, \dots, d_v)$. Vậy $U$ và $W$ khả nghịch modulo $p$, và $A$ và $\Delta$ có cùng hạng trên $\mathbb{F}_p$. Hạng của $\Delta$ trên $\mathbb{F}_p$ là số các $d_i$ mà $p$ không chia hết.

*Bước 4.* Theo @prop:fnpl-matrix, ta có $d_1 \cdots d_v = \pm \det A = \pm (n + 1) n^{n(n + 1)/2}$, và số này khác $0$. Số nguyên tố $p$ không chia hết $n + 1$, và $p$ chia hết $n$ đúng một lần. Vậy lũy thừa của $p$ trong $d_1 \cdots d_v$ đúng bằng $p^{n(n + 1)/2}$. Mỗi $d_i$ chia hết cho $p$ đóng góp ít nhất một thừa số $p$. Vậy nhiều nhất $n(n + 1)/2$ số $d_i$ chia hết cho $p$, và
$$ \dim C \ge v - \frac{n (n + 1)}{2} = \frac{n^2 + n + 2}{2} . $$
Cùng với Bước 2, điều này chứng minh phần 1.

*Phần 2.* Theo phần 1 và Bước 2, $\dim \hat C = (v + 1)/2$, và $\dim \hat C^\perp = v + 1 - (v + 1)/2 = (v + 1)/2$. Cùng với $\hat C \subseteq \hat C^\perp$ từ Bước 1, hai không gian này bằng nhau.

*Phần 3.* Đặt $C_\sigma = \{c \in C : \sigma(c) = 0\}$. Vì $\sigma$ tuyến tính và $\sigma(\chi_L) = 1$, $C_\sigma$ có số chiều $\dim C - 1 = (v - 1)/2$. Theo @eq:fnpl-code-dot, mỗi $c \in C_\sigma$ có $c \cdot \chi_M = 0$ với mọi đường thẳng $M$, nên $C_\sigma \subseteq C^\perp$. Ngoài ra $\dim C^\perp = v - (v + 1)/2 = (v - 1)/2$. Vậy $C_\sigma = C^\perp$.
:::

Đây là Định lý 13.3 trong các bài giảng của Moorhouse, và chứng minh đi theo chứng minh ở đó [@moorhouse2007]. Với $\mathbf{P}^2(\mathbb{F}_p)$, định lý cho $p$-hạng $(p^2 + p + 2)/2$. Khi $p^2$ chia hết $n$, định lý không nói gì, và hạng có thể nhỏ hơn. Với các mặt phẳng $\mathbf{P}^2(\mathbb{F}_q)$ với $q = p^e$, $p$-hạng là $\binom{p + 1}{2}^e + 1$. Điều này chỉ được phát biểu ở đây, không chứng minh, và đó là Định lý 21.1 trong cùng các bài giảng đó cho trường hợp các mặt phẳng [@moorhouse2007]. @fig:fnpl-code so sánh hai số này với $q \le 9$.

::: figure fig:fnpl-code {fig=g25-fnpl-code width=0.8}
$p$-hạng của $\mathbf{P}^2(\mathbb{F}_q)$ với $q = p^e \le 9$, do chương trình tính, được vẽ bằng các chấm, và số $(q^2 + q + 2)/2$ được vẽ bằng các vòng tròn. Độ cao là giá trị. Với $q = 2, 3, 5, 7$, số nguyên tố $p = q$ chia hết $q$ đúng một lần, và hai số bằng nhau, như @thm:fnpl-code nói. Với $q = 4, 8, 9$, hạng là $10$, $28$ và $37$, nhỏ hơn $11$, $37$ và $46$.
:::

::: example ex:fnpl-code-three (Mã tam phân của mặt phẳng cấp 3)
Với $n = 3$ và $p = 3$, định lý cho $\dim C = (9 + 3 + 2)/2 = 7$, và chương trình tìm được $3$-hạng $7$. Mã mở rộng có độ dài $14$ và số chiều $7$, và mã này tự đối ngẫu đối với $x \cdot y - x_\infty y_\infty$. Trên $\mathbb{F}_3$, ta có $-1 = 2$, nên dạng này là $x \cdot y + 2 x_\infty y_\infty$. Với $n = 2$ và $p = 2$, định lý cho $\dim C = 4$, như trong @ex:fnpl-code-two. Ở đó $-1 = 1$, dạng này là tích vô hướng thông thường của $\mathbb{F}_2^8$, và các từ mở rộng có các trọng số $0$, $4$ và $8$. Lý thuyết mã gọi mã này là mã Hamming mở rộng độ dài $8$.
:::

## Các từ nhỏ

Bổ đề sau nói về các tập cắt mọi đường thẳng. Các tập loại này xuất hiện lại trong @exr:fnpl-blocking.

::: lemma lem:fnpl-blocking (Các tập cắt mọi đường thẳng) {lean="none: this library has not stated it yet"}
Cho $B$ là một tập điểm của một mặt phẳng xạ ảnh cấp $n$ sao cho $B$ cắt mọi đường thẳng. Khi đó $|B| \ge n + 1$, và $|B| = n + 1$ khi và chỉ khi $B$ là một đường thẳng.
:::

::: proof
Nếu $B$ chứa mọi điểm, thì $|B| = v > n + 1$. Nếu không, cho $P \notin B$. Mỗi đường thẳng trong $n + 1$ đường thẳng đi qua $P$ chứa một điểm của $B$, và hai đường thẳng trong số đó chỉ có chung điểm $P$. Vậy $|B| \ge n + 1$. Một đường thẳng cắt mọi đường thẳng, nên một đường thẳng là một tập như vậy có $n + 1$ điểm.

Giả sử $|B| = n + 1$. Khi đó mỗi đường thẳng đi qua một điểm $P \notin B$ chứa đúng một điểm của $B$. Giả sử $B$ không phải là một đường thẳng. Lấy hai điểm $X \ne Y$ trong $B$. Đường thẳng $XY$ không nằm trong $B$, vì nếu ngược lại thì $B$ chứa một đường thẳng có $n + 1$ điểm và bằng đường thẳng đó. Vậy có một điểm $P \in XY$ với $P \notin B$. Đường thẳng $XY$ đi qua $P$ chứa hai điểm $X$ và $Y$ của $B$. Đây là một mâu thuẫn, nên $B$ là một đường thẳng.
:::

::: theorem thm:fnpl-weight (Các từ nhỏ nhất) {lean="none: this library has not stated it yet"}
Cho $\Pi$ là một mặt phẳng xạ ảnh cấp $n$, cho $p$ là một số nguyên tố chia hết $n$, và cho $c \ne 0$ là một từ của $C_p(\Pi)$.

1. Nếu $\sigma(c) = 0$, thì $\mathrm{wt}(c) \ge n + 2$.
2. Trong mọi trường hợp, $\mathrm{wt}(c) \ge n + 1$, và $\mathrm{wt}(c) = n + 1$ khi và chỉ khi $c$ là một bội khác $0$ của từ $\chi_L$ của một đường thẳng $L$.
3. Cho $p = 2$. Nếu $\sigma(c) = 0$ và $\mathrm{wt}(c) = n + 2$, thì giá của $c$ là một siêu oval.
:::

::: proof
Cho $S$ là giá của $c$. Theo @eq:fnpl-code-dot, $c \cdot \chi_M = \sigma(c)$ với mọi đường thẳng $M$.

*Phần 1.* Giả sử $\sigma(c) = 0$ và $x \in S$. Với mỗi đường thẳng $M$ trong $n + 1$ đường thẳng đi qua $x$, ta có $0 = c \cdot \chi_M = c_x + \sum_{y \in M, y \ne x} c_y$ với $c_x \ne 0$. Vậy $M$ chứa một điểm của $S$ khác $x$. Các đường thẳng này chỉ có chung điểm $x$, nên $|S| \ge 1 + (n + 1) = n + 2$.

*Phần 2.* Nếu $\sigma(c) = 0$, phần 1 cho $\mathrm{wt}(c) \ge n + 2$. Giả sử $\sigma(c) \ne 0$. Khi đó $c \cdot \chi_M \ne 0$ với mọi đường thẳng $M$, nên mọi đường thẳng cắt $S$. Theo @lem:fnpl-blocking, $|S| \ge n + 1$, và dấu bằng chỉ xảy ra nếu $S$ là một đường thẳng $L$. Trong trường hợp đó, cho $x \in L$ và cho $M \ne L$ là một đường thẳng đi qua $x$. Khi đó $M \cap S = \{x\}$, nên $c_x = c \cdot \chi_M = \sigma(c)$. Vậy $c = \sigma(c) \chi_L$. Ngược lại, một bội khác $0$ của $\chi_L$ có trọng số $n + 1$.

*Phần 3.* Giả sử $p = 2$, $\sigma(c) = 0$ và $|S| = n + 2$. Cho $x \in S$. Theo chứng minh của phần 1, mỗi đường thẳng trong $n + 1$ đường thẳng đi qua $x$ chứa một điểm khác của $S$. Chỉ có $n + 1$ điểm khác, nên mỗi đường thẳng đi qua $x$ chứa đúng một điểm trong số đó. Vậy không đường thẳng nào chứa ba điểm của $S$, và $S$ là một cung có $n + 2$ điểm, tức là một siêu oval.
:::

Với $p = 2$, điều kiện $\sigma(c) = 0$ là điều kiện $c$ có trọng số chẵn. Thật vậy, từ $\mathbf{1}$ có mọi phần tử bằng $1$ thỏa $\chi_L \cdot \mathbf{1} = n + 1 = 1$ trong $\mathbb{F}_2$, nên $c \cdot \mathbf{1} = \sigma(c)$, và $c \cdot \mathbf{1}$ là trọng số của $c$ modulo $2$.

::: example ex:fnpl-code-four (Mã nhị phân của mặt phẳng cấp 4)
Với $\mathbf{P}^2(\mathbb{F}_4)$ và $p = 2$, số nguyên tố này chia hết $n = 4$ hai lần, và @thm:fnpl-code không áp dụng được. Chương trình tìm được $\dim C = 10$, nên $C$ có $1024$ từ, với các trọng số
$$ 0^{1}, \ 5^{21}, \ 8^{210}, \ 9^{280}, \ 12^{280}, \ 13^{210}, \ 16^{21}, \ 21^{1} , $$
trong đó $w^{m}$ nghĩa là $m$ từ có trọng số $w$. $21$ từ có trọng số $5$ là các đường thẳng, như @thm:fnpl-weight nói. Không có từ nào có trọng số $6$. Vậy $168$ siêu oval của @ex:fnpl-conic-four không phải là các từ của $C$. Một siêu oval cắt mỗi đường thẳng tại $0$ hoặc $2$ điểm, nên từ của siêu oval thuộc $C^\perp$, và ở đây $C^\perp$ có số chiều $21 - 10 = 11$. Chương trình tìm được đúng $168$ từ có trọng số $6$ trong $C^\perp$, nên các từ đó là các siêu oval.
:::

::: check chk:fnpl-code
1. $\dim C_5(\mathbf{P}^2(\mathbb{F}_5))$ bằng bao nhiêu, và độ dài của mã mở rộng bằng bao nhiêu?
2. Cho $p \mid n$, và cho $c = \chi_L - \chi_M$ với hai đường thẳng $L \ne M$. $\sigma(c)$ và $\mathrm{wt}(c)$ bằng bao nhiêu? Kết quả này có phù hợp với @thm:fnpl-weight không?
3. Trong mã nhị phân của một mặt phẳng cấp $n \equiv 2 \pmod 4$, tại sao mỗi từ $\chi_L$ có trọng số lẻ?
:::
