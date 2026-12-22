---
title: "Phân tích biệt thức"
source: content/C5-data-analysis/05-classification/03-clf-lda.md
source_hash: "7e0bc1ed"
translator: agent
reviewed_by: ""
---

Cách thứ nhất để ước lượng bộ phân loại Bayes là mô hình hóa mật độ $f_k$ của từng lớp và đưa các ước lượng vào @eq:clf-posterior. Mô hình đơn giản nhất cho mỗi lớp một phân phối chuẩn nhiều chiều.

## Các lớp Gauss

Cho lớp $k$ có mật độ chuẩn $f_k$ với trung bình $\mu_k$ và hiệp phương sai xác định dương $\Sigma_k$ (@prop:sdist-mvn-density). Hằng số $-\frac p2 \log 2\pi$ như nhau với mọi lớp, nên bộ phân loại Bayes chọn một lớp $k$ có điểm số lớn nhất
$$ \delta_k(x) = \log \pi_k - \tfrac12 \log \det \Sigma_k - \tfrac12 (x - \mu_k)^T \Sigma_k^{-1} (x - \mu_k) . $$ {#eq:clf-qda-score}

::: theorem thm:clf-lda-linear (Hiệp phương sai chung cho các biên tuyến tính)
Giả sử mọi lớp có cùng hiệp phương sai $\Sigma$. Khi đó bộ phân loại Bayes chọn một lớp $k$ có giá trị lớn nhất của
$$ \delta_k(x) = x^T \Sigma^{-1} \mu_k - \tfrac12 \mu_k^T \Sigma^{-1} \mu_k + \log \pi_k , $$
một hàm affine của $x$. Nếu $\mu_k \ne \mu_l$, tập mà tại đó hai lớp $k$ và $l$ hòa nhau là một siêu phẳng. Với hai lớp, log tỉ số chênh là
$$ \log \frac{p_1(x)}{p_0(x)} = w^T x + c , \qquad w = \Sigma^{-1} (\mu_1 - \mu_0) , \quad c = \log \frac{\pi_1}{\pi_0} - \tfrac12 (\mu_1 + \mu_0)^T w . $$ {#eq:clf-lda-odds}
:::

::: proof
Trong @eq:clf-qda-score với $\Sigma_k = \Sigma$, số hạng $-\frac12 \log \det \Sigma$ và số hạng $-\frac12 x^T \Sigma^{-1} x$ của dạng toàn phương khai triển như nhau với mọi lớp. Bỏ chúng đi, ta còn $\delta_k$ như đã nêu. Hiệu $\delta_k - \delta_l$ là affine với gradient $\Sigma^{-1} (\mu_k - \mu_l)$, khác không khi $\mu_k \ne \mu_l$, nên tập không điểm của nó là một siêu phẳng. Với hai lớp, $\log (p_1 / p_0) = \log (\pi_1 f_1) - \log (\pi_0 f_0) = \delta_1 - \delta_0$, và khai triển ra ta được $w$ và $c$.
:::

::: lean thm:clf-lda-linear
:::

Khi các tiên nghiệm bằng nhau, $\delta_k$ lớn nhất thuộc về trung bình $\mu_k$ gần $x$ nhất theo [[mahalanobis-distance|khoảng cách Mahalanobis]] của $\Sigma$. Khi các hiệp phương sai khác nhau, số hạng $-\frac12 x^T \Sigma_k^{-1} x$ không còn triệt tiêu, và các biên là các mặt bậc hai.

## Các quy tắc thế vào

Cho tập huấn luyện có $n_k$ điểm thuộc lớp $k$, với $n = \sum_k n_k$. Ước lượng $\pi_k$ bằng $\hat\pi_k = n_k / n$, $\mu_k$ bằng trung bình lớp $\hat\mu_k$, và $\Sigma_k$ bằng hiệp phương sai mẫu của lớp $\hat\Sigma_k$ với mẫu số $n_k - 1$. Hiệp phương sai gộp là
$$ \hat\Sigma = \frac{1}{n - K} \sum_{k=1}^K (n_k - 1) \, \hat\Sigma_k . $$

::: definition def:clf-lda (Phân tích biệt thức tuyến tính và bậc hai)
Phép **phân tích biệt thức tuyến tính** (**LDA**) là bộ phân loại chọn điểm số @eq:clf-qda-score lớn nhất, với $\pi_k$, $\mu_k$ và mọi $\Sigma_k$ được thay bằng $\hat\pi_k$, $\hat\mu_k$ và hiệp phương sai gộp $\hat\Sigma$. Phép **phân tích biệt thức bậc hai** (**QDA**) làm như vậy với $\Sigma_k$ được thay bằng $\hat\Sigma_k$.
:::

::: lean def:clf-lda
:::

Các quy tắc này dùng công thức Bayes như thể các ước lượng là đúng. LDA ước lượng $Kp$ trung bình và $p(p+1)/2$ phần tử hiệp phương sai; QDA ước lượng $K p (p+1) / 2$ phần tử hiệp phương sai. Với 10 số đo trung bình của các khối u, đó là 55 phần tử cho LDA và 110 cho QDA.

::: algorithm alg:clf-lda (Phân tích biệt thức)
Đầu vào: các điểm huấn luyện $x_i \in \mathbb{R}^p$ với các lớp $y_i \in \{1, \dots, K\}$, mỗi lớp có $n_k > p$ điểm không cùng nằm trên một siêu phẳng; một lựa chọn hiệp phương sai gộp hay riêng; một điểm mới $x$.
1. Với mỗi lớp $k$, tính $\hat\pi_k$, $\hat\mu_k$ và $\hat\Sigma_k$.
2. Nếu các hiệp phương sai được gộp, thay mỗi $\hat\Sigma_k$ bằng $\hat\Sigma$.
3. Phân tích $\hat\Sigma_k = L_k L_k^T$ theo Cholesky (@thm:cholesky), để $\log \det \hat\Sigma_k = 2 \sum_j \log (L_k)_{jj}$.
4. Với điểm mới, giải $L_k z_k = x - \hat\mu_k$ và đặt $\hat\delta_k(x) = \log \hat\pi_k - \sum_j \log (L_k)_{jj} - \frac12 |z_k|^2$.
5. Trả về một lớp có $\hat\delta_k(x)$ lớn nhất. Hậu nghiệm ước lượng là $\hat p_k(x) = e^{\hat\delta_k(x)} / \sum_l e^{\hat\delta_l(x)}$.
:::

Việc khớp tốn $O(n p^2 + K p^3)$ phép toán, và mỗi điểm mới tốn $O(K p^2)$. Điều kiện trên $n_k$ làm mỗi $\hat\Sigma_k$ xác định dương. Hàm `FitGaussian` của gói `classify` làm các bước 1 đến 3, và `Predict` làm các bước 4 và 5.

Trong @fig:clf-lda-qda, các hiệp phương sai khác nhau, nên biên Bayes là một đường conic, và QDA bám theo chỗ uốn của nó. Trên 2000 điểm mới từ cùng quy luật (hạt giống 20260602), LDA mắc 420 lỗi và QDA mắc 360.

::: figure fig:clf-lda-qda {fig=c5-clf-lda-qda width=0.95}
Hai lớp mô phỏng (hạt giống 20260502), mỗi lớp 100 điểm: lớp 0 (đặc) có phân phối chuẩn với trung bình $(0, 0)$ và hiệp phương sai $I$, lớp 1 (rỗng) có phân phối chuẩn với trung bình $(2, 1)$ và một hiệp phương sai bị kéo dãn dọc một đường chéo. Đường thẳng là biên LDA và đường cong là biên QDA. LDA xếp sai 38 trong 200 điểm huấn luyện và QDA xếp sai 31.
:::

Trên các khối u, ta lấy 10 số đo trung bình và cách chia của @sec:clf-opening. LDA mắc 9 lỗi trên 169 khối u kiểm tra và QDA mắc 10. Trên tập huấn luyện, QDA mắc ít lỗi hơn, 24 so với 29, vì nó có nhiều tham số hơn để khớp chúng. Với cả 30 số đo, LDA mắc 7 lỗi kiểm tra và QDA mắc 8.

## Biệt thức của Fisher

Fisher đặt một câu hỏi khác, không cần mô hình Gauss: theo hướng nào thì các lớp tách nhau tốt nhất? Hãy đo độ phân tán bên trong các lớp và độ phân tán giữa chúng bằng ma trận trong lớp và ma trận giữa các lớp
$$ S_W = \sum_{k=1}^K \sum_{i : y_i = k} (x_i - \hat\mu_k)(x_i - \hat\mu_k)^T , \qquad B = \sum_{k=1}^K n_k (\hat\mu_k - \bar x)(\hat\mu_k - \bar x)^T , $$
với $\bar x$ là trung bình của cả $n$ điểm. Lưu ý rằng $S_W = (n - K) \hat\Sigma$. Phép chiếu $w^T x$ có tổng bình phương trong lớp $w^T S_W w$ và tổng bình phương giữa các lớp $w^T B w$.

::: definition def:clf-fisher (Biệt thức tuyến tính Fisher)
Cho $S_W$ xác định dương. Với $w \ne 0$, đặt $J(w) = w^T B w / w^T S_W w$. Một **biệt thức tuyến tính Fisher** là một hướng $w_1$ làm cực đại $J$. Với $j > 1$, hướng $w_j$ làm cực đại $J$ trong số các $w \ne 0$ có $w^T S_W w_i = 0$ với mọi $i < j$. Các giá trị $w_j^T x$ là các tọa độ biệt thức của $x$.
:::

::: lean def:clf-fisher
:::

::: theorem thm:clf-fisher (Các hướng Fisher giải một bài toán trị riêng suy rộng)
Cho $S_W = L L^T$ là phân tích Cholesky, và cho $C = L^{-1} B L^{-T}$ có các trị riêng $\lambda_1 \ge \dots \ge \lambda_p \ge 0$ với các vectơ riêng trực chuẩn $v_1, \dots, v_p$. Khi đó $w_j = L^{-T} v_j$ thỏa mãn
$$ B w_j = \lambda_j S_W w_j , \qquad J(w_j) = \lambda_j , $$
và $w_j$ là một hướng thứ $j$ của @def:clf-fisher. Có nhiều nhất $K - 1$ trong các $\lambda_j$ là dương.
:::

::: proof
Ánh xạ $w \mapsto v = L^T w$ là một song ánh trên các vectơ khác không. Nó cho $w^T S_W w = v^T v$ và $w^T B w = v^T C v$, nên $J(w)$ là [[rayleigh-quotient|thương Rayleigh]] của $C$ tại $v$. Ma trận $C$ đối xứng và nửa xác định dương, nên nó có các vectơ riêng như trong phát biểu (@thm:spectral-real). Ràng buộc $w^T S_W w_i = 0$ trở thành $v^T v_i = 0$. Viết $v = \sum_i c_i v_i$. Dưới các ràng buộc với $i < j$, ta có $c_i = 0$ với $i < j$, và
$$ J(w) = \frac{\sum_{i \ge j} \lambda_i c_i^2}{\sum_{i \ge j} c_i^2} \le \lambda_j , $$
với dấu bằng tại $v = v_j$. Vì $B = L C L^T$, ta được $B w_j = L C v_j = \lambda_j L v_j = \lambda_j S_W w_j$. Cuối cùng, $B = \sum_k n_k d_k d_k^T$ với $d_k = \hat\mu_k - \bar x$ và $\sum_k n_k d_k = 0$, nên các $d_k$ sinh ra nhiều nhất $K - 1$ chiều. Do đó $C$ có hạng nhiều nhất $K - 1$, và vì vậy có nhiều nhất $K - 1$ trị riêng dương.
:::

::: lean thm:clf-fisher
:::

Phương trình $B w = \lambda S_W w$ là một bài toán trị riêng suy rộng, và nhân tử Cholesky biến nó thành một bài toán đối xứng thông thường. Với hai lớp, hướng Fisher là pháp tuyến của biên LDA.

::: proposition prop:clf-fisher-lda (Fisher và LDA trùng nhau với hai lớp)
Cho $K = 2$ và $d = \hat\mu_1 - \hat\mu_0 \ne 0$. Khi đó $B = (n_0 n_1 / n) \, d d^T$, và $w_1$ là một bội của $S_W^{-1} d$, vốn là một bội của pháp tuyến LDA $\hat\Sigma^{-1} (\hat\mu_1 - \hat\mu_0)$.
:::

::: proof
Vì $\bar x = (n_0 \hat\mu_0 + n_1 \hat\mu_1) / n$, ta có $\hat\mu_0 - \bar x = -(n_1 / n) d$ và $\hat\mu_1 - \bar x = (n_0 / n) d$. Do đó $B = (n_0 n_1^2 + n_1 n_0^2) n^{-2} \, d d^T = (n_0 n_1 / n) \, d d^T$. Ma trận này khác 0, nên $C = L^{-1} B L^{-T}$ nửa xác định dương và khác không, và $\lambda_1 > 0$. Khi đó $B w_1 = (n_0 n_1 / n)(d^T w_1) \, d$, và $B w_1 = \lambda_1 S_W w_1$ với $\lambda_1 > 0$ cho $S_W w_1 \propto d$. Cuối cùng, $S_W = (n - 2) \hat\Sigma$.
:::

::: lean prop:clf-fisher-lda
:::

Fisher cho một hướng mà không cho ngưỡng; LDA thêm ngưỡng $c$ của @eq:clf-lda-odds từ các tiên nghiệm. Trên các khối u, chương trình thấy hướng Fisher và pháp tuyến LDA song song đến 15 chữ số.

Các con chim cánh cụt cho thấy cách dùng các hướng này như một bức tranh. Ta lấy 342 con chim cánh cụt có chiều dài mỏ, độ sâu mỏ, chiều dài vây và khối lượng cơ thể, đã chuẩn hóa, thuộc ba loài. Các trị riêng khác không là $\lambda_1 = 15.02$ và $\lambda_2 = 2.32$, còn hai trị riêng kia bằng không nếu bỏ qua sai số làm tròn, đúng như @thm:clf-fisher nói với $K = 3$. @fig:clf-fisher vẽ các con chim cánh cụt trên hai hướng.

::: figure fig:clf-fisher {fig=c5-clf-fisher width=0.95}
342 con chim cánh cụt trên hai tọa độ biệt thức của chúng: Adelie (đặc), Chinstrap (rỗng) và Gentoo (dấu chéo). Tọa độ thứ nhất ($\lambda_1 = 15.02$) đặt các con Gentoo ở xa về bên trái. Tọa độ thứ hai ($\lambda_2 = 2.32$) đặt các con Chinstrap phía trên các con Adelie. LDA xếp sai 4 trong 342 con, các con này được khoanh tròn.
:::

Ta co giãn mỗi hướng để phương sai gộp trong các loài dọc theo hướng đó bằng 1. Khi đó hướng thứ nhất là $w_1 = (-0.48, 2.05, -1.21, -1.04)$ trên các số đo đã chuẩn hóa, một chiếc mỏ sâu đối lại một chiếc vây dài và một cơ thể nặng: các con Gentoo có mỏ nông và vây dài. Hướng thứ hai là $w_2 = (2.28, 0.04, -0.19, -1.37)$, một chiếc mỏ dài trên một cơ thể nhẹ, đặc điểm của các con Chinstrap. LDA khớp trên cả 342 con chim cánh cụt xếp sai 4 con: một con Adelie bị gọi là Chinstrap và ba con Chinstrap bị gọi là Adelie.

::: check chk:clf-lda
1. Với ba lớp trong mặt phẳng và một hiệp phương sai chung, tập các biên trông như thế nào?
2. QDA ước lượng bao nhiêu con số cho hai lớp trên 10 số đo khối u, tính cả các trung bình, các hiệp phương sai và một tiên nghiệm?
3. Vì sao $J(c w) = J(w)$ với mọi $c \ne 0$, và điều này nói gì về độ dài của $w_1$?
:::
