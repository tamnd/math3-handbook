---
title: "Gần trường hợp lý tưởng"
source: content/C5-data-analysis/09-spectral-clustering/06-spc-perturbation.md
source_hash: "550e72c7"
translator: agent
reviewed_by: ""
---

Các đồ thị thực tế là liên thông, như đồ thị Gauss luôn là vậy. @thm:spc-ideal cần các thành phần, nên nó không áp dụng được. Nhưng khi vài cạnh nhẹ nối các nhóm, đồ thị là một thay đổi nhỏ của một đồ thị có các thành phần. Mục này chặn sự thay đổi của các vectơ riêng bằng định lý sin theta của C3. Ta làm việc với $L$, khi đó phần thay đổi là một ma trận Laplace.

## Các cạnh giữa các nhóm như một nhiễu loạn

Cố định một phân hoạch của $V$ thành các nhóm $A_1, \dots, A_k$. Tách các trọng số thành $W = W_0 + W_1$, trong đó $W_0$ giữ các cạnh bên trong các nhóm và $W_1$ giữ các cạnh giữa chúng. Ma trận Laplace tuyến tính theo các trọng số, nên $L = L_0 + E$, trong đó $L_0$ là ma trận Laplace của $W_0$ và $E$ là ma trận Laplace của $W_1$. Cả hai đều nửa xác định dương. Cho
$$ d_{\mathrm{out}} = \max_i \sum_{j \text{ in another group}} w_{ij} $$
là trọng số lớn nhất mà một đỉnh gửi tới các nhóm khác.

::: theorem thm:spc-perturbation (Các vectơ riêng gần trường hợp lý tưởng) {lean="none: Mathlib có ma trận Laplace của một đồ thị đơn, nhưng không có các góc chính tắc giữa hai không gian con, cũng không có định lý Davis-Kahan"}
Trong bối cảnh này, cho mỗi nhóm liên thông trong $W_0$, và cho $Z$ có các cột $\mathbf{1}_{A_j} / \sqrt{\lvert A_j \rvert}$. Cho $\hat U$ là một ma trận $n \times k$ có các cột trực chuẩn là các vectơ riêng của $L$ ứng với $\lambda_1(L), \dots, \lambda_k(L)$. Khi đó $\lVert E \rVert \le 2 d_{\mathrm{out}}$ và $\lambda_k(L) \le \lVert E \rVert$. Nếu
$$ \delta = \lambda_{k + 1}(L_0) - \lambda_k(L) > 0, $$
thì các góc chính tắc giữa các không gian cột của $Z$ và $\hat U$ thỏa mãn
$$ \lVert \sin \Theta(Z, \hat U) \rVert \le \frac{\lVert E \rVert}{\delta} \le \frac{2 d_{\mathrm{out}}}{\delta} . $$
:::

::: proof
$E$ là ma trận Laplace của đồ thị $W_1$, có bậc lớn nhất là $d_{\mathrm{out}}$. Theo @prop:spc-spectrum-range, các trị riêng của nó nằm trong $[0, 2 d_{\mathrm{out}}]$, nên $\lVert E \rVert \le 2 d_{\mathrm{out}}$.

Mỗi nhóm là một thành phần liên thông của $W_0$. Theo @thm:spc-laplacians, không gian null của $L_0$ có số chiều $k$, cơ sở trực chuẩn của nó là các cột của $Z$, và $\lambda_k(L_0) = 0$. Theo bất đẳng thức Weyl (@cor:man-weyl), $\lambda_k(L) \le \lambda_k(L_0) + \lVert E \rVert = \lVert E \rVert$.

Bây giờ áp dụng @thm:ept-davis-kahan với $A = L_0$, $A + E = L$, $\hat X = \hat U$ và $X_1 = Z$. Các trị riêng của $L$ ứng với $\hat U$ nằm trong $[a, b] = [0, \lambda_k(L)]$. Các trị riêng còn lại của $L_0$ ít nhất bằng $\lambda_{k + 1}(L_0) = b + \delta$, nên chúng nằm ngoài $(a - \delta, b + \delta)$. Định lý cho $\lVert \sin \Theta(Z, \hat U) \rVert \le \lVert E \rVert / \delta$.
:::

Khe $\delta$ so sánh hai thứ. $\lambda_{k + 1}(L_0)$ đo mức độ gắn kết của mỗi nhóm, theo @sec:spc-cheeger. $\lambda_k(L) \le \lVert E \rVert$ đo mức độ các nhóm được nối với nhau mạnh đến đâu. Lại theo Weyl, $\delta \ge \lambda_{k + 1}(L_0) - \lVert E \rVert$. Vậy cận này hữu ích khi các trọng số giữa các nhóm nhỏ so với độ liên thông bên trong các nhóm.

Một góc nhỏ nghĩa là $\hat U$ gần $Z Q$ với một $Q$ trực giao nào đó, theo chuẩn Frobenius (@exr:spc-perturbation-rows). Các hàng của $Z Q$ là các hàng lý tưởng $q_j / \sqrt{\lvert A_j \rvert}$ của @thm:spc-ideal, nên chỉ ít hàng của $\hat U$ có thể nằm xa hàng lý tưởng của chúng. Khi đó k-means trên các hàng tìm ra các nhóm, sai khác vài điểm. Ng, Jordan và Weiss chứng minh một cận kiểu này cho $L_{\mathrm{sym}}$ và các hàng đã co giãn của họ [@ngjordanweiss2002]. Với $L_{\mathrm{sym}}$ lập luận kém gọn hơn, vì các cạnh giữa các nhóm cũng làm thay đổi các bậc trong $D^{-1/2}$.

## Một đường đi từ trường hợp lý tưởng

@fig:spc-perturbation theo dõi ba nhóm mô phỏng của @fig:spc-spectrum khi các cạnh giữa các nhóm lớn dần. Ta lấy đồ thị Gauss với $\sigma = 0.7$, tách theo các nhóm thật, và nhân các trọng số giữa các nhóm với $t$: $W(t) = W_0 + t W_1$. Tại $t = 0$ đồ thị có ba nhóm là các thành phần, với $\lambda_4(L_0) = 1.7174$. Tại $t = 1$ nó là đồ thị Gauss.

::: figure fig:spc-perturbation {fig=c5-spc-perturbation width=0.95}
Sin của góc chính tắc lớn nhất giữa các vectơ chỉ thị của ba nhóm mô phỏng của @fig:spc-spectrum và ba vectơ riêng nhỏ nhất của $L$, với các trọng số $W_0 + t W_1$, cùng cận $\lVert E \rVert / \delta$ của @thm:spc-perturbation. Tại $t = 0.05$ sin bằng $0.0181$ và cận bằng $0.1399$. Cận vượt quá 1 trong khoảng giữa $t = 0.3$ và $t = 0.35$. Tại $t = 1$ sin bằng $0.1572$, còn $\lVert E \rVert = 4.7626$ và $\delta = 1.5488$.
:::

Cận đúng tại mỗi giá trị trong 20 giá trị $t = 0.05, 0.1, \dots, 1$, và nó gấp từ 7.7 đến 19.6 lần sin thật. Tại $t = 1$ bậc giữa các nhóm lớn nhất là $d_{\mathrm{out}} = 4.3203$, nên $2 d_{\mathrm{out}} = 8.6406$ là một cận lỏng cho $\lVert E \rVert = 4.7626$. Khe co lại từ $1.7174$ tại $t = 0$ xuống $1.5488$ tại $t = 1$. Cận dùng hướng xấu nhất của $E$ trên toàn không gian, trong khi chỉ tác động của nó lên $\hat U$ là quan trọng, như số hạng ở giữa của @eq:ept-davis-kahan cho thấy.

Cận này không chặt, nhưng nó cho thấy đúng dáng điệu. Góc tăng theo trọng số giữa các nhóm, và khe của $L_0$ đặt ra thang đo. Tại $t = 1$ góc vẫn nhỏ, và @alg:spc-njw xếp sai một điểm trong 150 điểm, cũng chính là điểm mà k-means xếp sai.

::: check chk:spc-perturbation
1. Vì sao $L = L_0 + E$ với $E$ là ma trận Laplace của $W_1$?
2. $\lambda_{k + 1}(L_0)$ đo cái gì, và vì sao nó phải lớn thì cận mới có ích?
3. Cận tại $t = 1$ vượt quá 1. Khi đó nó nói gì về góc?
:::
