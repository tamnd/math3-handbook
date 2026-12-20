---
title: Môđun con và môđun thương
source: content/A4-rings/08-modules/02-modh-submodules.md
source_hash: "c6d225d0"
translator: agent
reviewed_by: ""
---

## Môđun con

::: definition def:modh-submodule (Môđun con)
Một **môđun con** của một $R$-môđun $M$ là một nhóm con $N$ của $(M, +)$ với $rn \in N$ với mọi $r \in R$ và $n \in N$.
:::

::: lean def:modh-submodule
:::

Một môđun con là một môđun với các phép toán của $M$. Như với không gian con và iđêan, một phép kiểm tra làm hết mọi việc.

::: proposition prop:modh-submodule-test (Kiểm tra môđun con)
Một tập con $N$ của một $R$-môđun $M$ là một môđun con khi và chỉ khi $N$ khác rỗng và $rn + n' \in N$ với mọi $r \in R$ và $n, n' \in N$.
:::

::: proof
Một môđun con qua được phép kiểm tra, vì nó chứa $rn$ và đóng với phép cộng. Ngược lại, cho $N$ qua được phép kiểm tra, và lấy $n \in N$. Khi đó $0 = (-1)n + n \in N$, theo @prop:modh-signs. Vậy $-n' = (-1)n' + 0 \in N$, $n + n' = 1n + n' \in N$ và $rn = rn + 0 \in N$ với mọi $n, n' \in N$ và $r \in R$.
:::

::: lean prop:modh-submodule-test
:::

::: example ex:modh-submodules (Môđun con trong các họ)
1. Các môđun con của một không gian vectơ là các không gian con của nó.
2. Các môđun con của một nhóm abel, như một $\mathbb{Z}$-môđun, là các nhóm con của nó. Một nhóm con đóng với các bội, vì $na$ là một tổng của các bản sao của $a$ hoặc của $-a$.
3. Các môđun con của $R$, như một $R$-môđun, là các iđêan của nó.
4. Các môđun con của $V_T$ là các không gian con $W$ của $V$ với $T(W) \subseteq W$, các không gian con $T$-bất biến của A2. Một không gian con đóng với $x$ thì đóng với mọi đa thức theo $x$.
:::

::: proposition prop:modh-kernel-image (Hạt nhân và ảnh)
Cho $\varphi: M \to N$ là một đồng cấu môđun. Hạt nhân $\ker \varphi = \{m \in M : \varphi(m) = 0\}$ của nó là một môđun con của $M$, và ảnh $\operatorname{im} \varphi = \varphi(M)$ của nó là một môđun con của $N$. Ánh xạ $\varphi$ là đơn ánh khi và chỉ khi $\ker \varphi = 0$.
:::

::: proof
Nếu $\varphi(m) = \varphi(m') = 0$, thì $\varphi(rm + m') = r\varphi(m) + \varphi(m') = 0$. Vậy hạt nhân qua được phép kiểm tra môđun con, và nó chứa $0$. Ảnh cũng qua được, vì $r\varphi(m) + \varphi(m') = \varphi(rm + m')$. Khẳng định cuối đúng với mọi đồng cấu nhóm abel (A3, @prop:hom-injective-kernel).
:::

::: lean prop:modh-kernel-image
:::

## Môđun con sinh bởi các phần tử

Cho $m_1, \dots, m_k$ là các phần tử của $M$. Tập các tổ hợp
$$ Rm_1 + \dots + Rm_k = \{ r_1 m_1 + \dots + r_k m_k : r_1, \dots, r_k \in R \} $$
qua được phép kiểm tra môđun con. Nó chứa mỗi $m_i$, và mọi môđun con chứa tất cả chúng đều chứa nó. Nó là môđun con *sinh* bởi $m_1, \dots, m_k$. Môđun $M$ là *hữu hạn sinh* khi $M = Rm_1 + \dots + Rm_k$ với một số phần tử nào đó. Tổng $N + N'$ của hai môđun con là tập mọi $n + n'$, và giao $N \cap N'$ cũng là một môđun con.

::: definition def:modh-cyclic (Môđun cyclic)
Một $R$-môđun $M$ là một **môđun cyclic** khi $M = Rm$ với một phần tử $m$, gọi là một phần tử sinh.
:::

::: lean def:modh-cyclic
:::

Các $\mathbb{Z}$-môđun cyclic là các nhóm cyclic. Các môđun con cyclic của $R$ là các iđêan chính của nó. Với một toán tử $T$, môđun con cyclic của $V_T$ sinh bởi $v$ là không gian con xyclic căng bởi $v, Tv, T^2 v, \dots$ của A2, Chương 7.

@fig:modh-z-module vẽ một môđun con của $\mathbb{Z}^2$. Đó là môđun con $N = \mathbb{Z}(2, 0) + \mathbb{Z}(1, 3)$ sinh bởi hai vectơ. Nó là một lưới điểm, và các tịnh tiến của nó lát kín mặt phẳng.

::: figure fig:modh-z-module {fig=a4-modh-z-module width=0.6}
Môđun con $N$ của $\mathbb{Z}^2$ sinh bởi $(2, 0)$ và $(1, 3)$, vẽ bằng các chấm lớn giữa các điểm của $\mathbb{Z}^2$. Hình bình hành tô đậm với các cạnh $(2, 0)$ và $(1, 3)$ chứa $6$ điểm của $\mathbb{Z}^2$, và các tịnh tiến của nó theo $N$ lát kín mặt phẳng.
:::

## Môđun thương

Cho $N$ là một môđun con của $M$. Vì $(M, +)$ abel, $N$ là một nhóm con chuẩn tắc, và nhóm thương $M/N$ của các lớp kề $m + N$ là một nhóm abel (A3, @def:hom-quotient-group). Hai lớp kề bằng nhau, $m + N = m' + N$, khi và chỉ khi $m - m' \in N$.

::: definition def:modh-quotient (Môđun thương)
Cho $N$ là một môđun con của một $R$-môđun $M$. **Môđun thương** $M/N$ là nhóm thương của các lớp kề $m + N$, với phép nhân $r(m + N) = rm + N$. Ánh xạ $\pi: M \to M/N$, $\pi(m) = m + N$, là ánh xạ thương.
:::

::: lean def:modh-quotient
:::

Phép nhân được xác định tốt: nếu $m + N = m' + N$, thì $rm - rm' = r(m - m') \in N$, nên $rm + N = rm' + N$. Ở đây ta dùng việc $N$ đóng với phép nhân với vô hướng, không chỉ với phép cộng. Các tiên đề môđun đúng trong $M/N$, vì chúng đúng trong $M$. Ánh xạ thương $\pi$ là một đồng cấu toàn ánh với hạt nhân $N$.

Các không gian thương của A2, các nhóm thương của nhóm abel trong A3, và các vành thương $R/I$ như các $R$-môđun đều là các trường hợp của định nghĩa này.

::: example ex:modh-quotient (Một thương của lưới phẳng)
Cho $N = \mathbb{Z}(2, 0) + \mathbb{Z}(1, 3)$ trong $\mathbb{Z}^2$, như trong @fig:modh-z-module. Định nghĩa $\varphi: \mathbb{Z}^2 \to \mathbb{Z}/6$ bởi $\varphi(a, b) = 3a - b$ modulo $6$. Nó là một đồng cấu. Nó là toàn ánh, vì $\varphi(0, -1) = 1$. Hạt nhân của nó là $N$. Thứ nhất, $\varphi(2, 0) = 6 = 0$ và $\varphi(1, 3) = 0$, nên $N \subseteq \ker \varphi$. Thứ hai, cho $3a - b = 6t$. Khi đó $b = 3(a - 2t)$, và
$$ (a, b) = t(2, 0) + (a - 2t)(1, 3) \in N . $$
Vậy $\mathbb{Z}^2 / N$ có sáu phần tử. Các lớp của $(0, 0), (0, 1), \dots, (0, 5)$ phân biệt, vì $\varphi$ biến chúng thành $0, -1, \dots, -5$. Vậy thương là cyclic, sinh bởi lớp của $(0, 1)$, và định lý tiếp theo cho $\mathbb{Z}^2/N \cong \mathbb{Z}/6$. @fig:modh-quotient cho thấy sáu lớp.
:::

::: figure fig:modh-quotient {fig=a4-modh-quotient width=0.6}
Sáu lớp của $\mathbb{Z}^2$ modulo $N = \mathbb{Z}(2, 0) + \mathbb{Z}(1, 3)$. Mỗi điểm của $\mathbb{Z}^2$ mang số $j$ của lớp của nó, lớp của $(0, j)$. Các điểm có $j = 0$ tạo thành $N$.
:::

## Các định lý đẳng cấu

Các định lý đẳng cấu cho nhóm (A3, Chương 3), cho không gian vectơ (A2, Chương 2) và cho vành (Chương 2) có một dạng chung cho môđun.

::: theorem thm:modh-isomorphism-theorems (Các định lý đẳng cấu cho môđun)
Cho $M$ là một $R$-môđun.

1. (Thứ nhất.) Cho $\varphi: M \to N$ là một đồng cấu. Khi đó $\bar\varphi(m + \ker\varphi) = \varphi(m)$ là một đẳng cấu được xác định tốt $M / \ker \varphi \to \operatorname{im} \varphi$.
2. (Thứ hai.) Cho $A$ và $B$ là các môđun con của $M$. Khi đó $A \cap B$ là một môđun con của $A$, và $(A + B)/B \cong A/(A \cap B)$.
3. (Thứ ba.) Cho $N \subseteq L$ là các môđun con của $M$. Khi đó $L/N$ là một môđun con của $M/N$, và $(M/N)/(L/N) \cong M/L$.
4. (Tương ứng.) Cho $N$ là một môđun con của $M$ và $\pi: M \to M/N$ là ánh xạ thương. Khi đó $L \mapsto L/N = \pi(L)$ là một song ánh từ các môđun con $L$ của $M$ chứa $N$ đến các môđun con của $M/N$, với nghịch đảo $L' \mapsto \pi^{-1}(L')$. Nó bảo toàn quan hệ bao hàm.
:::

::: proof
1. Định lý đẳng cấu thứ nhất cho nhóm (A3, @thm:hom-first-isomorphism) nói rằng $\bar\varphi$ là một đẳng cấu nhóm được xác định tốt lên $\operatorname{im}\varphi$. Nó là $R$-tuyến tính: $\bar\varphi(r(m + \ker\varphi)) = \bar\varphi(rm + \ker\varphi) = \varphi(rm) = r\varphi(m)$.
2. Ánh xạ $\psi: A \to (A + B)/B$, $\psi(a) = a + B$, là một đồng cấu. Nó là toàn ánh, vì $(a + b) + B = a + B$. Hạt nhân của nó là $A \cap B$. Áp dụng phần 1 cho $\psi$.
3. Ánh xạ $\psi: M/N \to M/L$, $\psi(m + N) = m + L$, được xác định tốt, vì $N \subseteq L$. Nó là một đồng cấu toàn ánh, và hạt nhân của nó là tập các lớp kề $m + N$ với $m \in L$, tức là $L/N$. Áp dụng phần 1 cho $\psi$.
4. Định lý tương ứng cho nhóm (A3, @thm:hom-correspondence) cho song ánh giữa các nhóm con, và nó bảo toàn quan hệ bao hàm. Nếu $L$ là một môđun con, thì $\pi(L)$ là một môđun con, vì nó là một ảnh. Nếu $L'$ là một môđun con của $M/N$, thì $\pi^{-1}(L')$ là một môđun con: $\pi(rm + m') = r\pi(m) + \pi(m') \in L'$ với $m, m' \in \pi^{-1}(L')$. Vậy song ánh ghép các môđun con với các môđun con.
:::

::: lean thm:modh-isomorphism-theorems
:::

Với $R = \mathbb{Z}$, định lý là trường hợp abel của A3. Với một trường, nó là định lý của A2. Với một iđêan $I$ của $R$ và vành $R/I$, phần 1 cho phần cộng tính và $R$-tuyến tính của định lý đẳng cấu thứ nhất cho vành, và phép nhân được chuyển qua như trong @thm:rquo-first-isomorphism.

::: example ex:modh-correspondence (Môđun con của một nhóm cyclic)
Các môđun con của $\mathbb{Z}/12$ tương ứng với các nhóm con $d\mathbb{Z}$ của $\mathbb{Z}$ chứa $12\mathbb{Z}$, tức là với các ước dương $d$ của $12$. Có sáu môđun con: các môđun con $d\mathbb{Z}/12\mathbb{Z}$ với $d = 1, 2, 3, 4, 6, 12$. Theo định lý thứ ba, $(\mathbb{Z}/12)/(d\mathbb{Z}/12\mathbb{Z}) \cong \mathbb{Z}/d$.
:::

::: check chk:modh-submodules
1. $\{(a, b) \in \mathbb{Z}^2 : a + b \text{ chẵn}\}$ có phải một môđun con của $\mathbb{Z}^2$ không? $\{(a, b) : ab = 0\}$ thì sao?
2. Cho $T(a, b) = (a, 2b)$ trên $\mathbb{R}^2$. Tìm mọi môđun con của $V_T$.
3. Trong @ex:modh-quotient, $(5, 7)$ thuộc lớp $(0, j)$ nào?
:::
