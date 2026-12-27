---
title: "Vết"
source: content/N12-spectral-theory/11-trace-ideals-weyl-law/03-trid-trace.md
source_hash: "a4e4591f"
translator: agent
reviewed_by: ""
---

N7 định nghĩa vết của một toán tử lớp vết dương là tổng các trị riêng của nó. Với mọi $A \in \mathcal{S}_1$, vết là một tổng các phần tử trên đường chéo.

::: proposition prop:trid-trace (Vết)
Cho $A \in \mathcal{S}_1$ và cho $(u_k)$ là một cơ sở trực chuẩn của $\mathcal{H}$. Khi đó $\sum_k \langle u_k, A u_k \rangle$ hội tụ tuyệt đối, và giá trị $\operatorname{tr} A$ của nó không phụ thuộc vào cơ sở. Vết là tuyến tính, $|\operatorname{tr} A| \le \lVert A \rVert_{\mathcal{S}_1}$, và $\operatorname{tr}(AB) = \operatorname{tr}(BA)$ với mọi $B$ bị chặn.
:::

::: proof
Cho $Ax = \sum_n s_n \langle a_n, x \rangle b_n$ với $\sum_n s_n < \infty$ và $\lVert a_n \rVert, \lVert b_n \rVert \le 1$. Khi đó $\sum_k \sum_n s_n |\langle a_n, u_k \rangle| \, |\langle u_k, b_n \rangle| \le \sum_n s_n < \infty$ theo bất đẳng thức Cauchy-Schwarz đối với $k$ và đẳng thức Parseval (@thm:hilb-parseval). Vậy có thể lấy tổng kép theo thứ tự nào cũng được, và
$$ \sum_k \langle u_k, A u_k \rangle = \sum_n s_n \sum_k \langle a_n, u_k \rangle \langle u_k, b_n \rangle = \sum_n s_n \langle a_n, b_n \rangle , $$ {#eq:trid-trace-pairs}
không phụ thuộc vào $(u_k)$. Khai triển Schmidt $Ax = \sum_n s_n \langle e_n, x \rangle \tilde e_n$ có dạng này, nên $|\operatorname{tr} A| \le \sum_n s_n$. Tính tuyến tính là hiển nhiên. Ngoài ra $BAx = \sum_n s_n \langle e_n, x \rangle B \tilde e_n$ và $ABx = \sum_n s_n \langle B^* e_n, x \rangle \tilde e_n$. Sau khi chia cho $\lVert B \rVert$, cả hai có dạng ở trên, và @eq:trid-trace-pairs cho $\sum_n s_n \langle e_n, B \tilde e_n \rangle$ với cả hai vết.
:::

Với $A$ dương, khi dùng một cơ sở gồm các vectơ riêng, ta được vết của N7, và với $T \in \mathcal{S}_2$, $\operatorname{tr} T^* T = \sum_k \lVert T u_k \rVert^2 = \lVert T \rVert_{\mathcal{S}_2}^2$.

::: proposition prop:trid-trace-holder (Bất đẳng thức Hölder cho vết)
Cho $1 < p < \infty$ và $\frac1p + \frac1q = 1$. Nếu $A \in \mathcal{S}_p$ và $B \in \mathcal{S}_q$ thì $|\operatorname{tr}(AB)| \le \lVert A \rVert_{\mathcal{S}_p} \lVert B \rVert_{\mathcal{S}_q}$. Điều này cũng đúng với $A \in \mathcal{S}_1$ và $B$ bị chặn, với $\lVert B \rVert$ thay cho $\lVert B \rVert_{\mathcal{S}_q}$.
:::

Mệnh đề này suy ra từ @thm:trid-holder với $r = 1$, @thm:trid-ideal và $|\operatorname{tr}(AB)| \le \lVert AB \rVert_{\mathcal{S}_1}$. @exr:trid-trace-holder tránh dùng bất đẳng thức Horn.

::: theorem thm:trid-duality (Tính đối ngẫu)
Với $B$, đặt $\ell_B(A) = \operatorname{tr}(AB)$.

1. Cho $1 < p < \infty$ và $\frac1p + \frac1q = 1$. Khi đó $B \mapsto \ell_B$ là một đẳng cấu đẳng cự từ $\mathcal{S}_q$ lên đối ngẫu của $\mathcal{S}_p$.
2. Ánh xạ $B \mapsto \ell_B$ là một đẳng cấu đẳng cự từ $B(\mathcal{H})$ lên đối ngẫu của $\mathcal{S}_1$.
3. Ánh xạ $B \mapsto \ell_B$ là một đẳng cấu đẳng cự từ $\mathcal{S}_1$ lên đối ngẫu của $\mathcal{S}_\infty$.
:::

::: proof
Với $x, y \in \mathcal{H}$, đặt $\theta_{x, y} z = \langle x, z \rangle y$, toán tử hạng một có giá trị kỳ dị $\lVert x \rVert \lVert y \rVert$. Khi đó $\operatorname{tr}(\theta_{x, y} B) = \langle x, B y \rangle$ theo @eq:trid-trace-pairs. Viết $X$ cho $\mathcal{S}_p$, $\mathcal{S}_1$ hoặc $\mathcal{S}_\infty$, và $Y$ cho $\mathcal{S}_q$, $B(\mathcal{H})$ hoặc $\mathcal{S}_1$.

*Bước 1, $\lVert \ell_B \rVert \le \lVert B \rVert_Y$.* Trong các phần 1 và 2, đây là @prop:trid-trace-holder. Trong phần 3, $|\operatorname{tr}(AB)| = |\operatorname{tr}(BA)| \le \lVert B \rVert_{\mathcal{S}_1} \lVert A \rVert$ theo cùng mệnh đề ấy.

*Bước 2, mọi phiếm hàm là một $\ell_B$ nào đó.* Cho $\ell \in X^*$, và đặt $\beta(x, y) = \ell(\theta_{x, y})$. Khi đó $|\beta(x, y)| \le \lVert \ell \rVert \lVert x \rVert \lVert y \rVert$, và $\beta$ tuyến tính theo $y$ và tuyến tính liên hợp theo $x$. Với $y$ cố định, @thm:hilb-riesz-frechet cho một vectơ $By$ với $\beta(x, y) = \langle x, B y \rangle$, và $B$ tuyến tính và bị chặn. Vậy $\ell(A) = \operatorname{tr}(AB)$ với mọi $A$ có hạng hữu hạn.

*Bước 3, $\lVert B \rVert_Y \le \lVert \ell \rVert$.* Cho $(x_n)$ và $(y_n)$, $n \le N$, là các họ trực chuẩn, và $A = \sum_{n \le N} c_n \theta_{y_n, x_n}$, với các giá trị kỳ dị $|c_n|$. Khi đó $\ell(A) = \sum_n c_n \langle y_n, B x_n \rangle$, nên
$$ \Big| \sum_{n \le N} c_n \langle y_n, B x_n \rangle \Big| \le \lVert \ell \rVert \, \lVert c \rVert_{X} , $$ {#eq:trid-duality-test}
với chuẩn $\ell^p$, $\ell^1$ hoặc $\ell^\infty$ của $c$. Trong phần 2, $N = 1$ cho $\lVert B \rVert \le \lVert \ell \rVert$. Trong các phần 1 và 3, trước hết giả sử $B$ không compact. Khi đó $B^* B$ không compact, và với một $\varepsilon > 0$ nào đó, không gian con phổ của nó ứng với $[\varepsilon^2, \infty)$ có số chiều vô hạn. Trong không gian con này, chọn các vectơ đơn vị $x_n$, mỗi vectơ trực giao với các $x_m$ và $B^* B x_m$ trước đó, và đặt $y_n = Bx_n / \lVert Bx_n \rVert$. Khi đó $(y_n)$ là họ trực chuẩn và $\langle y_n, B x_n \rangle = \lVert B x_n \rVert \ge \varepsilon$, nên @eq:trid-duality-test với $c_n = 1$ sai khi $N$ lớn. Vậy $B$ compact. Với các cặp Schmidt của nó, $x_n = e_n$ và $y_n = \tilde e_n$, @eq:trid-duality-test trở thành $\sum_{n \le N} c_n s_n(B) \le \lVert \ell \rVert \lVert c \rVert_X$. Cách chọn $c_n = s_n^{q - 1}$ trong phần 1, và $c_n = 1$ trong phần 3, cho $(\sum_{n \le N} s_n^q)^{1/q} \le \lVert \ell \rVert$ và $\sum_{n \le N} s_n \le \lVert \ell \rVert$. Vậy $B \in Y$ với $\lVert B \rVert_Y \le \lVert \ell \rVert$, và theo Bước 1, $\ell_B$ xác định và liên tục trên $X$. Các toán tử hạng hữu hạn trù mật trong $X$: khai triển Schmidt cắt sau $N$ số hạng sai khác $A$ bởi một toán tử có các giá trị kỳ dị $s_{N+1}, s_{N+2}, \ldots$. Các phiếm hàm liên tục $\ell$ và $\ell_B$ trùng nhau trên chúng, nên $\ell = \ell_B$.
:::

Trên các toán tử chéo, tính đối ngẫu này là $(\ell^p)^* = \ell^q$.

::: theorem thm:trid-lidskii (Định lý Lidskii)
Cho $A \in \mathcal{S}_1$, và cho $\lambda_n$ là các trị riêng khác không của nó, mỗi trị riêng được liệt kê một số lần bằng bội đại số của nó. Khi đó $\sum_n |\lambda_n| < \infty$ và $\operatorname{tr} A = \sum_n \lambda_n$.
:::

*Chứng minh cho $A$ chuẩn tắc.* Các toán tử $A_1 = \frac12 (A + A^*)$ và $A_2 = \frac{1}{2i} (A - A^*)$ compact và tự liên hợp, và $A_1 A_2 = A_2 A_1$ vì $A^* A = A A^*$. Theo @thm:cst-spectral, $\mathcal{H}$ là tổng trực giao của $\ker A_1$ và các không gian riêng của $A_1$ ứng với $\mu \ne 0$, mỗi không gian riêng này có số chiều hữu hạn. Vì $A_2$ giao hoán với $A_1$ nên $A_2$ đưa mỗi không gian này vào chính nó. Trên một không gian riêng có số chiều hữu hạn, $A_2$ là một ma trận Hermite có một cơ sở trực chuẩn gồm các vectơ riêng. Trên $\ker A_1$, @thm:cst-spectral áp dụng cho hạn chế của $A_2$, cùng với một cơ sở trực chuẩn của hạt nhân của hạn chế ấy. Gộp lại, ta được một cơ sở trực chuẩn $(e_n)$ với $A e_n = \lambda_n e_n$ và $A^* e_n = \overline{\lambda_n} e_n$. Trong cơ sở này $A$ là chéo, nên bội đại số và bội hình học bằng nhau. Khi đó $A^* A e_n = |\lambda_n|^2 e_n$, nên $|A| e_n = |\lambda_n| e_n$, và các số $|\lambda_n| \ne 0$ xếp theo thứ tự giảm là các $s_n(A)$. Do đó $\sum_n |\lambda_n| = \lVert A \rVert_{\mathcal{S}_1} < \infty$, và vết trong cơ sở $(e_n)$ là $\sum_n \langle e_n, A e_n \rangle = \sum_n \lambda_n$. Trường hợp $A$ tự liên hợp là trường hợp $A_2 = 0$. Với $A$ tổng quát, không có cơ sở gồm các vectơ riêng, và chứng minh của Lidskii dùng định thức $\det(I + zA)$ như một hàm nguyên [@simon2005, Chapter 3].

::: example ex:trid-mercer (Vết của một toán tử tích phân)
Cho $k$ là một nhân Mercer trên $[0, 1]^2$. Theo @thm:cst-mercer, $T_k \in \mathcal{S}_1$ với $\operatorname{tr} T_k = \int_0^1 k(x, x) \, dx$, là vết trong một cơ sở gồm các hàm riêng. Với $k(x, y) = \min(x, y)$, toán tử này là $J J^*$, vì $J J^* g(x) = \int_0^x \int_s^1 g(y) \, dy \, ds = \int_0^1 \min(x, y) g(y) \, dy$. Vết $\int_0^1 x \, dx = \frac12$ của nó bằng $\lVert J^* \rVert_{HS}^2 = \lVert J \rVert_{HS}^2$, như trong @ex:trid-volterra.
:::

::: check chk:trid-trace
1. Cho $A$ có ma trận $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ trong một cơ sở của $\mathbb{C}^2$. So sánh $\operatorname{tr} A$ với $\lVert A \rVert_{\mathcal{S}_1}$.
2. Tìm $\operatorname{tr} T_k$ với nhân $k(x, y) = e^{x + y}$ trên $[0, 1]^2$.
:::
