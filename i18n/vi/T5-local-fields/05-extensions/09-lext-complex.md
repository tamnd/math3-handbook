---
title: "Bao đóng đại số không đầy đủ"
source: content/T5-local-fields/05-extensions/09-lext-complex.md
source_hash: "bf975e31"
translator: agent
reviewed_by: ""
---

Giá trị tuyệt đối của $\mathbb{Q}_p$ thác triển lên $\bar{\mathbb{Q}}_p$ theo đúng một cách. Mỗi mở rộng hữu hạn trong $\bar{\mathbb{Q}}_p$ đều đầy đủ. Hợp của chúng thì không.

::: proposition prop:lext-not-complete (Một chuỗi không có giới hạn) {lean="none: chứng minh cần các căn của đơn vị có cấp nguyên tố với p trong các mở rộng hữu hạn của số p-adic, mà thư viện này chưa phát biểu"}
Với $n \geq 1$, cho $a_n \in \bar{\mathbb{Q}}_p$ là một căn của đơn vị có cấp $p^{n!} - 1$. Chuỗi $\sum_{n \geq 1} a_np^n$ không có giới hạn trong $\bar{\mathbb{Q}}_p$. Vậy $\bar{\mathbb{Q}}_p$ không đầy đủ.
:::

::: proof
Các số hạng tiến tới $0$, nên các tổng riêng tạo thành một dãy Cauchy. Giả sử chúng có một giới hạn $\alpha \in \bar{\mathbb{Q}}_p$. Đặt $E = \mathbb{Q}_p(\alpha)$ và $d = [E : \mathbb{Q}_p]$.

**Mọi $a_n$ đều thuộc $E$.** Cho $\sigma$ là một tự đẳng cấu của $\bar{\mathbb{Q}}_p$ trên $E$. Nó bảo toàn giá trị tuyệt đối, nên nó liên tục, và
$$ 0 = \sigma(\alpha) - \alpha = \sum_{n \geq 1} \bigl( \sigma(a_n) - a_n \bigr)p^n . $$
Giả sử $\sigma(a_n) \neq a_n$ với một $n$ nào đó, và gọi $m$ là số $n$ nhỏ nhất như vậy. Các số $\sigma(a_m)$ và $a_m$ là hai nghiệm khác nhau của $x^N - 1$ với $N = p^{m!} - 1$, và đa thức này tách được modulo $p$. Vậy chúng nằm trong hai lớp khác nhau của trường thặng dư, và $\lvert \sigma(a_m) - a_m \rvert = 1$. Khi đó số hạng với $n = m$ có độ lớn $p^{-m}$, và mọi số hạng khác đều nhỏ hơn. Vậy tổng khác $0$, mâu thuẫn. Do đó mỗi $\sigma$ đều giữ nguyên mọi $a_n$. Vì $\mathbb{Q}_p$ có đặc số $0$ nên $a_n \in E$.

**Trường thặng dư quá lớn.** Lớp của $a_n$ trong trường thặng dư của $E$ cũng có cấp $p^{n!} - 1$. Vậy trường thặng dư có ít nhất $p^{n!}$ phần tử, và $n! \leq f(E/\mathbb{Q}_p) \leq d$ với mọi $n$. Điều này vô lý.
:::

Chứng minh này chỉ dùng sự tăng nhanh ở bước cuối. Mọi dãy căn của đơn vị có cấp nguyên tố cùng nhau với $p$ và không bị chặn cũng dùng được.

Vì vậy ta lấy bổ sung đầy đủ một lần nữa. Trường mới có đóng đại số không, hay ta phải bắt đầu lại? Định lý tiếp theo nói rằng quá trình kết thúc ở đây.

::: theorem thm:lext-complex (Bổ sung đầy đủ của một trường đóng đại số) {lean="none: thư viện này chỉ có phát biểu cho đặc số không"}
Cho $M$ là một trường đóng đại số với một giá trị tuyệt đối phi Archimedes. Khi đó bổ sung đầy đủ $\hat M$ của nó cũng đóng đại số.
:::

::: proof
Cho $g \in \hat M[x]$ là một đa thức bất khả quy có hệ số cao nhất 1 và có bậc $n \geq 1$. Cho $\alpha$ là một nghiệm của $g(x)$ trong một mở rộng hữu hạn của $\hat M$, với giá trị tuyệt đối trong @thm:lext-extension. Vì $M$ trù mật trong $\hat M$ nên có các đa thức $g_j \in M[x]$ bậc $n$ có hệ số cao nhất 1 với $\lVert g - g_j \rVert \to 0$. Mỗi $g_j(x)$ là tích của các nhân tử bậc nhất trên $M$. Theo @lem:lext-continuity, nó có một nghiệm $\beta_j \in M$ với
$$ \lvert \alpha - \beta_j \rvert \leq \bigl( \lVert g - g_j \rVert \cdot \max(1, \lvert \alpha \rvert)^{n - 1} \bigr)^{1/n} \to 0 . $$
Vậy $\alpha$ là giới hạn của một dãy trong $M$. Trường đầy đủ $\hat M$ đóng trong $\hat M(\alpha)$, nên $\alpha \in \hat M$ và $n = 1$.
:::

::: definition def:lext-complex (Trường $\mathbb{C}_p$)
Trường $\mathbb{C}_p$ các **số phức p-adic** là bổ sung đầy đủ của $\bar{\mathbb{Q}}_p$ đối với giá trị tuyệt đối của nó.
:::

::: lean def:lext-complex
:::

Vậy $\mathbb{C}_p$ đầy đủ và đóng đại số, và $\bar{\mathbb{Q}}_p$ trù mật trong đó. Nó có cùng nhóm giá trị và cùng trường thặng dư với $\bar{\mathbb{Q}}_p$ (@prop:lcmp-invariants). Nhóm giá trị là $p^{\mathbb{Q}}$ và trường thặng dư là $\bar{\mathbb{F}}_p$. @fig:lext-complex cho thấy ba bước từ $\mathbb{Q}$ đến $\mathbb{C}_p$.

::: figure fig:lext-complex {fig=t5-lext-complex width=0.95}
Từ $\mathbb{Q}$ đến $\mathbb{C}_p$. Một bổ sung đầy đủ thêm vào các giới hạn và giữ nguyên nhóm giá trị cùng trường thặng dư. Bao đóng đại số thêm vào các nghiệm, và làm cả hai lớn hơn. Sau lần bổ sung đầy đủ thứ hai, ta được một trường đầy đủ và đóng đại số.
:::

Bước này có cái giá của nó, như bảng sau cho thấy. Bảng so sánh bốn trường này với $\mathbb{R}$ và $\mathbb{C}$.

| Trường | đầy đủ | đóng đại số | nhóm giá trị | trường thặng dư | compact địa phương |
|---|---|---|---|---|---|
| $\mathbb{Q}$, $p$-adic | không | không | $p^{\mathbb{Z}}$ | $\mathbb{F}_p$ | không |
| $\mathbb{Q}_p$ | có | không | $p^{\mathbb{Z}}$ | $\mathbb{F}_p$ | có |
| $\bar{\mathbb{Q}}_p$ | không | có | $p^{\mathbb{Q}}$ | $\bar{\mathbb{F}}_p$ | không |
| $\mathbb{C}_p$ | có | có | $p^{\mathbb{Q}}$ | $\bar{\mathbb{F}}_p$ | không |
| $\mathbb{R}$ | có | không | | | có |
| $\mathbb{C}$ | có | có | | | có |

Trường $\mathbb{C}$ có bậc $2$ trên $\mathbb{R}$. Nhưng $\mathbb{C}_p$ có bậc vô hạn trên $\mathbb{Q}_p$, và nó không phải là một trường địa phương. Trường thặng dư là vô hạn, nên hình cầu đơn vị không compact (@thm:lcmp-locally-compact). Trong $\mathbb{C}_p$, ta có thể làm giải tích với các chuỗi lũy thừa, và Chương 4 đã bắt đầu việc này với lôgarit. Phần còn lại của cuốn này chủ yếu dùng các mở rộng hữu hạn của $\mathbb{Q}_p$, và mỗi mở rộng như vậy đều đầy đủ.

::: check chk:lext-complex
1. Đặt $s_m = \sum_{n = 1}^{m} a_np^n$ trong @prop:lext-not-complete. $\mathbb{Q}_p(s_m)$ là trường nào, và bậc của nó bằng bao nhiêu?
2. Chứng minh của @thm:lext-complex không dùng việc $g(x)$ tách được. Trong đặc số nào thì điều này quan trọng?
3. $\mathbb{C}_p$ có phải là hợp của các bổ sung đầy đủ của một họ đếm được các mở rộng hữu hạn của $\mathbb{Q}_p$ không?
:::
