---
title: "Lát cắt và các phép nới lỏng của chúng"
source: content/C5-data-analysis/09-spectral-clustering/04-spc-cuts.md
source_hash: "bed634db"
translator: agent
reviewed_by: ""
---

Một cách chia tốt một đồ thị thành hai nhóm thì cắt ít trọng số. Lát cắt nhỏ nhất dễ tìm bằng một luồng cực đại, nhưng nó thường chỉ tách ra một đỉnh. Mục này cân bằng lát cắt với kích thước của các nhóm và chỉ ra rằng các vectơ riêng của @sec:spc-laplacians giải một dạng nới lỏng của bài toán cân bằng.

## Lát cắt cân bằng

@fig:spc-cuts cho thấy một đồ thị nhỏ không có trọng số. Hai đồ thị đầy đủ năm đỉnh được nối với nhau bằng hai cạnh, và một lá treo vào một trong hai. Lát cắt nhỏ nhất, có trọng số 1, tách lá ra. Cách chia mà ta nhìn thấy cắt 2 cạnh.

::: definition def:spc-ratio-cut (Lát cắt tỉ lệ)
Với một phân hoạch của $V$ thành các tập khác rỗng $A_1, \dots, A_k$, **lát cắt tỉ lệ** là
$$ \operatorname{RatioCut}(A_1, \dots, A_k) = \sum_{j = 1}^k \frac{w(A_j, \bar A_j)}{\lvert A_j \rvert} . $$
:::

::: lean def:spc-ratio-cut
:::

::: definition def:spc-normalized-cut (Lát cắt chuẩn hóa)
Với một phân hoạch của $V$ thành các tập $A_1, \dots, A_k$ có thể tích dương, **lát cắt chuẩn hóa** là
$$ \operatorname{Ncut}(A_1, \dots, A_k) = \sum_{j = 1}^k \frac{w(A_j, \bar A_j)}{\operatorname{vol} A_j} . $$
:::

::: lean def:spc-normalized-cut
:::

Với hai nhóm, cả hai đều là lát cắt nhân với một mức phạt: $\operatorname{RatioCut}(A, \bar A) = w(A, \bar A) (1 / \lvert A \rvert + 1 / \lvert \bar A \rvert)$, và tương tự với thể tích cho $\operatorname{Ncut}$. Với tổng cố định $\lvert A \rvert + \lvert \bar A \rvert = n$, mức phạt nhỏ nhất khi hai kích thước bằng nhau, nên các nhóm nhỏ phải trả giá. Lát cắt tỉ lệ đo kích thước của một nhóm bằng số đỉnh, còn lát cắt chuẩn hóa đo bằng các cạnh.

::: figure fig:spc-cuts {fig=c5-spc-cuts width=0.95}
Hai đồ thị đầy đủ năm đỉnh, nối với nhau bằng hai cạnh, với một lá ở đồ thị bên trái. Trái: lát cắt nhỏ nhất, có trọng số 1, tách lá ra, với lát cắt tỉ lệ 1.1 và lát cắt chuẩn hóa $46/45 = 1.0222$. Phải: hai nhóm, với một lát cắt có trọng số 2, lát cắt tỉ lệ $11/15 = 0.7333$ và lát cắt chuẩn hóa $23/132 = 0.1742$. Cả hai lát cắt cân bằng đều ưu tiên cách chia bên phải.
:::

Tìm lát cắt chuẩn hóa nhỏ nhất là NP-khó, ngay cả trên đồ thị lưới [@shimalik2000], và tìm lát cắt tỉ lệ nhỏ nhất cũng NP-khó [@vonluxburg2007]. Thay vào đó ta nới lỏng bài toán: ta viết lát cắt thành một dạng toàn phương của một vectơ nhận hai giá trị, rồi cho vectơ nhận giá trị bất kỳ.

## Các phép nới lỏng cho hai nhóm

::: theorem thm:spc-ratio-cut-relaxation (Nới lỏng lát cắt tỉ lệ)
Cho $A \subset V$ với $A \ne \emptyset$ và $\bar A \ne \emptyset$, và cho
$$ f_i = \sqrt{\lvert \bar A \rvert / \lvert A \rvert} \ \text{ for } i \in A, \qquad f_i = - \sqrt{\lvert A \rvert / \lvert \bar A \rvert} \ \text{ for } i \in \bar A . $$
Khi đó $f^{\mathsf T} \mathbf{1} = 0$, $\lVert f \rVert^2 = n$ và $f^{\mathsf T} L f = n \operatorname{RatioCut}(A, \bar A)$. Vậy $\operatorname{RatioCut}(A, \bar A) \ge \lambda_2(L)$ với mọi $A$ như vậy.
:::

::: proof
Đặt $a = \lvert A \rvert$ và $b = \lvert \bar A \rvert$, nên $a + b = n$. Khi đó $f^{\mathsf T} \mathbf{1} = a \sqrt{b / a} - b \sqrt{a / b} = \sqrt{ab} - \sqrt{ab} = 0$ và $\lVert f \rVert^2 = a (b / a) + b (a / b) = n$. Trong @prop:spc-quadratic-forms, các cạnh nằm trong $A$ hoặc nằm trong $\bar A$ cho 0. Mỗi cạnh nối giữa chúng cho
$$ \Big( \sqrt{b / a} + \sqrt{a / b} \Big)^2 = \frac{b}{a} + 2 + \frac{a}{b} = \frac{n}{a} + \frac{n}{b} . $$
Vậy $f^{\mathsf T} L f = w(A, \bar A) \, n \, (1/a + 1/b) = n \operatorname{RatioCut}(A, \bar A)$. Vectơ $\mathbf{1}$ là một vectơ riêng của $L$ ứng với $\lambda_1 = 0$, và $f$ trực giao với nó. Nguyên lý minimax (@thm:man-courant-fischer) cho $\lambda_2(L) \le f^{\mathsf T} L f / f^{\mathsf T} f = \operatorname{RatioCut}(A, \bar A)$.
:::

::: lean thm:spc-ratio-cut-relaxation
:::

::: theorem thm:spc-ncut-relaxation (Nới lỏng lát cắt chuẩn hóa)
Cho $A \subset V$ với $\operatorname{vol} A > 0$ và $\operatorname{vol} \bar A > 0$, và cho
$$ f_i = \sqrt{\operatorname{vol} \bar A / \operatorname{vol} A} \ \text{ for } i \in A, \qquad f_i = - \sqrt{\operatorname{vol} A / \operatorname{vol} \bar A} \ \text{ for } i \in \bar A . $$
Khi đó $f^{\mathsf T} D \mathbf{1} = 0$, $f^{\mathsf T} D f = \operatorname{vol} V$ và $f^{\mathsf T} L f = \operatorname{vol} V \operatorname{Ncut}(A, \bar A)$. Vậy $\operatorname{Ncut}(A, \bar A) \ge \lambda_2(L_{\mathrm{sym}})$ với mọi $A$ như vậy.
:::

::: proof
Chứng minh của @thm:spc-ratio-cut-relaxation vẫn áp dụng được với $a = \operatorname{vol} A$, $b = \operatorname{vol} \bar A$ và $a + b = \operatorname{vol} V$. Giờ đây mỗi tổng theo các đỉnh của một tập tính đỉnh $i$ với trọng số $d_i$, nên $f^{\mathsf T} D \mathbf{1} = a \sqrt{b / a} - b \sqrt{a / b} = 0$ và $f^{\mathsf T} D f = a (b / a) + b (a / b) = \operatorname{vol} V$. Các cạnh nối giữa hai tập cho $f^{\mathsf T} L f = w(A, \bar A) \operatorname{vol} V (1 / a + 1 / b)$. Vậy $R(f) = \operatorname{Ncut}(A, \bar A)$, và @eq:spc-lambda2 cho cận.
:::

::: lean thm:spc-ncut-relaxation
:::

Hai định lý biến một bài toán rời rạc thành một thương của các dạng toàn phương. Lát cắt tỉ lệ nhỏ nhất là giá trị nhỏ nhất của $f^{\mathsf T} L f / f^{\mathsf T} f$ trên các vectơ $f \perp \mathbf{1}$ có dạng hai giá trị đặc biệt. Bỏ dạng đó đi, thì giá trị nhỏ nhất trên mọi $f \perp \mathbf{1}$ là $\lambda_2(L)$, đạt tại một vectơ Fiedler. Cũng vậy, lát cắt chuẩn hóa nhỏ nhất được nới lỏng thành @eq:spc-lambda2, có nghiệm là một vectơ riêng $u$ của $L_{\mathrm{rw}}$, tức là một nghiệm của $L u = \lambda D u$. Đây là phương pháp của Shi và Malik [@shimalik2000].

Cận $\mu_2 \le 2 h(G)$ của D3 (@thm:gmx-cheeger) chính là phép nới lỏng này. Với một đồ thị không có trọng số và một tập $X$ với $s = \lvert X \rvert \le n/2$, ta có $\operatorname{RatioCut}(X, \bar X) = w(X, \bar X) (1/s + 1/(n - s)) \le 2 w(X, \bar X) / s$, nên @thm:spc-ratio-cut-relaxation cho $\mu_2 = \lambda_2(L) \le 2 h(G)$.

Vectơ nới lỏng không nhận hai giá trị, và ta phải làm tròn nó thành một cách chia. Dấu của các phần tử là cách làm tròn đơn giản nhất, và @sec:spc-cheeger đưa ra một cách có bảo đảm. Phép nới lỏng có thể kém: các cận vẫn đúng, nhưng cách chia tốt nhất có thể nằm cao hơn $\lambda_2$ rất xa.

## Trở lại câu lạc bộ karate

Bảng so sánh hai cách chia câu lạc bộ: dấu của vectơ Fiedler của $L$ trong @sec:spc-opening, và cách chia mà các thành viên đã chọn. Các kích thước và các thể tích ghi phía của thành viên 1 trước.

| cách chia | lát cắt | kích thước | thể tích | RatioCut | Ncut |
| --- | --- | --- | --- | --- | --- |
| dấu của vectơ Fiedler | 10 | 15, 19 | 66, 90 | 1.1930 | 0.2626 |
| hai câu lạc bộ | 11 | 17, 17 | 81, 75 | 1.2941 | 0.2825 |

Các cận của hai định lý là $\lambda_2(L) = 0.4685$ và $\lambda_2(L_{\mathrm{sym}}) = 0.1323$, thấp hơn nhiều so với cả hai. Các thành viên không chọn lát cắt nhỏ nhất: cách chia của họ cắt thêm một mối quan hệ so với cách chia theo dấu. Cách chia theo dấu sai ở các thành viên 3 và 9, còn tập quét của @sec:spc-cheeger chỉ sai ở thành viên 9; cả hai thành viên này đều có nhiều mối quan hệ với cả hai nhóm.

## Nhiều hơn hai nhóm

Với một phân hoạch $A_1, \dots, A_k$, cho $H$ là ma trận $n \times k$ với $h_{ij} = 1 / \sqrt{\lvert A_j \rvert}$ khi $i \in A_j$ và $h_{ij} = 0$ trong các trường hợp còn lại. Các cột của nó trực chuẩn, và lập luận của @thm:spc-ratio-cut-relaxation cho $\operatorname{RatioCut}(A_1, \dots, A_k) = \operatorname{tr}(H^{\mathsf T} L H)$. Cho $H$ là một ma trận bất kỳ với $H^{\mathsf T} H = I_k$. Khi đó giá trị nhỏ nhất của vết là $\lambda_1 + \dots + \lambda_k$ của $L$, đạt được khi các cột của $H$ là các vectơ riêng ứng với các trị riêng này (@eq:eym-trace-max cho $-L$, và @exr:spc-kway-ratio).

Nếu thay vào đó $h_{ij} = 1 / \sqrt{\operatorname{vol} A_j}$, thì $H^{\mathsf T} D H = I_k$ và $\operatorname{Ncut}(A_1, \dots, A_k) = \operatorname{tr}(H^{\mathsf T} L H)$. Đặt $T = D^{1/2} H$. Khi đó $T^{\mathsf T} T = I_k$ và vết là $\operatorname{tr}(T^{\mathsf T} L_{\mathrm{sym}} T)$. Bài toán nới lỏng đòi hỏi $k$ vectơ riêng của $L_{\mathrm{sym}}$ ứng với $k$ trị riêng nhỏ nhất của nó (@exr:spc-kway-ncut). Ma trận $H$ hay $T$ nới lỏng không phải là một ma trận gồm các vectơ chỉ thị, và @sec:spc-algorithm làm tròn nó bằng k-means trên các hàng của nó.

::: check chk:spc-cuts
1. Hãy tính lát cắt tỉ lệ và lát cắt chuẩn hóa của cách chia một đường đi bốn đỉnh thành hai nửa.
2. Vì sao lát cắt nhỏ nhất, khi không có mức phạt, lại thường tách ra chỉ một đỉnh?
3. Vectơ riêng nào giải bài toán lát cắt chuẩn hóa nới lỏng cho hai nhóm, và nó thỏa mãn phương trình nào?
:::
