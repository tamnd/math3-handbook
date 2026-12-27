---
title: "Định thức chính quy hóa"
source: content/N24-integral-equations/02-fredholm-determinant/08-fdet-regularized.md
source_hash: "0ea5607b"
translator: agent
reviewed_by: ""
---

Nhân $\log |x - y|$ không có giá trị trên đường chéo, nên tích phân $c_1 = \int k(x, x) \, dx$ không có nghĩa. Nhưng nhân này thuộc $L^2$, và chỉ có vết gây khó khăn. Hilbert bỏ vết ra khỏi định thức vào năm 1904, và T. Carleman chứng minh vào năm 1921 rằng phần còn lại tồn tại với mỗi nhân trong $L^2$.

Với một ma trận $A$ có các trị riêng $\mu_1, \dots, \mu_n$, ta có $\det(I - A) = \prod_j (1 - \mu_j)$ và $\operatorname{tr} A = \sum_j \mu_j$. Vậy
$$ \det(I - A) \, e^{\operatorname{tr} A} = \prod_{j=1}^n (1 - \mu_j) \, e^{\mu_j} . $$ {#eq:fdet-det2-matrix}
Thừa số $(1 - z)e^z = 1 - \frac{z^2}{2} - \cdots$ không có số hạng chứa $z$. Vậy ta có thể hy vọng rằng tích chỉ cần $\sum |\mu_j|^2 < \infty$. Bất đẳng thức tiếp theo là lý do.

::: lemma lem:fdet-factor (Thừa số của tích) {lean="none: một ước lượng ngắn mà Mathlib không có ở dạng này"}
Với mỗi $z \in \mathbb{C}$, ta có $|(1 - z) e^z| \le e^{|z|^2/2}$.
:::

::: proof
Cho $z = x + iy$. Khi đó $|(1 - z)e^z|^2 = (1 - 2x + |z|^2) \, e^{2x}$, và $1 + t \le e^t$ với $t = |z|^2 - 2x$ cho $|(1 - z)e^z|^2 \le e^{|z|^2}$.
:::

Dấu bằng xảy ra khi và chỉ khi $|z|^2 = 2 \operatorname{Re} z$, và đây là một đường tròn (@fig:fdet-circle).

::: figure fig:fdet-circle {fig=n24-fdet-circle width=0.86}
Số $|(1 - z)e^z| \, e^{-|z|^2/2}$ trên các đường tròn $|z| = r$ với $r = 0.5$, $1$ và $2$, xem là hàm của góc $\theta$ của $z = re^{i\theta}$ (hình bên trái). Số này bằng 1 khi và chỉ khi $z$ nằm trên đường tròn tâm 1 bán kính 1 (hình bên phải), và bằng 0 tại $z = 1$.
:::

## Các toán tử hạng hữu hạn

Cho $H$ là một không gian Hilbert phức khả li. Chuẩn của một toán tử Hilbert-Schmidt (@def:cst-hilbert-schmidt) là $\lVert A \rVert_{\mathrm{HS}}$, và $\lVert A \rVert \le \lVert A \rVert_{\mathrm{HS}}$. Cho $A$ có hạng hữu hạn, và cho $V$ là một không gian con có số chiều hữu hạn chứa ảnh của $A$. Ta định nghĩa $\det(I - A)$ và $\operatorname{tr} A$ là định thức và vết của các hạn chế trên $V$. Một $V$ lớn hơn cho cùng các số đó: trong một cơ sở bắt đầu bằng cơ sở của không gian nhỏ hơn, các hàng mới của $A$ bằng 0. Với hữu hạn toán tử, ta có thể lấy một $V$ chung cho tất cả. Khi đó các quy tắc cho ma trận vẫn đúng. Đặt
$$ \det\nolimits_2(I - A) = \det(I - A) \, e^{\operatorname{tr} A} = \prod_j (1 - \mu_j) \, e^{\mu_j} . $$

::: theorem thm:fdet-regularized (Định thức chính quy hóa) {lean="none: Mathlib không có định thức cho toán tử Hilbert-Schmidt"}
Có đúng một hàm liên tục $A \mapsto \det_2(I - A)$ trên không gian các toán tử Hilbert-Schmidt trên $H$ nhận các giá trị ở trên với các toán tử hạng hữu hạn. Hàm này có các tính chất sau với mọi toán tử Hilbert-Schmidt $A$ và $B$.

1. Ta có $|\det_2(I - A)| \le \exp \big( \tfrac12 \lVert A \rVert_{\mathrm{HS}}^2 \big)$.
2. Ta có $|\det_2(I - A) - \det_2(I - B)| \le \lVert A - B \rVert_{\mathrm{HS}} \, \exp \big( \tfrac12 ( \lVert A \rVert_{\mathrm{HS}} + \lVert B \rVert_{\mathrm{HS}} + 1 )^2 \big)$.
3. Ta có $\det_2(I - A) = 0$ khi và chỉ khi $I - A$ không khả nghịch.
4. Hàm $\lambda \mapsto \det_2(I - \lambda A)$ là một hàm nguyên có cấp không vượt quá 2.
:::

Kế hoạch của chứng minh có bốn bước:

1. Với hạng hữu hạn, dạng tam giác của Schur và @lem:fdet-factor cho cận 1.
2. Ước lượng Cauchy cho hàm chỉnh hình của một biến cho phép chuyển cận 1 thành cận 2.
3. Cận 2 thác triển hàm từ các toán tử hạng hữu hạn, vốn trù mật.
4. Với phần 3, ta xấp xỉ một nghiệm của $u = Au$, hoặc nghịch đảo của $I - A$.

::: proof
Trong chứng minh này, ta viết $\lVert \cdot \rVert$ thay cho $\lVert \cdot \rVert_{\mathrm{HS}}$.

*Bước 1.* Cho $A$ có hạng hữu hạn, và cho $V$ chứa ảnh của $A$. Theo @thm:spec-schur, có một cơ sở trực chuẩn $v_1, \dots, v_n$ của $V$ mà trong đó $A|_V$ là tam giác trên với các trị riêng $\mu_i = \langle v_i, A v_i \rangle$ trên đường chéo. Vậy $\sum_i |\mu_i|^2 \le \sum_i |A v_i|^2 \le \lVert A \rVert^2$, và @lem:fdet-factor cho $|\det_2(I - A)| \le e^{\sum_i |\mu_i|^2/2} \le e^{\lVert A \rVert^2/2}$.

*Bước 2.* Cho $A$ và $B$ có hạng hữu hạn và $\delta = \lVert A - B \rVert > 0$. Hàm
$$ f(z) = \det\nolimits_2 \big( I - \tfrac12(A + B) - z(A - B) \big) $$
là một đa thức của $z$ nhân với hàm mũ của một hàm tuyến tính, nên là hàm nguyên. Ta có $f(\frac12) = \det_2(I - A)$ và $f(-\frac12) = \det_2(I - B)$. Do đó $|f(\frac12) - f(-\frac12)| \le \max |f'(t)|$ trên $-\frac12 \le t \le \frac12$. Theo ước lượng Cauchy (@thm:cif-estimates) trên đường tròn tâm $t$ bán kính $\frac1\delta$, và theo bước 1,
$$ |f'(t)| \le \delta \max_{|z| \le \frac12 + \frac1\delta} |f(z)| \le \delta \, \exp \Big( \tfrac12 \big( \tfrac12 \lVert A + B \rVert + \tfrac\delta2 + 1 \big)^2 \Big) . $$
Vì $\lVert A + B \rVert$ và $\delta$ không vượt quá $\lVert A \rVert + \lVert B \rVert$, đây là cận 2.

*Bước 3.* Cho $A$ là một toán tử Hilbert-Schmidt và $\Pi_n$ là phép chiếu trực giao lên bao tuyến tính của $n$ vectơ đầu tiên của một cơ sở trực chuẩn $(e_j)$. Khi đó $\lVert A - A\Pi_n \rVert^2 = \sum_{j > n} |Ae_j|^2 \to 0$. Vậy các toán tử hạng hữu hạn trù mật. Nếu $A_n \to A$ với $A_n$ có hạng hữu hạn, thì các số $\det_2(I - A_n)$ tạo thành một dãy Cauchy theo cận 2. Giới hạn của dãy không phụ thuộc vào cách chọn các $A_n$, vì có thể trộn hai dãy thành một. Điều này xác định thác triển liên tục duy nhất. Các cận 1 và 2 được giữ khi qua giới hạn. Với phần 4, các hàm nguyên $\det_2(I - \lambda A_n)$ hội tụ đều khi $\lambda$ bị chặn, theo cận 2. Vậy giới hạn là hàm nguyên (@thm:cif-weierstrass), và theo cận 1, giới hạn không vượt quá $\exp(\frac12 |\lambda|^2 \lVert A \rVert^2)$, nên cấp của nó không vượt quá 2.

*Bước 4, có không điểm.* Cho $I - A$ không khả nghịch. Theo @thm:fred-spectrum, có một vectơ $u$ với $|u| = 1$ và $u = Au$. Lấy $A_n$ có hạng hữu hạn với $A_n \to A$ và đặt $A_n' x = A_n x + \langle u, x \rangle (u - A_n u)$. Toán tử này có hạng hữu hạn, $A_n' u = u$, và $\lVert A_n' - A_n \rVert = |u - A_n u| = |(A - A_n)u| \to 0$. Vậy $A_n' \to A$, và $\det_2(I - A_n') = 0$ vì 1 là một trị riêng. Do đó $\det_2(I - A) = 0$.

*Bước 4, không có không điểm.* Cho $I - A$ khả nghịch. Đặt $B = -A(I - A)^{-1}$. Khi đó $B$ là một toán tử Hilbert-Schmidt, $(I - A)^{-1} = I - B$, và $(I - A)(I - B) = I$ cho $A + B - AB = 0$. Với các toán tử hạng hữu hạn $A_n, B_n$, đặt $C_n = A_n + B_n - A_n B_n$. Quy tắc tích cho định thức và $\operatorname{tr} C_n = \operatorname{tr} A_n + \operatorname{tr} B_n - \operatorname{tr} A_nB_n$ cho
$$ \det\nolimits_2(I - C_n) = \det\nolimits_2(I - A_n) \, \det\nolimits_2(I - B_n) \, e^{- \operatorname{tr} A_n B_n} . $$ {#eq:fdet-det2-product}
Cho $A_n \to A$ và $B_n \to B$. Khi đó $C_n \to 0$, nên vế trái tiến tới $\det_2(I) = 1$. Với một cơ sở trực chuẩn $(v_i)$ của một không gian $V$ chứa các ảnh, $|\operatorname{tr} A_nB_n| = |\sum_i \langle A_n^* v_i, B_n v_i \rangle| \le \lVert A_n \rVert \lVert B_n \rVert$, và đại lượng này bị chặn. Vậy $|\det_2(I - A_n) \det_2(I - B_n)|$ luôn lớn hơn một số dương cố định, và giới hạn $\det_2(I - A) \det_2(I - B)$ khác 0.
:::

Giới hạn này là **định thức chính quy hóa** của $I - A$. Công thức $\det_2(I - A) = \prod_j (1 - \mu_j) e^{\mu_j}$ vẫn đúng với mọi toán tử Hilbert-Schmidt, với các trị riêng khác 0 được lặp lại theo bội của chúng [@simon2005, Chương 9]. Ta không dùng công thức này.

## Mối liên hệ với định thức Fredholm

Cho $K$ là toán tử với một nhân $k$ trên $L^2[a, b]$. Theo @thm:cst-hilbert-schmidt-kernel, đây là một toán tử Hilbert-Schmidt nếu $k \in L^2([a, b]^2)$, và $\lVert K \rVert_{\mathrm{HS}}^2 = \iint |k|^2$. Định lý trong N7 được phát biểu cho $[0, 1]$. Chứng minh của định lý chỉ dùng việc các hàm $e_m(x) \, \overline{e_n(y)}$ là một cơ sở trực chuẩn của $L^2(X \times X)$ nếu $(e_n)$ là một cơ sở trực chuẩn của $L^2(X)$. Vậy định lý đúng với mỗi không gian mêtric compact $X$ có một độ đo Borel hữu hạn.

Với một nhân liên tục, hai định thức sai khác một thừa số tường minh:
$$ \det\nolimits_2(I - \lambda K) = D(\lambda) \, \exp \Big( \lambda \int_a^b k(x, x) \, dx \Big) . $$ {#eq:fdet-det2-series}
Để chứng minh, trước hết cho $k(x, y) = \sum_{i \le N} a_i(x) b_i(y)$ là suy biến, và đặt $A_{ij} = \int b_i a_j$. Ta có thể lấy các $a_j$ độc lập tuyến tính. Gọi $V$ là bao tuyến tính của chúng. Khi đó $K a_j = \sum_i A_{ij} a_i$, nên $A$ là ma trận của $K$ trên $V$. Do đó $\det(I - \lambda K) = \det(I - \lambda A) = D(\lambda)$ theo @eq:fdet-degenerate-determinant, và $\operatorname{tr} K = \sum_i A_{ii} = \int k(x, x) \, dx$.

Một nhân liên tục $k$ là một giới hạn đều của các đa thức $k_n$ (@cor:sw-several-variables), và các đa thức này là các nhân suy biến. Khi đó $D_{k_n}(\lambda) \to D_k(\lambda)$ theo @thm:fdet-limit, và các tích phân trên đường chéo hội tụ. Các toán tử hội tụ theo chuẩn Hilbert-Schmidt, vì $\iint |k_n - k|^2 \to 0$. Vậy @eq:fdet-det2-series suy ra từ @thm:fdet-regularized.

Vế phải của @eq:fdet-det2-series là chuỗi của Fredholm với $k(x, x)$ được thay bằng 0 trên đường chéo của mỗi ma trận, và đây là ý tưởng của Hilbert [@hilbert1904]. Để thấy điều này, gọi $c_n$ là tích phân của $\det(k(x_i, x_j))$, gọi $c_n^\circ$ là tích phân với các số 0 trên đường chéo, và đặt $t = \int_a^b k(x, x) \, dx$. Một định thức là một hàm tuyến tính của mỗi hàng. Vậy $\det(k(x_i, x_j))$ là một tổng trên tất cả các tập hàng $J$. Trong số hạng ứng với $J$, mỗi hàng $i \in J$ chỉ giữ lại phần tử trên đường chéo $k(x_i, x_i)$ của nó, còn các hàng khác có số 0 trên đường chéo. Tích phân của một số hạng với $j$ phần tử trong $J$ là $t^j c^\circ_{n-j}$. Do đó
$$ c_n = \sum_{j=0}^n \binom nj t^j c^\circ_{n-j} , \qquad D(\lambda) = \sum_{n \ge 0} \frac{(-\lambda)^n}{n!} c_n = e^{-\lambda t} \sum_{n \ge 0} \frac{(-\lambda)^n}{n!} c^\circ_n , $$
theo tích của hai chuỗi lũy thừa. Thừa số $e^{-\lambda t}$ chuyển sang vế kia, và ta được điều cần chứng minh.

Với $n = 2$, hàm dưới dấu tích phân của $c_2^\circ$ là $-k(x, y) k(y, x)$, và không có giá trị nào trên đường chéo xuất hiện.

::: example ex:fdet-det2-min (Hai định thức cho một nhân)
Với $k(x, y) = \min(x, y)$ trên $[0, 1]$, ta có $D(\lambda) = \cos \sqrt\lambda$ và $\int_0^1 x \, dx = \frac12$. Vậy $\det_2(I - \lambda K) = e^{\lambda/2} \cos \sqrt\lambda$. Với $\lambda = 1$, giá trị này là $.8908$. Hai hàm có cùng các không điểm. Chuỗi của chúng là
$$ \cos \sqrt\lambda = 1 - \frac\lambda2 + \frac{\lambda^2}{24} - \cdots , \qquad e^{\lambda/2} \cos \sqrt\lambda = 1 - \frac{\lambda^2}{12} - \cdots , $$
và $\frac{1}{12} = \frac12 \iint \min(x, y)^2 \, dx \, dy$.
:::

::: example ex:fdet-det2-log (Một nhân không có đường chéo)
Cho $k(x, y) = |x - y|^{-\alpha}$ trên $[0, 1]$ với $0 < \alpha < \frac12$. Khi đó $k \in L^2$ (@exr:fdet-weak-hs), và $\det_2(I - \lambda K)$ là một hàm nguyên có tập không điểm đúng là tập các giá trị đặc trưng của $k$. Hàm $D$ không tồn tại, vì các giá trị trên đường chéo là vô cùng. Với $\frac12 \le \alpha < 1$, toán tử $K$ compact nhưng không phải là một toán tử Hilbert-Schmidt, và $\det_2$ cũng không được định nghĩa.
:::

::: check chk:fdet-regularized
1. Cho $A$ là ma trận $\begin{bmatrix} \frac12 & 1 \\ 0 & -\frac12 \end{bmatrix}$. Tính $\det(I - A)$, $\det_2(I - A)$ và cận trong phần 1 của @thm:fdet-regularized.
2. Cho $A$ là một toán tử Hilbert-Schmidt không có trị riêng nào, có thể trừ 0. Chỉ ra rằng $\det_2(I - \lambda A) = e^{\beta\lambda^2}$ với một hằng số $\beta$. Dùng @thm:ent-hadamard, và đạo hàm tại $\lambda = 0$.
3. Vì sao $\det_2(I - A) \det_2(I - B)$ nói chung không bằng $\det_2((I - A)(I - B))$? Đưa ra hai số $A, B$ làm ví dụ.
:::
