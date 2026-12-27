---
title: Tương đương phổ và chia tỉ lệ đường chéo
source: content/C3-numerical-linear-algebra/13-preconditioning/03-pcd-equivalence.md
source_hash: "bb3e6237"
translator: agent
reviewed_by: ""
---

Để chặn $\kappa(M^{-1} A)$, ta hiếm khi tính các trị riêng. Thay vào đó ta so sánh các dạng toàn phương, vì chúng là các tổng theo các cạnh hoặc các phần tử của một lưới và có thể được chặn từng số hạng một.

## Tương đương phổ

::: definition def:pcd-spectral-equivalence (Tương đương phổ)
Cho $A$ và $M$ đối xứng xác định dương cấp $n$. Chúng **tương đương phổ** với các hằng số $0 < c_1 \le c_2$ nếu
$$ c_1 \, x^{\mathsf T} M x \le x^{\mathsf T} A x \le c_2 \, x^{\mathsf T} M x \quad \text{for all } x \in \mathbb{R}^{n} . $$ {#eq:pcd-equivalence}
:::

::: lean def:pcd-spectral-equivalence
:::

Với một cặp đơn lẻ, luôn tồn tại một số hằng số như vậy. Định nghĩa có ý nghĩa thật sự với một họ $A_h$, $M_h$ đánh chỉ số theo bước lưới, khi $c_1$ và $c_2$ không phụ thuộc vào $h$.

::: theorem thm:pcd-equivalence (Tương đương chặn số điều kiện)
Nếu $A$ và $M$ thỏa mãn @eq:pcd-equivalence thì mọi trị riêng của $M^{-1} A$ nằm trong $[c_1, c_2]$, và $\kappa(M^{-1} A) \le c_2 / c_1$. Các hằng số tốt nhất là $c_1 = \lambda_{\min}(M^{-1} A)$ và $c_2 = \lambda_{\max}(M^{-1} A)$.
:::

::: proof
Phân tích $M = C C^{\mathsf T}$ và đặt $\hat{A} = C^{-1} A C^{-\mathsf T}$, ma trận này đồng dạng với $M^{-1} A$. Với $x \ne 0$, cho $y = C^{\mathsf T} x$. Khi đó
$$ \frac{x^{\mathsf T} A x}{x^{\mathsf T} M x} = \frac{y^{\mathsf T} \hat{A} y}{y^{\mathsf T} y} , $$
và $y$ chạy qua mọi vectơ khác không khi $x$ chạy qua mọi vectơ khác không. Thương Rayleigh của ma trận đối xứng $\hat{A}$ đạt giá trị nhỏ nhất $\lambda_{\min}(\hat{A})$ và giá trị lớn nhất $\lambda_{\max}(\hat{A})$ tại các vectơ riêng. Vậy @eq:pcd-equivalence đúng khi và chỉ khi $c_1 \le \lambda_{\min}(\hat{A})$ và $\lambda_{\max}(\hat{A}) \le c_2$.
:::

::: lean thm:pcd-equivalence
:::

Ví dụ: cho $A$ là $h^{2}$ nhân với ma trận 5 điểm của $-\nabla \cdot (a \nabla u)$ với $a_{\min} \le a(x, y) \le a_{\max}$, trong đó $a$ được lấy tại trung điểm của mỗi cạnh. Khi đó $x^{\mathsf T} A x$ là tổng của các số hạng $a_e (x_i - x_j)^{2}$ theo các cạnh $e$, cộng với các số hạng biên $a_e x_i^{2}$. Với $M$ là ma trận ứng với $a = 1$, mọi số hạng so sánh được với nhau, và $\kappa(M^{-1} A) \le a_{\max} / a_{\min}$ với mọi $h$. Khi đó một bộ giải nhanh cho toán tử Laplace là một bộ tiền điều kiện cho mọi $A$ như vậy.

Phản ví dụ: các phân tích không đầy đủ của @sec:pcd-incomplete không tương đương phổ với $A$ đều theo $h$. $\kappa$ của chúng tăng khi $h$ giảm (@fig:pcd-kappa-h). Phương pháp đa lưới cho các hằng số đều, và C10 Phương trình đạo hàm riêng số xây dựng nó.

## Chia tỉ lệ đường chéo

Bộ tiền điều kiện rẻ nhất là một ma trận đường chéo $M = D$. Với PCG, $D^{-1/2} A D^{-1/2}$ đóng vai trò của $\hat{A}$. Khi $D = \operatorname{diag}(A)$, đây là phép chia tỉ lệ Jacobi, và nó cho một ma trận có đường chéo bằng 1. Trên bài toán mẫu nó không thay đổi gì, vì đường chéo là hằng (@pit:itm-jacobi-constant). Trên một ma trận bị chia tỉ lệ tồi, nó có thể thay đổi tất cả. Van der Sluis đã chứng minh rằng không có ma trận đường chéo nào khác làm tốt hơn nhiều [@vandersluis1969].

::: theorem thm:pcd-van-der-sluis (Van der Sluis) {lean="none: chứng minh chặn các giá trị riêng cực biên của ma trận đã co giãn bởi số phần tử khác không trong một hàng, và Mathlib không có đặc trưng minimax của các giá trị riêng"}
Cho $A$ đối xứng xác định dương với nhiều nhất $q$ phần tử khác không trên mỗi hàng, và $D = \operatorname{diag}(A)$. Khi đó
$$ \kappa ( D^{-1/2} A D^{-1/2} ) \le q \min_{E} \kappa ( E A E ) , $$ {#eq:pcd-van-der-sluis}
trong đó $E$ chạy qua các ma trận đường chéo dương.
:::

::: proof
Cho $\hat{A} = D^{-1/2} A D^{-1/2}$, nên $\hat{a}_{ii} = 1$. Các ma trận con chính $2 \times 2$ của nó xác định dương, nên $\hat{a}_{ij}^{2} < \hat{a}_{ii} \hat{a}_{jj} = 1$ với $i \ne j$. Một hàng có nhiều nhất $q$ phần tử khác không, mỗi phần tử có độ lớn nhiều nhất 1. Vậy $\lambda_{\max}(\hat{A}) \le \lVert \hat{A} \rVert_\infty \le q$.

Cố định một ma trận đường chéo dương $E$ và cho $B = E A E$. Khi đó $\hat{A} = F B F$ với $F = D^{-1/2} E^{-1}$, và $f_{ii} = b_{ii}^{-1/2}$ vì $b_{ii} = e_{ii}^{2} a_{ii}$. Với $x \ne 0$,
$$ \frac{x^{\mathsf T} \hat{A} x}{x^{\mathsf T} x} = \frac{(F x)^{\mathsf T} B (F x)}{(F x)^{\mathsf T} (F x)} \cdot \frac{\lVert F x \rVert^{2}}{\lVert x \rVert^{2}} \ge \lambda_{\min}(B) \min_i f_{ii}^{2} = \frac{\lambda_{\min}(B)}{\max_i b_{ii}} . $$
Vì $b_{ii} = e_i^{\mathsf T} B e_i \le \lambda_{\max}(B)$, điều này cho $\lambda_{\min}(\hat{A}) \ge 1 / \kappa(B)$. Gộp lại, $\kappa(\hat{A}) \le q \kappa(B)$, và $E$ là tùy ý.
:::

Với ma trận 5 điểm, $q = 5$, nên phép chia tỉ lệ Jacobi kém phép chia tỉ lệ đường chéo tốt nhất không quá 5 lần. Thực ra phép chia tỉ lệ Jacobi khử hoàn toàn mọi phép chia tỉ lệ đường chéo. Nếu $A = S T S$ với $S$ đường chéo và dương, thì $D^{-1/2} A D^{-1/2} = D_T^{-1/2} T D_T^{-1/2}$ với $D_T = \operatorname{diag}(T)$. @fig:pcd-scaling cho thấy điều này với $T = \operatorname{tridiag}(-1, 2.5, -1)$ cấp 50 và $S = \operatorname{diag}(10^{s i / 49})$ với $i = 0, \dots, 49$.

::: figure fig:pcd-scaling {fig=c3-pcd-scaling width=0.85}
Số điều kiện của $S T S$ theo độ phân bậc $s$, trước và sau phép chia tỉ lệ Jacobi. Trước, nó là 8.92, 457.0, $3.42 \times 10^{4}$, $2.81 \times 10^{6}$ và $2.42 \times 10^{8}$ với $s = 0, \dots, 4$. Sau, nó là 8.9247 với mọi $s$.
:::

::: pitfall pit:pcd-scaling-not-enough
Một $\kappa$ nhỏ sau khi chia tỉ lệ không có nghĩa là bài toán có điều kiện tốt. Hệ đã chia tỉ lệ vẫn có thể khó khi điều kiện tồi đến từ toán tử, như với bài toán mẫu, có đường chéo vốn đã là hằng. Phép chia tỉ lệ đường chéo loại bỏ các đơn vị đo tồi, không loại bỏ hình học tồi.
:::

::: check chk:pcd-equivalence
1. Nếu $0.5 \, x^{\mathsf T} M x \le x^{\mathsf T} A x \le 4 \, x^{\mathsf T} M x$, ta suy ra được cận nào cho $\kappa(M^{-1} A)$?
2. Vì sao mọi phần tử ngoài đường chéo của $D^{-1/2} A D^{-1/2}$ có giá trị tuyệt đối nhỏ hơn 1?
3. Vì sao phép chia tỉ lệ Jacobi trả về cùng một ma trận cho $T$ và cho $S T S$?
:::
