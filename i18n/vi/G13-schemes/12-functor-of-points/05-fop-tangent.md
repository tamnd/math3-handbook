---
title: "Không gian tiếp xúc"
source: content/G13-schemes/12-functor-of-points/05-fop-tangent.md
source_hash: "8167b8a2"
translator: agent
reviewed_by: ""
---

## Các điểm trên các số đối ngẫu

Cho $k$ là một trường và $F$ là một hàm tử hiệp biến từ các $k$-đại số đến các tập hợp, chẳng hạn một $k$-lược đồ $X$. Một điểm với giá trị trong $k[\varepsilon]$ là một điểm cùng với một hướng, như trong @ex:lrs-tangent. Điều này có nghĩa với mọi hàm tử.

::: definition def:fop-tangent (Không gian tiếp xúc của một hàm tử)
Cho $x \in F(k)$. **Không gian tiếp xúc của một hàm tử** $F$ tại $x$ là tập
$$ T_xF = \{ v \in F(k[\varepsilon]) : v \mapsto x \text{ khi } \varepsilon \mapsto 0 \} . $$ {#eq:fop-tangent}
:::

::: lean def:fop-tangent
:::

Cấu trúc không gian vectơ đến từ đâu? Với $c \in k$, đồng cấu $\varepsilon \mapsto c\varepsilon$ cho một ánh xạ $T_xF \to T_xF$, đó là phép nhân với $c$. Để định nghĩa tổng, ta cần vành $D = k[\varepsilon_1, \varepsilon_2]$ với $\varepsilon_1^2 = \varepsilon_1\varepsilon_2 = \varepsilon_2^2 = 0$. Giả sử mọi cặp vectơ $v, w \in T_xF$ đều đến từ đúng một phần tử của $F(D)$, với $v$ ứng với $\varepsilon_2 \mapsto 0$ và $w$ ứng với $\varepsilon_1 \mapsto 0$. Khi đó $v + w$ là ảnh của phần tử này qua $\varepsilon_1, \varepsilon_2 \mapsto \varepsilon$. Với các lược đồ, điều kiện này đúng.

::: proposition prop:fop-tangent (Không gian tiếp xúc của một lược đồ) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $X$ là một $k$-lược đồ, $x \in X(k)$ và $\mathfrak{m}$ là iđêan tối đại của $\mathcal{O}_{X,x}$. Khi đó $T_xX$ là một không gian vectơ với các phép toán ở trên, và nó đẳng cấu tự nhiên với $\operatorname{Hom}_k(\mathfrak{m}/\mathfrak{m}^2, k)$.
:::

::: proof
Cho $U = \operatorname{Spec} B$ là một tập mở afin chứa ảnh của $x$. Phổ của $k[\varepsilon]$ và của $D$ có một điểm, nên mọi điểm đang xét có giá trị trong $U$. Điểm $x$ là một đồng cấu $\chi : B \to k$ của các $k$-đại số. Một ánh xạ $v : B \to k[\varepsilon]$ trên $\chi$ có dạng $v(b) = \chi(b) + \lambda(b)\varepsilon$. Nó là một đồng cấu của các $k$-đại số khi và chỉ khi $\lambda$ là $k$-tuyến tính và
$$ \lambda(bc) = \chi(b)\lambda(c) + \chi(c)\lambda(b) . $$ {#eq:fop-derivation}
Đặt $\mathfrak{n} = \ker\chi$. Một $\lambda$ như vậy bằng $0$ trên $k$ và trên $\mathfrak{n}^2$, và $B = k \oplus \mathfrak{n}$. Vậy nó được cho bởi một dạng tuyến tính trên $\mathfrak{n}/\mathfrak{n}^2$. Ngược lại, mỗi dạng tuyến tính trên $\mathfrak{n}/\mathfrak{n}^2$ cho ánh xạ $\lambda(b) = \lambda(b - \chi(b))$, và nó thỏa mãn @eq:fop-derivation, vì $(b - \chi(b))(c - \chi(c)) \in \mathfrak{n}^2$. Iđêan $\mathfrak{n}$ là tối đại, nên $\mathfrak{n}/\mathfrak{n}^2 = \mathfrak{m}/\mathfrak{m}^2$.

Ánh xạ $\varepsilon \mapsto c\varepsilon$ thay $\lambda$ bằng $c\lambda$. Một đồng cấu $B \to D$ trên $\chi$ có dạng $\chi + \lambda_1\varepsilon_1 + \lambda_2\varepsilon_2$, và điều kiện là @eq:fop-derivation cho $\lambda_1$ và cho $\lambda_2$. Vậy nó cũng chính là một cặp vectơ tiếp xúc, và $\varepsilon_1, \varepsilon_2 \mapsto \varepsilon$ cho $\lambda_1 + \lambda_2$.
:::

Đây là [[zariski-tangent-space|không gian tiếp xúc]] của G7 (@thm:tspc-cotangent). Khi có các phương trình, ta tìm nó bằng một phép tính. Nếu $X \subseteq \mathbb{A}^n$ được cho bởi $f_1, \dots, f_m$ thì $a + \varepsilon v$ là một điểm của $X$ khi và chỉ khi $\sum_j (\partial f_i/\partial x_j)(a)\,v_j = 0$ với mọi $i$, như trong @eq:smo-tangent.

::: example ex:fop-tangent-groups (Các nhóm ma trận và đường tròn)
1. Với mỗi ma trận vuông $M$, ma trận $1 + \varepsilon M$ khả nghịch, với nghịch đảo $1 - \varepsilon M$. Vậy không gian tiếp xúc của $\operatorname{GL}_n$ tại $1$ là không gian của mọi ma trận cỡ $n \times n$. Trong nhóm ta có $(1 + \varepsilon M)(1 + \varepsilon N) = 1 + \varepsilon(M + N)$.
2. Mọi tích của hai phần tử có $\varepsilon$ đều là $0$, nên $\det(1 + \varepsilon M) = 1 + \varepsilon\operatorname{tr} M$. Không gian tiếp xúc của $\operatorname{SL}_n$ tại $1$ là không gian của các ma trận có vết $0$.
3. Điểm $(1 + \varepsilon a, \varepsilon b)$ nằm trên đường tròn khi và chỉ khi $2a = 0$. Với $\operatorname{char} k \ne 2$, không gian tiếp xúc tại $(1, 0)$ là đường thẳng $a = 0$. Với $\operatorname{char} k = 2$, nó là cả mặt phẳng, vì khi đó đường tròn là đường thẳng kép $(x + y + 1)^2 = 0$.
:::

::: pitfall pit:fop-residue (Các điểm có trường thặng dư lớn hơn)
Cho $x \in X$ là một điểm có $\kappa(x) \ne k$. Khi đó đối ngẫu của $\mathfrak{m}_x/\mathfrak{m}_x^2$ không nhất thiết là tập các hướng tại $x$. Một ví dụ là điểm tổng quát của $\mathbb{A}^1_k$, với $\mathfrak{m}_x = 0$ và $K = \kappa(x) = k(t)$. Các đồng cấu $k[t] \to K[\varepsilon]$, $t \mapsto t + c\varepsilon$ với $c \in K$, tạo thành một không gian có số chiều $1$. Nói chung, các đồng cấu như vậy là các $k$-phép suy dẫn $\mathcal{O}_{X,x} \to \kappa(x)$. Chúng là không gian tiếp xúc của $\kappa(x)$-lược đồ $X_{\kappa(x)}$ tại điểm mà $x$ xác định.
:::

## Những chuyển động nhỏ của một không gian con

Một vectơ tiếp xúc của lược đồ Grassmann là gì? Đó là một không gian con $W$ dịch chuyển một chút. Mỗi vectơ $w \in W$ dịch chuyển đến $w + \varepsilon v$, và một chuyển động bên trong $W$ không làm thay đổi $W$. Vậy chỉ $v$ modulo $W$ là đáng kể (@fig:fop-tangent).

::: figure fig:fop-tangent {fig=g13-fop-tangent width=0.9}
Một mặt phẳng $W$ trong không gian và một mặt phẳng ở gần. Chuyển động gửi mỗi $w \in W$ đến $w + \varepsilon v$, và $w \mapsto v$ modulo $W$ là một ánh xạ tuyến tính $\varphi : W \to V/W$.
:::

::: proposition prop:fop-tangent-grassmannian (Các vectơ tiếp xúc của lược đồ Grassmann) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $V = k^n$ và $W \in \operatorname{Gr}(r, n)(k)$. Có một đẳng cấu tự nhiên của các không gian vectơ
$$ T_W\operatorname{Gr}(r, n) \cong \operatorname{Hom}_k(W, V/W) . $$ {#eq:fop-tangent-grassmannian}
Ánh xạ $\varphi : W \to V/W$ ứng với môđun con $\widetilde{W}_\varphi = \{ w + \varepsilon v : w \in W,\ v + W = \varphi(w) \}$ của $V \otimes_k k[\varepsilon]$.
:::

::: proof
Viết $V[\varepsilon] = V \oplus \varepsilon V$. Cho $\widetilde{W}$ là một hạng tử trực tiếp hạng $r$ của $V[\varepsilon]$ với ảnh $W$ trong $V$. Nếu $\varepsilon y \in \widetilde{W}$, hãy viết $y = y_1 + y_2$ với $y_1 \in \widetilde{W}$ và $y_2$ nằm trong một phần bù. Khi đó $\varepsilon y_2 = 0$, nên $\varepsilon y = \varepsilon y_1 \in \varepsilon\widetilde{W} = \varepsilon W$. Do đó $\widetilde{W} \cap \varepsilon V = \varepsilon W$. Với $w \in W$, chọn $w + \varepsilon v \in \widetilde{W}$. Hai lựa chọn khác nhau một phần tử của $\varepsilon W$, nên $\varphi(w) = v + W$ xác định đúng đắn, và nó tuyến tính. Theo cách dựng, $\widetilde{W} = \widetilde{W}_\varphi$.

Ngược lại, cho $\varphi$ là tuyến tính. Tập $\widetilde{W}_\varphi$ đóng với phép cộng, và $\varepsilon(w + \varepsilon v) = \varepsilon w$ nằm trong nó, vì $w + W = 0 = \varphi(0)$. Chọn một cơ sở $w_1, \dots, w_n$ của $V$ bắt đầu bằng một cơ sở của $W$, và chọn $v_i$ sao cho $v_i + W = \varphi(w_i)$ với $i \le r$. Khi đó $w_1 + \varepsilon v_1, \dots, w_r + \varepsilon v_r, w_{r + 1}, \dots, w_n$ là một cơ sở của $V[\varepsilon]$, vì modulo $\varepsilon$ định thức của nó khác $0$. Trong cơ sở này, $r$ vectơ đầu tiên là một cơ sở của $\widetilde{W}_\varphi$. Vậy $\widetilde{W}_\varphi$ là một hạng tử trực tiếp hạng $r$.

Ánh xạ $\varepsilon \mapsto c\varepsilon$ gửi $\widetilde{W}_\varphi$ đến $\widetilde{W}_{c\varphi}$. Với $\varphi$ và $\psi$, lấy $u_i$ với $u_i + W = \psi(w_i)$. Môđun sinh bởi các vectơ $w_i + \varepsilon_1v_i + \varepsilon_2u_i$ trên $D$ cho $\widetilde{W}_\varphi$ và $\widetilde{W}_\psi$, và với $\varepsilon_1, \varepsilon_2 \mapsto \varepsilon$ nó cho $\widetilde{W}_{\varphi + \psi}$. Vậy song ánh này là tuyến tính.
:::

Số chiều là $r(n - r)$, tức là số chiều tương đối của @thm:fop-grassmannian. Trong bản đồ $U_I$, điểm $W$ là đồ thị của một ma trận $X$, và một vectơ tiếp xúc là $X + \varepsilon X'$ với một ma trận $X'$ bất kỳ. Với $r = 1$, ta được không gian tiếp xúc của không gian xạ ảnh tại một đường thẳng $\ell$, đó là $\operatorname{Hom}_k(\ell, V/\ell)$.

::: check chk:fop-tangent
1. Tìm các không gian tiếp xúc của đường cong $y^2 = x^3$ tại $(0, 0)$ và tại $(1, 1)$, trên một trường bất kỳ.
2. Cho $W \subseteq k^3$ được sinh bởi $e_1$. Đường thẳng nào trên $k[\varepsilon]$ ứng với $\varphi(e_1) = 2e_2 - e_3 + W$?
3. Cho $F(A) = \{ a \in A : a^2 = 0 \}$. Tìm $T_0F$ và so sánh nó với số điểm của $F(k)$.
:::
