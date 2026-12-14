---
title: Dạng mũ
source: content/S23-vectors-and-complex-numbers/09-de-moivre/04-exponential-form.md
source_hash: "63968da1"
translator: agent
reviewed_by: ""
---

Số $\cos\theta + i\sin\theta$ xuất hiện trong mọi công thức của chương này. Các quy tắc của nó giống các quy tắc của lũy thừa: phép nhân cộng các góc, và lũy thừa bậc $n$ nhân góc với $n$. Với cơ số thực $a > 0$, ta có đúng các quy tắc $a^x a^y = a^{x + y}$ và $(a^x)^n = a^{nx}$. Điều này gợi ý viết $\cos\theta + i\sin\theta$ thành một lũy thừa với số mũ $i\theta$.

## Định nghĩa

::: definition def:moivre-exp-i-theta (Số $e^{i\theta}$)
Với số thực $\theta$, đặt
$$ e^{i\theta} = \cos\theta + i\sin\theta. $$ {#eq:moivre-euler}
Một số phức khác không được viết thành $z = re^{i\theta}$, với $r > 0$ và $\theta$ là số thực, được gọi là có **dạng mũ**.
:::

::: lean def:moivre-exp-i-theta
:::

Dạng mũ chính là dạng lượng giác với một cách viết ngắn hơn. Vậy $r = |z|$ và $\theta$ là một acgumen của $z$. Bản thân số $e^{i\theta}$ là điểm trên đường tròn đơn vị ứng với góc $\theta$ (@fig:moivre-unit-circle-exp). Ở đây @eq:moivre-euler là một định nghĩa. Ta không tính $e$ mũ $i\theta$, vì ta chưa gán nghĩa cho lũy thừa có số mũ phức. Một vài lý do cho cách chọn này được nêu ở cuối mục.

::: figure fig:moivre-unit-circle-exp {fig=s23-moivre-unit-circle-exp width=0.55}
Điểm $e^{i\theta}$ trên đường tròn đơn vị, cùng hai cạnh góc vuông $\cos\theta$ và $\sin\theta$, với $\theta = 55^\circ$. Điểm đối xứng với nó qua trục thực là $e^{-i\theta}$.
:::

Một vài giá trị: $e^{i \cdot 0} = 1$, $e^{i\pi/2} = i$, $e^{i\pi} = -1$ và $e^{2\pi i} = 1$. Đẳng thức $e^{i\pi} + 1 = 0$ chứa năm số $0$, $1$, $i$, $\pi$ và $e$.

## Các quy tắc của dạng mũ

::: proposition prop:moivre-exp-rules (Các quy tắc của $e^{i\theta}$)
Với các số thực $\alpha$, $\beta$, $\theta$ và mọi số nguyên $n$:

1. $e^{i\alpha} e^{i\beta} = e^{i(\alpha + \beta)}$;
2. $|e^{i\theta}| = 1$ và $\dfrac{1}{e^{i\theta}} = e^{-i\theta} = \overline{e^{i\theta}}$;
3. $(e^{i\theta})^n = e^{in\theta}$;
4. $e^{i\alpha} = e^{i\beta}$ khi và chỉ khi $\alpha - \beta = 2\pi k$ với một số nguyên $k$ nào đó.
:::

::: proof
Quy tắc 1 là @thm:polar-product áp dụng cho hai số có môđun $1$. Với quy tắc 2, $|e^{i\theta}|^2 = \cos^2\theta + \sin^2\theta = 1$, và $e^{-i\theta} = \cos\theta - i\sin\theta$ là số liên hợp. Theo quy tắc 1, $e^{i\theta} e^{-i\theta} = e^{0} = 1$. Quy tắc 3 là @thm:moivre-formula. Quy tắc 4 là @prop:polar-equal áp dụng cho hai số có môđun $1$.
:::

::: lean prop:moivre-exp-rules
:::

Với các quy tắc này, ta tính toán ở dạng mũ giống như với lũy thừa của số thực:
$$ re^{i\alpha} \cdot se^{i\beta} = rs\, e^{i(\alpha + \beta)}, \qquad \frac{re^{i\alpha}}{se^{i\beta}} = \frac{r}{s} e^{i(\alpha - \beta)}, \qquad (re^{i\theta})^n = r^n e^{in\theta}. $$

::: example ex:moivre-exp-compute
Ta có $1 + i = \sqrt{2}e^{i\pi/4}$, nên $(1 + i)^{20} = 2^{10} e^{5\pi i} = 1024 e^{i\pi} = -1024$, như ở đầu chương. Ngoài ra $-2 + 2i = 2\sqrt{2}\, e^{3\pi i/4}$ và $2e^{i\pi/3} \cdot 3e^{i\pi/6} = 6e^{i\pi/2} = 6i$.
:::

Cộng và trừ $e^{i\theta}$ với $e^{-i\theta}$, ta được @prop:moivre-z-plus-inverse với $n = 1$ dưới một dạng mới:
$$ \cos\theta = \frac{e^{i\theta} + e^{-i\theta}}{2}, \qquad \sin\theta = \frac{e^{i\theta} - e^{-i\theta}}{2i}. $$ {#eq:moivre-cos-sin-exp}

::: pitfall pit:moivre-exp-equal (Lũy thừa bằng nhau, góc khác nhau)
Từ $e^{i\alpha} = e^{i\beta}$, ta không thể kết luận $\alpha = \beta$. Chẳng hạn, $e^{0} = e^{2\pi i} = 1$. Với số thực, $e^x = e^y$ cho $x = y$, nhưng điều này sai đối với $e^{i\theta}$. Quy tắc 4 của @prop:moivre-exp-rules cho kết luận đúng: $\alpha = \beta + 2\pi k$ với một số nguyên $k$ nào đó. Luôn viết thêm $2\pi k$ khi giải một phương trình như $e^{3i\theta} = e^{i\pi/2}$.
:::

## Vì sao dùng chữ $e$

Định nghĩa @eq:moivre-euler phù hợp với hai tính chất của hàm số thực $e^{x}$.

::: remark rem:moivre-euler-limit (Một giới hạn)
Với $x$ thực, $(1 + x/n)^n$ tiến gần đến $e^x$ khi $n$ tăng. Hãy làm tương tự với $x = i\theta$. Số $1 + i\theta/n$ có môđun $\sqrt{1 + \theta^2/n^2}$, gần bằng $1$, và có một acgumen gần bằng $\theta/n$. Theo @thm:moivre-formula, $(1 + i\theta/n)^n$ có môđun gần bằng $1$ và acgumen gần bằng $\theta$. Vậy nó tiến gần đến $\cos\theta + i\sin\theta$ (@fig:moivre-euler-limit).
:::

::: figure fig:moivre-euler-limit {fig=s23-moivre-euler-limit width=0.95}
Các lũy thừa của $w = 1 + i\pi/n$, nối lần lượt từ $1$ đến $w^n$. (a) $n = 4$. (b) $n = 16$. (c) $n = 64$. Khi $n$ tăng, $w^n$ tiến gần đến $-1 = e^{i\pi}$, và đường gấp khúc tiến gần đến nửa trên của đường tròn đơn vị.
:::

::: remark rem:moivre-derivative (Một đạo hàm)
Với $k$ thực, hàm số $e^{kt}$ có đạo hàm $ke^{kt}$. Bây giờ đặt $f(t) = e^{it} = \cos t + i\sin t$, và lấy đạo hàm của phần thực và của phần ảo:
$$ f'(t) = -\sin t + i\cos t = i(\cos t + i\sin t) = ie^{it}. $$
Vậy quy tắc vẫn đúng với $k = i$. Xem như một chuyển động, $e^{it}$ chạy quanh đường tròn đơn vị, và vận tốc $ie^{it}$ của nó là vectơ vị trí quay đi một góc vuông (@fig:moivre-velocity).
:::

::: figure fig:moivre-velocity {fig=s23-moivre-velocity width=0.5}
Điểm $e^{it}$ chạy quanh đường tròn đơn vị với vận tốc $ie^{it}$. Vận tốc là vectơ vị trí quay đi một phần tư vòng, nên nó tiếp xúc với đường tròn và có độ dài $1$.
:::

Các giáo trình đại học định nghĩa $e^{w}$ cho mọi số phức $w$ bằng một chuỗi lũy thừa, rồi chứng minh @eq:moivre-euler như một định lý. Mathlib cũng làm như vậy. Định lý `Complex.exp_mul_I` của nó phát biểu rằng $e^{x i} = \cos x + i\sin x$.

::: check chk:moivre-exp
1. Viết $-3i$ và $1 - \sqrt{3}i$ ở dạng mũ.
2. Tính $\left(e^{i\pi/12}\right)^{8}$ ở dạng đại số.
3. Tìm mọi số thực $\theta$ thỏa mãn $e^{3i\theta} = i$.
:::
