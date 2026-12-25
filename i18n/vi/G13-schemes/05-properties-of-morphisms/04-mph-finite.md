---
title: "Hữu hạn, nguyên và tựa hữu hạn"
source: content/G13-schemes/05-properties-of-morphisms/04-mph-finite.md
source_hash: "ed05ea90"
translator: agent
reviewed_by: ""
---

## Ba đường cong trên một đường thẳng

Ta xét ba cấu xạ đến đường thẳng $\mathbb{A}^1_k = \operatorname{Spec} k[t]$ (@fig:mph-finite).

- Parabol $\operatorname{Spec} k[t, x]/(x^2 - t)$. Phương trình $x^2 = t$ là monic theo $x$, nên không có nghiệm nào đi ra vô cực.
- Hypebol $\operatorname{Spec} k[t, x]/(tx - 1)$. Khi $t$ tiến đến $0$, điểm trên $t$ đi ra vô cực.
- Hợp của một đường thẳng và một đường thẳng đứng, $\operatorname{Spec} k[t, x]/(tx)$. Trên $t = 0$ có cả một đường thẳng.

Cả ba đều có kiểu hữu hạn. Với cấu xạ thứ nhất, vành $k[t] \oplus k[t]x$ là một môđun hữu hạn sinh trên $k[t]$.

::: figure fig:mph-finite {fig=g13-mph-finite width=0.95}
Ba cấu xạ đến đường thẳng. Trái: một cấu xạ hữu hạn, với nhiều nhất hai điểm trong mỗi thớ. Trên $t < 0$ thớ là một điểm với trường thặng dư $\mathbb{C}$, mà hình vẽ thực không cho thấy. Giữa: các thớ hữu hạn, và một ảnh không đóng. Phải: một thớ vô hạn.
:::

::: definition def:mph-finite (Cấu xạ hữu hạn, nguyên và tựa hữu hạn)
Cho $f : X \to Y$ là một cấu xạ giữa các lược đồ.

1. Ta gọi $f$ là một **cấu xạ hữu hạn các lược đồ** nếu nó là afin và $\mathcal{O}_X(f^{-1}(V))$ là một $\mathcal{O}_Y(V)$-đại số hữu hạn với mỗi tập mở afin $V$ của $Y$. Điều này có nghĩa là đại số đó hữu hạn sinh như một môđun (@def:intx-finite-algebra).
2. Ta gọi $f$ là một **cấu xạ nguyên** nếu nó là afin và $\mathcal{O}_X(f^{-1}(V))$ là nguyên trên ảnh của $\mathcal{O}_Y(V)$ với mỗi tập mở afin $V$ của $Y$.
3. Ta gọi $f$ là một **cấu xạ tựa hữu hạn** nếu nó có kiểu hữu hạn và mỗi thớ có hữu hạn điểm.
:::

::: lean def:mph-finite
:::

Trong G7, một [[finite-morphism|cấu xạ hữu hạn]] là một cấu xạ giữa các đa tạp với cùng điều kiện đó trên các tập mở afin (@def:vdim-finite). Phép tương đương của @thm:schm-varieties chuyển khái niệm này thành khái niệm kia.

::: pitfall pit:mph-finite-words (Hữu hạn và có kiểu hữu hạn)
Từ “hữu hạn” nói về các phần tử sinh của một môđun, còn “có kiểu hữu hạn” nói về các phần tử sinh của một đại số. Đường thẳng trên một điểm, $\operatorname{Spec} k[x] \to \operatorname{Spec} k$, có kiểu hữu hạn. Nó không hữu hạn, vì $1, x, x^2, \dots$ độc lập tuyến tính trên $k$.
:::

::: proposition prop:mph-finite-local (Các tiêu chuẩn cho tính hữu hạn và tính nguyên)
1. Để chứng tỏ rằng $f : X \to Y$ là hữu hạn, hoặc là nguyên, chỉ cần kiểm tra điều kiện cho các phần tử của một phủ mở afin của $Y$.
2. Các cấu xạ hữu hạn và các cấu xạ nguyên được bảo toàn khi lấy hợp thành và khi đổi cơ sở. Các cấu xạ tựa hữu hạn được bảo toàn khi lấy hợp thành.
3. Một cấu xạ là hữu hạn khi và chỉ khi nó là nguyên và có kiểu hữu hạn.
:::

::: proof
1. Ta dùng @lem:mph-communication. Phần “afin” là @thm:mph-affine-local. Cho $V = \operatorname{Spec} A$ và $f^{-1}(V) = \operatorname{Spec} B$. Điều kiện *Xuống* đúng, vì các phần tử sinh của môđun $B$ sinh ra $B_a$ trên $A_a$, và một phương trình monic vẫn là monic. Với điều kiện *Lên*, cho $a_1, \dots, a_n$ sinh ra iđêan $A$.

   Cho mỗi $B_{a_i}$ là hữu hạn trên $A_{a_i}$. Ta lấy các phần tử sinh đến từ $B$, hữu hạn phần tử với mỗi $i$. Cho $M \subseteq B$ là $A$-môđun sinh bởi tất cả chúng. Khi đó $(B/M)_{a_i} = 0$ với mọi $i$, nên $B = M$ là một môđun hữu hạn sinh.

   Cho mỗi $B_{a_i}$ là nguyên trên $A_{a_i}$, và cho $b \in B$. Theo trường hợp hữu hạn, đại số $A[b]$ là hữu hạn trên $A$, vì mỗi $A_{a_i}[b]$ là hữu hạn trên $A_{a_i}$. Vậy $b$ là nguyên trên ảnh của $A$ (@thm:intx-integral-criteria).
2. Theo phần 1, đây là một câu hỏi về các đại số. Nếu $b_1, \dots, b_m$ sinh ra $A$-môđun $B$ và $c_1, \dots, c_n$ sinh ra $B$-môđun $C$ thì các tích $b_ic_j$ sinh ra $A$-môđun $C$. Các mở rộng nguyên tạo thành các tháp theo @prop:intx-tower. Nếu $b_1, \dots, b_m$ sinh ra $B$ trên $A$ thì các $b_i \otimes 1$ sinh ra $B \otimes_A A'$ trên $A'$. Nếu $B$ là nguyên trên $A$ thì các phần tử $b \otimes 1$ là nguyên trên $A'$, và chúng sinh ra đại số $B \otimes_A A'$. Với các cấu xạ tựa hữu hạn, ta dùng @prop:mph-finite-type-permanence, và để ý rằng một hợp hữu hạn của các tập hữu hạn là hữu hạn.
3. Đây là @prop:intx-tower cho các đại số: một đại số hữu hạn là nguyên, và một đại số nguyên với hữu hạn phần tử sinh là hữu hạn. Bạn chứng minh điều này trong Lean ở @exr:mph-lean.
:::

::: lean prop:mph-finite-local
:::

::: proposition prop:mph-finite-closed (Các cấu xạ hữu hạn là đóng và có các thớ hữu hạn)
Cho $f : X \to Y$ là một cấu xạ giữa các lược đồ.

1. Nếu $f$ là nguyên thì $f(Z)$ là đóng trong $Y$ với mỗi tập con đóng $Z$ của $X$.
2. Nếu $f$ là hữu hạn thì $f$ là tựa hữu hạn. Nếu $\mathcal{O}_Y(V)$-môđun $\mathcal{O}_X(f^{-1}(V))$ được sinh bởi $n$ phần tử thì mỗi thớ trên một điểm của $V$ có nhiều nhất $n$ điểm. Mỗi điểm của một thớ là đóng trong thớ ấy.
:::

::: proof
1. Một tập con của $Y$ là đóng khi giao của nó với mỗi phần tử của một phủ mở là đóng trong phần tử ấy. Vậy cho $Y = \operatorname{Spec} A$, $X = \operatorname{Spec} B$ và $Z = V(J)$. Gọi $I$ là nghịch ảnh của $J$ trong $A$. Khi đó $A/I \to B/J$ là đơn ánh, và $B/J$ là nguyên trên $A/I$. Theo @thm:intx-lying-over, mỗi iđêan nguyên tố của $A$ chứa $I$ là nghịch ảnh của một iđêan nguyên tố của $B$ chứa $J$. Vậy $f(Z) = V(I)$, một tập đóng.
2. Một đại số hữu hạn có kiểu hữu hạn. Cho $y \in V$ và $B = \mathcal{O}_X(f^{-1}(V))$. Thớ là $\operatorname{Spec} F$ với $F = B \otimes \kappa(y)$, một không gian vectơ trên $\kappa(y)$ có số chiều nhiều nhất $n$. Với một iđêan nguyên tố $\mathfrak{q}$ của $F$, miền nguyên $F/\mathfrak{q}$ là nguyên trên trường $\kappa(y)$, nên nó là một trường theo @prop:intx-field. Vậy mọi iđêan nguyên tố đều tối đại, và mọi điểm đều đóng. Nếu $\mathfrak{q}_1, \dots, \mathfrak{q}_r$ là các iđêan tối đại khác nhau thì $F \to F/\mathfrak{q}_1 \times \dots \times F/\mathfrak{q}_r$ là toàn ánh theo @thm:rcrt-crt. Vế phải có số chiều ít nhất $r$, nên $r \le n$.
:::

::: lean prop:mph-finite-closed
:::

Phép đổi cơ sở của một cấu xạ hữu hạn là hữu hạn, nên ảnh của một tập đóng vẫn đóng sau mọi phép đổi cơ sở. Chương 6 đặt tên cho tính chất này và xây dựng khái niệm cấu xạ riêng trên nó.

::: example ex:mph-root-five (Một cấu xạ hữu hạn trên các số nguyên)
Cho $X = \operatorname{Spec}\mathbb{Z}[\sqrt{5}]$, với $\mathbb{Z}[\sqrt{5}] = \mathbb{Z}[x]/(x^2 - 5)$. Là một môđun trên $\mathbb{Z}$, vành này có cơ sở $1, \sqrt{5}$. Vậy $X \to \operatorname{Spec}\mathbb{Z}$ là hữu hạn, và mỗi thớ trên một số nguyên tố $p$ là phổ của một đại số có số chiều $2$ trên $\mathbb{F}_p$.

| $p$ | $x^2 - 5$ modulo $p$ | thớ |
| --- | --- | --- |
| $2$ | $(x + 1)^2$ | một điểm kép |
| $3$ | bất khả quy | một điểm với $9$ phần tử trong trường thặng dư của nó |
| $5$ | $x^2$ | một điểm kép |
| $11$ | $(x - 4)(x + 4)$ | hai điểm |

Số chiều $2$ luôn có mặt, dưới dạng số điểm, hoặc trong một trường thặng dư, hoặc trong các hàm lũy linh. Trong @sec:mph-normal ta tìm thấy một sự khác nhau giữa các điểm kép trên $2$ và trên $5$.
:::

## Tựa hữu hạn là yếu hơn

::: example ex:mph-hyperbola (Tựa hữu hạn và không hữu hạn)
1. Phép chiếu của hypebol $tx = 1$ lên đường thẳng $t$ là một đẳng cấu lên tập mở $D(t)$. Vậy nó là phép bao hàm của đường thẳng bỏ đi $0$ vào đường thẳng. Mọi thớ có nhiều nhất một điểm, và cấu xạ có kiểu hữu hạn. Ảnh $D(t)$ của nó không đóng, nên theo @prop:mph-finite-closed nó không hữu hạn.
2. Một cấu xạ tựa hữu hạn với ảnh đóng có hữu hạn không? Không. Hãy thêm điểm còn thiếu vào nguồn: cho $X$ là hợp rời của $D(t)$ và điểm $\{0\}$. Khi đó $X \to \mathbb{A}^1_k$ là song ánh và tựa hữu hạn. Nếu nó hữu hạn thì thu hẹp trên tập con đóng $D(t)$ của $X$ sẽ có ảnh đóng.
:::

## Một bản đồ của các tính chất

Các tính chất của ba mục vừa rồi kéo theo nhau như trong @fig:mph-table. Một phép nhúng đóng là hữu hạn (@exr:mph-closed-immersion-finite). Tính hữu hạn là tính nguyên cùng với kiểu hữu hạn, và một cấu xạ nguyên là afin theo định nghĩa. Một cấu xạ afin là tựa compact. Không mũi tên nào đảo ngược được.

::: figure fig:mph-table {fig=g13-mph-table width=0.95}
Các tính chất của cấu xạ. Một mũi tên có nghĩa là tính chất thứ nhất kéo theo tính chất thứ hai. Chữ trên một mũi tên là một cấu xạ có tính chất thứ hai nhưng không có tính chất thứ nhất. Ở đây $D(t)$ là đường thẳng bỏ đi gốc tọa độ, $\mathbb{A}^2 \setminus 0$ là mặt phẳng bỏ đi gốc tọa độ, $\overline{\mathbb{Q}}$ là trường các số đại số, và “pt” là $\operatorname{Spec} k$.
:::

Hai trong số các ví dụ cũng cho thấy rằng không thiếu mũi tên nào giữa cột bên trái và cột bên phải. Trường $\overline{\mathbb{Q}}$ là nguyên trên $\mathbb{Q}$, và nó không có kiểu hữu hạn, vì một mở rộng đại số hữu hạn sinh có bậc hữu hạn. Phép bao hàm $\mathbb{A}^2 \setminus 0 \to \mathbb{A}^2$ là tựa hữu hạn, và nó không phải là afin.

::: check chk:mph-finite
1. Cấu xạ $\operatorname{Spec}\mathbb{Z}[1/2] \to \operatorname{Spec}\mathbb{Z}$ có hữu hạn không? Nó có tựa hữu hạn không? Còn $\operatorname{Spec}\mathbb{F}_2 \to \operatorname{Spec}\mathbb{Z}$ thì sao?
2. Chứng tỏ rằng $\operatorname{Spec} k[\varepsilon] \to \operatorname{Spec} k$ với $\varepsilon^2 = 0$ là hữu hạn và song ánh. Nó có phải là một đẳng cấu không?
3. Với những $n$ nào thì cấu xạ $\mathbb{A}^1_k \to \mathbb{A}^1_k$, $t \mapsto t^n$, là hữu hạn? Thớ trên một điểm có nhiều nhất bao nhiêu điểm?
4. Cho $X \to Y$ là hữu hạn và $Y$ là Noether. Lược đồ $X$ có là Noether không?
:::
