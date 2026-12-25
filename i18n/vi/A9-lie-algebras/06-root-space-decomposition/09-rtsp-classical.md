---
title: "Các nghiệm của các đại số cổ điển"
source: content/A9-lie-algebras/06-root-space-decomposition/09-rtsp-classical.md
source_hash: "ae2ebd16"
translator: agent
reviewed_by: ""
---

Với $\mathfrak{sl}_n$ các ma trận đường chéo đóng vai trò của $H$. Trong đại số các ma trận phản đối xứng, ma trận đường chéo duy nhất là $0$. Trước hết ta đổi mô hình của $\mathfrak{so}_m$ để $H$ trở thành đường chéo.

## Một mô hình cho $\mathfrak{so}_m$ và $\mathfrak{sp}_{2n}$

Với một ma trận vuông $S$, các ma trận $x$ có $x^TS + Sx = 0$ lập thành một đại số Lie (@def:lalg-classical). Nó là $\mathfrak{so}_m$ với $S = I$ và $\mathfrak{sp}_{2n}$ với $S = J_n$. Ta viết $i' = n + i$ với $1 \leq i \leq n$ và $o = 2n + 1$, và dùng các dạng $B$ sau đây. Trong Chương 1 chữ của dạng là $\beta$, mà ở đây nó là một nghiệm.

- với $\mathfrak{so}_{2n}$, dạng đối xứng có $B(e_i, e_{i'}) = B(e_{i'}, e_i) = 1$ và mọi giá trị khác bằng $0$, nên $S = \begin{bmatrix} 0 & I \\ I & 0 \end{bmatrix}$;
- với $\mathfrak{so}_{2n+1}$, cùng các giá trị đó, thêm một vectơ cơ sở $e_o$ và $B(e_o, e_o) = 1$;
- với $\mathfrak{sp}_{2n}$, dạng thay phiên có $B(e_i, e_{i'}) = 1 = -B(e_{i'}, e_i)$, nên $S = J_n$ như trong Chương 1.

Mô hình này liên hệ thế nào với các ma trận phản đối xứng? Trong $\mathbb{C}^{2n}$ với dạng chuẩn tắc $\mathbf{v}^T\mathbf{w}$ và cơ sở chuẩn tắc $u_1, \dots, u_{2n}$, các vectơ
$$ e_k = \tfrac{1}{\sqrt2}(u_k + iu_{n+k}), \qquad e_{k'} = \tfrac{1}{\sqrt2}(u_k - iu_{n+k}) $$ {#eq:rtsp-change-basis}
có $e_k^Te_k = \tfrac12(1 - 1) = 0$ và $e_k^Te_{k'} = \tfrac12(1 + 1) = 1$. Cho $P$ là ma trận có các cột này, và thêm một cột $u_o$ khi $m$ lẻ. Khi đó $P^TP = S$, và theo Chương 1 ánh xạ $x \mapsto P^{-1}xP$ là một đẳng cấu từ các ma trận phản đối xứng lên đại số của $S$. Điều này cần $i \in \mathbb{C}$. Trên $\mathbb{R}$ hai đại số không đẳng cấu với $m \geq 3$. Ma trận phản đối xứng $E_{n+k,k} - E_{k,n+k}$ đưa $u_k$ đến $u_{n+k}$ và $u_{n+k}$ đến $-u_k$. Vậy nó có $e_k$ là một vectơ riêng với trị riêng $-i$, và $e_{k'}$ với trị riêng $i$. Trong mô hình mới nó là $-i(E_{kk} - E_{k'k'})$, một ma trận đường chéo.

Trong cả ba trường hợp cho $H$ là tập các ma trận
$$ h = \sum_{i=1}^n h_i(E_{ii} - E_{i'i'}), \qquad \varepsilon_i(h) = h_i . $$ {#eq:rtsp-classical-h}
Vậy $e_i$ có trọng $\varepsilon_i$, $e_{i'}$ có trọng $-\varepsilon_i$, và $e_o$ có trọng $0$. Ta có $\dim H = n$.

## Bốn danh sách

::: proposition prop:rtsp-classical-roots (Các nghiệm của các đại số cổ điển) {lean="none: a computation of the roots of the classical algebras; Mathlib does not have them"}
Cho $L$ là một trong các đại số trong bảng, trên $\mathbb{C}$, với $H$ là tập các ma trận đường chéo có vết $0$ cho $\mathfrak{sl}_{n+1}$, và $H$ như trong @eq:rtsp-classical-h cho các đại số khác. Khi đó $H$ là một đại số con xuyến tối đại có số chiều $n$, và các nghiệm là các nghiệm trong bảng.

| $L$ | Điều kiện | Các nghiệm, với $i \neq j$ | Số nghiệm |
| --- | --- | --- | --- |
| $\mathfrak{sl}_{n+1}$ | $n \geq 1$ | $\varepsilon_i - \varepsilon_j$ | $n(n + 1)$ |
| $\mathfrak{so}_{2n+1}$ | $n \geq 1$ | $\pm\varepsilon_i \pm \varepsilon_j$ và $\pm\varepsilon_i$ | $2n^2$ |
| $\mathfrak{sp}_{2n}$ | $n \geq 1$ | $\pm\varepsilon_i \pm \varepsilon_j$ và $\pm2\varepsilon_i$ | $2n^2$ |
| $\mathfrak{so}_{2n}$ | $n \geq 2$ | $\pm\varepsilon_i \pm \varepsilon_j$ | $2n(n - 1)$ |

Trong $\pm\varepsilon_i \pm \varepsilon_j$ cả bốn cách chọn dấu đều xuất hiện.
:::

::: proof
Đại số $\mathfrak{sl}_{n+1}$ là @ex:rtsp-sln-roots. Cho $L$ là một trong ba đại số còn lại. Nó nửa đơn theo @ex:kill-semisimple.

*$H$ là đại số con xuyến tối đại.* Mỗi $h \in H$ là đường chéo và nằm trong $L$, vì $B(he_i, e_{i'}) + B(e_i, he_{i'}) = h_i - h_i = 0$ và $he_o = 0$. Vậy $\operatorname{ad} h$ chéo hóa được trên $\mathfrak{gl}_m$, và trên không gian con bất biến $L$ cũng vậy (@lem:inv-restriction-diagonalizable). Vậy $H$ là đại số con xuyến. Cho $x \in L$ giao hoán với $H$. Khi đó $x$ đưa mỗi không gian trọng của $\mathbb{C}^m$ vào chính nó. Các trọng $\pm\varepsilon_1, \dots, \pm\varepsilon_n$, và $0$ khi $m$ lẻ, khác nhau, nên các không gian này là các đường thẳng của các vectơ cơ sở. Vậy $x$ là đường chéo, với các phần tử $d_i$, $d_{i'}$, $d_o$. Điều kiện $B(xe_i, e_{i'}) + B(e_i, xe_{i'}) = 0$ cho $d_{i'} = -d_i$, và $2B(xe_o, e_o) = 0$ cho $d_o = 0$. Vậy $x \in H$.

*Các vectơ nghiệm.* Các ma trận sau nằm trong $L$ và là vectơ riêng của mọi $\operatorname{ad} h$. Các chỉ số thỏa mãn $i \neq j$, và trong các hàng có $\varepsilon_i + \varepsilon_j$ ta lấy $i < j$.

| Nghiệm | Vectơ trong $\mathfrak{so}_m$ | Vectơ trong $\mathfrak{sp}_{2n}$ |
| --- | --- | --- |
| $\varepsilon_i - \varepsilon_j$ | $E_{ij} - E_{j'i'}$ | $E_{ij} - E_{j'i'}$ |
| $\varepsilon_i + \varepsilon_j$ | $E_{ij'} - E_{ji'}$ | $E_{ij'} + E_{ji'}$ |
| $-\varepsilon_i - \varepsilon_j$ | $E_{j'i} - E_{i'j}$ | $E_{j'i} + E_{i'j}$ |
| $\varepsilon_i$, $-\varepsilon_i$ | $E_{io} - E_{oi'}$, $E_{i'o} - E_{oi}$, với $m = 2n + 1$ | không có |
| $2\varepsilon_i$, $-2\varepsilon_i$ | không có | $E_{ii'}$, $E_{i'i}$ |

Ta kiểm tra hàng thứ hai. Ma trận $x = E_{ij'} \mp E_{ji'}$ đưa $e_{j'}$ đến $e_i$ và $e_{i'}$ đến $\mp e_j$, và các vectơ cơ sở khác đến $0$. Cặp duy nhất cho một điều kiện là $e_{j'}, e_{i'}$:
$$ B(xe_{j'}, e_{i'}) + B(e_{j'}, xe_{i'}) = B(e_i, e_{i'}) \mp B(e_{j'}, e_j) = 1 \mp B(e_{j'}, e_j) . $$
Trong trường hợp đối xứng $B(e_{j'}, e_j) = 1$, và dấu trên cho $0$. Trong trường hợp thay phiên $B(e_{j'}, e_j) = -1$, và dấu dưới cho $0$. Cả hai vị trí $(i, j')$ và $(j, i')$ có trọng $\varepsilon_i + \varepsilon_j$, nên $x$ là một vectơ riêng. Các hàng khác được kiểm tra theo cùng một cách.

*Không có nghiệm nào khác.* Các hàm trong bảng khác nhau và khác $0$, nên các vectơ này và một cơ sở của $H$ độc lập tuyến tính. Ta đếm các cặp. Ba hàng đầu cho $n(n - 1) + 2 \cdot \tfrac12n(n - 1) = 2n(n - 1)$ vectơ, và các hàng cuối cho thêm $2n$ vectơ trong các trường hợp của chúng. Vậy cùng với $H$ có $2n(n - 1) + n = n(2n - 1)$ phần tử độc lập trong $\mathfrak{so}_{2n}$, và $2n(n - 1) + 2n + n = n(2n + 1)$ trong $\mathfrak{so}_{2n+1}$ và $\mathfrak{sp}_{2n}$. Đây là các số chiều của các đại số (@prop:lalg-classical-dimensions). Vậy các vectơ lập thành một cơ sở của $L$, và mọi nghiệm nằm trong danh sách.
:::

## Đối nghiệm và độ dài

Các đối nghiệm suy ra từ @alg:rtsp-root-spaces. Với $\varepsilon_i$ trong $\mathfrak{so}_{2n+1}$ phép tính là phép tính của @ex:rtsp-root-so3. Theo các phần tử $a_i = E_{ii} - E_{i'i'}$ của $H$ chúng là
$$ h_{\varepsilon_i - \varepsilon_j} = a_i - a_j, \qquad h_{\varepsilon_i + \varepsilon_j} = a_i + a_j, \qquad h_{\varepsilon_i} = 2a_i, \qquad h_{2\varepsilon_i} = a_i . $$ {#eq:rtsp-classical-coroots}
Theo @prop:kill-classical dạng Killing là $(m - 2)\operatorname{tr}(xy)$ trên $\mathfrak{so}_m$ và $(2n + 2)\operatorname{tr}(xy)$ trên $\mathfrak{sp}_{2n}$, và $\operatorname{tr}(a_ia_j) = 2\delta_{ij}$. Vậy $t_{\varepsilon_i}$ là $\tfrac{1}{2(m-2)}a_i$ hoặc $\tfrac{1}{4(n+1)}a_i$, và
$$ (\varepsilon_i, \varepsilon_j) = \frac{\delta_{ij}}{2(m - 2)} \ \text{ trong } \mathfrak{so}_m, \qquad (\varepsilon_i, \varepsilon_j) = \frac{\delta_{ij}}{4(n + 1)} \ \text{ trong } \mathfrak{sp}_{2n} . $$ {#eq:rtsp-classical-form}
Vậy $\varepsilon_1, \dots, \varepsilon_n$ là một cơ sở trực giao của $E$ gồm các vectơ có độ dài bằng nhau. Ta có thể vẽ các nghiệm trong $\mathbb{R}^n$ với các $\varepsilon_i$ là cơ sở chuẩn tắc, sai khác một thừa số chung.

::: example ex:rtsp-so5 (Các nghiệm của $\mathfrak{so}_5$)
Ở đây $n = 2$ và $m = 5$. Tám nghiệm là $\pm\varepsilon_1$, $\pm\varepsilon_2$ và $\pm\varepsilon_1 \pm \varepsilon_2$ (@fig:rtsp-so5), và $2 + 8 = 10 = \dim\mathfrak{so}_5$. Theo @eq:rtsp-classical-form các nghiệm ngắn $\pm\varepsilon_i$ có $(\alpha, \alpha) = \tfrac16$, và các nghiệm dài có $\tfrac13$. Tỉ số của các độ dài là $\sqrt2$. Lấy $\alpha = \varepsilon_2$ và $\beta = \varepsilon_1 - \varepsilon_2$. Dây của $\beta$ dọc theo $\alpha$ là $\varepsilon_1 - \varepsilon_2$, $\varepsilon_1$, $\varepsilon_1 + \varepsilon_2$, nên $r = 0$, $q = 2$ và $\langle\beta, \alpha\rangle = -2$. Điều này khớp với $\beta(2a_2) = -2$. Theo chiều ngược lại $\langle\alpha, \beta\rangle = \varepsilon_2(a_1 - a_2) = -1$. Đối nghiệm của tổng $\alpha + \beta = \varepsilon_1$ là $2a_1$, nhưng $h_\alpha + h_\beta = a_1 + a_2$. Vậy các đối nghiệm không cộng lại như các nghiệm.
:::

::: figure fig:rtsp-so5 {fig=a9-rtsp-so5 width=0.6}
Tám nghiệm của $\mathfrak{so}_5$: bốn nghiệm ngắn $\pm\varepsilon_i$ trên các trục và bốn nghiệm dài $\pm\varepsilon_1 \pm \varepsilon_2$ trên các đường chéo. Dưới mỗi nghiệm là vectơ nghiệm của nó, với $1' = 3$, $2' = 4$ và $o = 5$.
:::

::: example ex:rtsp-sp4 (Các nghiệm của $\mathfrak{sp}_4$)
Tám nghiệm là $\pm2\varepsilon_1$, $\pm2\varepsilon_2$ và $\pm\varepsilon_1 \pm \varepsilon_2$ (@fig:rtsp-sp4). Bây giờ các nghiệm trên các trục dài, với $(\alpha, \alpha) = \tfrac{4}{12} = \tfrac13$, và các nghiệm trên các đường chéo ngắn, với $\tfrac{2}{12} = \tfrac16$. Hình này là hình của $\mathfrak{so}_5$ quay đi $45$ độ, nên các trục và các đường chéo đổi chỗ cho nhau. Chương 9 chỉ ra rằng hai đại số đẳng cấu.
:::

::: figure fig:rtsp-sp4 {fig=a9-rtsp-sp4 width=0.6}
Tám nghiệm của $\mathfrak{sp}_4$: bốn nghiệm dài $\pm2\varepsilon_i$ trên các trục và bốn nghiệm ngắn $\pm\varepsilon_1 \pm \varepsilon_2$ trên các đường chéo. Dưới mỗi nghiệm là vectơ nghiệm của nó, với $1' = 3$ và $2' = 4$.
:::

::: example ex:rtsp-so4 (Các nghiệm của $\mathfrak{so}_4$)
Bốn nghiệm $\pm(\varepsilon_1 - \varepsilon_2)$ và $\pm(\varepsilon_1 + \varepsilon_2)$ nằm trên hai đường thẳng trực giao (@fig:rtsp-so4). Cả tổng và hiệu của hai nghiệm từ hai đường thẳng khác nhau đều không phải là nghiệm, nên các móc giữa hai bản sao của $\mathfrak{sl}_2$ bằng $0$. Cùng nhau chúng có số chiều $6 = \dim\mathfrak{so}_4$. Vậy $\mathfrak{so}_4 = S_{\varepsilon_1 - \varepsilon_2} \oplus S_{\varepsilon_1 + \varepsilon_2}$ là tổng trực tiếp của hai iđêan đẳng cấu với $\mathfrak{sl}_2$. Đây là đẳng cấu của @prop:lalg-so4, đọc từ hình.
:::

::: figure fig:rtsp-so4 {fig=a9-rtsp-so4 width=0.45}
Bốn nghiệm của $\mathfrak{so}_4$ trên hai đường thẳng trực giao. Mỗi đường thẳng thuộc về một iđêan đẳng cấu với $\mathfrak{sl}_2$.
:::

## Các trường hợp nhỏ

- $\mathfrak{so}_2$ có số chiều $1$, nên nó abel và không nửa đơn. Các ma trận $h_1(E_{11} - E_{22})$ là cả đại số, và không có nghiệm nào. Đây là lý do bảng đòi hỏi $n \geq 2$ trong hàng cuối.
- $\mathfrak{so}_3$ có các nghiệm $\pm\varepsilon_1$, và $\mathfrak{sp}_2 = \mathfrak{sl}_2$ có các nghiệm $\pm2\varepsilon_1$. Trong cả hai trường hợp $L = S_\alpha \cong \mathfrak{sl}_2$.

::: check chk:rtsp-classical
1. $\mathfrak{so}_6$ và $\mathfrak{sl}_4$ có bao nhiêu nghiệm? So sánh cả số chiều của $H$.
2. Tìm dây của $\varepsilon_1 - \varepsilon_2$ dọc theo $2\varepsilon_2$ trong $\mathfrak{sp}_4$, và đối chiếu nó với đối nghiệm.
3. Viết ra các vectơ nghiệm của $\mathfrak{so}_4$ cho $\varepsilon_1 + \varepsilon_2$ và $\varepsilon_1 - \varepsilon_2$, và kiểm tra rằng chúng giao hoán.
:::
