---
title: "Đồng nhất thức đa thức và định lý Kaplansky"
source: content/A18-noncommutative-rings/08-polynomial-identities/index.md
source_hash: "a7dee850"
translator: agent
reviewed_by: ""
---

Mọi vành giao hoán đều thỏa phương trình $xy - yx = 0$. Nhiều vành không giao hoán vẫn thỏa một phương trình loại này, với một đa thức không giao hoán thay cho $xy - yx$. Với các ma trận $2 \times 2$, bình phương của $xy - yx$ giao hoán với mọi ma trận. Một đại số có một phương trình như vậy là một PI-đại số. Ta chỉ ra rằng các ma trận $n \times n$ thỏa đồng nhất thức chuẩn bậc $2n$ và không thỏa đồng nhất thức nào có bậc nhỏ hơn. Sau đó, định lý Kaplansky nói rằng một PI-đại số nguyên thủy trái là một vành ma trận trên một vành chia có chiều hữu hạn trên tâm của vành chia đó. Định lý Shirshov về các từ trả lời câu hỏi của Kurosh cho các PI-đại số: một PI-đại số hữu hạn sinh mà mọi phần tử đều đại số thì có chiều hữu hạn. @fig:plyi-opening cho thấy ví dụ đầu tiên.

::: figure fig:plyi-opening {fig=a18-plyi-opening width=0.9}
Với $a = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$ và $b = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, hoán tử $c = ab - ba$ có vết $0$ và định thức $8$, và $c^2 = -8 I$. Với mọi ma trận $2 \times 2$ $a, b$ trên một vành giao hoán, $(ab - ba)^2$ là một ma trận vô hướng (@sec:plyi-opening).
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- xác định xem một đa thức có phải là một đồng nhất thức của một đại số hay không, và đi từ một đồng nhất thức đến một đồng nhất thức đa tuyến tính có bậc không lớn hơn;
- chỉ ra rằng một đại số có chiều nhỏ hơn $m$ thỏa đa thức chuẩn $s_m$, và rằng đại số tự do và đại số Weyl $A_1$ trong đặc số $0$ không thỏa đồng nhất thức nào;
- chứng minh rằng $M_n(k)$ thỏa $s_{2n}$ và không thỏa đồng nhất thức nào có bậc nhỏ hơn $2n$;
- chứng minh định lý Kaplansky về các PI-đại số nguyên thủy trái;
- dùng các từ hồi quy đều (uniformly recurrent word) để chứng minh định lý Shirshov, và giải bài toán Kurosh cho các PI-đại số;
- chỉ ra rằng một iđêan một phía nil của một PI-đại số nửa nguyên tố bằng không.

## Kiến thức cần có

Bạn cần [[free-algebra|đại số tự do]] $k\langle X \rangle$ (A6, @def:talg-free-algebra), [[exterior-algebra|đại số ngoài]] và cơ sở của đại số này (A6, @def:talg-exterior-algebra, @thm:talg-exterior-basis). Bạn cũng cần tích tensor của các đại số (A6, @thm:tnsm-algebra, @prop:tnsm-direct-sums), và định lý Cayley-Hamilton cùng với chứng minh của định lý này (A6, @thm:talg-cayley-hamilton). Bạn cần định thức và [[adjugate|ma trận phụ hợp]] (A1, @eq:det-formula, @def:adjugate). Bạn cần [[jacobson-radical|căn Jacobson]], các [[nil-ideal|iđêan nil]] và các [[nilpotent-ideal|iđêan lũy linh]] (A6, @def:jrad-nil-ideal, @prop:jrad-nil-in-radical, @thm:jrad-artinian-nilpotent), và [[zorns-lemma|bổ đề Zorn]] (A2, @thm:fld-zorn). Từ tập này, bạn cần [[weyl-algebra|đại số Weyl]] (@prop:weya-basis, @prop:weya-operators), lưỡng phân Jategaonkar (@thm:oreq-jategaonkar), các [[semiprime-ring|vành nửa nguyên tố]] (@def:prsr-semiprime, @prop:prsr-semiprime) và cấu trúc của các [[primitive-ring|vành nguyên thủy trái]] (@thm:prmt-structure).
