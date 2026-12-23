---
title: "Định lý Riemann-Roch"
source: content/G7-algebraic-varieties/08-divisors-riemann-roch/07-cdiv-riemann-roch.md
source_hash: "b32e6c33"
translator: agent
reviewed_by: ""
---

## Định lý

::: theorem thm:cdiv-riemann-roch (Định lý Riemann-Roch) {lean="none: Mathlib has no Riemann-Roch theorem for curves, which needs the duality of repartitions that is not there either"}
Cho $C$ là một đường cong xạ ảnh trơn có giống $g$, và cho $K$ là một ước chính tắc. Với mọi ước $D$ trên $C$
$$ l(D) - l(K - D) = \deg D + 1 - g . $$ {#eq:cdiv-riemann-roch}
:::

::: proof
Theo định nghĩa của chỉ số đặc biệt, điều cần chứng minh là $i(D) = l(K - D)$. Cho $K = \operatorname{div}\omega$. Theo @prop:cdiv-dual mỗi phần tử của $\Omega$ là $f\omega$ với đúng một $f \in k(C)$. Với $f \ne 0$ ta có
$$ f\omega \in \Omega(D) \iff D \le \operatorname{div}(f\omega) = \operatorname{div} f + K \iff f \in L(K - D) . $$ {#eq:cdiv-serre-duality}
Vậy $f \mapsto f\omega$ là một đẳng cấu $L(K - D) \to \Omega(D)$, và $l(K - D) = \dim_k\Omega(D) = i(D)$ theo @eq:cdiv-omega-dimension.
:::

Đây là **định lý Riemann-Roch cho đường cong**. Số $i(D)$ vốn là số chiều của một không gian các điều kiện trên các phần chính. Bây giờ nó là số chiều của một không gian các hàm trên cùng đường cong đó. Đẳng thức có tính đối xứng: nếu ta thay $D$ bởi $K - D$ thì cả hai vế đổi dấu.

::: corollary cor:cdiv-canonical-degree (Bậc của $K$, và cận chính xác) {lean="none: Mathlib has no Riemann-Roch theorem for curves, so the degree of the canonical divisor has no statement there"}
1. Ta có $l(K) = g$ và $\deg K = 2g - 2$.
2. Nếu $\deg D \ge 2g - 1$ thì $l(D) = \deg D + 1 - g$.
:::

::: proof
1. Với $D = 0$ định lý cho $1 - l(K) = 1 - g$. Với $D = K$ nó cho $l(K) - 1 = \deg K + 1 - g$, nên $\deg K = 2g - 2$.
2. Ở đây $\deg(K - D) < 0$, nên $l(K - D) = 0$.
:::

Cận $2g - 1$ không thể cải thiện, vì $l(K) = g$ lớn hơn $\deg K + 1 - g = g - 1$. Có ba khoảng của bậc (@fig:cdiv-duality). Trong khoảng ở giữa, $0 \le \deg D \le 2g - 2$, số $l(D)$ có thể phụ thuộc vào $D$ chứ không chỉ vào bậc của nó.

::: figure fig:cdiv-duality {fig=g7-cdiv-duality width=0.95}
Trục bậc với giống $g = 4$. Ánh xạ $D \mapsto K - D$ là phép đối xứng qua $g - 1$. Nó đổi chỗ khoảng $\deg D < 0$, nơi $l(D) = 0$, với khoảng $\deg D > 2g - 2$, nơi $l(K - D) = 0$.
:::

::: lemma lem:cdiv-canonical-test (Một phép thử cho ước chính tắc) {lean="none: Mathlib has no Riemann-Roch theorem for curves, so this test for canonical divisors has no statement there"}
Một ước $D$ với $\deg D = 2g - 2$ và $l(D) \ge g$ là một ước chính tắc.
:::

::: proof
Theo định lý, $l(K - D) = l(D) - (2g - 2) - 1 + g \ge 1$. Vậy có một hàm khác không $f$ với $\operatorname{div} f + K - D \ge 0$. Ước hữu hiệu này có bậc $0$, nên nó là $0$, và $D = K + \operatorname{div} f$. Nếu $K = \operatorname{div}\omega$ thì $D = \operatorname{div}(f\omega)$.
:::

::: example ex:cdiv-hyperelliptic-canonical (Lớp chính tắc của $y^2 = h(x)$)
Cho $\operatorname{char} k \ne 2$, $\deg h = 2m + 1$, đa thức này chỉ có nghiệm đơn, và $m \ge 1$. Giống là $m$. Không gian $L((2m - 2)O)$ có cơ sở $1, x, \dots, x^{m - 1}$, vì hàm $y$ có cấp cực điểm lớn hơn là $2m + 1$. Vậy số chiều của nó là $m$, và $K = (2m - 2)O$ là một ước chính tắc. Với $m = 1$ ta có $K = 0$. Với $m \ge 2$ ánh xạ $\varphi_K = [1 : x : \dots : x^{m - 1}]$ gửi $(x, y)$ và $(x, -y)$ tới cùng một điểm. Nó không phải là phép nhúng.
:::

## Ánh xạ từ các ước có bậc lớn

::: proposition prop:cdiv-large-degree (Điểm cơ sở và phép nhúng) {lean="none: Mathlib has no Riemann-Roch theorem and no maps phi_D of curves to projective space, so this statement is not there"}
Cho $D$ là một ước trên một đường cong có giống $g$.

1. Nếu $\deg D \ge 2g$ thì $|D|$ không có điểm cơ sở.
2. Nếu $\deg D \ge 2g + 1$ thì $\varphi_D$ là một đẳng cấu từ $C$ lên một đường cong xạ ảnh trơn trong $\mathbb{P}^r$ với $r = \deg D - g$, và các thiết diện siêu phẳng của đường cong đó có bậc $\deg D$.
:::

::: proof
1. Các bậc của $D$ và $D - p$ ít nhất là $2g - 1$. Vậy $l(D - p) = l(D) - 1$ theo @cor:cdiv-canonical-degree.
2. Bậc của $D - p - q$ ít nhất là $2g - 1$. Vậy $l(D - p - q) = l(D) - 2$ với mọi $p$ và $q$, và ta áp dụng @prop:cdiv-embedding. Ở đây $r = l(D) - 1 = \deg D - g$.
:::

Vậy mọi đường cong xạ ảnh trơn có giống $g$ đẳng cấu với một đường cong bậc $2g + 1$ trong $\mathbb{P}^{g + 1}$. Với giống $0$ đó là một đường thẳng trong $\mathbb{P}^1$. Với giống $1$ đó là một đường bậc ba trong mặt phẳng.

::: corollary cor:cdiv-affine (Bỏ đi một điểm thì đường cong là afin) {lean="none: Mathlib has no Riemann-Roch theorem and no affine varieties among quasi-projective ones, so this corollary has no statement there"}
Cho $p \in C$. Khi đó $C \setminus \{ p \}$ là một đa tạp afin.
:::

::: proof
Đặt $n = 2g + 1$. Ước $np$ là một thiết diện siêu phẳng của $C \subseteq \mathbb{P}^r$ trong phép nhúng $\varphi_{np}$, vì $np \in |np|$. Vậy $C \setminus \{ p \}$ là một tập con đóng của phần bù của một siêu phẳng, và phần bù đó là $\mathbb{A}^r$.
:::

## Giống không và giống một

::: proposition prop:cdiv-low-genus (Các đường cong có giống thấp) {lean="none: Mathlib has no Riemann-Roch theorem for curves, so the curves of genus 0 and 1 have no statement there"}
Cho $C$ là một đường cong xạ ảnh trơn có giống $g$.

1. Ta có $g = 0$ khi và chỉ khi $C \cong \mathbb{P}^1$.
2. Nếu $g = 1$ thì $C$ đẳng cấu với một đường bậc ba phẳng trơn, và $K = 0$ là một ước chính tắc.
:::

::: proof
1. Đường thẳng có giống $0$ (@ex:cdiv-genus). Cho $g = 0$ và $p \in C$. Khi đó $l(p) = 2$ theo @cor:cdiv-canonical-degree, nên có một hàm $f \in L(p)$ khác hằng. Nó có một cực điểm đơn, và $C \cong \mathbb{P}^1$ theo @cor:cdiv-one-pole.
2. Ước $0$ có bậc $2g - 2 = 0$ và $l(0) = 1 = g$. Vậy nó chính tắc (@lem:cdiv-canonical-test). Cho $D = 3p$ với một điểm $p$. Vì $3 = 2g + 1$, ánh xạ $\varphi_D$ nhúng $C$ thành một đường cong trơn $C' \subseteq \mathbb{P}^2$ có các thiết diện đường thẳng bậc $3$. Iđêan nguyên tố $I(C')$ khác $0$, nên nó chứa một dạng bất khả quy $F$. Tập $V(F)$ bất khả quy và có số chiều $1$ (@thm:vdim-hypersurface), và nó chứa $C'$. Vậy $C' = V(F)$. Theo @prop:tspc-smooth-form, $F$ là một dạng trơn. Các thiết diện đường thẳng của nó có bậc $\deg F$ (@thm:bzt-bezout), nên $\deg F = 3$.
:::

Với giống $1$ có vô hạn lớp các đường bậc ba trơn. Ngược lại, mọi đường bậc ba phẳng trơn có giống $1$ (@thm:cdiv-plane-genus). Trên một đường cong có giống $1$ với một điểm $O$ đã chọn, các điểm tương ứng với các lớp bậc $0$ qua $p \mapsto p - O$ (@exr:cdiv-cubic-classes). Vậy các điểm lập thành một nhóm.

| Giống | $\deg K$ | Một mô hình |
| --- | --- | --- |
| $0$ | $-2$ | đường thẳng |
| $1$ | $0$ | một đường bậc ba phẳng trơn, nhúng bởi $3p$ |
| $2$ | $2$ | một đường cong bậc $5$ trong $\mathbb{P}^3$, nhúng bởi $5p$ |
| $3$ | $4$ | một đường cong bậc $7$ trong $\mathbb{P}^4$, nhúng bởi $7p$ |

Các mô hình trong bảng không phải lúc nào cũng là đơn giản nhất. Mục tiếp theo cho thấy một đường bậc bốn phẳng trơn có giống $3$. Một đường cong có giống $2$ không có mô hình phẳng trơn, nhưng nó có một ánh xạ bậc $2$ đến đường thẳng (@exr:cdiv-genus-two).

::: check chk:cdiv-riemann-roch
1. Cho $C$ có giống $3$ và $\deg D = 4$. Số $l(D)$ có thể nhận những giá trị nào, và với $D$ nào nó lớn nhất?
2. Cho $C$ có giống $2$ và $p \in C$. Chứng minh rằng $l(2p) = 2$ khi và chỉ khi $2p$ là một ước chính tắc.
3. Cho $C$ có giống $1$. Tìm $l(D)$ với mọi ước $D$ trên $C$.
:::
