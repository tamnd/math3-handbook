---
title: "Môđun trên một miền Dedekind"
source: content/A7-commutative-algebra/10-valuations-dedekind/07-dede-modules.md
source_hash: "3457fa2e"
translator: agent
reviewed_by: ""
---

Trên một miền iđêan chính, một môđun hữu hạn sinh không xoắn là tự do (A4, @cor:snf-torsion-free). Trên $\mathbb{Z}[\sqrt{-5}]$, iđêan $P$ không xoắn và không tự do. Mục này tìm tất cả các môđun hữu hạn sinh không xoắn trên một miền Dedekind. Nhóm lớp là bất biến mới duy nhất. A6 đã phát biểu kết quả này cho các vành số nguyên mà không chứng minh (A6, @thm:proj-steinitz).

Như trong A6, ta viết $R$ cho vành. Nó là một miền Dedekind có trường các thương $K$. Một môđun $M$ là *không xoắn* khi $am = 0$ với $a \in R$ và $m \in M$ kéo theo $a = 0$ hoặc $m = 0$. *Hạng* của nó là $\dim_K(K \otimes_R M)$.

::: proposition prop:dede-torsion-free (Môđun không xoắn là tổng các iđêan)
Cho $M$ là một $R$-môđun hữu hạn sinh không xoắn có hạng $n$. Khi đó $M \cong I_1 \oplus \dots \oplus I_n$ với các iđêan khác không $I_i$ nào đó của $R$, và $M$ xạ ảnh. Ngược lại, mọi $R$-môđun xạ ảnh đều không xoắn.
:::

::: proof
Vì $M$ không xoắn, ánh xạ $M \to K \otimes_R M \cong K^n$ vào địa phương hóa là đơn ánh, và ảnh của nó sinh ra $K^n$. Ta dùng quy nạp theo $n$. Với $n = 0$, ta có $M = 0$. Với $n \ge 1$, cho $I \subseteq K$ là ảnh của $M$ qua tọa độ cuối cùng $K^n \to K$. Nó hữu hạn sinh và khác không, nên nó là một iđêan phân. Theo @thm:dede-invertible và @lem:dede-invertible, nó xạ ảnh, nên dãy $0 \to M' \to M \to I \to 0$ chẻ ra, và $M \cong M' \oplus I$. Hạt nhân $M'$ không xoắn, và hữu hạn sinh vì $R$ là vành Noether. Hạng của nó là $n - 1$ theo tính khớp của địa phương hóa. Theo giả thiết quy nạp, $M$ là một tổng của $n$ iđêan phân khác không. Mỗi iđêan phân đó xạ ảnh và đẳng cấu với một iđêan của $R$. Vậy $M$ xạ ảnh (A6, @prop:proj-direct-sum).

Một môđun xạ ảnh là một môđun con của một môđun tự do, và $R$ là một miền nguyên, nên nó không xoắn.
:::

::: lean prop:dede-torsion-free
:::

::: proposition prop:dede-sum (Tổng của hai iđêan)
Với các iđêan phân khác không $I$ và $J$ của $R$, ta có $I \oplus J \cong R \oplus IJ$.
:::

::: proof
Nhân $J$ với một phần tử khác không của $R$ chỉ thay hai vế bằng các môđun đẳng cấu, nên cho $J \subseteq R$. Theo @prop:dede-crt, có một $\lambda \in I^{-1}$ khác không với $v_{\mathfrak{p}}(\lambda) = v_{\mathfrak{p}}(I^{-1})$ với mọi iđêan nguyên tố $\mathfrak{p}$ chia hết $J$. Khi đó $I' = \lambda I$ là một iđêan của $R$, và không iđêan nguyên tố nào chia hết cả $I'$ và $J$. Vậy $I' + J = R$. Ánh xạ
$$ I' \oplus J \to R, \qquad (a, b) \mapsto a + b $$
là toàn ánh, và hạt nhân của nó là $\{(c, -c) : c \in I' \cap J\} \cong I' \cap J$. Đây là $I'J$, vì hai iđêan nguyên tố cùng nhau. Vì $R$ tự do, dãy này chẻ ra, và $I \oplus J \cong I' \oplus J \cong R \oplus I'J \cong R \oplus IJ$.
:::

::: lean prop:dede-sum
:::

@fig:dede-steinitz cho thấy trường hợp $P \oplus Q$. Với $I = J = P$, ta được $P \oplus P \cong R \oplus P^2 = R \oplus 2R \cong R^2$, điều mà A6 đã tìm ra bằng tay (A6, @thm:proj-ideal-not-free).

::: figure fig:dede-steinitz {fig=a7-dede-steinitz width=0.95}
Hai cặp dàn có tổng đẳng cấu, với $R = \mathbb{Z}[\sqrt{-5}]$: $P \oplus Q \cong R \oplus PQ$, trong đó $PQ = (1 + \sqrt{-5})$. Các điểm tô đặc thuộc về iđêan, và các điểm rỗng là phần còn lại của $R$. Các chỉ số là $2$ và $3$ trong cặp thứ nhất, và là $1$ và $6$ trong cặp thứ hai, có cùng một tích.
:::

::: theorem thm:dede-steinitz (Steinitz)
Cho $R$ là một miền Dedekind có trường các thương $K$.

1. Với các iđêan khác không $J$ và $J'$, ta có $J \oplus J' \cong R \oplus JJ'$.
2. Một $R$-môđun hữu hạn sinh $M \ne 0$ là xạ ảnh đúng khi nó không xoắn. Khi đó $M \cong R^{n-1} \oplus J$ với một $n \ge 1$ và một iđêan khác không $J$ nào đó.
3. Ta có $R^{n-1} \oplus J \cong R^{m-1} \oplus J'$ đúng khi $n = m$ và $J' = \lambda J$ với một $\lambda \in K$ khác không nào đó.
:::

::: proof
Phần 1 là một trường hợp của @prop:dede-sum, và từ @prop:dede-torsion-free nó cho phần 2 bằng quy nạp theo hạng.

Với phần 3, phép nhân với $\lambda$ là một đẳng cấu $J \cong \lambda J$, và điều này cho một chiều. Ngược lại, cho $f \colon M \to M'$ là một đẳng cấu, với $M = R^{n-1} \oplus J \subset K^n$ và $M' = R^{m-1} \oplus J' \subset K^m$. Các hạng là $n$ và $m$, nên $n = m$. Ánh xạ $f$ mở rộng thành một đẳng cấu $K$-tuyến tính $K^n \to K^n$, có ma trận $U$ và $\det U \ne 0$. Với một môđun con $M$ của $K^n$, cho $D(M)$ là $R$-môđun con của $K$ sinh bởi mọi $\det(m_1, \dots, m_n)$ với các cột $m_i \in M$. Với $M = R^{n-1} \oplus J$, ta có $D(M) = J$. Thật vậy, mỗi hạng tử của định thức có đúng một nhân tử từ hàng cuối, nằm trong $J$, còn các nhân tử khác nằm trong $R$. Ngoài ra $\det(e_1, \dots, e_{n-1}, ce_n) = c$ với $c \in J$. Tương tự, $D(M') = J'$. Vì $\det(Um_1, \dots, Um_n) = \det U \cdot \det(m_1, \dots, m_n)$ và $f(M) = M'$, ta được $J' = \det U \cdot J$.
:::

::: lean thm:dede-steinitz
:::

Vậy một môđun hữu hạn sinh không xoắn $M \ne 0$ được xác định bởi hạng của nó và một lớp trong $\operatorname{Cl}(R)$, gọi là *lớp Steinitz* của nó. Môđun này tự do đúng khi lớp đó tầm thường. Mọi cặp gồm một hạng $n \ge 1$ và một lớp đều xuất hiện. Định lý này giữ lời hứa của A6: vành các số nguyên của một trường số là một miền Dedekind theo @prop:dede-closure, nên @thm:proj-steinitz là trường hợp $R = \mathcal{O}_L$.

Một môđun hữu hạn sinh $M$ có xoắn cũng chẻ ra. Các phần tử xoắn của nó tạo thành một môđun con $T(M)$, và $M/T(M)$ không xoắn, nên nó xạ ảnh và $M \cong T(M) \oplus M/T(M)$. Môđun $T(M)$ là một tổng trực tiếp của các môđun $R/\mathfrak{p}^n$. Thật vậy, nó hữu hạn sinh, nên nó bị triệt tiêu bởi một $a \in R$ khác không nào đó. Vậy nó là một môđun trên địa phương hóa của $R$ tại hữu hạn iđêan nguyên tố chứa $a$, và địa phương hóa này là một miền iđêan chính theo @exr:dede-semilocal. Ở đó A4, @thm:snf-elementary áp dụng được. @fig:dede-map cho thấy các kết quả của chương phụ thuộc vào nhau như thế nào.

::: figure fig:dede-map {fig=a7-dede-map width=0.95}
Các kết quả chính. Hàng trên, từ trái sang phải: vành định giá, vành định giá rời rạc và miền Dedekind, cùng điều kiện cho mỗi bước. Phía dưới là những gì suy ra với một miền Dedekind: các iđêan của nó khả nghịch, chúng phân tích thành các iđêan nguyên tố, nhóm lớp đo chúng, và nhóm lớp phân loại các môđun không xoắn.
:::

::: check chk:dede-modules
1. Trên $R = \mathbb{Z}[\sqrt{-5}]$, môđun $P \oplus Q \oplus Q'$ có tự do không?
2. Có bao nhiêu lớp đẳng cấu các $\mathbb{Z}[\sqrt{-5}]$-môđun xạ ảnh có hạng $5$?
3. Từ @thm:dede-steinitz, chứng minh rằng $R \oplus J \cong R \oplus J'$ kéo theo $J \cong J'$.
:::
