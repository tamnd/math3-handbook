---
title: "Từ một cơ sở sang một cơ sở khác"
source: content/D6-algebraic-combinatorics/03-hall-inner-product/02-hinn-transition.md
source_hash: "4341a1e1"
translator: agent
reviewed_by: ""
---

Theo @prop:symf-ring-basis, các $m_\mu$ với $\mu \vdash n$ tạo thành một cơ sở của $\Lambda^n$. Một hàm $f \in \Lambda^n$ bằng $\sum_\mu c_\mu m_\mu$, trong đó $c_\mu$ là hệ số của đơn thức $x^\mu = x_1^{\mu_1} x_2^{\mu_2} \cdots$ trong $f$. Vậy để viết một hàm đối xứng theo cơ sở $m_\mu$, ta cần một hệ số cho mỗi $\mu$. Chương 2 đã làm việc này cho $e_\lambda$ trong @prop:symf-zero-one. Mục này làm việc đó cho $h_\lambda$ và $p_\lambda$.

Với các tổng lũy thừa, ta đếm các ánh xạ. Cho $\lambda$ và $\mu$ là các phân hoạch của $n$. Một ánh xạ $f \colon \{1, \dots, \ell(\lambda)\} \to \{1, \dots, \ell(\mu)\}$ gửi mỗi vị trí $i$ của $\lambda$ đến một vị trí $f(i)$ của $\mu$. Ánh xạ đó là **khớp** nếu với mỗi vị trí $j$ của $\mu$, các phần $\lambda_i$ với $f(i) = j$ có tổng bằng $\mu_j$. Gọi $R_{\lambda\mu}$ là số ánh xạ khớp. Chẳng hạn, lấy $\lambda = (1, 1, 1)$ và $\mu = (2, 1)$. Một ánh xạ khớp gửi hai vị trí của $\lambda$ đến vị trí $1$ và một vị trí đến vị trí $2$. Vị trí đi đến $2$ có thể là bất kỳ vị trí nào trong ba vị trí, nên $R_{(1,1,1),(2,1)} = 3$.

::: proposition prop:hinn-transition (Hai phép đổi cơ sở) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
Trong $\Lambda$, với mỗi phân hoạch $\lambda$ của $n$,

$$ h_\lambda = \sum_{\mu \vdash n} N_{\lambda\mu} \, m_\mu , \qquad p_\lambda = \sum_{\mu \vdash n} R_{\lambda\mu} \, m_\mu . $$ {#eq:hinn-transition}

Ở đây $N_{\lambda\mu}$ là số bảng có tổng biên cho trước với tổng theo hàng $\lambda$ và tổng theo cột $\mu$. Hơn nữa, $R_{\lambda\mu} = 0$ trừ khi $\lambda \le \mu$ theo thứ tự trội, và $R_{\lambda\lambda} = \prod_{i \ge 1} m_i(\lambda)!$.
:::

::: proof
Đặt $r = \ell(\lambda)$. Vì $h_\lambda$ đối xứng, hệ số của $m_\mu$ trong nó là hệ số của $x^\mu$ trong nó. Ta có $h_k = \sum_\alpha x^\alpha$, lấy tổng theo các số mũ $\alpha$ với $\lvert \alpha \rvert = k$. Khai triển tích $h_{\lambda_1} \cdots h_{\lambda_r}$. Mỗi số hạng đến từ một cách chọn $\alpha^{(1)}, \dots, \alpha^{(r)}$ với $\lvert \alpha^{(i)} \rvert = \lambda_i$, và số hạng đó là $x^{\alpha^{(1)} + \dots + \alpha^{(r)}}$. Viết cách chọn này thành một bảng $A$ với phần tử $A_{ij} = \alpha^{(i)}_j$. Hàng $i$ của $A$ có tổng $\lambda_i$. Số hạng đó là $x^\mu$ khi và chỉ khi cột $j$ có tổng $\mu_j$ với mọi $j$. Khi đó các cột $j > \ell(\mu)$ chỉ gồm số 0, nên $A$ là một bảng có tổng biên cho trước với $r$ hàng và $\ell(\mu)$ cột. Ngược lại, mỗi bảng như vậy cho một cách chọn. Vậy hệ số của $x^\mu$ là $N_{\lambda\mu}$.

Với $p_\lambda$, viết $p_{\lambda_i} = \sum_{j \ge 1} x_j^{\lambda_i}$. Một số hạng của tích $p_{\lambda_1} \cdots p_{\lambda_r}$ đến từ một cách chọn một chỉ số $f(i) \ge 1$ cho mỗi $i$, và số hạng đó là $\prod_i x_{f(i)}^{\lambda_i}$. Số mũ của $x_j$ trong số hạng này là tổng của các $\lambda_i$ với $f(i) = j$. Vậy số hạng đó là $x^\mu$ khi và chỉ khi tổng này bằng $\mu_j$ với mọi $j$. Khi đó không có $i$ nào với $f(i) > \ell(\mu)$, vì $\lambda_i > 0$. Vậy hệ số của $x^\mu$ trong $p_\lambda$ là $R_{\lambda\mu}$.

Bây giờ cho $f$ khớp, và cố định $k$ với $1 \le k \le r$. Các phần $\lambda_1, \dots, \lambda_k$ đi đến một tập $T$ gồm nhiều nhất $k$ vị trí của $\mu$. Mỗi phần này là một số hạng trong tổng $\mu_{f(i)}$, và các phần khác nhau là các số hạng khác nhau. Vậy $\lambda_1 + \dots + \lambda_k \le \sum_{j \in T} \mu_j$. Một tổng của nhiều nhất $k$ phần của $\mu$ thì không lớn hơn $\mu_1 + \dots + \mu_k$. Với $k > r$, trường hợp $r$ phần cho $\lambda_1 + \dots + \lambda_k = n \le \mu_1 + \dots + \mu_r \le \mu_1 + \dots + \mu_k$. Vậy $\lambda \le \mu$ nếu có một ánh xạ khớp.

Cuối cùng, cho $\mu = \lambda$ và cho $f$ khớp. Mỗi vị trí $j$ của $\lambda$ có $\lambda_j > 0$, nên có một $i$ với $f(i) = j$. Vậy $f$ là một toàn ánh từ một tập $r$ phần tử lên một tập $r$ phần tử, nên nó là một song ánh. Khi đó $\lambda_i = \lambda_{f(i)}$ với mọi $i$. Vậy $f$ hoán vị các vị trí có phần bằng nhau với nhau, và mỗi hoán vị như vậy đều khớp. Có $\prod_i m_i(\lambda)!$ hoán vị như vậy.
:::

Hai ma trận này có tính chất khác nhau. Bảng có một hàng là bảng duy nhất có tổng theo hàng $(n)$, nên $N_{(n),\mu} = 1$ với mọi $\mu \vdash n$. Thật ra $N_{\lambda\mu} \ge 1$ với mọi $\lambda, \mu \vdash n$, theo câu hỏi thứ ba của @chk:hinn-opening. Vậy $N$ không có phần tử nào bằng 0 và không có dạng tam giác. Ma trận $R$ có số 0 ở mọi vị trí với $\lambda \not\le \mu$. @fig:hinn-triangular cho thấy $R$ với $n = 5$, khi đó thứ tự trội là một xích.

::: figure fig:hinn-triangular {fig=d6-hinn-triangular width=0.62}
Ma trận $R$ với $n = 5$, với hàng $\lambda$ và cột $\mu$. Phần tử là hệ số của $m_\mu$ trong $p_\lambda$. Các phần tử ở trên đường chéo bằng $0$, và đường chéo chứa $\prod_i m_i(\lambda)!$. Hai phần tử ở dưới đường chéo cũng bằng $0$.
:::

Hình có hai số 0 ở dưới đường chéo. Với $\lambda = (3, 2)$ và $\mu = (4, 1)$, ta có $\lambda \le \mu$. Nhưng không có tập phần nào của $\lambda$ có tổng bằng $1$, nên không có ánh xạ nào khớp. Với $\lambda = (2, 2, 1)$ và $\mu = (3, 1, 1)$, hai phần $1$ của $\mu$ cần hai phần $1$ của $\lambda$, mà $\lambda$ chỉ có một. Điều kiện $\lambda \le \mu$ là cần để $R_{\lambda\mu} \ne 0$, nhưng nó không đủ.

::: example ex:hinn-matrices-three (Ba ma trận với $n = 3$) {lean="none: một ví dụ tính cụ thể"}
Sắp các phân hoạch của $3$ theo thứ tự $(3), (2, 1), (1, 1, 1)$. Các hàng là $\lambda$, và các cột là $\mu$. Ma trận $M$ của @prop:symf-zero-one đếm các bảng có phần tử $0$ và $1$. Các ma trận là

$$ M = \begin{pmatrix} 0 & 0 & 1 \\ 0 & 1 & 3 \\ 1 & 3 & 6 \end{pmatrix} , \qquad N = \begin{pmatrix} 1 & 1 & 1 \\ 1 & 2 & 3 \\ 1 & 3 & 6 \end{pmatrix} , \qquad R = \begin{pmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \\ 1 & 3 & 6 \end{pmatrix} . $$

Các hàng cuối trùng nhau, vì $e_1^3 = h_1^3 = p_1^3$. Hàng của $(2, 1)$ trong $N$ là $h_{21} = m_3 + 2 m_{21} + 3 m_{111}$. Phần tử ở giữa đếm hai bảng $\left(\begin{smallmatrix} 2 & 0 \\ 0 & 1 \end{smallmatrix}\right)$ và $\left(\begin{smallmatrix} 1 & 1 \\ 1 & 0 \end{smallmatrix}\right)$. Cùng hàng đó trong $R$ là $p_{21} = m_3 + m_{21}$. Ba ma trận có ba dạng khác nhau. $M$ có các số 0 ở trên đường chéo phụ, vì $M_{\lambda\mu} = 0$ trừ khi $\mu \le \lambda'$. $R$ có các số 0 ở trên đường chéo. $N$ đối xứng và không có số 0 nào.
:::

Ma trận $N$ đối xứng theo @eq:hinn-n-symmetric. Vậy hệ số của $m_\mu$ trong $h_\lambda$ bằng hệ số của $m_\lambda$ trong $h_\mu$. Một chứng minh của sự kiện này bằng một phép tính trong $\Lambda$, không dùng bảng, sẽ cho thấy tính đối xứng đến từ đâu. Mục sau cho một chứng minh như vậy: một chuỗi chứa mọi số $N_{\lambda\mu}$ cùng một lúc, và chuỗi đó đối xứng theo hai bộ biến của nó.

::: check chk:hinn-transition
1. Tính $R_{(2,1,1),(2,2)}$ và $R_{(2,2),(3,1)}$ từ định nghĩa.
2. Viết $p_{22}$ theo cơ sở $m_\mu$ của $\Lambda^4$.
3. Chỉ ra rằng $R_{\lambda,(n)} = 1$ với mọi $\lambda \vdash n$.
:::
