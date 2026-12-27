---
title: "Những nhóm con nào phải tồn tại?"
source: content/A15-finite-group-theory/03-schur-zassenhaus-hall/01-schz-opening.md
source_hash: "ac3f717a"
translator: agent
reviewed_by: ""
---

Theo định lý Lagrange, cấp của một nhóm con là ước của cấp của nhóm. Điều ngược lại không đúng. Nhóm thay phiên $A_5$ có cấp 60, và nó có các nhóm con cấp 1, 2, 3, 4, 5, 6, 10, 12 và 60. Các ước 15, 20 và 30 bị thiếu. Định lý Sylow giải thích vì sao 3, 4 và 5 có trong danh sách. Các số này là các lũy thừa lớn nhất của các số nguyên tố trong 60. Nhưng định lý ấy không nói gì về 12, 15 và 20, là tích của hai lũy thừa như thế.

Bây giờ lấy một nhóm khác cấp 60, là tích $S_3 \times D_5$ của nhóm các phép đối xứng của một tam giác và nhóm các phép đối xứng của một ngũ giác. Nhóm này có đủ tất cả: $S_3 \times \langle s \rangle$ cấp 12 với một phép phản xạ $s$ của ngũ giác, $\mathbb{Z}/3 \times \mathbb{Z}/5$ cấp 15, và $\langle t \rangle \times D_5$ cấp 20 với một phép phản xạ $t$ của tam giác. @fig:schz-opening so sánh hai nhóm.

Điểm khác nhau là $S_3 \times D_5$ [[solvable-group|giải được]] còn $A_5$ thì không. Chương này cho thấy rằng các nhóm giải được cư xử đối với các tập số nguyên tố giống như mọi nhóm cư xử đối với một số nguyên tố. Hơn thế nữa, chính cách cư xử này làm cho một nhóm là giải được.

## Các tập số nguyên tố

Cho $\pi$ là một tập các số nguyên tố, và gọi $\pi'$ là tập tất cả các số nguyên tố còn lại. Một số nguyên dương là một *$\pi$-số* nếu mọi ước nguyên tố của nó thuộc $\pi$. Vậy 1 là một $\pi$-số với mọi $\pi$. Một *$\pi$-nhóm* là một nhóm có cấp là một $\pi$-số. Với $\pi = \{p\}$, đây là một [[p-group|p-nhóm]], và ta viết $p'$ thay cho $\{p\}'$. Hai số nguyên dương *nguyên tố cùng nhau* nếu chúng không có ước nguyên tố chung.

Các chứng minh của chương này đếm các cấp hết lần này đến lần khác. Hai bổ đề sau gom lại những gì chúng cần.

::: lemma lem:schz-dedekind (Quy tắc Dedekind) {lean="none: Mathlib có quy tắc này dưới dạng luật modular của dàn các nhóm con"}
Cho $A$, $B$ và $C$ là các nhóm con của $G$ với $A \le C$. Khi đó $AB \cap C = A(B \cap C)$.
:::

::: proof
Vế phải nằm trong $AB$ và trong $C$. Ngược lại, cho $c = ab$ với $c \in C$, $a \in A$ và $b \in B$. Khi đó $b = a^{-1}c \in C$, nên $c \in A(B \cap C)$.
:::

::: lemma lem:schz-coprime-index (Các cấp và chỉ số nguyên tố cùng nhau) {lean="none: các sự kiện đếm nhỏ, Mathlib có một số phần dưới nhiều tên khác nhau"}
Cho $H$, $K$ và $N$ là các nhóm con của một nhóm hữu hạn $G$.

1. Nếu $|H|$ và $|K|$ nguyên tố cùng nhau, thì $H \cap K = 1$ và $|HK| = |H|\,|K|$.
2. Nếu $|G : H|$ và $|G : K|$ nguyên tố cùng nhau, thì $G = HK$ và $|G : H \cap K| = |G : H|\,|G : K|$.
3. Cho $N$ chuẩn tắc, và cho $|N|$ nguyên tố cùng nhau với $|G : N|$. Khi đó $N$ chứa mỗi nhóm con của $G$ có cấp là ước của $|N|$. Một nhóm con $H$ là một phần bù của $N$ khi và chỉ khi $|H| = |G : N|$.
:::

::: proof
Ta dùng công thức tích $|HK| = |H|\,|K|/|H \cap K|$, xem @eq:cos-product-formula.

1. Cấp của $H \cap K$ là ước của $|H|$ và của $|K|$, nên nó bằng 1.
2. Chỉ số $|G : H \cap K|$ là một bội của $|G : H|$ và của $|G : K|$, do đó là một bội của tích của chúng. Vậy $|H \cap K| \le |H|\,|K|/|G|$. Công thức tích cho $|HK| \ge |G|$. Vậy $HK = G$, và mọi chỗ đều có dấu bằng.
3. Cho $U \le G$, và giả sử $|U|$ là ước của $|N|$. Ảnh của $U$ trong $G/N$ có cấp là ước của cả $|N|$ và $|G : N|$. Vậy ảnh ấy tầm thường, và $U \le N$. Nếu $H$ là một phần bù, thì $H \cong G/N$ có cấp $|G : N|$. Ngược lại, nếu $|H| = |G : N|$, thì $N \cap H = 1$ và $|NH| = |G|$ theo phần 1.
:::

Phần 3 nói rằng một phần bù của một $N$ như thế chỉ là một nhóm con có cấp đúng, không hơn. Nó không nói rằng phần bù tồn tại.

::: example ex:schz-no-fifteen (Các cấp bị thiếu của $A_5$)
Cho $H \le A_5$ có chỉ số 3 hoặc 4. Tác động lên các lớp kề của $H$ là một đồng cấu từ $A_5$ đến $S_3$ hoặc $S_4$ (@prop:act-coset-action). Nó không tầm thường, vì tác động này bắc cầu. Vì $A_5$ là nhóm đơn, hạt nhân bằng 1. Nhưng 60 lớn hơn $|S_4| = 24$. Vậy $A_5$ không có nhóm con nào cấp 20 hoặc 15. Một nhóm con chỉ số 2 thì chuẩn tắc, nên cũng không có nhóm con nào cấp 30.
:::

Các mục đi từ một nhóm con chuẩn tắc đến mọi tập số nguyên tố. Mục 3.2 và Mục 3.3 tìm một phần bù của $N$ khi $|N|$ nguyên tố cùng nhau với $|G : N|$. Mục 3.4 biến kết quả này thành một công cụ cho các nhóm tự đẳng cấu. Các Mục 3.5 đến 3.7 xét các nhóm giải được, và Mục 3.8 xét một lớp nằm giữa lớp các nhóm lũy linh và lớp các nhóm giải được. Mục 3.9 làm tính toán.

::: check chk:schz-opening
1. Với những ước $d$ nào của 168 thì $d$ nguyên tố cùng nhau với $168/d$?
2. Một nhóm cấp 60 có các nhóm con $H$ cấp 12 và $K$ cấp 20. Tìm $|H \cap K|$ và $HK$.
3. Cho $N \trianglelefteq G$ với $|N|$ nguyên tố cùng nhau với $|G : N|$. Chứng minh rằng $N$ là tập tất cả các $x \in G$ thỏa mãn $x^{|N|} = 1$.
:::
