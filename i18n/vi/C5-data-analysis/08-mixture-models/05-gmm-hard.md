---
title: "Cụm mềm và cụm cứng"
source: content/C5-data-analysis/08-mixture-models/05-gmm-hard.md
source_hash: "e9da810a"
translator: agent
reviewed_by: ""
---

Mục này chứng minh nhận xét của Chương 7 rằng thuật toán Lloyd là một giới hạn của EM, và so sánh cụm mềm với cụm cứng trên dữ liệu chim cánh cụt.

## Thuật toán Lloyd như một giới hạn

Cố định $\sigma > 0$ và lấy hỗn hợp có các trọng số bằng nhau $\pi_j = 1/k$ và các ma trận hiệp phương sai $\Sigma_j = \sigma^2 I$, để chỉ các trung bình là tự do. Khi đó các mật độ chuẩn có chung hằng số, và @eq:gmm-responsibility trở thành
$$ \gamma_{ij} = \frac{\exp\big( -\lVert x_i - \mu_j \rVert^2 / (2\sigma^2) \big)}{\sum_{l=1}^{k} \exp\big( -\lVert x_i - \mu_l \rVert^2 / (2\sigma^2) \big)} . $$ {#eq:gmm-spherical}
Bước M cho các trung bình là phần giữa của @eq:gmm-m-step. Viết $E_\sigma(M)$ cho các trung bình sau một bước EM từ các trung bình $M = (\mu_1, \dots, \mu_k)$. Viết $L(M)$ cho các trung bình sau một vòng của thuật toán Lloyd (@def:kmc-lloyd): gán mỗi điểm cho tâm gần nhất của nó trong $M$, và dời mỗi tâm đến trung bình của cụm của nó.

::: theorem thm:gmm-hard-limit (Thuật toán Lloyd là giới hạn của EM) {lean="none: thư viện này chỉ có giới hạn của các trọng số trách nhiệm, chưa có giới hạn của các bước lặp EM"}
1. Giả sử $x_i$ có một tâm gần nhất duy nhất $\mu_c$ trong $M$. Khi đó $\gamma_{ij} \to [j = c]$ khi $\sigma \to 0$.
2. Giả sử $M^0$ là một điểm khởi đầu, và $M^{t+1} = L(M^t)$ là một lần chạy của thuật toán Lloyd. Giả thiết rằng với $t < T$, mỗi điểm có một tâm gần nhất duy nhất trong $M^t$ và không cụm nào rỗng. Đặt $M_\sigma^0 = M^0$ và $M_\sigma^{t+1} = E_\sigma(M_\sigma^t)$. Khi đó $M_\sigma^t \to M^t$ khi $\sigma \to 0$, với mỗi $t \le T$.
:::

::: proof
Viết $d_{il} = \lVert x_i - \mu_l \rVert^2$. Chia tử số và mẫu số của @eq:gmm-spherical cho $\exp(-d_{ic}/(2\sigma^2))$:
$$ \gamma_{ij} = \frac{\exp\big( -(d_{ij} - d_{ic}) / (2\sigma^2) \big)}{1 + \sum_{l \ne c} \exp\big( -(d_{il} - d_{ic}) / (2\sigma^2) \big)} . $$
Với $l \ne c$ hiệu $d_{il} - d_{ic}$ là dương, nên số hạng của nó dần về 0. Điều này cho phần 1.

Với phần 2 ta chứng minh nhiều hơn một chút: nếu $M_\sigma \to M$ khi $\sigma \to 0$, và các điểm có tâm gần nhất duy nhất trong $M$ và không có cụm rỗng, thì $E_\sigma(M_\sigma) \to L(M)$. Gọi $\delta > 0$ là khoảng chênh nhỏ nhất $d_{il} - d_{ic}$ trên mọi $i$ và mọi $l \ne c$, tính cho $M$. Các khoảng chênh liên tục theo các tâm, nên với $\sigma$ nhỏ chúng ít nhất là $\delta / 2$ đối với $M_\sigma$, với cùng các tâm gần nhất. Khi đó mỗi số hạng với $l \ne c$ không vượt quá $\exp(-\delta / (4\sigma^2))$, nên các độ trách nhiệm đối với $M_\sigma$ dần về các hàm chỉ thị của các cụm $C_j$ của $M$. Vì vậy $N_j \to \lvert C_j \rvert > 0$, và $\sum_i \gamma_{ij} x_i \to \sum_{i \in C_j} x_i$. Thương dần về trung bình của $C_j$, chính là tâm thứ $j$ của $L(M)$. Phần 2 suy ra bằng quy nạp theo $t$.
:::

Các giả thiết là cần thiết. Khi có hòa và $M$ cố định, giới hạn của phần 1 chia điểm ấy cho các tâm gần nhất. Ở phần 2 một trường hợp hòa có thể làm giới hạn khác với thuật toán Lloyd cùng quy tắc phá hòa của nó. @fig:gmm-hard cho thấy giới hạn trên dữ liệu mô phỏng, từ cùng một điểm khởi đầu cho mọi $\sigma$.

::: figure fig:gmm-hard {fig=c5-gmm-hard width=0.95}
Dữ liệu mô phỏng: 60 điểm từ $\mathcal{N}((0, 0), I)$ và 60 điểm từ $\mathcal{N}((3, 0), I)$, hạt giống 20261222. EM với $\pi_j = \frac12$ và $\Sigma_j = \sigma^2 I$, lấy hai điểm đầu tiên làm trung bình, với $\sigma = 2$, $0.5$ và $0.1$. Mỗi lần chạy dừng khi không nhãn cứng nào thay đổi, và mỗi điểm được tô đậm nhạt theo độ trách nhiệm của nó. Với $\sigma = 2$ cả 120 điểm có độ trách nhiệm nằm giữa 0.1 và 0.9, với $\sigma = 0.5$ có 7 điểm như vậy, và với $\sigma = 0.1$ không có điểm nào.
:::

Với $\sigma = 0.1$ các cụm cuối cùng chính là các cụm của thuật toán Lloyd từ cùng điểm khởi đầu, thuật toán này dừng sau 6 bước.

Vậy k-means là EM cho các thành phần tròn có cùng kích thước và cùng trọng số, với các độ trách nhiệm được làm tròn thành 0 hoặc 1. Mô hình hỗn hợp Gauss đầy đủ bỏ đi hai giả thiết đầu.

## Cụm mềm của dữ liệu chim cánh cụt

Ta khớp $k = 3$ thành phần Gauss đầy đủ với bốn số đo [[standardized-data|đã chuẩn hóa]] của 342 con chim cánh cụt, lấy lần tốt nhất trong 20 lần chạy. Bảng so sánh các cụm cứng với các loài.

| cụm | trọng số | Adelie | Chinstrap | Gentoo |
| --- | --- | --- | --- | --- |
| 1 | 0.4457 | 149 | 3 | 0 |
| 2 | 0.1946 | 2 | 65 | 0 |
| 3 | 0.3596 | 0 | 0 | 123 |

Hỗn hợp xếp sai 5 con chim (@fig:gmm-penguins), và chỉ số Rand hiệu chỉnh của nó so với các loài là 0.960 (@def:kmc-ari). k-means trên cùng dữ liệu xếp sai 29 con chim, với chỉ số 0.793. Trong một loài, chiều dài mỏ và chiều dài vây cùng tăng, nên các cụm là các ellipsoid nghiêng, và k-means cắt chúng bằng các bức tường phẳng.

::: figure fig:gmm-penguins {fig=c5-gmm-penguins width=0.95}
342 con chim cánh cụt theo chiều dài mỏ và độ sâu mỏ tính bằng mm, với các cụm của hỗn hợp Gauss có $k = 3$ được khớp với bốn số đo đã chuẩn hóa. Mỗi con chim mang ký hiệu của loài mà cụm của nó khớp, như ở Chương 7. Một vòng tròn đánh dấu 5 con chim có cụm không khớp với loài của chúng, và một hình vuông đánh dấu 8 con chim có độ trách nhiệm lớn nhất dưới 0.9. Các ellipse nét đứt là các phân phối đã khớp cho hai số đo của mỏ, tính bằng mm, tại khoảng cách Mahalanobis 2.
:::

Các độ trách nhiệm còn đo mức nghi ngờ: 8 con chim không chắc chắn của @fig:gmm-penguins đều nằm giữa cụm Adelie và cụm Chinstrap.

::: check chk:gmm-hard
1. Trong @eq:gmm-spherical với $k = 2$, một điểm có bình phương khoảng cách 1 đến $\mu_1$ và 3 đến $\mu_2$. Với $\sigma = 1$ thì $\gamma_{i1}$ bằng bao nhiêu?
2. Giả thiết nào của @thm:gmm-hard-limit không còn đúng khi một điểm cách đều hai tâm?
3. Vì sao k-means không thể cho một số đo mức nghi ngờ cho một con chim?
:::
