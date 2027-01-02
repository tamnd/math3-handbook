---
title: Các ánh xạ dương và dương hoàn toàn
source: content/A17-matrix-analysis/07-psd-matrices/08-psdm-maps.md
source_hash: "b2664915"
translator: agent
reviewed_by: ""
---

Ánh xạ $X \mapsto V^*XV$ biến các ma trận nửa xác định dương thành các ma trận nửa xác định dương, và phép chuyển vị $X \mapsto X^{\mathsf T}$ cũng vậy. Mục này nghiên cứu mọi ánh xạ tuyến tính có tính chất này. Một điều bất ngờ đến cùng với các ma trận khối: phép chuyển vị từng khối có thể phá hủy tính dương. Các ánh xạ vượt qua phép thử này có một dạng đơn giản, và một ma trận quyết định một ánh xạ có dạng đó hay không.

## Ánh xạ dương

::: definition def:psdm-positive-map (Các ánh xạ dương và dương hoàn toàn) {lean="none: Mathlib có các ánh xạ tuyến tính dương và các ánh xạ dương hoàn toàn của C*-đại số, và chúng tôi không gắn định nghĩa này với chúng"}
Cho $\Psi : M_n \to M_m$ là một ánh xạ tuyến tính.

1. $\Psi$ là dương khi $\Psi(A) \succeq 0$ với mọi $A \succeq 0$ trong $M_n$. Khi đó ta gọi $\Psi$ là một **ánh xạ tuyến tính dương**. Nó bảo toàn đơn vị khi $\Psi(I_n) = I_m$.
2. Với $k \ge 1$, ta viết một ma trận của $M_{kn}$ thành một ma trận khối $[X_{ij}]$ cỡ $k \times k$ với các khối $X_{ij} \in M_n$. Ánh xạ $\Psi$ là $k$-dương khi ánh xạ $[X_{ij}] \mapsto [\Psi(X_{ij})]$ từ $M_{kn}$ vào $M_{km}$ là dương.
3. $\Psi$ là dương hoàn toàn khi nó là $k$-dương với mọi $k \ge 1$. Khi đó ta gọi $\Psi$ là một **ánh xạ dương hoàn toàn**.
:::

Ánh xạ $[X_{ij}] \mapsto [\Psi(X_{ij})]$ thường được viết là $\mathrm{id}_k \otimes \Psi$. Một ánh xạ $1$-dương là một ánh xạ dương. Một ánh xạ $k$-dương là $j$-dương với $j < k$, vì một ma trận nửa xác định dương $X \in M_{jn}$ cho ma trận nửa xác định dương $X \oplus 0$ trong $M_{kn}$.

Một ánh xạ dương biến các ma trận Hermite thành các ma trận Hermite. Thật vậy, một ma trận Hermite $H = \sum_i \lambda_iu_iu_i^*$ là hiệu $P - N$ của các ma trận nửa xác định dương $P = \sum_{\lambda_i > 0} \lambda_iu_iu_i^*$ và $N = \sum_{\lambda_i < 0} (-\lambda_i)u_iu_i^*$. Vậy $\Psi(H) = \Psi(P) - \Psi(N)$ là ma trận Hermite. Viết $X = H + iK$ với $H$ và $K$ Hermite, ta cũng được $\Psi(X^*) = \Psi(X)^*$.

::: example ex:psdm-maps (Bốn ánh xạ)
1. Với $V \in M_{n, m}$, ánh xạ $\Psi(X) = V^*XV$ là dương hoàn toàn. Với một ma trận khối, $[V^*X_{ij}V] = W^*[X_{ij}]W$ với ma trận đường chéo khối $W = I_k \otimes V = V \oplus \dots \oplus V$, và @lem:psdm-basics áp dụng được.
2. Vết $\operatorname{tr} : M_n \to M_1$ là dương hoàn toàn, vì $\operatorname{tr} X = \sum_l e_l^*Xe_l$ là một tổng các ánh xạ như trong ý 1.
3. Phép nén $X \mapsto X[S]$ về một ma trận con chính là ánh xạ của ý 1, trong đó $V$ có các cột $e_i$ với $i \in S$.
4. Phép chuyển vị $\Psi(X) = X^{\mathsf T}$ trên $M_n$ là dương. Với $A \succeq 0$, ma trận $A^{\mathsf T} = \bar A$ là ma trận Hermite, và $x^*\bar Ax = \overline{\bar x^*A\bar x} \ge 0$. Với $n \ge 2$ nó không $2$-dương. Với $n = 2$, lấy ma trận $vv^{\mathsf T} \succeq 0$ với $v = (1, 0, 0, 1)$, và chuyển vị từng khối $2 \times 2$ của nó:
$$ \begin{pmatrix} 1 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 1 & 0 & 0 & 1 \end{pmatrix} \longmapsto \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix} . $$
Ma trận thứ hai biến $(0, 1, -1, 0)$ thành $(0, -1, 1, 0)$, nên nó có trị riêng $-1$. @ex:psdm-transpose-choi ở dưới xét mọi $n \ge 2$.
:::

## Bất đẳng thức Kadison

Với các số, $(\sum_i p_i\lambda_i)^2 \le \sum_i p_i\lambda_i^2$ khi $p_i \ge 0$ và $\sum_i p_i = 1$. Một ánh xạ dương bảo toàn đơn vị hoạt động giống như một trung bình như vậy.

::: theorem thm:psdm-kadison (Bất đẳng thức Kadison) {lean="none: Mathlib không có bất đẳng thức này"}
Cho $\Psi : M_n \to M_m$ là dương và bảo toàn đơn vị.

1. Với mọi $A \in H_n$, $\Psi(A)^2 \preceq \Psi(A^2)$.
2. Với mọi $A \succ 0$, $\Psi(A) \succ 0$ và $\Psi(A)^{-1} \preceq \Psi(A^{-1})$.
:::

::: proof
Viết $A = \sum_i \lambda_iP_i$, trong đó các $\lambda_i$ là các trị riêng đôi một khác nhau và các $P_i$ là các phép chiếu trực giao lên các không gian riêng. Khi đó $\sum_i P_i = I$, và $f(A) = \sum_i f(\lambda_i)P_i$ với mọi hàm $f$ trên các trị riêng. Đặt $Q_i = \Psi(P_i)$. Khi đó $Q_i \succeq 0$ và $\sum_i Q_i = \Psi(I) = I$. Tích Kronecker của hai ma trận nửa xác định dương $X$ và $Y$ là nửa xác định dương, vì $X \otimes Y = (X^{1/2} \otimes Y^{1/2})^2$ với một thừa số Hermite theo @prop:tp-kronecker-rules.

Phần 1. Ma trận $\begin{pmatrix} \lambda^2 & \lambda \\ \lambda & 1 \end{pmatrix} = vv^{\mathsf T}$ với $v = (\lambda, 1)$ là nửa xác định dương. Theo @def:tp-kronecker,
$$ \sum_i \begin{pmatrix} \lambda_i^2 & \lambda_i \\ \lambda_i & 1 \end{pmatrix} \otimes Q_i = \begin{pmatrix} \Psi(A^2) & \Psi(A) \\ \Psi(A) & I \end{pmatrix} , $$
và vế trái là nửa xác định dương. Phần 1 của @thm:psdm-block với khối góc $I$ cho $\Psi(A^2) \succeq \Psi(A)^2$.

Phần 2. Theo @prop:psdm-cone, $A - \lambda_n(A)I \succeq 0$, nên $\Psi(A) \succeq \lambda_n(A)\Psi(I) = \lambda_n(A)I$, và $\lambda_n(A) > 0$. Vậy $\Psi(A) \succ 0$. Ma trận $\begin{pmatrix} \lambda^{-1} & 1 \\ 1 & \lambda \end{pmatrix} = vv^{\mathsf T}$ với $v = (\lambda^{-1/2}, \lambda^{1/2})$ là nửa xác định dương với $\lambda > 0$. Như trong phần 1,
$$ \sum_i \begin{pmatrix} \lambda_i^{-1} & 1 \\ 1 & \lambda_i \end{pmatrix} \otimes Q_i = \begin{pmatrix} \Psi(A^{-1}) & I \\ I & \Psi(A) \end{pmatrix} \succeq 0 . $$
Khối góc $\Psi(A)$ là xác định dương, và phần 1 của @thm:psdm-block cho $\Psi(A^{-1}) \succeq \Psi(A)^{-1}$.
:::

Với phép nén $\Psi(X) = X[\{1\}] = x_{11}$ và $A = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, phần 1 là $0 \le (A^2)_{11} = 1$. Với phép chuyển vị, hai vế của phần 1 bằng nhau, vì $(A^{\mathsf T})^2 = (A^2)^{\mathsf T}$.

## Ma trận Choi

Cho $E_{ij} \in M_n$ có phần tử $1$ ở vị trí $(i, j)$ và các số 0 ở mọi chỗ khác.

::: definition def:psdm-choi-matrix (Ma trận Choi) {lean="none: Mathlib không có ma trận Choi"}
**Ma trận Choi** của một ánh xạ tuyến tính $\Psi : M_n \to M_m$ là ma trận khối
$$ C_\Psi = [\Psi(E_{ij})]_{i, j = 1}^n \in M_{nm} , $$ {#eq:psdm-choi}
với $n \times n$ khối cỡ $m \times m$.
:::

Ma trận Choi xác định $\Psi$, vì các $E_{ij}$ tạo thành một cơ sở của $M_n$. Ngược lại, mỗi ma trận trong $M_{nm}$ là ma trận Choi của đúng một ánh xạ tuyến tính. Theo ký hiệu của tích Kronecker, $C_\Psi = \sum_{i, j} E_{ij} \otimes \Psi(E_{ij})$. Một số sách, trong đó có [@watrous2018, Section 2.2], đặt các thừa số theo thứ tự ngược lại và viết $\sum_{i, j} \Psi(E_{ij}) \otimes E_{ij}$. Phần tử của $X \otimes Y$ ở hàng $(i, k)$ và cột $(j, l)$ là $x_{ij}y_{kl}$. Đây cũng là phần tử của $Y \otimes X$ ở hàng $(k, i)$ và cột $(l, j)$. Vậy một phép hoán vị các hàng và cùng phép hoán vị đó của các cột biến $X \otimes Y$ thành $Y \otimes X$, với mọi $X \in M_n$ và $Y \in M_m$. Vậy hai ma trận đồng dạng unita, và ma trận này là nửa xác định dương khi và chỉ khi ma trận kia cũng vậy. Ta giữ @eq:psdm-choi trong suốt chương.

::: theorem thm:psdm-choi (Định lý Choi) {lean="none: Mathlib có các ánh xạ dương hoàn toàn, nhưng không có đặc trưng này bằng ma trận Choi"}
Với một ánh xạ tuyến tính $\Psi : M_n \to M_m$, các điều sau là tương đương.

1. $\Psi$ là dương hoàn toàn.
2. $\Psi$ là $n$-dương.
3. Ma trận Choi $C_\Psi$ là nửa xác định dương.
4. Có $r \le nm$ ma trận $V_1, \dots, V_r \in M_{n, m}$ với $\Psi(X) = \sum_{l = 1}^r V_l^*XV_l$ với mọi $X \in M_n$.
:::

::: proof
(1) suy ra (2) theo định nghĩa.

(2) suy ra (3). Cho $e = \sum_{i = 1}^n e_i \otimes e_i \in \mathbb{C}^{n^2}$. Khi chia thành $n$ khối có độ dài $n$, vectơ $e$ có khối $e_i$ ở vị trí $i$. Vậy $ee^*$ có khối $e_ie_j^* = E_{ij}$ ở vị trí $(i, j)$, tức là $[E_{ij}] = ee^* \succeq 0$. Ánh xạ của phần 2 của @def:psdm-positive-map với $k = n$ biến $[E_{ij}]$ thành $[\Psi(E_{ij})] = C_\Psi$. Vậy $C_\Psi \succeq 0$.

(3) suy ra (4). Cho $r$ là hạng của $C_\Psi$, nên $r \le nm$. Theo định lý phổ, $C_\Psi = \sum_{l = 1}^r w_lw_l^*$, trong đó $w_l = \mu_l^{1/2}u_l$ với các trị riêng dương $\mu_l$ và các vectơ riêng trực chuẩn $u_l$. Chia mỗi $w_l$ thành $n$ khối $w_{l, 1}, \dots, w_{l, n} \in \mathbb{C}^m$. Khối $(i, j)$ của $C_\Psi$ cho
$$ \Psi(E_{ij}) = \sum_{l = 1}^r w_{l, i}w_{l, j}^* . $$
Cho $V_l \in M_{n, m}$ là ma trận với $V_l^*e_i = w_{l, i}$ với mỗi $i$, tức là $V_l^*$ có các cột $w_{l, 1}, \dots, w_{l, n}$. Khi đó $V_l^*E_{ij}V_l = (V_l^*e_i)(V_l^*e_j)^* = w_{l, i}w_{l, j}^*$. Vậy hai ánh xạ tuyến tính $\Psi$ và $X \mapsto \sum_l V_l^*XV_l$ trùng nhau trên cơ sở $E_{ij}$, nên chúng bằng nhau. Nếu $r = 0$, thì $\Psi = 0$, và tổng rỗng dùng được.

(4) suy ra (1). Với một ma trận khối $[X_{ij}] \in M_{kn}$, ý 1 của @ex:psdm-maps cho
$$ [\Psi(X_{ij})] = \sum_{l = 1}^r (I_k \otimes V_l)^*[X_{ij}](I_k \otimes V_l) . $$
Theo @lem:psdm-basics, mỗi số hạng là nửa xác định dương khi $[X_{ij}]$ là nửa xác định dương.
:::

::: example ex:psdm-transpose-choi (Phép chuyển vị trên $M_2$)
Với phép chuyển vị, $\Psi(E_{ij}) = E_{ji}$, nên
$$ C_\Psi = \begin{pmatrix} E_{11} & E_{21} \\ E_{12} & E_{22} \end{pmatrix} = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix} . $$
Ma trận này đổi chỗ tọa độ thứ hai và tọa độ thứ ba. Các trị riêng của nó là $1$, $1$, $1$ và $-1$, với vectơ riêng $(0, 1, -1, 0)$ cho $-1$. Vậy phép chuyển vị là dương nhưng không dương hoàn toàn. Chứng minh của @thm:psdm-choi cho thấy nhiều hơn: ma trận nửa xác định dương $[E_{ij}] \in M_4$ có ảnh $C_\Psi$, nên phép chuyển vị thậm chí không $2$-dương. Với $n > 2$, lấy ma trận khối $[E_{ij}]_{i, j = 1}^2$ với $E_{ij} \in M_n$. Nó bằng $vv^*$ với $v = (e_1, e_2) \in \mathbb{C}^{2n}$, và ảnh của nó chứa ma trận ở trên như một ma trận con chính. Vậy phép chuyển vị trên $M_n$ cũng không $2$-dương.
:::

Khi $n = 1$ hoặc $m = 1$, các ánh xạ dương là dương hoàn toàn. Với $n = 1$, $\Psi(z) = z\Psi(1)$ và $C_\Psi = \Psi(1) \succeq 0$. Với $m = 1$ và $x \in \mathbb{C}^n$, cho $\bar x$ có các phần tử $\bar x_i$. Khi đó
$$ x^*C_\Psi x = \sum_{i, j} \bar x_ix_j\Psi(E_{ij}) = \Psi\bigl(\bar x\bar x^*\bigr) \ge 0 , $$
vì $\bar x\bar x^*$ có các phần tử $\bar x_ix_j$ và là nửa xác định dương. Trong cả hai trường hợp, @thm:psdm-choi áp dụng được. Một bài tập cho một ánh xạ dương trên $M_2$ không $2$-dương và không phải là phép chuyển vị.

::: check chk:psdm-maps
1. Viết ra ma trận Choi của ánh xạ đồng nhất trên $M_2$, và tìm hạng của nó.
2. Viết vết $\operatorname{tr} : M_n \to M_1$ ở dạng của phần 4 của @thm:psdm-choi. Bạn cần bao nhiêu ma trận $V_l$?
3. Kiểm tra rằng $(0, 1, -1, 0)$ là một vectơ riêng của ma trận của @ex:psdm-transpose-choi.
:::
