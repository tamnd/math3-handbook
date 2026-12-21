---
title: "SVD ngẫu nhiên và láng giềng gần nhất"
source: content/C5-data-analysis/10-random-projections/07-jll-randomized.md
source_hash: "44dd0e4c"
translator: agent
reviewed_by: ""
---

Phép chiếu ngẫu nhiên nằm bên trong SVD ngẫu nhiên của C3 và bên trong các phép tìm kiếm nhanh láng giềng gần nhất. Một phần Liên kết về martingale khép lại mục này.

## Bộ tìm ảnh như một phép chiếu ngẫu nhiên

Trong mục này, như trong C3, $A$ là một ma trận $m \times n$, $k$ là hạng đích và $p$ là lượng lấy mẫu dư. Các dòng 1 và 2 của @alg:svdc-randomized rút một ma trận $\Omega$ cỡ $n \times \ell$ có các phần tử độc lập theo phân phối chuẩn tắc, trong đó $\ell = k + p$, và lấy một cơ sở trực chuẩn $Q$ của các cột của $A \Omega$. Hàng $i$ của $A\Omega$ là $a_i^{\mathsf T} \Omega = (\Omega^{\mathsf T} a_i)^{\mathsf T}$, trong đó $a_i^{\mathsf T}$ là hàng $i$ của $A$. Vậy các hàng của $A \Omega$ là các hàng của $A$ sau một phép chiếu ngẫu nhiên Gauss vào $\mathbb{R}^\ell$, không có thừa số $1/\sqrt{\ell}$.

Vì sao dữ liệu sau phép chiếu giữ được phần dẫn đầu của $A$? Cho $A = U \Sigma V^{\mathsf T}$ là một SVD, và cho $V_1$ chứa $k$ vectơ kỳ dị phải đầu tiên và $V_2$ chứa các vectơ còn lại. Khi đó
$$ A \Omega = U_1 \Sigma_1 \Omega_1 + U_2 \Sigma_2 \Omega_2 , \qquad \Omega_1 = V_1^{\mathsf T} \Omega , \quad \Omega_2 = V_2^{\mathsf T} \Omega . $$
Ma trận $\Omega_1$ cỡ $k \times \ell$ là ma trận Gauss, như $GU$ trong @sec:jll-subspace. Số hạng thứ nhất sinh ra $k$ vectơ kỳ dị trái dẫn đầu, và số hạng thứ hai làm nhiễu nó ít khi giá trị kỳ dị nhỏ nhất của $\Omega_1$ không nhỏ. Theo định lý Gordon, trung bình của giá trị này ít nhất là $\sqrt{\ell} - \sqrt{k}$, số này dương khi $p > 0$. N. Halko, P. Martinsson và J. Tropp biến điều này thành cận @eq:svdc-hmt của @prop:svdc-randomized [@halko2011].

@fig:jll-randomized kiểm tra cận này trên các ảnh bitmap đã quy tâm, một ma trận $1797 \times 1024$, với $k = 10$. Sai số nhỏ nhất của hạng 10 là $343.4$ theo @thm:eym-mirsky-approximation.

::: figure fig:jll-randomized {fig=c5-jll-randomized width=1}
Bộ tìm ảnh ngẫu nhiên của C3 trên các ảnh bitmap đã quy tâm, với $k = 10$ và $p$ từ 0 đến 20, với 20 ma trận Gauss $\Omega$ (hạt giống 15). Một chấm là sai số $\lVert A - QQ^{\mathsf T} A \rVert_F$ chia cho sai số nhỏ nhất 343.4, và đường liền là trung bình của 20 tỉ số. Đường cong nét đứt là cận $(1 + k/(p - 1))^{1/2}$ của @prop:svdc-randomized.
:::

Tại $p = 10$ tỉ số trung bình là 1.109, so với cận 1.453. Các chấm của 20 lần rút nằm gần trung bình của chúng.

## Láng giềng gần nhất

Phân loại theo láng giềng gần nhất, ở Chương 5, so sánh một điểm với mọi điểm đã lưu. Một phép chiếu ngẫu nhiên làm mỗi phép so sánh tốn $k$ thay vì $d$, và láng giềng mà nó tìm ra gần như là láng giềng gần nhất. Cho $x_j$ là điểm gần $x_i$ nhất, và cho $x_{j'}$ là điểm có ảnh gần $f(x_i)$ nhất. Khi đó
$$ (1 - \varepsilon) \lVert x_i - x_{j'} \rVert^2 \le \lVert f(x_i) - f(x_{j'}) \rVert^2 \le \lVert f(x_i) - f(x_j) \rVert^2 \le (1 + \varepsilon) \lVert x_i - x_j \rVert^2 . $$
Vậy $\lVert x_i - x_{j'} \rVert^2 \le \frac{1 + \varepsilon}{1 - \varepsilon} \lVert x_i - x_j \rVert^2$. Đây lại là chuỗi bất đẳng thức của @thm:jll-sketch. P. Indyk và R. Motwani đã xây dựng phép tìm kiếm láng giềng gần nhất xấp xỉ của họ trên ý tưởng này [@indyk1998].

Cận này nói về khoảng cách, không nói về thứ hạng. @alg:jll-knn-recall đo tỉ lệ của 10 láng giềng gần nhất sau phép chiếu nằm trong số 10 láng giềng gần nhất thật sự, với các trường hợp hòa được quyết định bằng bình phương khoảng cách thật.

::: algorithm alg:jll-knn-recall (Độ thu hồi của các láng giềng gần nhất)
1. với $i = 1, \dots, n$: $\tau_i \leftarrow$ số nhỏ thứ 10 trong các $\lVert x_i - x_j \rVert^2$ với $j \ne i$
2. chiếu các điểm thành $z_1, \dots, z_n$
3. $h \leftarrow 0$
4. với $i = 1, \dots, n$:
5. | $N_i \leftarrow$ 10 chỉ số $j \ne i$ có $\lVert z_i - z_j \rVert^2$ nhỏ nhất
6. | $h \leftarrow h +$ số các $j \in N_i$ có $\lVert x_i - x_j \rVert^2 \le \tau_i$
7. trả về độ thu hồi $h / (10 n)$
:::

Hàm `Recall` của `examples/C5/sketch/pairs.go` làm theo các bước này. @fig:jll-neighbours cho thấy độ thu hồi trên các ảnh bitmap.

::: figure fig:jll-neighbours {fig=c5-jll-neighbours width=1}
Độ thu hồi của 10 láng giềng gần nhất của các ảnh bitmap theo $k$. Đường liền dùng các điểm thành phần chính trên $k$ hướng chính đầu tiên, và đường nét đứt dùng $k$ hàng đầu của ma trận Gauss của @fig:jll-distortion.
:::

Ánh xạ Gauss thu hồi được các tỉ lệ 0.504, 0.732 và 0.827 của các láng giềng tại $k = 40$, 160 và 400, còn các điểm thành phần chính thu hồi được 0.859, 0.941 và 0.988. Ngay cả tại $k = 400$ độ méo là 0.347, thường lớn hơn các chênh lệch tương đối giữa khoảng cách của 10 láng giềng gần nhất.

## Liên kết: martingale có bước bị chặn {#sec:jll-link-p3 link=P3}

Mọi cận đuôi của chương này đều dựa trên tính độc lập. P3 Lý thuyết xác suất chứng minh một cận trong đó các số hạng không cần độc lập. Các mục sau của tập này không phụ thuộc vào mục này.

Cho $M_0, M_1, \dots, M_n$ là một martingale: mỗi bước $D_i = M_i - M_{i-1}$ có trung bình có điều kiện bằng 0 khi biết $M_0, \dots, M_{i-1}$. Cho $\lvert D_i \rvert \le c_i$. Bất đẳng thức Azuma và Hoeffding nói rằng
$$ P(\lvert M_n - M_0 \rvert \ge s) \le 2 \exp\Big( -\frac{s^2}{2 \sum_i c_i^2} \Big) . $$
Chứng minh là chứng minh của @thm:jll-subgaussian-sum, từng bước một. Khi biết quá khứ, bổ đề Hoeffding chặn hàm sinh mômen có điều kiện của $D_i$ bởi $e^{c_i^2 t^2/2}$, và kỳ vọng có điều kiện thay cho quy tắc tích.

::: check chk:jll-randomized
1. Vì sao các hàng của $A\Omega$ là một phép chiếu ngẫu nhiên của các hàng của $A$?
2. Trong cận cho láng giềng gần nhất, bước nào dùng việc $x_{j'}$ là điểm gần nhất trong không gian sau phép chiếu?
3. Vì sao @alg:jll-knn-recall đếm một láng giềng theo bình phương khoảng cách thật của nó chứ không theo chỉ số của nó?
:::
