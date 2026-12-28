---
title: "Định lý chỉ số"
source: content/G14-cohomology-of-schemes/07-riemann-roch-surfaces/06-rrsf-index.md
source_hash: "d7c9dc30"
translator: agent
reviewed_by: ""
---

## Tương đương số

Cho $X$ là một mặt. Một ước $D$ được gọi là *tầm thường về số* nếu $D \cdot C = 0$ với mỗi đường cong $C$ trên $X$. Khi đó $D \cdot D' = 0$ với mọi ước $D'$, vì mỗi $D'$ là một hiệu của hai ước hữu hiệu.

::: definition def:rrsf-numerical (Tương đương số) {lean="none: Mathlib không có nhóm Picard của một lược đồ"}
Hai ước $D$ và $D'$ trên một mặt có quan hệ **tương đương số** nếu $D - D'$ là tầm thường về số. Ta viết $D \equiv D'$. Nhóm $\operatorname{Num} X$ là thương của $\operatorname{Pic} X$ theo các lớp tầm thường về số.
:::

Phép ghép cặp được xác định trên $\operatorname{Num} X$, và ở đó chỉ có $0$ trực giao với mọi phần tử. Nhóm này không có phần xoắn: nếu $nD \equiv 0$ với $n \neq 0$ thì $n(D \cdot C) = 0$ với mỗi đường cong $C$, nên $D \equiv 0$.

Các thớ là ví dụ đầu tiên. Cho $f : X \to T$ là một cấu xạ toàn ánh đến một đường cong xạ ảnh trơn liên thông $T$, và cho $\mathfrak{a}$ là một ước trên $T$. Với một đường cong $C$ trên $X$, hoặc $f(C)$ là một điểm, hoặc $C \to T$ là hữu hạn (@lem:rrcv-finite). Theo @prop:rrcv-pullback,
$$ f^\ast\mathfrak{a} \cdot C = \deg(C \to T)\deg\mathfrak{a} , $$ {#eq:rrsf-fibres}
trong đó bậc của một ánh xạ hằng là $0$. Vậy lớp của $f^\ast\mathfrak{a}$ trong $\operatorname{Num} X$ chỉ phụ thuộc vào $\deg\mathfrak{a}$, và mọi thớ của $f$ là tương đương số với nhau. Tương đương tuyến tính thì mịn hơn. Cho $X = T' \times T$ với hai đường cong như vậy, trong đó $T$ không hữu tỉ, gọi $f$ là phép chiếu thứ hai, và cho $P \neq Q$ là các điểm của $T$. Khi đó $f^\ast P \not\sim f^\ast Q$, vì các thu hẹp lên $\{x\} \times T \cong T$ là $P$ và $Q$, và $P - Q$ không là ước của một hàm nào trên $T$.

## Định lý

Một thiết diện siêu phẳng là dương. Phát biểu tiếp theo, **định lý chỉ số Hodge**, nói rằng mọi thứ trực giao với nó đều âm.

::: theorem thm:rrsf-hodge-index (Định lý chỉ số Hodge) {lean="none: Mathlib không có phép ghép cặp giao trên một mặt"}
Cho $H$ là một ước dồi dào trên một mặt $X$, và cho $D$ là một ước với $D \cdot H = 0$. Khi đó $D^2 \leq 0$. Nếu $D^2 = 0$ thì $D$ là tầm thường về số.
:::

::: proof
*Trường hợp $D^2 > 0$ là không thể xảy ra.* Với $n$ đủ lớn, ước $H' = D + nH$ là dồi dào. Thật vậy, $\mathcal{O}_X(D + n_1H)$ được sinh bởi các lát cắt toàn cục với một $n_1$ nào đó, và $\mathcal{O}_X(n_2H)$ là rất dồi dào với một $n_2$ nào đó. Hai họ lát cắt cho ta một cấu xạ đến một tích của hai không gian xạ ảnh, và nó là một phép nhúng đóng vì thành phần thứ hai của nó là một phép nhúng đóng. Theo phép nhúng Segre (@prop:prj-segre), tích tensor là rất dồi dào. Bây giờ $D \cdot H' = D^2 > 0$. Theo @cor:rrsf-effective, một bội $mD$ nào đó với $m \geq 1$ là tương đương tuyến tính với một ước hữu hiệu $C \neq 0$. Theo @cor:rrsf-positive, $mD \cdot H = C \cdot H > 0$. Điều này mâu thuẫn với $D \cdot H = 0$.

*Trường hợp $D^2 = 0$.* Giả sử $D \cdot G \neq 0$ với một ước $G$ nào đó. Đặt $G' = (H^2)G - (G \cdot H)H$. Khi đó $G' \cdot H = 0$, và $D \cdot G' = H^2(D \cdot G) \neq 0$. Với mỗi số nguyên $n$, ước $nD + G'$ trực giao với $H$, và
$$ (nD + G')^2 = 2n(D \cdot G') + G'^2 . $$
Với một $n$ nào đó, số này là dương, và theo trường hợp thứ nhất, điều này không thể xảy ra.
:::

::: corollary cor:rrsf-hodge-inequality (Bất đẳng thức) {lean="none: Mathlib không có phép ghép cặp giao trên một mặt"}
Cho $H$ là một ước dồi dào và $D$ là một ước bất kỳ trên một mặt $X$.

1. Ta có $(D \cdot H)^2 \geq D^2H^2$. Đẳng thức xảy ra khi và chỉ khi $(H^2)D \equiv (D \cdot H)H$.
2. Cho $V$ là một không gian con của $\operatorname{Num} X \otimes \mathbb{R}$, sinh bởi các lớp của hữu hạn ước, trong đó có $H$. Khi đó dạng trên $V$ có ký số $(1, \dim V - 1)$.
3. Nếu $M$ là một ước với $M^2 > 0$ thì từ $M \cdot D = 0$ suy ra $D^2 \leq 0$, và $D^2 = 0$ chỉ khi $D \equiv 0$.
:::

::: proof

1. Ước $D' = (H^2)D - (D \cdot H)H$ trực giao với $H$, và $D'^2 = H^2\bigl(H^2D^2 - (D \cdot H)^2\bigr)$. Định lý nói rằng số này không lớn hơn $0$, và bằng $0$ chỉ khi $D' \equiv 0$. Hãy chia cho $H^2 > 0$.
2. Gọi $V_{\mathbb{Q}}$ là không gian sinh bởi các lớp đó trên $\mathbb{Q}$. Theo định lý, dạng này là xác định âm trên phần bù trực giao của $H$ trong $V_{\mathbb{Q}}$. Một cơ sở trực giao của phần bù này cùng với $H$ là một cơ sở trực giao trên $\mathbb{Q}$ với một bình phương dương, và mọi bình phương khác đều âm. Nó cũng là một cơ sở trên $\mathbb{R}$: một dạng hữu tỉ có định thức khác không vẫn không suy biến.
3. Giả sử $D \not\equiv 0$ và $D^2 \geq 0$. Các lớp của $M$ và $D$ sinh ra một mặt phẳng, và $(xM + yD)^2 = x^2M^2 + y^2D^2 \geq 0$ với mọi $x, y \in \mathbb{R}$. Một trong các vectơ này khác $0$ và trực giao với $H$. Theo phần 2, áp dụng cho không gian $V$ sinh bởi $H$, $M$ và $D$, bình phương của nó là âm. Đây là một mâu thuẫn.
:::

Vậy $\operatorname{Num} X \otimes \mathbb{R}$ có một phương dương (@fig:rrsf-index). Các lớp với $D^2 > 0$ tạo thành một nón có hai nửa, và $D \cdot H$ là dương trên một nửa và âm trên nửa kia. Theo @cor:rrsf-effective, mỗi ước có lớp nằm trong nửa thứ nhất có một bội hữu hiệu.

::: figure fig:rrsf-index {fig=g14-rrsf-index width=0.95}
Nón $D^2 = 0$ trong một không gian $\operatorname{Num} X \otimes \mathbb{R}$ có số chiều $3$. Lớp $H$ nằm bên trong một nửa. Mặt phẳng $H^\perp$ chỉ gặp nón tại $0$, và mọi lớp khác của nó có bình phương âm. Các phần vẽ nét đứt là các phần bị che khuất.
:::

::: example ex:rrsf-index (Một bình phương dương)
Trên mặt bậc hai, dạng này là $2ab$ theo các tọa độ của $\mathcal{O}(a, b)$, với ký số $(1, 1)$. Với $H = \mathcal{O}(1, 1)$ và $D = \mathcal{O}(a, b)$, bất đẳng thức là $(a + b)^2 \geq 4ab$. Trên mặt phẳng được nổ tại $r$ điểm, dạng này là $a^2 - \sum_i b_i^2$, với ký số $(1, r)$.
:::

## Định lý Néron và Severi

Hai bó khả nghịch trên $X$ là *tương đương đại số* nếu có một dãy các họ nối chúng với nhau. Mỗi họ là một bó khả nghịch trên $X \times T$ với một lược đồ liên thông $T$ thuộc loại hữu hạn trên $k$. Mỗi bước đi từ thu hẹp của bó này tại một điểm đóng của $T$ đến thu hẹp của nó tại một điểm đóng khác. Các lớp tương đương đại số với $0$ tạo thành một nhóm con $\operatorname{Pic}^0 X$.

::: definition def:rrsf-neron-severi (Nhóm Néron-Severi) {lean="none: Mathlib không có nhóm Picard của một lược đồ"}
**Nhóm Néron-Severi** của một mặt $X$ là $\operatorname{NS}(X) = \operatorname{Pic} X/\operatorname{Pic}^0 X$.
:::

::: theorem thm:rrsf-neron-severi (Néron và Severi) {lean="none: được phát biểu ở đây, không được chứng minh"}
Nhóm $\operatorname{NS}(X)$ là hữu hạn sinh.
:::

Ta phát biểu định lý này và không chứng minh nó. Đây là Định lý 2 ở trang 145 của [@neron1952], cho các đa tạp xạ ảnh có số chiều bất kỳ và trong mọi đặc số. Hai bó tương đương đại số thì tương đương số, và $D \equiv 0$ khi và chỉ khi một bội $mD$ nào đó với $m \geq 1$ là tương đương đại số với $0$ [@kleiman2005, Định lý 6.3]. Ta cũng trích dẫn điều này mà không chứng minh. Vậy $\operatorname{Num} X$ là thương của $\operatorname{NS}(X)$ theo phần xoắn, và kết hợp với định lý trên, ta thấy rằng nhóm này là một nhóm tự do có hạng hữu hạn. Hạng này được gọi là số Picard. Không có chứng minh nào trong chương này dùng các kết quả ấy: vì lý do này mà phần 2 của @cor:rrsf-hodge-inequality nói về hữu hạn ước.

Với một số mặt, ta có thể thấy toàn bộ nhóm này.

::: example ex:rrsf-neron-severi (Mặt phẳng, mặt bậc hai và các phép nổ)
Giả sử phép ghép cặp trên $\operatorname{Pic} X$ không suy biến. Khi đó $\operatorname{Pic} X = \operatorname{Num} X$, và theo kết quả thứ nhất được trích dẫn, $\operatorname{NS}(X)$ nằm giữa hai nhóm này. Vậy cả ba nhóm trùng nhau.

Giả thiết này đúng với $\mathbb{P}^2_k$, trong đó $\operatorname{Pic} = \mathbb{Z}L$ và $L^2 = 1$. Trên mặt bậc hai, phần bù của $F \cup G$ là $\mathbb{A}^2_k$, có nhóm lớp bằng $0$, nên $F$ và $G$ sinh ra $\operatorname{Pic}$ (@prop:lbd-open). Theo @eq:rrsf-quadric, chúng độc lập, và phép ghép cặp có ma trận $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. Nếu giả thiết này đúng với $X$ thì nó cũng đúng với phép nổ của $X$ tại một điểm, theo @thm:rrsf-blow-up: ma trận có thêm một phần tử $-1$ trên đường chéo. Vậy mặt phẳng được nổ tại $r$ điểm có số Picard $r + 1$.
:::

::: check chk:rrsf-index

1. Cho $D$ là một ước trên mặt bậc hai với $D \cdot \mathcal{O}(1, 1) = 0$. Lớp của $D$ là gì, và $D^2$ bằng bao nhiêu?
2. Cho $H$ là một ước dồi dào và $C$ là một ước hữu hiệu với $C^2 = 0$ và $C \neq 0$. Số $C \cdot H$ có thể bằng $0$ không?
3. Trên một mặt, giả sử $D^2 > 0$ và $D'^2 > 0$. Chỉ ra rằng $D \cdot D' \neq 0$.
:::
