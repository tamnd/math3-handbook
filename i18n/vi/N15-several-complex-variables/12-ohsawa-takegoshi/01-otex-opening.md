---
title: "Từ một siêu phẳng, kèm theo một cận"
source: content/N15-several-complex-variables/12-ohsawa-takegoshi/01-otex-opening.md
source_hash: "01715996"
translator: agent
reviewed_by: ""
---

Trong Mục 6.6 ta đã thác triển một hàm chỉnh hình từ một mặt cắt $\Omega' = \Omega \cap \{ z_n = 0 \}$ của một miền giả lồi lên toàn bộ $\Omega$. Chứng minh ở đó không nói gì về độ lớn của thác triển. Trong chương này ta muốn có một cận.

*Câu hỏi.* Cho $f \in A^2(\Omega')$. Có hay không một thác triển $F \in \mathcal{O}(\Omega)$ thỏa mãn
$$ \int_\Omega \lvert F \rvert^2 \, d\lambda \le C \int_{\Omega'} \lvert f \rvert^2 \, d\lambda , $$ {#eq:otex-question}
và số $C$ phụ thuộc vào những dữ liệu nào? Ở vế trái, $\lambda$ là độ đo Lebesgue của $\mathbb{C}^n$. Ở vế phải, đó là độ đo Lebesgue của $\mathbb{C}^{n-1}$, đối với các tọa độ $z' = (z_1, \ldots, z_{n-1})$.

::: example ex:otex-product (Một tích)
Cho $\Omega = \Omega' \times D$ với các miền bị chặn $\Omega' \subset \mathbb{C}^{n-1}$ và $D \subset \mathbb{C}$, trong đó $0 \in D$. Thác triển không phụ thuộc vào $z_n$, tức là $F(z', z_n) = f(z')$, thỏa mãn @eq:otex-question với $C = \lambda(D)$. Đây không nhất thiết là thác triển tốt nhất: với đĩa $D$ có tâm $\frac12$ và bán kính 1, ta tìm được $C = \frac{9}{16} \pi$ trong @exr:otex-capacity-disc.

Bây giờ cho $D = D(0, R)$. Khi đó, với $f \ne 0$, không có số $C < \pi R^2$ nào dùng được. Thật vậy, cho $F$ là một thác triển có tích phân hữu hạn. Với hầu hết mọi $z'$, hàm $F(z', \cdot)$ thuộc $A^2(D)$, và @prop:hsev-mean cùng với bất đẳng thức Cauchy-Schwarz cho ta
$$ \lvert f(z') \rvert^2 = \lvert F(z', 0) \rvert^2 \le \frac{1}{\pi R^2} \int_D \lvert F(z', z_n) \rvert^2 \, d\lambda(z_n) . $$
Lấy tích phân theo $z'$, ta được $\int_\Omega \lvert F \rvert^2 \ge \pi R^2 \int_{\Omega'} \lvert f \rvert^2$.
:::

Vậy đối với các tập $\Omega \subseteq \mathbb{C}^{n-1} \times D(0, R)$, điều tốt nhất mà ta có thể mong đợi là $C = \pi R^2$. Năm 1987, Ohsawa và Takegoshi chứng minh rằng với $\Omega$ bị chặn, có một số hữu hạn $C$ dùng được, và số này chỉ phụ thuộc vào $n$ và đường kính của $\Omega$ [@ohsawatakegoshi1987]. Hơn nữa, định lý của hai ông cho phép một trọng $e^{-\varphi}$ ở cả hai vế với hàm đa điều hòa dưới $\varphi$ bất kỳ, và $C$ không phụ thuộc vào $\varphi$. Năm 2013, Błocki chứng minh rằng có thể lấy $C = \pi R^2$ [@blocki2013].

Ta chứng minh kết quả này trong các Mục 12.2 đến 12.5. Công cụ là định lý Hörmander, được dùng với một trọng thứ hai. Phần còn lại của chương là các ứng dụng. Mục 12.6 có một đánh giá dưới cho nhân Bergman, và Mục 12.7 có định lý Siu. Mục 12.8 nói về các iđêan nhân tử, và Mục 12.9 nói về các miền thay đổi theo một tham số. Các ứng dụng này có được là nhờ ta được tự do chọn $\varphi$.

::: check chk:otex-opening
1. Cho $\Omega = \Omega' \times D$ với $D = \{ 0 < \lvert z_n - 1 \rvert < 2 \}$. Hãy so sánh thác triển không phụ thuộc vào $z_n$ với thác triển $f(z') \, g(z_n)$, trong đó $g \in A^2(D)$ và $g(0) = 1$. Số $C$ nhỏ nhất có thể là bao nhiêu?
2. Vì sao một cận có dạng @eq:otex-question không thể đúng đối với $\Omega = \Omega' \times \mathbb{C}$?
:::
