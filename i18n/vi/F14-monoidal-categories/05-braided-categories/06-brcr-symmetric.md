---
title: Phạm trù đối xứng
source: content/F14-monoidal-categories/05-braided-categories/06-brcr-symmetric.md
source_hash: "ae37eeac"
translator: agent
reviewed_by: ""
---

Trong một phạm trù monoidal đối xứng, từ "giao hoán" có nghĩa: một tích không thay đổi nếu ta đổi chỗ hai nhân tử của nó. Nhưng phép đổi chỗ có thể chứa một dấu. Khi đó các đại số giao hoán trông như thế nào?

## Siêu không gian vectơ

::: definition def:brcr-super (Siêu không gian vectơ)
Cho $K$ là một trường. Một **siêu không gian vectơ** là một không gian vectơ $\mathbb{Z}/2$-phân bậc $V = V_0 \oplus V_1$, xem như một vật của $\mathsf{Vect}_K(\mathbb{Z}/2)$ với phép đối xứng của quy tắc dấu, $\sigma(v \otimes w) = (-1)^{\lvert v \rvert \lvert w \rvert} \, w \otimes v$. Ta viết $\mathsf{sVect}_K$ cho phạm trù monoidal đối xứng này.
:::

## Vị nhóm giao hoán

::: definition def:brcr-commutative-monoid (Vật vị nhóm giao hoán)
Cho $\mathcal{C}$ là một phạm trù monoidal đối xứng. Một **vật vị nhóm giao hoán** là một [[monoid-object|vật vị nhóm]] $(M, \mu, \eta)$ của $\mathcal{C}$ thỏa $\mu \circ \sigma_{M, M} = \mu$. Một cấu xạ giữa các vị nhóm giao hoán là một cấu xạ vị nhóm.
:::

Trong $\mathsf{Vect}_K$, đây là một đại số giao hoán. Trong $\mathsf{sVect}_K$, đây là một đại số $\mathbb{Z}/2$-phân bậc $A$ thỏa
$$ v w = (-1)^{\lvert v \rvert \lvert w \rvert} \, w v . $$ {#eq:brcr-super-commutative}
Vậy các phần tử chẵn giao hoán với mọi phần tử, và tích của hai phần tử lẻ đổi dấu khi ta đổi chỗ chúng.

Với các đại số giao hoán thông thường, $A \otimes B$ là đối tích. Chứng minh bằng hình đúng trong mỗi phạm trù đối xứng.

::: proposition prop:brcr-commutative-coproduct (Tích tensor là một đối tích)
Cho $M$ và $N$ là các vị nhóm giao hoán trong một phạm trù monoidal đối xứng $\mathcal{C}$. Khi đó $M \otimes N$ với
$$ \mu = (\mu_M \otimes \mu_N) \circ (1_M \otimes \sigma_{N, M} \otimes 1_N) , \qquad \eta = \eta_M \otimes \eta_N $$ {#eq:brcr-tensor-monoid}
là một vị nhóm giao hoán. Cùng với các cấu xạ $i = 1_M \otimes \eta_N \colon M \to M \otimes N$ và $j = \eta_M \otimes 1_N \colon N \to M \otimes N$, nó là đối tích của $M$ và $N$ trong phạm trù các vị nhóm giao hoán.
:::

::: proof
*Một vị nhóm giao hoán.* Ta dùng tính tự nhiên của $\sigma$ để gom mọi phép nhân về cuối. Khi đó cả $\mu \circ (\mu \otimes 1)$ và $\mu \circ (1 \otimes \mu)$ đều trở thành một hoán vị $M \, N \, M \, N \, M \, N \to M \, M \, M \, N \, N \, N$, tiếp theo là tích của ba nhân tử $M$ và tích của ba nhân tử $N$. Trong cả hai trường hợp, hoán vị giữ thứ tự của các nhân tử $M$ và thứ tự của các nhân tử $N$. Vậy hai cấu xạ bằng nhau theo @cor:brcr-symmetric-coherence. Với đơn vị, ta có $\sigma_{N, M} \circ (\eta_N \otimes 1_M) = 1_M \otimes \eta_N$ theo tính tự nhiên và @prop:brcr-unit. Vậy $\mu \circ (\eta \otimes 1) = \mu_M (\eta_M \otimes 1) \otimes \mu_N (\eta_N \otimes 1) = 1$, và phía bên kia làm tương tự. Với tính giao hoán, cả $\mu$ và $\mu \circ \sigma_{M \otimes N, M \otimes N}$ đều là $\mu_M \otimes \mu_N$ sau một hoán vị $M \, N \, M \, N \to M \, M \, N \, N$. Chúng khác nhau ở phép đổi chỗ hai nhân tử $M$ và phép đổi chỗ hai nhân tử $N$, mà $\mu_M$ và $\mu_N$ không nhận ra. Nếu chỉ có một phép bện, sẽ còn lại một chỗ giao cắt làm hai lần của nhân tử $M$ thứ nhất với nhân tử $N$ thứ hai.

*Các ánh xạ $i$ và $j$.* Các đơn vị $\eta_N$ trong $\mu \circ (i \otimes i)$ nhân với nhau thành $\eta_N$, nên $\mu \circ (i \otimes i) = \mu_M \otimes \eta_N = i \circ \mu_M$. Điều tương tự đúng cho $j$. Ta cũng cần
$$ \mu \circ (i \otimes j) = (\mu_M \otimes \mu_N) \circ (1_M \otimes \eta_M \otimes \eta_N \otimes 1_N) = 1_{M \otimes N} . $$ {#eq:brcr-ij}

*Đối tích.* Cho $f \colon M \to P$ và $g \colon N \to P$ là các cấu xạ giữa các vị nhóm giao hoán. Nếu $h \colon M \otimes N \to P$ là một cấu xạ vị nhóm thỏa $h \circ i = f$ và $h \circ j = g$ thì $h = h \circ \mu \circ (i \otimes j) = \mu_P \circ (h i \otimes h j) = \mu_P \circ (f \otimes g)$ theo @eq:brcr-ij. Vậy có nhiều nhất một cấu xạ như thế. Ngược lại, đặt $h = \mu_P \circ (f \otimes g)$. Khi đó $h \circ i = \mu_P \circ (f \otimes \eta_P) = f$ và $h \circ j = g$, và $h \circ \eta = \eta_P$. Cho $\mu_4 \colon P^{\otimes 4} \to P$ là tích của bốn nhân tử. Vì $f$ và $g$ là các cấu xạ vị nhóm, $h \circ \mu = \mu_4 \circ (f \otimes f \otimes g \otimes g) \circ (1 \otimes \sigma_{N, M} \otimes 1)$, và theo tính tự nhiên, đây là $\mu_4 \circ (1 \otimes \sigma_{P, P} \otimes 1) \circ (f \otimes g \otimes f \otimes g)$. Tích của $P$ giao hoán, nên $\sigma_{P, P}$ biến mất, và ta được $\mu_4 \circ (f \otimes g \otimes f \otimes g) = \mu_P \circ (h \otimes h)$.
:::

## Đại số ngoài

Đại số đối xứng $S(V)$ là đại số giao hoán tự do trên một không gian vectơ $V$. Đại số tự do là gì nếu các phần tử của $V$ là lẻ?

::: proposition prop:brcr-exterior (Tự do trên các phần tử lẻ)
Cho $V$ là một không gian vectơ trên $K$, giả sử đặc số của $K$ khác 2, và cho $\Lambda^k(V)$ có bậc $k$ modulo 2. [[exterior-algebra|Đại số ngoài]] $\Lambda(V)$ là một vị nhóm giao hoán trong $\mathsf{sVect}_K$. Với mỗi vị nhóm giao hoán $A$ trong $\mathsf{sVect}_K$ và mỗi ánh xạ tuyến tính $f \colon V \to A_1$, có đúng một cấu xạ vị nhóm $F \colon \Lambda(V) \to A$ sao cho $F(v) = f(v)$ với mọi $v \in V$.
:::

::: proof
Để đổi chỗ một tích của $k$ vectơ với một tích của $l$ vectơ, ta dời từng vectơ trong $l$ vectơ vượt qua $k$ vectơ kia. Theo @eq:talg-anticommute, điều này cho dấu $(-1)^{kl}$, nên @eq:brcr-super-commutative đúng trong $\Lambda(V)$.

Cho $f \colon V \to A_1$ là một ánh xạ tuyến tính. Theo @thm:talg-universal, có đúng một đồng cấu đại số $T(V) \to A$ mở rộng $f$. Với $v \in V$, phần tử $f(v)$ là lẻ, nên $f(v) f(v) = - f(v) f(v)$ và $2 f(v)^2 = 0$. Vì $2 \neq 0$ trong $K$, ta được $f(v)^2 = 0$. Vậy đồng cấu này gửi mỗi $v \otimes v$ tới 0, và nó phân tích qua $\Lambda(V) = T(V) / J$ (@def:talg-exterior-algebra). Nó bảo toàn bậc, vì $f(V) \subseteq A_1$ và $V$ sinh ra $\Lambda(V)$.
:::

Trong đặc số 2, dấu là 1 và $\mathsf{sVect}_K$ có phép đổi chỗ. Khi đó $f(v)^2$ không nhất thiết bằng 0, và cùng tính chất ấy đúng cho đại số đối xứng $S(V)$, với bậc lấy modulo 2 (@def:talg-symmetric-algebra).

::: example ex:brcr-plane (Đại số ngoài của một mặt phẳng)
Cho $V$ có cơ sở $e, f$, và giả sử $2 \neq 0$ trong $K$. Khi đó $\Lambda(V)$ có cơ sở $1, e, f, ef$, với $e^2 = f^2 = 0$ và $fe = -ef$. Phần chẵn có cơ sở $1, ef$ và phần lẻ có cơ sở $e, f$.

Với một đường thẳng, $\Lambda(Ke)$ có cơ sở $1, e$. Các vật tự do biến tổng trực tiếp thành đối tích, nên $\Lambda(Ke \oplus Kf) \cong \Lambda(Ke) \otimes \Lambda(Kf)$ theo @prop:brcr-commutative-coproduct. Theo @eq:brcr-tensor-monoid, tích ở đó thỏa $(e \otimes 1)(1 \otimes f) = e \otimes f$ và $(1 \otimes f)(e \otimes 1) = - \, e \otimes f$. Dấu này đến từ phép đối xứng. Theo cùng cách, $\Lambda(K^n)$ là một tích tensor của $n$ đại số có số chiều 2, và số chiều của nó là $2^n$.
:::

::: check chk:brcr-symmetric
1. Cho $A$ là một vị nhóm giao hoán trong $\mathsf{sVect}_K$ với $2 \neq 0$ trong $K$. Chứng minh rằng $x y x = 0$ với $x$ và $y$ lẻ.
2. Vật đầu trong phạm trù các vị nhóm giao hoán của $\mathcal{C}$ là gì?
3. Chứng minh của @prop:brcr-commutative-coproduct dùng việc $M$ giao hoán ở đâu?
:::
