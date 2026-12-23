---
title: "Ba cách cắt một ma trận"
source: content/G12-lie-groups/11-noncompact-groups/01-ncss-opening.md
source_hash: "6a0b4b05"
translator: agent
reviewed_by: ""
---

Cho $G = SL(2, \mathbb{R})$. Nhóm này có nhóm con $K = SO(2)$ gồm các phép quay, nhóm con $A$ gồm các ma trận đường chéo với các phần tử dương, và nhóm con $N$ gồm các ma trận $\begin{pmatrix} 1 & x \\ 0 & 1 \end{pmatrix}$.

::: example ex:ncss-three (Một ma trận, ba phân tích thành thừa số)
Cho $g = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$.

*Phép quay, đường chéo, tam giác.* Cột thứ nhất có độ dài $\sqrt5$. Phép quay $k$ đưa $e_1$ đến hướng của cột này cho
$$ g = kan = \begin{pmatrix} 0.8944 & -0.4472 \\ 0.4472 & 0.8944 \end{pmatrix} \begin{pmatrix} 2.2361 & 0 \\ 0 & 0.4472 \end{pmatrix} \begin{pmatrix} 1 & 0.6 \\ 0 & 1 \end{pmatrix} . $$ {#eq:ncss-kan}
Ở đây $k = \frac{1}{\sqrt5}\begin{pmatrix} 2 & -1 \\ 1 & 2 \end{pmatrix}$, $a = \operatorname{diag}(\sqrt5, \frac{1}{\sqrt5})$, và $n$ có phần tử $\frac35$.

*Phép quay nhân với ma trận dương.* Theo phân tích cực (@thm:spec-polar), $g = kp$, trong đó $p$ là căn bậc hai dương của $g^Tg$. Bản thân $g$ của ta đối xứng với các trị riêng dương, nên ở đây $p = g$ và $k = 1$.

*Phép quay, đường chéo, phép quay.* Các trị riêng của $g$ là $\frac{3 \pm \sqrt5}{2}$, và $g = kDk^{-1}$ với
$$ D = \operatorname{diag}(2.6180, 0.3820) = \exp\operatorname{diag}(0.9624, -0.9624) . $$ {#eq:ncss-kdk}
Số $2.6180$ là $\varphi^2$ với tỉ số vàng $\varphi = \frac{1 + \sqrt5}{2}$, và $0.9624 = 2\log\varphi$.
:::

Hai ma trận đường chéo này khác nhau. Ma trận trong @eq:ncss-kan có độ dài của một cột, còn ma trận trong @eq:ncss-kdk có các nửa trục của elip $g(S^1)$.

Mỗi phân tích nói một điều khác về chuyển động $\tau \mapsto \frac{2\tau + 1}{\tau + 1}$ của nửa mặt phẳng trên. Điểm $i$ đi đến $g(i) = \frac{2i + 1}{i + 1} = \frac{3 + i}{2}$. Trong @eq:ncss-kan, thừa số $n$ chuyển $i$ đến $i + 0.6$ dọc theo một đường nằm ngang. Sau đó $a$ nhân với $5$ và cho $3 + 5i$. Cuối cùng $k$ xoay quanh điểm bất động $i$ của nó. Trong @eq:ncss-kdk, thừa số thứ nhất cố định $i$, và $D$ chuyển điểm này thẳng lên trên đến $\varphi^4i$. Thừa số cuối cùng lại xoay quanh $i$. Vậy $i$ đi một khoảng cách hyperbolic $4\log\varphi = 1.9248$, gấp đôi phần tử của $\log D$.

## Khung cảnh chung {#sec:ncss-setting}

Trong chương này $\mathfrak{g} \ne 0$ là một đại số Lie nửa đơn thực có số chiều hữu hạn với dạng Killing $\kappa$. Chữ $G$ chỉ một nhóm Lie liên thông có đại số Lie $\mathfrak{g}$. Ta *không* giả sử rằng $G$ là một nhóm ma trận, hoặc tâm $Z(G)$ của nó hữu hạn. Nếu một phát biểu cần một trong các điều này, nó sẽ nói rõ. Tâm là rời rạc, vì $\mathfrak{g}$ có tâm $0$. Ánh xạ $\operatorname{Ad} \colon G \to \operatorname{Aut}(\mathfrak{g})$ có hạt nhân $Z(G)$ (@cor:gliea-center).

Ba nhóm dùng để thử mỗi định lý.

1. $SL(2, \mathbb{R})$, hoặc thương của nó theo $\pm 1$. Ở đây ta tính được mọi thứ.
2. Nhóm phủ phổ dụng $\widetilde{SL}(2, \mathbb{R})$. Tâm của nó là cyclic vô hạn, và nó không phải là một nhóm ma trận (@thm:lcor-not-matrix). Nhóm $K$ của các định lý sẽ là $\mathbb{R}$, không compact.
3. Một nhóm compact như $SU(2)$. Khi đó $K = G$, và các thừa số còn lại đều tầm thường. Một tích như $SU(2) \times SL(2, \mathbb{R})$ có một nhân tử đơn compact và một nhân tử đơn không compact.

Trong Chương 8, chữ $\Phi$ chỉ các nghiệm ứng với một xuyến tối đại. Trong chương này nó chỉ các nghiệm hạn chế của Mục 11.4.

::: check chk:ncss-opening
1. Tìm các ma trận $k$, $a$, $n$ của $g = \begin{pmatrix} 0 & -1 \\ 1 & 1 \end{pmatrix}$.
2. Tìm $k_1$, $D$, $k_2$ của $g = \begin{pmatrix} 0 & -2 \\ \frac12 & 0 \end{pmatrix}$, với một ma trận đường chéo $D$ có phần tử thứ nhất ít nhất là $1$.
3. $\operatorname{diag}(e^t, e^{-t})$ chuyển điểm $i$ đi bao xa?
:::
