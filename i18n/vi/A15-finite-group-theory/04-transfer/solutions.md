---
title: "Lời giải"
source: content/A15-finite-group-theory/04-transfer/solutions.md
source_hash: "723c1f83"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tnsf-opening
1. Các số là 62, 66, 70, 74, 78, 82, 86, 90, 94 và 98. Không số nào trong đó là cấp của một nhóm đơn. 2-nhóm con Sylow có cấp 2 nên là cyclic, và theo @prop:tnsf-regular-sign thì có một nhóm con chuẩn tắc chỉ số 2.
2. Cấp của phần tử phải chia hết cho 4. Các phần tử 3 và 9 có cấp 4, còn 1, 5, 7 và 11 có cấp 12. Vậy các hoán vị lẻ là sáu số lẻ.
3. Với 1, các tổng là $1 = 1 + 0$, $2 = 2 + 0$ và $3 = 0 + 3$. Các phần tử hiệu chỉnh là 0, 0 và 3, với tổng 3. Với 2, các tổng là $2 = 2 + 0$, $3 = 0 + 3$ và $4 = 1 + 3$. Các phần tử hiệu chỉnh là 0, 3 và 3, với tổng 0.
:::

::: answer chk:tnsf-transfer
1. Lấy các phần tử đại diện $t_1 = 1$ và $t_2 = (1\ 2)$, và cho $g = (1\ 2)$. Khi đó $gt_1 = t_2$ và $gt_2 = t_1$. Cả hai phần tử hiệu chỉnh đều là 1, và giá trị là 1.
2. Với $H = G$ thì chỉ có một lớp kề, với phần tử đại diện 1 và phần tử hiệu chỉnh $g$. Vậy $V_{G \to G}$ là phép chiếu $G \to G/G'$. Với $H = 1$, nhóm đích là tầm thường, nên phép chuyển cũng tầm thường.
3. Các chu trình của $g$ trên các lớp kề có độ dài 1 hoặc $p$, và độ dài 1 không xảy ra. Vậy mỗi nhân tử trong @eq:tnsf-evaluation là $s_j^{-1}g^ps_j = 1$, và giá trị là tầm thường.
:::

::: answer chk:tnsf-center
1. Chỉ số của tâm là 4, nên ta được $g \mapsto g^4$. Đây là đồng cấu tầm thường, vì mọi cấp trong $D_4$ đều là ước của 4. Ánh xạ $g \mapsto g^2$ không phải là một đồng cấu. Với phép quay $r$ cấp 4 và một phép phản xạ $s$, ta có $(rs)^2 = 1$, nhưng $r^2s^2 = r^2 \ne 1$.
2. Ở đây $S = \{1, 2, 3, 4, 5\}$. Các bội của 5 có các số dư 5, 10, 4, 9 và 3. Hai số trong đó lớn hơn 5. Vậy $m = 2$, và 5 là một bình phương. Quả thật $4^2 = 16 = 5$ modulo 11.
3. Các nhóm $Q_8$ và $D_4$ là các ví dụ. Định lý cho $x^4 = 1$ với mọi $x \in G'$. Trong cả hai ví dụ, $G'$ có cấp 2, nên các phần tử của nó chỉ có cấp 1 và 2.
:::

::: answer chk:tnsf-burnside
1. Nhóm $S_3 \times S_3$ có 2-phần bù chuẩn tắc $A_3 \times A_3$, và $D_5$ có nhóm các phép quay. Trong $A_4 \times \mathbb{Z}/2$, các phần tử cấp 3 sinh ra $A_4 \times 1$, một nhóm cấp chẵn. Vậy không có 2-phần bù chuẩn tắc.
2. Có. Chỉ số $|N_G(P) : C_G(P)|$ là ước của $m$. Nó cũng là ước của $|\operatorname{Aut}(P)| = p^{e-1}(p-1)$, trong đó $|P| = p^e$. Vậy nó là 1, và ta áp dụng được @thm:tnsf-burnside.
3. Ở đây $P = V_4$ và $N_G(P) = A_4$. Các phần tử cấp 3 của $A_4$ hoán vị ba phần tử cấp 2 của $P$. Vậy $s_j^{-1}x^{r_j}s_j$ liên hợp với $x^{r_j}$ trong $N_G(P)$, nhưng không nhất thiết bằng nó. Thật ra $V$ là tầm thường, vì $A_5$ bằng nhóm con hoán tử của nó.
:::

::: answer chk:tnsf-cyclic-sylow
1. Với $D_{15}$, ta có $m = 15$, $n = 2$ và $r = 14$. Với nhóm cyclic, $m = 1$ và $n = 12$, và ta có thể lấy $r = 1$, vì mọi số đều bằng nhau modulo 1. Với nhóm cuối cùng, $m = 3$, $n = 4$ và $r = 2$.
2. Có 6 nhóm. Các số hạng khác 0 là 1 với $d = 42$, $(2^2 - 1)/(2 - 1) = 3$ với $d = 21$, 1 với $d = 14$, và 1 với $d = 7$.
3. Chỉ với 15, 33 và 35. Nếu $n$ chẵn và không phải là số nguyên tố, thì $D_{n/2}$ là một nhóm thứ hai. Các số lẻ còn lại dưới 40 không có ước chính phương và không phải là số nguyên tố là 21 và 39. Với chúng, 3 là ước của $7 - 1$ và của $13 - 1$, nên có một nhóm thứ hai.
:::

::: answer chk:tnsf-abelian-sylow
1. Nhóm $S_5$ có sáu 5-nhóm con Sylow, nên $|N| = 20$. Một phần tử cấp 4 trong $N$ tác động lên $P$ như một phần tử sinh của $\operatorname{Aut}(P)$. Vậy $N' = P$ và $Z(N) = 1$. Do đó $P \cap G' = P$ và $P \cap Z(N) = 1$.
2. Cho $u \in N$ tác động lên $P$ như một phần tử cấp 2. Khi đó $P \cap G'$ gồm các phần tử $y$ thỏa mãn $uyu^{-1} = y^{-1}$. Thật vậy, với một $y$ như thế, hoán tử $uyu^{-1}y^{-1} = y^{-2}$ nằm trong $N'$, và $y$ là một lũy thừa của nó, vì $p$ lẻ. Vậy $y \in P \cap G'$. Ngược lại, cho $x \in P \cap G'$. Phần tử $x \cdot uxu^{-1}$ nằm trong $P \cap G'$, và nó giao hoán với $u$ và với $C_G(P)$, nên nó nằm trong $Z(N)$. Theo phần 3 của @thm:tnsf-abelian-sylow, nó là 1.
3. Không. Theo @cor:tnsf-cyclic-either và chứng minh của nó, $P \cap G'$ là 1 hoặc $P$.
:::

::: answer chk:tnsf-sieve
1. Số 495 bị phép thử chuyển loại. Phép thử Sylow để lại cho mỗi số nguyên tố một ứng viên khác 1. Với $p = 11$, ứng viên duy nhất là 45, và $495/(45 \cdot 11) = 1$. Số $1001 = 7 \cdot 11 \cdot 13$ bị phép thử Sylow loại. Với $p = 13$, các ước của 77 là 1, 7, 11 và 77, và chỉ có 1 đồng dư với 1 modulo 13.
2. Số nguyên tố 7. Ứng viên duy nhất là $d = 8$, và $56/(8 \cdot 7) = 1$.
3. Ảnh của $G$ trong $S_d$ nằm trong $A_d$, vì $G$ không có nhóm con chỉ số 2. Với $n = 112$, số $d = 7$ cho $7! = 5040 = 45 \cdot 112$. Nhưng $7!/2 = 2520$ không phải là một bội của 112.
:::

::: answer chk:tnsf-multiplier
1. Không, nó có thương $\mathbb{Z}/3$. Đồng cấu là $x \mapsto (x, 1)$. Đồng cấu này không toàn ánh, và điều đó không mâu thuẫn với @thm:tnsf-universal, vì nhóm lớn hơn không hoàn hảo.
2. Không. Các $p$-nhóm con Sylow của $G$ có cấp 1 hoặc $p$, nên chúng là cyclic. Theo phần 3 của @thm:tnsf-universal, $p$ không là ước của $|M(G)|$.
3. Chỉ có $-1$. Trên $\mathbb{F}_5$, một ma trận $M$ với $M^2 = 1$ và định thức 1 là chéo hóa được, và mỗi trị riêng của nó là 1 hoặc $-1$. Điều kiện về định thức chỉ để lại hai ma trận $1$ và $-1$. Một ma trận nằm trên một tích của hai chuyển vị rời nhau có $M^2 = \pm 1$. Nó không phải là 1 hay $-1$, nên $M^2 = -1$, và $M$ có cấp 4.
:::

::: answer chk:tnsf-computing
1. Nó liệt kê $720/9 = 80$ lớp kề. Nhóm $S_6/S_6'$ có cấp 2, nên $S_6$ không có thương nào cấp 3. Theo @prop:tnsf-largest-quotient, ảnh là tầm thường.
2. Không có nhóm con chuẩn tắc nào chỉ số 3. Tổng quát hơn, không có thương nào khác 1 là một 3-nhóm, vì mọi 3-nhóm khác 1 đều có một thương cấp 3.
3. Để tìm các chu trình, với mỗi $t_i$ ta cần số thứ tự của lớp kề của $gt_i$. Đó là $n$ lần tìm kiếm trong danh sách, như trước. Sau đó các phần tử $s_j^{-1}g^{r_j}s_j$ tốn ít công, vì chúng không cần lần tìm kiếm nào.
:::

## Bài tập

::: solution exr:tnsf-cyclic
Cho $t_i = g^i$ với $0 \le i < k$. Với $i < k - 1$, ta có $gt_i = t_{i+1}$, với phần tử hiệu chỉnh 1. Với $i = k - 1$, ta có $gt_{k-1} = g^k = t_0g^k$, với phần tử hiệu chỉnh $g^k$. Vậy $V_{G \to H}(g) = g^k$, và $V_{G \to H}(x) = x^k$ với mọi $x \in G$. Điều này phù hợp với @thm:tnsf-center. Ảnh là $\langle g^k \rangle = H$. Hạt nhân gồm các $x$ thỏa mãn $x^k = 1$. Đó là nhóm con cấp $k$, sinh bởi $g^{n/k}$.
:::

::: solution exr:tnsf-twice-odd
2-nhóm con Sylow có cấp 2 nên là cyclic. Theo @cor:tnsf-smallest-prime, có một 2-phần bù chuẩn tắc $K$ cấp $m$. Vì $m > 1$ và $m < 2m$, nhóm $G$ không phải là nhóm đơn.

Một phần tử cấp lẻ có ảnh 1 trong nhóm $G/K$ cấp 2, nên nó nằm trong $K$. Ngược lại, mọi phần tử của $K$ đều có cấp lẻ. Vậy $K$ là tập các phần tử cấp lẻ, và các phần tử cấp 2 nằm ngoài $K$.
:::

::: solution exr:tnsf-84
Ta có $84 = 12 \cdot 7$. Số các 7-nhóm con Sylow là ước của 12 và đồng dư với 1 modulo 7. Vậy nó là 1, và 7-nhóm con Sylow $P$ là chuẩn tắc. Do đó $G$ không phải là nhóm đơn.

Thương $G/P$ có cấp $12 = 2^2 \cdot 3$. Nó giải được theo @cor:solv-pq, và $P$ là cyclic. Theo @thm:solv-closure, $G$ giải được.
:::

::: solution exr:tnsf-normal-abelian
Cho $a \in A$. Vì $A$ chuẩn tắc, $at_iA = t_i(t_i^{-1}at_i)A = t_iA$. Vậy $a$ giữ cố định mọi lớp kề. Mọi chu trình đều có độ dài 1, và @lem:tnsf-evaluation cho công thức.

Cho $u \in G$ và $V = V_{G \to A}$. Nếu $gt_i = t_{i'}h_i$, thì $ugu^{-1} \cdot ut_iu^{-1} = ut_{i'}u^{-1} \cdot uh_iu^{-1}$. Các phần tử $ut_iu^{-1}$ lại là các phần tử đại diện của các lớp kề của $A = uAu^{-1}$. Vậy $V(ugu^{-1}) = uV(g)u^{-1}$. Nhưng $V$ là một đồng cấu đến một nhóm abel, nên $V(ugu^{-1}) = V(g)$. Do đó $V(g)$ giao hoán với mọi $u \in G$.

Cho $G = D_n$, cho $A$ là nhóm các phép quay, và lấy các phần tử đại diện 1 và $s$ với một phép phản xạ $s$. Với một phép quay $a$, ta được $V(a) = a \cdot s^{-1}as = aa^{-1} = 1$. Một phép phản xạ $t$ đổi chỗ hai lớp kề. Vậy chỉ có một chu trình, độ dài của nó là 2, và $V(t) = t^2 = 1$. Phép chuyển là tầm thường.
:::

::: solution exr:tnsf-steps
Cho $t_1, \dots, t_n$ là các phần tử đại diện của các lớp kề của $H$ trong $G$, và cho $u_1, \dots, u_l$ là các phần tử đại diện của các lớp kề của $K$ trong $H$. Khi đó các tích $t_iu_j$ là các phần tử đại diện của các lớp kề của $K$ trong $G$.

Cho $g \in G$ và $gt_i = t_{i'}h_i$ với $h_i \in H$. Với mỗi $h \in H$, viết $hu_j = u_{j'}k_j(h)$ với $k_j(h) \in K$, trong đó $j'$ phụ thuộc vào $j$ và $h$. Khi đó
$$
gt_iu_j = t_{i'}h_iu_j = t_{i'}u_{j'}\,k_j(h_i) .
$$
Vậy các phần tử hiệu chỉnh của $g$ đối với $K$ là các phần tử $k_j(h_i)$. Với $i$ cố định, tích của chúng theo mọi $j$ là $V_{H \to K}(h_i)$. Do đó
$$
V_{G \to K}(g) = \prod_i V_{H \to K}(h_i) = \bar V\Bigl(\prod_i h_iH'\Bigr) = \bar V(V_{G \to H}(g)) .
$$
:::

::: solution exr:tnsf-kernel
1. Phép liên hợp hoán vị các phần tử có cấp nguyên tố cùng nhau với $p$. Vậy $O = O^p(G)$ là chuẩn tắc. Với một số nguyên tố $q \ne p$, các $q$-nhóm con Sylow của $G$ nằm trong $O$. Vậy $|G : O|$ không chia hết cho $q$, và $G/O$ là một $p$-nhóm. Nếu $M$ là một nhóm con chuẩn tắc và $G/M$ là một $p$-nhóm, thì một phần tử có cấp nguyên tố cùng nhau với $p$ có ảnh 1 trong $G/M$. Vậy $M$ chứa mọi phần tử sinh của $O$, và $O \le M$.
2. Cho $M = G'O$. Thương $G/M$ là abel, và nó là một $p$-nhóm theo phần 1. Vậy $\ker V \le M$ theo @prop:tnsf-largest-quotient. Ngược lại, $G/\ker V$ đẳng cấu với một nhóm con của $P/P'$, nên nó là một $p$-nhóm abel. Do đó $G' \le \ker V$, và $O \le \ker V$ theo phần 1. Vậy $\ker V = M$.
3. Vì $G/O$ là một $p$-nhóm, ảnh của nhóm con Sylow $P$ trong đó là toàn bộ nhóm. Vậy $G/O \cong P/(P \cap O)$ là abel nếu $P$ là abel. Khi đó $G' \le O$, và hạt nhân là $O$. Trong $D_4$, chỉ có 1 có cấp lẻ, nên $O^2(D_4) = 1$. Hạt nhân là $D_4'$, một nhóm cấp 2.
:::

::: solution exr:tnsf-pqr
Cho $p$ là số nhỏ nhất trong ba số nguyên tố. Các $p$-nhóm con Sylow có cấp $p$ và là cyclic. Theo @cor:tnsf-smallest-prime, có một nhóm con chuẩn tắc $K$ cấp $qr$. Nó giải được theo @cor:solv-pq, và $G/K$ có cấp $p$. Theo @thm:solv-closure, $G$ giải được. (Tính giải được cũng suy ra từ @thm:tnsf-metacyclic, vì mọi nhóm con Sylow đều cyclic.)
:::

::: solution exr:tnsf-torsion-free
Cho $n = |G : Z|$. Theo @thm:tnsf-center, ánh xạ $g \mapsto g^n$ là một đồng cấu $G \to Z$. Hạt nhân của nó gồm các phần tử có cấp hữu hạn, nên là 1. Do đó $G$ đẳng cấu với một nhóm con của $Z \cong \mathbb{Z}$. Nhóm con này khác 1, vì $G$ vô hạn. Mọi nhóm con khác 0 của $\mathbb{Z}$ đều đẳng cấu với $\mathbb{Z}$.
:::

::: solution exr:tnsf-396
Giả sử $G$ là một nhóm đơn cấp 396. Các ước của 36 là 1, 2, 3, 4, 6, 9, 12, 18 và 36. Chỉ có 1 và 12 đồng dư với 1 modulo 11. Vậy có mười hai 11-nhóm con Sylow. Với một nhóm $P$ trong số đó, ta có $|N_G(P)| = 396/12 = 33$. Chỉ số $|N_G(P) : C_G(P)|$ là ước của $33/11 = 3$ và của $|\operatorname{Aut}(P)| = 10$. Vậy nó là 1. Theo @thm:tnsf-burnside, $G$ có một nhóm con chuẩn tắc cấp 36, mâu thuẫn.
:::

::: solution exr:tnsf-420
Giả sử $G$ là một nhóm đơn cấp 420. Các ước của 60 đồng dư với 1 modulo 7 là 1 và 15. Vậy có mười lăm 7-nhóm con Sylow. Cho $P$ là một nhóm trong số đó. Khi đó $|N_G(P)| = 28$. Chỉ số $|N_G(P) : C_G(P)|$ là ước của 4 và của $|\operatorname{Aut}(P)| = 6$, nên nó là 1 hoặc 2. Theo @thm:tnsf-burnside, nó không phải là 1. Vậy $|C_G(P)| = 14$, và có một phần tử $u$ cấp 2 giao hoán với mọi phần tử của $P$.

Cho $G$ tác động lên mười lăm 7-nhóm con Sylow bằng phép liên hợp. Tác động này là trung thành, vì $G$ là nhóm đơn. Nhóm $P$ giữ cố định điểm $P$ và không giữ cố định điểm $Q$ nào khác, vì $Q$ là 7-nhóm con Sylow duy nhất của $N_G(Q)$. Vậy $P$ có hai quỹ đạo độ dài 7 trên các điểm khác.

Phần tử $u$ giữ cố định điểm $P$, và nó hoán vị các quỹ đạo của $P$. Giả sử $u$ đưa một quỹ đạo $B$ đến chính nó. Với $y \in B$, có $x \in P$ với $uy = xy$. Với $z \in P$, ta được $u(zy) = zuy = x(zy)$, nên $u$ tác động lên $B$ như $x$. Từ $u^2 = 1$, ta được $x^2 = 1$ trên $B$, và vì thế $x = 1$. Do đó $u$ giữ cố định mọi điểm của $B$. Nếu điều này xảy ra với một quỹ đạo, thì $u$ cũng đưa quỹ đạo kia đến chính nó, và nó giữ cố định cả 15 điểm. Điều này không thể xảy ra.

Vậy $u$ đổi chỗ hai quỹ đạo. Nó là một tích của 7 chuyển vị, tức là một hoán vị lẻ. Các phần tử chẵn tạo thành một nhóm con chuẩn tắc chỉ số 2 trong $G$, mâu thuẫn.
:::

::: solution exr:tnsf-order-four
Nếu $P$ là cyclic, thì $G$ sẽ có một 2-phần bù chuẩn tắc theo @cor:tnsf-smallest-prime. Đó sẽ là một nhóm con chuẩn tắc khác 1 và khác $G$, vì một nhóm không abel không có cấp 4. Vậy $P \cong V_4$, và $\operatorname{Aut}(P)$ có cấp 6. Nhóm $P$ là abel, nên $P \le C_G(P)$, và $|N_G(P) : C_G(P)|$ là số lẻ. Nó là ước của 6, nên nó là 1 hoặc 3. Theo @thm:tnsf-burnside, nó không phải là 1.

Vậy 3 là ước của $|G|$, và 4 cũng là ước của $|G|$. Một phần tử của $N_G(P)$ có ảnh cấp 3 trong $\operatorname{Aut}(P)$ hoán vị ba phần tử cấp 2 của $P$ theo một chu trình. Vậy chúng liên hợp với nhau trong $G$. Mọi phần tử cấp 2 của $G$ đều nằm trong một 2-nhóm con Sylow, và theo @thm:syl-second, nó liên hợp với một phần tử của $P$. Do đó mọi phần tử cấp 2 liên hợp với nhau.
:::

::: solution exr:tnsf-cyclic-numbers
Giả sử $n$ và $\varphi(n)$ không có ước nguyên tố chung. Nếu $p^2$ là ước của $n$, thì $p$ sẽ là ước của $\varphi(n)$. Vậy $n$ không có ước chính phương. Cho $|G| = n$. Mọi nhóm con Sylow đều cyclic, và @thm:tnsf-metacyclic cho $a$ và $b$ có cấp $m$ và $k$ với $n = mk$ và $bab^{-1} = a^r$. Cấp của $r$ trong nhóm các phần tử khả nghịch modulo $m$ là ước của $k$, vì $r^k$ bằng 1 modulo $m$. Cấp này cũng là ước của $\varphi(m)$, và $\varphi(m)$ là ước của $\varphi(n)$. Vậy nó là một ước chung của $n$ và $\varphi(n)$, và nó là 1. Do đó $m$ là ước của $r - 1$. Nhưng $m$ nguyên tố cùng nhau với $r - 1$, nên $m = 1$, và $G = \langle b \rangle$ là cyclic.

Ngược lại, giả sử số nguyên tố $p$ là ước của $n$ và của $\varphi(n)$. Khi đó $p^2$ là ước của $n$, hoặc $p$ là ước của $q - 1$ với một ước nguyên tố $q$ của $n$. Trong trường hợp thứ nhất, nhóm $\mathbb{Z}/p \times \mathbb{Z}/(n/p)$ có cấp $n$. Nó không cyclic, vì nó chứa hai nhóm con cấp $p$. Trong trường hợp thứ hai, $\operatorname{Aut}(\mathbb{Z}/q)$ có một phần tử cấp $p$. Vậy có một nhóm không abel $\mathbb{Z}/q \rtimes \mathbb{Z}/p$. Tích của nó với $\mathbb{Z}/(n/(pq))$ có cấp $n$ và không cyclic.
:::

::: solution exr:tnsf-perfect-quotients
1. Cho $\pi : G \to G/N$ là phép chiếu. Ảnh của các hoán tử của $G$ là các hoán tử của $G/N$. Vậy $(G/N)' = \pi(G') = \pi(G) = G/N$. Nhóm $\mathrm{SL}_2(5)$ là hoàn hảo theo @prop:tnsf-a5-cover. Nhóm con chuẩn tắc $\{1, -1\}$ của nó là abel và khác 1, nên không hoàn hảo.
2. Ảnh của $G'$ trong $G/N$ là $(G/N)' = G/N$. Vậy $G = G'N$. Nhưng $N = N' \le G'$, và do đó $G = G'$.
3. Kết quả là 60. Nhóm $A_5$ là nhóm đơn và không abel, nên nó hoàn hảo. Cho $G \ne 1$ là một nhóm hoàn hảo hữu hạn, và cho $M$ là một nhóm con chuẩn tắc của $G$, khác $G$, có cấp lớn nhất có thể. Khi đó $G/M$ là nhóm đơn, và theo phần 1 thì nó hoàn hảo, nên nó không abel. Theo @prop:syl-not-simple, cấp của nó ít nhất là 60.
:::

::: solution exr:tnsf-264
Giả sử $G$ là một nhóm đơn cấp 264. Các ước của 24 đồng dư với 1 modulo 11 là 1 và 12. Vậy có mười hai 11-nhóm con Sylow. Cho $P$ là một nhóm trong số đó. Khi đó $|N_G(P)| = 22$. Chỉ số $|N_G(P) : C_G(P)|$ là ước của 2, và theo @thm:tnsf-burnside, nó không phải là 1. Vậy $C_G(P) = P$, và $N_G(P)$ chứa một phần tử $u$ cấp 2 không nằm trong $C_G(P)$. Tự đẳng cấu cấp 2 duy nhất của một nhóm cyclic cấp 11 là $x \mapsto x^{-1}$. Vậy $uxu^{-1} = x^{-1}$ với $x \in P$.

Cho $G$ tác động lên mười hai 11-nhóm con Sylow bằng phép liên hợp. Nhóm $P$ giữ cố định điểm $P$ và không giữ cố định điểm nào khác, nên 11 điểm khác tạo thành một quỹ đạo $B$ của $P$. Vì $u$ chuẩn hóa $P$, nó giữ cố định điểm $P$ và đưa $B$ đến chính nó. Số điểm của $B$ là số lẻ, nên $u$ giữ cố định một điểm $y \in B$. Mỗi điểm của $B$ là $xy$ với đúng một $x \in P$, và
$$
u(xy) = uxu^{-1}\,uy = x^{-1}y .
$$
Nó chỉ bằng $xy$ khi $x = 1$. Vậy $u$ có hai điểm bất động và 5 chuyển vị, và nó là một hoán vị lẻ. Khi đó $G$ có một nhóm con chỉ số 2, mâu thuẫn.
:::

::: solution exr:tnsf-756
Giả sử $G$ là một nhóm đơn cấp 756. Kế hoạch là chứng minh rằng hai 3-nhóm con Sylow khác nhau bất kỳ có giao nhỏ, và mỗi giao như thế tạo ra đủ nhiều phần tử cấp 6. Khi đó có quá nhiều phần tử. Như trong Mục 4.7, $|G|$ là ước của $d!/2$ nếu $G$ có một nhóm con chỉ số $d > 1$. Vậy không có nhóm con nào chỉ số 2, 4 hoặc 7, vì $2!/2 = 1$, $4!/2 = 12$ và $7!/2 = 2520$.

*Các phần tử cấp 7.* Các ước của 108 đồng dư với 1 modulo 7 là 1 và 36. Vậy có ba mươi sáu 7-nhóm con Sylow, và chúng chứa $36 \cdot 6 = 216$ phần tử cấp 7. Với một nhóm $S$ trong số đó, ta có $|N_G(S)| = 21$. Theo @thm:tnsf-burnside, $N_G(S) \ne C_G(S)$, nên $C_G(S) = S$. Nói riêng, không có phần tử cấp 3 nào giao hoán với một phần tử cấp 7.

*Các 3-nhóm con Sylow.* Số các nhóm con này là ước của 28 và đồng dư với 1 modulo 3, nên nó là 4, 7 hoặc 28. Nó là chỉ số của một chuẩn hóa tử, nên nó là 28. Cho $P$ và $Q$ là hai 3-nhóm con Sylow khác nhau, và cho $D = P \cap Q$.

*$D$ không có cấp 9.* Giả sử $D$ có cấp 9. Khi đó $D$ có chỉ số 3 trong $P$ và trong $Q$, nên nó chuẩn tắc trong cả hai theo @prop:solv-normalizers-grow. Nhóm $H = N_G(D)$ chứa $P$ và $Q$. Cấp của nó là $27j$ với $j \mid 28$. Số các 3-nhóm con Sylow của nó là 4, 7 hoặc 28, và là ước của $j$. Vậy $j$ là 4, 7, 14 hoặc 28, và chỉ số của $H$ tương ứng là 7, 4, 2 hoặc 1. Ba trường hợp đầu không thể xảy ra. Trong trường hợp cuối, $D$ chuẩn tắc trong $G$, và điều này cũng không thể xảy ra.

*Chuẩn hóa tử của $D$ với $|D| = 3$.* Cho $H = N_G(D)$. Theo @prop:solv-normalizers-grow, các nhóm $N_P(D)$ và $N_Q(D)$ có cấp ít nhất là 9. Nếu $H$ chỉ có một 3-nhóm con Sylow $R$, thì $R$ sẽ chứa cả hai nhóm này. Nếu $|R| = 27$, thì giao của $R$ với $P$ và giao của $R$ với $Q$ đều có ít nhất 9 phần tử, và do đó $P = R = Q$ theo bước vừa rồi. Nếu $|R| = 9$, thì $R = N_P(D) = N_Q(D)$ nằm trong $P \cap Q$. Cả hai trường hợp đều không thể xảy ra.

Một phần tử cấp 7 trong $H$ sẽ giao hoán với mọi phần tử của $D$, vì $\operatorname{Aut}(D)$ có cấp 2. Vậy 7 không là ước của $|H|$. Do đó $H$ có đúng bốn 3-nhóm con Sylow, và $|H|$ là $4 \cdot 9$ hoặc $4 \cdot 27$. Số thứ hai cho chỉ số 7. Vậy $|H| = 36$.

*Các phần tử cấp 6.* Nhóm $H$ tác động lên bốn 3-nhóm con Sylow của nó bằng phép liên hợp. Mỗi nhóm trong đó có cấp 9 và là chuẩn hóa tử của chính nó trong $H$. Vậy hạt nhân của $H \to S_4$ là giao của bốn nhóm này. Hạt nhân chứa nhóm con chuẩn tắc $D$ và có cấp nhỏ hơn 9, nên nó là $D$. Ảnh có cấp 12, và nó là $A_4$. Tâm hóa tử $C_H(D)$ chứa $D$ và có chỉ số 1 hoặc 2 trong $H$. Nhưng $A_4$ không có nhóm con chỉ số 2, nên $C_H(D) = H$.

Cho $W$ là nghịch ảnh của $V_4$ trong $H$. Nhóm con $D$ nằm trong tâm của $W$, với $|D| = 3$ và $W/D \cong V_4$. Theo @cor:tnsf-central-factor, $W = D \times T$ với $T \cong V_4$. Với một phần tử sinh $z$ của $D$ và một phần tử $u$ cấp 2 trong $T$, tích $zu$ có cấp 6. Có $2 \cdot 3 = 6$ tích như thế. Từ $x = zu$, ta tìm lại được $z = x^4$ và $u = x^3$, và do đó cả $D$. Vậy các nhóm $D$ khác nhau cho các phần tử cấp 6 khác nhau.

*Phép đếm.* Cho $\mathcal{D}$ là tập tất cả các giao cấp 3 của hai 3-nhóm con Sylow. Cho $D \in \mathcal{D}$. Nếu $D$ nằm trong một 3-nhóm con Sylow $P$, thì $N_P(D)$ là một trong bốn 3-nhóm con Sylow của $N_G(D)$. Các $P$ khác nhau cho các nhóm khác nhau, vì hai nhóm $P$ khác nhau không bao giờ có 9 phần tử chung. Vậy $D$ nằm trong nhiều nhất bốn 3-nhóm con Sylow.

Nếu ta đếm mỗi phần tử một lần cho mỗi nhóm chứa nó, thì hai mươi tám 3-nhóm con Sylow có $28 \cdot 26 = 728$ phần tử khác 1. Nếu một phần tử như thế nằm trong nhiều hơn một nhóm, thì nó sinh ra một $D \in \mathcal{D}$ nào đó, và nó được đếm nhiều nhất 4 lần. Có $2\,|\mathcal{D}|$ phần tử nằm trong nhiều hơn một nhóm. Vậy số các phần tử $x \ne 1$ có cấp là một lũy thừa của 3 ít nhất là $728 - 3 \cdot 2\,|\mathcal{D}|$. Có ít nhất $6\,|\mathcal{D}|$ phần tử cấp 6. Cùng với các phần tử cấp 7, ta được ít nhất
$$
728 - 6\,|\mathcal{D}| + 6\,|\mathcal{D}| + 216 = 944
$$
phần tử. Nhưng $G$ chỉ có 756 phần tử, mâu thuẫn.
:::

::: solution exr:tnsf-stem-cyclic
Cho $Z = \ker \pi$. Nó nằm trong tâm của $E$, và chỉ số của nó là $|G|$. Vậy tâm của $E$ có chỉ số hữu hạn, và $E'$ hữu hạn theo @thm:tnsf-schur. Vì $Z \le E'$, nhóm $Z$ hữu hạn, và do đó $E$ cũng hữu hạn.

Cho $p$ là một số nguyên tố và $\hat P$ là một $p$-nhóm con Sylow của $E$. Ảnh của nó trong $G$ là một $p$-nhóm con Sylow của $G$, và ảnh này là cyclic. Vậy $\hat P/(\hat P \cap Z)$ là cyclic, và $\hat P \cap Z$ nằm trong tâm của $\hat P$. Do đó $\hat P$ là abel. Theo @thm:tnsf-stem, $p$ không là ước của $|Z|$. Điều này đúng với mọi số nguyên tố $p$, nên $Z = 1$. Vì $\pi$ là toàn ánh, nó là một đẳng cấu.
:::

::: solution exr:tnsf-squarefree-count
1. Có 608 số dưới 1000 không có ước chính phương, nếu ta đếm cả 1. Bảng dưới đây cho biết mỗi giá trị xuất hiện bao nhiêu lần, và cấp nhỏ nhất có giá trị này.

| Giá trị của $f$ | Số lần | Cấp nhỏ nhất |
| --- | --- | --- |
| 1 | 325 | 1 |
| 2 | 165 | 6 |
| 3 | 1 | 609 |
| 4 | 68 | 30 |
| 5 | 5 | 273 |
| 6 | 27 | 42 |
| 7 | 1 | 903 |
| 8 | 4 | 510 |
| 12 | 9 | 210 |
| 18 | 1 | 930 |
| 24 | 2 | 546 |

2. Giá trị lớn nhất là 24, với các cấp $546 = 2 \cdot 3 \cdot 7 \cdot 13$ và $798 = 2 \cdot 3 \cdot 7 \cdot 19$.
3. Mỗi giá trị 3 và 7 chỉ xuất hiện một lần. Với $609 = 3 \cdot 7 \cdot 29$, số nguyên tố 3 có thể tác động lên 7, và 7 có thể tác động lên 29, nhưng 3 không thể tác động lên 29. Các số hạng là 1 với $d = 609$, 1 với $d = 203$ và 1 với $d = 87$. Với $903 = 3 \cdot 7 \cdot 43$, số nguyên tố 3 còn có thể tác động lên 43. Các số hạng là 1 với $d = 903$, $(3^2 - 1)/(3 - 1) = 4$ với $d = 301$, 1 với $d = 129$ và 1 với $d = 43$.

Chương trình cộng một số hạng cho mỗi ước $d$ của $n$. Lời gọi `Factors(n)` cho các số nguyên tố `P` cùng với số mũ của chúng. Số hạng được tính như sau.

```go file=examples/A15/transfer/holder.go region=holder
term := 1
for _, x := range Factors(n / d) {
    pc := 1 // p^c with the number c of the primes q = 1 mod p in d
    for _, y := range Factors(d) {
        if y.P%x.P == 1 {
            pc *= x.P
        }
    }
    term *= (pc - 1) / (x.P - 1)
}
sum += term
```
:::

::: solution exr:tnsf-lean-transfer
Trong một nhóm abel, phép liên hợp không thay đổi gì. Vậy mỗi nhân tử $s_j^{-1}g^{r_j}s_j$ là $g^{r_j}$, và định lý trong Mathlib cho $g^{|G : H|}$. Chỉ số là $6/2 = 3$. Nếu $g$ có cấp 6, thì $g^3 \ne 1$.

```lean
import Mathlib

variable {G : Type*} [CommGroup G] [Finite G] (H : Subgroup G)

theorem transfer_pow (g : G) :
    ((MonoidHom.transfer (MonoidHom.id H) g : H) : G) = g ^ H.index := by
  -- every conjugate of a power of g is this power
  have key : ∀ (k : ℕ) (s : G), s⁻¹ * g ^ k * s ∈ H → s⁻¹ * g ^ k * s = g ^ k := by
    intro k s _
    rw [mul_comm s⁻¹, inv_mul_cancel_right]
  rw [MonoidHom.transfer_eq_pow (MonoidHom.id H) g key]
  rfl

theorem transfer_cube (hG : Nat.card G = 6) (hH : Nat.card H = 2) (g : G) :
    ((MonoidHom.transfer (MonoidHom.id H) g : H) : G) = g ^ 3 := by
  have h := H.card_mul_index
  have hi : H.index = 3 := by rw [hG, hH] at h; omega
  rw [transfer_pow, hi]

theorem transfer_ne_one (hG : Nat.card G = 6) (hH : Nat.card H = 2) (g : G)
    (hg : orderOf g = 6) : MonoidHom.transfer (MonoidHom.id H) g ≠ 1 := by
  intro h
  have h3 : g ^ 3 = 1 := by rw [← transfer_cube H hG hH g, h]; rfl
  have := orderOf_dvd_of_pow_eq_one h3
  rw [hg] at this
  omega
```
:::
