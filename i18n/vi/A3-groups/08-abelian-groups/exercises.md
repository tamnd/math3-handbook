---
title: Bài tập
source: content/A3-groups/08-abelian-groups/exercises.md
source_hash: "dd1a28a8"
translator: agent
reviewed_by: ""
---

::: exercise exr:fab-order-36 {level=1}
Liệt kê các nhóm abel cấp 36, sai khác một đẳng cấu. Hãy cho mỗi nhóm bằng các ước sơ cấp và bằng các nhân tử bất biến của nó.
:::

::: exercise exr:fab-which-iso {level=1}
Những nhóm cấp 72 nào sau đây đẳng cấu với nhau?
$$ \mathbb{Z}/6 \times \mathbb{Z}/12, \qquad \mathbb{Z}/2 \times \mathbb{Z}/36, \qquad \mathbb{Z}/4 \times \mathbb{Z}/18, \qquad \mathbb{Z}/3 \times \mathbb{Z}/24 . $$
:::

::: exercise exr:fab-convert {level=1}
1. Tìm các ước sơ cấp của nhóm có các nhân tử bất biến $2, 6, 60$.
2. Tìm các nhân tử bất biến của nhóm có các ước sơ cấp $2, 4, 3, 9, 5$.
:::

::: exercise exr:fab-smith-two {level=1}
Tìm dạng Smith của $A = \begin{pmatrix} 4 & 6 \\ 6 & 4 \end{pmatrix}$ bằng các phép biến đổi hàng và cột, rồi kiểm tra lại bằng các định thức con. $\mathbb{Z}^2 / R(A)$ là nhóm nào?
:::

::: exercise exr:fab-torsion-examples {level=1}
Tìm nhóm con xoắn của mỗi nhóm sau.

1. $\mathbb{Z} \times \mathbb{Z}/4 \times \mathbb{Z}/6$.
2. $\mathbb{R}^\times$, các số thực khác không với phép nhân.
3. $\mathbb{C}^\times$, và các phần tử của nó có cấp là ước của 4.
:::

::: exercise exr:fab-primitive-root {level=1}
Chứng minh rằng $2$ là một căn nguyên thủy modulo 11 và modulo 13, nhưng không phải là căn nguyên thủy modulo 7. Tìm một căn nguyên thủy modulo 17.
:::

::: exercise exr:fab-count {level=1}
Có bao nhiêu nhóm abel cấp 1000? Cấp 360? Cấp $p^2 q^3$, với $p$ và $q$ là hai số nguyên tố phân biệt?
:::

::: exercise exr:fab-smith-three {level=2}
Tìm dạng Smith của
$$ A = \begin{pmatrix} 6 & 4 & 2 \\ 4 & 8 & 6 \\ 2 & 6 & 10 \end{pmatrix} , $$
và nhóm $\mathbb{Z}^3 / R(A)$. Kiểm tra rằng cấp của nó bằng $\det A$.
:::

::: exercise exr:fab-z3-quotient {level=2}
Cho $L \leq \mathbb{Z}^3$ là nhóm con sinh bởi $(2, 2, 2)$, $(0, 4, 4)$ và $(0, 0, 6)$. Tìm các nhân tử bất biến và các ước sơ cấp của $\mathbb{Z}^3 / L$, và tìm một vectơ của $\mathbb{Z}^3$ có lớp kề với cấp lớn nhất có thể.
:::

::: exercise exr:fab-units-small {level=2}
Viết $U(15)$, $U(16)$, $U(20)$ và $U(24)$ dưới dạng tích của các nhóm cyclic. Những nhóm nào trong số đó đẳng cấu với nhau?
:::

::: exercise exr:fab-index-triangular {level=2}
Cho $a, c \geq 1$ và $b$ là các số nguyên, và cho $L \leq \mathbb{Z}^2$ là nhóm con sinh bởi $(a, 0)$ và $(b, c)$. Hãy chứng minh trực tiếp, không dùng dạng Smith, rằng mọi $(x, y) \in \mathbb{Z}^2$ đồng dư modulo $L$ với đúng một điểm $(x', y')$ thỏa mãn $0 \leq x' < a$ và $0 \leq y' < c$. Suy ra $[\mathbb{Z}^2 : L] = ac = \det$, như @prop:fab-index-det khẳng định.
:::

::: exercise exr:fab-q-not-fg {level=2}
Chứng minh rằng nhóm cộng $\mathbb{Q}$ không hữu hạn sinh. Gợi ý: một tập hữu hạn các phân số có một mẫu số chung.
:::

::: exercise exr:fab-q-not-free {level=2}
1. Chứng minh rằng hai phần tử khác không bất kỳ của $\mathbb{Q}$ thỏa mãn một quan hệ $ma + nb = 0$ với các số nguyên $m, n$ không đồng thời bằng $0$.
2. Suy ra $\mathbb{Q}$ không xoắn nhưng không tự do. Vì sao điều này không mâu thuẫn với @cor:fab-torsion-free?
:::

::: exercise exr:fab-exponent-small {level=2}
Tìm số mũ của $\mathbb{Z}/4 \times \mathbb{Z}/6$, của $U(21)$ và của $S_4$. Trong ba nhóm đó, nhóm nào có một phần tử có cấp bằng số mũ?
:::

::: exercise exr:fab-smith-compute {level=2 compute=true}
Dùng gói `smith` cho ma trận
$$ A = \begin{pmatrix} 4 & 6 & 8 & 2 \\ 2 & 6 & 4 & 8 \\ 6 & 12 & 12 & 10 \end{pmatrix} . $$

1. Tìm $P$, $D$ và $Q$ với $PAQ = D$, và kiểm tra bằng tay rằng $\det P$ và $\det Q$ bằng $\pm 1$.
2. Đọc ra nhóm $\mathbb{Z}^4 / R(A)$ bằng `Structure`.
3. Giải thích số không trên đường chéo của $D$ bằng một quan hệ giữa các hàng của $A$.
:::

::: exercise exr:fab-rank-matrices {level=3}
Hãy đưa ra một chứng minh thứ hai cho @thm:fab-rank-invariant. Cho $\varphi \colon \mathbb{Z}^m \to \mathbb{Z}^n$ là một đẳng cấu.

1. Chứng minh rằng có các ma trận nguyên $B$, cỡ $m \times n$, và $C$, cỡ $n \times m$, sao cho $\varphi(x) = xB$ và $\varphi^{-1}(y) = yC$.
2. Chứng minh rằng $BC = I_m$ và $CB = I_n$.
3. Xem $B$ và $C$ là các ma trận trên $\mathbb{Q}$, và dùng hạng của ma trận từ A1 để kết luận rằng $m = n$.
:::

::: exercise exr:fab-full-rank {level=3}
Cho $H$ là một nhóm con của $\mathbb{Z}^n$.

1. Chứng minh rằng có một cơ sở $f_1, \dots, f_n$ của $\mathbb{Z}^n$ và các số nguyên $d_1 \mid \dots \mid d_k$, với $k \leq n$ và $d_i \geq 1$, sao cho $d_1 f_1, \dots, d_k f_k$ là một cơ sở của $H$.
2. Suy ra $\mathbb{Z}^n / H$ hữu hạn khi và chỉ khi $H$ có hạng $n$.
:::

::: exercise exr:fab-subgroups-all-orders {level=3}
Cho $G$ là một nhóm abel hữu hạn, và cho $m$ là một ước của $|G|$. Chứng minh rằng $G$ có một nhóm con cấp $m$. Hãy dùng các ước sơ cấp. Chỉ ra bằng một ví dụ rằng điều này không còn đúng với các nhóm không abel.
:::

::: exercise exr:fab-exponent-element {level=3}
Chứng minh, không dùng định lý cấu trúc, rằng một nhóm abel hữu hạn $G$ có một phần tử có cấp bằng số mũ của $G$.

1. Cho $g$ và $h$ có cấp lần lượt là $m$ và $n$ với $\gcd(m, n) = 1$. Chứng minh rằng $g + h$ có cấp $mn$.
2. Cho $e = p_1^{a_1} \cdots p_k^{a_k}$ là số mũ. Chứng minh rằng với mỗi $i$ có một phần tử có cấp chia hết cho $p_i^{a_i}$, và tìm một phần tử có cấp đúng bằng $p_i^{a_i}$.
3. Cộng các phần tử này lại.
:::

::: exercise exr:fab-units-two {level=3}
Cho $k \geq 3$.

1. Chứng minh rằng $5^{2^j} \equiv 1 + 2^{j+2} \pmod{2^{j+3}}$ với mọi $j \geq 0$.
2. Suy ra $5$ có cấp $2^{k-2}$ modulo $2^k$.
3. Chứng minh rằng $U(2^k)$ có đúng ba phần tử cấp 2, và tìm các phần tử đó.
:::

::: exercise exr:fab-uniqueness-direct {level=3}
Cho $G$ là một nhóm abel hữu hạn và $p$ là một số nguyên tố. Chứng minh rằng số các ước sơ cấp của $G$ là lũy thừa của $p$ bằng $\log_p |G[p]|$. Dùng điều này để chứng minh rằng $\mathbb{Z}/2 \times \mathbb{Z}/8 \not\cong \mathbb{Z}/2 \times \mathbb{Z}/2 \times \mathbb{Z}/4$. Chứng minh rằng $\mathbb{Z}/2 \times \mathbb{Z}/8$ và $\mathbb{Z}/4 \times \mathbb{Z}/4$ có cùng số phần tử bị $2$ triệt tiêu, và tìm một phép đếm phân biệt được hai nhóm này.
:::

::: exercise exr:fab-smith-1861 {level=4 source=smith1861}
Smith đã nghiên cứu các hệ phương trình tuyến tính $Ax = b$ trên các số nguyên. Cho $A$ là một ma trận $n \times n$ gồm các số nguyên với $\det A \neq 0$, và cho $b \in \mathbb{Z}^n$, viết dưới dạng cột.

1. Dùng dạng Smith $PAQ = D$ để chứng minh rằng $Ax = b$ có nghiệm $x \in \mathbb{Z}^n$ khi và chỉ khi $d_i$ chia hết thành phần thứ $i$ của $Pb$ với mọi $i$.
2. Chứng minh rằng số các $b$ thỏa mãn $0 \leq b_i < |\det A|$ với mọi $i$ sao cho hệ có nghiệm nguyên là $|\det A|^{n-1}$.
3. Giải hệ $2x + 4y = 6$, $6x + 8y = 10$ trên các số nguyên, và chứng minh rằng hệ $2x + 4y = 1$, $6x + 8y = 0$ không có nghiệm nguyên.
:::

::: exercise exr:fab-basis-theorem {level=4 source=frobeniusstickelberger1879}
Hãy chứng minh phần tồn tại của @cor:fab-elementary cho một $p$-nhóm abel hữu hạn $G$ mà không dùng ma trận, bằng quy nạp theo $|G|$.

1. Cho $g \in G$ có cấp lớn nhất $p^a$. Chứng minh rằng chỉ cần tìm một nhóm con $K$ với $\langle g \rangle \cap K = \{0\}$ và $\langle g \rangle + K = G$.
2. Giả sử $G \neq \langle g \rangle$. Chứng minh rằng có $h \notin \langle g \rangle$ với $ph \in \langle g \rangle$. Viết $ph = cg$, và dùng tính lớn nhất của $p^a$ để chứng minh rằng $p \mid c$.
3. Thay $h$ bởi $h' = h - (c/p) g$, sao cho $h'$ có cấp $p$ và $h' \notin \langle g \rangle$. Áp dụng giả thiết quy nạp cho $G / \langle h' \rangle$, trong đó $g + \langle h' \rangle$ vẫn có cấp $p^a$, rồi nâng phần bù trở lại $G$.
:::
