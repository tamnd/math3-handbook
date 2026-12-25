---
title: "Phủ"
source: content/G7-algebraic-varieties/08-divisors-riemann-roch/09-cdiv-hurwitz.md
source_hash: "18177296"
translator: agent
reviewed_by: ""
---

## Kéo lùi một vi phân

Cho $\varphi : C \to C'$ là một cấu xạ khác hằng giữa các đường cong. Để so sánh hai giống, ta lấy một vi phân trên $C'$, kéo lùi nó về $C$, rồi đếm các không điểm và cực điểm của nó.

Trong mục này $\operatorname{char} k = 0$. Cho $\omega = f \, ds$ là một vi phân hữu tỉ trên $C'$. Ta đặt $\varphi^*\omega = \varphi^*f \cdot d(\varphi^*s)$. Định nghĩa này không phụ thuộc vào $f$ và $s$. Để thấy điều đó, ta xem $k(C')$ như một trường con của $k(C)$. Nếu $s \in k(C')$ khác hằng và $g \in k(C')$ thì $g$ là đại số trên $k(s)$. Đa thức tối tiểu của $g$ cho $dg = h \, ds$ với $h \in k(C')$, và phép tính này là như nhau trên $C'$ và trên $C$.

::: lemma lem:cdiv-pullback-order (Cấp của một kéo lùi) {lean="none: Mathlib has no pullbacks of rational differentials along morphisms of curves, so this formula for the order has no statement there"}
Cho $\operatorname{char} k = 0$, và cho $\varphi : C \to C'$ là một cấu xạ khác hằng giữa các đường cong. Cho $p \in C$, $q = \varphi(p)$, và cho $\omega \ne 0$ là một vi phân hữu tỉ trên $C'$. Khi đó
$$ \operatorname{ord}_p(\varphi^*\omega) = e_p \cdot \operatorname{ord}_q\omega + e_p - 1 . $$ {#eq:cdiv-pullback-order}
:::

::: proof
Cho $s$ là một phần tử đơn trị hóa tại $q$ và $\omega = f \, ds$. Cho $t$ là một phần tử đơn trị hóa tại $p$ và $e = e_p$. Khi đó $\varphi^*s = ct^e + \dots$ với $c \ne 0$, và $d(\varphi^*s) = (ect^{e - 1} + \dots)dt$ theo @lem:cdiv-uniformizer-differential. Vì $e \ne 0$ trong $k$, vi phân này có cấp $e - 1$. Ngoài ra $\operatorname{ord}_p\varphi^*f = e \operatorname{ord}_qf$ theo @eq:cdiv-order-pullback.
:::

::: theorem thm:cdiv-hurwitz (Công thức Hurwitz) {lean="none: Mathlib has no ramification of morphisms of smooth projective curves and no degree of canonical divisors, so the Hurwitz formula has no statement there"}
Cho $\operatorname{char} k = 0$, và cho $\varphi : C \to C'$ là một cấu xạ khác hằng bậc $n$ giữa các đường cong xạ ảnh trơn. Khi đó $\varphi$ chỉ phân nhánh tại hữu hạn điểm, và
$$ 2g(C) - 2 = n \, (2g(C') - 2) + \sum_{p \in C}(e_p - 1) . $$ {#eq:cdiv-hurwitz}
:::

::: proof
Cho $\omega \ne 0$ là một vi phân hữu tỉ trên $C'$. Theo @lem:cdiv-pullback-order
$$ \operatorname{div}(\varphi^*\omega) = \varphi^*(\operatorname{div}\omega) + \sum_{p \in C}(e_p - 1) \, p . $$ {#eq:cdiv-ramification-divisor}
Hai ước của các vi phân có hữu hạn số hạng, nên tổng cuối cũng hữu hạn. Ta lấy bậc. Theo @prop:cdiv-canonical và @cor:cdiv-canonical-degree, vế trái có bậc $2g(C) - 2$, và $\operatorname{div}\omega$ có bậc $2g(C') - 2$. Phép kéo lùi nhân bậc với $n$ (@eq:cdiv-pullback).
:::

Vì $2g(C) - 2$ và $2g(C') - 2$ là các số chẵn, tổng các $e_p - 1$ luôn chẵn.

## Các phủ hai lá của đường thẳng

::: example ex:cdiv-double-covering (Trở lại các đường cong $y^2 = h(x)$)
Cho $h$ có bậc $2m + 1$ hoặc $2m + 2$ và chỉ có nghiệm đơn, và cho $C$ là mô hình trơn của $y^2 = h(x)$. Hàm $x : C \to \mathbb{P}^1$ có bậc $2$. Một thớ có hai điểm với $e_p = 1$, hoặc một điểm với $e_p = 2$. Trên $a \in k$ có một điểm khi và chỉ khi $h(a) = 0$. Theo @ex:cdiv-hyperelliptic-model, có một điểm nằm trên $\infty$ nếu $\deg h = 2m + 1$, và có hai điểm nếu $\deg h = 2m + 2$. Vậy trong cả hai trường hợp có $2m + 2$ điểm rẽ nhánh (@fig:cdiv-hurwitz), và
$$ 2g - 2 = 2 \cdot (-2) + (2m + 2) , \qquad g = m . $$ {#eq:cdiv-double-genus}
Với bậc lẻ, ta đã tìm ra con số này trong Mục 8.5 bằng cách đếm các đơn thức.
:::

::: figure fig:cdiv-hurwitz {fig=g7-cdiv-hurwitz width=0.9}
Các điểm thực của $y^2 = x(x^2 - 1)(x^2 - 4)$ nằm trên đường thẳng. Có sáu thớ chỉ gồm một điểm: các thớ trên năm nghiệm và thớ trên $\infty$. Trên một số khoảng không có điểm thực nào. Trên $k$, mọi thớ khác có đúng hai điểm.
:::

::: example ex:cdiv-fermat-covering (Các đường cong Fermat)
Cho $d \ge 1$ và $C : x^d + y^d + z^d = 0$. Điểm $[0 : 0 : 1]$ không nằm trên $C$, nên $\varphi = [x : y]$ là một cấu xạ tới $\mathbb{P}^1$. Với $[x : y]$ cho trước, phương trình $z^d = -(x^d + y^d)$ có $d$ nghiệm nếu $x^d + y^d \ne 0$. Có $d$ điểm $[x : y]$ với $x^d + y^d = 0$. Trên mỗi điểm đó có một điểm, với $e_p = d$. Vậy $\deg\varphi = d$, và
$$ 2g - 2 = -2d + d(d - 1) = d(d - 3) , \qquad g = \frac{(d - 1)(d - 2)}{2} . $$ {#eq:cdiv-fermat-genus}
Điều này khớp với @thm:cdiv-plane-genus.
:::

Trong ví dụ thứ hai ta tìm ra bậc và chỉ số phân nhánh từ các thớ. Một thớ tổng quát có $n = \deg\varphi$ điểm, vì $\varphi$ chỉ phân nhánh tại hữu hạn điểm. Một thớ chỉ gồm một điểm có $e_p = n$ (@thm:cdiv-degree).

## Đặc số p

Công thức sai trong đặc số $p > 0$ nếu không có thêm điều kiện. Chứng minh chia cho $e_p$, hay chính xác hơn, nó dùng $e_p \ne 0$ trong $k$.

- Với ánh xạ Frobenius $t \mapsto t^p$ trên $\mathbb{P}^1$, mọi điểm đều phân nhánh với $e = p$ (@ex:cdiv-frobenius). Tổng trong công thức không hữu hạn. Lý do là $d(t^p) = 0$.
- Với $\varphi(t) = t^p - t$ trên $\mathbb{P}^1$ ta có $d\varphi = -dt \ne 0$. Tại $a \in k$ hàm $\varphi - \varphi(a) = (t - a)^p - (t - a)$ có cấp $1$. Vậy chỉ có $\infty$ phân nhánh, với $e = p$. Công thức sẽ cho $-2 = -2p + p - 1$, và điều này sai. Ở đây $\varphi^*$ của phần tử đơn trị hóa $u = 1/t$ là $u^p/(1 - u^{p - 1})$. Chuỗi Taylor của nó bắt đầu bằng $u^p + u^{2p - 1} + \dots$, và vi phân có cấp $2p - 2$ chứ không phải $p - 1$.

Nếu mở rộng $k(C)/k(C')$ tách được và không có chỉ số phân nhánh nào chia hết cho $p$ thì cùng chứng minh đó vẫn đúng, một khi đã biết @prop:cdiv-canonical trong đặc số $p$.

::: check chk:cdiv-hurwitz
1. Cho $\varphi : C \to C'$ có bậc $2$, cho $C'$ có giống $1$, và cho $\varphi$ có $4$ điểm phân nhánh, với $\operatorname{char} k = 0$. Giống của $C$ là bao nhiêu?
2. Cho $\operatorname{char} k = 0$. Chứng tỏ rằng một cấu xạ $C \to \mathbb{P}^1$ không có điểm phân nhánh thì có bậc $1$.
3. Kiểm tra công thức cho $t \mapsto t^3 - 3t$ từ @fig:cdiv-fibres.
:::
