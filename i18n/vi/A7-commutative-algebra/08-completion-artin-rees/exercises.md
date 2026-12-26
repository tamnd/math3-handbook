---
title: "Bài tập"
source: content/A7-commutative-algebra/08-completion-artin-rees/exercises.md
source_hash: "386f21f0"
translator: agent
reviewed_by: ""
---

::: exercise exr:acmp-roots {level=1}
Tìm mọi nghiệm của $x^2 \equiv -1$ modulo $5$, $25$ và $125$, và vẽ chúng thành một cây. Vì sao ở mỗi tầng đều có hai nghiệm?
:::

::: exercise exr:acmp-geometric {level=1}
Chứng minh rằng $1 - x$ là một phần tử khả nghịch của $k[[x]]$, và cho nghịch đảo của nó. Sau đó tìm nghịch đảo của $1 - 2x$.
:::

::: exercise exr:acmp-six {level=1}
Chứng minh rằng $\bigcap_{n \ge 0} (6)^n = 0$ trong $\mathbb{Z}$, trước hết dựa vào độ lớn của các số, rồi sau đó dùng @thm:acmp-krull-intersection.
:::

::: exercise exr:acmp-kx {level=2}
Chứng minh đầy đủ @prop:acmp-power-series cho $k[x]$ theo $(x)$: cho ánh xạ $k[[x]] \to \varprojlim k[x]/(x^n)$, và chứng minh rằng nó là một đồng cấu vành song ánh. Chứng minh rằng các phần tử nằm ngoài $(x)$ là khả nghịch, và mọi iđêan khác không đều có dạng $(x^n)$ với một $n$ nào đó.
:::

::: exercise exr:acmp-rees-noetherian {level=2}
1. Chứng minh @prop:acmp-rees-noetherian mà không nhìn vào bài giảng.
2. Cho $A = k[x, y]$ và $I = (x, y)$. Chứng minh rằng $A[It] \cong k[x, y, u, v]/(xv - yu)$, với $u \mapsto xt$ và $v \mapsto yt$.
:::

::: exercise exr:acmp-z-six {level=2}
Chứng minh rằng đầy đủ hóa của $\mathbb{Z}$ theo $(6)$ là $\mathbb{Z}_2 \times \mathbb{Z}_3$. Tìm hai chữ số đầu tiên, trong cơ số $6$, của một phần tử $e \neq 0, 1$ với $e^2 = e$.
:::

::: exercise exr:acmp-nilpotent {level=2}
Cho $I$ là một iđêan lũy linh của $A$. Chứng minh rằng $\hat{M} = M$ với mọi $A$-môđun $M$. Suy ra mọi vành địa phương Artin đều là một vành địa phương đầy đủ.
:::

::: exercise exr:acmp-local {level=2}
1. Chứng minh @prop:acmp-local, và chứng minh rằng $A \to \hat{A}$ cảm sinh một đẳng cấu $A/\mathfrak{m} \to \hat{A}/\hat{\mathfrak{m}}$ giữa các trường thặng dư, trong đó $\hat{\mathfrak{m}}$ là iđêan tối đại của $\hat{A}$.
2. Chứng minh rằng $\mathbb{Z}$ và $\mathbb{Z}_{(p)}$ có cùng đầy đủ hóa theo $p$.
:::

::: exercise exr:acmp-radical {level=2}
Giả sử $A$ đầy đủ $I$-adic.

1. Chứng minh rằng $1 + a$ khả nghịch với mọi $a \in I$. Suy ra $I$ nằm trong căn Jacobson của $A$.
2. Chứng minh rằng $a \in A$ khả nghịch khi và chỉ khi lớp của nó trong $A/I$ khả nghịch.
3. Tìm nghịch đảo của $1 + 5$ trong $\mathbb{Z}_5$ dưới dạng một chuỗi, và ba chữ số đầu tiên của nó.
:::

::: exercise exr:acmp-zp-power-series {level=2}
Xét đồng cấu vành $\varphi : \mathbb{Z}[[x]] \to \mathbb{Z}_p$ với $x \mapsto p$.

1. Chứng minh rằng $\varphi$ là toàn ánh.
2. Cho $f = \sum a_nx^n$ với $\varphi(f) = 0$. Chứng minh rằng $p^{n+1}$ chia hết $a_0 + a_1p + \dots + a_np^n$, và suy ra $f$ là một bội của $x - p$. Vậy $\mathbb{Z}_p \cong \mathbb{Z}[[x]]/(x - p)$.
:::

::: exercise exr:acmp-artin-rees {level=3}
Chứng minh @thm:acmp-artin-rees theo từng bước.

1. Chứng minh rằng $M^* = \bigoplus I^nM\,t^n$ được sinh trên $A[It]$ bởi các phần tử sinh của $M$.
2. Chứng minh rằng $N^* = \bigoplus (N \cap I^nM)\,t^n$ là một $A[It]$-môđun hữu hạn sinh với các phần tử sinh thuần nhất.
3. Gọi $c$ là bậc lớn nhất của các phần tử sinh này. Chứng minh @eq:acmp-artin-rees.
4. Tìm $c$ nhỏ nhất với $M = A = k[x, y]$, $I = (x)$, và $N = (y)$, $N = (xy)$, $N = (x^2, y)$.
:::

::: exercise exr:acmp-exact {level=3}
Chứng minh @thm:acmp-exact theo từng bước.

1. Dẫn ra các dãy @eq:acmp-level-n, và chứng minh @lem:acmp-limit.
2. Dùng @thm:acmp-artin-rees để hoàn tất chứng minh.
3. Các dãy $0 \to p^n\mathbb{Z} \to \mathbb{Z} \to \mathbb{Z}/p^n \to 0$ tạo thành các tháp. Tính ba giới hạn. Điều kiện nào của @lem:acmp-limit không được thỏa mãn?
:::

::: exercise exr:acmp-krull {level=3}
Chứng minh @thm:acmp-krull-intersection theo từng bước.

1. Dùng @thm:acmp-artin-rees để chứng minh rằng $N = \bigcap I^nM$ thỏa mãn $IN = N$.
2. Chứng minh các phần 1 đến 3 của định lý.
3. Cho $A = k[x]/(x^2 - x)$ và $I = (x)$. Tìm $N$ với $M = A$, một $r$ như trong phần 1, và $\hat{A}$.
:::

::: exercise exr:acmp-hensel {level=3}
1. Chứng minh @eq:acmp-taylor cho một đa thức trên một vành giao hoán bất kỳ.
2. Chứng minh @prop:acmp-hensel, kể cả tính duy nhất.
3. Tìm bằng tay nghiệm của $x^2 - 2$ modulo $7^3$ mà bằng $3$ modulo $7$.
4. Cho $p$ lẻ và $a \in \mathbb{Z}$ nguyên tố cùng nhau với $p$. Chứng minh rằng $a$ là một bình phương trong $\mathbb{Z}_p$ khi và chỉ khi nó là một bình phương modulo $p$. Chứng minh rằng $5$ là một bình phương modulo $2$ và modulo $4$, nhưng không là bình phương trong $\mathbb{Z}_2$.
:::

::: exercise exr:acmp-cohen {level=4 source=cohen1946}
Cho $A$ là một vành địa phương Noether đầy đủ có trường thặng dư $k$ đặc số $0$. Chứng minh rằng $A \cong k[[x_1, \dots, x_n]]/J$, trong đó $\mathfrak{m} = (a_1, \dots, a_n)$.

1. Chứng minh rằng $A$ chứa $\mathbb{Q}$, và có một trường con tối đại $K$ theo bổ đề Zorn.
2. Chứng minh rằng $k$ đại số trên ảnh của $K$. Hãy nâng một phần tử siêu việt.
3. Chứng minh rằng $K \to k$ là toàn ánh. Hãy nâng nghiệm của một đa thức tối tiểu bằng @prop:acmp-hensel.
4. Chứng minh rằng $x_i \mapsto a_i$ xác định một đồng cấu vành toàn ánh $K[[x_1, \dots, x_n]] \to A$.
:::

::: exercise exr:acmp-rees {level=4 source=rees1956}
Rees đã chứng minh bổ đề và định lý giao thông qua một vành lớn hơn. Cho $A$ là Noether, $I$ là một iđêan, $u = t^{-1}$, và $S = A[It, u] \subseteq A[t, t^{-1}]$.

1. Chứng minh rằng $S$ là Noether, rằng $u$ không là ước của không trong $S$, và rằng $u^nS \cap A = I^n$ với $n \ge 0$.
2. Cho $u$ là một phần tử không là ước của không của một vành Noether $S$ và $r \in \bigcap u^nS$. Viết $r = u^ns_n$, và chứng minh rằng các iđêan $(s_1) \subseteq (s_2) \subseteq \cdots$ tạo thành một dây chuyền. Suy ra $r = bur$ với một $b \in S$ nào đó.
3. Suy ra với $r \in \bigcap I^n$ ta có $r = ar$ với một $a \in I$ nào đó.
4. Cho $J$ là một iđêan của $A$. Áp dụng định lý cơ sở cho $JA[t, t^{-1}] \cap S$, và chứng minh @eq:acmp-artin-rees với $M = A$ và $N = J$.
:::

::: exercise exr:acmp-compute {level=2 compute=true}
Chạy @alg:acmp-newton với $f = x^2 + 1$, $p = 5$ và $a = 2$ cho $n = 2, \dots, 6$. Sau đó tính sáu chữ số đầu tiên của nghiệm bằng @alg:acmp-digits (với $b = 1$), và so sánh. Trường hợp $n = 1000$ cần bao nhiêu lần tính giá trị của $f$?
:::

::: exercise exr:acmp-lean {level=2 lean=true}
Chứng minh định lý giao Krull cho một vành địa phương Noether bằng Mathlib.

```lean
import Mathlib

example (R : Type*) [CommRing R] [IsNoetherianRing R] [IsLocalRing R]
    (I : Ideal R) (h : I ≠ ⊤) : ⨅ n : ℕ, I ^ n = ⊥ := by
  sorry
```
:::

::: lean exr:acmp-lean
:::
