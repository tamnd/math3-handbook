---
title: "Nhóm con Fitting suy rộng"
source: content/A15-finite-group-theory/07-fitting-subgroups/05-gfit-generalized.md
source_hash: "55608976"
translator: agent
reviewed_by: ""
---

Ta có hai nhóm con chuẩn tắc của $G$ giao hoán với nhau: nhóm lũy linh $F(G)$ và tầng $E(G)$. Trong $S_4$, nhóm thứ nhất là đủ, còn trong $S_5$ thì nhóm thứ hai là đủ. Trong nhóm cấp 240 ở Mục 7.1, ta cần cả hai. Tích của chúng là nhóm con mà chương này đang tìm.

::: definition def:gfit-generalized (Nhóm con Fitting suy rộng) {lean="none: không có trong Mathlib"}
**Nhóm con Fitting suy rộng** của một nhóm hữu hạn $G$ là tích $F^*(G) = E(G)F(G)$.
:::

Nó là một nhóm con đặc trưng của $G$. Nếu $G$ giải được, nó không có thành phần nào, và $F^*(G) = F(G)$. Giao $E(G) \cap F(G)$ là một nhóm con chuẩn tắc lũy linh của $E(G)$, và nó nằm trong $Z(E(G))$ theo @eq:gfit-ef. Vì $Z(E(G))$ là một nhóm con chuẩn tắc abel của $G$, nó nằm trong $F(G)$. Vậy $E(G) \cap F(G) = Z(E(G))$.

## Nó chứa tâm hóa tử của nó

::: theorem thm:gfit-bender (Bender) {lean="none: không có trong Mathlib"}
Cho $G$ là một nhóm hữu hạn. Khi đó $C_G(F^*(G)) \le F^*(G)$.
:::

Chứng minh đi theo chứng minh cho các nhóm giải được ở @thm:gfit-solvable. Ở đó, một nhóm con chuẩn tắc tối tiểu $M/Z$ là abel và cho một mâu thuẫn. Bây giờ nó cũng có thể là một tích của các nhóm đơn không abel. Khi đó nó tạo ra một thành phần nằm không đúng chỗ.

::: proof
Cho $F = F(G)$, $C = C_G(F^*(G))$ và $Z = C \cap F^*(G)$. Tất cả đều là các nhóm con chuẩn tắc của $G$. Nhóm $C$ giao hoán với $Z \le F^*(G)$, nên $Z \le Z(C)$. Giả sử $C \ne Z$. Khi đó $C/Z$ chứa một nhóm con chuẩn tắc tối tiểu $M/Z$ của $G/Z$.

*Trường hợp $M/Z$ là abel.* Vì $M \le C$ giao hoán với $Z$, dãy $1 \le Z \le M$ là một dãy tâm. Vậy $M$ là một nhóm con chuẩn tắc lũy linh của $G$, và $M \le F$. Khi đó $M \le C \cap F^*(G) = Z$, điều này sai.

*Trường hợp $M/Z$ không abel.* Theo @thm:prim-minimal-normal, nó là một tích của các nhóm đơn không abel, mỗi nhóm đơn chuẩn tắc trong $M/Z$. Cho $L/Z$ là một trong số đó. Ta áp dụng @lem:gfit-lift với $D = M$: nhóm $K = [L, L]$ là một thành phần của $G$. Vậy $K \le E(G) \le F^*(G)$. Nhưng $K \le M \le C$ giao hoán với $F^*(G)$, nên $K$ giao hoán với chính nó, tức là $K$ abel. Một thành phần thì không abel, nên đây là một mâu thuẫn.
:::

Cùng với @eq:gfit-bound, điều này trả lời câu hỏi của Mục 7.1. Nếu $N = F^*(G)$, thì $G/Z(N)$ nhúng vào $\operatorname{Aut}(N)$. Nói riêng, với một nhóm $N$ cho trước, chỉ có hữu hạn nhóm hữu hạn $G$ có $F^*(G) \cong N$. Định lý cũng cho thấy rằng $F^*(G) \ne 1$ với $G \ne 1$.

::: example ex:gfit-star (Bốn nhóm con Fitting suy rộng)
*Nhóm $S_5$.* Ở đây $F(S_5) = 1$. Nhóm đơn $A_5$ là một thành phần. Một thành phần khác sẽ giao hoán với $A_5$, nhưng $C_{S_5}(A_5) = 1$. Vậy $F^*(S_5) = E(S_5) = A_5$.

*Nhóm $\mathrm{SL}_2(5)$.* Nó là tựa đơn, nên $F^*(\mathrm{SL}_2(5)) = \mathrm{SL}_2(5)$. Nhóm con Fitting là tâm $\{\pm I\}$. Với nhóm $G = \mathrm{SL}_2(5) \cdot \langle 2I \rangle$, ta được $E(G) = \mathrm{SL}_2(5)$, $F(G) = \langle 2I \rangle$ và $F^*(G) = G$.

*Nhóm $A_5 \times S_4$.* Tầng chứa $A_5 \times 1$. Một thành phần khác sẽ giao hoán với nhóm con này, nên sẽ nằm trong $1 \times S_4$, một nhóm giải được. Vậy $E = A_5 \times 1$. Hình chiếu của một nhóm con chuẩn tắc lũy linh lên $A_5$ chuẩn tắc và lũy linh, nên nhóm con chuẩn tắc lũy linh đó nằm trong $1 \times S_4$. Do đó $F = 1 \times V_4$, và $F^*(A_5 \times S_4) = A_5 \times V_4$ có cấp 240, xem @fig:gfit-star.

*Nhóm $W = A_5 \wr \mathbb{Z}/2$ cấp 7200.* Cho $B = A_5 \times A_5$ là nhóm cơ sở của nó. Một phần tử của $W$ giao hoán với mọi phần tử của $B$ thì không đổi chỗ hai nhân tử, nên nó nằm trong $B$ và là $1$. Hai nhân tử là các thành phần, và một thành phần khác sẽ nằm trong $C_W(B) = 1$. Nhóm $F(W)$ giao hoán với $B = E(W)$ theo @eq:gfit-ef, nên nó cũng là $1$. Vậy $F^*(W) = B$ có cấp 3600.
:::

::: figure fig:gfit-star {fig=a15-gfit-star width=0.8}
Các nhóm con $E = E(G)$ và $F = F(G)$ có giao là $Z(E)$ và sinh ra $F^* = F^*(G)$. Tâm hóa tử của $F^*$ là $Z(F)$, nằm trong $F$. Các con số là các cấp đối với nhóm $A_5 \times S_4$.
:::

Ta dễ dàng chỉ ra tâm hóa tử trong định lý. Một phần tử của $F^*(G)$ giao hoán với mọi phần tử của $F^*(G)$ thì nằm trong tâm của $F^*(G)$. Tâm của $F^*(G)$ là một nhóm con chuẩn tắc abel của $G$, nên nó nằm trong $F(G)$ và trong $Z(F(G))$. Theo chiều ngược lại, $Z(F(G))$ giao hoán với $E(G)$ và với $F(G)$. Vậy
$$
C_G(F^*(G)) = Z(F(G)) .
$$ {#eq:gfit-star-center}

Nếu không có phần lũy linh, nhóm con Fitting suy rộng là một nhóm con mà ta đã biết từ Chương 1.

::: corollary cor:gfit-socle (Các nhóm có nhóm con Fitting tầm thường) {lean="none: Mathlib không có nhóm con Fitting"}
Cho $G$ là một nhóm hữu hạn với $F(G) = 1$. Khi đó $F^*(G) = E(G) = \operatorname{Soc}(G)$, và nhóm này là một tích trực tiếp của các nhóm đơn không abel. Các nhóm đơn này là các thành phần của $G$.
:::

::: proof
Ta có $F^*(G) = E(G)$, và $Z(E(G)) \le F(G) = 1$. Theo phần 3 của @thm:gfit-layer, nhóm $E(G)$ là tích trực tiếp của các thành phần của nó, và chúng là các nhóm đơn.

Cho $N$ là một nhóm con chuẩn tắc tối tiểu của $G$. Nó không abel vì $F(G) = 1$. Vậy nó là một tích của các thành phần đơn, và $N \le E(G)$. Do đó $\operatorname{Soc}(G) \le E(G)$. Theo chiều ngược lại, cho $K$ là một thành phần và $N$ là tích của mọi liên hợp của nó. Khi đó $N$ chuẩn tắc trong $G$ và khác $1$, nên nó chứa một nhóm con chuẩn tắc tối tiểu $N_0$ của $G$. Như ta đã thấy ở trên, $N_0$ là một tích của các thành phần của $G$. Một thành phần $L \le N$ như thế không abel, nên có ít nhất một liên hợp của $K$ không giao hoán với nó. Theo @thm:gfit-layer, nó là một trong các liên hợp ấy. Vậy $N_0$ chứa một liên hợp của $K$, và khi đó nó chứa mọi liên hợp của $K$. Do đó $K \le N = N_0 \le \operatorname{Soc}(G)$.
:::

## Các tự đẳng cấu trong trên các nhân tử chính

@thm:gfit-chief mô tả $F(G)$ qua tác động lên các nhân tử chính: các phần tử của nó tác động như phép đồng nhất lên mọi nhân tử chính. Với $F^*(G)$, ta cho phép nhiều hơn một chút. Cho $H/K$ là một nhân tử chính của $G$. Một phần tử $g \in G$ tác động lên $H/K$ như một [[inner-automorphism|tự đẳng cấu trong]] nếu có một $h \in H$ sao cho $gxg^{-1}K = hxh^{-1}K$ với mọi $x \in H$. Điều này có nghĩa là $h^{-1}g$ tác động như phép đồng nhất lên $H/K$. Nếu $C_G(H/K)$ là nhóm các phần tử tác động như phép đồng nhất lên $H/K$, thì điều kiện là
$$
g \in H \cdot C_G(H/K) .
$$ {#eq:gfit-inner}
Với một nhân tử abel, các tự đẳng cấu trong đều tầm thường, và điều kiện là $g \in C_G(H/K)$.

Lấy $G = S_5$ với dãy chính $1 < A_5 < S_5$. Một hoán vị lẻ không tác động lên $A_5$ như phép liên hợp bởi một phần tử của $A_5$. Các hoán vị chẵn thì có. Vậy điều kiện đối với mọi nhân tử cho ta $A_5 = F^*(S_5)$.

::: theorem thm:gfit-inner (Tác động lên mọi nhân tử chính) {lean="none: Mathlib không có các nhân tử chính"}
Cho $G$ là một nhóm hữu hạn. Khi đó $F^*(G)$ là tập các phần tử của $G$ tác động lên mỗi nhân tử chính của $G$ như một tự đẳng cấu trong.
:::

Trong nửa sau của chứng minh, ta viết một phần tử như thế thành tích của một phần tử của $E(G)$ và một phần tử $c$ giao hoán với $E(G)$. Sau đó ta chứng minh rằng tất cả các phần tử $c$ này tạo thành một nhóm lũy linh.

::: proof
Cho $I$ là giao của các nhóm $H \cdot C_G(H/K)$ trong @eq:gfit-inner, lấy theo mọi nhân tử chính $H/K$ của $G$. Cả $H$ và $C_G(H/K)$ chuẩn tắc trong $G$, nên $I$ là một nhóm con chuẩn tắc của $G$. Ta phải chứng minh $I = F^*(G)$. Cho $E = E(G)$ và $F = F(G)$.

*Bước 1: $F^*(G) \le I$.* Theo @thm:gfit-chief, nhóm $F$ nằm trong mọi $C_G(H/K)$. Cho $L$ là một thành phần của $G$ và $H/K$ là một nhân tử chính. Ảnh $LK/K$ á chuẩn tắc trong $G/K$. Theo @lem:gfit-quasisimple, nó là $1$ hoặc là tựa đơn, nên nó là $1$ hoặc là một thành phần của $G/K$. Ta áp dụng phần 1 của @thm:gfit-layer trong $G/K$ cho thành phần này và cho nhóm con chuẩn tắc $H/K$. Hoặc $LK/K \le H/K$, và khi đó $L \le H$. Hoặc $LK/K$ giao hoán với $H/K$, và khi đó $L \le C_G(H/K)$. Trong cả hai trường hợp, $L \le H \cdot C_G(H/K)$.

*Bước 2: $I = E \cdot C_I(E)$.* Cho $g \in I$. Nhóm $E/Z(E)$ là một tích trực tiếp của các nhóm đơn không abel $T_1, \dots, T_n$, và $G$ hoán vị chúng. Với mỗi quỹ đạo của $G$ trên tập này, cho $H_j/Z(E)$ là tích của các $T_i$ trong quỹ đạo đó. Một nhóm con chuẩn tắc của $H_j/Z(E)$ là tích của một số nhóm $T_i$, theo lập luận sau. Nếu nó chứa một phần tử $m$ có tọa độ $m_i \ne 1$ trong $T_i$, thì nó chứa $[m, t] = [m_i, t]$ với mọi $t \in T_i$. Một số hoán tử này khác $1$, vì $Z(T_i) = 1$. Vậy giao của nó với nhóm đơn $T_i$ khác $1$, và nó chứa $T_i$. Nếu nhóm con này cũng chuẩn tắc trong $G/Z(E)$, thì nó chứa cả quỹ đạo. Vậy $H_j/Z(E)$ là một nhân tử chính của $G$.

Theo giả thiết, $g$ tác động lên $H_j/Z(E)$ giống như một phần tử $h_j \in H_j$ nào đó. Cho $e$ là tích của các $h_j$ lấy theo mọi quỹ đạo. Vì $H_i/Z(E)$ và $H_j/Z(E)$ giao hoán với nhau khi $i \ne j$, phần tử $e \in E$ tác động lên cả $E/Z(E)$ giống như $g$. Vậy $c = e^{-1}g$ tác động như phép đồng nhất lên $E/Z(E)$. Khi đó $x \mapsto cxc^{-1}x^{-1}$ biến $E$ vào $Z(E)$. Ánh xạ này là một đồng cấu, vì các giá trị của nó nằm trong tâm:
$$
cxyc^{-1}(xy)^{-1} = cxc^{-1} \cdot (cyc^{-1}y^{-1}) \cdot x^{-1} = cxc^{-1}x^{-1} \cdot cyc^{-1}y^{-1} .
$$ {#eq:gfit-central-map}
Một đồng cấu từ nhóm hoàn hảo $E$ đến một nhóm abel là tầm thường. Vậy $c$ giao hoán với mọi phần tử của $E$. Theo Bước 1, ta có $e \in I$, nên $c \in C_I(E)$.

*Bước 3: $C = C_I(E)$ lũy linh.* Nhóm $C$ chuẩn tắc trong $G$. Lấy một chuỗi $1 = C_0 < C_1 < \dots < C_r = C$ các nhóm con chuẩn tắc của $G$ mà trong đó mỗi $C_i/C_{i-1}$ là một nhân tử chính. Nếu mọi nhân tử này đều abel, thì các phần tử của $C \le I$ tác động như phép đồng nhất lên chúng. Vậy chuỗi này là một dãy tâm của $C$, và $C$ lũy linh.

Giả sử có một nhân tử không abel, và cho $H/A = C_i/C_{i-1}$ là nhân tử thấp nhất như thế. Khi đó $A$ giải được, và $H \le I$ tác động như phép đồng nhất lên các nhân tử nằm dưới $A$. Cho $D$ là số hạng cuối cùng của dãy dẫn xuất của $H$, nên $D = [D, D]$. Thương $H/A$ là một tích của các nhóm đơn không abel và là hoàn hảo. Vậy mỗi số hạng của dãy dẫn xuất của $H$ có ảnh là cả $H/A$, và $H = DA$.

Ta khẳng định rằng $D$ giao hoán với $A$. Ta chứng minh $[D, C_j] = 1$ với $j = 0, 1, \dots, i - 1$ bằng quy nạp. Với $j = 0$, điều này hiển nhiên. Cho nó đúng với $j - 1$, và cho $x \in C_j$. Với $d, d' \in D$, các phần tử $[d, x]$ và $[d', x]$ nằm trong $C_{j-1}$, nên chúng giao hoán với $D$. Vậy
$$
[dd', x] = d\,[d', x]\,d^{-1} \cdot [d, x] = [d', x]\,[d, x] .
$$ {#eq:gfit-anti}
Do đó $d \mapsto [d, x]^{-1}$ là một đồng cấu từ $D$ đến nhóm giải được $C_{j-1}$. Ảnh của nó hoàn hảo và giải được, nên ảnh là $1$. Điều này chứng minh $[D, C_j] = 1$.

Bây giờ $D \cap A$ nằm trong tâm của $D$, và $D/(D \cap A) \cong H/A$ là một tích của các nhóm đơn không abel. Nhóm $D$ đặc trưng trong $H$, nên nó chuẩn tắc trong $G$. Theo @lem:gfit-lift, có một thành phần $L$ của $G$ với $L \le D \le C$. Nhưng $L \le E$, và $C$ giao hoán với $E$. Vậy $L$ là abel, mâu thuẫn.

*Kết luận.* Nhóm con chuẩn tắc lũy linh $C$ nằm trong $F$. Theo Bước 2, ta được $I = EC \le EF = F^*(G)$.
:::

Với một nhóm giải được, mọi nhân tử chính đều abel, và định lý nói cùng một điều với @thm:gfit-chief. Ảnh của $F^*(G)$ trong $G/N$ luôn nằm trong $F^*(G/N)$, vì mỗi nhân tử chính của $G/N$ là một nhân tử chính của $G$.

::: check chk:gfit-generalized
1. Tìm $F^*(S_5 \times S_3)$ và cấp của nó.
2. Cho $G$ là một nhóm hữu hạn và $F^*(G) = \mathbb{Z}/3$. $G$ có thể là hai nhóm nào?
3. Một chuyển vị của $S_6$ có tác động lên nhân tử chính $A_6$ như một tự đẳng cấu trong không?
:::
