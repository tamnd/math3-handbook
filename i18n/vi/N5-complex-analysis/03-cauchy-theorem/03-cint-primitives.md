---
title: Nguyên hàm
source: content/N5-complex-analysis/03-cauchy-theorem/03-cint-primitives.md
source_hash: "5f8a5d57"
translator: agent
reviewed_by: ""
---

Trên một khoảng, mọi hàm liên tục đều có một [[antiderivative|nguyên hàm]], và tích phân của nó là hiệu của hai giá trị của nguyên hàm. Trong mặt phẳng, một hàm phức liên tục không nhất thiết có nguyên hàm. Mục này chứng tỏ rằng nguyên hàm tồn tại khi và chỉ khi các tích phân dọc các đường cong đóng triệt tiêu.

## Tích phân của đạo hàm

::: definition def:cint-primitive (Nguyên hàm)
Cho $U \subseteq \mathbb{C}$ mở, và cho $f \colon U \to \mathbb{C}$ liên tục. Một **nguyên hàm** của $f$ trên $U$ là một hàm chỉnh hình $F \colon U \to \mathbb{C}$ với $F' = f$ trên $U$.
:::

::: lean def:cint-primitive
:::

Trên một miền, hai nguyên hàm của $f$ sai khác nhau một hằng số, vì hiệu của chúng có đạo hàm $0$ (@thm:hol-zero-derivative). Mỗi đa thức có một nguyên hàm trên $\mathbb{C}$, và mỗi chuỗi lũy thừa cũng vậy bên trong đĩa hội tụ của nó, nhờ lấy tích phân từng số hạng (@thm:cps-holomorphic). Với một số nguyên $n \ne -1$, hàm $z^{n+1}/(n+1)$ là một nguyên hàm của $z^n$, trên $\mathbb{C}$ khi $n \ge 0$ và trên $\mathbb{C} \setminus \{0\}$ khi $n \le -2$. Một nhánh của lôgarit trên một miền là một nguyên hàm của $1/z$ ở đó (@def:cps-branch-log).

::: theorem thm:cint-primitive-integral (Tích phân của đạo hàm)
Cho $f$ có một nguyên hàm $F$ trên một tập mở $U$, và cho $\gamma \colon [a, b] \to U$ là một đường cong trơn từng khúc. Khi đó
$$ \int_\gamma f(z) \, dz = F(\gamma(b)) - F(\gamma(a)) . $$ {#eq:cint-primitive-integral}
Nói riêng $\oint_\gamma f(z) \, dz = 0$ với mỗi đường cong đóng $\gamma$ trong $U$.
:::

::: proof
Trên một khúc $[t_{j-1}, t_j]$ mà $\gamma$ thuộc lớp $C^1$, quy tắc dây chuyền cho $\frac{d}{dt} F(\gamma(t)) = f(\gamma(t)) \gamma'(t)$. Định lý cơ bản của giải tích, áp dụng cho phần thực và phần ảo, cho
$$ \int_{t_{j-1}}^{t_j} f(\gamma(t)) \, \gamma'(t) \, dt = F(\gamma(t_j)) - F(\gamma(t_{j-1})) . $$
Tổng theo $j$ rút gọn liên tiếp thành $F(\gamma(b)) - F(\gamma(a))$.
:::

::: lean thm:cint-primitive-integral
:::

Đây là định lý gradient của N2 (@thm:gradient-theorem) ở dạng phức. Với nó, tích phân của $z^2$ dọc mọi đường cong từ $0$ tới $1 + i$ bằng $\frac{(1 + i)^3}{3} = \frac{-2 + 2i}{3}$.

::: example ex:cint-no-log (Hàm 1/z không có nguyên hàm trên mặt phẳng thủng)
Theo @prop:cint-circle-powers, $\oint_{C(0,1)} dz/z = 2\pi i \ne 0$. Vậy $1/z$ không có nguyên hàm trên $\mathbb{C} \setminus \{0\}$, và không có nhánh nào của lôgarit trên toàn bộ $\mathbb{C} \setminus \{0\}$. Đây là @prop:cps-no-global-log, giờ được chứng minh bằng một tích phân. Trên mặt phẳng có vết cắt $\mathbb{C} \setminus (-\infty, 0]$ lôgarit chính là một nguyên hàm của $1/z$, và đường tròn cắt qua vết cắt.
:::

## Chiều ngược lại

Một hàm liên tục mà các tích phân dọc các đường cong đóng triệt tiêu thì có một nguyên hàm, là tích phân từ một điểm cố định tới $z$. Bổ đề tiếp theo tính đạo hàm của nó.

::: lemma lem:cint-derivative-integral (Một thương sai phân)
Cho $f$ liên tục trên một tập mở $U$, cho $z \in U$, và cho $D(z, \delta) \subseteq U$. Giả sử $F \colon U \to \mathbb{C}$ thỏa
$$ F(z + h) - F(z) = \int_{[z, z + h]} f(w) \, dw \qquad (|h| < \delta) . $$ {#eq:cint-increment}
Khi đó $F'(z) = f(z)$.
:::

::: proof
Vì $\int_{[z, z+h]} dw = h$, ta có $f(z) h = \int_{[z, z + h]} f(z) \, dw$. Vậy
$$ \Big| \frac{F(z + h) - F(z)}{h} - f(z) \Big| = \frac{1}{|h|} \Big| \int_{[z, z + h]} \big( f(w) - f(z) \big) \, dw \Big| \le \max_{w \in [z, z + h]} |f(w) - f(z)| , $$
theo ước lượng theo độ dài trên đoạn thẳng có độ dài $|h|$. Vế phải dần tới $0$ khi $h \to 0$, vì $f$ liên tục tại $z$.
:::

::: lean lem:cint-derivative-integral
:::

::: theorem thm:cint-primitive-exists (Sự tồn tại của nguyên hàm) {lean="none: needs a primitive defined by integrals along polygons in a region; Mathlib has primitives only on discs"}
Cho $U$ là một miền, và cho $f \colon U \to \mathbb{C}$ liên tục. Các điều sau tương đương.

1. Hàm $f$ có một nguyên hàm trên $U$.
2. Tích phân của $f$ dọc mỗi đường cong đóng trơn từng khúc trong $U$ bằng $0$.
3. Tích phân của $f$ dọc mỗi đường gấp khúc đóng trong $U$ bằng $0$.
:::

::: proof
Phần 1 kéo theo phần 2 theo @thm:cint-primitive-integral, và phần 3 là một trường hợp riêng của phần 2.

Giả sử có phần 3, và cố định $z_0 \in U$. Vì $U$ mở và liên thông, với mỗi $z \in U$ có một đường gấp khúc $P_z$ trong $U$ từ $z_0$ tới $z$ (@thm:mcon-open-path-connected). Đặt $F(z) = \int_{P_z} f(w) \, dw$. Nếu $Q$ là một đường gấp khúc khác trong $U$ từ $z_0$ tới $z$, thì $P_z$ nối với $-Q$ là một đường gấp khúc đóng trong $U$. Theo phần 3 tích phân của nó bằng $0$, nên $Q$ cho cùng giá trị, và $F$ được định nghĩa tốt.

Cho $z \in U$ và $D(z, \delta) \subseteq U$. Với $|h| < \delta$ đoạn thẳng $[z, z + h]$ nằm trong đĩa, nên $P_z$ nối với $[z, z + h]$ là một đường gấp khúc từ $z_0$ tới $z + h$. Do đó $F(z + h) = F(z) + \int_{[z, z + h]} f$, và @lem:cint-derivative-integral cho $F'(z) = f(z)$.
:::

Chứng minh cho nhiều hơn thế. Nếu $U$ có hình sao đối với một điểm $c$ (@def:star-shaped), ta có thể lấy đoạn thẳng $[c, z]$ làm $P_z$. Khi đó chứng minh chỉ cần các tích phân dọc biên của các tam giác có một đỉnh tại $c$. Chứng minh định lý Cauchy trong @sec:cint-disc dùng dạng này.

::: corollary cor:cint-primitive-star (Nguyên hàm trên tập hình sao)
Cho $U$ mở và có hình sao đối với $c$, và cho $f$ liên tục trên $U$. Giả sử $\oint_{\partial T} f(z) \, dz = 0$ với mỗi tam giác $T \subseteq U$ có $c$ là một đỉnh. Khi đó $F(z) = \int_{[c, z]} f(w) \, dw$ là một nguyên hàm của $f$ trên $U$.
:::

::: proof
Cho $z \in U$ và $D(z, \delta) \subseteq U$, và cho $|h| < \delta$. Tam giác $T$ với các đỉnh $c$, $z$ và $z + h$ nằm trong $U$. Mỗi điểm của nó nằm trên một đoạn thẳng từ $c$ tới một điểm của $[z, z + h]$, và $U$ chứa các đoạn thẳng này. Biên $[c, z, z + h, c]$ có tích phân bằng $0$, nên
$$ F(z + h) = \int_{[c, z + h]} f = \int_{[c, z]} f + \int_{[z, z + h]} f = F(z) + \int_{[z, z + h]} f . $$
Theo @lem:cint-derivative-integral, $F'(z) = f(z)$.
:::

::: lean cor:cint-primitive-star
:::

::: check chk:cint-primitives
1. Tính $\int_\gamma (3z^2 - 2z) \, dz$ dọc một đường cong bất kỳ từ $1$ tới $2i$.
2. $1/z^2$ có nguyên hàm trên $\mathbb{C} \setminus \{0\}$ không? $1/z$ thì sao?
3. Trong chứng minh của @thm:cint-primitive-exists, tính liên thông của $U$ được dùng ở đâu?
:::
