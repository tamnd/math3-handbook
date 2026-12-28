---
title: "Chu trình"
source: content/G14-cohomology-of-schemes/12-chow-groups/02-chgr-cycles.md
source_hash: "93a57fe0"
translator: agent
reviewed_by: ""
---

## Các tổng của các đa tạp con

Cho $V$ là một đa tạp con của $X$ có số chiều $k$. Khi đó $k$ là bậc siêu việt của $K(V)$ trên $K$, và $\dim\mathcal{O}_{W,V} = \dim W - \dim V$ với mỗi đa tạp con $W \supseteq V$ (@prop:mph-dimension).

::: definition def:chgr-cycle (Chu trình) {lean="none: Mathlib có các chu trình dưới tên AlgebraicGeometry.AlgebraicCycle, nhưng không có phép phân bậc theo số chiều và không có chu trình của một bó"}
Một **chu trình đại số** có số chiều $k$ trên $X$, hay một *$k$-chu trình*, là một tổng hình thức hữu hạn $\sum_i n_i[V_i]$ với các số nguyên $n_i$ và các đa tạp con $V_i$ có số chiều $k$. Các $k$-chu trình tạo thành nhóm abel tự do $Z_k(X)$ trên các đa tạp con có số chiều $k$. Một chu trình là *hữu hiệu* nếu mọi $n_i \geq 0$.

Cho $\mathcal{F}$ là một bó mạch lạc trên $X$ với $\dim\operatorname{Supp}\mathcal{F} \leq k$. Ta đặt $[\mathcal{F}]_k = \sum_V \ell(\mathcal{F}_V)\,[V]$, trong đó $V$ chạy qua các đa tạp con có số chiều $k$, và $\ell(\mathcal{F}_V)$ là độ dài trên $\mathcal{O}_{X,V}$ của thớ của $\mathcal{F}$ tại điểm tổng quát của $V$. Cho $Z$ là một lược đồ con đóng của $X$ có mọi thành phần bất khả quy đều có số chiều $k$. **Chu trình cơ bản của lược đồ** $Z$ là $[Z] = [\mathcal{O}_Z]_k$. Với $Z = \emptyset$, nó là $0$.
:::

Tổng này hữu hạn. Nếu $\mathcal{F}_V \neq 0$ thì $V \subseteq \operatorname{Supp}\mathcal{F}$, và vì lý do số chiều, $V$ là một thành phần bất khả quy của giá. Vậy $\mathcal{F}_V$ là một môđun hữu hạn sinh có giá là điểm đóng, và độ dài của nó hữu hạn. Độ dài là cộng tính (@thm:flen-length-additive). Do đó $[\mathcal{F}]_k = [\mathcal{F}']_k + [\mathcal{F}'']_k$ với mỗi dãy khớp $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}'' \to 0$ các bó mạch lạc có giá với số chiều nhiều nhất là $k$.

::: example ex:chgr-cycles (Các đường thẳng có bội)
Trong $\mathbb{A}^2_K$, gọi $L_y$ là đường thẳng $y = 0$.

1. Lược đồ $y^2 = 0$ có một thành phần. Vành địa phương của nó tại đó là $K(x)[y]/(y^2)$, có độ dài $2$. Vậy chu trình của nó là $2[L_y]$.
2. Iđêan $(xy, y^2)$ xác định đường thẳng $L_y$ với một điểm nhúng tại gốc tọa độ. Tại điểm tổng quát của $L_y$, hàm $x$ là một phần tử khả nghịch, nên iđêan ở đó là $(y)$. Chu trình $[L_y]$ không thấy điểm nhúng.
:::

## Cấp của một hàm

Cho $V$ là một đa tạp con có đối chiều $1$ trong một đa tạp $W$. Vành địa phương $A = \mathcal{O}_{W,V}$ là một miền nguyên địa phương Noether có số chiều $1$, với trường các thương $K(W)$. Nếu $W$ chuẩn tắc thì $A$ là một vành định giá rời rạc. Nói chung, ta đếm bằng độ dài. Ta làm điều đó trong các không gian vectơ, vì phép đẩy tới cần như vậy.

Cho $A$ là một miền nguyên địa phương Noether có số chiều $1$, với trường các thương $L$ và trường thặng dư $\kappa$. Cho $E$ là một $L$-không gian vectơ có số chiều hữu hạn $n \geq 1$. Một *dàn* trong $E$ là một $A$-môđun con hữu hạn sinh của $E$ và sinh ra $E$ trên $L$.

::: lemma lem:chgr-lattice (Dàn và định thức) {lean="none: Mathlib có Ring.ord và Ring.ordFrac cho các phần tử, nhưng không có chỉ số của hai dàn trên một vành thuộc loại này"}

1. Cho $M$ và $N$ là các dàn trong $E$. Có một dàn $P \subseteq M \cap N$. Các độ dài của $M/P$ và $N/P$ hữu hạn, và số nguyên $d(M, N) = \ell(M/P) - \ell(N/P)$ không phụ thuộc vào $P$. Ta có $d(M, N) + d(N, Q) = d(M, Q)$ với một dàn thứ ba $Q$.
2. Với $\varphi \in \operatorname{GL}(E)$, số nguyên $\delta(\varphi) = d(M, \varphi M)$ không phụ thuộc vào $M$, và $\delta : \operatorname{GL}(E) \to \mathbb{Z}$ là một đồng cấu.
3. Có đúng một đồng cấu $\operatorname{ord}_A : L^\times \to \mathbb{Z}$ với $\operatorname{ord}_A(a) = \ell(A/aA)$ cho mọi $a \in A$ khác không. Ta có $\delta(\varphi) = \operatorname{ord}_A(\det\varphi)$.
4. Cho $B \supseteq A$ là một miền nguyên đồng thời là một $A$-môđun hữu hạn sinh, với trường các thương $L'$. Khi đó $L'/L$ là một mở rộng hữu hạn, và $B$ có hữu hạn iđêan tối đại $\mathfrak{m}$. Mỗi $B_{\mathfrak{m}}$ có số chiều $1$, và với $r \in L'^\times$
$$ \operatorname{ord}_A(N_{L'/L}(r)) = \sum_{\mathfrak{m}}\,[B/\mathfrak{m} : \kappa]\,\operatorname{ord}_{B_{\mathfrak{m}}}(r) . $$ {#eq:chgr-norm-order}
:::

::: proof

1. Cho $P \subseteq M$ là hai dàn. Mỗi phần tử sinh của $M$ là một tổ hợp của các phần tử của $P$ với hệ số trong $L$. Vậy $aM \subseteq P$ với một mẫu chung $a \neq 0$ trong $A$. Môđun $M/aM$ hữu hạn sinh trên $A/aA$. Vành này là Noether có số chiều $0$, nên nó là Artin, và $M/aM$ có độ dài hữu hạn. Do đó $\ell(M/P)$ hữu hạn. Với các dàn $M$ và $N$, ta cũng tìm được $a \neq 0$ với $aM \subseteq N$, và $P = aM$ nằm trong $M \cap N$. Nếu ta thay $P$ bằng một dàn nhỏ hơn $P'$ thì cả hai độ dài đều tăng thêm $\ell(P/P')$. Hai dàn trong $M \cap N$ cùng chứa một dàn chung, nên $d(M, N)$ không phụ thuộc vào $P$. Đối với khẳng định cuối cùng, hãy dùng một dàn $P$ trong $M \cap N \cap Q$.

2. Một song ánh tuyến tính giữ nguyên độ dài, nên $d(\varphi N, \varphi M) = d(N, M) = -d(M, N)$. Do đó $d(M, \varphi M) = d(M, N) + d(N, \varphi N) + d(\varphi N, \varphi M) = d(N, \varphi N)$. Hơn nữa, $d(M, \varphi\psi M) = d(M, \varphi M) + d(\varphi M, \varphi\psi M) = \delta(\varphi) + \delta(\psi)$.

3. Với $E = L$, gọi $\operatorname{ord}_A(r)$ là $\delta$ của phép nhân với $r$. Với $M = A$, ta được $\operatorname{ord}_A(a) = \ell(A/aA)$ khi $a \in A$. Mỗi $r \in L^\times$ là một thương của hai phần tử của $A$, nên không có đồng cấu nào khác với các giá trị này. Bây giờ cho $e_1, \dots, e_n$ là một cơ sở của $E$. Nhóm $\operatorname{GL}(E)$ được sinh bởi các ánh xạ thuộc hai loại, và ta so sánh hai vế trên chúng. Ánh xạ $\varphi$ với $e_1 \mapsto re_1$ và $e_j \mapsto e_j$ khi $j \geq 2$ có định thức $r$. Với $M = \bigoplus_j Ae_j$, chỉ hạng tử thứ nhất thay đổi, nên $\delta(\varphi) = \operatorname{ord}_A(r)$. Loại kia là $e_j \mapsto e_j + \frac{u}{v}e_i$ với $i \neq j$, $u, v \in A$ và $v \neq 0$, trong đó các vectơ cơ sở khác được giữ cố định. Định thức của nó là $1$. Dàn có cơ sở gồm $ve_j$ và các $e_l$ với $l \neq j$ được biến lên toàn bộ chính nó. Vậy $\delta(\varphi) = 0$.

4. Vành $B \otimes_A L$ là một địa phương hóa của $B$, nên nó là một miền nguyên. Nó hữu hạn trên trường $L$, nên nó là một trường, và đó là $L'$. Vậy $B$ là một dàn trong $E = L'$. Phép nhân với $r$ có định thức $N_{L'/L}(r)$ theo @def:fext-norm-trace. Theo phần 3, vế trái là $d(B, rB)$. Vì $B$ nguyên trên $A$, các iđêan tối đại của nó là các iđêan nguyên tố nằm trên $\mathfrak{m}_A$. Chúng ứng với các iđêan tối đại của vành Artin $B/\mathfrak{m}_AB$, nên chỉ có hữu hạn iđêan như thế. Hai iđêan nguyên tố của $B$, cái này nằm trong cái kia và khác nhau, có giao với $A$ khác nhau. Vậy $0$ và $\mathfrak{m}$ là các iđêan nguyên tố duy nhất của $B$ nằm trong $\mathfrak{m}$, và $\dim B_{\mathfrak{m}} = 1$. Cả hai vế là các đồng cấu theo $r$, nên ta lấy $r = b \in B$. Khi đó $d(B, bB) = \ell_A(B/bB)$. Vành $B/bB$ là Artin, do đó là tích của các vành $B_{\mathfrak{m}}/bB_{\mathfrak{m}}$ (@thm:nart-structure). Một dãy hợp thành của $B_{\mathfrak{m}}/bB_{\mathfrak{m}}$ trên $B_{\mathfrak{m}}$ có $\operatorname{ord}_{B_{\mathfrak{m}}}(b)$ thương $B/\mathfrak{m}$. Mỗi thương có độ dài $[B/\mathfrak{m} : \kappa]$ trên $A$.
:::

::: proposition prop:chgr-order (Cấp dọc theo một đa tạp con) {lean="none: Mathlib có cấp tại một điểm có đối chiều 1 của một lược đồ dưới tên AlgebraicGeometry.Scheme.ord, nhưng không có sự so sánh với phép chuẩn hóa"}
Cho $W$ là một đa tạp, và với một đa tạp con $V$ có đối chiều $1$, đặt $\operatorname{ord}_V = \operatorname{ord}_{\mathcal{O}_{W,V}} : K(W)^\times \to \mathbb{Z}$. Cho $r \in K(W)^\times$.

1. Ta có $\operatorname{ord}_V(rr') = \operatorname{ord}_V(r) + \operatorname{ord}_V(r')$. Với $r \in \mathcal{O}_{W,V}$, ta có $\operatorname{ord}_V(r) = \ell(\mathcal{O}_{W,V}/r\mathcal{O}_{W,V}) \geq 0$, và số này bằng $0$ khi và chỉ khi $r$ là phần tử khả nghịch.
2. Chỉ có hữu hạn $V$ thỏa mãn $\operatorname{ord}_V(r) \neq 0$.
3. Cho $\nu : \widetilde{W} \to W$ là phép chuẩn hóa. Khi đó
$$ \operatorname{ord}_V(r) = \sum_{\widetilde{V}}\,[K(\widetilde{V}) : K(V)]\,v_{\widetilde{V}}(r) , $$ {#eq:chgr-normal-order}
trong đó $\widetilde{V}$ chạy qua hữu hạn đa tạp con có đối chiều $1$ của $\widetilde{W}$ thỏa mãn $\nu(\widetilde{V}) = V$, và $v_{\widetilde{V}}$ là định giá của vành định giá rời rạc $\mathcal{O}_{\widetilde{W},\widetilde{V}}$. Nói riêng, $\operatorname{ord}_V = v_V$ nếu $W$ chuẩn tắc.

4. Nếu $r$ là đại số trên $K$ thì $\operatorname{ord}_V(r) = 0$ với mọi $V$.
:::

::: proof
Phần 1 là phần 3 của bổ đề. Đối với phần 2, lấy một tập mở afin khác rỗng $U = \operatorname{Spec} R$ trong $W$ và viết $r = a/b$ với $a, b \in R$. Nếu $V$ cắt $U$ và không nằm trong tập đóng $ab = 0$ thì $a$ và $b$ là các phần tử khả nghịch trong $\mathcal{O}_{W,V}$. Vậy một $V$ có $\operatorname{ord}_V(r) \neq 0$ là một thành phần bất khả quy của $W \setminus U$ hoặc của bao đóng của $V(ab) \subset U$.

3. Phép chuẩn hóa là hữu hạn (@thm:mph-normalization). Trên $A = \mathcal{O}_{W,V}$, nó được cho bởi một vành $B$ hữu hạn trên $A$, với trường các thương $K(W)$. Các địa phương hóa $B_{\mathfrak{m}}$ là các vành $\mathcal{O}_{\widetilde{W},\widetilde{V}}$. Chúng là các miền nguyên địa phương Noether chuẩn tắc có số chiều $1$, nên chúng là các vành định giá rời rạc (@thm:dede-dvr). Trong một vành như vậy với phần tử đơn trị hóa $\pi$, độ dài của $B_{\mathfrak{m}}/(\pi^n)$ là $n$. Bây giờ ta dùng @eq:chgr-norm-order với $L' = L$.

4. Vành $K[r]$ là một trường. Vậy $r$ là một phần tử khả nghịch trong $B = A[r]$, và $B$ hữu hạn trên $A$. Mọi số hạng ở vế phải của @eq:chgr-norm-order đều bằng $0$.
:::

::: example ex:chgr-node-cusp (Một điểm nút và một điểm lùi)
Đặt $r = y/x$. Ta tính cấp tại gốc tọa độ $o$ theo hai cách.

*Điểm nút.* Cho $W$ là đường cong $y^2 = x^2 + x^3$ và $A = \mathcal{O}_{W,o}$. Vành $A/xA = K[x, y]/(x, y^2)$ có độ dài $2$. Vành $A/yA$ là vành địa phương của $K[x, y]/(y, x^2(1 + x))$ tại $o$, nơi $1 + x$ là một phần tử khả nghịch. Độ dài của nó cũng là $2$. Vậy $\operatorname{ord}_o(y/x) = 0$. Trên phép chuẩn hóa, ta có tọa độ $t = y/x$, với $x = t^2 - 1$ và $y = t(t^2 - 1)$. Nằm trên $o$ là các điểm $t = 1$ và $t = -1$, chỉ là một điểm khi đặc số là $2$. Hàm $t$ là một phần tử khả nghịch tại đó, và cấp lại là $0$. Nhưng $y/x$ không thuộc $A$: nếu $\operatorname{char}K \neq 2$, nó có hai giá trị khác nhau trên $o$.

*Điểm lùi.* Cho $W$ là đường cong $y^2 = x^3$. Ở đây $\ell(A/xA) = 2$ và $\ell(A/yA) = \ell(K[x, y]/(y, x^3)) = 3$, nên $\operatorname{ord}_o(y/x) = 1$. Phép chuẩn hóa có tọa độ $t = y/x$ với $x = t^2$ và $y = t^3$. Có một điểm hữu tỉ nằm trên $o$, và $t$ có cấp $1$ tại đó.
:::

Gói `examples/G14/chow` làm như vậy với các đa thức trên $\mathbb{Q}$. Hàm `Intersection` của nó trả về độ dài của vành địa phương của lược đồ $f = g = 0$ tại gốc tọa độ. Cấp của $g/h$ trên đường cong $f = 0$ là một hiệu của hai độ dài như vậy.

```go file=examples/G14/chow/chow.go region=order
// Order returns the order of the function g/h at the origin of the integral curve f = 0.
func Order(f, g, h Poly) (int, error) {
    a, err := Intersection(f, g)
    if err != nil {
        return 0, err
    }
    b, err := Intersection(f, h)
    return a - b, err
}
```

Với $g = y$ và $h = x$, nó trả về $2 - 2 = 0$ tại điểm nút và $3 - 2 = 1$ tại điểm lùi.

Vậy trên một đa tạp kỳ dị, một hàm có cấp $0$ không nhất thiết là một phần tử khả nghịch. Cấp không cho biết các nhánh được dán với nhau như thế nào.

## Tương đương hữu tỉ

::: definition def:chgr-rational-equivalence (Tương đương hữu tỉ, nhóm Chow) {lean="none: Mathlib có các chu trình và các cấp, nhưng ta không tìm thấy tương đương hữu tỉ của các chu trình ở đó"}
Cho $W$ là một đa tạp con của $X$ có số chiều $k + 1$ và $r \in K(W)^\times$. *Ước* của $r$ là $k$-chu trình
$$ \operatorname{div}_W(r) = \sum_V\operatorname{ord}_V(r)\,[V] , $$ {#eq:chgr-div}
trong đó $V$ chạy qua các đa tạp con của $W$ có đối chiều $1$. Gọi $\operatorname{Rat}_k(X) \subseteq Z_k(X)$ là nhóm con sinh bởi mọi chu trình này, với mọi $W$ và mọi $r$. Quan hệ $\alpha - \beta \in \operatorname{Rat}_k(X)$ là **tương đương hữu tỉ**, và ta viết $\alpha \sim \beta$. **Nhóm Chow** của $X$ ở số chiều $k$ là $A_k(X) = Z_k(X)/\operatorname{Rat}_k(X)$. Với $k < 0$, nó là $0$.
:::

Lớp của một $k$-chu trình $\alpha$ trong $A_k(X)$ cũng được viết là $\alpha$, chừng nào không thể có nhầm lẫn. Một số điều suy ra ngay.

- Các lược đồ $X$ và $X_{\mathrm{red}}$ có cùng các đa tạp con. Vậy chúng có cùng các nhóm Chow.
- Nếu $\dim X = n$ thì không có đa tạp con nào có số chiều $n + 1$. Vậy $A_n(X) = Z_n(X)$ là nhóm tự do trên các thành phần bất khả quy có số chiều $n$, và $A_k(X) = 0$ với $k > n$.
- Cho $X$ là một đa tạp chuẩn tắc có số chiều $n$. Ở số chiều $n - 1$, chỉ có thể lấy $W$ là $X$. Vậy $A_{n-1}(X)$ là [[weil-divisor-class-group|nhóm lớp ước]] $\operatorname{Cl}(X)$ của @def:lbd-class-group.

Với đường conic $C$ của Mục 12.1, các không điểm của $G$ và các không điểm của $H$ sai khác nhau $\operatorname{div}_C(G/H)$. Vậy chúng là cùng một lớp trong $A_0(C)$.

Có một cách khác để nhìn quan hệ này. Một hàm $r$ khác hằng trên $W$ là một ánh xạ hữu tỉ từ $W$ đến $\mathbb{P}^1$, và ước của nó là thớ trên $0$ trừ đi thớ trên $\infty$. Vậy các chu trình chuyển động trong một họ trên một đường thẳng xạ ảnh là tương đương với nhau. @prop:chgr-families phát biểu chính xác điều này nhờ phép đẩy tới.

::: check chk:chgr-cycles

1. Tìm chu trình của lược đồ $x^2(x - 1)y = 0$ trong $\mathbb{A}^2_K$.
2. Cho $W$ là đường cong $y^2 = x^5$ và $o$ là gốc tọa độ. Tính $\operatorname{ord}_o(y)$, $\operatorname{ord}_o(x)$ và $\operatorname{ord}_o(y/x^2)$ bằng độ dài, và so sánh với tham số $t = y/x^2$.
3. Cho $W$ là đường cong $x^2 + y^2 = 0$ trong $\mathbb{A}^2_{\mathbb{R}}$ và $o$ là gốc tọa độ. Tính $\operatorname{ord}_o(x)$. Điểm nào nằm trên $o$ trong phép chuẩn hóa?
:::
