---
title: Các mở rộng không chẻ ra
source: content/A3-groups/07-products/05-sdp-extensions.md
source_hash: "20390da3"
translator: agent
reviewed_by: ""
---

Một tích nửa trực tiếp có một nhóm con chuẩn tắc $N$ và một phần bù $H \cong G/N$. Mọi nhóm có nhóm con chuẩn tắc $N$ đều có nhóm thương $G/N$, nhưng nhóm thương không nhất thiết xuất hiện trở lại như một nhóm con. Trong $\mathbb{Z}/4$, nhóm con $N = \{0, 2\}$ có nhóm thương $\mathbb{Z}/4 / N \cong \mathbb{Z}/2$. Một phần bù phải là một nhóm con cấp 2 chỉ giao với $N$ tại $0$. Phần tử cấp 2 duy nhất là $2$, mà nó nằm trong $N$, nên không có phần bù. Mục này đặt tên cho vấn đề và đưa ra các ví dụ chính.

## Mở rộng

::: definition def:sdp-split (Mở rộng)
Cho $N$ và $Q$ là các nhóm. Một **mở rộng** của $N$ bởi $Q$ là một nhóm $G$ có một nhóm con chuẩn tắc $N'$ sao cho $N' \cong N$ và $G/N' \cong Q$. Mở rộng đó là một **mở rộng chẻ ra** khi $N'$ có một phần bù trong $G$.
:::

::: lean def:sdp-split
:::

Một số sách đặt $N$ và $Q$ theo thứ tự ngược lại, và nói về một mở rộng của $Q$ bởi $N$. Theo @thm:sdp-internal-semidirect, các mở rộng chẻ ra của $N$ bởi $Q$ là các tích nửa trực tiếp $N \rtimes_\varphi Q$. Ngược lại, mỗi $N \rtimes_\varphi Q$ là một mở rộng chẻ ra, theo @thm:sdp-semidirect-group. Vậy một mở rộng chẻ ra được xác định bởi đồng cấu $\varphi \colon Q \to \operatorname{Aut}(N)$, và @sec:sdp-classify cho ta biết khi nào hai đồng cấu như vậy cho cùng một nhóm.

::: example ex:sdp-extensions (Mở rộng của các nhóm nhỏ)
1. *Mở rộng của $\mathbb{Z}/2$ bởi $\mathbb{Z}/2$.* Một nhóm cấp 4 có một nhóm con cấp 2, và nhóm con này chuẩn tắc, vì mọi nhóm cấp 4 đều abel. Vậy các mở rộng là $\mathbb{Z}/4$ và $V_4$. Nhóm $V_4 \cong \mathbb{Z}/2 \times \mathbb{Z}/2$ chẻ ra, còn $\mathbb{Z}/4$ thì không.
2. *Mở rộng của $\mathbb{Z}/4$ bởi $\mathbb{Z}/2$.* Đây là các nhóm cấp 8 có một nhóm con cyclic cấp 4, nhóm con này chuẩn tắc vì nó có chỉ số 2. Tích trực tiếp $\mathbb{Z}/4 \times \mathbb{Z}/2$ và $D_4 \cong \mathbb{Z}/4 \rtimes \mathbb{Z}/2$ chẻ ra. Trong $\mathbb{Z}/8$, nhóm con $\langle 2 \rangle$ là cyclic cấp 4, và phần tử cấp 2 duy nhất là $4 \in \langle 2 \rangle$, nên $\mathbb{Z}/8$ không chẻ ra trên nhóm con đó. Trong nhóm quaternion $Q_8$ của @def:cos-quaternion, nhóm con $\langle i \rangle$ có cấp 4, và $Q_8$ cũng không chẻ ra trên nó, theo mệnh đề dưới đây.
:::

Ví dụ thứ hai cho thấy $N$ và $Q$ không xác định mở rộng, kể cả khi nó không chẻ ra. Cả $\mathbb{Z}/8$ và $Q_8$ đều là mở rộng không chẻ ra của $\mathbb{Z}/4$ bởi $\mathbb{Z}/2$, và chỉ nhóm thứ nhất là abel.

## Nhóm quaternion

::: proposition prop:sdp-q8-non-split (Nhóm quaternion không chẻ ra)
Mọi nhóm con của $Q_8$ khác $\{1\}$ đều chứa $-1$. Vậy $Q_8$ không phải là một tích nửa trực tiếp $N \rtimes H$ của hai nhóm con khác $\{1\}$.
:::

::: proof
Phần tử cấp 2 duy nhất trong $Q_8$ là $-1$: các phần tử $\pm i$, $\pm j$, $\pm k$ có bình phương bằng $-1$, nên chúng có cấp 4. Một nhóm con khác $\{1\}$ có cấp chẵn theo định lý Lagrange, nên nó có một phần tử cấp 2 theo định lý Cauchy (@thm:act-cauchy), và phần tử đó là $-1$. Một tích nửa trực tiếp của $N$ và $H$ cần $N \cap H = \{1\}$. Nếu $N \neq \{1\}$ và $H \neq \{1\}$, thì $-1 \in N \cap H$, điều này không thể xảy ra.
:::

::: lean prop:sdp-q8-non-split
:::

@fig:sdp-q8-lattice so sánh các nhóm con của $Q_8$ với các nhóm con của $D_4$. Trong $D_4$, các nhóm con $\langle r \rangle$ và $\langle s \rangle$ chỉ giao nhau tại $\{e\}$, và $D_4 = \langle r \rangle \rtimes \langle s \rangle$. Trong $Q_8$, mọi dây chuyền nhóm con đi lên từ $\{1\}$ đều đi qua $\langle -1 \rangle$, nên không có hai nhóm con nào chỉ giao nhau tại $\{1\}$.

::: figure fig:sdp-q8-lattice {fig=a3-sdp-q8-lattice width=0.95}
Các nhóm con của $D_4$, bên trái, và của $Q_8$, bên phải, với mỗi nhóm con được nối với các nhóm con lớn hơn chứa nó. Trong $D_4$, các nhóm con tô màu $\langle r \rangle$ và $\langle s \rangle$ chỉ giao nhau tại $\{e\}$. Trong $Q_8$, mọi nhóm con khác $\{1\}$ đều nằm phía trên $\langle -1 \rangle$.
:::

## Bài toán mở rộng

Chương 9 chứng tỏ rằng mọi nhóm hữu hạn $G$ có một dây chuyền nhóm con
$$ \{e\} = G_0 \trianglelefteq G_1 \trianglelefteq \dots \trianglelefteq G_r = G $$
trong đó mỗi $G_{i-1}$ chuẩn tắc trong $G_i$ và mỗi nhóm thương $G_i / G_{i-1}$ là đơn. Mỗi $G_i$ là một mở rộng của $G_{i-1}$ bởi một nhóm đơn. Vậy, về nguyên tắc, để biết mọi nhóm hữu hạn, chỉ cần biết các nhóm đơn hữu hạn và giải bài toán mở rộng: cho $N$ và $Q$, tìm mọi mở rộng của $N$ bởi $Q$. Các mở rộng chẻ ra là các tích nửa trực tiếp, và các đồng cấu $Q \to \operatorname{Aut}(N)$ mô tả chúng. Các mở rộng không chẻ ra, như $\mathbb{Z}/4$ và $Q_8$, cần các công cụ khác, chẳng hạn đối đồng điều nhóm, mà sách này không trình bày. Bài toán đầy đủ nằm ngoài tầm với: có 14 nhóm cấp 16, và 56\,092 nhóm cấp 256.

Một điều kiện về cấp buộc mở rộng phải chẻ ra.

::: theorem thm:sdp-schur-zassenhaus (Định lý Schur-Zassenhaus)
Cho $N$ là một nhóm con chuẩn tắc của một nhóm hữu hạn $G$ với $\gcd(|N|, [G : N]) = 1$. Khi đó $N$ có một phần bù trong $G$, nên $G \cong N \rtimes_\varphi G/N$ với một $\varphi$ nào đó.
:::

::: lean thm:sdp-schur-zassenhaus
:::

Sách này không chứng minh định lý. @exr:sdp-schur-zassenhaus-abelian phác thảo một chứng minh khi $N$ abel. Trong các ví dụ ở trên, điều kiện không thỏa mãn: $\{0, 2\}$ trong $\mathbb{Z}/4$ và $\langle -1 \rangle$ trong $Q_8$ có cấp 2 và chỉ số 2 hoặc 4. Chứng minh của @prop:sdp-order-pq đã tìm phần bù của nhóm con chuẩn tắc cấp $q$ bằng một nhóm con Sylow, một trường hợp của định lý có chứng minh dễ. Cùng lập luận đó dùng được cho một nhóm con Sylow chuẩn tắc có chỉ số là lũy thừa của một số nguyên tố (@exr:sdp-normal-sylow).

::: example ex:sdp-order-12 (Nhóm cấp 12 có một nhóm con chuẩn tắc cấp 3)
Cho $|G| = 12$, và cho 3-nhóm con Sylow $N$ chuẩn tắc. Một 2-nhóm con Sylow $H$ có cấp 4 và giao với $N$ tại $\{e\}$, nên nó là một phần bù, đúng như định lý dự đoán. Vậy $G \cong \mathbb{Z}/3 \rtimes_\varphi H$ với $H \cong \mathbb{Z}/4$ hoặc $H \cong V_4$, và $\varphi \colon H \to \operatorname{Aut}(\mathbb{Z}/3) \cong \{\pm 1\}$.

1. Với $\varphi$ tầm thường ta được $\mathbb{Z}/12$ và $\mathbb{Z}/3 \times V_4 \cong \mathbb{Z}/6 \times \mathbb{Z}/2$.
2. Với $H = V_4$ có ba đồng cấu $\varphi$ không tầm thường, và các tự đẳng cấu của $V_4$ hoán vị chúng, nên theo @prop:sdp-isomorphic-twists chúng cho một nhóm. Đó là $D_6 \cong S_3 \times \mathbb{Z}/2$ (@prop:sdp-hexagon), vì $D_6$ có nhóm con chuẩn tắc $\langle r^2 \rangle$ cấp 3 và phần bù $\{e, r^3, s, r^3 s\} \cong V_4$.
3. Với $H = \mathbb{Z}/4$ và $\varphi_1(x) = -x$ ta được một nhóm có sáu phần tử cấp 4 (@exr:sdp-compute). Nó không phải là $D_6$, vì nhóm nhị diện đó không có phần tử cấp 4.
Nhóm thứ năm cấp 12, $A_4$, có bốn 3-nhóm con Sylow, nên nó không có trong danh sách này.
:::

::: check chk:sdp-extensions
1. Chứng tỏ rằng $\mathbb{Z}/9$ không chẻ ra trên nhóm con cấp 3 của nó.
2. $S_4$ có chẻ ra trên $V = \{e, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$ không? Hãy thử $H = \{\sigma \in S_4 : \sigma(4) = 4\}$.
3. Định lý Schur-Zassenhaus áp dụng được cho những mở rộng nào trong bốn mở rộng của $\mathbb{Z}/4$ bởi $\mathbb{Z}/2$ ở @ex:sdp-extensions?
:::
