---
title: Các ma trận chuẩn tắc trong chuẩn Frobenius
source: content/A17-matrix-analysis/06-spectral-perturbation/04-pert-hoffman-wielandt.md
source_hash: "94355abb"
translator: agent
reviewed_by: ""
---

Định lý của Bauer và Fike chặn độ dịch chuyển của từng trị riêng của $A + E$ một cách riêng rẽ. Hai trị riêng của $A + E$ có thể nằm gần cùng một trị riêng của $A$, nên định lý không cho một cách ghép cặp của hai danh sách. Với hai ma trận chuẩn tắc, A. J. Hoffman và H. W. Wielandt đã tìm ra một cách ghép cặp tốt cho mọi trị riêng cùng lúc, trong chuẩn Frobenius $\lVert Z \rVert_F = (\sum_{i, j} |z_{ij}|^2)^{1/2}$. Nhắc lại rằng $\lVert Z \rVert_F^2 = \operatorname{tr} Z^*Z$. Với $U$ và $V$ unita,
$$ \lVert UZV \rVert_F^2 = \operatorname{tr}(V^*Z^*U^*UZV) = \operatorname{tr}(V^*(Z^*Z)V) = \operatorname{tr} Z^*Z = \lVert Z \rVert_F^2 , $$
vì các ma trận đồng dạng có cùng vết.

Một ma trận thực có các phần tử $\ge 0$ là ngẫu nhiên kép khi mỗi hàng và mỗi cột có tổng bằng $1$. Các ma trận unita cho ta những ma trận như vậy. Nếu $W$ là ma trận unita, thì các hàng và các cột của nó là các vectơ đơn vị, nên ma trận $(|w_{ij}|^2)$ là ngẫu nhiên kép. Một ma trận ngẫu nhiên kép có dạng này được gọi là ngẫu nhiên unita trong Chương 4.

::: theorem thm:pert-hoffman-wielandt (Hoffman và Wielandt) {lean="none: Mathlib có định lý phổ và các ma trận ngẫu nhiên kép, nhưng không có bất đẳng thức này"}
Cho $A, B \in M_n$ chuẩn tắc, với các trị riêng $\alpha_1, \dots, \alpha_n$ và $\beta_1, \dots, \beta_n$. Có một hoán vị $\pi$ của $\{1, \dots, n\}$ với
$$ \sum_{i = 1}^n |\alpha_i - \beta_{\pi(i)}|^2 \le \lVert A - B \rVert_F^2 . $$ {#eq:pert-hoffman-wielandt}
:::

::: proof
Theo định lý phổ phức (@thm:spec-complex) có các ma trận unita $U$ và $V$ với $A = U\Lambda U^*$ và $B = VMV^*$, trong đó $\Lambda = \operatorname{diag}(\alpha_1, \dots, \alpha_n)$ và $M = \operatorname{diag}(\beta_1, \dots, \beta_n)$. Đặt $W = U^*V$, một ma trận unita. Khi đó
$$ U^*(A - B)V = \Lambda U^*V - U^*VM = \Lambda W - WM . $$
Phần tử $(i, j)$ của $\Lambda W - WM$ là $\alpha_iw_{ij} - w_{ij}\beta_j = (\alpha_i - \beta_j)w_{ij}$. Theo tính bất biến unita của chuẩn Frobenius,
$$ \lVert A - B \rVert_F^2 = \lVert \Lambda W - WM \rVert_F^2 = \sum_{i, j} |\alpha_i - \beta_j|^2 \, |w_{ij}|^2 . $$
Ma trận $S = (|w_{ij}|^2)$ là ngẫu nhiên kép. Đặt $c_{ij} = |\alpha_i - \beta_j|^2$. Theo @cor:majz-linear, tổng $\sum_{i, j} c_{ij}d_{ij}$ trên các ma trận ngẫu nhiên kép $D$ đạt giá trị nhỏ nhất của nó tại một ma trận hoán vị $P$. Gọi $\pi$ là hoán vị của nó, tức là $P$ có phần tử $1$ tại $(i, \pi(i))$ với mỗi $i$ và $0$ ở mọi chỗ khác. Khi đó
$$ \lVert A - B \rVert_F^2 = \sum_{i, j} c_{ij}s_{ij} \ge \sum_{i, j} c_{ij}p_{ij} = \sum_i |\alpha_i - \beta_{\pi(i)}|^2 . $$
:::

Ta gọi @thm:pert-hoffman-wielandt là **định lý Hoffman-Wielandt**. Với $n = 1$ nó nói rằng $|a - b| \le |a - b|$. Với $A = B$ nó cho một cách ghép cặp không có sai số, vì $\lVert A - B \rVert_F = 0$. Mỗi số hạng riêng lẻ của tổng nhiều nhất bằng cả tổng, và chuẩn Frobenius nhiều nhất bằng $\sqrt n$ lần chuẩn toán tử, vì $\lVert Z \rVert_F^2 = \sum_i \sigma_i(Z)^2 \le n\sigma_1(Z)^2$. Vậy
$$ d(\Lambda(A), \Lambda(B)) \le \lVert A - B \rVert_F \le \sqrt n \, \lVert A - B \rVert $$ {#eq:pert-hw-matching}
với $A$ và $B$ chuẩn tắc. Với các ma trận Hermite, cách ghép cặp theo thứ tự giảm dần là một cách ghép cặp tốt. @exr:pert-hw-lidskii chứng minh điều này từ định lý Lidskii.

Định lý không đúng với các ma trận không chuẩn tắc. @exr:pert-hw-not-normal cho hai ma trận cỡ $2 \times 2$ với $\lVert A - B \rVert_F^2 = t^2$ nhưng $\sum_i |\alpha_i - \beta_{\pi(i)}|^2 = 2t$ với mỗi $\pi$.

## Chuẩn toán tử

Có một cận $d(\Lambda(A), \Lambda(B)) \le c\lVert A - B \rVert$ cho các ma trận chuẩn tắc với một hằng số $c$ không phụ thuộc vào $n$ hay không? Thừa số $\sqrt n$ của @eq:pert-hw-matching tăng theo $n$. Với các ma trận Hermite, @eq:pert-hermitian-matching cho $c = 1$. Với các ma trận chuẩn tắc câu trả lời là có, nhưng chứng minh cần giải tích điều hòa, và ta chỉ phát biểu kết quả.

::: theorem thm:pert-normal-operator-norm (Một cận không phụ thuộc vào cỡ) {lean="none: chỉ phát biểu, không chứng minh"}
Có một hằng số $c$ sao cho với mọi $n$ và mọi $A, B \in M_n$ chuẩn tắc
$$ d(\Lambda(A), \Lambda(B)) \le c \, \lVert A - B \rVert . $$
Hằng số $c = 2.904$ dùng được.
:::

Ta không chứng minh @thm:pert-normal-operator-norm, và không chứng minh nào trong cuốn sách này dùng nó. Số $2.904$ đến từ công trình của R. Bhatia, C. Davis và P. Koosis, những người đã đưa hằng số tốt nhất về một bài toán cực trị cho các biến đổi Fourier. Cùng với các kết quả của L. Hörmander và B. Bernhardsson, điều này cho một hằng số nhỏ hơn $2.9038872828$ [@tang2026, Section 1]. Hằng số $c = 1$ không dùng được, như ví dụ sau cho thấy. Phần ghi chú ở cuối chương kể lại lịch sử của câu hỏi này.

::: example ex:pert-krause (Hằng số 1 là không đủ)
Đặt $s = \sqrt 3\,i$ và
$$ \lambda_1 = 1 , \qquad \lambda_2 = \frac{4 + 5s}{13} , \qquad \lambda_3 = \frac{-1 + 2s}{13} . $$
Cho $A = \operatorname{diag}(\lambda_1, \lambda_2, \lambda_3)$, cho $v = (\sqrt{5/8}, \sqrt{1/4}, \sqrt{1/8})^{\mathsf T}$, một vectơ đơn vị, và cho $U = I - 2vv^*$. Khi đó $U$ là ma trận unita và Hermite, và $B = -U^*AU$ là ma trận chuẩn tắc với các trị riêng $-\lambda_1, -\lambda_2, -\lambda_3$. Đoạn văn sau ví dụ chứng minh rằng
$$ d(\Lambda(A), \Lambda(B))^2 = \frac{28}{13} , \qquad \lVert A - B \rVert^2 = \frac{27}{13} . $$
Vậy $d(\Lambda(A), \Lambda(B)) > \lVert A - B \rVert$, và $c \ge \sqrt{28/27}$ với $n = 3$.
:::

Số thứ nhất trong @ex:pert-krause có thể tìm bằng tay. Từ $|\lambda_2|^2 = 7/13$, $|\lambda_3|^2 = 1/13$ và sáu số $|\lambda_i + \lambda_j|$, ta kiểm tra được rằng mỗi cách ghép cặp danh sách $\lambda$ với danh sách $-\lambda$ có một cặp có độ dài ít nhất là $\sqrt{28/13}$. Các bình phương $|\lambda_i + \lambda_j|^2$ là $4$, $28/13$ và $4/13$ với $i = j = 1, 2, 3$, và $28/13$, $12/13$ và $12/13$ với $\{i, j\} = \{1, 2\}, \{1, 3\}, \{2, 3\}$. Chẳng hạn, $\lambda_1 + \lambda_2 = (17 + 5s)/13$, nên $|\lambda_1 + \lambda_2|^2 = (289 + 75)/169 = 28/13$. Một cách ghép cặp có mọi bình phương nhỏ hơn $28/13$ phải ghép $\lambda_1$ với $-\lambda_3$, vì các bình phương ứng với $-\lambda_1$ và $-\lambda_2$ là $4$ và $28/13$. Vì cùng lý do đó nó phải ghép $\lambda_2$ với $-\lambda_3$, và điều này không thể xảy ra. Cách ghép cặp $\lambda_1, \lambda_2, \lambda_3$ với $-\lambda_2, -\lambda_1, -\lambda_3$ có bình phương lớn nhất bằng $28/13$.

Số thứ hai cũng có thể tìm bằng tay. Đặt $C = A - B = A + UAU$. Vì $U^2 = I$, ta có $UC = CU$, và $vv^* = (I - U)/2$ cũng giao hoán với $C$. Vậy $C$ ánh xạ đường thẳng của $v$ vào chính nó, và cũng ánh xạ mặt phẳng các vectơ trực giao với $v$ vào chính nó. Viết $x = x_1 + x_2$ với $x_1$ trên đường thẳng và $x_2$ trong mặt phẳng. Khi đó $Cx_1$ và $Cx_2$ trực giao, nên $\lVert Cx \rVert^2 = \lVert Cx_1 \rVert^2 + \lVert Cx_2 \rVert^2$. Do đó $\lVert C \rVert$ là chuẩn lớn hơn trong hai chuẩn của hai phần. Vì $Uv = -v$ và $Uy = y$ với mỗi $y$ trực giao với $v$,
$$ v^*Cv = 2v^*Av , \qquad z^*Cy = 2z^*Ay \quad \text{với } y, z \text{ trực giao với } v . $$
Lấy $v$ và một cơ sở trực chuẩn của mặt phẳng làm các cột của một ma trận unita $W$. Khi đó $W^*AW$ có phần tử $a = v^*Av$ ở góc của nó. Gọi $T$ là khối $2 \times 2$ gồm hai hàng cuối và hai cột cuối của nó. Vậy $\lVert C \rVert = 2\max(|a|, \lVert T \rVert)$. Phần thứ nhất là
$$ a = \frac58 + \frac{4 + 5s}{52} + \frac{-1 + 2s}{104} = \frac{18 + 3s}{26} , \qquad |a|^2 = \frac{324 + 27}{676} = \frac{27}{52} . $$
Với $T$ ta tìm vết và định thức của $T^*T$. Cột đầu của $W^*AW$ có độ dài $\lVert Av \rVert$, và hàng đầu có độ dài $\lVert A^*v \rVert = \lVert Av \rVert$, vì $A$ chuẩn tắc. Ở đây $\lVert Av \rVert^2 = \frac58 + \frac14 \cdot \frac7{13} + \frac18 \cdot \frac1{13} = \frac{10}{13}$ và $\lVert A \rVert_F^2 = 1 + \frac7{13} + \frac1{13} = \frac{21}{13}$. Vậy
$$ \operatorname{tr} T^*T = \lVert T \rVert_F^2 = \lVert A \rVert_F^2 - 2\lVert Av \rVert^2 + |a|^2 = \frac{21}{13} - \frac{20}{13} + \frac{27}{52} = \frac{31}{52} . $$
Theo quy tắc Cramer, phần tử ở góc của $(W^*AW)^{-1} = W^*A^{-1}W$ là $\det T/\det A$, nên $\det T = (\det A) \, v^*A^{-1}v$. Với $1/\lambda_2 = (4 - 5s)/7$ và $1/\lambda_3 = -1 - 2s$,
$$ v^*A^{-1}v = \frac58 + \frac{4 - 5s}{28} + \frac{-1 - 2s}{8} = \frac{9 - 6s}{14} , \qquad |\det T|^2 = \frac{7}{169} \cdot \frac{81 + 108}{196} = \frac{27}{676} . $$
Vậy hai trị riêng của $T^*T$ có tổng $\frac{31}{52}$ và tích $\frac{27}{676} = \frac{27}{52} \cdot \frac{4}{52}$. Chúng là $\frac{27}{52}$ và $\frac{4}{52}$, nên $\lVert T \rVert^2 = \frac{27}{52} = |a|^2$, và $\lVert A - B \rVert^2 = 4 \cdot \frac{27}{52} = \frac{27}{13}$.

::: check chk:pert-hoffman-wielandt
1. Cho $A = \operatorname{diag}(1, i)$ và $B = \operatorname{diag}(i, 1)$. Kiểm tra @eq:pert-hoffman-wielandt với $\pi$ tốt nhất và với hoán vị đồng nhất.
2. Vì sao các hàng và các cột của một ma trận unita là các vectơ đơn vị?
3. Tìm một ma trận unita $W$ cỡ $2 \times 2$ mà $(|w_{ij}|^2)$ có mọi phần tử bằng $1/2$.
:::
