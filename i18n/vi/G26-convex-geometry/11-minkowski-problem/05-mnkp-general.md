---
title: "Định lý tồn tại tổng quát"
source: content/G26-convex-geometry/11-minkowski-problem/05-mnkp-general.md
source_hash: "7bf4451c"
translator: agent
reviewed_by: ""
---

## Xấp xỉ bằng các độ đo hữu hạn điểm

Độ đo của các đa diện lồi là những tổng hữu hạn của các khối lượng điểm, và mọi độ đo hữu hạn trên mặt cầu là giới hạn yếu của những tổng như vậy. Bổ đề sau làm cho các tổng này giữ được hai điều kiện của bài toán Minkowski.

::: lemma lem:mnkp-discrete (Các độ đo hữu hạn điểm thỏa mãn cùng các điều kiện) {lean="none: Mathlib không có phát biểu này"}
Cho $n \ge 2$ và cho $\mu$ là một độ đo Borel hữu hạn trên $S^{n-1}$ thỏa mãn $\int u \, d\mu(u) = 0$ và không tập trung trên một mặt cầu con lớn nào. Khi đó có các độ đo $\mu_k = \sum_j b_{kj} \delta_{w_{kj}}$ gồm hữu hạn số hạng, trong đó $b_{kj} > 0$ và các vectơ đơn vị $w_{kj}$ đôi một khác nhau, sao cho:

1. $\int u \, d\mu_k(u) = 0$ và $\mu_k(S^{n-1}) \le \mu(S^{n-1})$;
2. $\mu_k \to \mu$ yếu;
3. $c = \min_{|v| = 1} \int \langle u, v \rangle_+ \, d\mu(u) > 0$, và với $k$ đủ lớn, $\int \langle u, v \rangle_+ \, d\mu_k(u) \ge c/2$ với mọi vectơ đơn vị $v$. Nói riêng, các vectơ $w_{kj}$ sinh ra $\mathbb{R}^n$.
:::

::: proof
Cố định $k$. Phủ mặt cầu compact bởi hữu hạn hình cầu mở $D_1, \dots, D_N$ bán kính $1/(3k)$, và đặt $A_j = D_j \setminus (D_1 \cup \dots \cup D_{j-1})$. Đây là các tập Borel rời nhau có đường kính nhỏ hơn $1/k$, và chúng phủ mặt cầu. Giữ lại các $j$ có $\mu(A_j) > 0$, chọn $a_j \in A_j$, và đặt $c_j = \int_{A_j} u \, d\mu(u)$.

Với $u \in A_j$, ta có $|u - a_j| < 1/k$, nên $\langle u, a_j \rangle = 1 - \frac12 |u - a_j|^2 > 1 - 1/(2k^2)$. Vậy $\langle c_j, a_j \rangle \ge (1 - 1/(2k^2)) \mu(A_j)$, trong khi $|c_j| \le \mu(A_j)$. Nói riêng, $c_j \ne 0$. Đặt $b_j = |c_j|$ và $w_j = c_j / |c_j|$. Khi đó
$$ \Big(1 - \frac{1}{2k^2}\Big) \mu(A_j) \le b_j \le \mu(A_j), \qquad \langle w_j, a_j \rangle \ge 1 - \frac{1}{2k^2} , $$
nên $|w_j - a_j|^2 = 2 - 2\langle w_j, a_j \rangle \le 1/k^2$, và $|u - w_j| < 2/k$ với $u \in A_j$. Nếu hai trong số các $w_j$ trùng nhau, ta cộng các khối lượng của chúng lại. Đặt $\mu_k = \sum_j b_j \delta_{w_j}$. Khi đó $\int u \, d\mu_k = \sum_j c_j = \int u \, d\mu = 0$, và $\mu_k(S^{n-1}) \le \mu(S^{n-1})$.

Cho $f$ là một hàm liên tục trên mặt cầu, và đặt $\|f\| = \max |f|$, $\omega_f(t) = \sup \{ |f(u) - f(u')| : |u - u'| \le t \}$. Khi đó
$$ \begin{aligned} \Big| \int f \, d\mu - \int f \, d\mu_k \Big| &\le \sum_j \int_{A_j} |f(u) - f(w_j)| \, d\mu(u) + \sum_j |f(w_j)| \, (\mu(A_j) - b_j) \\ &\le \omega_f(2/k) \, \mu(S^{n-1}) + \frac{\|f\| \, \mu(S^{n-1})}{2k^2} . \end{aligned} $$
Hàm $f$ liên tục đều, nên $\omega_f(2/k) \to 0$, và $\mu_k \to \mu$ yếu. Với $|v| = 1$, hàm $f_v(u) = \langle u, v \rangle_+$ thỏa mãn $\|f_v\| \le 1$ và $\omega_{f_v}(t) \le t$, nên sai số của $f_v$ không quá $3\mu(S^{n-1})/k$, đồng thời cho mọi $v$.

Hàm $v \mapsto \int f_v \, d\mu$ liên tục trên mặt cầu, nên nó đạt giá trị nhỏ nhất $c$. Nếu $c = 0$, thì có một $v$ sao cho $\langle u, v \rangle \le 0$ với hầu hết $u$ theo $\mu$, và trọng tâm $0$ buộc $\mu$ tập trung trên $v^\perp$, như trong Mục 11.2. Điều này trái với giả thiết, nên $c > 0$. Với $k > 6\mu(S^{n-1})/c$, cận của sai số cho $\int f_v \, d\mu_k \ge c/2$ với mọi $v$. Nếu các $w_j$ nằm trong một siêu phẳng $v^\perp$, thì tích phân này bằng $0$, mâu thuẫn.
:::

## Định lý tồn tại Minkowski

::: theorem thm:mnkp-general (Định lý tồn tại Minkowski) {lean="none: Mathlib không có thể tích hỗn hợp và không có độ đo diện tích mặt"}
Cho $n \ge 2$ và cho $\mu$ là một độ đo Borel hữu hạn trên $S^{n-1}$. Có một vật thể lồi $K$ có điểm trong thỏa mãn $S_K = \mu$ khi và chỉ khi
$$ \int_{S^{n-1}} u \, d\mu(u) = 0 \quad \text{và} \quad \mu \text{ không tập trung trên một mặt cầu con lớn nào.} $$
Vật thể $K$ là duy nhất, sai khác một phép tịnh tiến.
:::

Ta gọi kết quả này là **định lý tồn tại Minkowski**. Các điều kiện là cần theo phần 2 và phần 7 của @prop:mnkp-area-measure, và tính duy nhất là @thm:mnkp-uniqueness. Chứng minh sự tồn tại gồm bốn bước.

1. Xấp xỉ $\mu$ bằng các độ đo hữu hạn điểm $\mu_k$ của @lem:mnkp-discrete.
2. Tìm các đa diện lồi $P_k$ thỏa mãn $S_{P_k} = \mu_k$ bằng @thm:mnkp-polytopes, và chặn chúng.
3. Chọn một dãy con hội tụ bằng định lý chọn Blaschke.
4. Qua giới hạn trong các độ đo, và tìm các điểm trong.

::: proof
*Bước 1.* Lấy $\mu_k$ và $c$ như trong @lem:mnkp-discrete, và chỉ giữ lại các $k$ mà $\int f_v \, d\mu_k \ge c/2$ với mọi vectơ đơn vị $v$, trong đó $f_v(u) = \langle u, v \rangle_+$.

*Bước 2.* Độ đo $\mu_k$ thỏa mãn các giả thiết của @thm:mnkp-polytopes, nên có một đa diện lồi $P_k$ có điểm trong thỏa mãn $S_{P_k} = \mu_k$. Tịnh tiến nó sao cho $0 \in P_k$. Bất đẳng thức thứ nhất của Minkowski với $L = B$ (@thm:mixv-first) và phần 1 của @prop:mnkp-area-measure cho
$$ \operatorname{vol}(P_k)^{n-1} \kappa_n \le V(P_k[n-1], B)^n = \Big( \frac1n \mu_k(S^{n-1}) \Big)^n \le \Big( \frac1n \mu(S^{n-1}) \Big)^n . $$
Vậy $\operatorname{vol}(P_k) \le M$ với một số $M$ không phụ thuộc vào $k$. Cho $x \in P_k$, $x \ne 0$, và $v = x/|x|$. Vì $0$ và $x$ nằm trong $P_k$, ta có $h_{P_k}(u) \ge \max(0, \langle x, u \rangle) = |x| f_v(u)$. Theo phần 1 của @prop:mnkp-area-measure,
$$ n M \ge n \operatorname{vol}(P_k) = \int h_{P_k} \, d\mu_k \ge |x| \int f_v \, d\mu_k \ge |x| \, \frac{c}{2} . $$
Vậy $P_k \subseteq R B$ với $R = 2nM/c$ cho mọi $k$.

*Bước 3.* Theo định lý chọn Blaschke (@thm:cbod-blaschke), một dãy con của $(P_k)$ hội tụ theo mêtric Hausdorff tới một vật thể lồi $K$.

*Bước 4.* Dọc theo dãy con này, $S_{P_k} \to S_K$ yếu theo phần 5 của @thm:mixv-area-measure, và $S_{P_k} = \mu_k \to \mu$ yếu. Vậy $\int f \, dS_K = \int f \, d\mu$ với mọi hàm liên tục $f$ trên mặt cầu. Các độ đo Borel hữu hạn trên mặt cầu là chính quy (@thm:rmk-regular), và tính duy nhất trong @thm:rmk-riesz cho $S_K = \mu$. Vì $\mu$ không tập trung trên một mặt cầu con lớn nào, phần 7 của @prop:mnkp-area-measure cho thấy $K$ có điểm trong.
:::

Định lý không nói gì về các vật thể không có điểm trong, và nó cũng không cần nói. Theo phần 6 của @prop:mnkp-area-measure, độ đo của chúng là $0$ hoặc $a(\delta_v + \delta_{-v})$, và ta đã biết các vật thể có những độ đo này.

## Tổng Blaschke

Các độ đo cộng được với nhau, và định lý biến tổng của các độ đo thành một phép toán trên các vật thể.

::: definition def:mnkp-blaschke-sum (Tổng Blaschke) {lean="none: Mathlib không có độ đo diện tích mặt"}
Cho $n \ge 2$ và cho $K$ và $L$ là các vật thể lồi trong $\mathbb{R}^n$ có điểm trong. **Tổng Blaschke** $K \# L$ là vật thể lồi có điểm trong thỏa mãn
$$ S_{K \# L} = S_K + S_L . $$
Nó được xác định sai khác một phép tịnh tiến.
:::

Độ đo $S_K + S_L$ có trọng tâm $0$, và nó không tập trung trên một mặt cầu con lớn nào, vì $S_K$ đã có tính chất này. Vậy @thm:mnkp-general cho vật thể $K \# L$, và @thm:mnkp-uniqueness cho thấy nó là duy nhất, sai khác một phép tịnh tiến. Phép toán này giao hoán và kết hợp, và $K \# K = 2^{1/(n-1)} K$ theo phần 4 của @prop:mnkp-area-measure. Trong mặt phẳng, $K \# L$ là một ảnh tịnh tiến của $K + L$ (@exr:mnkp-blaschke-plane). Trong không gian, hai loại tổng này khác nhau. Cho $K$ và $L$ là các đa diện lồi có điểm trong. Độ đo $S_K + S_L$ là một tổng hữu hạn của các khối lượng điểm dương đặt tại các pháp tuyến của mặt tối đa của $K$ và $L$. Các pháp tuyến này sinh ra $\mathbb{R}^n$, và trọng tâm bằng $0$, nên @thm:mnkp-polytopes cho một đa diện lồi $P$ thỏa mãn $S_P = S_K + S_L$, và $K \# L$ là một ảnh tịnh tiến của $P$ theo @thm:mnkp-uniqueness. Vậy mỗi pháp tuyến của mặt tối đa của $K \# L$ là pháp tuyến của một mặt tối đa của $K$ hoặc của $L$.

Bây giờ cho $C = [0, 1]^3$, $O = \operatorname{conv}\{ \pm e_1, \pm e_2, \pm e_3 \}$ và $u = (0, 1, 1)/\sqrt2$. Theo @cor:cbod-face-sum, $F(C + O, u) = F(C, u) + F(O, u)$, tổng của đoạn thẳng $\{ (t, 1, 1) : 0 \le t \le 1 \}$ và đoạn thẳng $[e_2, e_3]$. Hai đoạn thẳng này có các hướng độc lập $e_1$ và $e_3 - e_2$, nên tổng là một hình bình hành, và $u$ là pháp tuyến của một mặt tối đa của $C + O$. Vectơ này không phải là pháp tuyến của mặt tối đa nào của $C$ hay của $O$. Vậy $S_{C + O}$ có một nguyên tử tại $u$ còn $S_{C \# O}$ thì không, và $C \# O$ không phải là một ảnh tịnh tiến của $C + O$.

::: theorem thm:mnkp-kneser-suss (Bất đẳng thức Kneser-Süss) {lean="none: Mathlib không có độ đo diện tích mặt"}
Cho $n \ge 2$ và cho $K$ và $L$ là các vật thể lồi trong $\mathbb{R}^n$ có điểm trong. Khi đó
$$ \operatorname{vol}(K \# L)^{(n-1)/n} \ge \operatorname{vol}(K)^{(n-1)/n} + \operatorname{vol}(L)^{(n-1)/n} , $$ {#eq:mnkp-kneser-suss}
và dấu bằng xảy ra khi và chỉ khi $K$ và $L$ vị tự với nhau.
:::

Ta gọi @eq:mnkp-kneser-suss là **bất đẳng thức Kneser-Süss**. Nó là dạng tương tự của bất đẳng thức Brunn-Minkowski cho tổng Blaschke, với số mũ $(n-1)/n$ thay cho $1/n$.

::: proof
Đặt $M = K \# L$. Theo phần 1 của @prop:mnkp-area-measure và @eq:mnkp-defining,
$$ \operatorname{vol}(M) = \frac1n \int h_M \, d(S_K + S_L) = V(K[n-1], M) + V(L[n-1], M) . $$
Theo @thm:mixv-first, $V(K[n-1], M) \ge \operatorname{vol}(K)^{(n-1)/n} \operatorname{vol}(M)^{1/n}$, và điều tương tự đúng cho $L$. Cộng hai bất đẳng thức này rồi chia cho $\operatorname{vol}(M)^{1/n} > 0$. Nếu dấu bằng xảy ra, thì dấu bằng xảy ra trong cả hai bất đẳng thức, nên $M$ vị tự với $K$ và với $L$ theo trường hợp dấu bằng xảy ra trong @thm:mixv-first, và $K$ và $L$ vị tự với nhau. Ngược lại, cho $L = tK + x$ với $t > 0$. Khi đó $S_K + S_L = (1 + t^{n-1}) S_K = S_{sK}$ với $s^{n-1} = 1 + t^{n-1}$, nên $M$ là một ảnh tịnh tiến của $sK$, và
$$ \operatorname{vol}(M)^{(n-1)/n} = s^{n-1} \operatorname{vol}(K)^{(n-1)/n} = \operatorname{vol}(K)^{(n-1)/n} + \operatorname{vol}(L)^{(n-1)/n} . $$
:::

::: check chk:mnkp-general

1. Chứng minh của @thm:mnkp-general dùng điều kiện $\int u \, d\mu = 0$ ở chỗ nào, và dùng điều kiện kia ở chỗ nào?
2. Tìm $K \# K \# K$ cho một vật thể $K$ trong $\mathbb{R}^3$.
3. Cho $Q = [0, 1]^3$ và $R = [0, 1]^2 \times [0, 2]$. Tìm $Q \# R$ và kiểm tra @eq:mnkp-kneser-suss.
:::
