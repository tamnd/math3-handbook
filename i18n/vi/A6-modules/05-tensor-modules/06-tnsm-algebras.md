---
title: Tích tensor của các đại số
source: content/A6-modules/05-tensor-modules/06-tnsm-algebras.md
source_hash: "bdf38368"
translator: agent
reviewed_by: ""
---

## Đại số trên một vành giao hoán

::: definition def:tnsm-algebra (Đại số trên một vành giao hoán)
Cho $R$ là một vành giao hoán. Một **đại số trên một vành** $R$, hay một **$R$-đại số**, là một vành $A$ cùng một đồng cấu vành $\iota : R \to A$ có ảnh nằm trong tâm của $A$: $\iota(r)a = a\iota(r)$ với mọi $r \in R$ và $a \in A$. Một đồng cấu $R$-đại số $A \to B$ là một đồng cấu vành $f$ với $f(\iota_A(r)) = \iota_B(r)$ với mọi $r$.
:::

::: lean def:tnsm-algebra
:::

Một $R$-đại số $A$ là một $R$-môđun với $ra = \iota(r)a$, có phép nhân $R$-song tuyến tính, vì $\iota(r)$ nằm trong tâm. Ngược lại, một $R$-môđun có một phép nhân song tuyến tính kết hợp và một phần tử đơn vị $1$ là một $R$-đại số, với $\iota(r) = r1$.

Các ví dụ là $\mathbb{C}$ trên $\mathbb{R}$, $R[x]$, $M_n(R)$ với $\iota(r) = rI$, và đại số nhóm $k[G]$ của @def:lmod-group-algebra. Một đồng cấu $\varphi : R \to S$ giữa các vành giao hoán làm cho $S$ thành một $R$-đại số.

## Phép nhân trên một tích tensor

::: theorem thm:tnsm-algebra (Tích tensor của hai đại số)
Cho $A$ và $B$ là các đại số trên một vành giao hoán $R$.

1. Có đúng một phép nhân $R$-song tuyến tính trên $A \otimes_R B$ với
$$ (a \otimes b)(a' \otimes b') = aa' \otimes bb' . $$ {#eq:tnsm-algebra-product}
Với phép nhân này, $A \otimes_R B$ là một $R$-đại số với phần tử đơn vị $1 \otimes 1$. Đây là **tích tensor của các đại số** $A$ và $B$.
2. Các ánh xạ $A \to A \otimes_R B$, $a \mapsto a \otimes 1$, và $B \to A \otimes_R B$, $b \mapsto 1 \otimes b$, là các đồng cấu $R$-đại số, và ảnh của chúng giao hoán với nhau. Nếu $A$ và $B$ giao hoán thì $A \otimes_R B$ cũng giao hoán.
3. Cho $A$, $B$ và $C$ giao hoán, và cho $f : A \to C$ và $g : B \to C$ là các đồng cấu $R$-đại số. Có đúng một đồng cấu $R$-đại số $h : A \otimes_R B \to C$ với $h(a \otimes b) = f(a)g(b)$.
:::

::: proof
1. Với $a'$ và $b'$ cố định, ánh xạ song tuyến tính $(a, b) \mapsto aa' \otimes bb'$ cho một ánh xạ $R$-tuyến tính $\mu_{a', b'}$ của $A \otimes_R B$ (@thm:tnsm-universal). Ánh xạ $(a', b') \mapsto \mu_{a', b'}$ cũng $R$-song tuyến tính, nên cho một ánh xạ $R$-tuyến tính $w' \mapsto \mu_{w'}$. Đặt $ww' = \mu_{w'}(w)$. Phép nhân này $R$-song tuyến tính, thỏa @eq:tnsm-algebra-product, và là duy nhất, vì các tensor thuần sinh ra $A \otimes_R B$.

Cả $(ww')w''$ lẫn $w(w'w'')$ đều cộng tính theo từng biến và bằng $aa'a'' \otimes bb'b''$ trên các tensor thuần, nên phép nhân có tính kết hợp. Tương tự, $1 \otimes 1$ là một phần tử đơn vị, và tính song tuyến tính cho các luật phân phối.

2. Các ánh xạ $a \mapsto a \otimes 1$ và $b \mapsto 1 \otimes b$ bảo toàn phép cộng và phép nhân, và biến $\iota(r)$ thành $r(1 \otimes 1)$. Ảnh của chúng giao hoán với nhau, vì $(a \otimes 1)(1 \otimes b) = a \otimes b = (1 \otimes b)(a \otimes 1)$. Với $A$ và $B$ giao hoán, $ww'$ và $w'w$ song tuyến tính và trùng nhau trên các tensor thuần, nên chúng bằng nhau.

3. Ánh xạ $(a, b) \mapsto f(a)g(b)$ là $R$-song tuyến tính, nên @thm:tnsm-universal cho một ánh xạ $R$-tuyến tính $h$ với $h(a \otimes b) = f(a)g(b)$. Vì $C$ giao hoán,
$$ h\bigl((a \otimes b)(a' \otimes b')\bigr) = f(aa')g(bb') = f(a)g(b) \cdot f(a')g(b') = h(a \otimes b)\,h(a' \otimes b') . $$
Theo tính song tuyến tính, $h(ww') = h(w)h(w')$ ở mọi nơi, và $h(1 \otimes 1) = 1$. Mọi $h$ như vậy đều thỏa $h(a \otimes b) = h(a \otimes 1)h(1 \otimes b) = f(a)g(b)$, nên $h$ là duy nhất.
:::

::: lean thm:tnsm-algebra
:::

Phép đổi vành cơ sở $S \otimes_R A$ của một $R$-đại số $A$ là một $S$-đại số, như với $\mathbb{Z}[i]/(p)$ trong @ex:tnsm-gaussian-mod-p.

::: example ex:tnsm-polynomials (Hai vành đa thức)
Với một trường $k$, phần 3, áp dụng cho các phép nhúng $k[x]$ và $k[y]$ vào $k[x, y]$, cho $h(x^i \otimes y^j) = x^i y^j$. Theo @prop:tnsm-direct-sums, các $x^i \otimes y^j$ lập thành một cơ sở của $k[x] \otimes_k k[y]$, và $h$ biến chúng thành cơ sở đơn thức của $k[x, y]$. Vậy
$$ k[x] \otimes_k k[y] \cong k[x, y] . $$
Cùng lập luận đó cho $A \otimes_R R[y] \cong A[y]$ với mọi $R$-đại số giao hoán $A$.
:::

## Đại số ma trận

Phần 3 cần các đại số giao hoán, nên ở đây tích Kronecker của A2 (@def:tp-kronecker) cho ánh xạ cần tìm.

::: proposition prop:tnsm-matrix-algebras (Đại số ma trận)
Cho $k$ là một trường. Ánh xạ $\kappa : M_m(k) \otimes_k M_n(k) \to M_{mn}(k)$ với $\kappa(A \otimes B) = A \otimes B$, tích Kronecker, là một đẳng cấu $k$-đại số.
:::

::: proof
Tích Kronecker song tuyến tính theo $(A, B)$, nên $\kappa$ tồn tại theo @thm:tnsm-universal. Quy tắc 1 của @prop:tp-kronecker-rules cho
$$ \kappa\bigl((A \otimes B)(C \otimes D)\bigr) = \kappa(AC \otimes BD) = AC \otimes BD = (A \otimes B)(C \otimes D) , $$
nên $\kappa$ bảo toàn phép nhân theo tính song tuyến tính, và $\kappa(I_m \otimes I_n) = I_{mn}$. Theo @def:tp-kronecker, $\kappa(E_{ij} \otimes E_{kl})$ là ma trận đơn vị cơ sở ở hàng $(i - 1)n + k$ và cột $(j - 1)n + l$. Cách này cho mỗi ma trận đơn vị cơ sở của $M_{mn}(k)$ đúng một lần, nên $\kappa$ biến cơ sở $E_{ij} \otimes E_{kl}$ của miền nguồn (@thm:tnsm-free) thành một cơ sở.
:::

::: lean prop:tnsm-matrix-algebras
:::

Chẳng hạn, $(E_{12} \otimes E_{21})(E_{21} \otimes E_{11}) = E_{11} \otimes E_{21}$. Trong @fig:tnsm-kronecker, đẳng thức này đọc là $E_{23}E_{31} = E_{21}$ trong $M_4(k)$.

::: figure fig:tnsm-kronecker {fig=a6-tnsm-kronecker width=0.8}
Đẳng cấu $M_2(k) \otimes M_2(k) \cong M_4(k)$ trên các ma trận đơn vị cơ sở. Ô ở hàng $r$ và cột $c$ của một ma trận $4 \times 4$ là ảnh của nhãn ghi trong ô đó. Khối ở vị trí $(i, j)$, với sắc màu riêng, chứa bốn tensor $E_{ij} \otimes E_{kl}$.
:::

## Hai bản sao của số phức

Tích tensor của hai trường không nhất thiết là một trường.

::: proposition prop:tnsm-cc (Đại số $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C}$)
Ánh xạ $\psi : \mathbb{C} \otimes_{\mathbb{R}} \mathbb{C} \to \mathbb{C} \times \mathbb{C}$ với $\psi(z \otimes w) = (zw, z\bar w)$ là một đẳng cấu $\mathbb{R}$-đại số. Các phần tử
$$ e_1 = \tfrac{1}{2}(1 \otimes 1 - i \otimes i), \qquad e_2 = \tfrac{1}{2}(1 \otimes 1 + i \otimes i) $$
là các phần tử lũy đẳng với $e_1 + e_2 = 1 \otimes 1$ và $e_1e_2 = 0$, và $\psi(e_1) = (1, 0)$, $\psi(e_2) = (0, 1)$.
:::

::: proof
Các ánh xạ $f(z) = (z, z)$ và $g(w) = (w, \bar w)$ là các đồng cấu $\mathbb{R}$-đại số, nên phần 3 của @thm:tnsm-algebra làm cho $\psi(z \otimes w) = f(z)g(w)$ là một đồng cấu. Trên cơ sở thực, nó cho
$$ \psi(1 \otimes 1) = (1, 1), \quad \psi(1 \otimes i) = (i, -i), \quad \psi(i \otimes 1) = (i, i), \quad \psi(i \otimes i) = (-1, 1) . $$
Một nửa hiệu và một nửa tổng của giá trị đầu và giá trị cuối cho $\psi(e_1) = (1, 0)$ và $\psi(e_2) = (0, 1)$. Tương tự, hai giá trị ở giữa cho $(i, 0)$ và $(0, i)$. Vậy $\psi$ là toàn ánh, do đó là một đẳng cấu, vì cả hai vế đều có số chiều $4$ trên $\mathbb{R}$. Khi đó $e_1$ và $e_2$ có các tính chất đã nêu, vì ảnh của chúng có các tính chất đó.
:::

::: lean prop:tnsm-cc
:::

@fig:tnsm-cc cho thấy hai tọa độ của $\psi$. Vì $\psi$ là một đẳng cấu vành lên $\mathbb{C} \times \mathbb{C}$ nên $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C}$ có ước của không: $(i \otimes 1 - 1 \otimes i)(i \otimes 1 + 1 \otimes i) = -1 \otimes 1 + 1 \otimes 1 = 0$.

::: figure fig:tnsm-cc {fig=a6-tnsm-cc width=0.9}
Các tọa độ của $\psi(z \otimes w) = (zw, z\bar w)$ cho bốn tensor cơ sở và hai phần tử lũy đẳng. (a) Tọa độ thứ nhất $zw$. (b) Tọa độ thứ hai $z\bar w$. Các tensor $1 \otimes 1$ và $i \otimes i$ trùng nhau ở (b) và đối nhau ở (a), nên một nửa hiệu của chúng là $e_1$, bằng $1$ ở (a) và $0$ ở (b). Một nửa tổng của chúng là $e_2$.
:::

::: check chk:tnsm-algebras
1. Hãy chứng minh rằng $\mathbb{Q} \otimes_{\mathbb{Z}} \mathbb{Z}[x] \cong \mathbb{Q}[x]$ như các vành.
2. Ma trận đơn vị cơ sở nào của $M_4(k)$ là $\kappa(E_{21} \otimes E_{12})$?
3. Hãy tính $\psi(i \otimes 1 - 1 \otimes i)$ và $\psi(i \otimes 1 + 1 \otimes i)$, và kiểm tra rằng tích của chúng bằng $0$.
:::
