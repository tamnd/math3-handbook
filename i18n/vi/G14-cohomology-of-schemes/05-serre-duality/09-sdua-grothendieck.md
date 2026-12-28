---
title: "Đối ngẫu cho một cấu xạ"
source: content/G14-cohomology-of-schemes/05-serre-duality/09-sdua-grothendieck.md
source_hash: "ab96ef89"
translator: agent
reviewed_by: ""
---

## Cái gì vẫn đúng cho các họ

Bó đối ngẫu hóa gắn với một lược đồ trên một trường. Trong các họ, trường trở thành một lược đồ $S$, và $X \to \operatorname{Spec} k$ trở thành một cấu xạ riêng $f : X \to S$. Ta phát biểu định lý tổng quát, tức là định lý **đối ngẫu Grothendieck**, mà không chứng minh. Định lý này thuộc về các phạm trù dẫn xuất. Với một lược đồ $X$, gọi $D_{qc}(X)$ là phạm trù các phức gồm các $\mathcal{O}_X$-môđun có các bó đối đồng điều tựa mạch lạc, trong đó các tựa đẳng cấu được nghịch đảo. Số mũ $+$ hoặc $-$ có nghĩa là đối đồng điều bằng $0$ ở mọi bậc đủ thấp hoặc ở mọi bậc đủ cao. Các chữ $R$ và $L$ chỉ các hàm tử dẫn xuất.

::: theorem thm:sdua-grothendieck (Đối ngẫu Grothendieck, chỉ phát biểu) {lean="none: không có trong Mathlib ở phiên bản được cố định"}
Cho $S$ là một lược đồ Noether, cho $X$ và $Y$ là các lược đồ tách có kiểu hữu hạn trên $S$, và cho $f : X \to Y$ là một cấu xạ riêng trên $S$.

1. Hàm tử $Rf_\ast : D_{qc}(X) \to D_{qc}(Y)$ có một liên hợp phải. Trên $D^+_{qc}(Y)$, ta viết $f^!$ cho liên hợp phải này.
2. Với $\mathcal{K} \in D^-_{qc}(X)$ có các bó đối đồng điều mạch lạc và $\mathcal{M} \in D^+_{qc}(Y)$, có một đẳng cấu $Rf_\ast R\mathcal{H}om(\mathcal{K}, f^!\mathcal{M}) \cong R\mathcal{H}om(Rf_\ast\mathcal{K}, \mathcal{M})$.
3. Nếu $f$ là hữu hạn thì $f_\ast f^!\mathcal{M} = R\mathcal{H}om(f_\ast\mathcal{O}_X, \mathcal{M})$. Nếu $f$ là trơn với số chiều tương đối $d$ thì $f^!\mathcal{M} \cong f^\ast\mathcal{M} \otimes \omega_{X/Y}[d]$, trong đó $[d]$ dịch một phức sang trái $d$ vị trí.
:::

Định lý này là của Grothendieck. Dạng ở trên có trong dự án Stacks [@stacksproject2026], Tag 0A9E cho phần 1 và Tag 0AU3 cho các phần còn lại.

Với $Y = \operatorname{Spec} k$ và $\mathcal{M} = k$, phức $f^!k$ thay thế cho bó đối ngẫu hóa. Nếu $X$ là Cohen-Macaulay với mọi thành phần có số chiều $n$ thì phức này là $\omega^\circ_X[n]$, và phần 2 chính là @thm:sdua-duality. Với hai mặt phẳng của Mục 5.1, phức này có hai bó đối đồng điều: $\omega_{Y_1} \oplus \omega_{Y_2}$ ở bậc $-2$ và $k(P)$ ở bậc $-1$. Đó là hai bó trong @eq:sdua-planes-omega. Vậy khi dùng các phức, mọi lược đồ xạ ảnh đều có một đối ngẫu ở mọi bậc. Phần 3 với $f$ hữu hạn là @prop:sdua-finite, bây giờ ở mọi bậc.

Cuốn sách này chỉ dùng những gì nó chứng minh. Các chương sau dùng định lý đối ngẫu cho các đường cong và các mặt xạ ảnh trơn trên một trường, vết được tính qua các thặng dư, và @prop:sdua-finite.

::: check chk:sdua-grothendieck

1. Cho $f : X \to \operatorname{Spec} k$ là trơn và xạ ảnh với số chiều tương đối $n$. Lấy $\mathcal{K} = \mathcal{E}$ tự do địa phương trong phần 2, và đọc ra tính đối ngẫu của @cor:sdua-smooth.
2. Cho $X \subseteq P = \mathbb{P}^N_k$ là một lược đồ con đóng có số chiều $n$ với phép nhúng $i$. Dùng $(gi)^! = i^!g^!$ với $g : P \to \operatorname{Spec} k$ để tìm các bó đối đồng điều của $(gi)^!k$.
:::
