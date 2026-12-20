---
title: Tính chất phổ dụng
source: content/A4-rings/03-domains-fractions/06-idom-universal.md
source_hash: "3f272273"
translator: agent
reviewed_by: ""
---

Trường $\operatorname{Frac} \mathbb{Z}[i]$ là một tập các lớp của các cặp, còn $\mathbb{Q}(i)$ là một tập các số phức. Chúng không phải là cùng một tập, nhưng lẽ ra chúng phải là cùng một trường. Mục này chứng minh một tính chất của $\operatorname{Frac} R$ giải quyết các câu hỏi như vậy. Một ánh xạ từ $R$ vào một trường mở rộng được lên $\operatorname{Frac} R$ theo đúng một cách.

## Mở rộng một đồng cấu

::: theorem thm:idom-universal (Tính chất phổ dụng của trường các thương)
Cho $R$ là một miền nguyên, cho $K$ là một trường, và cho $\varphi : R \to K$ là một đồng cấu vành đơn ánh. Khi đó có đúng một đồng cấu vành $\Phi : \operatorname{Frac} R \to K$ với $\Phi(a/1) = \varphi(a)$ với mọi $a$ trong $R$. Nó là
$$ \Phi\Big(\frac{a}{b}\Big) = \varphi(a)\varphi(b)^{-1} , $$
và nó là đơn ánh.
:::

::: proof
Với $b \neq 0$, $\varphi(b) \neq 0$, vì $\varphi$ là đơn ánh. Vậy $\varphi(b)$ có nghịch đảo trong $K$.

Tính duy nhất. Cho $\Phi$ là một đồng cấu như vậy. Khi đó $\Phi(a/b)\Phi(b/1) = \Phi(a/1)$, vì $(a/b)(b/1) = a/1$. Vậy $\Phi(a/b)\varphi(b) = \varphi(a)$, và $\Phi(a/b) = \varphi(a)\varphi(b)^{-1}$.

Sự tồn tại. Ta chứng minh rằng công thức cho một ánh xạ xác định tốt. Cho $a/b = c/d$, tức là $ad = bc$. Khi đó $\varphi(a)\varphi(d) = \varphi(b)\varphi(c)$, và nhân với $\varphi(b)^{-1}\varphi(d)^{-1}$ cho $\varphi(a)\varphi(b)^{-1} = \varphi(c)\varphi(d)^{-1}$. Ánh xạ $\Phi$ bảo toàn tích:
$$ \Phi\Big(\frac{a}{b} \cdot \frac{c}{d}\Big) = \varphi(ac)\varphi(bd)^{-1} = \varphi(a)\varphi(b)^{-1} \cdot \varphi(c)\varphi(d)^{-1} . $$
Nó bảo toàn tổng, vì
$$ \varphi(ad + bc)\varphi(bd)^{-1} = \varphi(a)\varphi(d)\varphi(b)^{-1}\varphi(d)^{-1} + \varphi(b)\varphi(c)\varphi(b)^{-1}\varphi(d)^{-1} = \varphi(a)\varphi(b)^{-1} + \varphi(c)\varphi(d)^{-1} . $$
Ngoài ra $\Phi(1/1) = 1$ và $\Phi(a/1) = \varphi(a)$. Cuối cùng, $\Phi$ là một đồng cấu từ một trường vào một trường, nên nó là đơn ánh theo @prop:rng-hom-from-field.
:::

::: lean thm:idom-universal
:::

@fig:idom-universal vẽ định lý thành một tam giác. Hai đường đi từ $R$ tới $K$ trùng nhau, và mũi tên nét đứt là mũi tên duy nhất làm chúng trùng nhau. Chứng minh dùng tính đơn ánh của $\varphi$ ở bước đầu tiên. Một mẫu số $b$ phải đi tới một phần tử $\varphi(b)$ có nghịch đảo.

::: figure fig:idom-universal {fig=a4-idom-universal width=0.9}
Bên trái: một miền nguyên $R$, trường các thương của nó với ánh xạ $a \mapsto a/1$, và một trường $K$ với một đồng cấu đơn ánh $\varphi$. Mũi tên nét đứt $\Phi$ là đồng cấu duy nhất khép kín tam giác. Bên phải: cùng tam giác đó cho $\mathbb{Z}[i]$ bên trong $\mathbb{C}$, trong đó $\Phi$ gửi lớp của $(1 + 2i, 3 - i)$ tới số phức $\tfrac{1}{10} + \tfrac{7}{10}i$.
:::

::: pitfall pit:idom-needs-injective (Ánh xạ phải là đơn ánh)
Phép rút gọn modulo $p$ là một đồng cấu $\mathbb{Z} \to \mathbb{F}_p$ vào một trường, nhưng nó không mở rộng được lên $\mathbb{Q}$. Một mở rộng $\Phi$ sẽ thỏa mãn $\Phi(1/p) \cdot \Phi(p/1) = 1$, với $\Phi(p/1) = p \cdot 1 = 0$. Thật ra hoàn toàn không có đồng cấu $\mathbb{Q} \to \mathbb{F}_p$ nào: nó sẽ là đơn ánh theo @prop:rng-hom-from-field, mà $\mathbb{Q}$ vô hạn.
:::

## Trường nhỏ nhất chứa R

Cho $R$ là một vành con của một trường $K$. Phép nhúng $R \to K$ là đơn ánh, nên @thm:idom-universal cho một đồng cấu đơn ánh $\Phi : \operatorname{Frac} R \to K$, với $\Phi(a/b) = ab^{-1}$.

::: corollary cor:idom-smallest-field (Trường nhỏ nhất chứa R)
Cho $R$ là một vành con của một trường $K$, và cho $L$ là tập các thương $ab^{-1}$ trong $K$ với $a, b \in R$ và $b \neq 0$.

1. $L$ là một trường con của $K$, và $\Phi$ là một đẳng cấu từ $\operatorname{Frac} R$ lên $L$.
2. Mọi trường con của $K$ chứa $R$ đều chứa $L$.
:::

::: proof
1. $L$ là ảnh của đồng cấu $\Phi$. Ảnh của một trường qua một đồng cấu đơn ánh là một trường: nó là một vành con, và $\Phi(x)^{-1} = \Phi(x^{-1})$ nằm trong ảnh. Vậy $L$ là một trường con, và $\Phi$ là một đẳng cấu lên $L$.
2. Một trường con $E$ với $R \subseteq E$ chứa $b^{-1}$ với mỗi $b \neq 0$ trong $R$, và do đó chứa mọi tích $ab^{-1}$.
:::

::: lean cor:idom-smallest-field
:::

Vậy, sai khác một đẳng cấu, $\operatorname{Frac} R$ là trường nhỏ nhất chứa $R$. Điều này trả lời câu hỏi ở đầu mục.

::: example ex:idom-smallest-fields (Các trường nhỏ nhất)
1. Trường con nhỏ nhất của $\mathbb{R}$ chứa $\mathbb{Z}$ là $\mathbb{Q}$.
2. Trường con nhỏ nhất của $\mathbb{C}$ chứa $\mathbb{Z}[i]$ là $\mathbb{Q}(i)$, theo @ex:idom-gaussian-fractions. Vậy $\operatorname{Frac} \mathbb{Z}[i] \cong \mathbb{Q}(i)$, và khung bên phải của @fig:idom-universal cho thấy một giá trị của đẳng cấu này.
3. Trường con nhỏ nhất của $\mathbb{R}$ chứa $\mathbb{Z}[\sqrt 2]$ là $\mathbb{Q}(\sqrt 2)$, và $\operatorname{Frac} \mathbb{Z}[\sqrt 2] \cong \mathbb{Q}(\sqrt 2)$.
4. Vành $\mathbb{Z}[\sqrt 2]$ và vành $\mathbb{Q}[\sqrt 2]$ các số $r + s\sqrt 2$ có cùng trường các thương. Một miền nguyên và một miền nguyên lớn hơn nằm bên trong trường các thương của nó luôn như vậy.
:::

Hệ quả này cũng giải thích trường nguyên tố của A2. Cho $F$ là một trường có đặc số $0$. Đồng cấu $\chi : \mathbb{Z} \to F$ của @sec:idom-characteristic là đơn ánh. Vậy nó mở rộng thành một đồng cấu đơn ánh $\mathbb{Q} \to F$, $m/k \mapsto (m \cdot 1)(k \cdot 1)^{-1}$. Ảnh của nó là trường nguyên tố của @def:fld-prime-field, một bản sao của $\mathbb{Q}$. Tương tự, với một miền nguyên $R$ có đặc số $0$, trường $\operatorname{Frac} R$ chứa một bản sao của $\mathbb{Q}$.

## Ánh xạ giữa các miền nguyên

Một đồng cấu đơn ánh $\psi : R \to S$ giữa các miền nguyên mở rộng được lên các trường các thương của chúng. Áp dụng @thm:idom-universal cho hợp thành đơn ánh $R \to S \to \operatorname{Frac} S$. Mở rộng đó gửi $a/b$ tới $\psi(a)/\psi(b)$.

::: example ex:idom-extend-maps (Hai mở rộng)
1. Phép liên hợp phức là một đồng cấu đơn ánh $\mathbb{Z}[i] \to \mathbb{Z}[i]$. Nó mở rộng lên $\mathbb{Q}(i)$, ở đó nó gửi $r + si$ tới $r - si$.
2. Ánh xạ Frobenius của $\mathbb{F}_p[x]$ là đơn ánh theo @prop:idom-frobenius-hom. Nó mở rộng lên $\mathbb{F}_p(x)$ thành $f/g \mapsto f^p/g^p$, và đây là ánh xạ Frobenius của $\mathbb{F}_p(x)$, vì $(f/g)^p = f^p/g^p$.
:::

::: check chk:idom-universal
1. Cho $\varphi : \mathbb{Z}[x] \to \mathbb{R}$ là phép lấy giá trị tại $\pi$. $\varphi$ có phải là đơn ánh không? Chấp nhận rằng $\pi$ không phải là nghiệm của đa thức khác không nào có hệ số nguyên. $\Phi$ làm gì với $(x^2 + 1)/(x - 3)$?
2. Vì sao phép lấy giá trị tại $2$, từ $\mathbb{Z}[x]$ vào $\mathbb{Q}$, không mở rộng được lên $\mathbb{Q}(x)$?
3. Trường con nhỏ nhất của $\mathbb{C}$ chứa $\mathbb{Z}[\sqrt{-5}]$ là gì?
:::
