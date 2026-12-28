---
title: "Các nhóm và cấp của chúng"
source: content/A15-finite-group-theory/09-classical-groups/04-liet-orders.md
source_hash: "8110210f"
translator: agent
reviewed_by: ""
---

Các không gian đẳng cự với nhau có các nhóm đẳng cự đẳng cấu với nhau. Vậy sự phân loại các dạng cho phép ta đặt tên cho các nhóm.

::: definition def:liet-groups (Các nhóm cổ điển hữu hạn) {lean="none: Mathlib có Matrix.symplecticGroup, Matrix.unitaryGroup và QuadraticMap.IsometryEquiv, và liên kết chưa được tạo"}
Cho $n, m \ge 1$, cho $q$ là một lũy thừa của một số nguyên tố, và cho $\varepsilon$ là một trong hai dấu $+$ và $-$.

1. **Nhóm symplectic hữu hạn** $\mathrm{Sp}_{2m}(q)$ là nhóm các phép đẳng cự của một dạng thay phiên không suy biến trên $\mathbb{F}_q^{2m}$. Nhóm thương theo $\{1, -1\}$ là $\mathrm{PSp}_{2m}(q)$.
2. **Nhóm unita hữu hạn** $\mathrm{GU}_n(q)$ là nhóm các phép đẳng cự của một dạng Hermite không suy biến trên $\mathbb{F}_{q^2}^n$. Nhóm con gồm các phần tử có định thức 1 là $\mathrm{SU}_n(q)$, và $\mathrm{PSU}_n(q)$ là nhóm thương của nó theo nhóm các ma trận vô hướng của nó.
3. **Nhóm trực giao hữu hạn** $\mathrm{O}_{2m}^\varepsilon(q)$ là nhóm các phép đẳng cự của một dạng toàn phương loại $\varepsilon$ trên $\mathbb{F}_q^{2m}$. Với số chiều lẻ, $\mathrm{O}_{2m+1}(q)$ ứng với một dạng toàn phương không suy biến trên $\mathbb{F}_q^{2m+1}$.

Các nhóm này, các nhóm $\mathrm{GL}_n(q)$, và các nhóm mà ta nhận được từ chúng bằng cách lấy nhóm con hoán tử và lấy thương theo các vô hướng, là các **nhóm cổ điển hữu hạn**.
:::

Với $q$ lẻ, hai dạng trong số chiều lẻ là bội của nhau, nên chúng có cùng các phép đẳng cự. Các nhóm unita gồm các ma trận trên $\mathbb{F}_{q^2}$, nên một số cuốn sách viết $\mathrm{U}_n(q^2)$.

Để tìm cấp, ta làm theo phép đếm của @ex:liet-order-720. Ta cần số các cặp hyperbolic.

::: lemma lem:liet-isotropic-count (Các vectơ đẳng hướng) {lean="none: không có trong Mathlib"}
Cho $V$ là một không gian có số chiều $n$ với một dạng không suy biến. Gọi $I$ là số các vectơ đẳng hướng, và $J$ là số các vectơ $f$ tạo thành một cặp hyperbolic $(e, f)$ với một vectơ đẳng hướng $e$ cho trước. Hai số này như sau.

| dạng | $I$ | $J$ |
| --- | --- | --- |
| thay phiên, $n = 2m$ | $q^{2m} - 1$ | $q^{2m-1}$ |
| Hermite | $(q^n - (-1)^n)(q^{n-1} - (-1)^{n-1})$ | $q^{2n-3}$ |
| toàn phương, $n = 2m$, loại $\varepsilon$ | $(q^m - \varepsilon)(q^{m-1} + \varepsilon)$ | $q^{2m-2}$ |
| toàn phương, $n = 2m + 1$ | $q^{2m} - 1$ | $q^{2m-1}$ |

Trong các công thức, $\varepsilon$ thay cho $1$ hoặc $-1$.
:::

::: proof
*Số $I$.* Với dạng thay phiên, mọi vectơ khác không đều được tính. Với các dạng toàn phương, $I = Z(V) - 1$ với $Z(V)$ lấy từ @eq:liet-zeros, và $q^{2m-1} + \varepsilon q^m - \varepsilon q^{m-1} - 1$ là tích trong bảng.

Cho $V_n$ là một không gian Hermite có số chiều $n$ với một cơ sở trực chuẩn $u_1, \dots, u_n$, và cho $Z_n$ là số các $v \in V_n$ với $B(v, v) = 0$, kể cả vectơ không. Viết $v = w + au_n$ với $w \in V_{n-1} = \langle u_1, \dots, u_{n-1} \rangle$. Khi đó $B(v, v) = B(w, w) + a\bar a$. Nếu $B(w, w) = 0$, thì chỉ có $a = 0$ cho giá trị 0. Với mỗi $w$ trong số còn lại có $q + 1$ giá trị của $a$. Vậy $Z_n = Z_{n-1} + (q + 1)(q^{2n-2} - Z_{n-1}) = (q + 1)q^{2n-2} - qZ_{n-1}$. Với $Z_1 = 1$, bằng quy nạp ta được $Z_n = q^{2n-1} + (-1)^n(q^n - q^{n-1})$, và $I = Z_n - 1$ là tích trong bảng.

*Số $J$.* Cho $A$ là tập các $w \in V$ với $B(e, w) = 1$. Nó có $q^{n-1}$ phần tử, hoặc $q^{2(n-1)}$ phần tử trong trường hợp Hermite. Nó là hợp của các tập $\{w + ae\}$, trong đó $a$ chạy qua trường. Trong trường hợp thay phiên, mọi phần tử của $A$ đều đẳng hướng. Trong trường hợp toàn phương, $Q(w + ae) = Q(w) + a$, nên mỗi tập trong $q^{n-2}$ tập chứa đúng một vectơ đẳng hướng. Trong trường hợp Hermite, $B(w + ae, w + ae) = B(w, w) + a + \bar a$ bằng 0 với $q$ giá trị của $a$. Có $q^{2n-4}$ tập, và ta được $q^{2n-3}$ vectơ.
:::

::: theorem thm:liet-orders (Cấp của các nhóm cổ điển) {lean="none: không có trong Mathlib"}
Với $m, n \ge 1$
$$
\begin{aligned}
|\mathrm{Sp}_{2m}(q)| &= q^{m^2}\prod_{i=1}^{m}(q^{2i} - 1), \\
|\mathrm{GU}_n(q)| &= q^{n(n-1)/2}\prod_{i=1}^{n}(q^i - (-1)^i), \qquad |\mathrm{SU}_n(q)| = \frac{|\mathrm{GU}_n(q)|}{q + 1}, \\
|\mathrm{O}_{2m}^\varepsilon(q)| &= 2q^{m(m-1)}(q^m - \varepsilon)\prod_{i=1}^{m-1}(q^{2i} - 1), \\
|\mathrm{O}_{2m+1}(q)| &= \gcd(2, q - 1)\,q^{m^2}\prod_{i=1}^{m}(q^{2i} - 1) .
\end{aligned}
$$ {#eq:liet-orders}
Hơn nữa, $|\mathrm{PSp}_{2m}(q)| = |\mathrm{Sp}_{2m}(q)|/\gcd(2, q - 1)$ và $|\mathrm{PSU}_n(q)| = |\mathrm{SU}_n(q)|/\gcd(n, q + 1)$.
:::

::: proof
Cho $G$ là nhóm đẳng cự của $V$, và giả sử có một cặp hyperbolic. Theo @cor:liet-witt, $G$ bắc cầu trên $IJ$ cặp hyperbolic. Nhóm con ổn định của $(e, f)$ giữ nguyên không gian $V' = \{e, f\}^\perp$. Phép thu hẹp lên $V'$ là một đẳng cấu từ nhóm con ổn định này lên nhóm đẳng cự của $V'$. Thật vậy, $V = \langle e, f \rangle \oplus V'$, và mỗi phép đẳng cự của $V'$ mở rộng được bằng ánh xạ đồng nhất trên $e$ và $f$. Theo @lem:liet-hyperbolic và @thm:liet-forms, dạng trên $V'$ là không suy biến, thuộc cùng trường hợp và cùng loại, trong số chiều $n - 2$. Vậy $|G| = I \cdot J \cdot |G'|$, trong đó $G'$ là nhóm đẳng cự của $V'$. Nếu $V' = 0$, thì $|G'| = 1$. Ta nhân các nhân tử của @lem:liet-isotropic-count với nhau, như trong @fig:liet-orders.

*Các nhóm symplectic.* Nhân tử ứng với số chiều $2i$ là $(q^{2i} - 1)q^{2i-1}$, và $1 + 3 + \cdots + (2m - 1) = m^2$.

*Các nhóm unita.* Nhân tử ứng với số chiều $i$ là $(q^i - (-1)^i)(q^{i-1} - (-1)^{i-1}) \cdot q^{(i-1)+(i-2)}$. Đó là tích của hai nhân tử ứng với $i$ và $i - 1$ trong @eq:liet-orders. Với $n = 1$, nhóm gồm các $a \in \mathbb{F}_{q^2}$ với $a\bar a = 1$. Nó có $q + 1$ phần tử, như trong công thức. Với $n$ bất kỳ, cho $M$ là ma trận của $g \in \mathrm{GU}_n(q)$ trong một cơ sở trực chuẩn. Khi đó $\overline{M}^{\,T}M = 1$, nên $a = \det M$ thỏa mãn $a\bar a = 1$. Mọi $a$ như thế đều xuất hiện, chẳng hạn từ ma trận đường chéo với các phần tử $a, 1, \dots, 1$. Vậy $\mathrm{SU}_n(q)$ có chỉ số $q + 1$.

*Các nhóm trực giao trong số chiều $2m$.* Nhân tử ứng với số chiều $2i$ là $(q^i - \varepsilon)(q^{i-1} + \varepsilon)q^{2i-2}$. Với $\varepsilon = +$, ta nhân trên $i = 1, \dots, m$. Các nhân tử $(q^i - 1)(q^i + 1)$ với $i < m$ cho $q^{2i} - 1$, và nhân tử 2 là $q^0 + 1$. Với $\varepsilon = -$, không gian cuối cùng là mặt phẳng không đẳng hướng, và ta lấy nó là $\mathbb{F}_{q^2}$ với chuẩn $N$. Có $q + 1$ phép nhân với một $a$ có $N(a) = 1$, và chúng là các phép đẳng cự. Chúng bắc cầu trên các vectơ có chuẩn 1. Cho $g$ là một phép đẳng cự với $g(1) = 1$, và cho $z \in \mathbb{F}_{q^2}$. Khi đó $g(z)$ và $z$ có cùng chuẩn và có cùng giá trị của dạng cực với 1, là $z + \bar z$. Vậy $g(z)$ là một nghiệm của $X^2 - (z + \bar z)X + z\bar z$, và $g(z) \in \{z, \bar z\}$. Cố định một $z \notin \mathbb{F}_q$. Vì $g$ là tuyến tính, nó là ánh xạ đồng nhất hoặc ánh xạ $z \mapsto \bar z$. Vậy cấp là $2(q + 1)$. Tích của nó với các nhân tử ứng với $i = 2, \dots, m$ là tích đã phát biểu.

*Các nhóm trực giao trong số chiều $2m + 1$.* Nhân tử ứng với số chiều $2i + 1$ là $(q^{2i} - 1)q^{2i-1}$. Trong số chiều 1, các phép đẳng cự là các phép nhân với một $a$ có $a^2 = 1$, và có $\gcd(2, q - 1)$ số $a$ như thế.

*Các nhóm thương.* Vô hướng $\lambda$ bảo toàn một dạng thay phiên khi và chỉ khi $\lambda^2 = 1$, và đó là các vô hướng thuộc $\{1, -1\}$. Nó thuộc $\mathrm{SU}_n(q)$ khi và chỉ khi $\lambda^{q+1} = 1$ và $\lambda^n = 1$. Trong nhóm cyclic $\mathbb{F}_{q^2}^\times$ có $\gcd(n, q + 1)$ phần tử như thế.
:::

::: figure fig:liet-orders {fig=a15-liet-orders width=0.92}
Các cách chọn trong chứng minh. Ở trên: với $\mathrm{Sp}_4(3)$, có $80 \cdot 27$ cặp hyperbolic trong số chiều 4, rồi có $8 \cdot 3$ cặp trong số chiều 2. Ở dưới: với $\mathrm{O}_4^-(2)$, có $5 \cdot 4$ cặp. Sau đó còn lại một mặt phẳng không đẳng hướng, và nó có 6 phép đẳng cự.
:::

::: example ex:liet-small-orders (Một số cấp nhỏ)
Định lý cho các con số sau đây.

- $|\mathrm{Sp}_4(2)| = 2^4 \cdot 3 \cdot 15 = 720$, như ta đã đếm trong Mục 9.1.
- $|\mathrm{Sp}_4(3)| = 3^4 \cdot 8 \cdot 80 = 51840$, và $|\mathrm{PSp}_4(3)| = 25920$.
- $|\mathrm{PSU}_3(3)| = |\mathrm{SU}_3(3)| = 3^3 \cdot 8 \cdot 28 = 6048$, vì $\gcd(3, 4) = 1$.
- $|\mathrm{PSU}_4(2)| = |\mathrm{SU}_4(2)| = 2^6 \cdot 3 \cdot 9 \cdot 15 = 25920$.
- $|\mathrm{O}_4^-(2)| = 2 \cdot 2^2 \cdot 5 \cdot 3 = 120$ và $|\mathrm{O}_4^+(2)| = 2 \cdot 2^2 \cdot 3 \cdot 3 = 72$.
- $|\mathrm{O}_6^+(2)| = 2 \cdot 2^6 \cdot 7 \cdot 3 \cdot 15 = 40320 = 8!$.

Mục 9.7 giải thích $6!$ và $8!$. Với $q$ chẵn, cấp của $\mathrm{O}_{2m+1}(q)$ và cấp của $\mathrm{Sp}_{2m}(q)$ bằng nhau. Bước 5 trong chứng minh của @thm:liet-witt cho lý do: $g \mapsto \tilde g$ là một đẳng cấu giữa hai nhóm.
:::

Từ các cấp này, ta cũng đếm được số các dạng. Số các dạng cùng loại trên một không gian cố định bằng $|\mathrm{GL}_n(q)|$ chia cho cấp của nhóm đẳng cự. Trên $\mathbb{F}_2^2$ có $6/2 = 3$ dạng toàn phương loại $+$ và $6/6 = 1$ dạng loại $-$, như trong @ex:liet-two-planes.

::: check chk:liet-orders
1. Một dạng Hermite không suy biến trên $\mathbb{F}_4^3$ có bao nhiêu điểm đẳng hướng? Cấp của $\mathrm{PSU}_3(2)$ là bao nhiêu?
2. Tính cấp của $\mathrm{O}_3(3)$ và so sánh nó với $|\mathrm{PGL}_2(3)|$.
3. Tính cấp của $\mathrm{O}_4^+(3)$ và của $\mathrm{O}_4^-(3)$. Có bao nhiêu dạng toàn phương thuộc mỗi loại trên $\mathbb{F}_3^4$?
:::
