---
title: "Phương pháp nửa xác định"
source: content/D7-extremal-combinatorics/10-flag-algebras/05-flga-semidefinite.md
source_hash: "b75c6dab"
translator: agent
reviewed_by: ""
---

## Nhiều bình phương trong một ma trận

Nói chung, ta muốn cộng nhiều bình phương, của nhiều kiểu. Một ma trận nửa xác định dương là một cách thuận tiện để lưu trữ một tổng như vậy. Nhắc lại rằng một ma trận thực đối xứng $Q$ là [[positive-semidefinite|nửa xác định dương]] nếu $x^{\mathsf T} Q x \ge 0$ với mọi vectơ thực $x$.

Cho $\sigma$ là một kiểu, và gọi $F_1, \dots, F_N$ là danh sách $\mathcal{F}^\sigma_\ell$. Cho $Q$ là một ma trận đối xứng cỡ $N \times N$. Ma trận này cho phần tử $\sum_{a,b} Q_{ab} F_a F_b$ của $\mathcal{A}^\sigma$. Nếu $Q = \sum_i c_i\, v_i v_i^{\mathsf T}$ với $c_i \ge 0$ và các vectơ $v_i$, thì phần tử này là một tổng bình phương, $\sum_i c_i f_i^2$, trong đó $f_i$ có các hệ số nằm trong $v_i$. Mọi ma trận nửa xác định dương đều viết được dưới dạng này, chẳng hạn bằng các vectơ riêng của nó.

Định lý tiếp theo là **phương pháp nửa xác định**. Cho $\mathcal{H}$ là một họ đồ thị, trong đó mỗi đồ thị có ít nhất một cạnh. Họ này có thể rỗng hoặc vô hạn. Gọi $\mathcal{G}$ là lớp các đồ thị không chứa thành viên nào của $\mathcal{H}$ làm đồ thị con. *Mục tiêu* $T$ là một đồ thị trong $\mathcal{G}$, hoặc một tổ hợp tuyến tính của các đồ thị như vậy, và ta tìm một cận trên cho mật độ của mục tiêu. Với mật độ Turán, ta lấy $T = K_2$.

::: theorem thm:flga-certificate (Chứng chỉ)
Cho $m \ge 1$ là một số không nhỏ hơn số đỉnh của mỗi đồ thị trong mục tiêu $T$. Với $j = 1, \dots, s$, cho $\sigma_j$ là một kiểu cỡ $k_j$, cho $\ell_j > k_j$ với $2 \ell_j - k_j \le m$, và cho $Q_j$ là một ma trận thực nửa xác định dương có một hàng và một cột ứng với mỗi cờ trong $\mathcal{F}^{\sigma_j}_{\ell_j}$. Với $L \in \mathcal{F}^\emptyset_m$, đặt
$$ v(L) = p(T; L) + \sum_{j=1}^{s} c_j(L) , \qquad c_j(L) = \sum_{F, F'} (Q_j)_{F F'} \, p([\![ F \cdot F' ]\!]_{\sigma_j}; L) , $$ {#eq:flga-value}
trong đó các tích được viết bằng các cờ cỡ $m$. Gọi $B$ là số lớn nhất trong các số $v(L)$. Khi đó mọi $G \in \mathcal{G}$ có $n \ge m$ đỉnh đều thỏa mãn
$$ p(T; G) \le B + \sum_{j=1}^{s} \frac{(\ell_j - k_j)^2}{n - k_j} \sum_{F, F'} \lvert (Q_j)_{F F'} \rvert . $$ {#eq:flga-certificate-bound}
Nói riêng, ta có $\varphi(T) \le B$ với mọi giới hạn $\varphi$ của các đồ thị trong $\mathcal{G}$. Với $T = K_2$, mật độ Turán của $\mathcal{H}$ không vượt quá $B$.
:::

::: proof
Kế hoạch: quy tắc dây chuyền viết $p(T; G)$ cộng với trung bình của các bình phương thành một giá trị trung bình của các số $v(L)$, nên tổng này không vượt quá $B$. Các trung bình này không thể nhỏ hơn 0 nhiều.

Giả sử $G \in \mathcal{G}$ có $n \ge m$ đỉnh, và đặt $c_j(G) = \sum_{F, F'} (Q_j)_{FF'}\, p([\![ F \cdot F' ]\!]; G)$. Mật độ của các đồ thị $L \in \mathcal{F}^\emptyset_m$ trong $G$ có tổng bằng 1. Theo quy tắc dây chuyền, ta có
$$ p(T; G) + \sum_j c_j(G) = \sum_{L} v(L)\, p(L; G) \le B . $$

Bây giờ cố định $j$, và bỏ chỉ số này đi. Ta có $k < \ell$, nên $n \ge m \ge 2\ell - k > k$. Gọi $\Theta$ là một đơn ánh ngẫu nhiên từ $[k]$ vào $V(G)$, và gọi $x$ là vectơ gồm các số $X_F$ trong @eq:flga-random-roots, với $F \in \mathcal{F}^\sigma_\ell$. Nếu $(G, \Theta)$ là một cờ kiểu $\sigma$, đặt $Y = \sum_{F,F'} Q_{FF'}\, p(F, F'; (G, \Theta))$, còn nếu không, đặt $Y = 0$. Như trong chứng minh của @thm:flga-cauchy-schwarz, ta có $\mathbb{E}\, Y = c(G)$, và theo @lem:flga-product
$$ Y \ge x^{\mathsf T} Q x - \frac{(\ell - k)^2}{n - k} \sum_{F,F'} \lvert Q_{FF'} \rvert . $$
Số hạng thứ nhất ở vế phải lớn hơn hoặc bằng 0. Do đó $c(G)$ lớn hơn hoặc bằng số đối của số hạng sai số, và từ đó suy ra cận cho $p(T; G)$. Khi $n \to \infty$, sai số tiến tới 0.
:::

Các số $v(L)$ không phụ thuộc vào $G$, và chỉ có hữu hạn số như vậy. Do đó các kiểu cùng với các ma trận là một *chứng chỉ* cho cận $B$. Để kiểm tra chứng chỉ, ta không cần biết chứng chỉ đó được tìm ra như thế nào. @fig:flga-certificate cho thấy mọi dữ liệu cho định lý Mantel.

::: figure fig:flga-certificate {fig=d7-flga-certificate width=1}
Chứng chỉ cho định lý Mantel. Ma trận $Q$ có một hàng cho $e$ và một hàng cho $\bar e$. Ma trận này là nửa xác định dương, vì nó ứng với $\frac12 (e - \bar e)^2$. Mỗi đồ thị $L$ không chứa tam giác trên ba đỉnh nhận giá trị $v(L)$, là mật độ cạnh của $L$ cộng với phần của bình phương. Các giá trị là $\frac12$, $\frac16$, $\frac12$, và giá trị lớn nhất là cận.
:::

::: example ex:flga-mantel-matrix (Ba giá trị)
Với các đồ thị không chứa tam giác, lấy $m = 3$, kiểu cỡ 1, $\ell = 2$, và $Q = \frac12 \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$ cho các cờ $e, \bar e$. Theo @eq:flga-one-square, phần $c(L)$ là $\frac12$, $-\frac16$ và $-\frac16$ với $D_0$, $D_1$ và $D_2$. Các mật độ cạnh là $0$, $\frac13$ và $\frac23$. Do đó $v = \frac12, \frac16, \frac12$ và $B = \frac12$. Các giá trị tuyệt đối của các phần tử của $Q$ có tổng bằng 2, nên @eq:flga-certificate-bound cho $p(K_2; G) \le \frac12 + \frac{2}{n-1}$ với mọi đồ thị không chứa tam giác có $n \ge 3$ đỉnh. Theo @thm:tur-mantel, giá trị lớn nhất thực sự của $p(K_2; G)$ là $\frac12 + \frac{1}{2(n-1)}$ với $n$ chẵn.
:::

## Tìm kiếm chứng chỉ {#sec:flga-search link=C4}

Làm thế nào để tìm được các ma trận tốt? Các số $c_j(L)$ là tuyến tính theo các phần tử của các ma trận. Do đó ta tìm số $B$ nhỏ nhất với các điều kiện sau: $p(T; L) + \sum_j c_j(L) \le B$ với mọi $L$ trong danh sách, và mọi $Q_j$ là nửa xác định dương. Hàm cần làm nhỏ nhất và nhóm điều kiện thứ nhất đều tuyến tính. Một bài toán như vậy là một [[semidefinite-program|bài toán quy hoạch nửa xác định]], và các chương trình tốt giải được bài toán đó bằng số dấu phẩy động khi các ma trận không quá lớn.

Với các ngũ giác trong mục tiếp theo, chỉ cần $m = 5$. Với $m$ lớn hơn, các danh sách tăng nhanh: có 34 đồ thị trên 5 đỉnh, 156 đồ thị trên 6 đỉnh và 1044 đồ thị trên 7 đỉnh. Lấy $m$ lớn hơn không bao giờ làm cho cận tốt nhất kém đi, vì theo quy tắc dây chuyền, mỗi giá trị mới là một giá trị trung bình của các giá trị cũ.

## Từ số dấu phẩy động đến một chứng minh

Kết quả của việc tìm kiếm là một danh sách các số đã làm tròn, và danh sách đó không chứng minh được gì. Một ma trận mà chương trình coi là nửa xác định dương có thể có một trị riêng $-10^{-9}$, và khi đó chứng minh của @thm:flga-certificate không còn đúng. Ta cần các ma trận mà ta có thể kiểm tra một cách chính xác, chẳng hạn với các phần tử hữu tỉ. Nếu ta chấp nhận một cận yếu hơn một chút, thì việc này luôn làm được.

::: proposition prop:flga-rational (Ma trận hữu tỉ)
Giả sử một chứng chỉ với các ma trận thực cho cận $B$, và cho $\varepsilon > 0$. Khi đó tồn tại các ma trận nửa xác định dương có các phần tử hữu tỉ, với cùng $m$ và cùng các kiểu, cho một cận $B' \le B + \varepsilon$.
:::

::: proof
Cho $\delta > 0$. Với mỗi $j$, gọi $N_j$ là số hàng của $Q_j$. Chọn một ma trận hữu tỉ đối xứng $R_j$ sao cho mỗi phần tử của $R_j - (Q_j + \delta I)$ có giá trị tuyệt đối không vượt quá $\delta / N_j$. Với một vectơ thực $x$, ta có
$$ x^{\mathsf T} R_j x \ge x^{\mathsf T} Q_j x + \delta \lvert x \rvert^2 - \frac{\delta}{N_j} \Bigl( \sum_a \lvert x_a \rvert \Bigr)^2 \ge 0 , $$
vì $(\sum_a \lvert x_a \rvert)^2 \le N_j \lvert x \rvert^2$ theo @thm:cauchy-schwarz. Do đó $R_j$ là nửa xác định dương. Mỗi phần tử của $R_j$ sai khác phần tử tương ứng của $Q_j$ không quá $2\delta$, và các mật độ $p([\![ F \cdot F' ]\!]; L)$ thuộc $[0, 1]$. Do đó mỗi giá trị $v(L)$ tăng không quá $2 \delta \sum_j N_j^2$, và số này không vượt quá $\varepsilon$ khi $\delta$ nhỏ.
:::

Để có một kết quả chính xác, ta cần đúng cận $B$, không có $\varepsilon$. Mệnh đề tiếp theo cho thấy tại sao việc này khó hơn, và điều gì giúp được ta.

::: proposition prop:flga-sharp (Điều mà một chứng chỉ chặt phải thỏa mãn)
Giả sử một chứng chỉ cho cận $B$, và cho $\varphi$ là một giới hạn của các đồ thị trong $\mathcal{G}$ với $\varphi(T) = B$. Khi đó $\varphi(L) = 0$ với mọi $L \in \mathcal{F}^\emptyset_m$ có $v(L) < B$. Nếu các ma trận được viết thành các tổng bình phương $\sum_i c_i f_i^2$ với $c_i > 0$, thì $\varphi([\![ f_i^2 ]\!]) = 0$ với mọi $i$.
:::

::: proof
Do tính tuyến tính, ta có $\varphi(T) + \sum_i c_i\, \varphi([\![ f_i^2 ]\!]) = \sum_L v(L)\, \varphi(L)$, trong đó tổng thứ nhất lấy theo mọi bình phương của mọi kiểu. Ở vế trái, số hạng thứ nhất là $B$ và các số hạng còn lại lớn hơn hoặc bằng 0, theo @thm:flga-cauchy-schwarz. Vế phải là một giá trị trung bình của các số $v(L) \le B$, nên vế phải không vượt quá $B$. Do đó cả hai vế đều bằng $B$, mọi số hạng khác ở vế trái bằng 0, và chỉ các đồ thị có $v(L) = B$ mới có mật độ dương.
:::

Như vậy, cách xây dựng tốt nhất cho ta các phương trình. Cho $\varphi$ là giới hạn của các đồ thị thổi phồng của một đồ thị $H$, như trong @ex:flga-blowup-limit. Chọn các phần cho các đỉnh gốc sao cho các đỉnh gốc sinh ra $\sigma$. Cách chọn này có xác suất dương trong giới hạn, nên $\varphi([\![ f_i^2 ]\!]) = 0$ nói rằng giá trị của $f_i$ bằng 0 với các đỉnh gốc này. Đó là một phương trình tuyến tính cho các hệ số của $f_i$.

Từ đó ta có một kế hoạch để tìm một chứng chỉ chính xác.

1. Giải bài toán quy hoạch nửa xác định bằng số dấu phẩy động, và so sánh cận với cách xây dựng tốt nhất. Dự đoán giá trị chính xác của $B$.
2. Viết ra các phương trình mà các bình phương buộc phải thỏa mãn, và phương trình $v(L) = B$ với mỗi đồ thị $L$ có mật độ dương trong cách xây dựng đó.
3. Chọn một nghiệm hữu tỉ của mọi phương trình này ở gần nghiệm số, và kiểm tra nghiệm đó bằng số học chính xác.

::: example ex:flga-mantel-forced (Trở lại định lý Mantel)
Giới hạn của $K_{t,t}$ có $\rho = \frac12$. Với mọi đỉnh gốc, cờ $e$ có giá trị $\frac12$, và cờ $\bar e$ cũng vậy. Một tổ hợp $f = a e + b \bar e$ trong một chứng chỉ chặt phải có giá trị $\frac12 (a + b) = 0$. Do đó $f$ là một bội của $e - \bar e$, và ma trận là $c \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$ với $c \ge 0$. Các đồ thị $D_0$ và $D_2$ có mật độ dương trong giới hạn. Do đó $v(D_0) = c$ và $v(D_2) = \frac23 - \frac c3$ đều phải bằng $B = \frac12$. Từ đó ta được $c = \frac12$. Toàn bộ chứng chỉ được xác định duy nhất bởi các điều kiện này.
:::

::: pitfall pit:flga-real-rational (Hai khẳng định khác nhau)
Khẳng định của @thm:flga-certificate đúng với các ma trận thực. Các phần tử hữu tỉ không thuộc về phát biểu của định lý mà thuộc về bước kiểm tra. Khi bạn đọc thấy rằng một cận được “tìm ra bằng đại số cờ”, hãy hỏi xem có các ma trận chính xác hay không, và ai đã kiểm tra các ma trận đó.
:::

::: check chk:flga-semidefinite
1. Phần nào trong chứng minh của @thm:flga-certificate dùng giả thiết $Q_j$ là nửa xác định dương?
2. Cho $c > \frac12$ trong @ex:flga-mantel-forced. Khi đó ma trận cho cận nào?
3. Một chứng chỉ cho $B = \frac12$, và $v(L) = \frac13$ với một $L$ nào đó. Bạn biết gì về $L$ trong một giới hạn có $\varphi(T) = \frac12$?
:::
