---
title: "Bài tập"
source: content/F8-model-theory/06-real-closed-fields/exercises.md
source_hash: "3b98d537"
translator: agent
reviewed_by: ""
---

::: exercise exr:rcfm-cubic-chain {level=1}
Tính dãy Sturm của $x^3 + x + 1$. Tìm $V(-\infty)$ và $V(+\infty)$, rồi dùng chúng để tìm số nghiệm thực. Tìm hai số nguyên $a < b$ với $b = a + 1$ sao cho nghiệm nằm trong $(a, b)$.
:::

::: exercise exr:rcfm-finite-fields {level=1}
Cho $\mathbb{F}_q$ là một trường hữu hạn.

1. Chỉ ra rằng nếu $q$ lẻ thì $\mathbb{F}_q$ có nhiều hơn $q / 2$ bình phương.
2. Chỉ ra rằng $-1$ là một tổng của hai bình phương trong $\mathbb{F}_q$. Gợi ý: so sánh hai tập $\{a^2\}$ và $\{-1 - b^2\}$.
:::

::: exercise exr:rcfm-orders-q {level=1}
Chỉ ra rằng trường $\mathbb{Q}$ có đúng một thứ tự. Gợi ý: trong mỗi thứ tự, $n \cdot 1 > 0$ với mỗi số nguyên $n \geq 1$.
:::

::: exercise exr:rcfm-disc-square {level=1}
Cho $r$ và $s$ là các tham số. Viết mệnh đề “hình tròn $x^2 + y^2 \leq r^2$ nằm trong hình vuông $-s \leq x \leq s$, $-s \leq y \leq s$” thành một công thức của $\mathcal{L}_{\mathrm{or}}$. Tìm một công thức không có lượng từ tương đương với công thức ấy trong mỗi trường đóng thực, và chứng minh sự tương đương.
:::

::: exercise exr:rcfm-fourth-root {level=2}
Cho $K = \mathbb{Q}(\alpha)$ với $\alpha^4 = 2$, trong đó $x^4 - 2$ là bất khả quy trên $\mathbb{Q}$.

1. Cho $<$ là một thứ tự của $K$. Chỉ ra rằng có một phép nhúng trường $K \to \mathbb{R}$ bảo toàn thứ tự. Gợi ý: một bao đóng thực của $(K, <)$ và @cor:rcfm-algebraic-part.
2. Chỉ ra rằng $K$ có đúng hai thứ tự, và rằng $\alpha > 0$ trong thứ tự này, còn $\alpha < 0$ trong thứ tự kia.
:::

::: exercise exr:rcfm-infinite-element {level=2}
Tìm một trường đóng thực $R$ có một phần tử $t$ sao cho $t > n$ với mỗi số nguyên $n$. Sau đó đưa ra một chứng minh thứ hai bằng định lý compact.
:::

::: exercise exr:rcfm-rolle {level=2}
Cho $R$ là một trường đóng thực, $p \in R[x]$ và $a < b$ trong $R$.

1. (Rolle) Nếu $p(a) = p(b)$ thì $p'(t) = 0$ với một $t \in (a, b)$ nào đó. Gợi ý: nếu $p$ khác hằng, lấy hai nghiệm kề nhau của $p - p(a)$ trong $[a, b]$, rồi phân tích thành nhân tử.
2. (Giá trị trung bình) Có $t \in (a, b)$ với $p(b) - p(a) = p'(t) (b - a)$.
3. Nếu $p'(t) > 0$ với mọi $t \in (a, b)$ thì $p(u) < p(v)$ với mọi $u < v$ trong $[a, b]$.

Không dùng giới hạn hay tính đầy đủ của $\mathbb{R}$.
:::

::: exercise exr:rcfm-two-roots {level=2}
Khử các lượng từ khỏi công thức “$x^2 + px + q$ có hai nghiệm phân biệt trong khoảng $(0, 1)$” với các biến $p$ và $q$, trên một trường đóng thực. Trước hết hãy viết công thức có lượng từ.
:::

::: exercise exr:rcfm-integers {level=2}
Chỉ ra rằng các tập $\mathbb{Z}$, $\mathbb{N}$ và $\mathbb{Q}$ không định nghĩa được với tham số trong trường sắp thứ tự $\mathbb{R}$.
:::

::: exercise exr:rcfm-components {level=2}
Cho $S \subseteq \mathbb{R}$ là một tập nửa đại số. Chỉ ra rằng $S$ có hữu hạn thành phần liên thông, và mỗi thành phần là một điểm hoặc một khoảng.
:::

::: exercise exr:rcfm-distance {level=2}
Cho $R$ là một trường đóng thực.

1. Chỉ ra rằng mỗi tập con khác rỗng định nghĩa được của $R$ mà có cận dưới đều có cận dưới lớn nhất trong $R$.
2. Cho $S \subseteq R^n$ là một tập nửa đại số khác rỗng. Với $x \in R^n$, gọi $d(x)$ là cận dưới lớn nhất của các số $\sqrt{(x_1 - y_1)^2 + \dots + (x_n - y_n)^2}$ với $y \in S$. Chỉ ra rằng $d(x)$ tồn tại và hàm $d$ là nửa đại số, nghĩa là đồ thị của $d$ là nửa đại số.
:::

::: exercise exr:rcfm-one-variable {level=2}
Cho $R$ là một trường đóng thực, và giả sử $p \in R[x]$ thỏa mãn $p(a) \geq 0$ với mọi $a \in R$. Chỉ ra rằng $p = g^2 + h^2$ với $g, h \in R[x]$. Gợi ý: phần 3 của @chk:rcfm-closed, và đồng nhất thức $(a^2 + b^2)(c^2 + d^2) = (ac - bd)^2 + (ad + bc)^2$.
:::

::: exercise exr:rcfm-real-algebraic {level=2}
Cho $A$ là tập các số thực đại số trên $\mathbb{Q}$.

1. Chỉ ra trực tiếp từ điều kiện 2 của @thm:rcfm-equivalents rằng $A$ là một trường đóng thực.
2. Chỉ ra rằng $A$ đếm được, và $A \preccurlyeq \mathbb{R}$ xét như các trường sắp thứ tự.
3. Có phải mỗi câu của $\mathcal{L}_{\mathrm{or}}$ với tham số trong $A$ mà đúng trong $\mathbb{R}$ thì cũng đúng trong $A$ không?
:::

::: exercise exr:rcfm-nullstellensatz {level=3}
Cho $R$ là một trường đóng thực, đặt $x = (x_1, \dots, x_n)$, và cho $f, g \in R[x]$. Giả sử $g(a) = 0$ với mỗi $a \in R^n$ thỏa mãn $f(a) = 0$. Chứng minh rằng có một số nguyên $m \geq 0$, một tổng $\sigma$ các bình phương của những đa thức trong $R[x]$ và một $h \in R[x]$ với
$$ g^{2m} + \sigma = h f . $$
Hãy theo các bước sau. Giả sử không có $m$, $\sigma$, $h$ nào như vậy.

1. Gọi $T$ là tập mọi $\sigma + hf$, với $\sigma$ là một tổng các bình phương và $h \in R[x]$. Chỉ ra rằng $T + T \subseteq T$, $T T \subseteq T$, và $-g^{2m} \notin T$ với mọi $m \geq 0$.
2. Trong số các tập $P \supseteq T$ với $P + P \subseteq P$, $P P \subseteq P$ và $-g^{2m} \notin P$ với mọi $m$, lấy một tập tối đại $P$. Chỉ ra rằng $P \cup (-P) = R[x]$.
3. Chỉ ra rằng $\mathfrak{p} = P \cap (-P)$ là một iđêan nguyên tố, với $f \in \mathfrak{p}$ và $g \notin \mathfrak{p}$.
4. Dùng $P$ để sắp thứ tự miền nguyên $R[x] / \mathfrak{p}$ và trường các thương của miền nguyên ấy. Dùng một bao đóng thực và @cor:rcfm-decidable để tìm $a \in R^n$ với $f(a) = 0$ và $g(a) \neq 0$.
:::

::: exercise exr:rcfm-field-language {level=3}
Cho $T$ là lý thuyết của trường $\mathbb{R}$ trong ngôn ngữ $\{0, 1, +, -, \cdot\}$ không có $<$.

1. Chỉ ra rằng mỗi công thức của $\mathcal{L}_{\mathrm{or}}$ tương đương trong $\mathbb{R}$ với một công thức tồn tại của ngôn ngữ các trường. Từ đó suy ra rằng $T$ là đầy đủ theo mô hình.
2. Chỉ ra rằng $T$ là bạn mô hình của lý thuyết các trường thực hình thức.
3. Tìm một công thức phổ dụng của ngôn ngữ các trường tương đương với $x \geq 0$ modulo $T$.
4. Chỉ ra rằng không có công thức không có lượng từ nào của ngôn ngữ các trường, kể cả với tham số, định nghĩa tập $[0, \infty)$ trong $\mathbb{R}$. Vậy $T$ không có tính chất khử lượng từ.
:::

::: exercise exr:rcfm-root-size {level=3}
Cho $K$ là một trường sắp thứ tự, và cho $p = x^n + c_{n-1} x^{n-1} + \dots + c_0$ với $n \geq 1$. Đặt $A = \max \{ \lvert c_0 \rvert, \dots, \lvert c_{n-1} \rvert \}$.

1. Chỉ ra rằng mỗi nghiệm $x$ của $p$ trong $K$ thỏa mãn $\lvert x \rvert < 1 + A$. Cận này chặt hơn cận trong @lem:rcfm-root-bound.
2. Giả sử $c_0 \neq 0$. Chỉ ra rằng mỗi nghiệm $x$ thỏa mãn $\lvert x \rvert > \lvert c_0 \rvert / (\lvert c_0 \rvert + B)$, với $B = \max \{1, \lvert c_1 \rvert, \dots, \lvert c_{n-1} \rvert\}$.
3. Cho $q \in \mathbb{Z}[x]$ có bậc $n$, và giả sử mọi hệ số của $q$ có giá trị tuyệt đối không quá $H$. Xét các nghiệm của $q$ trong một trường đóng thực. Tìm một cận trên cho giá trị tuyệt đối của các nghiệm này, và một cận dưới cho giá trị tuyệt đối của các nghiệm $\neq 0$, sao cho hai cận chỉ phụ thuộc vào $H$.
4. Với $n$ cố định, mệnh đề ở phần 1 là một câu của $\mathcal{L}_{\mathrm{or}}$. Hãy viết câu ấy. Vì sao một chứng minh của phần 1 chỉ cho $K = \mathbb{R}$ cũng là đủ cho mọi trường đóng thực $K$?
:::

::: exercise exr:rcfm-artin-schreier {level=4}
Cho $C$ là một trường đóng đại số, và cho $K \subseteq C$ là một trường con với $2 \leq [C : K] < \infty$. Ta chứng minh rằng $K$ là đóng thực và $C = K(i)$ với một nghiệm $i$ của $x^2 + 1$. Nói riêng, đặc số là $0$.

1. Chỉ ra rằng $C / K$ là một mở rộng Galois. Gợi ý: ở đặc số $p > 0$, so sánh $[C : K]$ với $[C^p : K^p]$, trong đó $C^p$ và $K^p$ là các tập lũy thừa bậc $p$.
2. Đặt $K' = K(i)$, và giả sử $K' \neq C$. Cho $q$ là một số nguyên tố chia hết cấp của $\operatorname{Gal}(C / K')$. Tìm một trường $F$ với $K' \subseteq F \subseteq C$ và $[C : F] = q$. Chỉ ra rằng $C / F$ là mở rộng cyclic, rằng $q$ không phải là đặc số, và rằng $F$ chứa một căn nguyên thủy bậc $q$ của đơn vị. Gợi ý: nếu $q$ là đặc số, dùng @prop:kumm-artin-schreier để viết $C = F(\beta)$ với $a = \beta^q - \beta \in F$, và xét một nghiệm $\gamma \in C$ của $x^q - x - a \beta^{q-1}$.
3. Dùng @thm:kumm-hilbert90 để chỉ ra rằng $C = F(\beta)$ với $a = \beta^q \in F$. Gọi $N$ là chuẩn của $C / F$ (@def:fext-norm-trace). Chọn $\gamma \in C$ với $\gamma^q = \beta$. Chỉ ra rằng $N(\beta) = \pm a$, và suy ra rằng $a$ là một lũy thừa bậc $q$ trong $F$. Đây là một mâu thuẫn, nên $C = K(i)$ và $i \notin K$.
4. Chỉ ra rằng mỗi tổng của hai bình phương trong $K$ là một bình phương trong $K$, và $K$ là thực hình thức. Vì sao đặc số là $0$?
5. Dùng @thm:rcfm-equivalents để kết luận rằng $K$ là đóng thực.

Tên bài báo [@artinschreier1927b] nói tới một đặc trưng của các trường đóng thực.
:::

::: exercise exr:rcfm-quintic {level=2 compute=true}
Hãy dùng gói `rcf`. Với những số nguyên $a$ nào thỏa mãn $\lvert a \rvert \leq 10$, đa thức $x^5 - ax + 1$ có đúng ba nghiệm thực? Sau đó chứng minh câu trả lời bằng tay. Gợi ý: giá trị nhỏ nhất của $x^5 - ax + 1$ trên miền $x \geq 0$ khi $a > 0$.
:::

::: exercise exr:rcfm-lean {level=2 lean=true}
Cho $K$ là một trường với một thứ tự, trong Lean là `[Field K] [LinearOrder K] [IsStrictOrderedRing K]`. Chứng minh trong Lean rằng `0 ≤ a * a` với mỗi `a : K`, và `a * a ≠ -1`. Không dùng bổ đề `mul_self_nonneg`.
:::

## Cùng trao đổi

- Một người bạn nói: “Định lý Tarski có nghĩa là một máy tính có thể chứng minh mỗi định lý đúng của hình học.” Trong câu này điều gì đúng, và còn thiếu điều gì? Hãy nghĩ tới @thm:rcfm-doubly-exponential và tới cụm từ “hình học sơ cấp”.
- *Giảng lại.* Lấy bảng của @ex:rcfm-chain và giải thích cho một người bạn vì sao $V$ giảm đi một tại một nghiệm của $p$ và không đổi tại một nghiệm của $p_1$.
- Giải thích vì sao định lý Artin (@thm:rcfm-hilbert) không đưa ra công thức nào cho các bình phương, và đồng nhất thức cho đa thức Motzkin bù đắp chỗ thiếu này trong một trường hợp như thế nào.
- Dự án: Dùng gói `rcf` để vẽ miền gồm các cặp $(p, q)$ sao cho $x^3 + px + q$ có ba nghiệm thực, bằng cách đếm nghiệm trên một lưới. So sánh biên của miền với đường cong $4p^3 + 27q^2 = 0$.
