---
title: "Phức Hom và tích tensor"
source: content/A10-homological-algebra/01-chain-complexes/07-chcx-hom-tensor.md
source_hash: "db5967c9"
translator: agent
reviewed_by: ""
---

## Phức Hom

Các cấu xạ và các đồng luân có một ngôi nhà chung. Một họ các cấu xạ $A^i \to B^{i+n}$ là một ánh xạ bậc $n$: với $n = 0$ nó có thể là một cấu xạ phức, và với $n = -1$ nó có thể là một đồng luân.

::: definition def:chcx-hom-complex (Phức Hom)
Cho $A$ và $B$ là các phức trong một phạm trù cộng tính. **Phức Hom** $\operatorname{Hom}^\bullet(A, B)$ là phức các nhóm abel với
$$ \operatorname{Hom}^n(A, B) = \prod_{i \in \mathbb{Z}} \operatorname{Hom}(A^i, B^{i+n}), \qquad d(f) = d_B f - (-1)^n f d_A \ \text{ với } f \in \operatorname{Hom}^n(A, B) . $$ {#eq:chcx-hom-complex}
:::

::: lean def:chcx-hom-complex
:::

Dấu này làm cho $d^2 = 0$: trong $d(d(f))$, hai số hạng $d_B f d_A$ có dấu ngược nhau (@exr:chcx-signs). Nó theo *quy tắc dấu*: khi một ký hiệu bậc $p$ đi qua một ký hiệu bậc $q$, dấu $(-1)^{pq}$ xuất hiện. Vi phân có bậc $1$. Theo các phần tử, @eq:chcx-hom-complex nói rằng
$$ d(f(a)) = (df)(a) + (-1)^n f(da) . $$ {#eq:chcx-leibniz-hom}

::: theorem thm:chcx-hom-cohomology (Đối đồng điều của phức Hom) {lean="none: Mathlib có phức Hom, nhưng không có sự đồng nhất đối đồng điều của nó với các cấu xạ trong phạm trù đồng luân ở dạng này"}
Với mọi phức $A$ và $B$ trong một phạm trù cộng tính và mọi $n$,
$$ Z^n \operatorname{Hom}^\bullet(A, B) = \operatorname{Hom}_{\mathsf{Ch}(\mathcal{A})}(A, B[n]), \qquad H^n \operatorname{Hom}^\bullet(A, B) = \operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(A, B[n]) . $$
:::

::: proof
Một phần tử $f$ bậc $n$ là một họ các cấu xạ $A^i \to B^{i+n} = B[n]^i$. Nó là một đối chu trình khi $d_B f = (-1)^n f d_A$, tức là khi $(-1)^n d_B f = f d_A$. Vì $d_{B[n]} = (-1)^n d_B$, điều này nói rằng $f\colon A \to B[n]$ là một cấu xạ phức.

Cho $g$ có bậc $n - 1$, nên $g$ là một họ các cấu xạ $A^i \to B[n]^{i-1}$. Đặt $s = (-1)^n g$. Khi đó
$$ d(g) = d_B g + (-1)^n g d_A = d_{B[n]} s + s d_A . $$
Vậy các đối bờ bậc $n$ là các cấu xạ $A \to B[n]$ đồng luân với $0$.
:::

::: example ex:chcx-hom-small (Các lớp đồng luân cấp hai)
Cho $C$ là $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ ở các bậc $0$ và $1$. Khi đó $\operatorname{Hom}^\bullet(C, C)$ là $\mathbb{Z} \to \mathbb{Z}^2 \to \mathbb{Z}$ ở các bậc $-1, 0, 1$, với $d(s) = (2s, 2s)$ và $d(a, b) = 2a - 2b$. Vậy $H^{-1} = 0$, $H^0 = \mathbb{Z}/2$ và $H^1 = \mathbb{Z}/2$. Giá trị của $H^0$ là nhóm của @ex:chcx-contractions.
:::

Với một vật $M$ ở bậc $0$, phức $\operatorname{Hom}^\bullet(M, B)$ là $\operatorname{Hom}(M, B^\bullet)$ với vi phân $d_B f$. Phức $\operatorname{Hom}^\bullet(A, M)$ có nhóm $\operatorname{Hom}(A^{-n}, M)$ ở bậc $n$, và vi phân của nó là $f \mapsto (-1)^{n+1} f d_A$. G5 và nhiều cuốn sách khác bỏ dấu này đi. Việc đó không làm thay đổi các đối chu trình và các đối bờ.

## Tích tensor

::: definition def:chcx-tensor-complex (Tích tensor của các phức) {lean="none: Mathlib không có tích tenxơ của các phức"}
Cho $R$ là một vành, $A$ là một phức các $R$-môđun phải và $B$ là một phức các $R$-môđun trái. **Tích tensor của các phức** $A \otimes_R B$ là phức các nhóm abel với
$$ (A \otimes_R B)^n = \bigoplus_{i + j = n} A^i \otimes_R B^j, \qquad d(a \otimes b) = da \otimes b + (-1)^i a \otimes db \ \text{ với } a \in A^i . $$ {#eq:chcx-tensor}
:::

Vi phân đi qua $a$ để đến $b$, nên dấu là $(-1)^i$. Nếu $A$ là một phức các $(S, R)$-song môđun, thì $A \otimes_R B$ là một phức các $S$-môđun trái. Điều tương tự đúng ở bên phải cho $B$. Với $R$ giao hoán, hai thứ tự chỉ khác nhau một dấu: $a \otimes b \mapsto (-1)^{ij} b \otimes a$ là một đẳng cấu $A \otimes_R B \cong B \otimes_R A$ (@exr:chcx-swap).

::: theorem thm:chcx-adjunction (Phép liên hợp tensor-Hom cho các phức) {lean="none: phát biểu dùng tích tenxơ của các phức, mà Mathlib không có"}
Cho $R$ và $S$ là các vành.

1. Cho $A$ là một phức các $R$-môđun phải, $B$ là một phức các $(R, S)$-song môđun và $C$ là một phức các $S$-môđun phải. Khi đó
$$ \Psi\colon \operatorname{Hom}^\bullet_S(A \otimes_R B, C) \to \operatorname{Hom}^\bullet_R(A, \operatorname{Hom}^\bullet_S(B, C)), \qquad \Psi(f)(a)(b) = f(a \otimes b), $$
là một đẳng cấu của các phức.
2. Cho $M$ là một phức các $(S, R)$-song môđun, $N$ là một phức các $R$-môđun trái và $P$ là một phức các $S$-môđun trái. Khi đó
$$ \Phi\colon \operatorname{Hom}^\bullet_S(M \otimes_R N, P) \to \operatorname{Hom}^\bullet_R(N, \operatorname{Hom}^\bullet_S(M, P)), \qquad \Phi(f)(y)(m) = (-1)^{|m||y|} f(m \otimes y), $$
là một đẳng cấu của các phức. Ở đây $|m|$ và $|y|$ là bậc của $m$ trong $M$ và bậc của $y$ trong $N$.
:::

::: proof
Với phần 1, cố định bậc $n$ của $f$. Nhóm bên trái là tích của các $\operatorname{Hom}_S(A^i \otimes_R B^j, C^{i+j+n})$ trên mọi $i$ và $j$. Nhóm bên phải là tích của các $\operatorname{Hom}_R(A^i, \operatorname{Hom}_S(B^j, C^{i+j+n}))$. Trong mỗi nhân tử, $\Psi$ là phép liên hợp của môđun, nên nó là một đẳng cấu nhóm. Về các vi phân, cho $a \in A^i$. Khi đó $\Psi(f)(a)$ có bậc $n + i$, và
$$ \begin{aligned} (d\Psi(f))(a)(b) &= \bigl(d(\Psi(f)(a))\bigr)(b) - (-1)^n \Psi(f)(da)(b) \\ &= d f(a \otimes b) - (-1)^{n+i} f(a \otimes db) - (-1)^n f(da \otimes b) \\ &= d f(a \otimes b) - (-1)^n f(d(a \otimes b)) = \Psi(df)(a)(b) . \end{aligned} $$

Với phần 2, đọc các môđun trái như các môđun phải trên các vành đối. Ánh xạ $y \otimes m \mapsto (-1)^{|m||y|} m \otimes y$ là một đẳng cấu của các phức từ $N \otimes_{R^{\mathrm{op}}} M$ đến $M \otimes_R N$, theo phép tính của @exr:chcx-swap. Hợp thành $f$ với nó và áp dụng phần 1 cho $N$, $M$ và $P$.
:::

Phần 1 không có dấu, vì thứ tự của $f$, $a$ và $b$ là như nhau ở hai vế. Trong phần 2, tức là dạng của A6 (@thm:hadj-adjunction), $m$ và $y$ đổi chỗ cho nhau. Theo @thm:chcx-hom-cohomology ở bậc $0$, cả hai phần cũng là các phép liên hợp của hàm tử trên các phạm trù đồng luân.

## Phép dịch chuyển trong cả hai cách dựng

::: proposition prop:chcx-shift-signs (Phép dịch chuyển của phức Hom và của tích tensor) {lean="none: phát biểu dùng tích tenxơ của các phức, mà Mathlib không có"}
Có các đẳng cấu tự nhiên của các phức

1. $\operatorname{Hom}^\bullet(A, B[1]) = \operatorname{Hom}^\bullet(A, B)[1]$, không có dấu;
2. $A[1] \otimes_R B = (A \otimes_R B)[1]$, không có dấu;
3. $\operatorname{Hom}^\bullet(A[1], B) \cong \operatorname{Hom}^\bullet(A, B)[-1]$, qua $(-1)^n$ ở bậc $n$;
4. $A \otimes_R B[1] \cong (A \otimes_R B)[1]$, qua $(-1)^i$ trên $A^i \otimes_R B[1]^j$.
:::

::: proof
Các nhóm bằng nhau ở mỗi bậc, nên ta so sánh các vi phân. Trong phần 1, với $f$ bậc $n$ ở vế trái, $d_{B[1]}f - (-1)^n f d_A = -(d_B f - (-1)^{n+1} f d_A)$, và đó là vi phân của $\operatorname{Hom}^\bullet(A, B)[1]$. Trong phần 2, $a \in A^{i+1}$ có bậc $i$ trong $A[1]$, và $-da \otimes b + (-1)^i a \otimes db = -\bigl(da \otimes b + (-1)^{i+1} a \otimes db\bigr)$.

Trong phần 3, vi phân ở vế trái là $d_B f + (-1)^n f d_A$, và ở vế phải nó là $-(d_B f + (-1)^n f d_A)$. Vậy hai vi phân đối nhau, và $(-1)^n$ đổi vi phân này thành vi phân kia. Trong phần 4, vi phân ở vế trái là $da \otimes b - (-1)^i a \otimes db$, và ở vế phải nó là $-da \otimes b - (-1)^i a \otimes db$. Số hạng thứ nhất làm $i$ thay đổi $1$ còn số hạng thứ hai thì không. Vậy $(-1)^i$ biến vi phân này thành vi phân kia.
:::

Các dấu trong 3 và 4 theo đúng quy tắc: phép dịch chuyển đi qua $f$, hoặc nó đi qua $a$.

::: check chk:chcx-hom-tensor
1. Cho $A$ và $B$ là các phức, và cho $f \in \operatorname{Hom}^0(A, B)$. Khi nào $f$ là một cấu xạ phức, và khi nào nó đồng luân với $0$?
2. Cho $C$ là phức của @ex:chcx-hom-small. Hãy viết vi phân của $C \otimes_{\mathbb{Z}} C$ trên $C^1 \otimes C^0$ và trên $C^0 \otimes C^1$.
3. Cho $\mathbb{Z}[1]$ là nhóm $\mathbb{Z}$ ở bậc $-1$. Vì sao $\mathbb{Z}[1] \otimes_{\mathbb{Z}} C = C[1]$, với dấu của phép dịch chuyển?
:::
