---
title: Tháp và trường hợp thành
source: content/A5-galois-theory/01-field-extensions/06-fext-tower.md
source_hash: "4c245b34"
translator: agent
reviewed_by: ""
---

A2 đã chứng minh công thức tháp (A2, @thm:fld-tower): nếu $K \subseteq E \subseteq L$ là các trường, thì
$$ [L : K] = [L : E] \cdot [E : K] , $$
với một cơ sở của $L$ trên $K$ gồm các tích của một cơ sở của $L$ trên $E$ và một cơ sở của $E$ trên $K$. Trong chương này, công thức trở thành một công cụ để tính bậc. Ứng dụng chính của nó là một quan hệ chia hết.

::: corollary cor:fext-degree-divides (Các bậc chia hết)
Cho $L/K$ là một mở rộng hữu hạn.

1. Nếu $E$ là một trường trung gian, thì $[E : K]$ chia hết $[L : K]$.
2. Nếu $\alpha \in L$, thì $\deg m_{\alpha, K}$ chia hết $[L : K]$.
:::

::: proof
1 là công thức tháp. Với 2, lấy $E = K(\alpha)$, mà bậc trên $K$ là $\deg m_{\alpha, K}$ theo @thm:fext-degree-minpoly.
:::

::: lean cor:fext-degree-divides
:::

Vậy một phần tử của một trường bậc 4 có bậc 1, 2 hoặc 4 trên $\mathbb{Q}$, không bao giờ là 3. Một trường trung gian $E$ của $\mathbb{Q}(\sqrt 2, \sqrt 3)/\mathbb{Q}$ có bậc 1, 2 hoặc 4. Bậc 1 nghĩa là $E = \mathbb{Q}$, và bậc 4 nghĩa là $E = \mathbb{Q}(\sqrt 2, \sqrt 3)$ theo công thức tháp, nên mọi trường còn lại có bậc 2, như @sec:fext-extensions đã hứa. Và một trường có bậc nguyên tố không có trường trung gian nào khác ngoài hai đầu (@exr:fext-prime-degree).

## Trường Q(∛2, ω)

Đa thức $x^3 - 2$ có ba nghiệm phức $\theta$, $\omega\theta$ và $\omega^2\theta$, trong đó $\theta = \sqrt[3]{2}$ là số thực và $\omega = e^{2\pi i/3}$ (@fig:fext-cube-roots). Trường nhỏ nhất chứa cả ba nghiệm là $L = \mathbb{Q}(\theta, \omega)$: nó chứa chúng, và một trường chứa $\theta$ và $\omega\theta$ thì chứa thương $\omega$ của chúng.

::: example ex:fext-cbrt2-omega (Bậc của Q(∛2, ω) là 6)
Đa thức tối tiểu của $\theta$ trên $\mathbb{Q}$ là $x^3 - 2$ (@ex:fext-cbrt2-degree), nên $[\mathbb{Q}(\theta) : \mathbb{Q}] = 3$. Số $\omega$ là một nghiệm của $x^2 + x + 1$ trên $\mathbb{Q}(\theta)$. Nó không nằm trong $\mathbb{Q}(\theta)$, vì $\mathbb{Q}(\theta) \subset \mathbb{R}$ và $\omega$ không phải là số thực. Vậy $x^2 + x + 1$ không có nghiệm trong $\mathbb{Q}(\theta)$, và vì có bậc 2, nó bất khả quy trên $\mathbb{Q}(\theta)$. Do đó $[L : \mathbb{Q}(\theta)] = 2$ và
$$ [\mathbb{Q}(\sqrt[3]{2}, \omega) : \mathbb{Q}] = 2 \cdot 3 = 6 , $$
với cơ sở $1, \theta, \theta^2, \omega, \omega\theta, \omega\theta^2$. Đây là tháp bên trái của @fig:fext-cbrt2-tower.
:::

::: figure fig:fext-cbrt2-tower {fig=a5-fext-cbrt2-tower width=0.8}
Hai tháp từ $\mathbb{Q}$ tới $\mathbb{Q}(\sqrt[3]{2}, \omega)$. Bên trái: qua $\mathbb{Q}(\sqrt[3]{2})$, với các bậc 3 rồi 2. Bên phải: qua $\mathbb{Q}(\omega)$, với các bậc 2 rồi 3. Cả hai tích đều là 6.
:::

Tháp còn lại trong @fig:fext-cbrt2-tower đi qua $\mathbb{Q}(\omega)$, có bậc 2. Công thức tháp với 6 cho $[L : \mathbb{Q}(\omega)] = 3$, nên $x^3 - 2$ vẫn bất khả quy trên $\mathbb{Q}(\omega)$, một sự kiện khó kiểm tra trực tiếp hơn. Các trường $\mathbb{Q}(\omega\theta)$ và $\mathbb{Q}(\omega^2\theta)$ là thêm hai trường trung gian bậc 3. Chương 6 chỉ ra rằng bốn trường này, cùng với hai đầu, là tất cả các trường trung gian.

## Một phần tử bậc 6

Cho $\gamma = \sqrt 2 + \sqrt[3]{3}$. Bậc của nó trên $\mathbb{Q}$ là bậc của một trường, và công thức tháp tính được bậc đó mà không cần một lũy thừa nào của $\gamma$.

::: example ex:fext-sqrt2-cbrt3 (Bậc của √2 + ∛3)
Trước hết, $\mathbb{Q}(\gamma) = \mathbb{Q}(\sqrt 2, \sqrt[3]{3})$. Bao hàm $\subseteq$ là rõ ràng. Với $\supseteq$, lập phương hai vế của $\gamma - \sqrt 2 = \sqrt[3]{3}$:
$$ \gamma^3 - 3\sqrt 2\,\gamma^2 + 6\gamma - 2\sqrt 2 = 3 , \qquad\text{nên}\qquad \sqrt 2 = \frac{\gamma^3 + 6\gamma - 3}{3\gamma^2 + 2} . $$
Vậy $\sqrt 2 \in \mathbb{Q}(\gamma)$, và khi đó $\sqrt[3]{3} = \gamma - \sqrt 2$ cũng vậy. Bây giờ cho $L = \mathbb{Q}(\sqrt 2, \sqrt[3]{3})$. Nó chứa $\mathbb{Q}(\sqrt 2)$ bậc 2 và $\mathbb{Q}(\sqrt[3]{3})$ bậc 3, nên 2 và 3 chia hết $[L : \mathbb{Q}]$ theo @cor:fext-degree-divides, và 6 cũng vậy. Mặt khác, $\sqrt[3]{3}$ là một nghiệm của $x^3 - 3$ trên $\mathbb{Q}(\sqrt 2)$, nên $[L : \mathbb{Q}(\sqrt 2)] \le 3$ và $[L : \mathbb{Q}] \le 6$. Do đó
$$ [\mathbb{Q}(\sqrt 2 + \sqrt[3]{3}) : \mathbb{Q}] = 6 . $$
:::

@fig:fext-tower cho thấy hai tháp mà lập luận này dùng.

Vậy đa thức tối tiểu của $\gamma$ có bậc 6. @exr:fext-sqrt2-cbrt3-minpoly tính được nó là
$$ x^6 - 6x^4 - 6x^3 + 12x^2 - 36x + 1 , $$
và các phép thử của `numfield` tìm ra cùng đa thức đó bằng phương pháp của mục sau.

::: figure fig:fext-tower {fig=a5-fext-tower width=0.8}
Hai tháp của $\mathbb{Q}(\sqrt 2, \sqrt[3]{3})$. Qua $\mathbb{Q}(\sqrt 2)$, các bước có bậc 2 và 3; qua $\mathbb{Q}(\sqrt[3]{3})$, chúng có bậc 3 và 2. Bậc 6 của đỉnh là một bội của 2 và của 3.
:::

## Trường hợp thành

Trong cả hai ví dụ, trường ở đỉnh là trường nhỏ nhất chứa hai trường cho trước.

::: definition def:fext-compositum (Trường hợp thành)
Cho $E$ và $F$ là các trường con của một trường $L$. **Trường hợp thành** $EF$ là trường con nhỏ nhất của $L$ chứa $E$ và $F$, tức là giao của mọi trường con như vậy.
:::

::: lean def:fext-compositum
:::

Nếu $E = K(\alpha_1, \dots, \alpha_r)$ và $F = K(\beta_1, \dots, \beta_s)$, thì $EF = K(\alpha_1, \dots, \alpha_r, \beta_1, \dots, \beta_s)$. Vậy $\mathbb{Q}(\sqrt 2)\mathbb{Q}(\sqrt 3) = \mathbb{Q}(\sqrt 2, \sqrt 3)$. Trường hợp thành phụ thuộc vào $L$: $E$ và $F$ phải nằm trong cùng một trường thì ta mới ghép chúng được. Để chặn bậc của nó, ta cần một bổ đề về miền nguyên.

::: lemma lem:fext-domain-field (Một miền nguyên hữu hạn chiều là một trường)
Cho $K$ là một trường và $R$ là một [[integral-domain|miền nguyên]] chứa $K$ như một vành con. Nếu $R$ hữu hạn chiều như một không gian trên $K$, thì $R$ là một trường.
:::

::: proof
Cho $r \in R$ khác không. Ánh xạ $\mu_r \colon R \to R$, $x \mapsto rx$, là $K$-tuyến tính. Nó là đơn ánh, vì trong một miền nguyên $rx = 0$ buộc $x = 0$. Một ánh xạ tuyến tính đơn ánh từ một không gian hữu hạn chiều vào chính nó là toàn ánh, nên $rx = 1$ với một $x$ nào đó.
:::

::: lean lem:fext-domain-field
:::

::: proposition prop:fext-compositum-degree (Bậc của một trường hợp thành)
Cho $E$ và $F$ là các trường trung gian của $L/K$, với $E/K$ hữu hạn. Khi đó:

1. $[EF : F] \le [E : K]$, và do đó $[EF : K] \le [E : K] \cdot [F : K]$.
2. Nếu $[E : K]$ và $[F : K]$ hữu hạn và nguyên tố cùng nhau, thì $[EF : K] = [E : K] \cdot [F : K]$.
:::

::: proof
1. Cho $e_1, \dots, e_n$ là một cơ sở của $E$ trên $K$, và cho $R$ là tập các tổng $\sum_i f_ie_i$ với $f_i \in F$. Nó đóng với phép nhân, vì mỗi $e_ie_j$ nằm trong $E$ và là một tổ hợp với hệ số trong $K$ của các $e_k$. Vậy $R$ là một vành con của $L$ chứa $E$ và $F$. Nó là một miền nguyên, vì là một vành con của một trường, và nó có số chiều không quá $n$ trên $F$. Theo @lem:fext-domain-field, nó là một trường, nên $EF \subseteq R$. Bao hàm ngược lại đúng vì $EF$ là một trường chứa các $f_i$ và các $e_i$. Vậy $EF = R$ và $[EF : F] \le n$. Công thức tháp trên $F$ cho cận thứ hai.
2. Theo 1, $[EF : K]$ hữu hạn. Theo @cor:fext-degree-divides, $[E : K]$ và $[F : K]$ chia hết $[EF : K]$. Chúng nguyên tố cùng nhau, nên tích của chúng chia hết nó, và 1 chặn nó bởi tích đó.
:::

::: lean prop:fext-compositum-degree
:::

Phần 2 lại cho bậc 6 của @ex:fext-sqrt2-cbrt3, với $E = \mathbb{Q}(\sqrt 2)$ và $F = \mathbb{Q}(\sqrt[3]{3})$. Khi các bậc không nguyên tố cùng nhau, cận có thể là ngặt.

::: example ex:fext-compositum-strict (Một trường hợp thành bậc 6, không phải 9)
Cho $E = \mathbb{Q}(\theta)$ và $F = \mathbb{Q}(\omega\theta)$ với $\theta = \sqrt[3]{2}$, hai trường bậc 3. Trường hợp thành của chúng chứa $\omega = \omega\theta/\theta$, nên nó là $\mathbb{Q}(\theta, \omega)$, có bậc $6 < 3 \cdot 3$. Ở đây $[EF : F] = 2$, nhỏ hơn $[E : K] = 3$.
:::

::: pitfall pit:fext-compositum-intersection (Giao tầm thường không làm các bậc nhân với nhau)
Với các không gian vectơ con, $\dim(U + W) = \dim U + \dim W$ khi $U \cap W = 0$. Điều tương tự sai với các trường. Trong @ex:fext-compositum-strict, $E \cap F$ có bậc chia hết 3 trên $\mathbb{Q}$, và bậc đó không là 3 vì $E \neq F$ ($E$ là thực còn $F$ thì không). Vậy $E \cap F = \mathbb{Q}$, nhưng vẫn có $[EF : \mathbb{Q}] = 6$, không phải 9. Các bậc nguyên tố cùng nhau, như trong @prop:fext-compositum-degree, là một phép thử an toàn; giao tầm thường thì không.
:::

::: check chk:fext-tower
1. Một phần tử của $\mathbb{Q}(\sqrt[3]{2}, \omega)$ có thể có bậc 4 trên $\mathbb{Q}$ không?
2. Tìm $[\mathbb{Q}(\sqrt[4]{2}, i) : \mathbb{Q}]$, biết rằng $x^4 - 2$ bất khả quy trên $\mathbb{Q}$.
3. Trường hợp thành của $\mathbb{Q}(\sqrt 2)$ và $\mathbb{Q}(\sqrt 8)$ trong $\mathbb{R}$ là gì, và bậc của nó là bao nhiêu?
:::
