---
title: Trường đóng đại số
source: content/A5-galois-theory/11-algebraic-closure/01-aclo-closed.md
source_hash: "00473e92"
translator: agent
reviewed_by: ""
---

Trên $\mathbb{Q}$, đa thức $x^2 - 2$ không có nghiệm, và trên $\mathbb{R}$, đa thức $x^2 + 1$ không có nghiệm. Trên $\mathbb{C}$, mọi đa thức đều có nghiệm, theo định lý cơ bản của đại số. Mục này đặt tên cho tính chất đó, đưa ra bốn dạng của nó, và chứng minh rằng các số đại số cũng có tính chất này.

## Bốn điều kiện tương đương

::: definition def:aclo-closed (Trường đóng đại số)
Một trường $F$ là một **trường đóng đại số** khi mọi đa thức trong $F[x]$ có bậc ít nhất 1 đều có một nghiệm trong $F$.
:::

::: theorem thm:aclo-closed-equiv (Bốn dạng của tính đóng đại số)
Với một trường $F$, các điều sau tương đương.

1. Mọi đa thức trong $F[x]$ có bậc ít nhất 1 đều có một nghiệm trong $F$.
2. Mọi đa thức trong $F[x]$ có bậc ít nhất 1 là một hằng số nhân với một tích các nhân tử tuyến tính trong $F[x]$.
3. Các đa thức bất khả quy trong $F[x]$ đúng là các đa thức bậc 1.
4. Nếu $E/F$ là một mở rộng đại số thì $E = F$.
:::

::: proof
(1) kéo theo (2). Ta quy nạp theo bậc $n$ của $f$. Với $n = 1$, đa thức $f$ là tuyến tính. Với $n \geq 2$, $f$ có một nghiệm $a \in F$ theo (1), nên $f = (x - a)g$ với $\deg g = n - 1$. Theo giả thiết quy nạp, $g$ là một tích các nhân tử tuyến tính, và $f$ cũng vậy.

(2) kéo theo (3). Một đa thức bậc 1 là bất khả quy. Một đa thức bậc ít nhất 2 là một hằng số nhân với ít nhất hai nhân tử tuyến tính, nên nó không bất khả quy.

(3) kéo theo (4). Cho $\alpha \in E$ và cho $m$ là đa thức tối tiểu của nó trên $F$. Khi đó $m$ bất khả quy, nên $m$ có bậc 1 theo (3). Vậy $m = x - \alpha$ và $\alpha \in F$.

(4) kéo theo (1). Cho $f$ có bậc ít nhất 1, và cho $p$ là một nhân tử bất khả quy của $f$. Khi đó $E = F[x]/(p)$ là một trường và là một mở rộng hữu hạn của $F$ có bậc $\deg p$, theo @thm:rquo-adjoin-root. Một mở rộng hữu hạn là đại số (@thm:fext-finite-algebraic), nên $E = F$ theo (4), và $\deg p = 1$. Nghiệm của $p$ là một nghiệm của $f$ trong $F$.
:::

Điều kiện (2) nói rằng mọi đa thức đều phân rã trên $F$ (@def:splf-splits), nên $F$ là trường phân rã của chính nó đối với mọi đa thức. Điều kiện (4) nói rằng $F$ không còn chỗ cho các phần tử đại số mới. Theo ngôn ngữ bậc, mọi mở rộng hữu hạn của $F$ có bậc 1.

::: example ex:aclo-closed-examples (Những trường nào đóng đại số)
1. $\mathbb{C}$ đóng đại số. Đây là định lý cơ bản của đại số (@thm:fta-fundamental), được chứng minh ở Chương 6 dưới dạng @thm:ftgt-fta.
2. $\mathbb{R}$ thì không, vì $x^2 + 1$ không có nghiệm thực. Theo điều kiện (4), điều này cũng giống như nói rằng $\mathbb{C}$ là một mở rộng đại số thực sự của $\mathbb{R}$.
3. $\mathbb{Q}$ thì không, vì $x^2 - 2$ không có nghiệm hữu tỉ.
4. $\mathbb{F}_p$ thì không. Mọi $a \in \mathbb{F}_p$ đều có $a^p = a$, nên $x^p - x + 1$ nhận giá trị 1 tại mọi phần tử của $\mathbb{F}_p$. Với $p = 3$, nó là $x^3 - x + 1$, với các giá trị $1, 1, 1$ tại $0, 1, 2$.
:::

Phần 4 của ví dụ mở rộng được cho mọi trường hữu hạn (@exr:ffld-closure). Với một trường hữu hạn $K$, đa thức $1 + \prod_{a \in K}(x - a)$ nhận giá trị 1 tại mỗi phần tử. Vậy một trường đóng đại số thì vô hạn.

## Các số đại số

Trường $\overline{\mathbb{Q}}$ các số đại số là tập các số phức đại số trên $\mathbb{Q}$ (@ex:fext-algebraic-numbers). Nó là một trường con của $\mathbb{C}$ theo @thm:fext-algebraic-subfield. Nó nhỏ hơn $\mathbb{C}$ rất nhiều, nhưng mọi đa thức trên nó vẫn có một nghiệm trong nó. Chứng minh đúng trong mọi trường đóng đại số.

::: proposition prop:aclo-qbar-closed (Các phần tử đại số của một trường đóng đại số)
Cho $L/K$ là một mở rộng với $L$ đóng đại số, và cho $K'$ là tập các phần tử của $L$ đại số trên $K$. Khi đó $K'$ là một trường, và nó đóng đại số. Nói riêng, $\overline{\mathbb{Q}}$ đóng đại số.
:::

::: proof
$K'$ là một trường trung gian của $L/K$ theo @thm:fext-algebraic-subfield. Cho $f \in K'[x]$ có bậc ít nhất 1. Vì $L$ đóng đại số, $f$ có một nghiệm $\alpha \in L$. Phần tử $\alpha$ đại số trên $K'$, vì $f(\alpha) = 0$, và mọi phần tử của $K'$ đều đại số trên $K$. Vậy $\alpha$ đại số trên $K$ theo @thm:fext-algebraic-tower, và $\alpha \in K'$. Với câu cuối, lấy $K = \mathbb{Q}$ và $L = \mathbb{C}$.
:::

Chứng minh tìm nghiệm của $f$ trong $\mathbb{C}$ rồi chỉ ra rằng nó nằm trong $\overline{\mathbb{Q}}$. Nó không nói cách tìm một đa thức hệ số nguyên nhận nghiệm đó. Lấy $f = x^2 - \sqrt 2$, với một nghiệm $\alpha = \sqrt[4]{2}$. Khi đó $\alpha^4 = 2$, nên $x^4 - 2$ là một đa thức như vậy. Trong trường hợp tổng quát, ta nhân $f$ với các liên hợp của nó trên $\mathbb{Q}$, như ở Chương 1.

::: pitfall pit:aclo-real-algebraic (Các số đại số thực là không đủ)
Tập $\overline{\mathbb{Q}} \cap \mathbb{R}$ các số đại số thực là một trường, nhưng nó không đóng đại số: $x^2 + 1$ không có nghiệm trong nó. @prop:aclo-qbar-closed cần một trường $L$ đóng đại số, còn $\mathbb{R}$ thì không đóng đại số.
:::

Các số đại số không phải là toàn bộ $\mathbb{C}$. @sec:aclo-countable chỉ ra rằng $e$ và $\pi$ nằm ngoài $\overline{\mathbb{Q}}$, và theo một nghĩa nào đó, hầu hết mọi số phức đều nằm ngoài nó.

::: check chk:aclo-closed
1. Tìm một đa thức bậc 2 trên $\mathbb{F}_2$ không có nghiệm trong $\mathbb{F}_2$, và một đa thức bậc 4 trên $\mathbb{F}_5$ không có nghiệm trong $\mathbb{F}_5$.
2. Dùng điều kiện (3) của @thm:aclo-closed-equiv để chỉ ra rằng các đa thức bất khả quy duy nhất trong $\mathbb{C}[x]$ là các đa thức tuyến tính, và đưa ra một đa thức bậc hai bất khả quy trong $\mathbb{R}[x]$.
3. Số $\alpha = \sqrt{1 + \sqrt[3]{2}}$ là một nghiệm của $x^2 - (1 + \sqrt[3]{2})$. Tìm một đa thức khác không với hệ số hữu tỉ nhận $\alpha$ làm nghiệm.
:::
