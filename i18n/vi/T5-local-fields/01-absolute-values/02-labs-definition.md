---
title: "Giá trị tuyệt đối trên một trường bất kỳ"
source: content/T5-local-fields/01-absolute-values/02-labs-definition.md
source_hash: "ff1e3cab"
translator: agent
reviewed_by: ""
---

## Trường có giá trị tuyệt đối

Ta dùng các giá trị tuyệt đối của @def:padl-absolute-value: $\lvert x \rvert \geq 0$ chỉ bằng $0$ khi $x = 0$, độ lớn của một tích là tích của các độ lớn, và $\lvert x + y \rvert \leq \lvert x \rvert + \lvert y \rvert$. Giá trị tuyệt đối là phi Archimedes nếu ta còn có $\lvert x + y \rvert \leq \max(\lvert x \rvert, \lvert y \rvert)$. Giá trị tuyệt đối *tầm thường* có $\lvert x \rvert = 1$ với mọi $x \neq 0$. Ta cũng chấp nhận giá trị tuyệt đối này.

::: definition def:labs-valued-field (Trường có giá trị tuyệt đối)
Một **trường có giá trị tuyệt đối** là một trường $K$ cùng với một giá trị tuyệt đối $\lvert x \rvert$ trên $K$. Nó được gọi là phi Archimedes, Archimedes, tầm thường hoặc đầy đủ nếu giá trị tuyệt đối của nó có tính chất tương ứng. Ở đây *đầy đủ* có nghĩa là $K$ đầy đủ đối với khoảng cách $\lvert x - y \rvert$.
:::

::: lean def:labs-valued-field
:::

Một trường con của một trường có giá trị tuyệt đối là một trường có giá trị tuyệt đối với cùng giá trị tuyệt đối đó. Ngược lại, cho $\sigma \colon F \to K$ là một đồng cấu trường. Khi đó $\lvert \sigma(x) \rvert$ là một giá trị tuyệt đối trên $F$, vì $\sigma$ là đơn ánh.

::: example ex:labs-first-list (Một số trường có giá trị tuyệt đối)
- $\mathbb{Q}$ với $\lvert x \rvert_\infty$ hoặc với $\lvert x \rvert_p$ không đầy đủ. Các bổ sung đầy đủ là $\mathbb{R}$ và $\mathbb{Q}_p$.
- $\mathbb{Q}(\sqrt 2)$ có hai phép nhúng vào $\mathbb{R}$, với $\sqrt 2 \mapsto \sqrt 2$ và với $\sqrt 2 \mapsto -\sqrt 2$. Chúng cho hai giá trị tuyệt đối. Số $1 + \sqrt 2$ có độ lớn $2.41\dots$ theo giá trị thứ nhất và $0.41\dots$ theo giá trị thứ hai.
- Với một trường $k$, trường $k((t))$ gồm các chuỗi Laurent $f = \sum_{n \geq m} a_nt^n$ với $m \in \mathbb{Z}$ và $a_n \in k$. Với $f \neq 0$, gọi $\operatorname{ord}_0(f)$ là số $n$ nhỏ nhất có $a_n \neq 0$. Khi đó $\lvert f \rvert = c^{-\operatorname{ord}_0(f)}$ với một $c > 1$ cố định là một giá trị tuyệt đối phi Archimedes. Trường này đầy đủ: trong một dãy Cauchy, mỗi hệ số không đổi từ một lúc nào đó.
- Lấy $e = 2.718\dots$, một số siêu việt. Ánh xạ $\mathbb{Q}(t) \to \mathbb{R}$ với $t \mapsto e$ là một phép nhúng, và $\lvert f(e) \rvert_\infty$ là một giá trị tuyệt đối Archimedes trên $\mathbb{Q}(t)$. Mỗi số thực siêu việt cho một giá trị như vậy.
:::

Các trường $\mathbb{Q}_p$ và $\mathbb{F}_q((t))$ sẽ trở lại trong suốt cuốn sách. Riêng đặc số đã cho biết một điều về các giá trị tuyệt đối.

::: proposition prop:labs-characteristic-p (Giá trị tuyệt đối và đặc số)
1. Mọi giá trị tuyệt đối trên một trường đặc số $p > 0$ đều là phi Archimedes.
2. Cho $K$ là một mở rộng đại số của một trường hữu hạn. Khi đó $K$ chỉ có giá trị tuyệt đối tầm thường.
3. Cho $K$ là một trường có giá trị tuyệt đối Archimedes. Khi đó $K$ có đặc số $0$, và có đúng một $s$ với $0 < s \leq 1$ và $\lvert x \rvert = \lvert x \rvert_\infty^s$ với mọi $x \in \mathbb{Q}$.
:::

::: proof
1. Các phần tử $n \cdot 1$ với $n \in \mathbb{Z}$ tạo thành trường $\mathbb{F}_p$. Mỗi phần tử khác không trong đó thỏa mãn $n^{p - 1} = 1$, nên $\lvert n \rvert^{p - 1} = 1$ và $\lvert n \rvert = 1$. Vậy $\lvert n \rvert \leq 1$ với mọi số nguyên $n$, và ta dùng phép thử @prop:padl-nonarchimedean.

2. Cho $x \in K$ khác không. Nó đại số trên một trường hữu hạn, nên nó nằm trong một trường hữu hạn có $q$ phần tử với một $q$ nào đó. Khi đó $x^{q - 1} = 1$, và $\lvert x \rvert = 1$ vì $\lvert x \rvert$ là một số thực dương.

3. Theo phần 1, đặc số là $0$, nên $\mathbb{Q} \subseteq K$. Phép thử trên các số nguyên chỉ phụ thuộc vào $\mathbb{Q}$, nên hạn chế lên $\mathbb{Q}$ cũng là Archimedes, và nói riêng là không tầm thường. Theo @thm:padl-ostrowski, hạn chế này là $\lvert x \rvert_\infty^s$ với $0 < s \leq 1$. Số $s$ được xác định bởi $\lvert 2 \rvert = 2^s$.
:::

::: lean prop:labs-characteristic-p
:::

## Các chỗ

Hai giá trị tuyệt đối trên $K$ là tương đương nếu giá trị này là một lũy thừa của giá trị kia, $\lvert x \rvert_1 = \lvert x \rvert_2^s$ với một số $s > 0$ (@def:padl-place). Trong định nghĩa này không có gì cần đến một trường số.

::: definition def:labs-place (Chỗ)
Một **chỗ của một trường** $K$ là một lớp các giá trị tuyệt đối không tầm thường tương đương với nhau trên $K$. Với một chỗ $v$, ta viết $\lvert x \rvert_v$ cho một giá trị tuyệt đối trong lớp. Khi việc chọn giá trị nào trong vô số giá trị đó là quan trọng, ta sẽ nói rõ giá trị được chọn.
:::

::: lean def:labs-place
:::

Với một trường số, đây là [[place-of-number-field|các chỗ của một trường số]]. Lớp của giá trị tuyệt đối tầm thường có một phần tử và không phải là một chỗ. Phép thử trên các số nguyên cho cùng một câu trả lời với $\lvert x \rvert$ và với $\lvert x \rvert^s$, nên có thể gọi một chỗ là phi Archimedes hoặc Archimedes.

Một chỗ là một cách nói "gần" nghĩa là gì. Theo @prop:padl-equivalent, hai giá trị tuyệt đối không tầm thường thuộc cùng một chỗ khi và chỉ khi chúng có cùng các dãy hội tụ tới $0$. Khi đó chúng cũng có cùng các tập mở, vì một hình cầu mở đối với giá trị này cũng là một hình cầu mở đối với giá trị kia, với một bán kính khác.

::: pitfall pit:labs-powers (Những lũy thừa nào được phép)
Nếu $\lvert x \rvert$ là một giá trị tuyệt đối thì $\lvert x \rvert^s$ cũng là một giá trị tuyệt đối với $0 < s \leq 1$. Với $s > 1$, điều này chỉ được bảo đảm trong trường hợp phi Archimedes. Vậy lớp của một chỗ phi Archimedes chứa mọi lũy thừa. Trong lớp của một chỗ Archimedes, các số mũ có một giá trị lớn nhất. Với $\mathbb{Q}$, số mũ lớn nhất này ứng với giá trị tuyệt đối thông thường.
:::

Một trường có thể có bao nhiêu chỗ? Một trường hữu hạn không có chỗ nào, và một mở rộng đại số của nó cũng vậy. Với $\mathbb{Q}$, tập các chỗ là đếm được. Với $\mathbb{Q}(t)$, tập các chỗ là không đếm được. Hai số thực siêu việt khác nhau $a$ và $b$ cho hai giá trị tuyệt đối không tương đương $\lvert f(a) \rvert_\infty$ và $\lvert f(b) \rvert_\infty$. Giả sử giá trị thứ nhất là lũy thừa với số mũ $s$ của giá trị thứ hai. Hằng số $f = 2$ cho $s = 1$, và khi đó $\lvert a - q \rvert_\infty = \lvert b - q \rvert_\infty$ với mọi $q \in \mathbb{Q}$. Với $q$ gần $a$, điều này không thể xảy ra.

::: check chk:labs-definition
1. Nêu một giá trị tuyệt đối không tầm thường trên $\mathbb{F}_2(t)$. Vì sao phần 2 của @prop:labs-characteristic-p không loại trừ nó?
2. Một giá trị tuyệt đối trên một trường $K$ có $\lvert 2 \rvert = \frac32$. Nó có phải là Archimedes không? $\lvert 3 \rvert$ bằng bao nhiêu?
3. Một giá trị tuyệt đối trên $K$ có $\lvert 3 \rvert = \frac12$. Tìm $\lvert 2 \rvert$, $\lvert 6 \rvert$ và $\lvert \frac{5}{9} \rvert$.
:::
