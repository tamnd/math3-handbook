---
title: Bài tập
source: content/A3-groups/09-composition-series/exercises.md
source_hash: "23738ef7"
translator: agent
reviewed_by: ""
---

::: exercise exr:jh-cyclic-count {level=1}
Viết ra một dãy hợp thành của $\mathbb{Z}/105$ và một dãy hợp thành của $\mathbb{Z}/16$, cùng với các nhân tử của chúng. Mỗi nhóm có bao nhiêu dãy hợp thành?
:::

::: exercise exr:jh-which-series {level=1}
Chuỗi nào sau đây là dãy hợp thành? Với mỗi chuỗi không phải dãy hợp thành, hãy giải thích tại sao.

1. $S_4 \supseteq A_4 \supseteq V \supseteq \{e\}$.
2. $S_4 \supseteq A_4 \supseteq V \supseteq \langle (1\ 2)(3\ 4) \rangle \supseteq \{e\}$.
3. $\mathbb{Z}/8 \supseteq \langle 4 \rangle \supseteq \{0\}$.
4. $\mathbb{Z}/6 \supseteq \langle 2 \rangle \supseteq \langle 2 \rangle \supseteq \{0\}$.
:::

::: exercise exr:jh-d6-series {level=1}
Viết ra một dãy hợp thành của nhóm nhị diện $D_6$ cấp 12, cùng với các nhân tử của nó. Tìm một dãy thứ hai trong đó các nhân tử xuất hiện theo một thứ tự khác.
:::

::: exercise exr:jh-q8-series {level=1}
Tìm các nhân tử hợp thành của nhóm quaternion $Q_8$. Chứng minh rằng $Q_8$ có đúng ba dãy hợp thành.
:::

::: exercise exr:jh-pq-squared {level=2}
Cho $p$ và $q$ là hai số nguyên tố phân biệt. Tìm tất cả các dãy hợp thành của $\mathbb{Z}/p^2 q$, và kiểm tra rằng chúng tương đương.
:::

::: exercise exr:jh-dihedral {level=2}
Cho $n \geq 3$. Chứng minh rằng các nhân tử hợp thành của $D_n$ là $\mathbb{Z}/2$ cùng với các nhân tử hợp thành của $\mathbb{Z}/n$. Tìm độ dài hợp thành của $D_{30}$.
:::

::: exercise exr:jh-length-bound {level=2}
Với một nhóm hữu hạn $G$, gọi $\Omega(|G|)$ là số thừa số nguyên tố của $|G|$, tính cả bội. Chứng minh rằng độ dài hợp thành của $G$ không vượt quá $\Omega(|G|)$, và dấu bằng xảy ra khi và chỉ khi mọi nhân tử hợp thành đều là nhóm cyclic cấp nguyên tố.
:::

::: exercise exr:jh-order-eight {level=2}
Chứng minh rằng năm nhóm $\mathbb{Z}/8$, $\mathbb{Z}/4 \times \mathbb{Z}/2$, $(\mathbb{Z}/2)^3$, $D_4$ và $Q_8$ đều có cùng các nhân tử hợp thành, và không có hai nhóm nào trong số đó đẳng cấu với nhau. Điều này cho biết gì về chiều ngược lại của @thm:jh-jordan-holder?
:::

::: exercise exr:jh-abelian-finite {level=2}
Chứng minh rằng một nhóm abel có dãy hợp thành khi và chỉ khi nó hữu hạn. Từ đó suy ra một lần nữa rằng $\mathbb{Z}$ và $\mathbb{Q}$ không có dãy hợp thành.
:::

::: exercise exr:jh-series-compute {level=2 compute=true}
Dùng gói `series` của @alg:jh-maximal-normal.

1. Đếm các dãy hợp thành của $D_4$, của $A_4$ và của $\mathbb{Z}/2 \times \mathbb{Z}/6$ bằng `AllComposition`.
2. Giải thích bằng tay số dãy của $D_4$, từ các nhóm con chỉ số 2 trong $D_4$ và các nhóm con chỉ số 2 của chúng.
3. In ra cấp của các nhân tử của mỗi dãy của $\mathbb{Z}/2 \times \mathbb{Z}/6$ bằng `FactorOrders`, và kiểm tra rằng mỗi danh sách là một cách sắp xếp lại của $2, 2, 3$.
:::

::: exercise exr:jh-subgroup-series {level=3}
Cho $H$ là một nhóm con của một nhóm hữu hạn $G$, và cho $G = G_0 \supseteq \dots \supseteq G_n = \{e\}$ là một dãy hợp thành của $G$.

1. Chứng minh rằng $H \cap G_{i+1}$ chuẩn tắc trong $H \cap G_i$ với mọi $i$.
2. Chứng minh rằng $(H \cap G_i)/(H \cap G_{i+1})$ đẳng cấu với một nhóm con của $G_i / G_{i+1}$.
3. Lấy $H = A_4$ trong $G = A_5$. Chứng minh rằng độ dài hợp thành của $H$ có thể lớn hơn độ dài hợp thành của $G$, mặc dù các nhân tử ở phần 2 là nhóm con của các nhân tử hợp thành của $G$.
:::

::: exercise exr:jh-quotient-series {level=3}
Cho $N$ là một nhóm con chuẩn tắc của một nhóm hữu hạn $G$, và cho $G = G_0 \supseteq \dots \supseteq G_n = \{e\}$ là một dãy hợp thành của $G$. Chứng minh rằng các nhóm con $G_i N / N$ tạo thành một dãy á chuẩn tắc của $G/N$, và mỗi nhân tử của dãy này hoặc tầm thường hoặc đẳng cấu với $G_i / G_{i+1}$. Có bao nhiêu nhân tử tầm thường?
:::

::: exercise exr:jh-p-group-orders {level=3}
Cho $G$ là một nhóm cấp $p^n$ với $p$ nguyên tố, và cho $0 \leq k \leq n$.

1. Chứng minh rằng $G$ có một nhóm con chuẩn tắc cấp $p^k$.
2. Chứng minh rằng mọi nhóm con $H$ của $G$ đều là một số hạng của một dãy á chuẩn tắc nào đó của $G$ mà mọi nhân tử đều có cấp $p$.
:::

::: exercise exr:jh-direct-cancel {level=3}
Cho $G$, $H$ và $K$ là các nhóm hữu hạn với $G \times K \cong H \times K$. Chứng minh rằng $G$ và $H$ có cùng các nhân tử hợp thành. Sau đó chứng minh rằng chiều ngược lại không đúng: hãy đưa ra các nhóm hữu hạn $G$ và $H$ có cùng các nhân tử hợp thành mà $G \times \mathbb{Z}/2$ và $H \times \mathbb{Z}/2$ không đẳng cấu.
:::

::: exercise exr:jh-two-maximal {level=3}
Cho $M$ và $N$ là hai nhóm con chuẩn tắc tối đại phân biệt của một nhóm hữu hạn $G$. Chứng minh rằng $G/M \cong N/(M \cap N)$, và $G/(M \cap N) \cong G/M \times G/N$.
:::

::: exercise exr:jh-chief-series {level=4 source=schreier1928}
Một dãy chính của một nhóm $G$ là một chuỗi $G = G_0 \supsetneq G_1 \supsetneq \dots \supsetneq G_n = \{e\}$ gồm các nhóm con chuẩn tắc của $G$ sao cho không có nhóm con chuẩn tắc nào của $G$ nằm thực sự giữa $G_i$ và $G_{i+1}$.

1. Chứng minh rằng mọi nhóm hữu hạn đều có dãy chính.
2. Chứng minh rằng nếu tất cả các $H_i$ và $K_j$ trong chứng minh của @thm:jh-schreier đều chuẩn tắc trong $G$, thì tất cả các $H_{i,j}$ và $K_{j,i}$ cũng vậy.
3. Suy ra rằng hai dãy chính bất kỳ của một nhóm hữu hạn có cùng độ dài và các nhân tử đẳng cấu, sai khác thứ tự.
4. Tìm một dãy chính của $S_4$, và chứng minh rằng nhân tử $V$ của nó không đơn.
:::

::: exercise exr:jh-zassenhaus-cyclic {level=4 source=zassenhaus1934}
Trong $\mathbb{Z}/n$, với mỗi cấp $d$ chia hết $n$ có đúng một nhóm con cấp đó. Ký hiệu nhóm con này là $\langle d \rangle'$, khi đó tổng của $\langle a \rangle'$ và $\langle b \rangle'$ là $\langle \operatorname{lcm}(a, b) \rangle'$ và giao của chúng là $\langle \gcd(a, b) \rangle'$.

1. Cho $A = \langle a \rangle'$, $A^* = \langle a^* \rangle'$, $B = \langle b \rangle'$ và $B^* = \langle b^* \rangle'$ với $a^* \mid a$ và $b^* \mid b$. Chứng minh rằng hai nhóm thương của @lem:jh-zassenhaus có cấp lần lượt là
$$ \frac{\operatorname{lcm}(a^*, \gcd(a, b))}{\operatorname{lcm}(a^*, \gcd(a, b^*))} \quad \text{and} \quad \frac{\operatorname{lcm}(b^*, \gcd(a, b))}{\operatorname{lcm}(b^*, \gcd(a^*, b))} . $$
2. Kiểm tra rằng hai cấp này bằng nhau với $n = 60$, $a = 60$, $a^* = 4$, $b = 30$ và $b^* = 5$.
3. Chứng minh rằng hai cấp này bằng nhau trong trường hợp tổng quát, bằng cách so sánh số mũ của từng số nguyên tố.
:::

::: exercise exr:jh-refine-to-composition {level=4 source=holder1889}
Cho $G$ là một nhóm hữu hạn.

1. Chứng minh rằng mọi dãy á chuẩn tắc của $G$ đều có thể làm mịn thành một dãy hợp thành.
2. Chứng minh rằng một dãy á chuẩn tắc của $G$ không có số hạng lặp lại thì có độ dài không vượt quá độ dài hợp thành của $G$.
3. Cho $N$ là một nhóm con chuẩn tắc của $G$. Chứng minh rằng độ dài hợp thành của $G$ bằng tổng các độ dài hợp thành của $N$ và của $G/N$.
:::
