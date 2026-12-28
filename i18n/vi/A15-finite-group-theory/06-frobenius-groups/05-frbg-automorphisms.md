---
title: "Một tự đẳng cấu không có điểm bất động"
source: content/A15-finite-group-theory/06-frobenius-groups/05-frbg-automorphisms.md
source_hash: "5d5d8993"
translator: agent
reviewed_by: ""
---

Bây giờ ta quên đi phần lớn $H$. Một phần tử $h \ne 1$ của phần bù cho biết gì về hạt nhân? Nó tác động lên $N$ như một tự đẳng cấu chỉ giữ cố định phần tử 1.

::: definition def:frbg-fixed-point-free (Tự đẳng cấu không có điểm bất động) {lean="none: Mathlib có khái niệm này là MonoidHom.FixedPointFree"}
Cho $G$ là một nhóm. Một tự đẳng cấu $\alpha$ của $G$ là một **tự đẳng cấu không có điểm bất động** nếu 1 là phần tử $x \in G$ duy nhất có $\alpha(x) = x$.
:::

Vậy mỗi phần tử khác 1 của phần bù cho một tự đẳng cấu không có điểm bất động của $N$ (@prop:frbg-descriptions). Ngược lại, cho $\alpha$ là một tự đẳng cấu không có điểm bất động của một nhóm hữu hạn $G \ne 1$, và cho cấp của nó là một số nguyên tố $r$. Khi đó mọi lũy thừa $\alpha^k \ne 1$ cũng không có điểm bất động, vì $\alpha$ là một lũy thừa của mỗi lũy thừa đó. Vậy $G \rtimes \langle \alpha \rangle$ là một nhóm Frobenius với hạt nhân $G$.

Nếu cấp của $\alpha$ không phải là số nguyên tố, điều này có thể sai.

::: example ex:frbg-order-four (Một lũy thừa có các điểm bất động)
Trên $\mathbb{Z}/5 \times \mathbb{Z}/3$, cho $\alpha(x, y) = (2x, -y)$. Nếu $\alpha(x, y) = (x, y)$, thì $x = 0$ và $2y = 0$, nên $y = 0$. Vậy $\alpha$ không có điểm bất động, và cấp của nó là 4. Nhưng $\alpha^2(x, y) = (4x, y)$ giữ cố định ba phần tử $(0, y)$. Vậy $(\mathbb{Z}/5 \times \mathbb{Z}/3) \rtimes \langle \alpha \rangle$ không phải là một nhóm Frobenius với phần bù $\langle \alpha \rangle$.
:::

## Bốn hệ quả

Mệnh đề tiếp theo tập hợp những điều ta cần. Mọi phần đều suy ra từ phần đầu tiên, và phần này là một phép đếm.

::: proposition prop:frbg-automorphism (Các tự đẳng cấu không có điểm bất động của các nhóm hữu hạn) {lean="none: Mathlib có các phần 1 và 4, phần đầu là MonoidHom.FixedPointFree.commutatorMap_surjective"}
Cho $\alpha$ là một tự đẳng cấu không có điểm bất động của một nhóm hữu hạn $G$.

1. Ánh xạ $x \mapsto x^{-1}\alpha(x)$ từ $G$ đến $G$ là song ánh.
2. Với mỗi số nguyên tố $p$, có đúng một $p$-nhóm con Sylow $P$ của $G$ với $\alpha(P) = P$.
3. Nếu $M$ là một nhóm con chuẩn tắc của $G$ với $\alpha(M) = M$, thì $\alpha$ cảm sinh một tự đẳng cấu không có điểm bất động của $G/M$.
4. Nếu $\alpha^n = 1$ với một $n \ge 1$ nào đó, thì $x\,\alpha(x)\,\alpha^2(x) \cdots \alpha^{n-1}(x) = 1$ với mọi $x \in G$.
:::

::: proof
*Phần 1.* Giả sử $x^{-1}\alpha(x) = y^{-1}\alpha(y)$. Khi đó $yx^{-1} = \alpha(y)\alpha(x)^{-1} = \alpha(yx^{-1})$. Vậy $yx^{-1} = 1$ và $x = y$. Ánh xạ là đơn ánh, và $G$ hữu hạn.

*Phần 2, sự tồn tại.* Cho $Q$ là một $p$-nhóm con Sylow. Khi đó $\alpha(Q)$ cũng là một $p$-nhóm con Sylow, nên $\alpha(Q) = gQg^{-1}$ với một $g \in G$ nào đó (@thm:syl-second). Theo Phần 1, có một $x \in G$ với $x^{-1}\alpha(x) = g^{-1}$, tức là $\alpha(x) = xg^{-1}$. Đặt $P = xQx^{-1}$. Khi đó
$$
\alpha(P) = \alpha(x)\,\alpha(Q)\,\alpha(x)^{-1} = xg^{-1} \cdot gQg^{-1} \cdot gx^{-1} = P .
$$

*Phần 2, tính duy nhất.* Giả sử $\alpha$ biến cả $P$ và $gPg^{-1}$ thành chính chúng. Khi đó $gPg^{-1} = \alpha(g)P\alpha(g)^{-1}$, nên $g^{-1}\alpha(g)$ nằm trong $L = N_G(P)$. Tự đẳng cấu $\alpha$ biến $L$ thành chính nó, và thu hẹp của nó trên $L$ không có điểm bất động. Theo Phần 1 cho nhóm $L$, có một $y \in L$ với $y^{-1}\alpha(y) = g^{-1}\alpha(g)$. Theo Phần 1 cho $G$, ta được $g = y \in L$. Do đó $gPg^{-1} = P$.

*Phần 3.* Giả sử $\alpha(x)M = xM$. Khi đó $x^{-1}\alpha(x) \in M$. Theo Phần 1 cho nhóm $M$, có một $y \in M$ với $y^{-1}\alpha(y) = x^{-1}\alpha(x)$. Theo Phần 1 cho $G$, ta được $x = y$. Vậy $xM = M$.

*Phần 4.* Viết $x = y^{-1}\alpha(y)$ theo Phần 1. Khi đó tích là
$$
y^{-1}\alpha(y) \cdot \alpha(y)^{-1}\alpha^2(y) \cdots \alpha^{n-1}(y)^{-1}\alpha^n(y) = y^{-1}\alpha^n(y) = 1 .
$$
:::

Một tự đẳng cấu trong luôn có điểm bất động khác 1 nếu $G \ne 1$. Phép liên hợp bởi $g$ giữ cố định $g$, và phép liên hợp bởi 1 giữ cố định mọi phần tử. Vậy $S_3$ không có tự đẳng cấu không có điểm bất động nào, vì mọi tự đẳng cấu của nó là tự đẳng cấu trong. Lập luận này cũng đúng cho mọi nhóm $G \ne 1$ không có tự đẳng cấu ngoài.

## Cấp hai

::: proposition prop:frbg-order-two (Tự đẳng cấu không có điểm bất động cấp hai) {lean="none: Mathlib có kết quả này là MonoidHom.FixedPointFree.coe_eq_inv_of_sq_eq_one và commute_all_of_involutive"}
Cho $\alpha$ là một tự đẳng cấu không có điểm bất động của một nhóm hữu hạn $G$ với $\alpha^2 = 1$. Khi đó $\alpha(x) = x^{-1}$ với mọi $x \in G$. Nhóm $G$ là abel, và cấp của nó là số lẻ.
:::

::: proof
Theo phần 4 của @prop:frbg-automorphism với $n = 2$, ta có $x\,\alpha(x) = 1$, nên $\alpha(x) = x^{-1}$. Vì $\alpha$ là một đồng cấu, $y^{-1}x^{-1} = (xy)^{-1} = \alpha(xy) = x^{-1}y^{-1}$ với mọi $x, y$. Vậy $G$ là abel. Nếu $|G|$ chẵn, thì có một phần tử $x$ cấp 2. Nó thỏa mãn $x^{-1} = x$, nên $\alpha$ giữ cố định nó, và điều này là không thể.
:::

@fig:frbg-inversion cho thấy trường hợp $G = \mathbb{Z}/9$. Mệnh đề này cho lại phần chính của @prop:frbg-even.

::: figure fig:frbg-inversion {fig=a15-frbg-inversion width=0.85}
Tự đẳng cấu $\alpha(x) = -x$ của $\mathbb{Z}/9$. Bên trái: nó đổi chỗ các phần tử theo bốn cặp và chỉ giữ cố định 0. Bên phải: ánh xạ $x \mapsto \alpha(x) - x = -2x$ là song ánh. Các mũi tên của nó tạo thành chu trình $1 \to 7 \to 4 \to 1$, chu trình $2 \to 5 \to 8 \to 2$ và các khuyên tại 0, 3 và 6.
:::

Ở đây tính hữu hạn là cần thiết. Cho $F$ là nhóm tự do trên $a$ và $b$, và cho $\alpha$ đổi chỗ $a$ và $b$. Một từ rút gọn khác 1 được gửi tới một từ rút gọn khác, vì chữ cái đầu tiên thay đổi. Vậy $\alpha$ không có điểm bất động và có cấp 2, nhưng $F$ không abel.

## Cấp ba

Với các tự đẳng cấu cấp 3, nhóm không nhất thiết là abel.

::: example ex:frbg-heisenberg (Một hạt nhân không abel)
Cho $G$ là tập mọi bộ ba phần tử của $\mathbb{F}_7$ với phép nhân
$$
(a, b, c)(a', b', c') = (a + a', \, b + b', \, c + c' + ab') .
$$
Đây là nhóm các ma trận tam giác trên $3 \times 3$ có các số 1 trên đường chéo, với cấp $7^3 = 343$. Nó không abel: $(1, 0, 0)(0, 1, 0) = (1, 1, 1)$ và $(0, 1, 0)(1, 0, 0) = (1, 1, 0)$. Cho
$$
\alpha(a, b, c) = (2a, 2b, 4c) .
$$
Thành phần thứ ba của $\alpha(a, b, c)\,\alpha(a', b', c')$ là $4c + 4c' + 2a \cdot 2b'$, bằng 4 lần thành phần thứ ba của tích ban đầu. Vậy $\alpha$ là một tự đẳng cấu. Các số 2 và 4 có cấp 3 modulo 7, nên $\alpha$ có cấp 3. Các phương trình $2a = a$, $2b = b$ và $4c = c$ chỉ có nghiệm 0. Vậy $\alpha$ không có điểm bất động, và $G \rtimes \langle \alpha \rangle$ là một nhóm Frobenius cấp $343 \cdot 3 = 1029$. Hạt nhân $G$ của nó không abel.
:::

Nhóm $G$ trong ví dụ này có lớp lũy linh 2. Một tự đẳng cấu không có điểm bất động cấp 3 không bao giờ cho phép một lớp lớn hơn (@exr:frbg-order-three). Một tự đẳng cấu không có điểm bất động có cấp nguyên tố bất kỳ cho biết gì về một nhóm? Mục tiếp theo chứng minh câu trả lời của Thompson: nhóm ấy lũy linh.

::: check chk:frbg-automorphisms
1. Với những $n \ge 2$ nào thì $\mathbb{Z}/n$ có một tự đẳng cấu không có điểm bất động?
2. Tìm mọi tự đẳng cấu không có điểm bất động của $\mathbb{Z}/2 \times \mathbb{Z}/2$.
3. Cho $\alpha$ là một tự đẳng cấu không có điểm bất động cấp 5 của một nhóm hữu hạn $G$. $|G|$ có số dư nào modulo 5?
:::
