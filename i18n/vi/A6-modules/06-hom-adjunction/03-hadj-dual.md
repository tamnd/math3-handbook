---
title: Môđun đối ngẫu
source: content/A6-modules/06-hom-adjunction/03-hadj-dual.md
source_hash: "135a3a69"
translator: agent
reviewed_by: ""
---

## Đối ngẫu của một môđun

Trong mục này $R$ là một vành giao hoán. A2 đã nghiên cứu không gian đối ngẫu $V^* = \operatorname{Hom}(V, F)$ của một không gian vectơ (@def:dual-space). Cùng định nghĩa đó dùng được trên mọi vành giao hoán, nhưng đối ngẫu có thể đánh mất phần lớn môđun.

::: definition def:hadj-dual-module (Môđun đối ngẫu)
Cho $M$ là một môđun trên một vành giao hoán $R$. **Môđun đối ngẫu** của $M$ là $M^* = \operatorname{Hom}_R(M, R)$. Với một đồng cấu $f: M \to N$, ánh xạ đối ngẫu là $f^*: N^* \to M^*$, $\varphi \mapsto \varphi f$.
:::

::: lean def:hadj-dual-module
:::

Trên một trường, $M^*$ là không gian đối ngẫu và $f^*$ là ánh xạ đối ngẫu của A2 (@def:dual-map).

::: example ex:hadj-duals (Các môđun đối ngẫu)
1. $(R^n)^* \cong R^n$. Như trong @def:dual-basis, các dạng $e_i^*$ với $e_i^*(e_j) = \delta_{ij}$ là một cơ sở của $(R^n)^*$, vì một dạng được xác định bởi các giá trị của nó tại $e_1, \dots, e_n$ (@prop:hadj-sums-products).
2. $(\mathbb{Z}/n)^* = \operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/n, \mathbb{Z}) = 0$ (@ex:hadj-cyclic). Tổng quát hơn, cho $R$ là một miền nguyên và $M$ là một môđun xoắn. Với $m \in M$ có $a \neq 0$ sao cho $am = 0$, nên $a\varphi(m) = 0$ và do đó $\varphi(m) = 0$. Vậy $M^* = 0$.
3. $\mathbb{Q}^* = 0$ trên $\mathbb{Z}$ (@ex:hadj-cyclic), mặc dù $\mathbb{Q}$ không có xoắn.
4. Với một nhóm abel hữu hạn sinh $A \cong \mathbb{Z}^r \oplus T$ trong đó $T$ hữu hạn, ta có $A^* \cong (\mathbb{Z}^r)^* \oplus T^* \cong \mathbb{Z}^r$.
5. Trên $R = \mathbb{Z}/6$, môđun $\mathbb{Z}/2$ bị $2$ triệt tiêu, nhưng $(\mathbb{Z}/2)^* \cong \{0, 3\} \cong \mathbb{Z}/2$ (@prop:hadj-cyclic-hom). Mục 2 cần $R$ là một miền nguyên.
:::

## Song đối ngẫu

Mỗi $m \in M$ cho một dạng trên $M^*$, đó là phép lấy giá trị tại $m$. Ánh xạ lấy giá trị là
$$ \mathrm{ev}_M: M \to M^{**}, \qquad \mathrm{ev}_M(m)(\varphi) = \varphi(m) , $$
như trong @def:dual-evaluation-map. Với một không gian vectơ hữu hạn chiều, nó là một đẳng cấu (@thm:dual-double-dual). Trên $\mathbb{Z}$, nó quên phần xoắn.

::: proposition prop:hadj-double-dual (Song đối ngẫu của một môđun)
1. $\mathrm{ev}_M$ là $R$-tuyến tính, và với mỗi đồng cấu $f: M \to N$, ta có $f^{**}\, \mathrm{ev}_M = \mathrm{ev}_N\, f$.
2. Nếu $M$ hữu hạn sinh và xạ ảnh, thì $\mathrm{ev}_M$ là một đẳng cấu.
3. Với một nhóm abel hữu hạn sinh $A$, ánh xạ $\mathrm{ev}_A$ là toàn ánh, và hạt nhân của nó là nhóm con xoắn của $A$.
:::

::: proof
1. $\mathrm{ev}_M(rm)(\varphi) = \varphi(rm) = r\varphi(m)$. Với $\psi \in N^*$,
$$ f^{**}(\mathrm{ev}_M(m))(\psi) = \mathrm{ev}_M(m)(\psi f) = \psi(f(m)) = \mathrm{ev}_N(f(m))(\psi) . $$

2. Với $M = R^n$, ta có $\mathrm{ev}(e_i)(e_j^*) = \delta_{ij}$, nên $\mathrm{ev}$ gửi cơ sở $e_i$ tới cơ sở đối ngẫu của các $e_j^*$, và nó là một đẳng cấu. Bây giờ cho $M$ hữu hạn sinh và xạ ảnh, và cho $F = M \oplus Q \cong R^n$ (@thm:proj-equivalent). Theo phần 1 áp dụng cho các phép nhúng và các phép chiếu, $\mathrm{ev}_F$ là $\mathrm{ev}_M \oplus \mathrm{ev}_Q$ qua $F^{**} \cong M^{**} \oplus Q^{**}$ (@prop:hadj-sums-products). Một ánh xạ $u \oplus v$ là đơn ánh và toàn ánh chỉ khi $u$ và $v$ đều như vậy. Vậy $\mathrm{ev}_M$ là một đẳng cấu.

3. Viết $A = \mathbb{Z}^r \oplus T$ với $T$ hữu hạn (@cor:snf-abelian-groups). Như ở phần 2, $\mathrm{ev}_A = \mathrm{ev}_{\mathbb{Z}^r} \oplus \mathrm{ev}_T$. Ánh xạ thứ nhất là một đẳng cấu, và $T^{**} = 0$ vì $T^* = 0$. Vậy $\mathrm{ev}_A$ là toàn ánh với hạt nhân $T$.
:::

::: lean prop:hadj-double-dual
:::

@fig:hadj-double-dual minh họa phần 3 với $A = \mathbb{Z} \oplus \mathbb{Z}/2$. Quy tắc ở phần 1 nói rằng $\mathrm{ev}$ không phụ thuộc vào các lựa chọn. Một nhóm abel hữu hạn $A$ và đối ngẫu $\operatorname{Hom}(A, \mathbb{Q}/\mathbb{Z})$ của nó đẳng cấu với nhau, nhưng chỉ thông qua một cách chọn các phần tử sinh (@exr:hadj-pontryagin).

::: figure fig:hadj-double-dual {fig=a6-hadj-double-dual width=0.85}
Ánh xạ $\mathrm{ev}: A \to A^{**}$ với $A = \mathbb{Z} \oplus \mathbb{Z}/2$. Các phần tử $(k, t)$ với $-2 \leq k \leq 2$ được xếp thành hai hàng, $t = 0$ và $t = 1$. Ở đây $A^* \cong \mathbb{Z}$ được sinh bởi dạng $(k, t) \mapsto k$, và $A^{**} \cong \mathbb{Z}$. Ánh xạ gửi $(k, 0)$ và $(k, 1)$ tới cùng một điểm $k$, nên hạt nhân của nó là phần xoắn $\{(0, 0), (0, 1)\}$.
:::

## Ánh xạ như tensor

A2 đã viết mỗi ánh xạ tuyến tính $V \to W$ giữa các không gian hữu hạn chiều thành một tensor trong $V^* \otimes W$ (@thm:tp-hom). Với môđun, ánh xạ tương tự vẫn tồn tại, và nó là một đẳng cấu khi $M$ hữu hạn sinh và xạ ảnh.

::: theorem thm:hadj-dual-tensor (Ánh xạ đi ra từ một môđun xạ ảnh là tensor)
Cho $M$ và $N$ là các môđun trên một vành giao hoán $R$. Có đúng một ánh xạ $R$-tuyến tính
$$ \theta: M^* \otimes_R N \to \operatorname{Hom}_R(M, N), \qquad \theta(\varphi \otimes n)(m) = \varphi(m)\, n . $$
Nếu $M$ hữu hạn sinh và xạ ảnh, thì $\theta$ là một đẳng cấu.
:::

::: proof
Ánh xạ $(\varphi, n) \mapsto (m \mapsto \varphi(m)n)$ là $R$-song tuyến tính, nên $\theta$ tồn tại và duy nhất theo @thm:tnsm-universal, và nó là $R$-tuyến tính theo @prop:tnsm-commutative. Với $u: M' \to M$, cả $\theta_{M'}(u^*\varphi \otimes n)$ và $\theta_M(\varphi \otimes n)u$ đều gửi $m'$ tới $\varphi(u(m'))n$.

Với $M = R$, dùng $R^* \cong R$ qua $\varphi \mapsto \varphi(1)$, $R \otimes N \cong N$ (@prop:tnsm-unit) và $\operatorname{Hom}(R, N) \cong N$ qua $h \mapsto h(1)$ (@prop:modh-hom-from-r). Cả $\varphi \otimes n$ và $\theta(\varphi \otimes n)$ đều đi tới $\varphi(1)n$, nên $\theta_R$ là một đẳng cấu.

Với $M = M_1 \oplus M_2$, cả hai vế đều tách thành hai hạng tử, theo @prop:hadj-sums-products và @prop:tnsm-direct-sums. Theo quy tắc cho $u$, áp dụng cho các phép nhúng và các phép chiếu, ta có $\theta_M = \theta_{M_1} \oplus \theta_{M_2}$. Vậy $\theta$ là một đẳng cấu với $M = R^n$. Với $M \oplus Q \cong R^n$, ánh xạ $\theta_{R^n} = \theta_M \oplus \theta_Q$ là một đẳng cấu, nên $\theta_M$ cũng vậy.
:::

::: lean thm:hadj-dual-tensor
:::

Điều kiện trên $M$ là cần thiết. Với $M = N = \mathbb{Z}/2$ trên $\mathbb{Z}$, ta có $M^* = 0$, nên $M^* \otimes N = 0$, nhưng $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}/2) \cong \mathbb{Z}/2$. Với một không gian vectơ vô hạn chiều, ảnh của $\theta$ là tập các ánh xạ có hạng hữu hạn (@exr:hadj-finite-rank). Với $M = N = R^n$, phần tử $\theta(e_j^* \otimes e_i)$ là ma trận đơn vị cơ sở $E_{ij}$, và ánh xạ $\varphi \otimes m \mapsto \varphi(m)$ gửi $E_{ij}$ tới $\delta_{ij}$. Vậy nó là vết, như trong @prop:tp-trace-contraction.

::: check chk:hadj-dual
1. Tìm hạng của $(\mathbb{Z}^2 \oplus \mathbb{Z}/5)^*$, và hạt nhân của $\mathrm{ev}$ cho nhóm này.
2. Viết dạng $\varphi(x, y) = 2x + 3y$ trên $\mathbb{Z}^2$ theo cơ sở đối ngẫu $e_1^*, e_2^*$.
3. Trên $R = \mathbb{Z}/4$, tìm $(\mathbb{Z}/2)^*$.
4. Viết ma trận $\begin{bmatrix} 1 & 2 \\ 0 & 0 \end{bmatrix}$ dưới dạng $\theta(t)$ với một tensor thuần $t \in (\mathbb{Z}^2)^* \otimes \mathbb{Z}^2$.
:::
