---
title: "Lời giải"
source: content/A10-homological-algebra/13-total-derived-functors/solutions.md
source_hash: "44256752"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tdrf-opening
1. Một ánh xạ đi ra từ $[1, 2] = P_2$ là một phần tử của không gian tại đỉnh $2$. Vậy số chiều là $1$ với $[1, 2]$, $[1, 3]$, $[2, 2]$ và $[2, 3]$, và là $0$ với $[1, 1]$ và $[3, 3]$.
2. Có, vì $P_j$ là xạ ảnh. Một đồng cấu $f$ được xác định bởi $f(e_{jj})$, nên $\operatorname{Hom}_R(P_j, M) = M_j$.
3. Mỗi $P_i$ có một không gian có số chiều $1$ tại đỉnh $1$. Vậy ở đó số hạng thứ nhất có số chiều $\dim M_2 + \dim M_3$, và số hạng thứ hai có số chiều $\dim M_1 + \dim M_2 + \dim M_3$. Hiệu là $\dim M_1$.
:::

::: answer chk:tdrf-universal
1. Theo tính chất của thương, $F = \bar{F}Q$. Khi đó $\mathbf{R}F = \bar{F}$ và $\eta = 1$, vì các phép biến đổi tự nhiên $F \to GQ$ và $\bar{F} \to G$ là như nhau.
2. Giải thức là $\mathbb{Q}/\mathbb{Z} \xrightarrow{4} \mathbb{Q}/\mathbb{Z}$, trong đó $\mathbb{Z}/4$ là hạt nhân. Vậy $\mathbf{R}F(\mathbb{Z}/4)$ là $\mathbb{Z}/2 \xrightarrow{0} \mathbb{Z}/2$ ở các bậc $0$ và $1$.
3. Phức $\mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2$ là acyclic. $F$ biến nó thành $0 \to 0 \to \mathbb{Z}/2$, và phức này khác $0$ trong $\mathsf{D}(\mathbb{Z})$.
:::

::: answer chk:tdrf-composites
1. Mọi phức lập thành một lớp tương thích với $G$, nên giả thiết đúng với mọi lớp tương thích với $F$. Ngoài ra $\mathbf{R}G = G$, nên $\mathbf{R}(GF) \cong G \circ \mathbf{R}F$.
2. Chỉ có các hàng $0$ và $1$, nên chỉ $d_2\colon E_2^{a,1} \to E_2^{a+2,0}$ có thể khác $0$. Dãy là
$$ \dots \to R^nG(H^0(B)) \to H^n(\mathbf{R}G(B)) \to R^{n-1}G(H^1(B)) \xrightarrow{d_2} R^{n+1}G(H^0(B)) \to \dots $$
3. $B$ là $\mathbb{Z}/2$ ở bậc $0$. Vậy $E_2^{a,0} = \operatorname{Ext}^a(\mathbb{Z}/2, \mathbb{Z}/2)$, nhóm này là $\mathbb{Z}/2$ với $a = 0$ và $a = 1$, và mọi số hạng khác là $0$. Đây cũng là các nhóm $H^a(\mathbf{R}G(\mathbb{Z}/2))$.
:::

::: answer chk:tdrf-hom-tensor
1. Nó là phức $\mathbb{Z}/6 \xrightarrow{-4} \mathbb{Z}/6$ ở các bậc $0$ và $1$. Hạt nhân và đối hạt nhân có cấp $2$, nên nó là $\mathbb{Z}/2 \oplus \mathbb{Z}/2[-1]$.
2. Với $P = (\mathbb{Z} \xrightarrow{n} \mathbb{Z})$ ở các bậc $-1$ và $0$, phức $P \otimes C$ là $C[1] \oplus C$ với $d(a, b) = (-da, na + db)$. Đây là nón của $n\colon C \to C$.
3. Khi đó $|m| = 0$, và không có dấu nào.
:::

::: answer chk:tdrf-duality
1. $(P[1])^\vee \cong P^\vee[-1]$.
2. Dùng @eq:tdrf-evaluation. Hàm tử $P^\vee \otimes_R -$ giữ các tổng trực tiếp.
3. $R$ là một $R$-môđun nội xạ (@thm:injf-baer), nên đối ngẫu là $\operatorname{Hom}_R(\mathbb{Z}/2, R) \cong \mathbb{Z}/2$ ở bậc $0$. Ánh xạ $\operatorname{ev}$ là một đẳng cấu môđun. Phức này không hoàn hảo. Giải thức tự do với mọi ánh xạ là $2$ cho $\operatorname{Tor}_n^R(\mathbb{Z}/2, \mathbb{Z}/2) = \mathbb{Z}/2$ với mọi $n \geq 0$, và với một phức hoàn hảo các nhóm này là $0$ khi $n$ lớn.
:::

::: answer chk:tdrf-sheaves
1. Hàm tử $i_\ast$ là khớp, nên $\mathbf{R}i_\ast = i_\ast$. Khi đó @eq:tdrf-leray nói rằng $H^n(X, i_\ast\mathcal{F}) \cong H^n(Z, \mathcal{F})$.
2. Không. Nếu nó chẻ ra, thì $H^1(S^1, p_\ast\mathbb{Z}) = \mathbb{Z}$ sẽ là $\mathbb{Z} \oplus \mathbb{Z}/2$.
3. Vế trái là $\operatorname{Hom}(\mathbb{Z}[-n], \mathcal{F}) = H^n(X, \mathcal{F})$, vì $f^{-1}\mathbb{Z} = \mathbb{Z}$. Vế phải là $H^n(Y, \mathbf{R}f_\ast\mathcal{F})$. Đây là đẳng cấu @eq:tdrf-leray.
:::

::: answer chk:tdrf-tilting
1. Có, với giải thức $R$ và dãy $0 \to R \to R \to 0$. Một tự đồng cấu là $x \mapsto xs$, nên $S = R$.
2. Dãy $0 \to P_1 \to P_2 \to [2, 2] \to 0$ không chẻ ra. Vậy $\operatorname{Ext}^1_R([2, 2], [1, 1]) \neq 0$, và điều kiện 2 không đúng.
3. Nó là môđun có các số chiều $(1, 1, 0)$. Vì $P_3$ là một hạng tử của $T$, $\Phi(P_3)$ là một hạng tử của $\Phi(T) = S$, nên nó là xạ ảnh.
:::

::: answer chk:tdrf-beyond
1. Cho $\varepsilon'$ là hợp thành $\mathbb{Z} \oplus \mathbb{Z}[1] \to \mathbb{Z} \xrightarrow{\varepsilon} \mathbb{Z}[1] \to \mathbb{Z} \oplus \mathbb{Z}[1]$. Lấy $1$ và $1 + \varepsilon'$.
2. Các cấu xạ $f$ bậc $0$ với $d(f) = 0$. Hai cấu xạ như vậy cho cùng một cấu xạ khi hiệu của chúng là $d(s)$.
3. $\mathbb{Z}[1]$ không là một bó. Các cấu xạ $\mathbb{Z} \to \mathbb{Z}[1]$ là các lớp trong $H^1$, và các lớp như vậy là $0$ trên các tập nhỏ.
:::

## Lời giải

::: solution exr:tdrf-integers
Phức $\mathbb{Z}$ ở bậc $0$ là bị chặn và tự do, nên nó là K-xạ ảnh. Theo @prop:tdrf-rhom ta có thể tính với $\operatorname{Hom}^\bullet(\mathbb{Z}, C)$. Ánh xạ $f \mapsto f(1)$ đồng nhất số hạng ở bậc $n$ của nó với $C^n$. Vi phân của nó là $f \mapsto d_C f$, vì vi phân của $\mathbb{Z}$ là $0$. Vậy phức này là $C$.
:::

::: solution exr:tdrf-coprime
Với giải thức $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ của $\mathbb{Z}/2$, hai phức là $\mathbb{Z}/3 \to \mathbb{Z}/3$ với các ánh xạ $2$ và $-2$. Các ánh xạ này là đẳng cấu, nên cả hai phức là acyclic.
:::

::: solution exr:tdrf-exact
Điều kiện 1 đúng với $L = A$. Hàm tử $F$ là khớp, nên $H^n(F(L)) = F(H^n(L))$, và $F(L)$ là acyclic với mỗi $L$ acyclic. Đây là điều kiện 2. Theo @thm:tdrf-existence với $s = 1$, ta có $\mathbf{R}F(A) = F(A)$, tức là $F$ ở từng bậc, và $\eta = 1$.
:::

::: solution exr:tdrf-dual-free
$R$ là K-xạ ảnh, nên đối ngẫu là $\operatorname{Hom}_R(R^n, R)$ ở bậc $0$. Một đồng cấu $\xi$ được xác định bởi các giá trị $\xi(e_1), \dots, \xi(e_n)$, và $r$ nhân chúng ở bên phải. Vậy đối ngẫu là môđun phải $R^n$. Với $Re$, ánh xạ $\xi \mapsto \xi(e)$ là một đẳng cấu đến môđun phải $eR$, vì $\xi(e) = \xi(ee) = e\xi(e)$, và mỗi phần tử $y$ của $eR$ cho $\xi(x) = xy$.
:::

::: solution exr:tdrf-rational
$\mathbb{Q}$ là phẳng, nên $\mathbb{Q} \otimes -$ là khớp, và theo @exr:tdrf-exact hàm tử dẫn xuất của nó là $\mathbb{Q} \otimes C$. Theo @eq:tdrf-balance đây là $\mathbb{Q} \otimes^{\mathbf{L}} C$. Đối đồng điều của giá trị của một hàm tử khớp là $\mathbb{Q} \otimes H^i(C)$. Ánh xạ là một đẳng cấu trong $\mathsf{D}(\mathbb{Z})$ đúng khi mọi ánh xạ $H^i(C) \to \mathbb{Q} \otimes H^i(C)$ là song ánh. Điều này nói rằng mọi nhóm $H^i(C)$ là không gian vectơ trên $\mathbb{Q}$.
:::

::: solution exr:tdrf-profinite
Dùng giải thức nội xạ $\mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$ của $\mathbb{Z}$. Ta có $\operatorname{Hom}(\mathbb{Q}/\mathbb{Z}, \mathbb{Q}) = 0$, vì mọi phần tử của $\mathbb{Q}/\mathbb{Z}$ có cấp hữu hạn. Vậy phức là $\operatorname{Hom}(\mathbb{Q}/\mathbb{Z}, \mathbb{Q}/\mathbb{Z})$ ở bậc $1$. $\mathbb{Q}/\mathbb{Z}$ là hợp của các nhóm con $C_n$ gồm các phần tử $x$ với $nx = 0$, và $C_n$ là cyclic cấp $n$. Một tự đồng cấu ánh xạ mỗi $C_n$ vào chính nó, và ở đó nó là phép nhân với một $a_n \in \mathbb{Z}/n$ nào đó. Điều kiện đối với $C_m \subset C_n$ với $m \mid n$ là $a_n$ đi đến $a_m$. Vậy các tự đồng cấu là giới hạn $\widehat{\mathbb{Z}}$.
:::

::: solution exr:tdrf-adjoint-check
Với giải thức $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ ta có $\mathbf{L}F(\mathbb{Z}/2) = \mathbb{Z}/2 \oplus \mathbb{Z}/2[1]$ và $\mathbf{R}G(\mathbb{Z}/2) = \mathbb{Z}/2 \oplus \mathbb{Z}/2[-1]$. Viết $E^n = \operatorname{Hom}_{\mathsf{D}(\mathbb{Z})}(\mathbb{Z}/2, \mathbb{Z}/2[n])$. Nó là $\mathbb{Z}/2$ với $n = 0$ và $n = 1$, và là $0$ nếu không. Với $B = \mathbb{Z}/2$, vế trái là $E^0 \oplus E^{-1} = \mathbb{Z}/2$, và vế phải cũng là $E^0 \oplus E^{-1}$. Với $B = \mathbb{Z}/2[1]$, cả hai vế là $E^1 \oplus E^0$, có cấp $4$.
:::

::: solution exr:tdrf-base-change
*Phần 1.* Trong @thm:tdrf-adjunction, cho $M$ là $S$ như một $(S, R)$-song môđun. Vì $S$ là tự do trên chính nó, $\mathbf{R}\operatorname{Hom}_S(S, P) = \operatorname{Hom}^\bullet_S(S, P)$ là $P$ như một phức $R$-môđun. Với một môđun xạ ảnh hữu hạn sinh $P^i$, $S$-môđun $S \otimes_R P^i$ là hữu hạn sinh và xạ ảnh. Vậy các phức hoàn hảo đi đến các phức hoàn hảo.

*Phần 2.* Cho $Q \to A$ là một tựa đẳng cấu với $Q$ là K-xạ ảnh trên $R$. Với một phức $S$-môđun acyclic $X$, $\operatorname{Hom}^\bullet_S(S \otimes_R Q, X) = \operatorname{Hom}^\bullet_R(Q, X)$ là acyclic. Vậy $S \otimes_R Q$ là K-xạ ảnh trên $S$. Vậy vế trái là $M \otimes_S (S \otimes_R Q) = M \otimes_R Q$, và đây là vế phải.

*Phần 3.* Cho $E \to N$ là một tựa đẳng cấu với $E$ là K-xạ ảnh trên $S$, và $Q \to E$ là một tựa đẳng cấu với $Q$ là K-xạ ảnh trên $R$. Vế phải là $S' \otimes_S E = R' \otimes_R E$, và vế trái là $R' \otimes_R Q$. Vậy có một ánh xạ $R'$-tuyến tính $R' \otimes_R Q \to R' \otimes_R E$, và ta chỉ ra rằng nó là một tựa đẳng cấu. Cho $L \to R'$ là một giải thức tự do của $R$-môđun $R'$. Trong hình vuông
$$ \begin{array}{ccc} L \otimes_R Q & \to & L \otimes_R E \\ \downarrow & & \downarrow \\ R' \otimes_R Q & \to & R' \otimes_R E \end{array} $$
ánh xạ trên và ánh xạ trái là các tựa đẳng cấu, vì $L$ và $Q$ là K-xạ ảnh (@lem:tdrf-flat). Ánh xạ phải là $(L \otimes_R S) \otimes_S E \to S' \otimes_S E$. Phức $L \otimes_R S$ có đối đồng điều $\operatorname{Tor}^R_i(R', S)$, nên theo giả thiết $L \otimes_R S \to S'$ là một tựa đẳng cấu. $E$ là K-xạ ảnh trên $S$, nên ánh xạ phải cũng là một tựa đẳng cấu. Vậy ánh xạ dưới là một tựa đẳng cấu.
:::

::: solution exr:tdrf-progenerator
$R^n$ là tự do có hạng hữu hạn, nên các điều kiện 1 và 2 đúng. Phép nhúng thứ nhất cho một dãy khớp $0 \to R \to R^n \to R^{n-1} \to 0$, và $R^{n-1}$ là một hạng tử trực tiếp của $R^n$. Đây là điều kiện 3. Viết các phần tử của $R^n$ thành các hàng. Các tự đồng cấu là các ánh xạ $x \mapsto xs$ với các ma trận $s$ cỡ $n \times n$, và $S = \operatorname{End}(R^n)^{\mathrm{op}}$ là vành ma trận $\mathrm{M}_n(R)$. Vì $R^n$ là xạ ảnh, $\Phi(X) = \operatorname{Hom}^\bullet_R(R^n, X) = X^n$, gồm các cột có phần tử trong $X$. Đây là tương đương Morita, áp dụng ở từng bậc.
:::

::: solution exr:tdrf-k0
Một tương đương giữ các tổng trực tiếp, nên nó gửi các vật compact đến các vật compact. Theo @thm:dcat-perfect, đây là các phức hoàn hảo. Vậy nó hạn chế thành một tương đương của các phạm trù tam giác gồm các phức hoàn hảo, và các phạm trù này có các nhóm $K_0$ đẳng cấu với nhau.

Cho $R$ là một đại số hữu hạn chiều có $n$ môđun đơn. Nó có $n$ môđun xạ ảnh không phân tích được $P_1, \dots, P_n$, và mỗi môđun xạ ảnh hữu hạn sinh là một tổng của chúng với các bội duy nhất. Với một phức bị chặn $X$ gồm các môđun như vậy, cho $\chi(X) \in \mathbb{Z}^n$ là tổng đan dấu của các bội của các số hạng $X^i$. Một phức co rút được là một tổng của các phức $P \xrightarrow{1} P$, nên $\chi$ là $0$ trên nó. Nếu $f\colon X \to Y$ là một tương đương đồng luân, thì nón của nó co rút được, nên $\chi(X) = \chi(Y)$. Tương tự, $\chi$ là cộng tính trên tam giác của một nón. Vậy $\chi$ là một đồng cấu từ $K_0$ đến $\mathbb{Z}^n$, và nó gửi $[P_i]$ đến vectơ cơ sở thứ $i$. Các lớp $[P_i]$ sinh ra $K_0$, vì một phức bị chặn được tạo từ các số hạng của nó bằng các nón. Vậy $\chi$ là một đẳng cấu.
:::

::: solution exr:tdrf-center
Cho $E = \operatorname{End}_R(T)$, nên một $E$-môđun trái là một $S$-môđun phải. Với $T'$ trong $\operatorname{add} T$, $E$-môđun $\operatorname{Hom}_R(T', T)$ là hữu hạn sinh và xạ ảnh, vì điều này đúng với $T' = T$. Ánh xạ tự nhiên
$$ T' \to \operatorname{Hom}_E(\operatorname{Hom}_R(T', T), T), \qquad x \mapsto (f \mapsto f(x)) $$
là một đẳng cấu với $T' = T$, nên nó là một đẳng cấu với mọi $T'$ trong $\operatorname{add} T$.

Mọi môđun trong dãy của điều kiện 3 và mọi hạt nhân $Z$ của nó có $\operatorname{Ext}^i_R(Z, T) = 0$ với $i > 0$. Điều này suy ra từ phải sang trái. Vậy $\operatorname{Hom}_R(-, T)$ giữ cho dãy là khớp. Đặc biệt $\operatorname{Hom}_R(T^1, T) \to \operatorname{Hom}_R(T^0, T) \to T \to 0$ là khớp, trong đó $T = \operatorname{Hom}_R(R, T)$. Bây giờ áp dụng $\operatorname{Hom}_E(-, T)$. Điều này cho dãy khớp $0 \to \operatorname{Hom}_E(T, T) \to T^0 \to T^1$. Hạt nhân của $T^0 \to T^1$ là $R$. Vậy mỗi tự đồng cấu $E$-tuyến tính của $T$ là $x \mapsto rx$ với đúng một $r \in R$.

Các tự đồng cấu của $T$ tuyến tính trên $R$ và trên $S$ lập thành một vành $C$. Chúng là các ánh xạ $x \mapsto rx$ giao hoán với $R$, nên $C$ là tâm của $R$. Chúng cũng là các phần tử của $E$ giao hoán với $E$, nên $C$ là tâm của $E$, và đó là tâm của $S$.
:::

::: solution exr:tdrf-five
Dãy $0 \to P_{i-1} \to P_j \to [i, j] \to 0$ cho $\operatorname{Ext}^1_R([i, j], X) = \operatorname{coker}(X_j \to X_{i-1})$. Với $X = [i', j']$ nó khác $0$ đúng khi $i' \leq i - 1 \leq j'$ và $X_j = 0$. Điều kiện thứ hai nói rằng $j' < j$, vì $i' \leq j$ đúng.

Vậy $\operatorname{Ext}^1_R(M, N) \neq 0$ chỉ với các cặp $(M, N)$ sau:

- $M = [2, 2]$ và $N = [1, 1]$;
- $M = [2, 3]$ và $N = [1, 1]$ hoặc $[1, 2]$;
- $M = [3, 3]$ và $N = [1, 2]$ hoặc $[2, 2]$.

Môđun $[1, 3]$ không ở trong cặp nào. Với năm môđun còn lại, năm trong mười cặp còn lại, và chúng tạo thành một ngũ giác: $[1, 1]$, $[1, 2]$, $[2, 2]$, $[2, 3]$, $[3, 3]$ rồi trở về $[1, 1]$. Vậy một tổng của các môđun khác nhau thỏa điều kiện 2 có nhiều nhất ba hạng tử. Theo @exr:tdrf-k0, một môđun nghiêng cần ba, vì $S$ có số môđun đơn bằng số hạng tử khác nhau của $T$. Vậy $T$ là $[1, 3]$ cùng với hai đỉnh kề nhau của ngũ giác. Cả năm tổng đều thỏa điều kiện 3, theo các dãy sau cho các hạng tử của $R$ còn thiếu trong $T$. Các số chiều của $\operatorname{Hom}_R([i, j], [i', j'])$ là $1$ với $i \leq i' \leq j \leq j'$ và là $0$ nếu không.

| Hai đỉnh kề | Các dãy | $\operatorname{End}_R(T)$ |
|---|---|---|
| $[1,1]$, $[1,2]$ | không có | số chiều $6$, một hàng có hợp thành khác không |
| $[1,2]$, $[2,2]$ | $[1,1] \to [1,2] \to [2,2]$ | số chiều $5$, hai mũi tên đi ra từ $[1,2]$ |
| $[2,2]$, $[2,3]$ | $[1,1] \to [1,3] \to [2,3]$ và $[1,2] \to [1,3] \oplus [2,2] \to [2,3]$ | số chiều $5$, hai mũi tên đi vào $[2,3]$ |
| $[2,3]$, $[3,3]$ | $[1,1] \to [1,3] \to [2,3]$ và $[1,2] \to [1,3] \to [3,3]$ | số chiều $6$, một hàng có hợp thành khác không |
| $[3,3]$, $[1,1]$ | $[1,2] \to [1,3] \to [3,3]$ | số chiều $5$, một hàng có hợp thành $0$ |

Dòng cuối là môđun của @ex:tdrf-tilting.
:::

::: solution exr:tdrf-duality-groups
Một nhóm hữu hạn sinh có một giải thức gồm hai nhóm tự do hạng hữu hạn, nên nó là một phức hoàn hảo. Theo @thm:dcat-hereditary, $C$ là tổng trực tiếp của các phức $H^i(C)[-i]$. Chỉ hữu hạn phức trong số đó khác $0$, nên $C$ là hoàn hảo, và $C \cong C^{\vee\vee}$ theo @thm:tdrf-perfect-dual.

Đối ngẫu của $H[-i]$ là $\mathbf{R}\operatorname{Hom}(H, \mathbb{Z})[i]$. Nó có đối đồng điều $\operatorname{Hom}(H, \mathbb{Z})$ ở bậc $-i$ và $\operatorname{Ext}^1(H, \mathbb{Z})$ ở bậc $1 - i$. Vậy bậc $n$ nhận nhóm thứ nhất từ $i = -n$ và nhóm thứ hai từ $i = 1 - n$.
:::

::: solution exr:tdrf-global-dimension
Cho $\mathcal{F}(R)$ là lớp các vật $X$ trong gợi ý. Với $P = R$, điều kiện nói rằng đối đồng điều của $X$ có tổng số chiều hữu hạn. Nếu điều này đúng, thì điều kiện đúng với mọi $P$ hoàn hảo, vì $P$ được tạo từ $R$ bằng hữu hạn phép dịch chuyển, nón và hạng tử trực tiếp. Một tương đương dẫn xuất giữ các phức hoàn hảo (@thm:dcat-perfect), nên nó gửi $\mathcal{F}(R)$ đến $\mathcal{F}(S)$.

Ta khẳng định rằng $\operatorname{gl.dim} R$ hữu hạn đúng khi với mọi $X$ và $Y$ trong $\mathcal{F}(R)$, không gian $\operatorname{Hom}_{\mathsf{D}(R)}(X, Y[n])$ là $0$ với mọi $n$ đủ lớn. Điều kiện thứ hai không thay đổi dưới tương đương, nên khẳng định cho kết quả.

Nếu $\operatorname{gl.dim} R = d$ là hữu hạn, cho $X$ và $Y$ nằm trong $\mathcal{F}(R)$. Nhờ các phép cắt cụt, chúng được tạo bằng hữu hạn nón từ các môđun đã dịch chuyển. Với các môđun, $\operatorname{Hom}(M, N[n]) = \operatorname{Ext}^n_R(M, N) = 0$ với $n > d$. Vậy điều kiện đúng. Ngược lại, cho $X = Y$ là tổng trực tiếp của các môđun đơn. Khi đó $\operatorname{Ext}^n_R(X, X) = 0$ với $n > d$, với một $d$ nào đó. Mỗi môđun hữu hạn chiều $N$ có một bộ lọc hữu hạn với các tầng đơn. Vậy $\operatorname{Ext}^{d+1}_R(M, N) = 0$ với mọi $M$ và $N$ hữu hạn chiều. Cho $P_\bullet \to M$ là một giải thức gồm các môđun xạ ảnh hữu hạn sinh, và cho $0 \to N \to P_d \to K \to 0$ là phần của nó ở bậc $d$, trong đó $K$ là ảnh trong $P_{d-1}$ (trong $M$ nếu $d = 0$). Khi đó $\operatorname{Ext}^1_R(K, N) \cong \operatorname{Ext}^{d+1}_R(M, N) = 0$. Vậy dãy chẻ ra, $K$ là xạ ảnh, và $\operatorname{pd} M \leq d$. Theo @thm:exto-cyclic-test, chiều toàn cục không quá $d$.
:::

::: solution exr:tdrf-broue
Cho $k$ là một trường đóng đại số có đặc số $2$. Số môđun đơn của một đại số nhóm trên $k$ là số lớp liên hợp của các phần tử có cấp lẻ.

Nhóm $A_4$ có nhóm con chuẩn tắc $V$ cấp $4$. Một $2$-nhóm con chuẩn tắc tác động như $1$ trên mỗi môđun đơn ở đặc số $2$. Vậy các môđun đơn là các môđun đơn của $A_4/V$, nhóm cyclic cấp $3$. Có ba môđun, đều có số chiều $1$. Tâm hóa tử của $V$ trong $A_4$ là $V$. Một đại số nhóm ở đặc số $2$ chỉ có một khối khi một $2$-nhóm con chuẩn tắc chứa tâm hóa tử của nó.

Nhóm $A_5$ có bốn lớp phần tử có cấp lẻ: phần tử đơn vị, các phần tử cấp $3$, và hai lớp cấp $5$. Vậy có bốn môđun đơn. $A_5$ đẳng cấu với $\mathrm{SL}_2(\mathbb{F}_4)$, và chúng có các số chiều $1$, $2$, $2$ và $4$. Môđun có số chiều $4$ là xạ ảnh, vì $4$ là toàn bộ lũy thừa của $2$ trong cấp $60$ của nhóm. Vậy nó là một khối riêng. Các đặc trưng thường có bậc $3$ hạn chế thành $1 + 2$, nên hai môđun có số chiều $2$ nằm trong khối chính. Khối này có ba môđun đơn.

Cả hai khối có nhóm $K_0 = \mathbb{Z}^3$, đúng như @exr:tdrf-k0 đòi hỏi. Với $p = 2$ và nhóm này, giả thuyết là một định lý đã biết. Bài báo được trích dẫn có giả thuyết và thêm nhiều ví dụ.
:::

::: solution exr:tdrf-two-enhancements
Mọi phần tử thuần nhất của $F$ khác $0$ là $at^m$ với $a \in K^\times$, nên nó khả nghịch. Như trên một trường, một tập tối đại các phần tử thuần nhất không có quan hệ tuyến tính là một cơ sở. Vậy mỗi môđun phân bậc là tự do. Phép nhân với $t$ cho $F[n] \cong F$, nên $\mathcal{T}$ là phạm trù các $K$-không gian vectơ phân bậc theo $n$ bậc tuần hoàn, có hạng hữu hạn. Nó là phạm trù abel, và mọi dãy khớp ngắn chẻ ra.

Trong một cấu trúc tam giác, cho $f\colon X \to Y$. Viết $X = \ker f \oplus X'$ và $Y = f(X) \oplus Y'$. Tam giác của $f$ là tổng của các tam giác của $\ker f \to 0$, của đẳng cấu $X' \to f(X)$ và của $0 \to Y'$. Theo TR1 và TR2, ba tam giác này được xác định bởi phép dịch chuyển. Vậy lớp các tam giác phân biệt là như nhau trong mọi cấu trúc tam giác.

Trong cả hai nâng cấp, phức tự đồng cấu của $F$ là một đại số dg có đại số phân bậc $F$ làm đối đồng điều, vì $\operatorname{Hom}_{\mathcal{T}}(F, F[m])$ là $F$ ở bậc $m$. Sự khác nhau nằm ở các tích bậc cao mà một đại số dg để lại trên đối đồng điều của nó. Trong ví dụ của bài báo, một đại số không có tích nào như vậy, và đại số kia có một tích của $n + 2$ nhân tử mà không cách thay đổi các lựa chọn nào loại bỏ được. Để có điều này, $K$ phải lớn. Bài báo lấy trường $K = k(x_1, \dots, x_{n+1})$ các hàm hữu tỉ.
:::

::: solution exr:tdrf-dimensions
Chương trình nằm trong `examples/A10/tdrf`. Trên $R$, mọi nhóm $\operatorname{Ext}^i$ với $i \geq 2$ là $0$. Các số chiều của $\operatorname{Hom}$ và $\operatorname{Ext}^1$ là các số chiều của @exr:tdrf-five, nên có $15$ cặp với $\operatorname{Hom} \neq 0$ và $5$ cặp với $\operatorname{Ext}^1 \neq 0$. Với các hạng tử $[1, 1]$, $[1, 3]$, $[3, 3]$ của $T$, mọi nhóm $\operatorname{Ext}^1$ là $0$. Trên $R/ke_{13}$, chương trình còn tìm được $\operatorname{Ext}^2(S_3, S_1) = k$, và không có nhóm nào khác ở bậc $2$.
:::

::: solution exr:tdrf-lean
```lean
import Mathlib

open CategoryTheory

variable {C D H : Type*} [Category C] [Category D] [Category H]

theorem right_derived_unique {F : C ⥤ H} {L : C ⥤ D} (W : MorphismProperty C)
    [L.IsLocalization W] (RF RF' : D ⥤ H) (α : F ⟶ L ⋙ RF) (β : F ⟶ L ⋙ RF')
    [RF.IsRightDerivedFunctor α W] [RF'.IsRightDerivedFunctor β W] :
    Nonempty (RF ≅ RF') :=
  ⟨Functor.rightDerivedUnique RF RF' α β W⟩
```
Lớp này nói rằng $\alpha$ làm cho `RF` là mở rộng Kan trái của $F$ dọc theo hàm tử địa phương hóa `L`. Đẳng cấu là đẳng cấu mà tính chất phổ dụng cho.
:::
