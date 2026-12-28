---
title: "Các nhóm Chow đầu tiên"
source: content/G14-cohomology-of-schemes/12-chow-groups/04-chgr-first-groups.md
source_hash: "e6fed8c2"
translator: agent
reviewed_by: ""
---

## Một lược đồ con đóng và phần bù của nó

::: proposition prop:chgr-excision (Phép cắt bỏ) {lean="none: được để lại cho một lượt sau"}
Cho $i : Z \to X$ là một lược đồ con đóng và $j : U \to X$ là phép nhúng mở của phần bù. Với mỗi $k$, dãy
$$ A_k(Z) \xrightarrow{\ i_\ast\ } A_k(X) \xrightarrow{\ j^\ast\ } A_k(U) \to 0 $$ {#eq:chgr-excision}
là khớp.
:::

::: proof
Một đa tạp con của $X$ có số chiều $k$ hoặc nằm trong $Z$ hoặc cắt $U$. Trong trường hợp thứ hai, nó là bao đóng của giao của nó với $U$. Vậy dãy $0 \to Z_k(Z) \to Z_k(X) \to Z_k(U) \to 0$ là khớp. Do đó $j^\ast$ là toàn ánh và $j^\ast i_\ast = 0$. Cho $\alpha \in Z_k(X)$ với $j^\ast\alpha = \sum_i\operatorname{div}_{W_i}(r_i)$, trong đó $W_i$ là các đa tạp con của $U$. Gọi $\overline{W_i}$ là bao đóng của $W_i$ trong $X$. Nó có cùng trường hàm và có cùng các vành địa phương tại các điểm của $U$. Vậy $\alpha - \sum_i\operatorname{div}_{\overline{W_i}}(r_i)$ thu hẹp thành $0$ trên $U$. Nó nằm trong $Z_k(Z)$, và có cùng lớp với $\alpha$.
:::

Ánh xạ $i_\ast$ không nhất thiết là đơn ánh. Với $Z = \{0, \infty\} \subset \mathbb{P}^1$, nhóm $A_0(Z)$ là $\mathbb{Z}^2$, nhưng $[0] - [\infty] = \operatorname{div}(t)$ bằng $0$ trong $A_0(\mathbb{P}^1)$.

## Các phân thớ afin

Một cấu xạ $p : E \to X$ là một *phân thớ afin* có hạng $n$ nếu $X$ có một phủ mở gồm các tập $U$ với $p^{-1}(U) \cong U \times \mathbb{A}^n$ trên $U$. Các phân thớ vectơ là các ví dụ.

::: proposition prop:chgr-affine-bundle (Các phân thớ afin) {lean="none: được để lại cho một lượt sau"}
Cho $p : E \to X$ là một phân thớ afin có hạng $n$. Ánh xạ $p^\ast : A_k(X) \to A_{k+n}(E)$ là toàn ánh với mỗi số nguyên $k$.
:::

::: proof
*Phép quy giản.* Nếu khẳng định sai với một $E \to X$ nào đó thì trong các lược đồ con đóng của $X$ mà trên đó khẳng định sai, có một phần tử tối tiểu, vì $X$ là Noether. Vậy ta có thể giả sử rằng khẳng định đúng trên mọi lược đồ con đóng $Z \neq X$, và $X \neq \emptyset$. Cho $U$ là một tập mở afin khác rỗng mà trên đó $E$ là tầm thường, và gọi $Z$ là phần bù của nó. Theo @thm:chgr-pull-back, $p^\ast$ biến dãy khớp @eq:chgr-excision của $Z$ và $X$ thành dãy của $p^{-1}(Z)$ và $E$, và các hình vuông giao hoán. Nếu các ánh xạ ứng với $Z$ và với $U$ là toàn ánh thì ánh xạ ứng với $X$ cũng vậy. Vậy chỉ cần chỉ ra khẳng định cho $X$ afin và $E = X \times \mathbb{A}^n$. Phép chiếu là một hợp thành của các phép chiếu $X \times \mathbb{A}^m \to X \times \mathbb{A}^{m-1}$. Vậy ta lấy $n = 1$.

*Một biến.* Cho $V \subseteq X \times \mathbb{A}^1$ là một đa tạp con có số chiều $k + 1$. Ta chỉ ra rằng $[V]$ thuộc ảnh. Ta có thể thay $X$ bằng bao đóng của $p(V)$. Vậy $X = \operatorname{Spec}A$ là một đa tạp với trường hàm $L$, và $V$ được biến lên một tập con trù mật. Khi đó $\dim X$ là $k$ hoặc $k + 1$. Nếu nó là $k$ thì $V = X \times \mathbb{A}^1$ và $[V] = p^\ast[X]$. Cho $\dim X = k + 1$. Điểm tổng quát của $V$ là một điểm đóng của thớ tổng quát $\mathbb{A}^1_L$. Vậy nó được cho bởi một iđêan nguyên tố $(r) \neq 0$ của $L[t]$. Các đa tạp con có đối chiều $1$ với ảnh trù mật trong $X$ là các điểm đóng của $\mathbb{A}^1_L$. Cấp của $r$ là $1$ tại một điểm trong số đó và là $0$ tại các điểm khác. Vậy $\operatorname{div}_{X \times \mathbb{A}^1}(r) = [V] + \sum_i n_i[V_i]$, trong đó không $V_i$ nào có ảnh trù mật. Gọi $T_i$ là bao đóng của $p(V_i)$. Khi đó $\dim T_i \leq k$, và $V_i \subseteq T_i \times \mathbb{A}^1$ có số chiều $k + 1$. Vậy $V_i = p^{-1}(T_i)$, và $[V] = -\sum_i n_ip^\ast[T_i]$ trong $A_{k+1}(E)$.
:::

Với các phân thớ vectơ, Chương 13 cho thấy rằng $p^\ast$ cũng là đơn ánh.

::: example ex:chgr-affine-space (Không gian afin)
Với $X = \operatorname{Spec}K$ và $E = \mathbb{A}^n$, ta được $A_k(\mathbb{A}^n) = 0$ khi $k \neq n$. Nhóm $A_n(\mathbb{A}^n)$ là $\mathbb{Z}$ với phần tử sinh $[\mathbb{A}^n]$.
:::

## Không gian xạ ảnh

Với một lược đồ con đóng $Z \subseteq \mathbb{P}^n$ có số chiều $k$, bậc $\deg Z$ là $k!$ nhân với hệ số cao nhất của đa thức Hilbert (@def:hpol-polynomial). Gọi $L_k \subseteq \mathbb{P}^n$ là không gian con tuyến tính $x_{k+1} = \dots = x_n = 0$.

::: theorem thm:chgr-projective-space (Các nhóm Chow của không gian xạ ảnh) {lean="none: được để lại cho một lượt sau"}
Cho $0 \leq k \leq n$. Nhóm $A_k(\mathbb{P}^n)$ đẳng cấu với $\mathbb{Z}$, với phần tử sinh $[L_k]$. Với một đa tạp con $V$ có số chiều $k$, ta có $[V] = \deg V \cdot [L_k]$ trong $A_k(\mathbb{P}^n)$.
:::

::: proof
*Các phần tử sinh.* Với $k = n$, khẳng định là rõ ràng. Với $k < n$, gọi $H$ là siêu phẳng $x_n = 0$. Phần bù của nó là $\mathbb{A}^n$, và $A_k(\mathbb{A}^n) = 0$. Vậy $A_k(H) \to A_k(\mathbb{P}^n)$ là toàn ánh theo @prop:chgr-excision. Bằng quy nạp theo $n$, lớp $[L_k]$ sinh ra $A_k(\mathbb{P}^n)$.

*Bậc của một chu trình.* Với một bó mạch lạc $\mathcal{F}$ có giá với số chiều nhiều nhất là $k$, gọi $e_k(\mathcal{F})$ là $k!$ nhân với hệ số của $m^k$ trong $\chi(\mathcal{F}(m))$. Định nghĩa $\deg : Z_k(\mathbb{P}^n) \to \mathbb{Z}$ bởi $\deg[V] = \deg V$. Ta khẳng định rằng $e_k(\mathcal{F}) = \deg[\mathcal{F}]_k$. Cả hai vế là cộng tính trên các dãy khớp ngắn của các bó như vậy. Chúng bằng nhau trên $\mathcal{O}_V$ với mỗi đa tạp con $V$ có số chiều nhiều nhất là $k$: nếu $\dim V < k$ thì cả hai đều bằng $0$. Vậy chúng bằng nhau trên mọi $\mathcal{F}$, theo @lem:sfin-devissage áp dụng trên lược đồ $\operatorname{Supp}\mathcal{F}$ với một cấu trúc đóng bất kỳ mà $\mathcal{F}$ xác định trên đó.

*Các hàm có bậc 0.* Cho $W \subseteq \mathbb{P}^n$ là một đa tạp con có số chiều $k + 1$ và $r \in K(W)^\times$. Khi đó $r$ là thương $F/G$ của hai dạng có cùng bậc $d$ và không đồng nhất bằng $0$ trên $W$. Nếu một tọa độ $x_j$ khác $0$ tại điểm tổng quát của $V$ thì $F/x_j^d$ là một phương trình của $W \cap V_+(F)$ trong $\mathcal{O}_{W,V}$. Vậy
$$ \operatorname{div}_W(F/G) = [W \cap V_+(F)] - [W \cap V_+(G)] . $$ {#eq:chgr-forms}
Dãy $0 \to \mathcal{O}_W(m - d) \to \mathcal{O}_W(m) \to \mathcal{O}_{W \cap V_+(F)}(m) \to 0$ là khớp. Nếu $P_W$ có số hạng cao nhất $\frac{\deg W}{(k+1)!}m^{k+1}$ thì hệ số của $m^k$ trong $P_W(m) - P_W(m - d)$ là $\frac{d\deg W}{k!}$. Vậy $\deg[W \cap V_+(F)] = d\deg W$, và điều tương tự đúng với $G$. Do đó $\deg\operatorname{div}_W(r) = 0$.

Vậy $\deg$ được xác định trên $A_k(\mathbb{P}^n)$. Vì $\deg L_k = 1$, nhóm này là $\mathbb{Z}$ với phần tử sinh $[L_k]$, và $[V] = \deg V \cdot [L_k]$.
:::

Với $k = 0$, bậc của một điểm đóng $P$ là $[\kappa(P) : K]$, và ta được bậc của @eq:chgr-degree.

## Bốn ví dụ

::: example ex:chgr-quadric (Tích của hai đường thẳng)
Đặt $X = \mathbb{P}^1 \times \mathbb{P}^1$, $F_1 = \{\infty\} \times \mathbb{P}^1$ và $F_2 = \mathbb{P}^1 \times \{\infty\}$. Ta có $A_2(X) = \mathbb{Z}$. Phần bù của $F_1$ là $\mathbb{A}^1 \times \mathbb{P}^1$, một phân thớ afin trên $\mathbb{P}^1$. Vậy $A_1(\mathbb{A}^1 \times \mathbb{P}^1)$ được sinh bởi kéo lùi của một điểm, và $A_0(\mathbb{A}^1 \times \mathbb{P}^1) = 0$. Theo phép cắt bỏ, $[F_1]$ và $[F_2]$ sinh ra $A_1(X)$, và một điểm hữu tỉ trên $F_1$ sinh ra $A_0(X)$. Bậc cho thấy $A_0(X) = \mathbb{Z}$. Phép chiếu thứ nhất có $p_{1\ast}[F_2] = [\mathbb{P}^1]$ và $p_{1\ast}[F_1] = 0$, và với phép chiếu thứ hai thì các vai trò đổi cho nhau. Vậy $A_1(X) = \mathbb{Z}^2$ với cơ sở $[F_1], [F_2]$. Đường chéo có lớp $[F_1] + [F_2]$, vì cả hai phép chiếu biến nó đẳng cấu lên $\mathbb{P}^1$.
:::

::: example ex:chgr-conic-complement (Phần bù của một đường conic)
Cho $C \subset \mathbb{P}^2$ là một đường conic trơn và $U$ là phần bù của nó (@fig:chgr-excision). Ta có $A_1(C) = \mathbb{Z}[C]$, và $[C] = 2[L_1]$ trong $A_1(\mathbb{P}^2)$. Vậy $A_1(U) = \mathbb{Z}/2$. Một đường thẳng trong $U$ không phải là ước của một hàm. Hai lần đường thẳng $x = 0$ là ước của $x^2/F$, trong đó $F$ là phương trình của $C$.

Ảnh của $A_0(C)$ trong $A_0(\mathbb{P}^2) = \mathbb{Z}$ gồm các bậc của các $0$-chu trình trên $C$. Nếu $C$ có một điểm hữu tỉ thì $A_0(U) = 0$. Đường conic $x^2 + y^2 + z^2 = 0$ trên $\mathbb{R}$ chỉ có các điểm bậc $2$. Ở đó $A_0(U) = \mathbb{Z}/2$.
:::

::: figure fig:chgr-excision {fig=g14-chgr-excision width=0.95}
Mặt phẳng, đường conic $C$ và phần bù $U$, cùng với các nhóm $A_1$. Đường thẳng $L$ cắt $C$ tại hai điểm. Trong $U$, lớp của nó có cấp $2$.
:::

::: example ex:chgr-curves (Các đường cong)
Cho $C$ là một đa tạp chuẩn tắc có số chiều $1$. Các vành địa phương của nó là các trường và các vành định giá rời rạc, nên nó là phân tích duy nhất địa phương. Do đó $A_0(C) = \operatorname{Cl}(C) \cong \operatorname{Pic}(C)$ (@thm:lbd-factorial). Với $\mathbb{P}^1$, nhóm này là $\mathbb{Z}$. Với một đường cong xạ ảnh trơn liên thông hình học $E$ có giống $1$ và có một điểm hữu tỉ $O$, ta được $A_0(E) = \mathbb{Z}[O] \oplus E(K)$ theo @prop:rrcv-genus-one. Vậy hai điểm hữu tỉ khác nhau của $E$ không bao giờ tương đương.
:::

::: example ex:chgr-nodal (Một đường bậc ba có điểm nút)
Trên một đường cong kỳ dị, $A_0$ và $\operatorname{Pic}$ khác nhau. Cho $C$ là đường bậc ba phẳng $y^2z = x^2z + x^3$ với $\operatorname{char}K \neq 2$. @exr:chgr-nodal cho thấy $A_0(C) = \mathbb{Z}$. Nếu $K$ đóng đại số thì $\operatorname{Pic}(C) \cong K^\times \times \mathbb{Z}$ theo @thm:rrcv-singular-picard. Một chu trình không biết hai nhánh tại điểm nút được dán với nhau như thế nào.
:::

::: check chk:chgr-first-groups

1. Tính $A_0$ và $A_1$ của $\mathbb{P}^2$ bỏ đi một đường thẳng, và của $\mathbb{P}^2$ bỏ đi hai đường thẳng khác nhau.
2. Tìm lớp của đường bậc ba xoắn trong $A_1(\mathbb{P}^3)$, và lớp của đường thẳng kép $x = y^2 = 0$.
3. Có phải $A_0(\mathbb{A}^1 \setminus \{0\}) = 0$ không?
:::
