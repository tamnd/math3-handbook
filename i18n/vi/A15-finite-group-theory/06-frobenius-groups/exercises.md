---
title: "Bài tập"
source: content/A15-finite-group-theory/06-frobenius-groups/exercises.md
source_hash: "5ffb082d"
translator: agent
reviewed_by: ""
---

::: exercise exr:frbg-dihedral {level=1}
Với những $n \ge 3$ nào thì nhóm nhị diện $D_n$ cấp $2n$ là một nhóm Frobenius? Trong trường hợp đó, tìm hạt nhân và mọi phần bù.
:::

::: exercise exr:frbg-small-orders {level=1}
Tìm mọi nhóm Frobenius có cấp nhiều nhất là 21, sai khác một đẳng cấu. Cho biết hạt nhân và phần bù của mỗi nhóm.
:::

::: exercise exr:frbg-count {level=1}
Cho $G$ là một nhóm Frobenius với hạt nhân $N$ và phần bù $H$, được xem như một nhóm hoán vị của $|N|$ lớp kề của $H$.

1. Có bao nhiêu phần tử của $G$ không có điểm bất động? Có bao nhiêu phần tử có đúng một điểm bất động?
2. Cho $|G| = 351$. Tìm $|N|$ và $|H|$, và cả hai số trong phần 1.
3. Cho một ví dụ về một nhóm Frobenius cấp 351.
:::

::: exercise exr:frbg-a4 {level=1}
Mô tả $A_4$ như một nhóm Frobenius theo ba cách của @prop:frbg-descriptions. Sau đó tìm một đẳng cấu từ $A_4$ đến nhóm gồm mọi ánh xạ $x \mapsto ax + b$ của $\mathbb{F}_4$ với $a \ne 0$.
:::

::: exercise exr:frbg-center {level=2}
Cho $G$ là một nhóm Frobenius với hạt nhân $N$ và phần bù $H$.

1. Chứng minh rằng $Z(G) = 1$.
2. Chứng minh rằng $N \le G'$ và $G/G' \cong H/H'$.
:::

::: exercise exr:frbg-fitting {level=2}
Cho $G$ là một nhóm Frobenius với hạt nhân $N$. Chứng minh rằng $|N|$ và $|G : N|$ nguyên tố cùng nhau, nên $N$ là một nhóm con Hall. Chứng minh rằng $N$ chứa mỗi nhóm con chuẩn tắc lũy linh của $G$. Suy ra rằng $N$ là nhóm con chuẩn tắc lũy linh lớn nhất của $G$. Nhóm con này được gọi là nhóm con Fitting của $G$, và Chương 7 nghiên cứu nó.
:::

::: exercise exr:frbg-normal-subgroups {level=2}
Cho $M$ là một nhóm con chuẩn tắc của một nhóm Frobenius $G$ với hạt nhân $N$. Chứng minh rằng $M \le N$ hoặc $N \le M$. Tìm mọi nhóm con chuẩn tắc của nhóm gồm mọi ánh xạ $x \mapsto ax + b$ của $\mathbb{F}_{13}$ với $a \ne 0$.
:::

::: exercise exr:frbg-characters {level=2}
Cho $G$ là một nhóm Frobenius với hạt nhân $N$ và phần bù $H$. Với $h \in H$ và một đặc trưng $\lambda$ của $N$, cho $\lambda^h$ là đặc trưng $n \mapsto \lambda(h^{-1}nh)$.

1. Cho $h \ne 1$. Chứng minh rằng phép liên hợp bởi $h$ biến đúng một lớp liên hợp của $N$ thành chính nó, và rằng $\lambda^h = \lambda$ với đúng một đặc trưng bất khả quy $\lambda$ của $N$. Gợi ý: so sánh hai hoán vị, một của các hàng và một của các cột trong bảng đặc trưng của $N$.
2. Cho $\lambda \ne 1_N$ là một đặc trưng bất khả quy của $N$. Chứng minh rằng $\operatorname{Ind}_N^G\lambda$ là bất khả quy.
3. Chứng minh rằng mỗi đặc trưng bất khả quy của $G$ là một đặc trưng bất khả quy của $G/N$ hoặc là một trong các đặc trưng ở phần 2.
4. Tìm bậc của các đặc trưng bất khả quy của nhóm cấp 21 trong @ex:frbg-affine.
:::

::: exercise exr:frbg-complement-two {level=2}
Chứng minh rằng các nhóm Frobenius có một phần bù cấp 2 chính là các nhóm $A \rtimes \langle t \rangle$. Ở đây $A \ne 1$ là một nhóm abel cấp lẻ, $t$ có cấp 2, và phép liên hợp bởi $t$ biến mỗi phần tử của $A$ thành nghịch đảo của nó. Có bao nhiêu nhóm như thế có cấp 450, sai khác một đẳng cấu?
:::

::: exercise exr:frbg-order-three {level=2}
Cho $\alpha$ là một tự đẳng cấu không có điểm bất động cấp 3 của một nhóm hữu hạn $G$. Theo @thm:frbg-thompson, $G$ lũy linh. Chứng minh rằng $\gamma_3(G) = 1$, theo các bước sau.

1. Chứng minh rằng $x$ và $\alpha(x)$ giao hoán với nhau với mỗi $x \in G$.
2. Giả sử $\gamma_3(G) \ne 1$. Chứng minh rằng ta có thể giả thiết $\gamma_4(G) = 1$. Viết các nhóm abel $A_i = \gamma_i(G)/\gamma_{i+1}(G)$ với $i = 1, 2, 3$ theo lối cộng, và viết $ax$ thay cho $\alpha(x)$. Hoán tử cho các ánh xạ song tuyến tính $b : A_1 \times A_1 \to A_2$ và $t : A_2 \times A_1 \to A_3$. Chứng minh rằng $b(ax, y) = b(x, ay) = a^2b(x, y)$. Sau đó chứng minh rằng $t(aw, z) = t(w, az) = a^2t(w, z)$. Gợi ý: dùng phần 1 cho các tổng.
3. Cho $T(x, y, z) = t(b(x, y), z)$. Chứng minh rằng $T(ax, y, z) = T(x, ay, z) = aT(x, y, z)$ và $T(x, y, az) = a^2T(x, y, z)$. Sau đó dùng @lem:pgrp-hall-witt.
:::

::: exercise exr:frbg-sl23 {level=2}
Trên $\mathbb{F}_5$, cho
$$
S = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}, \qquad U = \begin{pmatrix} 2 & 0 \\ 0 & 3 \end{pmatrix}, \qquad T = \begin{pmatrix} 1 & 2 \\ 1 & 3 \end{pmatrix} .
$$

1. Chứng minh rằng $Q = \langle S, U \rangle$ là một nhóm quaternion cấp 8, rằng $T$ có cấp 3, và rằng $TQT^{-1} = Q$.
2. Cho $K = Q\langle T \rangle$. Chứng minh rằng $K \cong \mathrm{SL}_2(3)$. Bạn có thể dùng kết quả rằng 2-nhóm con Sylow của $\mathrm{SL}_2(3)$ là chuẩn tắc và là một nhóm quaternion.
3. Chứng minh rằng $\mathbb{F}_5^2 \rtimes K$ là một nhóm Frobenius cấp 600, và rằng nó 2-bắc cầu chính xác trên 25 điểm. Gần trường của nó có phải là gần trường của @ex:frbg-dickson không?
:::

::: exercise exr:frbg-prime-near-field {level=2}
Chứng minh rằng một gần trường có $p$ phần tử, với $p$ là một số nguyên tố, là trường $\mathbb{F}_p$.
:::

::: exercise exr:frbg-sharply-three {level=2}
Cho $G$ là một nhóm 3-bắc cầu chính xác trên một tập hữu hạn $X$ có ít nhất ba điểm.

1. Chứng minh rằng nhóm con ổn định của một điểm $x$ là 2-bắc cầu chính xác trên $X \setminus \{x\}$.
2. Với những cỡ $|X| \le 12$ nào thì có một nhóm 3-bắc cầu chính xác?
:::

::: exercise exr:frbg-conjugate-complements {level=3}
Cho $H_1$ và $H_2$ là hai phần bù Frobenius trong cùng một nhóm hữu hạn $G$. Nghĩa là, $G$ là một nhóm Frobenius với phần bù $H_1$, và cũng là một nhóm Frobenius với phần bù $H_2$. Chứng minh rằng hai hạt nhân bằng nhau, và rằng $H_1$ và $H_2$ liên hợp với nhau trong $G$.
:::

::: exercise exr:frbg-partitions {level=3}
Một *phân hoạch* của một nhóm $U$ là một tập gồm ít nhất hai nhóm con khác 1. Hợp của chúng là $U$, và hai nhóm con khác nhau trong đó chỉ giao nhau tại 1.

1. Chứng minh rằng mỗi nhóm Frobenius có một phân hoạch.
2. Tìm một phân hoạch của $S_4$. Các nhóm con của nó có những cấp nào?
3. Cho $U$ là một nhóm abel hữu hạn có một phân hoạch. Chứng minh rằng có một số nguyên tố $p$ sao cho $x^p = 1$ với mọi $x \in U$.
:::

::: exercise exr:frbg-self-centralizing {level=3}
Cho $G$ là một nhóm đơn hữu hạn không abel có một 5-nhóm con Sylow $A$ cấp 5. Giả sử $C_G(A) = A$ và $|N_G(A)| = 10$. Chứng minh rằng $N_G(A)$ là một nhóm nhị diện. Sau đó dùng các hàm lớp của @ex:frbg-isometry-a5 để chứng minh các điều sau.

1. Có các đặc trưng bất khả quy $\Theta_1 \ne \Theta_2$ của $G$ có cùng bậc $f$ và một đặc trưng bất khả quy $\Psi$ có bậc $f + 1$ hoặc $f - 1$, và $1_G$ không nằm trong số đó.
2. Bậc của mỗi đặc trưng bất khả quy khác $1_G$, $\Theta_1$, $\Theta_2$ và $\Psi$ là một bội của 5.
3. Nếu $\Psi(1) = f + 1$, thì $f$ đồng dư với 3 modulo 5. Nếu $\Psi(1) = f - 1$, thì $f$ đồng dư với 2 modulo 5.

Kiểm tra kết quả với $A_5$, nhóm có các bậc là 1, 3, 3, 4, 5.
:::

::: exercise exr:frbg-dickson-tables {level=4 compute=true}
Viết một chương trình dựng các gần trường của @ex:frbg-dickson với $q = 5$ và $q = 7$ dưới dạng bảng.

1. Kiểm tra bốn quy tắc của @def:frbg-near-field cho cả hai bảng.
2. Nhóm nhân có bao nhiêu phần tử thuộc mỗi cấp? So sánh nhóm thứ nhất với nhóm $K$ của @exr:frbg-sl23.
3. Với bao nhiêu bộ ba $(a, b, c)$ thì $a \circ (b + c) \ne a \circ b + a \circ c$?
4. Với những $c$ nào thì $c \circ (a + b) = c \circ a + c \circ b$ với mọi $a$ và $b$?
:::

::: exercise exr:frbg-lean-inverts {level=2 lean=true}
Cho $\varphi$ là một đồng cấu từ một nhóm hữu hạn $G$ đến chính nó sao cho $\varphi(\varphi(g)) = g$ với mọi $g$, và cho 1 là điểm bất động duy nhất của nó. Chứng minh trong Lean rằng $\varphi(g) = g^{-1}$ với mọi $g$, và rằng $G$ giao hoán. Hãy dùng `MonoidHom.FixedPointFree.commutatorMap_surjective`, tức là phần 1 của @prop:frbg-automorphism cho ánh xạ $x \mapsto x\varphi(x)^{-1}$, nhưng không dùng các bổ đề của Mathlib về các ánh xạ đối hợp.
:::

## Cùng trao đổi

- *Dạy lại.* Vẽ một hình ngũ giác đều. Để một người khác chọn hai phép đối xứng không có đỉnh bất động, và tính tích của chúng. Sau đó làm như vậy với một hình lục giác đều. Vì sao một trong hai tập phép đối xứng này cho một nhóm con, còn tập kia thì không?
- Hạt nhân được định nghĩa bằng một quy tắc đơn giản, nhưng chứng minh rằng nó là một nhóm con lại dùng các số phức. Các số phức xuất hiện chính xác ở chỗ nào? Các giá trị của các đặc trưng có thể nằm trong một trường khác không?
- Một gần trường thỏa mãn mọi quy tắc của một trường trừ hai quy tắc. Trong những điều bạn biết về các trường, những điều nào vẫn đúng trong một gần trường? Hãy xét số nghiệm của $x \circ x = 1$ và của $x \circ x = -1$.
- Dự án: Mở rộng bảng của @sec:frbg-computing cho mọi cấp nhiều nhất là 100. Những loại phần bù và hạt nhân mới nào xuất hiện? Dùng chương trình để kiểm tra mỗi nhóm mà bạn tìm được.
