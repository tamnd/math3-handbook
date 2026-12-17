---
title: Lời giải
source: content/A5-galois-theory/04-separability-normality/solutions.md
source_hash: "5299665d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sepn-derivative
1. Trên $\mathbb{F}_7$: $7x^6 + 9x^2 + 1 = 2x^2 + 1$. Trên $\mathbb{F}_3$, số hạng $3x^3$ bằng 0, nên đa thức là $x^7 + x$, có đạo hàm $7x^6 + 1 = x^6 + 1$.
2. $f = x^3 - 3x - 2$ và $f' = 3x^2 - 3$. Phép chia cho $f = \frac{x}{3}f' - 2x - 2$, và $-2x - 2$ chia hết $f'$. Vậy $\gcd(f, f') = x + 1$, và $-1$ là một nghiệm bội. Quả thật $f = (x + 1)^2(x - 2)$.
3. Đạo hàm là $2x = 0$. Vậy $f'(1) = 0$, và phần 1 nói rằng 1 là một nghiệm bội, như $(x + 1)^2$ cho thấy.
:::

::: answer chk:sepn-separable
1. $x^4 + 1$ và $4x^3$ có ước chung lớn nhất bằng 1, vì nghiệm duy nhất của $4x^3$ là 0, và 0 không phải là nghiệm của $x^4 + 1$. Vậy $x^4 + 1$ tách được. Tiếp theo, $x^4 + x^2 + 1 = (x^2 + x + 1)(x^2 - x + 1)$ không bất khả quy. Dù vậy nó vẫn tách được: các nghiệm của nó là các căn nguyên thủy bậc ba và bậc sáu của đơn vị, bốn số phân biệt.
2. $(x^3 - t)' = 3x^2 = 0$ và $(x^6 - t)' = 6x^5 = 0$, còn $(x^3 - x - t)' = -1$.
3. Ở đây $\beta = t$ nằm trong $K$, và $x^p - t^p = (x - t)^p$ không bất khả quy. Bước cuối của lập luận, rằng $t$ không phải là một lũy thừa bậc $p$, là chỗ cần đến $t$.
:::

::: answer chk:sepn-perfect
1. Không. Viết $u = t^2$; khi đó $\mathbb{F}_2(t^2) = \mathbb{F}_2(u)$, và $u$ không phải là một bình phương trong đó theo lập luận về bậc của @ex:sepn-xp-t. Vậy $x^2 - u = x^2 + t^2$ bất khả quy trên $\mathbb{F}_2(t^2)$, và đạo hàm của nó bằng 0.
2. Đạo hàm của $x^{p^n} - x$ là $p^nx^{p^n - 1} - 1 = -1$, và đạo hàm của $x^4 + x + 1$ trên $\mathbb{F}_2$ là $4x^3 + 1 = 1$. Một đa thức có đạo hàm là một hằng số khác không thì nguyên tố cùng nhau với đạo hàm đó, nên cả hai đều tách được.
3. $m_{\alpha, \mathbb{Q}} = x^3 - 2$ và $m_{\alpha, E} = x - \sqrt[3]{2}$. Đa thức thứ hai chia hết đa thức thứ nhất trong $E[x]$, như trong chứng minh của @prop:sepn-tower.
:::

::: answer chk:sepn-normal
1. Cả hai đều có. $\mathbb{Q}(\sqrt[4]{2}, i)$ là trường phân rã của $x^4 - 2$ trên $\mathbb{Q}(i)$, vì các nghiệm $\pm\sqrt[4]{2}$, $\pm i\sqrt[4]{2}$ của nó sinh ra trường này trên $\mathbb{Q}(i)$. Và $\mathbb{Q}(i)/\mathbb{Q}$ có bậc 2.
2. Có. $\omega$ và $\omega^2 = \bar\omega$ là các nghiệm của $x^2 + x + 1$, nên $\mathbb{Q}(\omega)$ là trường phân rã của nó.
3. $\mathbb{Q}(\sqrt 2 + \sqrt 3) = \mathbb{Q}(\sqrt 2, \sqrt 3)$ vốn đã chuẩn tắc, nên nó là bao đóng chuẩn tắc của chính nó.
:::

::: answer chk:sepn-embeddings
1. Bốn phép nhúng, mỗi phép ứng với một nghiệm $\pm\sqrt[4]{2}$, $\pm i\sqrt[4]{2}$ của đa thức bất khả quy $x^4 - 2$. Chỉ các nghiệm thực nằm trong $\mathbb{Q}(\sqrt[4]{2})$, nên có hai tự đẳng cấu: ánh xạ đồng nhất và $\sqrt[4]{2} \mapsto -\sqrt[4]{2}$.
2. $[L : K]_s = 4 = [L : K]$, vì $L/\mathbb{Q}$ tách được. Bốn phép nhúng đổi dấu của $\sqrt 2$ và $\sqrt 3$.
3. Có. Một tự đẳng cấu biến $\beta$ thành một nghiệm của $x^p - t = (x - \beta)^p$, tức là thành $\beta$.
:::

::: answer chk:sepn-primitive
1. Chỉ $c = 0$. Các giá trị xấu là $0$ và $-\sqrt 2/\sqrt 5$, và giá trị thứ hai là số vô tỉ.
2. $\gamma^2 = 5 + 2\sqrt 6$ và $\gamma^3 = (5 + 2\sqrt 6)(\sqrt 2 + \sqrt 3) = 5\sqrt 2 + 5\sqrt 3 + 4\sqrt 3 + 6\sqrt 2 = 11\sqrt 2 + 9\sqrt 3$. Vậy $\gamma^3 - 9\gamma = 2\sqrt 2$, và $\sqrt 2 = \frac12(\gamma^3 - 9\gamma)$.
3. $(s + t)^2 = s^2 + t^2 \in K$, và $s + t \notin K$: nếu không thì $t \in K(s)$, và $L = K(s)$ sẽ có bậc không quá 2, chứ không phải 4. Vậy đa thức tối tiểu là $x^2 + s^2 + t^2$, bằng $(x + s + t)^2$ trong đặc số 2.
:::

## Bài tập

::: solution exr:sepn-multiple-roots
$f' = 4x^3 - 6x^2 + 2 = 2(x - 1)^2(2x + 1)$. Ước chung lớn nhất là $(x - 1)^2$, vì $f(-\frac12) = \frac{1}{16} + \frac14 - 1 - 1 \neq 0$. Vậy nghiệm bội duy nhất là 1, và theo phần 4 của @thm:sepn-multiple-root, nó có bội 3. Thực hiện phép chia, $f = (x - 1)^3(x + 1)$. Nghiệm $-1$ là nghiệm đơn.
:::

::: solution exr:sepn-f3-cubic
$f' = 3x^2 + 1 = 1$, nên $f$ tách được. Vì $f(1) = 3 = 0$, $f$ có nghiệm 1 và không bất khả quy. Phép chia cho $f = (x - 1)(x^2 + x + 2)$. Đa thức bậc hai không có nghiệm trong $\mathbb{F}_3$: các giá trị của nó tại 0, 1, 2 là 2, 1, 2. Vậy phân tích thành các nhân tử bất khả quy là $(x - 1)(x^2 + x + 2)$.
:::

::: solution exr:sepn-sqrt23-normal
$L = \mathbb{Q}(\sqrt 2, \sqrt 3)$ là trường phân rã của $(x^2 - 2)(x^2 - 3)$, nên nó chuẩn tắc theo @thm:sepn-normal-splitting, và tách được theo @thm:sepn-char-zero. Một phép nhúng vào $\mathbb{C}$ biến $\sqrt 2$ thành $\pm\sqrt 2$ và $\sqrt 3$ thành $\pm\sqrt 3$, và cả bốn lựa chọn đều xảy ra theo @thm:sepn-embeddings, vì $[L : \mathbb{Q}] = 4$. Cả bốn ảnh đều là $L$, nên $\lvert\operatorname{Aut}(L/\mathbb{Q})\rvert = 4 = [L : \mathbb{Q}]$, như @prop:sepn-aut-equality dự đoán.
:::

::: solution exr:sepn-derivatives
Trên $\mathbb{F}_5$, $(x^{10} + x^5 + 1)' = 10x^9 + 5x^4 = 0$. Vậy $\gcd(f, f') = f$, và $f$ không tách được; thực ra $f = (x^2 + x + 1)^5$. Trên $\mathbb{F}_3$, $(x^6 + x^3 + x)' = 6x^5 + 3x^2 + 1 = 1$, nên đa thức này tách được. Trên $\mathbb{F}_2$, $(x^4 + x^2)' = 4x^3 + 2x = 0$, và $x^4 + x^2 = x^2(x + 1)^2$ không tách được.
:::

::: solution exr:sepn-artin-schreier
$f' = px^{p-1} - 1 = -1$, nên $\gcd(f, f') = 1$ và $f$ tách được. Nếu $f(\alpha) = 0$, thì theo @prop:idom-frobenius-hom
$$ (\alpha + 1)^p - (\alpha + 1) - 1 = \alpha^p + 1 - \alpha - 1 - 1 = f(\alpha) = 0 . $$
Bằng quy nạp, $\alpha + k$ là một nghiệm với $k = 0, 1, \dots, p - 1$. Đây là $p$ phần tử phân biệt, và $f$ có bậc $p$, nên chúng là mọi nghiệm.
:::

::: solution exr:sepn-primitive-i-fourth-root
$x^4 - 2$ bất khả quy theo Eisenstein, nên $[\mathbb{Q}(\alpha) : \mathbb{Q}] = 4$. Vì $\mathbb{Q}(\alpha) \subset \mathbb{R}$, $i \notin \mathbb{Q}(\alpha)$, và $[L : \mathbb{Q}(\alpha)] = 2$. Vậy $[L : \mathbb{Q}] = 8$.

$L$ là trường phân rã của $x^4 - 2$, nên nó có 8 tự đẳng cấu theo @prop:sepn-aut-equality. Mỗi tự đẳng cấu biến $\alpha$ thành một $i^a\alpha$ nào đó và $i$ thành $\pm i$, và có 8 cặp như vậy, nên mọi cặp đều xảy ra. Các ảnh của $\gamma = \alpha + i$ là tám số $i^a\alpha \pm i$. Nếu $i^a\alpha + \varepsilon i = i^{a'}\alpha + \varepsilon' i$ với $a \neq a'$, thì $\alpha = (\varepsilon' - \varepsilon)i/(i^a - i^{a'}) \in \mathbb{Q}(i)$, điều này sai vì $\alpha$ có bậc 4. Vậy $a = a'$ và $\varepsilon = \varepsilon'$. Tám giá trị này là các nghiệm phân biệt của $m_\gamma$, nên $[\mathbb{Q}(\gamma) : \mathbb{Q}] = 8$ và $L = \mathbb{Q}(\gamma)$. Gói này tìm được $m_\gamma = x^8 + 4x^6 + 2x^4 + 28x^2 + 1$.
:::

::: solution exr:sepn-degree-two
Tính chuẩn tắc là phần 4 của @ex:sepn-normal-examples. Cho đặc số khác 2, và $m_\alpha = x^2 + bx + c$. Đạo hàm $2x + b$ của nó khác 0, nên $m_\alpha$ tách được theo @thm:sepn-char-zero. Khi đó mọi phần tử của $L = K(\alpha)$ nằm trong một trường sinh bởi một phần tử tách được, nên $L/K$ tách được theo @cor:sepn-separable-tower. Hoàn thành bình phương, $\delta = \alpha + \frac b2$ có $\delta^2 = \frac{b^2}{4} - c = d \in K$, và $L = K(\delta) = K(\sqrt d)$. Trong đặc số 2, cho $K = \mathbb{F}_2(t)$ và $L = K(\beta)$ với $\beta^2 = t$. Theo @ex:sepn-xp-t với $p = 2$, $x^2 - t$ bất khả quy và không tách được, nên $L/K$ có bậc 2 và không tách được.
:::

::: solution exr:sepn-normal-closure-fourth-root
Cho $\alpha = \sqrt[4]{2}$. Đa thức tối tiểu là $x^4 - 2$, nên cách dựng sau @def:sepn-normal-closure cho $M = \mathbb{Q}(\alpha, i\alpha, -\alpha, -i\alpha) = \mathbb{Q}(\alpha, i)$. Theo @exr:sepn-primitive-i-fourth-root, nó có bậc 8. Có 4 phép K-nhúng của $\mathbb{Q}(\alpha)$ vào $M$, mỗi phép ứng với một nghiệm của $x^4 - 2$, và 2 tự đẳng cấu của $\mathbb{Q}(\alpha)$, ứng với các nghiệm $\pm\alpha$ nằm trong nó.
:::

::: solution exr:sepn-squarefree-compute
Phép thử `TestExerciseSquareFree` kiểm tra cả hai đáp số. Trên $\mathbb{Q}$, danh sách là $x - 2$, $x + 1$, $x - 1$:
$$ x^6 - 3x^5 + 6x^3 - 3x^2 - 3x + 2 = (x - 2)(x + 1)^2(x - 1)^3 . $$
Trên $\mathbb{F}_3$, đa thức có đạo hàm bằng 0, nên vòng lặp không tìm được gì, và căn bậc $p$ là $h = x^3 + x^2 + 2x + 2 = (x + 1)(x^2 - 1) = (x + 1)^2(x + 2)$. Khi đó
$$ x^9 + x^6 + 2x^3 + 2 = h^3 = (x + 1)^6(x + 2)^3 , $$
và ánh xạ được trả về là $\{3 \mapsto x + 2,\ 6 \mapsto x + 1\}$.
:::

::: solution exr:sepn-lean-separable
```lean
open Polynomial in
example : (X ^ 3 - C (2 : ℚ)).Separable := by
  exact Polynomial.separable_X_pow_sub_C (2 : ℚ) (by norm_num) (by norm_num)
```
`norm_num` thứ nhất chứng minh $(3 : \mathbb{Q}) \neq 0$ và `norm_num` thứ hai chứng minh $(2 : \mathbb{Q}) \neq 0$. Trong đặc số 3, sự kiện thứ nhất không đúng, và kết luận của bổ đề cũng vậy: ở đó $x^3 - 2 = (x + 1)^3$.
:::

::: solution exr:sepn-higher-multiplicity
Viết $f = (x - \alpha)^mg$ với $g(\alpha) \neq 0$. Như trong @thm:sepn-multiple-root,
$$ f' = (x - \alpha)^{m-1}\bigl(mg + (x - \alpha)g'\bigr) . $$
Vậy bội ít nhất là $m - 1$. Nếu $p \nmid m$, nhân tử thứ hai có giá trị $m\,g(\alpha) \neq 0$ tại $\alpha$, và bội đúng bằng $m - 1$. Nếu $p \mid m$, thì $mg = 0$ và $f' = (x - \alpha)^mg'$, nên bội ít nhất là $m$. Để có một ví dụ, lấy $f = x^p + x^{2p+1}$ trên $\mathbb{F}_p$. Nghiệm 0 có bội $p$, và $f' = (2p + 1)x^{2p} = x^{2p}$ có nghiệm 0 với bội $2p > p$.
:::

::: solution exr:sepn-normal-embeddings
Mọi đa thức tối tiểu $m_\alpha$ với $\alpha \in L$ có nghiệm $\alpha$ trong $M$, nên nó phân rã trên $M$, và $M$ là một trường như trong @sec:sepn-embeddings.

Giả sử $L/K$ chuẩn tắc, và cho $\sigma$ là một phép K-nhúng. Với $\alpha \in L$, $\sigma(\alpha)$ là một nghiệm của $m_\alpha$, và các nghiệm này nằm trong $L$. Vậy $\sigma(L) \subseteq L$, và cả hai đều có bậc $[L : K]$, nên $\sigma(L) = L$.

Giả sử mọi $\sigma$ đều có $\sigma(L) = L$. Cho $\alpha \in L$ và cho $\beta \in M$ là một nghiệm của $m_\alpha$. Theo @thm:splf-extension, có một phép K-nhúng $K(\alpha) \to M$ với $\alpha \mapsto \beta$. Nó mở rộng thành một $\sigma \colon L \to M$ nào đó, vì trong chứng minh của @thm:sepn-embeddings mỗi bước có ít nhất một cách mở rộng. Khi đó $\beta = \sigma(\alpha) \in \sigma(L) = L$. Vậy $m_\alpha$ phân rã trên $L$, và $L/K$ chuẩn tắc.
:::

::: solution exr:sepn-bad-c
Giả sử $\omega^a\theta + c\omega^b = \omega^{a'}\theta + c\omega^{b'}$ với $(a, b) \neq (a', b')$. Nếu $b = b'$, thì $a \neq a'$ và $\theta(\omega^a - \omega^{a'}) = 0$, điều không thể. Vậy $b \neq b'$, và $\omega^b - \omega^{b'} = \pm(\omega - \omega^2) = \pm i\sqrt 3$. Khi đó
$$ c = \theta\,\frac{\omega^{a'} - \omega^a}{\omega^b - \omega^{b'}} . $$
Với $a = a'$, đây là $c = 0$. Với $a \neq a'$, tử số là một trong các số $\pm(1 - \omega)$, $\pm(1 - \omega^2)$, $\pm(\omega - \omega^2)$, mỗi số có giá trị tuyệt đối $\sqrt 3$. Các thương là sáu căn bậc sáu của đơn vị; chẳng hạn $(1 - \omega)/(i\sqrt 3) = \omega^2$. Vậy các giá trị xấu là $c = 0$ và $c = \zeta\theta$ với $\zeta^6 = 1$, tổng cộng bảy giá trị. Nếu $\zeta\theta$ là số hữu tỉ, thì $\theta \in \mathbb{Q}(\omega)$, một trường bậc 2, trong khi $\theta$ có bậc 3. Vậy $c = 0$ là giá trị xấu hữu tỉ duy nhất, và với $c \in \mathbb{Q}$ khác không, sáu phần tử liên hợp của $\theta + c\omega$ phân biệt. Như trong @ex:sepn-cbrt2-omega-primitive, khi đó $\theta + c\omega$ là một phần tử nguyên thủy.
:::

::: solution exr:sepn-infinitely-many
Cho $c \neq c'$ trong $K$ và giả sử $F = K(s + ct) = K(s + c't)$. Khi đó $(c - c')t = (s + ct) - (s + c't) \in F$, nên $t \in F$, và khi đó $s \in F$. Vậy $F = L$. Nhưng $[F : K] \leq p$ theo chứng minh của @prop:sepn-no-primitive, trong khi $[L : K] = p^2$. Mâu thuẫn này cho thấy các trường $K(s + ct)$ đôi một phân biệt. Trường $K$ vô hạn, vì nó chứa $\mathbb{F}_p[s^p]$, nên có vô hạn trường như vậy, tất cả đều nằm giữa $K$ và $L$.
:::

::: solution exr:sepn-perfect-extension
Với $\alpha \in L$, $m_\alpha$ bất khả quy trên trường hoàn chỉnh $K$, nên nó tách được, và $\alpha$ tách được.

Cho $L/K$ hữu hạn. Trong đặc số 0, $L$ hoàn chỉnh theo @thm:sepn-perfect-fields. Trong đặc số $p$, cho $L^p = \{a^p : a \in L\}$. Đó là một trường con của $L$, ảnh của ánh xạ Frobenius, và nó chứa $K^p = K$. Ánh xạ Frobenius là một đẳng cấu $L \to L^p$ biến $K$ lên $K^p = K$. Vậy một cơ sở của $L$ trên $K$ được biến thành một cơ sở của $L^p$ trên $K$, và $[L^p : K] = [L : K]$. Vì $K \subseteq L^p \subseteq L$, công thức tháp cho $L^p = L$. Vậy ánh xạ Frobenius của $L$ là toàn ánh, và $L$ hoàn chỉnh theo @thm:sepn-perfect-fields.
:::

::: solution exr:sepn-steinitz
Nếu $L = K(\gamma)$, thì theo @exr:sepn-artin, mọi trường trung gian được sinh bởi các hệ số của một ước monic của $m_{\gamma, K}$ trong $L[x]$. Chỉ có hữu hạn ước như vậy, nên chỉ có hữu hạn trường trung gian.

Giả sử $L/K$ chỉ có hữu hạn trường trung gian. Nếu $K$ hữu hạn, thì $L$ cũng vậy, và $L^\times$ là cyclic (@prop:fab-field-cyclic), nên $L$ là mở rộng đơn. Cho $K$ vô hạn. Một mở rộng hữu hạn có dạng $K(\alpha_1, \dots, \alpha_n)$, nên bằng quy nạp, chỉ cần chứng minh rằng $K(\alpha, \beta)$ là mở rộng đơn. Các trường $K(\alpha + c\beta)$ với $c \in K$ là các trường trung gian, chỉ có hữu hạn, trong khi $K$ vô hạn. Vậy $K(\alpha + c\beta) = K(\alpha + c'\beta) = F$ với một cặp $c \neq c'$ nào đó. Khi đó $(c - c')\beta \in F$, nên $\beta \in F$ và $\alpha \in F$. Do đó $K(\alpha, \beta) = F = K(\alpha + c\beta)$. Steinitz đã chứng minh điều này trong [@steinitz1910].
:::

::: solution exr:sepn-artin
Các hệ số của $g$ nằm trong $E$, nên $E_0 \subseteq E$. Đa thức $g$ nằm trong $E_0[x]$, có nghiệm $\gamma$, và bất khả quy trên $E$, nên nó bất khả quy trên trường nhỏ hơn $E_0$. Vậy $g = m_{\gamma, E_0}$. Vì $L = E_0(\gamma) = E(\gamma)$, @thm:fext-degree-minpoly cho $[L : E_0] = \deg g = [L : E]$. Theo công thức tháp, $[E : E_0] = 1$, và $E = E_0$.

Vậy $E \mapsto m_{\gamma, E}$ là đơn ánh trên tập các trường trung gian, vì $E$ được khôi phục từ các hệ số. Mỗi $m_{\gamma, E}$ chia hết $m_{\gamma, K}$ trong $E[x]$, nên nó là một ước monic của $m_{\gamma, K}$ trong $L[x]$. Trên một trường phân rã của $m_{\gamma, K}$, đây là các tích của một số nhân tử tuyến tính, và chỉ có hữu hạn tích như vậy. Artin [@artin1944] dùng phép đếm này, cùng với chiều đảo của Steinitz, để chứng minh định lý phần tử nguyên thủy.
:::
