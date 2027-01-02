---
title: "Phần tử lũy đơn trong đặc số 0 và p"
source: content/A11-algebraic-groups/03-jordan-decomposition-groups/06-jdgr-characteristic.md
source_hash: "aa2ec3fe"
translator: agent
reviewed_by: ""
---

Mục mở đầu đã chỉ ma trận $u = 1 + E_{12}$ hai lần. Trong đặc số $3$ ma trận này có cấp $3$, và trong đặc số $0$ các lũy thừa của nó lấp đầy đường thẳng $\mathbb{G}_a$. Mục này chứng minh rằng điều tương tự đúng với mỗi phần tử lũy đơn. Trong đặc số $0$ phần tử đó nằm trên một bản sao của $\mathbb{G}_a$, và trong đặc số $p$ phần tử đó có cấp hữu hạn, là một lũy thừa của $p$.

## Hàm mũ và hàm lôgarit

Trong phần này $\operatorname{char} k = 0$, nên $\mathbb{Q} \subseteq k$. Trong vành $\mathbb{Q}[[x]]$ các chuỗi lũy thừa hình thức, đặt

$$E(x) = \sum_{m \ge 0} \frac{x^m}{m!}, \qquad L(x) = \sum_{m \ge 1} \frac{(-1)^{m+1}x^m}{m}.$$

Các chuỗi này thỏa mãn

$$E(L(x)) = 1 + x, \qquad L(E(x) - 1) = x.$$ {#eq:jdgr-exp-log}

Để chứng minh, cho $D$ là đạo hàm hình thức. Đạo hàm này tuân theo quy tắc dây chuyền khi thế một chuỗi không có số hạng tự do. Ta có $DL = (1 + x)^{-1}$ và $DE = E$. Với $F = E(L(x))$ ta được $DF = F \cdot (1 + x)^{-1}$, nên $D\big((1 + x)^{-1}F\big) = 0$. Trong đặc số $0$, một chuỗi có đạo hàm bằng $0$ là một hằng số, nên $(1 + x)^{-1}F = F(0) = 1$. Với $H = L(E(x) - 1)$ ta được $DH = E^{-1} \cdot E = 1$ và $H(0) = 0$, nên $H = x$.

Cho $N$ là một ma trận lũy linh cỡ $n \times n$ trên $k$, với $N^n = 0$. Khi đó $f \mapsto f(N)$ là một đồng cấu vành $\mathbb{Q}[[x]] \to k[N]$: chỉ các số hạng có bậc nhỏ hơn $n$ được tính, và với các đa thức, đây là phép thế thông thường. Nếu $g$ không có số hạng tự do, thì $g(N)$ lũy linh và $(f \circ g)(N) = f(g(N))$, vì cả hai vế chỉ phụ thuộc vào $f$ và $g$ theo môđulô $x^n$. Vậy với một ma trận lũy linh $N$ và một ma trận lũy đơn $u$, ta có thể định nghĩa

$$\exp N = E(N), \qquad \log u = L(u - 1).$$

Cả hai đều là tổng hữu hạn. Ma trận $\exp N$ lũy đơn và $\log u$ lũy linh, và theo @eq:jdgr-exp-log ta có $\exp(\log u) = u$ và $\log(\exp N) = N$. Với $s, t \in k$, công thức nhị thức cho

$$\exp(sN)\exp(tN) = \sum_{a, b \ge 0} \frac{s^at^b}{a!\,b!}N^{a + b} = \sum_{m \ge 0} \frac{(s + t)^m}{m!}N^m = \exp((s + t)N).$$

::: proposition prop:jdgr-char-zero-unipotent (Phần tử lũy đơn trong đặc số 0) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Cho $\operatorname{char} k = 0$, cho $G$ là một nhóm đại số, và cho $u \in G$ là một phần tử lũy đơn với $u \neq e$.

1. Có đúng một đồng cấu $\varphi_u \colon \mathbb{G}_a \to G$ với $\varphi_u(1) = u$. Đồng cấu này là một đẳng cấu từ $\mathbb{G}_a$ lên một nhóm con đóng của $G$.
2. Ảnh $\varphi_u(\mathbb{G}_a)$ là bao đóng của tập $\{u^m : m \in \mathbb{Z}\}$. Đặc biệt, $u$ có cấp vô hạn.
3. Mỗi nhóm lũy đơn là liên thông.
:::

::: proof
Theo @prop:lnag-embedding ta có thể lấy $G$ là một nhóm con đóng của $\mathrm{GL}_n$. Khi đó $u$ là một ma trận lũy đơn, theo @thm:jdgr-jordan, phần 3. Đặt $N = \log u$. Khi đó $N \neq 0$, vì $u = \exp N$ và $u \neq 1$.

*Đồng cấu.* Định nghĩa $\varphi(t) = \exp(tN) = \sum_{m < n} t^mN^m/m!$. Các phần tử của ma trận này là các đa thức theo $t$, nên $\varphi \colon \mathbb{G}_a \to \mathrm{GL}_n$ là một cấu xạ. Cấu xạ này là một đồng cấu theo công thức ở trên, và $\varphi(m) = \exp(N)^m = u^m$ với $m \in \mathbb{Z}$. Theo @prop:lnag-image, $\varphi(\mathbb{G}_a)$ đóng trong $\mathrm{GL}_n$.

*Ảnh nằm trong $G$.* Tập $\mathbb{Z}$ vô hạn, và các tập con đóng của đường thẳng khác đường thẳng đó là hữu hạn. Vậy $\mathbb{Z}$ trù mật trong $\mathbb{G}_a$. Ánh xạ $\varphi$ liên tục, nên

$$\varphi(\mathbb{G}_a) = \varphi\big(\overline{\mathbb{Z}}\big) \subseteq \overline{\varphi(\mathbb{Z})} \subseteq G,$$

vì $G$ đóng và chứa mọi $u^m$. Tập $\varphi(\mathbb{G}_a)$ đóng và chứa $\varphi(\mathbb{Z})$, nên tập này bằng $\overline{\varphi(\mathbb{Z})}$. Điều này chứng minh phần 2, trừ cấp vô hạn.

*Một đẳng cấu.* Nếu $\varphi(t) = 1$, thì $tN = \log(\exp(tN)) = \log 1 = 0$, nên $t = 0$. Do đó $\varphi$ đơn ánh, và $u$ có cấp vô hạn. Chọn một vị trí với $N_{ij} \neq 0$. Ánh xạ $\psi(x) = L(x - 1)_{ij}/N_{ij}$, với $L$ được cắt ở bậc $n - 1$, là một đa thức theo các phần tử của $x$, nên $\psi$ là một cấu xạ $\mathrm{GL}_n \to k$. Ánh xạ này thỏa mãn $\psi(\varphi(t)) = (tN)_{ij}/N_{ij} = t$. Vậy hạn chế của $\psi$ lên $\varphi(\mathbb{G}_a)$ là nghịch đảo của $\varphi$, và $\varphi$ là một đẳng cấu lên ảnh của nó.

*Tính duy nhất.* Cho $\varphi'$ là một đồng cấu thứ hai với $\varphi'(1) = u$. Khi đó $\varphi'(m) = u^m = \varphi(m)$ với mọi $m \in \mathbb{Z}$. Tập các điểm tại đó hai cấu xạ vào một đa tạp afin trùng nhau là đóng. Tập này chứa tập trù mật $\mathbb{Z}$, nên $\varphi' = \varphi$.

*Phần 3.* Cho $G$ lũy đơn và $u \in G$ với $u \neq e$. Tập $\varphi_u(\mathbb{G}_a)$ bất khả quy và chứa $e$. Một tập con bất khả quy nằm trong một thành phần bất khả quy, và theo @thm:lnag-identity-component, thành phần duy nhất chứa $e$ là $G^\circ$. Vậy $u \in G^\circ$, và $G = G^\circ$.
:::

Milne chứng minh nhiều hơn: với một nhóm lũy đơn $U$ trong đặc số $0$, ánh xạ $\exp$ là một đẳng cấu đa tạp từ $\operatorname{Lie}(U)$ lên $U$, và là một đẳng cấu nhóm đại số khi $U$ giao hoán [@milne2015a, Proposition 15.31]. @exr:jdgr-log-unipotent yêu cầu chứng minh một phần của điều này.

::: example ex:jdgr-u3-log (Một nhóm con đóng của $U_3$)
Cho $\operatorname{char} k = 0$ và $u = 1 + aE_{12} + bE_{23} + cE_{13}$. Đặt $N_0 = u - 1$. Khi đó $N_0^2 = abE_{13}$ và $N_0^3 = 0$, nên

$$N = \log u = N_0 - \tfrac{1}{2}N_0^2 = aE_{12} + bE_{23} + \big(c - \tfrac{1}{2}ab\big)E_{13}.$$

Một lần nữa $N^2 = abE_{13}$ và $N^3 = 0$. Vậy

$$\varphi_u(t) = 1 + tN + \tfrac{1}{2}t^2N^2 = 1 + taE_{12} + tbE_{23} + \big(t(c - \tfrac{1}{2}ab) + \tfrac{1}{2}t^2ab\big)E_{13}.$$

Tại $t = 1$ phần tử ở vị trí $(1, 3)$ là $c$, đúng như phải có. Với $a = b = c = 1$, phần tử ở vị trí $(1, 3)$ của $\varphi_u(t)$ là $\frac{1}{2}t + \frac{1}{2}t^2$, và lũy thừa $u^m$ có phần tử $\frac{1}{2}m(m + 1)$ ở vị trí $(1, 3)$ (@fig:jdgr-exp). Khi $ab \neq 0$ đường cong này không phải là một đường thẳng trong $U_3 \cong k^3$, nhưng đường cong vẫn là một nhóm con đóng đẳng cấu với $\mathbb{G}_a$.
:::

::: figure fig:jdgr-exp {fig=a11-jdgr-exp width=0.6}
Nhóm con đóng $\varphi_u(\mathbb{G}_a)$ của @ex:jdgr-u3-log với $a = b = c = 1$, được vẽ theo các phần tử $x_{12} = t$ và $x_{13} = \frac{1}{2}t + \frac{1}{2}t^2$ (phần tử $x_{23}$ bằng $x_{12}$). Các chấm là các lũy thừa $u^m$ với $m = -2, \dots, 2$. Trong đặc số $0$ các lũy thừa $u^m$ với mọi $m \in \mathbb{Z}$ trù mật trong đường cong.
:::

## Đặc số $p$

::: proposition prop:jdgr-char-p-unipotent (Phần tử lũy đơn trong đặc số $p$) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Cho $\operatorname{char} k = p > 0$, và cho $G$ là một nhóm đại số.

1. Một phần tử $g \in G$ lũy đơn khi và chỉ khi $g^{p^r} = e$ với một $r \ge 0$ nào đó. Nếu $G \subseteq \mathrm{GL}_n$ đóng và $g$ lũy đơn, thì $g^{p^r} = e$ với mỗi $r$ có $p^r \ge n$.
2. Cho $\varphi \colon \mathbb{G}_a \to G$ là một đồng cấu. Khi đó $\varphi(t)^p = e$ với mọi $t \in k$. Vậy một phần tử lũy đơn $u$ với $u^p \neq e$ không nằm trong ảnh của một đồng cấu từ $\mathbb{G}_a$.
3. Cho $q$ là một lũy thừa của $p$ và $n \ge 2$. Khi đó $U_n(\mathbb{F}_q)$ là một nhóm con đóng hữu hạn của $\mathrm{GL}_n$ có $q^{n(n-1)/2}$ phần tử. Nhóm con này là một nhóm lũy đơn, và nhóm con này không liên thông.
:::

::: proof
*Phần 1.* Như trước, ta có thể lấy $G \subseteq \mathrm{GL}_n$ đóng. Với $0 < i < p$, số nguyên $\binom{p}{i}$ là một bội của $p$, nên số này bằng $0$ trong $k$. Do đó $(x + y)^p = x^p + y^p$ với các ma trận giao hoán với nhau $x$ và $y$, và bằng quy nạp $(x + y)^{p^r} = x^{p^r} + y^{p^r}$. Cho $g = 1 + N$ lũy đơn, với $N^n = 0$. Khi đó $g^{p^r} = 1 + N^{p^r} = 1$ khi $p^r \ge n$. Ngược lại, nếu $g^{p^r} = 1$, thì $(g - 1)^{p^r} = g^{p^r} - 1 = 0$, nên $g - 1$ lũy linh.

*Phần 2.* Trong $k$ ta có $pt = 0$, nên $\varphi(t)^p = \varphi(pt) = \varphi(0) = e$.

*Phần 3.* Trường $k$ đóng đại số, nên trường này chứa các nghiệm của $x^q - x$, và các nghiệm này tạo thành trường $\mathbb{F}_q$. Các ma trận tam giác đơn vị có các phần tử trong $\mathbb{F}_q$ tạo thành một nhóm con (@prop:syl-unitriangular). Mỗi phần tử trong $n(n - 1)/2$ phần tử phía trên đường chéo nhận $q$ giá trị, nên nhóm này có $q^{n(n-1)/2}$ phần tử. Một tập con hữu hạn của $\mathrm{GL}_n$ là đóng. Các phần tử của nhóm này là các ma trận lũy đơn, nên nhóm này là một nhóm lũy đơn theo @thm:jdgr-jordan, phần 3. Các thành phần bất khả quy của nhóm này là các điểm của nó, và nhóm có nhiều hơn một điểm, nên nhóm không liên thông.
:::

Vậy phần 3 của @prop:jdgr-char-zero-unipotent sai trong đặc số $p$. Ngay cả $\mathbb{G}_a$ cũng có các nhóm con đóng hữu hạn trong đặc số $p$, chẳng hạn tập không điểm $\mathbb{F}_p$ của $t^p - t$. Đa thức này thỏa mãn $(s + t)^p - (s + t) = (s^p - s) + (t^p - t)$, nên tập không điểm của nó là một nhóm con.

::: example ex:jdgr-order-four (Một phần tử cấp $4$)
Cho $\operatorname{char} k = 2$ và $u = 1 + E_{12} + E_{23}$ trong $\mathrm{GL}_3$. Đặt $N = E_{12} + E_{23}$, nên $N^2 = E_{13}$ và $N^3 = 0$. Khi đó $u^2 = 1 + N^2 = 1 + E_{13} \neq 1$, và $u^4 = 1 + N^4 = 1$. Vậy $u$ có cấp $4$. Theo @prop:jdgr-char-p-unipotent, phần 2, $u$ không nằm trong ảnh của một đồng cấu $\mathbb{G}_a \to \mathrm{GL}_3$. Với $\operatorname{char} k \neq 2$, ánh xạ $t \mapsto 1 + tE_{12} + tE_{23} + \frac{1}{2}(t^2 - t)E_{13}$ là một đồng cấu $\mathbb{G}_a \to \mathrm{GL}_3$ như vậy, có giá trị $u$ tại $t = 1$. (Ánh xạ $t \mapsto 1 + tE_{12} + tE_{23} + \frac{1}{2}t^2E_{13}$ của mục mở đầu có giá trị $1 + E_{12} + E_{23} + \frac{1}{2}E_{13}$ tại $t = 1$.) Công thức của đồng cấu này có thừa số $\frac{1}{2}$, và thừa số này không tồn tại trong đặc số $2$.
:::

::: check chk:jdgr-characteristic
1. Cho $\operatorname{char} k = 0$ và $u = 1 + 2E_{12}$. Tìm $\log u$ và đồng cấu $\varphi_u$.
2. Cho $\operatorname{char} k = 3$. Tìm cấp của $u = 1 + E_{12} + E_{23} + E_{34}$ trong $\mathrm{GL}_4$.
3. Cho $\operatorname{char} k = 5$. Chứng minh rằng tập các ma trận $1 + tE_{12}$ với $t \in \mathbb{F}_5$ là một nhóm con đóng của $\mathrm{GL}_2$ không liên thông.
:::
