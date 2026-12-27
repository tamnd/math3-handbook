---
title: "Trị riêng so với giá trị kỳ dị"
source: content/N24-integral-equations/03-hilbert-schmidt-kernels/06-hske-weyl.md
source_hash: "0639c2f1"
translator: agent
reviewed_by: ""
---

Hai mục vừa rồi chặn các giá trị kỳ dị. Với một phương trình tích phân $u - \lambda K u = g$, ta muốn biết các trị riêng. Nếu $K$ tự liên hợp, hoặc chỉ là chuẩn tắc, thì $s_n = |\mu_n|$, và hai danh sách trùng nhau. Với một nhân tổng quát, chúng khác nhau. Toán tử lấy tích phân $V$ có các giá trị kỳ dị $\frac{1}{(n - \frac12) \pi}$ và không có trị riêng nào. Vậy các giá trị kỳ dị không cho cận dưới nào của các trị riêng. Nhưng chúng cho một cận trên, theo nghĩa sau đây.

Cho $H \ne \{0\}$ là một không gian Hilbert phức và $T$ là một toán tử compact trên $H$. Với mỗi trị riêng $\mu \ne 0$, các không gian $\ker (\mu - T)^m$, $m = 1, 2, \dots$, có số chiều hữu hạn và đến một lúc thì không tăng nữa (@thm:fred-riesz, @prop:fred-chains). Số chiều của hợp $E(\mu)$ của chúng là [[algebraic-multiplicity|bội đại số]] của $\mu$. Ta viết các trị riêng khác 0 của $T$ thành một danh sách $\mu_1, \mu_2, \dots$ với $|\mu_1| \ge |\mu_2| \ge \cdots$, trong đó mỗi trị riêng được lặp lại theo bội đại số của nó. Danh sách này có thể rỗng, hữu hạn hoặc vô hạn, và $\mu_n \to 0$ nếu nó vô hạn (@thm:fred-spectrum).

::: theorem thm:hske-weyl (Bất đẳng thức Weyl giữa trị riêng và giá trị kỳ dị) {lean="none: thư viện chỉ có giá trị kỳ dị trong số chiều hữu hạn, và không có bất đẳng thức nào của Weyl"}
Cho $T$ là một toán tử compact trên một không gian Hilbert phức, với các trị riêng $\mu_1, \mu_2, \dots$ như trên và các giá trị kỳ dị $s_1 \ge s_2 \ge \cdots$. Với mỗi $n$ không lớn hơn số trị riêng trong danh sách, $T$ có ít nhất $n$ giá trị kỳ dị, và
$$ |\mu_1 \mu_2 \cdots \mu_n| \le s_1 s_2 \cdots s_n . $$ {#eq:hske-weyl}
:::

::: proof
Ý tưởng: ta thu hẹp $T$ lên một không gian con bất biến có số chiều $n$, trên đó định thức của $T$ là $\mu_1 \cdots \mu_n$. Môđun của một định thức là tích của các giá trị kỳ dị, và phép thu hẹp không làm cho các giá trị kỳ dị lớn hơn.

*Bước 1: không gian con.* Thứ tự của các trị riêng có cùng môđun không ảnh hưởng đến @eq:hske-weyl. Vậy ta có thể giả sử rằng các trị riêng bằng nhau đứng cạnh nhau. Gọi $\nu_1, \dots, \nu_q$ là các số khác nhau trong $\mu_1, \dots, \mu_n$. Danh sách dùng hết mọi $E(\nu_i)$ với $i < q$, còn trong $E(\nu_q)$ ta chỉ dùng một số chiều $m \le \dim E(\nu_q)$. Không gian $E(\nu_q)$ bất biến dưới $T$. Theo @thm:spec-schur, nó có một cơ sở trực chuẩn mà trong đó $T$ có dạng tam giác trên. Bao tuyến tính $E'$ của $m$ vectơ đầu của cơ sở này là bất biến, và $T|_{E'}$ có dạng tam giác với $\nu_q$ trên đường chéo. Các vectơ riêng suy rộng ứng với các trị riêng khác nhau thì độc lập tuyến tính (@thm:jor-decomposition), nên tổng
$$ M = E(\nu_1) \oplus \dots \oplus E(\nu_{q-1}) \oplus E' $$
là tổng trực tiếp. Tổng này có số chiều $n$ và bất biến dưới $T$. Đặt $S = T|_M \colon M \to M$. Trên $E(\nu_i)$, toán tử $T - \nu_i$ là lũy linh, nên $S$ có đa thức đặc trưng $\prod_{j \le n} (z - \mu_j)$, và $\det S = \mu_1 \cdots \mu_n$.

*Bước 2: định thức.* Không gian $M$ có tích trong của $H$. Trong một cơ sở trực chuẩn của $M$, ma trận của $S^*$ là chuyển vị liên hợp của ma trận của $S$. Vậy
$$ |\det S|^2 = \det (S^* S) = \prod_{j \le n} s_j(S)^2 , $$
vì các số $s_j(S)^2$ là các trị riêng của $S^* S$. Không có $s_j(S)$ nào bằng 0, vì $\det S \ne 0$.

*Bước 3: phép thu hẹp.* Cho $B \colon M \to H$ là phép nhúng, $B x = x$. Với $x \in M$, ta có $\lVert T B x \rVert = \lVert S x \rVert$, nên $(TB)^* (TB) = S^* S$ và $s_j(S) = s_j(TB)$. Theo phần 4 của @lem:hske-approximation-numbers, $s_j(TB) \le s_j(T) \lVert B \rVert = s_j(T)$. Vậy mọi $s_j(T)$ với $j \le n$ đều dương, và $|\mu_1 \cdots \mu_n| = \prod_{j \le n} s_j(S) \le \prod_{j \le n} s_j(T)$.
:::

Đây là **bất đẳng thức Weyl giữa trị riêng và giá trị kỳ dị**. Nó so sánh các tích chứ không so sánh từng số: ta có $|\mu_1| \le s_1$, nhưng $|\mu_2|$ có thể lớn hơn $s_2$. Từ các tích, ta chuyển sang tổng các lũy thừa.

::: corollary cor:hske-weyl-sums (Tổng các lũy thừa) {lean="none: thư viện chỉ có giá trị kỳ dị trong số chiều hữu hạn, và không có bất đẳng thức nào của Weyl"}
Với $T$, $\mu_j$ và $s_j$ như trong @thm:hske-weyl, cho $p > 0$. Khi đó, với mỗi $n$ không lớn hơn số trị riêng trong danh sách,
$$ \sum_{j \le n} |\mu_j|^p \le \sum_{j \le n} s_j^p , \qquad \text{và do đó} \qquad \sum_j |\mu_j|^p \le \sum_j s_j^p . $$ {#eq:hske-weyl-sums}
Cho $C, c > 0$ và $\rho > 1$. Nếu $s_n \le C n^{-c}$ với mọi $n$, thì $|\mu_n| \le C e^c n^{-c}$ với mọi $n$ trong danh sách. Nếu $s_n \le C \rho^{-n}$ với mọi $n$, thì $|\mu_n| \le C \rho^{-(n+1)/2}$ với mọi $n$ trong danh sách.
:::

::: proof
Đặt $a_j = \ln |\mu_j|$ và $b_j = \ln s_j$ với $j \le n$. Định lý nói rằng $B_j = \sum_{i \le j} (b_i - a_i) \ge 0$ với mỗi $j \le n$. Đồ thị của $t \mapsto e^{pt}$ nằm phía trên các tiếp tuyến của nó, nên $e^{p b_j} - e^{p a_j} \ge c_j (b_j - a_j)$ với $c_j = p e^{p a_j} = p |\mu_j|^p$. Các số $c_j$ dương và giảm dần. Với $B_0 = 0$ và $b_j - a_j = B_j - B_{j-1}$,
$$ \sum_{j \le n} (s_j^p - |\mu_j|^p) \ge \sum_{j \le n} c_j (B_j - B_{j-1}) = c_n B_n + \sum_{j < n} (c_j - c_{j+1}) B_j \ge 0 . $$
Nếu danh sách các trị riêng hữu hạn, lấy $n$ là độ dài của nó. Nếu danh sách vô hạn, cho $n \to \infty$. Từ đó ta được bất đẳng thức thứ hai trong @eq:hske-weyl-sums, trong đó vế phải có thể là $\infty$.

Với phần cuối, ta dùng $|\mu_n|^n \le |\mu_1 \cdots \mu_n| \le s_1 \cdots s_n$. Trong trường hợp thứ nhất, vế phải không vượt quá $C^n (n!)^{-c}$, và $n! \ge (n/e)^n$, vì $e^n \ge \frac{n^n}{n!}$. Vậy $|\mu_n| \le C (e/n)^c$. Trong trường hợp thứ hai, vế phải không vượt quá $C^n \rho^{-n(n+1)/2}$.
:::

Với $p = 2$, đây là bất đẳng thức Schur năm 1909. Bất đẳng thức này chặn các trị riêng thông qua nhân:
$$ \sum_j |\mu_j|^2 \le \sum_j s_j^2 = \int_I \int_I |k(x, y)|^2 \, dx \, dy . $$ {#eq:hske-schur}
Chứng minh của @thm:fdet-regularized có bất đẳng thức này cho các toán tử hạng hữu hạn, nhờ dạng tam giác, và @exr:hske-schur làm theo cùng cách ấy cho mọi toán tử Hilbert-Schmidt. Với $p = 1$, ta biết được khi nào tổng các trị riêng hội tụ tuyệt đối. Theo @thm:hske-smooth với $r = 1$, ta có $s_n \le C n^{-3/2}$ nếu một đạo hàm của nhân theo $x$ thuộc $L^2$. Khi đó $\sum |\mu_j| \le \sum s_j < \infty$. Một nhân chỉ liên tục thì không nhất thiết có tính chất này. @exr:fdet-circle-kernel xây dựng một nhân như vậy với $\sum |\mu_j| = \infty$.

::: example ex:hske-weyl-matrix (Một ma trận)
Cho $A$ là ma trận với 8 hàng và 8 cột, có các phần tử $a_{ij} = \frac1j$ với $i \le j$ và $a_{ij} = 0$ với $i > j$. Các trị riêng của nó nằm trên đường chéo, $\mu_j = \frac1j$. Chương trình tìm các giá trị kỳ dị.

| $j$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\mu_j$ | 1 | 0.5000 | 0.3333 | 0.2500 | 0.2000 | 0.1667 | 0.1429 | 0.1250 |
| $s_j$ | 1.3798 | 0.7058 | 0.4110 | 0.2701 | 0.1909 | 0.1409 | 0.1064 | 0.0801 |
| $\mu_1 \cdots \mu_j$ | 1 | 0.5 | 0.167 | 0.0417 | 0.00833 | 0.00139 | 0.000198 | 0.0000248 |
| $s_1 \cdots s_j$ | 1.380 | 0.974 | 0.400 | 0.108 | 0.0206 | 0.00291 | 0.000310 | 0.0000248 |

Từ $j = 5$ trở đi, $\mu_j$ lớn hơn $s_j$. Nhưng các tích vẫn đúng thứ tự, và hai tích cuối cùng bằng nhau, vì cả hai đều là $|\det A|$. Các tổng là $2.718 \le 3.285$, và tổng của các bình phương là $1.527 \le 2.718$. @fig:hske-weyl vẽ các tích này.
:::

::: figure fig:hske-weyl {fig=n24-hske-weyl width=0.72}
Các tích $\mu_1 \cdots \mu_j$ của các trị riêng và $s_1 \cdots s_j$ của các giá trị kỳ dị của ma trận trong @ex:hske-weyl-matrix, trên thang lôgarit. Hai tích bằng nhau khi $j = 8$.
:::

::: check chk:hske-weyl
1. Vì sao @thm:hske-weyl với $n = 1$ không nói gì hơn $r(T) \le \lVert T \rVert$?
2. Một nhân liên tục trên $[0, 1]^2$ có hai đạo hàm liên tục theo $x$. Bạn biết gì về độ lớn của $\mu_n$?
3. Hãy cho một ví dụ về ma trận với 2 hàng và 2 cột có $|\mu_2| > s_2$.
:::
