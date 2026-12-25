---
title: Hom của các môđun
source: content/A6-modules/06-hom-adjunction/01-hadj-hom.md
source_hash: "c6016ebb"
translator: agent
reviewed_by: ""
---

## Ánh xạ giữa các môđun

Với các $R$-môđun trái $M$ và $N$, $\operatorname{Hom}_R(M, N)$ là tập các đồng cấu $M \to N$ (@def:modh-homomorphism). Với $(f + g)(m) = f(m) + g(m)$, nó là một nhóm abel. Trên một vành giao hoán, nó còn là một $R$-môđun, với $(rf)(m) = rf(m)$ (@prop:modh-hom-module). Trên một vành không giao hoán, $rf$ không nhất thiết $R$-tuyến tính, vì $(rf)(sm) = rsf(m)$ và $s(rf)(m) = srf(m)$ có thể khác nhau. @sec:hadj-adjunction thay vào đó lấy một cấu trúc môđun từ một song môđun.

Các ánh xạ giữa các môđun tác động lên các nhóm này. Một đồng cấu $u: M' \to M$ cho $u^*: \operatorname{Hom}_R(M, N) \to \operatorname{Hom}_R(M', N)$, $h \mapsto hu$, và $v: N \to N'$ cho $v_*: \operatorname{Hom}_R(M, N) \to \operatorname{Hom}_R(M, N')$, $h \mapsto vh$. Cả hai đều cộng tính. Các quy tắc $(uu')^* = u'^* u^*$, $(vv')_* = v_* v'_*$ và $v_* u^* = u^* v_*$ suy ra từ luật kết hợp: chẳng hạn, cả hai vế của quy tắc cuối đều gửi $h$ đến $vhu$.

## Ánh xạ đi ra từ một môđun cyclic

Một đồng cấu đi ra từ $R/I$ được xác định bởi ảnh của $1 + I$, và ảnh này phải bị $I$ triệt tiêu. Với một iđêan trái $I$ và một $R$-môđun trái $N$, đặt
$$ N[I] = \{ n \in N : an = 0 \text{ với mọi } a \in I \} . $$

::: proposition prop:hadj-cyclic-hom (Ánh xạ đi ra từ một môđun cyclic)
1. Cho $I$ là một iđêan trái của $R$ và $N$ là một $R$-môđun trái. Ánh xạ $\operatorname{Hom}_R(R/I, N) \to N[I]$, $f \mapsto f(1 + I)$, là một đẳng cấu nhóm abel.
2. Cho $R$ là một miền iđêan chính, cho $a, b \in R$ khác không và cho $d = \gcd(a, b)$. Khi đó $\operatorname{Hom}_R(R/(a), R/(b)) \cong R/(d)$ như các $R$-môđun. Các đồng cấu là $x + (a) \mapsto c\tfrac{b}{d}x + (b)$ với $c \in R$, và $c$ và $c'$ cho cùng một ánh xạ đúng khi $c \equiv c' \pmod d$.
:::

::: proof
1. Đặt $n = f(1 + I)$. Với $a \in I$, $an = f(a + I) = f(0) = 0$, nên $n \in N[I]$. Ngược lại, với $n \in N[I]$, đặt $f_n(r + I) = rn$. Nếu $r + I = r' + I$ thì $r - r' \in I$ và $(r - r')n = 0$, nên $f_n$ xác định tốt, và nó $R$-tuyến tính. Vì $f(r + I) = rf(1 + I)$ nên các ánh xạ $f \mapsto f(1 + I)$ và $n \mapsto f_n$ là nghịch đảo của nhau. Cả hai đều cộng tính.

2. Ở đây $R$ giao hoán, nên $N[I]$ là một môđun con và ánh xạ của phần 1 là $R$-tuyến tính. Đặt $N = R/(b)$ và $I = (a)$. Viết $a = da'$ và $b = db'$ với $a'$ và $b'$ nguyên tố cùng nhau. Với $x \in R$, $b \mid ax$ đúng khi $b' \mid a'x$, tức là khi $b' \mid x$. Vậy $N[(a)]$ là tập các lớp $cb' + (b)$. Ánh xạ $c \mapsto cb' + (b)$ từ $R$ lên $N[(a)]$ có hạt nhân $\{c : db' \mid cb'\} = (d)$. Theo phần 1, đồng cấu gửi $1 + (a)$ đến $cb' + (b)$ là $x + (a) \mapsto cb'x + (b)$.
:::

::: lean prop:hadj-cyclic-hom
:::

Với $R = \mathbb{Z}$, phần 2 là @prop:modh-hom-cyclic. Với $\mathbb{Z}/4 \to \mathbb{Z}/6$, ta có $d = 2$ và $b/d = 3$, nên hai đồng cấu là $x \mapsto 0$ và $x \mapsto 3x$. @fig:hadj-cyclic vẽ đồng cấu thứ hai. Với $R = k[x]$, phần 2 là công cụ của @sec:hadj-commuting.

::: figure fig:hadj-cyclic {fig=a6-hadj-cyclic width=0.85}
Các đồng cấu $\mathbb{Z}/4 \to \mathbb{Z}/6$. (a) Ánh xạ $x \mapsto 3x$ trên hai mặt đồng hồ: $0$ và $2$ đi đến $0$, còn $1$ và $3$ đi đến $3$. (b) Các ứng viên cho ảnh của $1$: một phần tử $y$ của $\mathbb{Z}/6$ cho một đồng cấu đúng khi $4y = 0$, và chỉ $y = 0$ và $y = 3$ thỏa mãn.
:::

::: example ex:hadj-cyclic (Các nhóm đồng cấu trên các số nguyên)
1. $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/n, \mathbb{Z}) = 0$, vì $\mathbb{Z}$ không có phần tử khác không nào bị $n$ triệt tiêu.
2. $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/n, \mathbb{Q}/\mathbb{Z}) \cong \mathbb{Z}/n$. Các phần tử của $\mathbb{Q}/\mathbb{Z}$ bị $n$ triệt tiêu là các lớp của $0, \tfrac1n, \dots, \tfrac{n-1}{n}$.
3. $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Q}, \mathbb{Z}) = 0$. Cho $f: \mathbb{Q} \to \mathbb{Z}$ là cộng tính. Với mỗi $n \geq 1$, $f(1) = nf(\tfrac1n)$, nên mọi $n$ đều chia hết $f(1)$ và $f(1) = 0$. Khi đó $bf(\tfrac ab) = f(a) = af(1) = 0$, nên $f(\tfrac ab) = 0$.
4. $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}, M) \cong M$ với mỗi nhóm abel $M$ (@prop:modh-hom-from-r).
:::

## Tổng và tích

Một ánh xạ đi ra từ một tổng trực tiếp là một họ ánh xạ, mỗi ánh xạ trên một hạng tử. Một ánh xạ đi vào một tích là một họ các ánh xạ tọa độ. Cho $\iota_i: M_i \to \bigoplus_i M_i$ là các phép nhúng và $\pi_j: \prod_j N_j \to N_j$ là các phép chiếu.

::: proposition prop:hadj-sums-products (Hom, tổng và tích)
Cho $(M_i)_{i \in I}$ và $(N_j)_{j \in J}$ là các họ $R$-môđun trái, và cho $M$ và $N$ là các $R$-môđun trái.

1. $\operatorname{Hom}_R\bigl(\bigoplus_i M_i, N\bigr) \cong \prod_i \operatorname{Hom}_R(M_i, N)$, $f \mapsto (f\iota_i)_i$.
2. $\operatorname{Hom}_R\bigl(M, \prod_j N_j\bigr) \cong \prod_j \operatorname{Hom}_R(M, N_j)$, $f \mapsto (\pi_j f)_j$.
3. Nếu $I$ và $J$ hữu hạn thì $\operatorname{Hom}_R\bigl(\bigoplus_i M_i, \bigoplus_j N_j\bigr)$ là nhóm các ma trận $[f_{ji}]$ với $f_{ji} \in \operatorname{Hom}_R(M_i, N_j)$, và phép hợp thành là tích ma trận.
:::

::: proof
1. Mỗi phần tử của $\bigoplus_i M_i$ là một tổng hữu hạn $\sum_i \iota_i(m_i)$, nên $f$ được xác định bởi các ánh xạ $f\iota_i$. Ngược lại, với các ánh xạ $f_i: M_i \to N$, ánh xạ $f\bigl((m_i)_i\bigr) = \sum_i f_i(m_i)$ là một tổng hữu hạn, nó $R$-tuyến tính, và $f\iota_i = f_i$. Song ánh này cộng tính.

2. Một ánh xạ $f$ vào tích được xác định bởi các tọa độ $\pi_j f$ của nó. Ngược lại, với các ánh xạ $f_j: M \to N_j$, ánh xạ $m \mapsto (f_j(m))_j$ là $R$-tuyến tính với các tọa độ $f_j$.

3. Với $J$ hữu hạn, tổng trực tiếp và tích là cùng một môđun. Theo phần 1 và 2, $f$ được xác định bởi các ánh xạ $f_{ji} = \pi_j f \iota_i$. Với $g$ đi ra từ $\bigoplus_j N_j$, quy tắc $\sum_j \iota_j \pi_j = 1$ cho $\pi_k g f \iota_i = \sum_j (\pi_k g \iota_j)(\pi_j f \iota_i)$.
:::

::: lean prop:hadj-sums-products
:::

Phần 3 cần $J$ hữu hạn. Với $J$ vô hạn, một ánh xạ vào $\bigoplus_j N_j$ có thể có vô hạn tọa độ $\pi_j f$ khác không, nên $\operatorname{Hom}(M, \bigoplus_j N_j)$ có thể lớn hơn $\bigoplus_j \operatorname{Hom}(M, N_j)$. Cho $M = \bigoplus_{n \geq 1} \mathbb{Z}$ và $J = \{1, 2, \dots\}$. Ánh xạ đồng nhất của $M$ nằm trong $\operatorname{Hom}(M, \bigoplus_j \mathbb{Z})$, nhưng mọi tọa độ của nó đều khác không, nên nó không nằm trong $\bigoplus_j \operatorname{Hom}(M, \mathbb{Z})$. Tương tự, phần 1 cho một tích chứ không phải một tổng: $\operatorname{Hom}_{\mathbb{Z}}\bigl(\bigoplus_{n \geq 1} \mathbb{Z}, \mathbb{Z}\bigr) \cong \prod_{n \geq 1} \mathbb{Z}$, là một nhóm không đếm được.

## Nhóm abel hữu hạn

Cho $A = \bigoplus_i \mathbb{Z}/a_i$ và $B = \bigoplus_j \mathbb{Z}/b_j$. Theo @prop:hadj-sums-products và @prop:hadj-cyclic-hom,
$$ \operatorname{Hom}_{\mathbb{Z}}(A, B) \cong \bigoplus_{i, j} \mathbb{Z}/\gcd(a_i, b_j) . $$ {#eq:hadj-hom-groups}
Đây là cùng danh sách các nhóm cyclic như đối với $A \otimes B$ trong @eq:tnsm-groups. Vậy $\operatorname{Hom}(A, B) \cong A \otimes B$ với các nhóm abel hữu hạn, với các nhân tử bất biến của @alg:tnsm-groups. Đẳng cấu này phụ thuộc vào các phân tích đã chọn của $A$ và $B$.

::: algorithm alg:hadj-hom-groups (Hom giữa các nhóm abel hữu hạn) {lean="none: chứng minh cần phần thứ hai của kết quả về Hom giữa các nhóm cyclic, mà Lean chưa có"}
Đầu vào: các nhân tử bất biến $a_1 \mid \dots \mid a_s$ của $A$, với các phần tử sinh $u_i$, và $b_1 \mid \dots \mid b_t$ của $B$, với các phần tử sinh $w_j$. Đầu ra: các nhân tử bất biến của $\operatorname{Hom}(A, B)$, và một phần tử sinh của mỗi hạng tử cyclic của @eq:hadj-hom-groups.

1. với mỗi cặp $(i, j)$: $g_{ij} \gets \gcd(a_i, b_j)$
2. $\varphi_{ij} \gets$ ánh xạ với $u_i \mapsto (b_j/g_{ij})\, w_j$ và $u_k \mapsto 0$ với $k \neq i$
3. $d_1 \mid \dots \mid d_u \gets$ các nhân tử bất biến của $\bigoplus_{i, j} \mathbb{Z}/g_{ij}$, theo các bước 2 đến 7 của @alg:tnsm-groups
4. trả về $d_1, \dots, d_u$ và các ánh xạ $\varphi_{ij}$

Ánh xạ $\varphi_{ij}$ có cấp $g_{ij}$, và cấp của $\operatorname{Hom}(A, B)$ là $\prod_{i, j} g_{ij}$.
:::

Với $A = B = \mathbb{Z}/2 \oplus \mathbb{Z}/4$, các ƯCLN là $2, 2, 2, 4$. Vậy vành $\operatorname{End}(A)$ có $32$ phần tử, và như một nhóm, nó là $(\mathbb{Z}/2)^3 \oplus \mathbb{Z}/4$. Hàm `HomGroups` trong `examples/A6/hom` làm theo thuật toán này, và phép thử `TestHomGroups` kiểm tra các con số này.

::: check chk:hadj-hom
1. Tìm $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/6, \mathbb{Z}/9)$ và liệt kê các ánh xạ của nó.
2. Tìm $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/4 \oplus \mathbb{Z}, \mathbb{Q}/\mathbb{Z})$.
3. Chứng minh rằng $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Q}/\mathbb{Z}, \mathbb{Z}) = 0$.
4. Tìm cấp của $\operatorname{End}_{\mathbb{Z}}(\mathbb{Z}/3 \oplus \mathbb{Z}/9)$.
:::
