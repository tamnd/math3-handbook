---
title: Mệnh đề đảo và phép phản xạ
source: content/N5-complex-analysis/08-harmonic/06-harm-reflection.md
source_hash: "5ec70e9d"
translator: agent
reviewed_by: ""
---

Hàm điều hòa có tính chất giá trị trung bình. Mục này chứng minh mệnh đề đảo, và dùng nó để thác triển các hàm điều hòa và hàm chỉnh hình qua một đường thẳng.

## Giá trị trung bình làm cho một hàm điều hòa

::: theorem thm:harm-mean-value-converse (Đảo của định lý giá trị trung bình) {lean="none: rests on thm:harm-dirichlet-disc"}
Cho $u$ liên tục trên một tập mở $U$ và có tính chất giá trị trung bình. Khi đó $u$ điều hòa trên $U$.
:::

::: proof
Cho $\bar D(a, r) \subseteq U$. Theo @thm:harm-dirichlet-disc, chuyển sang đĩa $D(a, r)$, có một hàm $w$ liên tục trên $\bar D(a, r)$, điều hòa trên $D(a, r)$ và bằng $u$ trên đường tròn. Đặt $h = u - w$. Hàm này liên tục trên $\bar D(a, r)$, bằng $0$ trên đường tròn, và có tính chất giá trị trung bình trên $D(a, r)$, vì $u$ và $w$ có tính chất đó.

Gọi $M$ là giá trị lớn nhất của $h$ trên $\bar D(a, r)$, và giả sử $M > 0$. Khi đó tập $E = \{ z \in D(a, r) : h(z) = M \}$ khác rỗng, và nó đóng trong $D(a, r)$. Nó cũng mở. Tại $b \in E$, trung bình của $M - h \ge 0$ trên mỗi đường tròn nhỏ quanh $b$ bằng $0$, nên $h = M$ trên một đĩa nhỏ quanh $b$. Vì $D(a, r)$ liên thông, $E = D(a, r)$, và do tính liên tục $h = M$ trên đường tròn. Điều này mâu thuẫn với $h = 0$ ở đó. Vậy $h \le 0$, và tương tự $h \ge 0$. Do đó $u = w$ trên $D(a, r)$, và $u$ điều hòa ở đó.
:::

Định lý cho một chứng minh thứ hai rằng giới hạn đều địa phương của các hàm điều hòa là hàm điều hòa: tính chất giá trị trung bình được bảo toàn qua giới hạn. Nó cũng làm cho tính điều hòa dễ kiểm tra qua một đường thẳng, nơi ta chưa biết trước các đạo hàm của hàm.

## Phản xạ các hàm điều hòa

Cho $U$ là một miền đối xứng qua trục thực: $z \in U$ khi và chỉ khi $\bar z \in U$. Đặt $U^+ = \{ z \in U : \operatorname{Im} z > 0 \}$, $U^- = \{ z \in U : \operatorname{Im} z < 0 \}$ và $I = U \cap \mathbb{R}$. @fig:harm-reflection cho thấy một miền như vậy.

::: figure fig:harm-reflection {fig=n5-harm-reflection width=0.5}
Một miền $U$ đối xứng qua trục thực. Phần trên $U^+$ và phần dưới $U^-$ là ảnh gương của nhau, và chúng gặp nhau dọc theo đoạn $I$ của trục thực, vẽ đậm. Một điểm $z \in U^+$ và điểm đối xứng $\bar z \in U^-$ của nó được đánh dấu. Hàm phản xạ tại $\bar z$ là $-v(z)$ với một hàm điều hòa $v$, và là $\overline{f(z)}$ với một hàm chỉnh hình $f$.
:::

::: theorem thm:harm-schwarz-reflection (Nguyên lý phản xạ Schwarz) {lean="none: rests on thm:harm-mean-value-converse"}
Cho $U$, $U^+$, $U^-$ và $I$ như trên.

1. Cho $v$ liên tục trên $U^+ \cup I$, điều hòa trên $U^+$, và bằng $0$ trên $I$. Khi đó hàm $V$ với $V = v$ trên $U^+ \cup I$ và $V(z) = -v(\bar z)$ trên $U^-$ điều hòa trên $U$.
2. Cho $f$ liên tục trên $U^+ \cup I$, chỉnh hình trên $U^+$, và nhận giá trị thực trên $I$. Khi đó hàm $F$ với $F = f$ trên $U^+ \cup I$ và $F(z) = \overline{f(\bar z)}$ trên $U^-$ chỉnh hình trên $U$.
:::

::: proof
1. Hai phần của $V$ đều bằng $0$ trên $I$, nên $V$ liên tục trên $U$. Trên $U^-$ hàm $V$ điều hòa, vì phép phản xạ $(x, y) \mapsto (x, -y)$ không thay đổi toán tử Laplace. Vậy $V$ có tính chất giá trị trung bình tại các điểm của $U^+$ và $U^-$. Cho $a \in I$ và $D(a, \rho) \subseteq U$. Với $0 < r < \rho$ điểm $a + re^{-it}$ là điểm đối xứng của $a + re^{it}$, nên $V(a + re^{-it}) = -V(a + re^{it})$. Tích phân của $V(a + re^{it})$ trên $(\pi, 2\pi)$ triệt tiêu tích phân trên $(0, \pi)$, và trung bình bằng $0 = V(a)$. Theo @thm:harm-mean-value-converse, $V$ điều hòa trên $U$.

2. Hàm $F$ chỉnh hình trên $U^+$, và trên $U^-$ theo @exr:harm-reflection-proof. Cho $a \in I$ và $D = D(a, \rho) \subseteq U$. Phần 1 áp dụng cho $v = \operatorname{Im} f$ và cho một hàm điều hòa $V$ trên $U$ với $V(\bar z) = -V(z)$. Theo @thm:harm-conjugate-exists có một hàm chỉnh hình $h$ trên $D$ với $\operatorname{Re} h = V$. Đặt $G = ih$, sao cho $\operatorname{Im} G = V$.

Trên $D \cap U^+$, $G - f$ chỉnh hình với phần ảo bằng $0$, nên nó là một hằng số thực (@prop:hol-modulus-constant). Thay đổi $G$ bởi hằng số này; khi đó $G = f$ trên $D \cap U^+$. Hàm $\tilde G(z) = \overline{G(\bar z)}$ chỉnh hình trên $D$ với $\operatorname{Im} \tilde G(z) = -V(\bar z) = V(z)$. Vậy $G - \tilde G$ là một hằng số thực trên $D$, và tại $z = a$ nó bằng $2i \operatorname{Im} G(a) = 2i V(a) = 0$. Do đó $G(z) = \overline{G(\bar z)}$ trên $D$. Trên $D \cap U^-$ điều này cho $G(z) = \overline{f(\bar z)} = F(z)$, và trên $D \cap I$ ta có $G = F$ do tính liên tục. Vậy $F = G$ chỉnh hình trên $D$.
:::

Phần 2 là **nguyên lý phản xạ** ở dạng thông thường. Một hàm chỉnh hình ở một phía của một đoạn thẳng và nhận giá trị thực trên đoạn đó thì thác triển được qua đoạn đó. Trong Chương 9 các ánh xạ Möbius đưa trục thực thành các đường tròn, và khi đó nguyên lý này phản xạ các hàm qua các cung tròn.

::: example ex:harm-reflect-real (Các hàm thực trên trục thực)
Cho $f$ là hàm nguyên và nhận giá trị thực trên $\mathbb{R}$. Khi đó $g(z) = \overline{f(\bar z)}$ là hàm nguyên theo phần 2 và bằng $f$ trên $\mathbb{R}$. Theo [[identity-theorem|định lý đồng nhất]], $f(\bar z) = \overline{f(z)}$ với mọi $z$. Với $f = \sin$ điều này cho $\sin \bar z = \overline{\sin z}$. Vậy các không điểm và các giá trị của một hàm như vậy đi thành từng cặp liên hợp.
:::

Một ví dụ thứ hai cho thấy tại sao giả thiết “thực trên $I$” được dùng. Hàm $f(z) = \sqrt z$, với nhánh chính, liên tục trên nửa mặt phẳng trên đóng và chỉnh hình trên nửa mặt phẳng trên mở. Nó nhận giá trị thực trên $[0, \infty)$ nhưng không trên $(-\infty, 0)$. Nguyên lý này thác triển nó qua nửa trục thực dương, thành nhánh chính trên mặt phẳng có vết cắt, nhưng không qua nửa trục thực âm.

::: check chk:harm-reflection
1. Cho $v = \operatorname{Im}(z^2) = 2xy$ trên nửa mặt phẳng trên. Hàm phản xạ $V$ trên nửa mặt phẳng dưới là gì?
2. Cho $f$ chỉnh hình trên nửa đĩa trên $\{ z \in \mathbb{D} : \operatorname{Im} z > 0 \}$, liên tục tới $(-1, 1)$ và nhận giá trị thực ở đó. Chứng tỏ rằng nếu $f$ có vô số không điểm trên $[-1/2, 1/2]$ thì $f = 0$.
3. Tại sao không thể kiểm tra tính chất giá trị trung bình tại các điểm của $I$ bằng các đạo hàm của $V$?
:::
