---
title: "Bao đóng thực"
source: content/F8-model-theory/06-real-closed-fields/05-rcfm-real-closure.md
source_hash: "f717d65a"
translator: agent
reviewed_by: ""
---

Mỗi trường đều nằm trong một trường đóng đại số, và trường đóng đại số nhỏ nhất như vậy là duy nhất sai khác một đẳng cấu. Đối với một trường sắp thứ tự, đối tượng tương tự là một trường đóng thực, đại số trên trường ấy và có thứ tự mở rộng thứ tự của trường ấy. Mục này chứng minh rằng một trường như thế tồn tại, và là duy nhất theo một nghĩa mạnh: giữa hai trường như thế có đúng một đẳng cấu trên trường ban đầu. Định lý Tarski ở Mục 6.6 dựa trên điều này.

::: definition def:rcfm-real-closure (Bao đóng thực)
Cho $(K, <)$ là một trường sắp thứ tự. Một **bao đóng thực** của $(K, <)$ là một trường đóng thực $R \supseteq K$ đại số trên $K$ và có thứ tự mở rộng thứ tự của $K$.
:::

## Sự tồn tại

::: theorem thm:rcfm-real-closure (Sự tồn tại và tính duy nhất của bao đóng thực)
Cho $(K, <)$ là một trường sắp thứ tự.

1. Trường $(K, <)$ có một bao đóng thực.
2. Nếu $R$ và $R'$ là hai bao đóng thực của $(K, <)$ thì có đúng một đẳng cấu trường $\varphi : R \to R'$ là ánh xạ đồng nhất trên $K$. Đẳng cấu này bảo toàn thứ tự.
:::

::: proof
1. Cho $C$ là một bao đóng đại số của $K$ (@thm:aclo-existence). Với mỗi $a \in K$ thỏa mãn $a > 0$, ta chọn một nghiệm $\sqrt{a}$ của $x^2 - a$ trong $C$, và gọi $L \subseteq C$ là trường sinh bởi $K$ và các nghiệm này. Ta chỉ ra khẳng định sau: nếu $a_1, \dots, a_n \in K$ là $> 0$ và $b_1, \dots, b_n \in L$ không cùng bằng $0$ thì $\sum_i a_i b_i^2 \neq 0$.

Các phần tử $b_i$ thuộc một trường $F_m = K(\sqrt{d_1}, \dots, \sqrt{d_m})$ với $d_j > 0$ trong $K$. Ta quy nạp theo $m$. Với $m = 0$, tổng là $> 0$ trong $K$. Đặt $F = F_{m-1}$ và $d = d_m$, và giả sử $\sqrt{d} \notin F$, vì trong trường hợp còn lại $F_m = F$. Khi đó mỗi $b_i = u_i + v_i \sqrt{d}$ với $u_i, v_i \in F$, và các phần tử này không cùng bằng $0$. Phần của $\sum_i a_i b_i^2$ không chứa $\sqrt{d}$ là
$$ \sum_i a_i u_i^2 + \sum_i (a_i d) \, v_i^2 , $$
và $a_i d > 0$ trong $K$. Theo giả thiết quy nạp, phần này khác $0$, nên $\sum_i a_i b_i^2 \neq 0$.

Nếu $-1 = c_1^2 + \dots + c_k^2$ trong $L$ thì $1 \cdot 1^2 + 1 \cdot c_1^2 + \dots + 1 \cdot c_k^2 = 0$, trái với khẳng định trên. Vậy $L$ là thực hình thức. Do đó tập các trường thực hình thức $F$ với $L \subseteq F \subseteq C$ khác rỗng. Hợp của một xích các trường như vậy lại là một trường như vậy, nên theo bổ đề Zorn (@thm:cho-zorn), có một trường tối đại $R$. Cho $R''$ là một mở rộng đại số thực hình thức của $R$. Theo phần 1 của @thm:aclo-uniqueness, có một phép nhúng của $R''$ vào $C$ trên $R$, và ảnh của phép nhúng này là một trường thực hình thức nằm giữa $R$ và $C$. Do tính tối đại, $R'' = R$. Vậy $R$ là đóng thực, và $R$ đại số trên $K$. Nếu $a \in K$ và $a > 0$ thì $a = (\sqrt{a})^2$ là một bình phương trong $R$, nên $a > 0$ trong thứ tự của $R$, theo @cor:rcfm-intermediate.

2. Cho $\alpha \in R$, và gọi $f$ là đa thức tối tiểu của $\alpha$ trên $K$. Số nghiệm của $f$ trong $R$ là hữu hạn, và $\alpha$ là nghiệm thứ $j$ theo thứ tự tăng dần, với một $j$ nào đó. Theo phần 2 của @cor:rcfm-sturm-line, đa thức $f$ có số nghiệm trong $R'$ bằng số nghiệm trong $R$. Gọi $\varphi(\alpha)$ là nghiệm thứ $j$ của $f$ trong $R'$. Mỗi $\beta \in R'$ là đại số trên $K$ và nhận được theo cách này từ đúng một $\alpha$, nên $\varphi$ là một song ánh. Với $c \in K$, ta có $f = x - c$ và $\varphi(c) = c$.

Cho $\alpha, \beta \in R$. Gọi $p$ là tích của các đa thức tối tiểu phân biệt của $\alpha$, $\beta$, $\alpha + \beta$ và $\alpha \beta$. Gọi $a_1 < \dots < a_n$ là các nghiệm của $p$ trong $R$. Trường
$$ F = K\bigl(a_1, \dots, a_n, \sqrt{a_2 - a_1}, \dots, \sqrt{a_n - a_{n-1}}\bigr) \subseteq R $$
là hữu hạn trên $K$, và các căn bậc hai tồn tại trong $R$ vì $a_{l+1} - a_l > 0$. Ở đặc số $0$, định lý phần tử nguyên thủy (@thm:sepn-primitive-element) cho ta $F = K(\gamma)$. Gọi $h$ là đa thức tối tiểu của $\gamma$. Đa thức $h$ có một nghiệm trong $R$, nên có một nghiệm $\gamma'$ trong $R'$, lại theo @cor:rcfm-sturm-line. Vậy có một phép nhúng $\psi : F \to R'$ trên $K$ với $\psi(\gamma) = \gamma'$.

Phép nhúng $\psi$ đưa các nghiệm của $p$ tới các nghiệm của $p$, và
$$ \psi(a_{l+1}) - \psi(a_l) = \psi\bigl(\sqrt{a_{l+1} - a_l}\bigr)^2 > 0 . $$
Vậy $\psi(a_1) < \dots < \psi(a_n)$ là $n$ nghiệm của $p$ trong $R'$. Đa thức $p$ có đúng $n$ nghiệm trong $R'$, nên đây là tất cả các nghiệm ấy, và nghiệm thứ $l$ được đưa tới nghiệm thứ $l$. Cho $f$ là một nhân tử của $p$. Các nghiệm của $f$ trong $R$ nằm trong số các $a_l$, ánh xạ $\psi$ giữ nguyên thứ tự của chúng, và $f$ có số nghiệm trong $R'$ bằng số nghiệm trong $R$. Vậy nghiệm thứ $j$ của $f$ trong $R$ được đưa tới nghiệm thứ $j$ của $f$ trong $R'$. Do đó $\psi$ trùng với $\varphi$ tại $\alpha$, $\beta$, $\alpha + \beta$ và $\alpha \beta$. Vì $\psi$ là một đồng cấu vành, ta có $\varphi(\alpha + \beta) = \varphi(\alpha) + \varphi(\beta)$ và $\varphi(\alpha \beta) = \varphi(\alpha) \varphi(\beta)$. Nếu $\alpha < \beta$ thì $\varphi(\alpha) = \psi(\alpha) < \psi(\beta) = \varphi(\beta)$. Vậy $\varphi$ là một đẳng cấu trên $K$ bảo toàn thứ tự.

Cho $\theta : R \to R'$ là một đẳng cấu bất kỳ trên $K$. Theo @cor:rcfm-intermediate, $\theta$ bảo toàn thứ tự, và $\theta$ đưa các nghiệm của $f$ trong $R$ tới các nghiệm của $f$ trong $R'$. Vậy $\theta$ đưa nghiệm thứ $j$ tới nghiệm thứ $j$, và $\theta = \varphi$.
:::

Nói riêng, một bao đóng thực của $(K, <)$ không có tự đẳng cấu nào trên $K$ ngoài ánh xạ đồng nhất. Với bao đóng đại số, điều này sai: phép liên hợp phức là một tự đẳng cấu của bao đóng đại số của $\mathbb{Q}$ trong $\mathbb{C}$.

@fig:rcfm-closure cho thấy hai bao đóng thực và đẳng cấu giữa chúng.

::: figure fig:rcfm-closure {fig=f8-rcfm-closure width=0.72}
Một trường sắp thứ tự $K$ và hai bao đóng thực $R$ và $R'$. Cả hai đều đại số trên $K$, và có đúng một đẳng cấu $\varphi$ trên $K$ nối chúng với nhau. Đẳng cấu này đưa nghiệm thứ $j$ của mỗi đa thức trên $K$ tới nghiệm thứ $j$. Bao đóng đại số của $K$ chứa cả hai, và hình vẽ bỏ qua bao đóng ấy.
:::

## Thứ tự có vai trò quan trọng

::: example ex:rcfm-two-closures (Hai bao đóng thực của một trường)
Cho $K = \mathbb{Q}(\sqrt{2})$ với hai thứ tự $<_1$ và $<_2$ của @ex:rcfm-two-orders. Cho $R_1$ và $R_2$ là bao đóng thực của $(K, <_1)$ và của $(K, <_2)$. Xét như các trường, chúng đẳng cấu với nhau: cả hai đều là bao đóng thực của $\mathbb{Q}$, nên phần 2 của định lý, áp dụng cho $\mathbb{Q}$, cho ta một đẳng cấu. Nhưng không có đẳng cấu $\theta : R_1 \to R_2$ nào là ánh xạ đồng nhất trên $K$. Thật vậy, vì $\sqrt{2} >_1 0$, có $\gamma \in R_1$ với $\gamma^2 = \sqrt{2}$. Khi đó $\theta(\gamma)^2 = \sqrt{2}$ trong $R_2$, nên $\sqrt{2} >_2 0$, điều này sai.
:::

Bao đóng thực của $\mathbb{Q}$ là trường các số đại số thực. Điều này suy ra từ hệ quả sau, với $K = \mathbb{Q}$ và trường $\mathbb{R}$.

::: corollary cor:rcfm-algebraic-part (Phần đại số của một trường đóng thực)
Cho $R$ là một trường đóng thực, và cho $K \subseteq R$ là một trường con với thứ tự của $R$. Khi đó tập $K^{\mathrm{a}}$ gồm các phần tử của $R$ đại số trên $K$ là một bao đóng thực của $K$.
:::

::: proof
Tập $K^{\mathrm{a}}$ là một trường, đại số trên $K$, và là thực hình thức vì $R$ là thực hình thức. Ta kiểm tra điều kiện 2 của @thm:rcfm-equivalents. Cho $a \in K^{\mathrm{a}}$. Một trong hai phần tử $a$ và $-a$ là một bình phương $b^2$ với $b \in R$, và $b$ là đại số trên $K^{\mathrm{a}}$, do đó đại số trên $K$, nên $b \in K^{\mathrm{a}}$. Một đa thức bậc lẻ trên $K^{\mathrm{a}}$ có một nghiệm trong $R$, và cùng lập luận ấy cho thấy nghiệm này thuộc $K^{\mathrm{a}}$. Thứ tự của $K^{\mathrm{a}}$ là thứ tự của $R$, nên mở rộng thứ tự của $K$.
:::

::: check chk:rcfm-real-closure

1. Cho $R$ là một bao đóng thực của $\mathbb{Q}$, và cho $\varphi$ là đẳng cấu từ trường các số đại số thực tới $R$. Chỉ ra rằng $\varphi(\sqrt{2}) + \varphi(\sqrt{3})$ là nghiệm lớn nhất của $x^4 - 10 x^2 + 1$ trong $R$.
2. Vì sao chứng minh sự tồn tại cần các căn bậc hai của những phần tử dương trước khi dùng bổ đề Zorn? Với $\mathbb{Q}(\sqrt{2})$ và thứ tự $<_2$, nếu bỏ bước ấy thì điều gì có thể sai?
3. Chỉ ra rằng $\mathbb{R}$ không có tự đẳng cấu nào ngoài ánh xạ đồng nhất.
:::
