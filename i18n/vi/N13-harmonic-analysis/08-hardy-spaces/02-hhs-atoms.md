---
title: "Các nguyên tử"
source: content/N13-harmonic-analysis/08-hardy-spaces/02-hhs-atoms.md
source_hash: "c8331d1a"
translator: agent
reviewed_by: ""
---

::: definition def:hhs-atom (Nguyên tử) {lean="none: Mathlib has no atoms and no Hardy spaces of functions on the space"}
Một **nguyên tử $H^1$** là một hàm đo được $a$ trên $\mathbb{R}^n$ sao cho có một hình lập phương $Q$ thỏa mãn các điều kiện sau:

1. $a = 0$ ở ngoài $Q$;
2. $|a| \le \frac{1}{|Q|}$ hầu khắp nơi;
3. $\int a \, dx = 0$.
:::

Vậy $\lVert a \rVert_1 \le 1$ với mỗi nguyên tử. @fig:hhs-atoms cho thấy ba nguyên tử.

::: figure fig:hhs-atoms {fig=n13-hhs-atoms width=0.95}
Ba nguyên tử $H^1$, trên các khoảng $[0, 1]$, $[2, 4]$ và $[5, 9]$. Các hình chữ nhật nét đứt cho thấy các cận $\pm \frac{1}{|Q|}$. Mỗi hình có diện tích $2$.
:::

Nếu $a_1, a_2, \dots$ là các nguyên tử và $\sum_j |c_j| < \infty$, thì $\sum_j c_j a_j$ hội tụ tuyệt đối trong $L^1(\mathbb{R}^n)$. Một hàm có nhiều biểu diễn loại này, nên ta lấy cận dưới đúng.

::: definition def:hhs-hardy-space (Không gian $H^1$) {lean="none: Mathlib has no Hardy spaces of functions on the space"}
**Không gian Hardy thực** $H^1(\mathbb{R}^n)$ là tập mọi hàm
$$ f = \sum_{j=1}^\infty c_j a_j , \qquad a_j \text{ là nguyên tử} , \quad c_j \in \mathbb{C} , \quad \sum_j |c_j| < \infty , $$ {#eq:hhs-decomposition}
trong đó chuỗi hội tụ trong $L^1(\mathbb{R}^n)$. Ta gọi @eq:hhs-decomposition là một **phân tích nguyên tử** của $f$. Chuẩn là $\lVert f \rVert_{H^1} = \inf \sum_j |c_j|$, trong đó cận dưới đúng lấy trên mọi phân tích nguyên tử của $f$, hữu hạn hoặc vô hạn.
:::

Nếu $f$ thực, ta có thể lấy phần thực của các $c_j a_j$. Mỗi $\operatorname{Re}(c_j a_j)$ là $|c_j|$ nhân với một nguyên tử thực, nên các hàm thực chỉ cần các nguyên tử thực và các $c_j$ thực.

::: proposition prop:hhs-complete (Không gian $H^1$ đầy đủ) {lean="none: new; Mathlib has no atomic Hardy space"}
1. $H^1(\mathbb{R}^n)$ là một không gian Banach, với $\lVert f \rVert_1 \le \lVert f \rVert_{H^1}$ và $\int f \, dx = 0$ với mọi $f \in H^1$.
2. Chuỗi @eq:hhs-decomposition hội tụ trong $H^1$. Vậy các tổng hữu hạn của các bội của nguyên tử trù mật trong $H^1$.
:::

::: proof
*Phần 1.* Với mỗi phân tích ta có $\lVert f \rVert_1 \le \sum_j |c_j|$, nên $\lVert f \rVert_1 \le \lVert f \rVert_{H^1}$. Tích phân liên tục trên $L^1$, và nó bằng $0$ với các nguyên tử. Nếu $\lVert f \rVert_{H^1} = 0$ thì $f = 0$. Hai phân tích gộp lại tạo thành một chuỗi, và điều này cho bất đẳng thức tam giác.

Để chứng minh tính đầy đủ, cho $\sum_i \lVert f_i \rVert_{H^1} < \infty$. Theo @thm:nsp-absolute-series, chỉ cần chứng minh rằng $\sum_i f_i$ hội tụ trong $H^1$. Với mỗi $i$ chọn một phân tích $f_i = \sum_j c_{ij} a_{ij}$ có $\sum_j |c_{ij}| \le \lVert f_i \rVert_{H^1} + 2^{-i}$. Mọi số hạng $c_{ij} a_{ij}$ gộp lại tạo thành một phân tích nguyên tử, vì $\sum_{i,j} |c_{ij}| < \infty$. Tổng $f$ của nó thuộc $H^1$, và $f = \sum_i f_i$ trong $L^1$. Hàm $f - \sum_{i \le m} f_i$ có phân tích gồm các số hạng với $i > m$. Vậy chuẩn của nó không quá $\sum_{i > m} (\lVert f_i \rVert_{H^1} + 2^{-i}) \to 0$.

*Phần 2.* Phần còn lại $\sum_{j > m} c_j a_j$ là một phân tích nguyên tử, nên chuẩn của nó không quá $\sum_{j > m} |c_j|$.
:::

::: example ex:hhs-telescoping (Một tổng thu gọn)
Cho $h_j = 2^{-j} \, 1_{[0, 2^j)}$ trên đường thẳng. Khi đó $h_j - h_{j+1}$ là $2^{-j-1}$ trên $[0, 2^j)$ và là $-2^{-j-1}$ trên $[2^j, 2^{j+1})$. Đây là một nguyên tử trên $[0, 2^{j+1})$, và
$$ 1_{[0, 1)} - 2^{-m} \, 1_{[0, 2^m)} = \sum_{j=0}^{m-1} (h_j - h_{j+1}) $$ {#eq:hhs-telescoping}
là tổng của $m$ nguyên tử (@fig:hhs-telescoping). Với $N = 2^m - 1$, khối $1_{[N, N+1)}$ là ảnh gương của $1_{[0, 1)}$ trong $[0, 2^m)$. Ta trừ đi ảnh gương của tổng, và khối rộng bị khử. Vậy $\lVert 1_{[0, 1)} - 1_{[N, N+1)} \rVert_{H^1} \le 2m = 2 \log_2 (N + 1)$.
:::

::: figure fig:hhs-telescoping {fig=n13-hhs-telescoping width=0.95}
Hàm $1_{[0, 1)} - \frac18 1_{[0, 8)}$ (góc trên bên trái) và ba nguyên tử $h_0 - h_1$, $h_1 - h_2$ và $h_2 - h_3$ mà tổng của chúng là hàm này.
:::

## Các nguyên tử nhị phân

Khi nào một hàm cho trước có một phân tích như vậy? Bổ đề tiếp theo trả lời câu hỏi này trong một hình lập phương, và chứng minh của nó là khuôn mẫu cho Mục 8.4. Với $f \in L^1(Q)$ cho $M_Q f(x)$ là cận trên đúng của $|f_R|$ trên mọi $R \in \mathcal{D}(Q)$ có $x \in R$. Ở đây $\mathcal{D}(Q)$ là họ các hình lập phương nhị phân của $Q$ (Mục 7.3). Giá trị tuyệt đối đứng ngoài trung bình, nên $f$ có thể tự khử trong $f_R$.

::: lemma lem:hhs-dyadic (Các nguyên tử trong một hình lập phương) {lean="none: new; the dyadic case can go to the Lean file of the volume"}
Cho $Q$ là một hình lập phương, và cho $f \in L^1(\mathbb{R}^n)$ bằng $0$ ở ngoài $Q$ với $\int f = 0$ và $\int_Q M_Q f \, dx < \infty$. Khi đó $f = \sum_j c_j a_j$, trong đó các $a_j$ là các nguyên tử trên các hình lập phương của $\mathcal{D}(Q)$, và
$$ \lVert f \rVert_{H^1} \le \sum_j |c_j| \le 6 \cdot 2^n \int_Q M_Q f \, dx . $$ {#eq:hhs-dyadic}
:::

Với mỗi độ cao $2^k$ ta thay $f$ bằng trung bình của nó trên các hình lập phương mà ở đó một trung bình của $f$ trở nên quá lớn. Các nguyên tử là hiệu của hai hàm như vậy.

::: proof
Cho $k \in \mathbb{Z}$. Ta chọn các hình lập phương tối đại $R \in \mathcal{D}(Q)$ có tính chất sau: $|f_R| > 2^k$, hoặc $|f_{R'}| > 2^k$ với một con $R'$ của $R$. Cho $O_k$ là hợp của chúng. Nếu $R \ne Q$ được chọn, cha của $R$ không có tính chất này, nên $|f_R| \le 2^k$. Với $R = Q$ điều này đúng vì $f_Q = 0$. Do đó một hình lập phương được chọn có một con mà trên đó $M_Q f > 2^k$, và
$$ |O_k| \le 2^n \, |\{ M_Q f > 2^k \}| . $$ {#eq:hhs-open-sets}
Cho $g_k = f_R$ trên mỗi $R$ được chọn, và $g_k = f$ ở ngoài $O_k$. Tại $x \in Q \setminus O_k$ mọi hình lập phương $R \ni x$ đều có $|f_R| \le 2^k$. Vậy $|g_k| \le 2^k$ hầu khắp nơi, theo @prop:ldiff-nicely.

*Các nguyên tử.* Tính chất với $k + 1$ kéo theo tính chất với $k$. Vậy mỗi hình lập phương được chọn cho $k + 1$ nằm trong một hình lập phương $R$ được chọn cho $k$. Ở ngoài $O_k$ ta có $g_{k+1} = f = g_k$. Trên $R$ cả $g_{k+1}$ và $g_k$ đều có tích phân $\int_R f$, vì ta đã thay $f$ bằng các trung bình trên những hình lập phương ở trong $R$. Vậy $(g_{k+1} - g_k) 1_R$ có tích phân $0$ và có cận $3 \cdot 2^k$, và nó là $3 \cdot 2^k |R|$ nhân với một nguyên tử trên $R$.

*Tổng các hệ số.* Theo @eq:hhs-open-sets, tổng này là
$$ \sum_{k \in \mathbb{Z}} 3 \cdot 2^k |O_k| \le 3 \cdot 2^n \int_Q \sum_{k \, : \, 2^k < M_Q f(x)} 2^k \, dx \le 6 \cdot 2^n \int_Q M_Q f \, dx . $$

*Tổng các nguyên tử.* Chuỗi của tất cả các nguyên tử này hội tụ trong $L^1$, và các tổng riêng theo $k$ của nó là $g_{m+1} - g_{-m}$. Ta có $|g_{-m}| \le 2^{-m}$. Ngoài ra $|O_m| \to 0$ theo @eq:hhs-open-sets, và các tập $O_m$ giảm dần, nên $g_{m+1} \to f$ hầu khắp nơi. Do đó tổng là $f$.
:::

::: proposition prop:hhs-l2-atoms (Các nguyên tử trong $L^q$) {lean="none: new; Mathlib has no atoms"}
Cho $1 < q \le \infty$, cho $Q$ là một hình lập phương, và cho $a \in L^q(\mathbb{R}^n)$ bằng $0$ ở ngoài $Q$ với $\int a = 0$ và $\lVert a \rVert_q \le |Q|^{1/q - 1}$. Khi đó $\lVert a \rVert_{H^1} \le 6 \cdot 2^n q'$, trong đó $q' = \frac{q}{q - 1}$. Vậy các tổng của những hàm như thế, với $\sum |c_j| < \infty$, cho cùng không gian $H^1$ và một chuẩn tương đương.
:::

Theo @lem:hhs-dyadic ta chỉ cần chặn tích phân của $M_Q a$, và @exr:hhs-l2-atoms làm điều này. Ta gọi các hàm này là nguyên tử $L^q$. Vậy mỗi $f \in L^q$ có giá compact, với $q > 1$ và $\int f = 0$, đều thuộc $H^1$. Với $q = 1$ điều này sai.

::: example ex:hhs-not-hardy (Tích phân $0$ là chưa đủ)
Cho $f(y) = \frac{1}{y \log^2 y}$ trên $(0, \frac12)$, $f = - \frac{1}{\log 2}$ trên $(1, 2)$, và $f = 0$ ở những nơi khác. Vì $\int_0^{1/2} \frac{dy}{y \log^2 y} = \frac{1}{\log 2}$, tích phân của $f$ là $0$. Với $0 < x < \frac12$, phần trên $(0, \frac12)$ cho, như trong @eq:hht-not-integrable,
$$ |Hf(-x)| \ge \frac{1}{2 \pi x \, |\log x|} - \frac{1}{\pi \log 2} \int_1^2 \frac{dy}{x + y} \ge \frac{1}{2 \pi x \, |\log x|} - \frac1\pi . $$
Vế phải không khả tích ở gần $0$, nên $Hf \notin L^1(\mathbb{R})$. Theo @thm:hhs-singular, $H$ ánh xạ $H^1$ vào $L^1$. Do đó $f \notin H^1$.
:::

::: check chk:hhs-atoms
1. Cho $a$ là một nguyên tử và $|c| \le 1$. Hàm $ca$ có phải là một nguyên tử không? Tổng của hai nguyên tử trên hai hình lập phương rời nhau có phải là một nguyên tử không?
2. Vì sao @prop:hhs-complete cần các phân tích có vô hạn số hạng?
3. Tìm $M_Q f$ với $Q = [0, 1)$ và $f = 1$ trên $[0, \frac12)$, $f = -1$ trên $[\frac12, 1)$.
:::
