---
title: "Khoảng cách lát cắt"
source: content/D7-extremal-combinatorics/11-graph-limits/03-glim-cut-distance.md
source_hash: "567e39ea"
translator: agent
reviewed_by: ""
---

## Một chuẩn chỉ nhìn thấy các khối

Chuẩn $L^1$ so sánh hai hàm theo từng điểm. Ta cần một chuẩn so sánh hai hàm trên các khối lớn và không nhìn thấy nhiễu của từng ô.

::: definition def:glim-cut-norm (Chuẩn lát cắt)
**Chuẩn lát cắt** của một hàm đối xứng bị chặn $U$ là
$$ \lVert U \rVert_\square = \sup_{S, T \subseteq [0, 1]} \Big\lvert \int_{S \times T} U(x, y) \, dx \, dy \Big\rvert , $$ {#eq:glim-cut-norm}
trong đó $S$ và $T$ chạy trên mọi tập Borel.
:::

Hai tập $S$ và $T$ có thể giao nhau, và có thể bằng nhau. Ta có $\lVert U + V \rVert_\square \le \lVert U \rVert_\square + \lVert V \rVert_\square$ và $\lVert cU \rVert_\square = \lvert c \rvert \lVert U \rVert_\square$ với $c$ thực, vì cả hai hệ thức đều đúng với từng cặp tập. Ta cũng có $\lVert U \rVert_\square \le \lVert U \rVert_1$. Nếu $\lVert U \rVert_\square = 0$, thì $U = 0$ hầu khắp nơi. Để chứng minh, lấy $s$ là một tổng của hữu hạn hàm $c_i \mathbf{1}_{S_i \times T_i}$ thỏa mãn $\lVert U - s \rVert_1 \le \eta$ (@thm:lsp-dense). Khi đó $\int U s = 0$, và $\int U^2 = \int U (U - s) \le \eta \sup \lvert U \rvert$ với mỗi $\eta > 0$.

Bổ đề tiếp theo thay các tập bằng các hàm, và với hàm bậc thang, bổ đề này biến cận trên đúng thành giá trị lớn nhất của hữu hạn số.

::: lemma lem:glim-cut-functions (Tập và hàm)
Cho $U$ là một hàm đối xứng bị chặn.

1. Với mọi hàm Borel $f, g \colon [0, 1] \to [0, 1]$, ta có $\displaystyle \Big\lvert \int_{[0, 1]^2} f(x) \, U(x, y) \, g(y) \, dx \, dy \Big\rvert \le \lVert U \rVert_\square$.
2. Cho $U$ là một hàm bậc thang với các khối $J_i \times J_j$ và các giá trị $u_{ij}$, trong đó $J_i$ có độ dài $\alpha_i$ và $1 \le i, j \le k$. Khi đó
$$ \lVert U \rVert_\square = \max_{I, J \subseteq \{1, \dots, k\}} \Big\lvert \sum_{i \in I} \sum_{j \in J} \alpha_i \alpha_j u_{ij} \Big\rvert . $$ {#eq:glim-cut-steps}
:::

::: proof
Kế hoạch: tích phân tuyến tính theo $f$, nên giá trị lớn nhất của tích phân đạt được khi $f$ chỉ nhận các giá trị 0 và 1.

*Phần 1.* Cố định $g$, và đặt $h(x) = \int_0^1 U(x, y) g(y) \, dy$. Theo @thm:fub-fubini, tích phân bằng $\int_0^1 f h \, dx$. Với $0 \le f \le 1$, tích phân này nằm giữa $\int_{\{h < 0\}} h$ và $\int_{\{h > 0\}} h$. Vì vậy có một tập $S$ sao cho khi thay $f$ bằng hàm $\mathbf{1}_S$, ta được một giá trị ít nhất là lớn bằng giá trị cũ về giá trị tuyệt đối. Tương tự, ta thay $g$ bằng $\mathbf{1}_T$.

*Phần 2.* Gọi $f_i$ và $g_j$ là giá trị trung bình của $f$ trên $J_i$ và của $g$ trên $J_j$, với các khoảng có độ dài dương. Tích phân của Phần 1 là $\sum_{i, j} \alpha_i \alpha_j u_{ij} f_i g_j$. Khi cố định các $g_j$, đây là một hàm tuyến tính theo mỗi $f_i \in [0, 1]$, nên giá trị lớn nhất và giá trị nhỏ nhất đạt được với $f_i \in \{0, 1\}$. Điều tương tự đúng với các $g_j$. Các giá trị như vậy ứng với $f = \mathbf{1}_S$ và $g = \mathbf{1}_T$, trong đó $S$ và $T$ là hợp của các khoảng $J_i$.
:::

Nếu $f$ và $g$ nhận giá trị trong $[-1, 1]$, thì cận của Phần 1 phải được nhân với 4 (@exr:glim-cut-functions).

::: example ex:glim-sixteen (Mười sáu cặp tập)
Cho $W_1$ là hàm bậc thang với hai khối có độ dài $\frac{1}{2}$ và các giá trị ở dưới, và cho $W_2 = \frac{1}{2}$. Khi đó $U = W_1 - W_2$ cũng là một hàm bậc thang:
$$ W_1 \colon \begin{pmatrix} 0.8 & 0.1 \\ 0.1 & 0.7 \end{pmatrix} , \qquad U \colon \begin{pmatrix} 0.3 & -0.4 \\ -0.4 & 0.2 \end{pmatrix} . $$
Theo @eq:glim-cut-steps, ta thử các tập $I, J \in \{\emptyset, \{1\}, \{2\}, \{1, 2\}\}$. Có 16 cặp như vậy, và 7 cặp có một tập rỗng cho giá trị 0. Với các cặp còn lại, các tổng của các giá trị $u_{ij}$ nằm trong bảng.

| $I$ và $J$ | $J = \{1\}$ | $J = \{2\}$ | $J = \{1, 2\}$ |
| --- | --- | --- | --- |
| $I = \{1\}$ | $0.3$ | $-0.4$ | $-0.1$ |
| $I = \{2\}$ | $-0.4$ | $0.2$ | $-0.2$ |
| $I = \{1, 2\}$ | $-0.1$ | $-0.2$ | $-0.3$ |

Mỗi khối có diện tích $\frac{1}{4}$, nên $\lVert U \rVert_\square = \frac{0.4}{4} = 0.1$. Tổng lớn nhất về giá trị tuyệt đối ứng với một khối chứ không phải với cả hình vuông. Để so sánh, ta có $\lVert U \rVert_1 = \frac{1.3}{4} = 0.325$, và hai mật độ cạnh chênh nhau $\frac{0.3}{4} = 0.075$.
:::

@fig:glim-cut-norm cho thấy một trường hợp lớn hơn, trong đó tập $T$ tốt nhất không phải là một khoảng.

::: figure fig:glim-cut-norm {fig=d7-glim-cut-norm width=1}
Chuẩn lát cắt của một hiệu. (a), (b) Hai hàm bậc thang $W_1$ và $W_2$ với sáu khối có độ dài $\frac{1}{6}$. (c) Hiệu $U = W_1 - W_2$, màu đỏ cho các giá trị dương và màu xanh lam cho các giá trị âm, cùng với một cặp tập $S$ (các hàng) và $T$ (các cột) có tích phân lớn nhất về giá trị tuyệt đối, tìm được từ tất cả $64 \cdot 64$ cặp. Các ô của $S \times T$ có khung đậm.
:::

Với đồ thị, chuẩn lát cắt là một số mà ta đã biết từ Chương 4. Cho $G$ là một đồ thị trên các đỉnh $1, \dots, n$ và cho $0 \le p \le 1$. Theo @eq:glim-cut-steps
$$ \lVert W_G - p \rVert_\square = \frac{1}{n^2} \max_{X, Y \subseteq V(G)} \big\lvert e(X, Y) - p \, \lvert X \rvert \, \lvert Y \rvert \big\rvert , $$ {#eq:glim-discrepancy}
trong đó $e(X, Y)$ là số cặp $(x, y)$ với $x \in X$ và $y \in Y$ sao cho $xy$ là một cạnh. Do đó một dãy đồ thị là tựa ngẫu nhiên với mật độ $p$ theo nghĩa của @def:szrl-quasirandom khi và chỉ khi $\lVert W_{G_n} - p \rVert_\square \to 0$.

::: pitfall pit:glim-small-cut-norm (Nhỏ theo chuẩn lát cắt, lớn theo L1)
Cho $G$ là một đồ thị ngẫu nhiên trên $n$ đỉnh với $p = \frac{1}{2}$. Khi đó $\lVert W_G - \frac{1}{2} \rVert_\square$ nhỏ với xác suất cao (@ex:szrl-random-graph), nhưng $\lVert W_G - \frac{1}{2} \rVert_1 = \frac{1}{2}$ với mọi đồ thị $G$. Nhiều lập luận đúng với $L^1$ không còn đúng với chuẩn lát cắt. Chẳng hạn, từ $U_n \to 0$ theo chuẩn lát cắt không suy ra được $U_n^2 \to 0$.
:::

## Một thứ tự khác của các điểm

Tên của các đỉnh không quan trọng đối với một đồ thị. Với các graphon, phép đổi tên là một ánh xạ từ $[0, 1]$ vào chính nó giữ nguyên độ đo.

Một ánh xạ Borel $\varphi \colon [0, 1] \to [0, 1]$ là *bảo toàn độ đo* nếu $\lvert \varphi^{-1}(S) \rvert = \lvert S \rvert$ với mỗi tập Borel $S \subseteq [0, 1]$. Một *phép sắp xếp lại* là một ánh xạ bảo toàn độ đo $\varphi$ sao cho có một ánh xạ Borel $\psi \colon [0, 1] \to [0, 1]$ thỏa mãn $\psi(\varphi(x)) = x$ với hầu hết mọi $x$. Với một hàm đối xứng bị chặn $U$, đặt
$$ U^\varphi(x, y) = U(\varphi(x), \varphi(y)) . $$ {#eq:glim-rearranged}

Chẳng hạn, một hoán vị $\sigma$ của $1, \dots, n$ cho một phép sắp xếp lại tịnh tiến mỗi khoảng $I_i$ đến $I_{\sigma(i)}$. Nếu $G'$ nhận được từ $G$ bằng một thứ tự mới của các đỉnh, thì $W_{G'}$ là $W_G^\varphi$ với một phép $\varphi$ như vậy. Ánh xạ $x \mapsto 2x \bmod 1$ bảo toàn độ đo, nhưng không phải là một phép sắp xếp lại, vì ánh xạ này đưa hai điểm đến cùng một chỗ.

::: lemma lem:glim-rearrange (Các quy tắc cho phép sắp xếp lại)
Cho $\varphi$ là một phép sắp xếp lại, và cho $\psi$ như trong định nghĩa.

1. Ánh xạ $\psi$ cũng là một phép sắp xếp lại, và $\varphi(\psi(y)) = y$ với hầu hết mọi $y$. Nếu $\varphi_1$ và $\varphi_2$ là các phép sắp xếp lại, thì $\varphi_1 \circ \varphi_2$ cũng vậy.
2. Với mỗi hàm đối xứng bị chặn $U$ và mỗi đồ thị $H$, ta có $\lVert U^\varphi \rVert_\square = \lVert U \rVert_\square$, $\lVert U^\varphi \rVert_1 = \lVert U \rVert_1$ và $t(H, U^\varphi) = t(H, U)$.
3. Cho $S_1, \dots, S_k$ là một phân hoạch của $[0, 1]$ thành các tập Borel. Có một phép sắp xếp lại $\varphi$ sao cho $\varphi$ biến $S_1, \dots, S_k$, sai khác các tập có độ đo 0, thành các khoảng nối tiếp nhau từ trái sang phải.
:::

::: proof
*Phần 1.* Cho $S$ là một tập Borel. Hai tập $\psi^{-1}(S)$ và $\varphi^{-1}(\psi^{-1}(S))$ có cùng độ đo, và tập thứ hai là $S$, sai khác một tập có độ đo 0. Do đó $\psi$ bảo toàn độ đo. Gọi $E$ là tập các $y$ thỏa mãn $\varphi(\psi(y)) \ne y$. Tập $\varphi^{-1}(E)$ gồm các $x$ thỏa mãn $\varphi(\psi(\varphi(x))) \ne \varphi(x)$. Đây là một tập có độ đo 0, nên $\lvert E \rvert = 0$. Với phép hợp thành, cho $\psi_1$ và $\psi_2$ ứng với $\varphi_1$ và $\varphi_2$, và lấy $\psi_2 \circ \psi_1$. Ta có $\psi_1(\varphi_1(z)) = z$ với mọi $z$ ở ngoài một tập $N$ có độ đo 0, và $\varphi_2^{-1}(N)$ là một tập có độ đo 0.

*Phần 2.* Nếu $x_1, \dots, x_h$ là các điểm ngẫu nhiên độc lập có phân phối đều trên $[0, 1]$, thì $\varphi(x_1), \dots, \varphi(x_h)$ cũng vậy. Do đó $\int F(\varphi(x_1), \dots, \varphi(x_h)) \, dx = \int F(x_1, \dots, x_h) \, dx$ với mỗi hàm Borel bị chặn $F$. Điều này cho các khẳng định về $t(H, U)$ và về chuẩn $L^1$. Với chuẩn lát cắt, cho $S$ và $T$ là các tập Borel, và đặt $S' = \psi^{-1}(S)$, $T' = \psi^{-1}(T)$. Khi đó $\mathbf{1}_S(x) = \mathbf{1}_{S'}(\varphi(x))$ với hầu hết mọi $x$, và điều tương tự đúng với $T$. Do đó
$$ \int_{S \times T} U^\varphi = \int \mathbf{1}_{S'}(\varphi(x)) \, U(\varphi(x), \varphi(y)) \, \mathbf{1}_{T'}(\varphi(y)) \, dx \, dy = \int_{S' \times T'} U . $$
Từ đó $\lVert U^\varphi \rVert_\square \le \lVert U \rVert_\square$. Bất đẳng thức ngược lại chính là phát biểu này cho $U^\varphi$ và $\psi$, vì $(U^\varphi)^\psi = U$ hầu khắp nơi.

*Phần 3.* Đặt $c_i = \lvert S_1 \rvert + \dots + \lvert S_{i-1} \rvert$ và $F_i(x) = \lvert S_i \cap [0, x] \rvert$. Với $x \in S_i$, đặt $\varphi(x) = c_i + F_i(x)$. Hàm $F_i$ liên tục và không giảm. Với $0 \le s \le \lvert S_i \rvert$, gọi $z$ là điểm lớn nhất thỏa mãn $F_i(z) = s$. Tập các $x \in S_i$ thỏa mãn $\varphi(x) \le c_i + s$ là $S_i \cap [0, z]$, và tập này có độ đo $s$. Vì vậy $\varphi$ chuyển độ đo Lebesgue trên $S_i$ thành độ đo Lebesgue trên $[c_i, c_i + \lvert S_i \rvert]$, và $\varphi$ bảo toàn độ đo. Với $c_i \le y < c_i + \lvert S_i \rvert$, gọi $\psi(y)$ là số $x$ nhỏ nhất thỏa mãn $F_i(x) = y - c_i$, và đặt $\psi(1) = 1$. Trên mỗi khoảng này, $\psi$ là hàm tăng, nên $\psi$ là một hàm Borel. Nếu $x \in S_i$ và $\psi(\varphi(x)) \ne x$, thì hoặc $\varphi(x) = c_i + \lvert S_i \rvert$, hoặc $F_i$ không đổi trên một khoảng $[x', x]$ với $x' < x$. Trong cả hai trường hợp, $x$ nằm trong hợp của đếm được khoảng tối đại mà trên đó $F_i$ không đổi, hoặc $x$ là điểm nhỏ nhất thỏa mãn $F_i(x) = \lvert S_i \rvert$. Mỗi khoảng trong số này giao với $S_i$ theo một tập có độ đo 0.
:::

::: definition def:glim-cut-distance (Khoảng cách lát cắt)
**Khoảng cách lát cắt** của hai graphon $U$ và $W$ là
$$ \delta_\square(U, W) = \inf_\varphi \lVert U - W^\varphi \rVert_\square , $$ {#eq:glim-cut-distance}
trong đó $\varphi$ chạy trên mọi phép sắp xếp lại của $[0, 1]$. Với các đồ thị $G$ và $G'$ có ít nhất một đỉnh, ta viết $\delta_\square(G, W) = \delta_\square(W_G, W)$ và $\delta_\square(G, G') = \delta_\square(W_G, W_{G'})$.
:::

Hai đồ thị có thể có số đỉnh khác nhau, và tên các đỉnh của chúng không quan trọng. Cho $\varphi$ là một phép sắp xếp lại. Theo Phần 1 của @lem:glim-rearrange, ánh xạ $\varphi \circ \chi$ chạy trên mọi phép sắp xếp lại, sai khác các tập có độ đo 0, khi $\chi$ chạy trên mọi phép sắp xếp lại. Do đó $\delta_\square(U, W^\varphi) = \delta_\square(U, W)$.

::: proposition prop:glim-pseudometric (Các quy tắc của một khoảng cách)
Với các graphon $U$, $V$ và $W$, ta có $\delta_\square(U, W) = \delta_\square(W, U)$ và $\delta_\square(U, W) \le \delta_\square(U, V) + \delta_\square(V, W)$. Hơn nữa, $\delta_\square(U, W) \le \lVert U - W \rVert_\square \le \lVert U - W \rVert_1$.
:::

::: proof
Cho $\varphi$ là một phép sắp xếp lại và $\psi$ như trong định nghĩa. Khi đó $\lVert U - W^\varphi \rVert_\square = \lVert (U - W^\varphi)^\psi \rVert_\square = \lVert U^\psi - W \rVert_\square$. Từ đó ta có tính đối xứng. Bây giờ giả sử $\lVert U - V^\varphi \rVert_\square \le \delta_\square(U, V) + \eta$ và $\lVert V - W^\chi \rVert_\square \le \delta_\square(V, W) + \eta$. Ánh xạ $\chi \circ \varphi$ là một phép sắp xếp lại, và
$$ \lVert U - W^{\chi \circ \varphi} \rVert_\square \le \lVert U - V^\varphi \rVert_\square + \lVert (V - W^\chi)^\varphi \rVert_\square \le \delta_\square(U, V) + \delta_\square(V, W) + 2 \eta . $$
Bất đẳng thức này đúng với mỗi $\eta > 0$. Để có khẳng định cuối, ta dùng ánh xạ $\varphi(x) = x$.
:::

Các graphon khác nhau có thể có khoảng cách lát cắt bằng 0, và cận dưới đúng trong @eq:glim-cut-distance không nhất thiết là giá trị nhỏ nhất (@exr:glim-distance-zero). Ta nói $U$ và $W$ *tương đương* nếu $\delta_\square(U, W) = 0$. Theo @prop:glim-pseudometric, đây là một quan hệ tương đương, và $\delta_\square$ là một [[metric-space|mêtric]] trên tập các lớp tương đương.

::: remark rem:glim-other-forms (Các dạng khác của khoảng cách)
Một số sách lấy cận dưới đúng của $\lVert U^\varphi - W^\chi \rVert_\square$ theo mọi cặp ánh xạ bảo toàn độ đo $\varphi$ và $\chi$, chẳng hạn cả với ánh xạ $x \mapsto 2x \bmod 1$. Cách này cho cùng một số [@lovasz2012, Mục 8.2]. Ta không dùng kết quả này.
:::

## Bổ đề đếm

Bây giờ ta nối hai câu trả lời của @sec:glim-opening với nhau. Nếu hai graphon gần nhau theo khoảng cách lát cắt, thì mọi mật độ của chúng gần nhau.

::: theorem thm:glim-counting (Bổ đề đếm cho graphon)
Cho $H$ là một đồ thị, và cho $U$ và $W$ là các graphon. Khi đó
$$ \lvert t(H, U) - t(H, W) \rvert \le e(H) \, \delta_\square(U, W) . $$ {#eq:glim-counting}
:::

::: proof
Kế hoạch: lần lượt trên từng cạnh của $H$, ta đổi $U$ thành $W$. Trong mỗi bước, chỉ có một nhân tử của hàm dưới dấu tích phân thay đổi, và phần còn lại là tích của một hàm của $x_a$ và một hàm của $x_b$.

Theo @lem:glim-rearrange, ta có $t(H, W^\varphi) = t(H, W)$ với mỗi phép sắp xếp lại $\varphi$. Vì vậy chỉ cần chứng minh cận $e(H) \lVert U - W \rVert_\square$. Gọi $e_1, \dots, e_m$ là các cạnh của $H$. Gọi $t_j$ là tích phân với nhân tử $W$ cho các cạnh $e_1, \dots, e_j$ và với nhân tử $U$ cho các cạnh còn lại. Khi đó $t_0 = t(H, U)$ và $t_m = t(H, W)$. Ta chứng minh rằng $\lvert t_{j-1} - t_j \rvert \le \lVert U - W \rVert_\square$.

Cho $e_j = ab$. Hàm dưới dấu tích phân của $t_{j-1} - t_j$ là $U(x_a, x_b) - W(x_a, x_b)$ nhân với các nhân tử của $m - 1$ cạnh còn lại. Cố định các biến của mọi đỉnh khác $a$ và $b$. Vì $H$ không có cạnh bội, không có nhân tử nào khác chứa cả $x_a$ và $x_b$. Do đó tích của các nhân tử còn lại là $f(x_a) \, g(x_b)$, trong đó $f$ và $g$ có giá trị trong $[0, 1]$. Theo Phần 1 của @lem:glim-cut-functions
$$ \Big\lvert \int f(x_a) \big( U(x_a, x_b) - W(x_a, x_b) \big) g(x_b) \, dx_a \, dx_b \Big\rvert \le \lVert U - W \rVert_\square . $$
Lấy tích phân theo các biến còn lại, nhờ @thm:fub-fubini, ta được khẳng định.
:::

Ta cần các giá trị trong $[0, 1]$ cho $f$ và $g$. Với $H = K_2$, cận này nói rằng hai mật độ cạnh chênh nhau không vượt quá khoảng cách lát cắt. Trong @ex:glim-sixteen, đó là $0.075 \le 0.1$. Cùng với @ex:glim-half-graph, bây giờ ta biết rằng $\lvert t(H, F_n) - t(H, W) \rvert \le \frac{e(H)}{n}$ với các đồ thị nửa gấp lại và giới hạn của chúng. Với tam giác, điều này có nghĩa là $t(K_3, F_n) \to \frac{1}{4}$.

::: check chk:glim-cut-distance
1. Tìm chuẩn lát cắt của hàm bậc thang với hai khối có độ dài $\frac{1}{2}$ và các giá trị $u_{11} = u_{22} = 1$, $u_{12} = u_{21} = -1$.
2. Cho $G$ là một đồ thị có 100 đỉnh và $\delta_\square(G, \frac{1}{2}) \le 0.01$. Bạn được những cận nào cho mật độ cạnh và cho mật độ của tam giác trong $G$?
3. Cho $G$ và $G'$ là các đồ thị có cùng các đỉnh $1, \dots, n$. Giả sử $G'$ có mọi cạnh của $G$ và có nhiều hơn $G$ đúng $m$ cạnh. Chứng minh rằng $\lVert W_{G'} - W_G \rVert_\square = \frac{2m}{n^2}$.
:::
