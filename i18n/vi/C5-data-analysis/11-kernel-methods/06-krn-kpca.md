---
title: "Các thành phần chính hạch"
source: content/C5-data-analysis/11-kernel-methods/06-krn-kpca.md
source_hash: "2e532cec"
translator: agent
reviewed_by: ""
---

Chương 3 tìm các thành phần chính của dữ liệu đã quy tâm từ ma trận Gram $X_c X_c^{\mathsf T}$ (@prop:eym-gram-trick). Thủ thuật hạch cho các thành phần chính trong một không gian đặc trưng, không cần nhãn.

## Quy tâm trong không gian đặc trưng

Cho $\varphi$ là một ánh xạ đặc trưng của hạch $k$ vào một không gian tích trong, chẳng hạn $\varphi(x) = k(\cdot, x)$ vào $\mathcal{H}_k$. Cho $\bar\varphi = \frac1n \sum_i \varphi(x_i)$ là đặc trưng trung bình và $\tilde\varphi_i = \varphi(x_i) - \bar\varphi$ là các đặc trưng đã quy tâm. Cho $J = I - \frac1n \mathbf{1} \mathbf{1}^{\mathsf T}$, ma trận quy tâm của Chương 1.

::: definition def:krn-kpca (Các thành phần chính hạch)
Cho $K$ là ma trận Gram của $x_1, \dots, x_n$, và cho $K_c = J K J$. Viết $K_c = \sum_j \mu_j u_j u_j^{\mathsf T}$ với $\mu_1 \ge \mu_2 \ge \dots \ge 0$ và các $u_j$ trực chuẩn. **Phân tích thành phần chính hạch** cho điểm $i$ điểm số $t_{ij} = \sqrt{\mu_j} \, u_{ij}$ trên thành phần $j$, với mỗi $j$ có $\mu_j > 0$.
:::

::: lean def:krn-kpca
:::

::: proposition prop:krn-centring (Các thành phần chính trong không gian đặc trưng)
1. $(K_c)_{il} = \langle \tilde\varphi_i, \tilde\varphi_l \rangle$, nên $K_c$ nửa xác định dương.
2. Với $\mu_j > 0$, đặt $v_j = \mu_j^{-1/2} \sum_i u_{ij} \tilde\varphi_i$. Các $v_j$ trực chuẩn, $\sum_i \langle \tilde\varphi_i, v_j \rangle \tilde\varphi_i = \mu_j v_j$, và $\langle \tilde\varphi_i, v_j \rangle = t_{ij}$.
:::

::: proof
Với phần 1, khai triển $\langle \varphi(x_i) - \bar\varphi, \varphi(x_l) - \bar\varphi \rangle$. Nó bằng $K_{il} - r_i - r_l + r$, với các trung bình hàng $r_i = \frac1n \sum_s K_{is}$ và trung bình $r$ của chúng, và đây chính là phần tử $(J K J)_{il}$. Ma trận Gram của các vectơ là nửa xác định dương theo phần 1 của @prop:krn-closure.

Với phần 2, đặt $T c = \sum_i c_i \tilde\varphi_i$ với $c \in \mathbb{R}^n$, và cho $T^{\mathsf T} v$ là vectơ có các phần tử $\langle \tilde\varphi_i, v \rangle$. Phần 1 nói rằng $T^{\mathsf T} T = K_c$, và $v_j = \mu_j^{-1/2} T u_j$. Khi đó $\langle v_j, v_l \rangle = (\mu_j \mu_l)^{-1/2} u_j^{\mathsf T} K_c u_l$, bằng 1 nếu $j = l$ và bằng 0 trong các trường hợp còn lại. Tiếp theo, $T^{\mathsf T} v_j = \mu_j^{-1/2} K_c u_j = \sqrt{\mu_j} \, u_j$, chính là vectơ các điểm số. Cuối cùng $\sum_i \langle \tilde\varphi_i, v_j \rangle \tilde\varphi_i = T T^{\mathsf T} v_j = \sqrt{\mu_j} \, T u_j = \mu_j v_j$.
:::

::: lean prop:krn-centring
:::

Vậy $v_j$ là một vectơ riêng của ánh xạ $v \mapsto \sum_i \langle \tilde\varphi_i, v \rangle \tilde\varphi_i$, ánh xạ này bằng $n$ lần hiệp phương sai của các đặc trưng đã quy tâm, ứng với trị riêng $\mu_j$. Đây là phân tích thành phần chính trong không gian đặc trưng, như trong @alg:eym-pca, được tính mà không cần đến các đặc trưng. Tổng các phương sai là $\operatorname{tr} K_c / n$, và thành phần $j$ giải thích tỉ lệ $\mu_j / \operatorname{tr} K_c$. Một điểm mới $x$ nhận điểm số $\langle \varphi(x) - \bar\varphi, v_j \rangle$, một tổ hợp của các số $k(x, x_i)$.

::: algorithm alg:krn-kpca (Các thành phần chính hạch)
Đầu vào: ma trận Gram $K$, số thành phần $q$.
1. $r_i \leftarrow \frac1n \sum_l K_{il}$, $\; r \leftarrow \frac1n \sum_i r_i$, $\; (K_c)_{il} \leftarrow K_{il} - r_i - r_l + r$
2. $(\mu_j, u_j) \leftarrow$ $q$ cặp trị riêng và vectơ riêng lớn nhất của $K_c$, mỗi $u_j$ được chọn sao cho phần tử có giá trị tuyệt đối lớn nhất của nó dương
3. trả về $\mu_1, \dots, \mu_q$ và các điểm số $t_{ij} = \sqrt{\mu_j} \, u_{ij}$
:::

Hàm `KPCA` của gói `kernel` làm theo thuật toán này, với bộ giải trị riêng Jacobi của Chương 1.

## Các vành được trải ra

@fig:krn-kpca áp dụng thuật toán cho 300 điểm của các vành mà không dùng nhãn của chúng. Với hạch Gauss độ rộng 1, các trị riêng lớn nhất là $\mu_1 = 41.64$, $\mu_2 = 34.55$ và $\mu_3 = 28.66$, và thành phần thứ nhất giải thích 16.7 phần trăm của $\operatorname{tr} K_c$. Điểm số thứ nhất nằm trong $[0.036, 0.588]$ trên vành trong và trong $[-0.441, -0.279]$ trên vành ngoài. Vậy dấu của một điểm số tách được các vành, điều mà các thành phần chính thông thường không làm được: chúng chỉ là một phép quay của mặt phẳng. Với độ rộng 3, hạch nhìn các vành ở một thang đo thô hơn, và hai điểm số đầu tiên lại vẽ chúng thành hai đường tròn.

::: figure fig:krn-kpca {fig=c5-krn-kpca width=0.95}
300 điểm của các vành mô phỏng trên hai thành phần chính hạch đầu tiên của chúng, với vành trong là các chấm đặc và vành ngoài là các chấm rỗng. Không dùng đến các nhãn. (a) Hạch Gauss độ rộng 1: thành phần thứ nhất dương trên toàn bộ vành trong và âm trên toàn bộ vành ngoài, vành ngoài tạo thành một vòng mảnh. (b) Độ rộng 3: vành ngoài tạo thành một đường tròn lớn và vành trong tạo thành một đường tròn nhỏ bên trong nó.
:::

Một tổ hợp của các đặc trưng không nhất thiết là đặc trưng của một điểm nào. Việc tìm một điểm $z$ có $\varphi(z)$ gần tổ hợp đó là bài toán tiền ảnh, bài toán này nảy sinh khi dùng các thành phần chính hạch để khử nhiễu.

::: check chk:krn-kpca
1. Chứng minh rằng $K_c \mathbf{1} = 0$. Điều này nói gì về trung bình của các điểm số của mỗi thành phần?
2. Với hạch tuyến tính, các thành phần chính hạch so với các thành phần chính của Chương 3 thì thế nào?
3. Hai trị riêng đầu tiên với độ rộng 1 là 41.64 và 34.55. Chúng cùng nhau giải thích tỉ lệ bao nhiêu của $\operatorname{tr} K_c$, nếu trị riêng thứ nhất giải thích 16.7 phần trăm?
:::
