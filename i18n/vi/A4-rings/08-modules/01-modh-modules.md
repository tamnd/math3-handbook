---
title: Môđun
source: content/A4-rings/08-modules/01-modh-modules.md
source_hash: "ca0ed92a"
translator: agent
reviewed_by: ""
---

Trong chương này $R$ là một vành giao hoán có $1$. Phần lớn các định nghĩa dùng được cho một vành không giao hoán, với một chút cẩn thận về phía mà $R$ tác động. Phần ghi chú ở cuối chương cho biết chỗ nào cần sự cẩn thận đó.

## Định nghĩa

::: definition def:modh-module (Môđun)
Cho $R$ là một vành giao hoán. Một **môđun** trên $R$, hay một $R$-môđun, là một nhóm abel $(M, +)$ với một phép nhân $R \times M \to M$, viết là $(r, m) \mapsto rm$, sao cho với mọi $r, s \in R$ và $m, n \in M$:

1. $r(m + n) = rm + rn$;
2. $(r + s)m = rm + sm$;
3. $(rs)m = r(sm)$;
4. $1m = m$.
:::

::: lean def:modh-module
:::

Đây là các tiên đề của một không gian vectơ, với trường được thay bằng một vành. Các phần tử của $R$ là các *vô hướng*. Các quy tắc dấu suy ra từ các tiên đề, như đối với không gian vectơ.

::: proposition prop:modh-signs (Quy tắc dấu)
Trong một $R$-môđun $M$, với mọi $r \in R$ và $m \in M$: $0m = 0$, $r0 = 0$, $(-r)m = -(rm)$ và $(-1)m = -m$.
:::

::: proof
Theo tiên đề 2, $0m = (0 + 0)m = 0m + 0m$, và cộng $-(0m)$ vào hai vế cho $0m = 0$. Tương tự tiên đề 1 cho $r0 = r0 + r0$, nên $r0 = 0$. Khi đó $rm + (-r)m = (r + (-r))m = 0m = 0$, nên $(-r)m = -(rm)$. Lấy $r = 1$ và dùng tiên đề 4 để được $(-1)m = -m$.
:::

::: lean prop:modh-signs
:::

## Ví dụ

::: example ex:modh-examples (Môđun ở khắp nơi)
1. Một không gian vectơ trên một trường $F$ là một $F$-môđun, và một $F$-môđun là một không gian vectơ. Hai định nghĩa là một.
2. Vành $R$ là một $R$-môđun, với phép nhân của $R$ làm phép nhân với vô hướng. $R^n$ cũng vậy, tập các cột $(r_1, \dots, r_n)$, với phép cộng và phép nhân với vô hướng theo từng thành phần.
3. Một iđêan $I$ của $R$ là một $R$-môđun: nó đóng với phép cộng, và $ra \in I$ với $r \in R$ và $a \in I$. Vành thương $R/I$ là một $R$-môđun, với $r(a + I) = ra + I$.
4. Nếu $\varphi: R \to S$ là một đồng cấu vành, thì mọi $S$-môđun $M$ là một $R$-môđun, với $rm = \varphi(r) m$. Vậy một $S$-môđun cũng là một môđun trên mọi vành con của $S$, và một môđun trên $R/I$ cũng là một môđun trên $R$.
5. Tập các hàm từ một tập $X$ vào $R$ là một $R$-môđun, với $(f + g)(x) = f(x) + g(x)$ và $(rf)(x) = r f(x)$.
:::

Họ ví dụ thứ hai là các nhóm abel. Cho $A$ là một nhóm abel, viết với $+$. Với một số nguyên $n$ và $a \in A$, đặt $na = a + \dots + a$ ($n$ số hạng) khi $n > 0$, $0a = 0$, và $na = -((-n)a)$ khi $n < 0$. Đây là các lũy thừa $a^n$ của A3, viết theo ký hiệu cộng.

::: proposition prop:modh-abelian-z (Nhóm abel là các môđun trên số nguyên)
Mọi nhóm abel $A$ là một $\mathbb{Z}$-môđun, với $na$ như trên, và đây là phép nhân $\mathbb{Z} \times A \to A$ duy nhất biến $A$ thành một $\mathbb{Z}$-môđun.
:::

::: proof
Bốn tiên đề là các luật của bội: $n(a + b) = na + nb$ vì $A$ abel, $(n + k)a = na + ka$, $(nk)a = n(ka)$ và $1a = a$. Về tính duy nhất, giả sử $(n, a) \mapsto n * a$ là một phép nhân khác như vậy. Các tiên đề 4 và 2 cho $1 * a = a$ và $(n + 1) * a = n * a + a$, nên bằng quy nạp $n * a = na$ với $n \geq 0$. Theo @prop:modh-signs, $(-n) * a = -(n * a) = -(na)$, nên $n * a = na$ với mọi $n$.
:::

::: lean prop:modh-abelian-z
:::

Vậy một $\mathbb{Z}$-môđun không gì khác hơn là một nhóm abel. Mọi điều chương này chứng minh về môđun đều đúng cho nhóm abel, và A3, Chương 8 là trường hợp $R = \mathbb{Z}$ của Chương 9.

Họ thứ ba đến từ A2, Chương 7. Cho $T$ là một toán tử tuyến tính trên một không gian vectơ $V$ trên một trường $F$. Với một đa thức $f \in F[x]$, đặt $f \cdot v = f(T) v$. Điều này biến $V$ thành một $F[x]$-môđun, viết là $V_T$ (@def:rcf-module-of-operator). Các tiên đề đúng vì $(fg)(T) = f(T) g(T)$ và $(f + g)(T) = f(T) + g(T)$. Các hằng số tác động như vô hướng, và $x$ tác động như $T$.

::: example ex:modh-rotation (Phép quay như một môđun)
Cho $T$ là phép quay của $\mathbb{R}^2$ một góc vuông, $T(a, b) = (-b, a)$. Trong $V_T$ biến $x$ tác động bởi $x \cdot v = Tv$, nên $x^2 \cdot v = T^2 v = -v$ và $(x^2 + 1) \cdot v = 0$ với mọi $v$. Chẳng hạn $(x + 2) \cdot (1, 0) = T(1, 0) + 2(1, 0) = (2, 1)$. @fig:modh-operator vẽ tác động của $x$ lên một vài vectơ.
:::

::: figure fig:modh-operator {fig=a4-modh-operator width=0.6}
Mặt phẳng như môđun $V_T$ trên $\mathbb{R}[x]$, với phép quay $T$ một góc vuông. Mỗi mũi tên đi từ một vectơ $v$ đến $x \cdot v = Tv$. Bốn bước đưa mỗi vectơ trở về, và $x^2 + 1$ biến mọi vectơ thành $0$.
:::

Môđun $V_T$ có nhiều cấu trúc hơn không gian vectơ $V$. Một không gian con của $V$ là một môđun con của $V_T$ chỉ khi $T$ biến nó vào chính nó, như mục sau cho thấy. Phép quay không giữ cố định đường thẳng nào qua $0$, nên $V_T$ chỉ có các môđun con $0$ và $V$.

## Đồng cấu

::: definition def:modh-homomorphism (Đồng cấu môđun)
Cho $M$ và $N$ là các $R$-môđun. Một **đồng cấu môđun** $\varphi: M \to N$, hay một ánh xạ $R$-tuyến tính, là một ánh xạ với
$$ \varphi(m + m') = \varphi(m) + \varphi(m') \quad\text{và}\quad \varphi(rm) = r \varphi(m) $$
với mọi $m, m' \in M$ và $r \in R$. Một đồng cấu là song ánh là một *đẳng cấu*, và $M \cong N$ có nghĩa là có một đẳng cấu như vậy.
:::

::: lean def:modh-homomorphism
:::

Nghịch đảo của một đẳng cấu là một đồng cấu, theo cùng chứng minh ngắn như với ánh xạ tuyến tính. Hợp của các đồng cấu là một đồng cấu.

::: example ex:modh-homomorphisms (Đồng cấu trong ba họ)
1. Trên một trường $F$, các đồng cấu là các ánh xạ tuyến tính của A1.
2. Trên $\mathbb{Z}$, một đồng cấu là một đồng cấu nhóm abel. Mỗi đồng cấu nhóm $\varphi$ có $\varphi(na) = n\varphi(a)$, vì $\varphi$ bảo toàn tổng và phần tử đối. Vậy điều kiện thứ hai tự nó đúng.
3. Trên $F[x]$, một đồng cấu $L: V_T \to W_S$ là một ánh xạ tuyến tính với $L(x \cdot v) = x \cdot L(v)$, tức là $LT = SL$. Khi đó $L f(T) = f(S) L$ với mọi đa thức $f$. Vậy $V_T \cong W_S$ khi và chỉ khi $S = LTL^{-1}$ với một ánh xạ tuyến tính khả nghịch $L$. Với các ma trận vuông, điều này nói rằng $V_A \cong V_B$ khi và chỉ khi $A$ và $B$ đồng dạng.
4. Với $r \in R$, ánh xạ $m \mapsto rm$ là một đồng cấu $M \to M$. Ở đây ta cần $R$ giao hoán: $r(sm) = (rs)m = (sr)m = s(rm)$.
:::

Ví dụ 3 là lý do của A2, Chương 7. Phân loại các toán tử sai khác một phép đồng dạng chính là phân loại các $F[x]$-môđun $V_T$ sai khác một đẳng cấu. Chương 10 làm điều này bằng lý thuyết của Chương 9.

::: check chk:modh-modules
1. $\mathbb{Z}$ có phải một môđun trên $\mathbb{Q}$, với phép nhân của $\mathbb{Q}$ không? $\mathbb{Q}$ có phải một môđun trên $\mathbb{Z}$ không?
2. Trong $\mathbb{Z}/6$ như một $\mathbb{Z}$-môđun, tính $4 \cdot 5$ và $(-2) \cdot 3$.
3. Cho $T(a, b) = (b, 0)$ trên $\mathbb{R}^2$. Trong $V_T$, tính $(x^2 + 3x + 1) \cdot (1, 2)$.
4. Ánh xạ $\mathbb{Z} \to \mathbb{Z}$, $n \mapsto n + 1$, có phải một đồng cấu không? $n \mapsto 3n$ thì sao?
:::
