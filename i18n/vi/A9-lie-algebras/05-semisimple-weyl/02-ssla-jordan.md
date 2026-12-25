---
title: "Phân tích Jordan trừu tượng"
source: content/A9-lie-algebras/05-semisimple-weyl/02-ssla-jordan.md
source_hash: "859501b7"
translator: agent
reviewed_by: ""
---

Một đại số Lie nửa đơn $L$ đi kèm với một môđun không cần lựa chọn nào, đó là môđun phụ hợp. Ta tách $\operatorname{ad} x$ thành hai phần của nó và chỉ ra rằng cả hai phần đến từ các phần tử của $L$.

## Các phần của một phép suy dẫn

::: lemma lem:ssla-derivation-parts (Các phần của một phép suy dẫn) {lean="none: needs the Jordan decomposition of a derivation as derivations; Mathlib does not state it"}
Cho $L$ là một đại số Lie hữu hạn chiều trên $\mathbb{C}$, và cho $D$ là một phép suy dẫn của $L$. Gọi $D = D_s + D_n$ là phân tích Jordan-Chevalley của nó như một toán tử trên $L$. Khi đó $D_s$ và $D_n$ là các phép suy dẫn của $L$.
:::

::: proof
Với $a \in \mathbb{C}$ gọi $L_a$ là [[generalized-eigenspace|không gian riêng suy rộng]] của $D$, tức không gian các $x \in L$ với $(D - a)^kx = 0$ cho một $k$ nào đó. Không gian $L$ là tổng trực tiếp của các $L_a$. Trước hết ta kiểm tra rằng $D_s$ là toán tử nhân $L_a$ với $a$. Nếu $D_sx = ax$, thì $(D - a)x = D_nx$. Vì $D_n$ giao hoán với $D$, suy ra $(D - a)^kx = D_n^kx$, bằng $0$ với $k$ lớn. Vậy không gian riêng của $D_s$ ứng với $a$ nằm trong $L_a$. Cả hai họ không gian có tổng trực tiếp là $L$, nên chúng bằng nhau.

Bây giờ cho $x \in L_a$ và $y \in L_b$. Quy tắc cho một phép suy dẫn cho
$$ (D - a - b)[x, y] = [(D - a)x, y] + [x, (D - b)y] . $$
Ta áp dụng điều này $k$ lần. Như trong định lý nhị thức, với $\binom{k}{i} + \binom{k}{i-1} = \binom{k+1}{i}$ trong bước quy nạp,
$$ (D - a - b)^k[x, y] = \sum_{i=0}^{k} \binom{k}{i} \left[(D - a)^ix, (D - b)^{k-i}y\right] . $$ {#eq:ssla-binomial}
Với $k$ lớn, mỗi số hạng có $(D - a)^ix = 0$ hoặc $(D - b)^{k-i}y = 0$. Vậy $[x, y] \in L_{a+b}$, và
$$ D_s[x, y] = (a + b)[x, y] = [D_sx, y] + [x, D_sy] . $$
Cả hai vế song tuyến tính theo $x$ và $y$, và các không gian $L_a$ sinh ra $L$. Vậy $D_s$ là một phép suy dẫn. Các phép suy dẫn tạo thành một không gian vectơ, nên $D_n = D - D_s$ cũng là một phép suy dẫn.
:::

## Phân tích trong $L$

::: theorem thm:ssla-abstract-jordan (Phân tích Jordan trừu tượng) {lean="none: Mathlib has no abstract Jordan decomposition in a semisimple Lie algebra"}
Cho $L$ là một đại số Lie nửa đơn trên $\mathbb{C}$, và cho $x \in L$. Có các phần tử duy nhất $x_s$ và $x_n$ trong $L$ với

1. $x = x_s + x_n$;
2. $\operatorname{ad} x_s$ chéo hóa được và $\operatorname{ad} x_n$ lũy linh;
3. $[x_s, x_n] = 0$.

Nếu $y \in L$ và $[x, y] = 0$, thì $[x_s, y] = [x_n, y] = 0$.
:::

::: proof
Tâm $Z(L)$ là một iđêan abel, nên nó bằng $0$ (@prop:nsol-no-abelian). Vậy ánh xạ $x \mapsto \operatorname{ad} x$ là đơn ánh. Theo @thm:kill-derivations-inner ảnh của nó là toàn bộ $\operatorname{Der} L$.

Đặt $D = \operatorname{ad} x$. Theo @lem:ssla-derivation-parts, $D_s$ và $D_n$ là các phép suy dẫn. Vậy $D_s = \operatorname{ad} x_s$ và $D_n = \operatorname{ad} x_n$ với các $x_s, x_n \in L$ duy nhất. Từ $\operatorname{ad}(x_s + x_n) = \operatorname{ad} x$ ta được phần 1. Phần 2 đúng theo cách chọn $D_s$ và $D_n$. Ngoài ra $\operatorname{ad}[x_s, x_n] = [D_s, D_n] = 0$, nên $[x_s, x_n] = 0$.

Với tính duy nhất, cho $x = s + n$ có ba tính chất. Khi đó $\operatorname{ad} x = \operatorname{ad} s + \operatorname{ad} n$ là tổng của một toán tử chéo hóa được và một toán tử lũy linh giao hoán với nhau. Theo @thm:minp-jordan-chevalley các toán tử này là $D_s$ và $D_n$. Vì $\operatorname{ad}$ là đơn ánh, $s = x_s$ và $n = x_n$.

Cuối cùng, cho $[x, y] = 0$. Khi đó $Dy = 0$, nên $y \in L_0$, và $D_s$ bằng $0$ trên $L_0$. Vậy $[x_s, y] = D_sy = 0$ và $[x_n, y] = Dy - D_sy = 0$.
:::

::: definition def:ssla-abstract-jordan (Phân tích Jordan trừu tượng) {lean="none: Mathlib has no abstract Jordan decomposition in a semisimple Lie algebra"}
Cho $L$ là một đại số Lie nửa đơn trên $\mathbb{C}$ và $x \in L$. Đẳng thức $x = x_s + x_n$ của @thm:ssla-abstract-jordan là **phân tích Jordan trừu tượng** của $x$. Ta gọi $x_s$ là phần nửa đơn và $x_n$ là phần lũy linh của $x$.
:::

::: definition def:ssla-semisimple-element (Phần tử nửa đơn)
Cho $L$ là một đại số Lie nửa đơn trên $\mathbb{C}$. Một phần tử $x \in L$ là một **phần tử nửa đơn của đại số Lie** khi $\operatorname{ad} x$ chéo hóa được.
:::

::: lean def:ssla-semisimple-element
:::

Vậy $x$ nửa đơn khi và chỉ khi $x_n = 0$. Nó [[ad-nilpotent-element|ad-lũy linh]] (@def:nsol-ad-nilpotent) khi và chỉ khi $x_s = 0$. Chỉ $x = 0$ là cả hai: một toán tử vừa chéo hóa được vừa lũy linh thì bằng $0$, và $\operatorname{ad}$ là đơn ánh.

## Các phần của một ma trận

Khi $L$ gồm các ma trận, $x$ cũng có các phần như một ma trận. Ta so sánh hai cặp này.

Cho $V$ là một không gian hữu hạn chiều trên $\mathbb{C}$, và cho $x = s + n$ là phân tích Jordan-Chevalley của $x \in \mathfrak{gl}(V)$. Chọn một cơ sở của $V$ với $s = \operatorname{diag}(a_1, \dots, a_m)$. Khi đó $[s, E_{ij}] = (a_i - a_j)E_{ij}$, nên $\operatorname{ad} s$ chéo hóa được trên $\mathfrak{gl}(V)$. Ánh xạ $\operatorname{ad} n$ lũy linh theo @lem:nsol-ad-of-nilpotent. Hai ánh xạ giao hoán, vì $[\operatorname{ad} s, \operatorname{ad} n] = \operatorname{ad}[s, n] = 0$. Vậy trên $\mathfrak{gl}(V)$
$$ (\operatorname{ad} x)_s = \operatorname{ad} s, \qquad (\operatorname{ad} x)_n = \operatorname{ad} n . $$ {#eq:ssla-ad-parts}

Bây giờ cho $L \subseteq \mathfrak{gl}(V)$ nửa đơn với $x \in L$. Nếu $s$ và $n$ tình cờ nằm trong $L$, thì $\operatorname{ad} s$ và $\operatorname{ad} n$ đưa $L$ vào chính nó. Trên $L$ chúng vẫn chéo hóa được và lũy linh. Vậy $x_s = s$ và $x_n = n$ theo tính duy nhất trong @thm:ssla-abstract-jordan. Với $L = \mathfrak{sl}_n$ ta đã thấy trong Mục 5.1 rằng $s$ và $n$ đúng là nằm trong $L$. Vậy trong $\mathfrak{sl}_n$ phân tích trừu tượng chính là phân tích của các ma trận. Mục 5.6 chứng minh điều tương tự cho mọi $L \subseteq \mathfrak{gl}(V)$ nửa đơn.

::: example ex:ssla-ad-sl3 (Ánh xạ phụ hợp của ma trận trong Mục 5.1)
Lấy $x = s + n$ từ @ex:ssla-sl3-parts. Ma trận $s$ liên hợp với $\operatorname{diag}(1, 1, -2)$, và phép liên hợp là một tự đẳng cấu của $\mathfrak{sl}_3$. Vậy các trị riêng của $\operatorname{ad} s$ trên $\mathfrak{sl}_3$ là các hiệu $a_i - a_j$ với $i \neq j$ và $0$ hai lần, cho các ma trận đường chéo có vết $0$. Điều này cho $3$ và $-3$, mỗi số hai lần, và $0$ bốn lần. Số các trị riêng cộng lại thành $8$.

Với $n = E_{12}$ ta có $n^2 = 0$, nên $(\operatorname{ad} n)^3 = 0$ (@lem:nsol-ad-of-nilpotent). Ngoài ra
$$ (\operatorname{ad} n)^2E_{21} = [E_{12}, E_{11} - E_{22}] = -2E_{12} \neq 0 . $$
Vậy $\operatorname{ad} x$ có cùng các trị riêng như $\operatorname{ad} s$, và nó không chéo hóa được.
:::

::: example ex:ssla-sl2-parts (Các phần trong $\mathfrak{sl}_2$)
Theo @ex:ssla-sl2-types mỗi $x \in \mathfrak{sl}_2(\mathbb{C})$ chéo hóa được hoặc lũy linh như một ma trận. Vậy $x = x_s$ khi $\det x \neq 0$, và $x = x_n$ khi $\det x = 0$. Các phần tử lũy linh $\alpha e + \beta h + \gamma f$ là các phần tử với $\beta^2 + \alpha\gamma = 0$, một mặt nón trong $\mathfrak{sl}_2$. Ánh xạ $x \mapsto x_s$ không tuyến tính. Chẳng hạn, $e_s = f_s = 0$, nhưng $(e + f)_s = e + f$.
:::

Định lý cần $L$ nửa đơn. Trong đại số $\mathbb{C}x$ có số chiều $1$, $\operatorname{ad}$ bằng $0$, và nó không thể thấy $x$. Trong đại số Heisenberg mọi $\operatorname{ad} x$ đều lũy linh, và $x_n$ sẽ không duy nhất, vì ta có thể cộng vào nó một phần tử của tâm.

::: check chk:ssla-jordan
1. Tìm phân tích Jordan trừu tượng của $h + e$ trong $\mathfrak{sl}_2(\mathbb{C})$.
2. Cho $L = L_1 \oplus L_2$ là tổng của hai iđêan nửa đơn trên $\mathbb{C}$, và cho $x = y + z$ với $y \in L_1$ và $z \in L_2$. Biểu diễn $x_s$ qua các phần của $y$ và $z$.
3. Cho $x \in L$ và $a \in \mathbb{C}$. Tìm $(ax)_s$.
:::
