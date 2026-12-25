---
title: Phép liên hợp tensor-Hom
source: content/A6-modules/06-hom-adjunction/04-hadj-adjunction.md
source_hash: "ed99ae86"
translator: agent
reviewed_by: ""
---

## Ánh xạ song tuyến tính như ánh xạ vào các ánh xạ

Cho $\beta: V \times W \to U$ là một ánh xạ song tuyến tính giữa các không gian vectơ. Với mỗi $w$, ánh xạ $\beta(-, w): V \to U$ là tuyến tính, và $w \mapsto \beta(-, w)$ là một ánh xạ tuyến tính $W \to \operatorname{Hom}(V, U)$. Ngược lại, một ánh xạ tuyến tính $g: W \to \operatorname{Hom}(V, U)$ cho ánh xạ song tuyến tính $(v, w) \mapsto g(w)(v)$. Cùng với tính chất phổ dụng của @def:tp-tensor-product, các ánh xạ tuyến tính $V \otimes W \to U$ chính là các ánh xạ tuyến tính $W \to \operatorname{Hom}(V, U)$. Số chiều khớp nhau: cả hai đều là $(\dim V \dim W) \dim U$.

Chẳng hạn, một dạng song tuyến tính $\beta(x, y) = x^{\mathsf T} B y$ trên $k^m \times k^n$ cho ánh xạ $y \mapsto (x \mapsto x^{\mathsf T} B y)$ từ $k^n$ tới $(k^m)^*$. Trong cơ sở đối ngẫu, ma trận của nó là $B$.

Trên $\mathbb{Z}$, quy tắc tương tự vẫn đúng, với toàn bộ hiện tượng xoắn của Chương 5. Lấy $M = \mathbb{Z}/4$, $N = \mathbb{Z}/6$ và $P = \mathbb{Q}/\mathbb{Z}$. Theo @prop:tnsm-cyclic-groups và @ex:hadj-cyclic,
$$ \operatorname{Hom}(\mathbb{Z}/4 \otimes \mathbb{Z}/6, \mathbb{Q}/\mathbb{Z}) \cong \operatorname{Hom}(\mathbb{Z}/2, \mathbb{Q}/\mathbb{Z}) \cong \mathbb{Z}/2 , $$
và theo @prop:hadj-cyclic-hom,
$$ \operatorname{Hom}(\mathbb{Z}/6, \operatorname{Hom}(\mathbb{Z}/4, \mathbb{Q}/\mathbb{Z})) \cong \operatorname{Hom}(\mathbb{Z}/6, \mathbb{Z}/4) \cong \mathbb{Z}/2 . $$
@fig:hadj-currying cho thấy các phần tử khác không tương ứng với nhau như thế nào.

::: figure fig:hadj-currying {fig=a6-hadj-currying width=0.9}
Một ánh xạ song tuyến tính như một ánh xạ vào các ánh xạ. Lưới cho $\beta(a, b) = ab/2$ trong $\mathbb{Q}/\mathbb{Z}$, với $a \in \mathbb{Z}/4$ theo hàng và $b \in \mathbb{Z}/6$ theo cột. Mỗi cột là một đồng cấu $\mathbb{Z}/4 \to \mathbb{Q}/\mathbb{Z}$. Các cột chẵn là ánh xạ không, và các cột lẻ là ánh xạ $a \mapsto a/2$. Vậy $b \mapsto \beta(-, b)$ là đồng cấu khác không $\mathbb{Z}/6 \to \operatorname{Hom}(\mathbb{Z}/4, \mathbb{Q}/\mathbb{Z})$.
:::

## Phép liên hợp

Với một vành không giao hoán, $\operatorname{Hom}$ cần một song môđun để trở thành một môđun. Cho $M$ là một $(S, R)$-song môđun (@def:lmod-bimodule). Khi đó $M \otimes_R N$ là một $S$-môđun trái với mỗi $R$-môđun trái $N$ (@prop:tnsm-bimodule).

::: theorem thm:hadj-adjunction (Phép liên hợp tensor-Hom)
Cho $R$ và $S$ là các vành, $M$ là một $(S, R)$-song môđun, $N$ là một $R$-môđun trái và $P$ là một $S$-môđun trái.

1. $\operatorname{Hom}_S(M, P)$ là một $R$-môđun trái với $(rg)(m) = g(mr)$.
2. Ánh xạ
$$ \Phi: \operatorname{Hom}_S(M \otimes_R N, P) \to \operatorname{Hom}_R(N, \operatorname{Hom}_S(M, P)), \qquad \Phi(f)(n)(m) = f(m \otimes n) , $$
là một đẳng cấu giữa các nhóm abel. Nghịch đảo của nó gửi $g$ tới ánh xạ với $m \otimes n \mapsto g(n)(m)$.
3. Với $u: N' \to N$ và $v: P \to P'$, ta có $\Phi\bigl(v f (1 \otimes u)\bigr) = v_* \Phi(f) u$.
:::

::: proof
1. Ánh xạ $rg$ là $S$-tuyến tính, vì $g(smr) = sg(mr)$. Nó cộng tính theo $r$ và theo $g$, và $(r(r'g))(m) = (r'g)(mr) = g(mrr') = ((rr')g)(m)$. Các tiên đề môđun còn lại được kiểm tra tương tự.

2. Cho $f \in \operatorname{Hom}_S(M \otimes_R N, P)$. Ánh xạ $\Phi(f)(n)$ là $S$-tuyến tính, vì $f$ là $S$-tuyến tính và $s(m \otimes n) = sm \otimes n$. Ánh xạ $\Phi(f)$ là $R$-tuyến tính, vì
$$ \Phi(f)(rn)(m) = f(m \otimes rn) = f(mr \otimes n) = \Phi(f)(n)(mr) = \bigl(r\, \Phi(f)(n)\bigr)(m) . $$
Ngược lại, cho $g \in \operatorname{Hom}_R(N, \operatorname{Hom}_S(M, P))$ và $\beta(m, n) = g(n)(m)$. Khi đó $\beta$ cộng tính theo từng biến, và
$$ \beta(mr, n) = g(n)(mr) = (rg(n))(m) = g(rn)(m) = \beta(m, rn) . $$
Vậy $\beta$ là cân bằng (@def:tnsm-balanced-map), và @thm:tnsm-universal cho một ánh xạ cộng tính $\Psi(g)$ với $\Psi(g)(m \otimes n) = g(n)(m)$. Nó là $S$-tuyến tính, vì $\Psi(g)(sm \otimes n) = g(n)(sm) = s\, g(n)(m)$ và các tensor thuần sinh ra $M \otimes_R N$. Bây giờ $\Phi(\Psi(g)) = g$ theo các định nghĩa, và $\Psi(\Phi(f))$ trùng với $f$ trên các tensor thuần, nên nó bằng $f$. Cuối cùng, $\Phi$ là cộng tính.

3. Cả hai vế đều gửi $n' \in N'$ tới ánh xạ $m \mapsto v\bigl(f(m \otimes u(n'))\bigr)$.
:::

::: lean thm:hadj-adjunction
:::

Đẳng cấu $\Phi$ là **phép liên hợp tensor-Hom**. Phần 3 nói rằng $\Phi$ tương thích với các ánh xạ theo $N$ và theo $P$. @sec:hadj-functors dùng điều này để so sánh các dãy khớp. Khi $R$ giao hoán và $S = R$, mỗi $R$-môđun $M$ là một $(R, R)$-song môđun với $mr = rm$. Khi đó định lý trở thành
$$ \operatorname{Hom}_R(M \otimes_R N, P) \cong \operatorname{Hom}_R(N, \operatorname{Hom}_R(M, P)) , $$
và cả hai vế đều là các ánh xạ $R$-song tuyến tính $M \times N \to P$. Ở đây $\Phi$ là một đẳng cấu giữa các $R$-môđun.

::: example ex:hadj-cyclic-adjunction (Các nhóm cyclic)
Với $m, n, k \geq 1$, định lý, @prop:tnsm-cyclic-groups và @prop:hadj-cyclic-hom cho
$$ \operatorname{Hom}(\mathbb{Z}/m \otimes \mathbb{Z}/n, \mathbb{Z}/k) \cong \operatorname{Hom}(\mathbb{Z}/\gcd(m, n), \mathbb{Z}/k) \cong \mathbb{Z}/\gcd(m, n, k) , $$
$$ \operatorname{Hom}(\mathbb{Z}/n, \operatorname{Hom}(\mathbb{Z}/m, \mathbb{Z}/k)) \cong \operatorname{Hom}(\mathbb{Z}/n, \mathbb{Z}/\gcd(m, k)) \cong \mathbb{Z}/\gcd(m, n, k) . $$
Hai phép tính cho cùng kết quả, đúng như định lý nói. Phép thử `TestAdjunction` của `examples/A6/hom` kiểm tra các cấp với mọi $m, n, k \leq 12$.
:::

Phép liên hợp cũng tìm được các nhóm ánh xạ đi ra từ một tích tensor mà không cần đến tích tensor đó. Với mỗi nhóm abel $N$, ta có $\operatorname{Hom}(\mathbb{Q} \otimes N, \mathbb{Z}) \cong \operatorname{Hom}(N, \operatorname{Hom}(\mathbb{Q}, \mathbb{Z})) = 0$, vì $\operatorname{Hom}(\mathbb{Q}, \mathbb{Z}) = 0$ (@ex:hadj-cyclic).

::: check chk:hadj-adjunction
1. Dùng @ex:hadj-cyclic-adjunction để tìm $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/6 \otimes \mathbb{Z}/10, \mathbb{Z}/4)$.
2. Cho $\beta(x, y) = x_1 y_2 - x_2 y_1$ trên $\mathbb{Z}^2 \times \mathbb{Z}^2$. Tìm ma trận của $\Phi(\beta): \mathbb{Z}^2 \to (\mathbb{Z}^2)^*$ trong cơ sở $e_1^*, e_2^*$.
3. Với các nhóm abel $N$ và $P$ và $n \geq 1$, chứng minh rằng $\operatorname{Hom}(\mathbb{Z}/n \otimes N, P) \cong \operatorname{Hom}(N, P[n])$, với $P[n] = \{y \in P : ny = 0\}$.
:::
