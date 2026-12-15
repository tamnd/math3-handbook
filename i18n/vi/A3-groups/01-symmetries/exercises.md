---
title: Bài tập
source: content/A3-groups/01-symmetries/exercises.md
source_hash: "5d3979a7"
translator: agent
reviewed_by: ""
---

::: exercise exr:grp-fill-tables {level=1}
Viết bảng Cayley của mỗi nhóm sau, và tìm nghịch đảo của mỗi phần tử.

1. $\mathbb{Z}/3$ với phép cộng.
2. $U(10) = \{1, 3, 7, 9\}$ với phép nhân modulo 10.
3. $\{1, -1, i, -i\}$ với phép nhân các số phức.
:::

::: exercise exr:grp-test-axioms {level=1}
Tập nào sau đây là nhóm? Với mỗi tập không phải là nhóm, hãy chỉ ra một tiên đề không được thỏa mãn.

1. $\mathbb{Z}$ với phép trừ.
2. Các số hữu tỉ dương với phép nhân.
3. Các số nguyên lẻ với phép cộng.
4. $\{0, 1, 2, 3\}$ với phép nhân modulo 4.
5. Các số thực khác $-1$, với phép toán $a * b = a + b + ab$.
:::

::: exercise exr:grp-orders-small {level=1}
1. Tìm cấp của mỗi phần tử của $\mathbb{Z}/8$.
2. Tìm cấp của mỗi phần tử của $U(10)$. Có phần tử nào mà các lũy thừa của nó cho toàn bộ $U(10)$ không?
:::

::: exercise exr:grp-permutation-products {level=1}
Trong $S_4$, đặt $\sigma = (1\ 2\ 3)$ và $\tau = (2\ 4)$. Hãy tính $\sigma\tau$, $\tau\sigma$, $\sigma^{-1}$ và $(\sigma\tau)^{-1}$ dưới dạng ký hiệu chu trình. Kiểm tra rằng $(\sigma\tau)^{-1} = \tau^{-1}\sigma^{-1}$.
:::

::: exercise exr:grp-roots-of-unity {level=1}
Đặt $\zeta = \cos(2\pi/6) + i \sin(2\pi/6)$.

1. Viết $\zeta^k$ với $k = 0, 1, \dots, 5$ dưới dạng $a + bi$.
2. Tìm cấp của mỗi $\zeta^k$ trong $\mathbb{C}^\times$.
3. Chứng minh rằng $\{1, \zeta^2, \zeta^4\}$ là một nhóm với phép nhân.
:::

::: exercise exr:grp-table-d4 {level=2}
Viết bảng Cayley của $D_4$, với các phần tử theo thứ tự $e, r, r^2, r^3, s, rs, r^2 s, r^3 s$. Hãy dùng các quy tắc của @eq:grp-dihedral-products và không vẽ hình vuông. Sau đó tìm cấp của mỗi phần tử.
:::

::: exercise exr:grp-order-of-power {level=2}
1. Cho $g$ có cấp 18. Tìm cấp của $g^4$, $g^6$, $g^9$ và $g^{10}$.
2. Chứng minh rằng $g$ và $g^{-1}$ có cùng cấp, với mọi phần tử $g$ của một nhóm.
3. Chứng minh rằng $g$ và $hgh^{-1}$ có cùng cấp, với mọi phần tử $g$ và $h$ của một nhóm.
:::

::: exercise exr:grp-exponent-two {level=2}
Cho $G$ là một nhóm trong đó $g^2 = e$ với mọi $g$. Chứng minh rằng $G$ là nhóm abel. Hãy cho một ví dụ về một nhóm như vậy có bốn phần tử.
:::

::: exercise exr:grp-square-of-product {level=2}
Chứng minh rằng một nhóm $G$ là nhóm abel khi và chỉ khi $(ab)^2 = a^2 b^2$ với mọi $a$ và $b$ thuộc $G$.
:::

::: exercise exr:grp-units-isomorphic {level=2}
1. Chứng minh rằng $U(10)$ đẳng cấu với $\mathbb{Z}/4$. Hãy chỉ ra đẳng cấu đó.
2. Chứng minh rằng $U(8)$ đẳng cấu với $U(12)$. Hãy chỉ ra đẳng cấu đó.
3. Chứng minh rằng $U(16)$ không đẳng cấu với $\mathbb{Z}/8$.
:::

::: exercise exr:grp-dihedral-reflections {level=2}
Cho $n \geq 3$.

1. Chứng minh rằng mọi phần tử $r^k s$ đều có cấp 2.
2. Chứng minh rằng tích của hai phép phản xạ là một phép quay: $(r^a s)(r^b s) = r^{a-b}$.
3. Chứng minh rằng mọi phần tử của $D_n$ là một tích của hai phép phản xạ $s$ và $rs$.
:::

::: exercise exr:grp-closure-compute {level=2 compute=true}
Hãy dùng các gói `perm` và `cayley` của @alg:grp-closure.

1. Tìm tất cả các tích của $(1\ 2\ 3\ 4)$ và $(1\ 2)$ trong $S_4$. Có bao nhiêu tích như vậy? Đếm số phần tử của mỗi cấp.
2. Làm tương tự với $(1\ 2\ 3\ 4)$ và $(1\ 3)$. Bạn tìm được nhóm nào?
3. Tìm các tích của $(1\ 2\ 3)$ và $(1\ 2)(3\ 4)$. Có bao nhiêu tích như vậy?
:::

::: exercise exr:grp-cancellation-group {level=3}
Cho $G$ là một tập hữu hạn với một phép toán kết hợp thỏa mãn cả hai luật giản ước: $ab = ac$ kéo theo $b = c$, và $ba = ca$ kéo theo $b = c$.

1. Chứng minh rằng $G$ là một nhóm nếu nó khác rỗng.
2. Chỉ ra bằng một ví dụ rằng điều này không còn đúng với các tập vô hạn.
:::

::: exercise exr:grp-cube-rotations {level=3}
Một phép quay của hình lập phương là một phép đối xứng của hình lập phương có dạng quay quanh một trục đi qua tâm của nó.

1. Chứng minh rằng hình lập phương có 24 phép quay. Hãy đếm các vị trí của một mặt, rồi đếm các phép quay quanh trục của mặt đó.
2. Phân loại các phép quay theo trục của chúng: trục qua tâm của hai mặt đối diện, trục qua hai đỉnh đối diện, và trục qua trung điểm của hai cạnh đối diện. Tìm cấp của mỗi phép quay.
3. So sánh số phần tử của mỗi cấp với câu trả lời của bạn cho @exr:grp-closure-compute.
:::

::: exercise exr:grp-bracketings {level=3}
Một tích $abcd$ gồm bốn thừa số có thể được đặt dấu ngoặc theo năm cách, chẳng hạn $((ab)c)d$ và $a(b(cd))$. Gọi $b_n$ là số cách đặt dấu ngoặc cho một tích gồm $n$ thừa số, với $b_1 = b_2 = 1$.

1. Chứng minh rằng $b_n = b_1 b_{n-1} + b_2 b_{n-2} + \dots + b_{n-1} b_1$ với $n \geq 2$. Hãy dùng phép nhân cuối cùng của một cách đặt dấu ngoặc, như trong chứng minh của @prop:grp-general-associativity.
2. Tìm $b_5$ và $b_6$.
:::

::: exercise exr:grp-gl2-f2 {level=3}
Cho $\mathbb{F}_2 = \{0, 1\}$ là trường có hai phần tử.

1. Chứng minh rằng $\mathrm{GL}_2(\mathbb{F}_2)$ có sáu phần tử, và liệt kê chúng.
2. Mỗi ma trận $A$ trong $\mathrm{GL}_2(\mathbb{F}_2)$ hoán vị ba vectơ khác không $(1, 0)$, $(0, 1)$ và $(1, 1)$ của $\mathbb{F}_2^2$. Chứng minh rằng điều này cho một đẳng cấu từ $\mathrm{GL}_2(\mathbb{F}_2)$ đến $S_3$.
:::

::: exercise exr:grp-cayley-1854 {level=4 source=cayley1854}
Bài báo đầu tiên của Cayley về nhóm phát biểu rằng một nhóm cấp 4 có một trong hai bảng, và một nhóm cấp 6 cũng vậy. Hãy chứng minh cả hai khẳng định mà không dùng định lý Lagrange.

1. Cho $G$ có cấp 4. Chứng minh rằng không có phần tử nào có cấp 3. Sau đó chứng minh rằng $G \cong \mathbb{Z}/4$ hoặc $G \cong V_4$.
2. Cho $G$ có cấp 6. Chứng minh rằng không có phần tử nào có cấp 4 hoặc 5, rồi chứng minh rằng $G$ có một phần tử cấp 3 hoặc cấp 6. Hãy dùng @exr:grp-exponent-two để loại trừ trường hợp $g^2 = e$ với mọi $g$.
3. Cho $a$ có cấp 3 và $b \notin \{e, a, a^2\}$. Chứng minh rằng $G = \{e, a, a^2, b, ab, a^2 b\}$, rằng $b^2 = e$ hoặc $G$ là nhóm cyclic, và rằng $ba = ab$ hoặc $ba = a^2 b$. Kết luận rằng $G \cong \mathbb{Z}/6$ hoặc $G \cong S_3$.
:::
