---
title: Phần tử đại số và phần tử siêu việt
source: content/A5-galois-theory/01-field-extensions/04-fext-algebraic.md
source_hash: "86b854c4"
translator: agent
reviewed_by: ""
---

Số $\sqrt[3]{2}$ là một nghiệm của $x^3 - 2$, và trường $\mathbb{Q}(\sqrt[3]{2})$ có cơ sở $1, \sqrt[3]{2}, \sqrt[3]{4}$ gồm ba phần tử. Số $\pi$ không là nghiệm của đa thức hữu tỉ khác không nào, và $\mathbb{Q}(\pi)$ có bậc vô hạn. Mục này chỉ ra rằng đây là hai trường hợp duy nhất, và trong trường hợp thứ nhất, một đa thức chi phối toàn bộ trường.

## Ánh xạ lấy giá trị

Cho $L/K$ là một mở rộng và $\alpha \in L$. Ánh xạ lấy giá trị
$$ \operatorname{ev}_\alpha \colon K[x] \to L, \qquad f \mapsto f(\alpha), $$
là một đồng cấu vành, và ảnh của nó là vành $K[\alpha]$ của @sec:fext-adjoin. Hạt nhân của nó là iđêan các đa thức triệt tiêu tại $\alpha$. Vành $K[x]$ là một miền iđêan chính (A4, @cor:ufd-polynomial-field), nên hạt nhân là $(0)$ hoặc $(m)$ với một đa thức $m$ có bậc ít nhất 1, mà ta có thể chọn là monic. @fig:fext-evaluation cho thấy ánh xạ này.

::: figure fig:fext-evaluation {fig=a5-fext-evaluation width=0.9}
Ánh xạ lấy giá trị $f \mapsto f(\alpha)$ từ $K[x]$ tới $L$ với một $\alpha$ đại số. Các đa thức triệt tiêu tại $\alpha$ tạo thành iđêan $(m)$, được tô bóng ở bên trái. Mỗi lớp $f + (m)$ được gửi tới một phần tử của ảnh $K(\alpha)$ ở bên phải, nên $K[x]/(m) \cong K(\alpha)$.
:::

::: definition def:fext-algebraic (Phần tử đại số và phần tử siêu việt)
Cho $L/K$ là một mở rộng và $\alpha \in L$. Khi đó $\alpha$ là **đại số** trên $K$ khi $f(\alpha) = 0$ với một $f \in K[x]$ khác không nào đó, và là **siêu việt** trên $K$ trong trường hợp ngược lại.
:::

::: lean def:fext-algebraic
:::

::: definition def:fext-minimal-polynomial (Đa thức tối tiểu của một phần tử)
Cho $\alpha$ là đại số trên $K$. **Đa thức tối tiểu của một phần tử** $\alpha$ trên $K$ là đa thức monic $m_\alpha$ sinh ra hạt nhân của $\operatorname{ev}_\alpha$. Khi trường là quan trọng, ta viết $m_{\alpha, K}$. **Bậc của một phần tử đại số** $\alpha$ trên $K$ là $\deg m_\alpha$.
:::

::: lean def:fext-minimal-polynomial
:::

Vậy $m_\alpha(\alpha) = 0$, và mọi $f \in K[x]$ với $f(\alpha) = 0$ đều là một bội của $m_\alpha$. Các chữ “đại số” và “siêu việt” luôn nói về một trường. Các số phức đại số trên $\mathbb{Q}$ là các [[algebraic-number|số đại số]] của các tập sách phổ thông. Mọi $\alpha \in K$ đều đại số trên $K$, với $m_\alpha = x - \alpha$, và $\pi$ đại số trên $\mathbb{R}$, dù nó siêu việt trên $\mathbb{Q}$.

::: proposition prop:fext-minpoly-unique (Nhận ra đa thức tối tiểu)
Cho $\alpha$ là đại số trên $K$.

1. $m_\alpha$ bất khả quy trên $K$.
2. Nếu $f \in K[x]$ là monic, bất khả quy và $f(\alpha) = 0$, thì $f = m_\alpha$.
3. $m_\alpha$ là đa thức monic có bậc nhỏ nhất nhận $\alpha$ làm nghiệm.
:::

::: proof
1. Giả sử $m_\alpha = gh$ với $g$ và $h$ có bậc nhỏ hơn. Khi đó $g(\alpha)h(\alpha) = 0$ trong trường $L$, nên $g(\alpha) = 0$ hoặc $h(\alpha) = 0$. Khi đó $m_\alpha$ chia hết $g$ hoặc $h$, là các đa thức có bậc nhỏ hơn và khác không. Điều này không thể xảy ra.
2. $f$ nằm trong hạt nhân, nên $m_\alpha$ chia hết $f$. Vì $f$ bất khả quy và $m_\alpha$ không phải là một hằng số, $f = c\,m_\alpha$ với $c \in K$, và $c = 1$ vì cả hai đều monic.
3. Mọi đa thức khác không có nghiệm $\alpha$ đều là một bội của $m_\alpha$, nên nó có bậc ít nhất là $\deg m_\alpha$.
:::

::: lean prop:fext-minpoly-unique
:::

Phần 2 là cách thông thường để tìm một đa thức tối tiểu: hãy đoán một đa thức monic có nghiệm $\alpha$, và chứng minh rằng nó bất khả quy.

::: example ex:fext-cbrt2-degree (Căn bậc ba của 2)
Đa thức $x^3 - 2$ bất khả quy trên $\mathbb{Q}$ theo tiêu chuẩn Eisenstein tại $p = 2$ (A4, @thm:irrt-eisenstein). Nó là monic và có nghiệm $\sqrt[3]{2}$, nên nó là đa thức tối tiểu của $\sqrt[3]{2}$ trên $\mathbb{Q}$, và $\sqrt[3]{2}$ có bậc 3. Theo cùng cách đó, $x^n - 2$ bất khả quy với mọi $n \geq 1$, nên $\sqrt[n]{2}$ có bậc $n$ trên $\mathbb{Q}$.
:::

::: example ex:fext-minpoly-examples (Thêm các đa thức tối tiểu)
1. Đa thức tối tiểu của $i$ trên $\mathbb{Q}$ là $x^2 + 1$, và trên $\mathbb{C}$ nó là $x - i$. Cùng một phần tử có các đa thức tối tiểu khác nhau trên các trường khác nhau.
2. Đa thức tối tiểu của $\omega = e^{2\pi i/3}$ trên $\mathbb{Q}$ là $x^2 + x + 1$: nó có nghiệm $\omega$, và nó không có nghiệm hữu tỉ, nên nó bất khả quy, vì nó có bậc 2.
3. Đa thức tối tiểu của $\sqrt 2 + \sqrt 3$ trên $\mathbb{Q}$ là $x^4 - 10x^2 + 1$. Bình phương $\theta - \sqrt 2 = \sqrt 3$ cho $\theta^2 - 2\sqrt 2\theta - 1 = 0$, và bình phương $\theta^2 - 1 = 2\sqrt 2\theta$ cho $\theta^4 - 10\theta^2 + 1 = 0$. @exr:fext-sqrt23-minpoly chứng minh rằng đa thức này bất khả quy.
4. Lớp $\alpha$ của $x$ trong $\mathbb{F}_4$ có đa thức tối tiểu $x^2 + x + 1$ trên $\mathbb{F}_2$.
:::

## Cấu trúc của K(α)

::: theorem thm:fext-simple-structure (Cấu trúc của một mở rộng đại số đơn)
Cho $L/K$ là một mở rộng, và cho $\alpha \in L$ là đại số trên $K$ với đa thức tối tiểu $m$ bậc $n$. Khi đó:

1. $K[\alpha] = K(\alpha)$;
2. ánh xạ $K[x]/(m) \to K(\alpha)$, $f + (m) \mapsto f(\alpha)$, là một đẳng cấu trường;
3. các phần tử $1, \alpha, \dots, \alpha^{n-1}$ tạo thành một cơ sở của $K(\alpha)$ trên $K$.
:::

::: proof
Ánh xạ $\operatorname{ev}_\alpha$ có hạt nhân $(m)$ và ảnh $K[\alpha]$. Theo định lý đẳng cấu thứ nhất cho vành (A4, @thm:rquo-first-isomorphism), nó cho một đẳng cấu $K[x]/(m) \to K[\alpha]$. Đa thức $m$ bất khả quy theo @prop:fext-minpoly-unique, nên $K[x]/(m)$ là một trường (A4, @prop:rquo-irreducible-maximal). Vậy $K[\alpha]$ là một trường. Nó chứa $K$ và $\alpha$, và nó nằm trong mọi trường con chứa $K$ và $\alpha$, nên $K[\alpha] = K(\alpha)$. Điều này chứng minh phần 1 và 2. Phần 3 suy ra từ cơ sở $1, x, \dots, x^{n-1}$ của $K[x]/(m)$ (A4, @thm:rquo-adjoin-root), cơ sở mà đẳng cấu gửi tới $1, \alpha, \dots, \alpha^{n-1}$.
:::

::: lean thm:fext-simple-structure
:::

::: theorem thm:fext-degree-minpoly (Bậc của K(α))
Cho $L/K$ là một mở rộng và $\alpha \in L$.

1. Nếu $\alpha$ đại số trên $K$, thì $[K(\alpha) : K] = \deg m_\alpha$.
2. $\alpha$ đại số trên $K$ khi và chỉ khi $[K(\alpha) : K]$ hữu hạn.
:::

::: proof
1. Đây là phần 3 của @thm:fext-simple-structure.
2. Nếu $\alpha$ đại số, thì bậc hữu hạn theo phần 1. Nếu $[K(\alpha) : K] = n$ hữu hạn, thì $n + 1$ phần tử $1, \alpha, \dots, \alpha^n$ phụ thuộc tuyến tính trên $K$. Một quan hệ phụ thuộc $c_0 + c_1\alpha + \dots + c_n\alpha^n = 0$ với một $c_i \neq 0$ nào đó là một đa thức khác không có nghiệm $\alpha$.
:::

::: lean thm:fext-degree-minpoly
:::

Vậy bậc của phần tử $\alpha$ và bậc của mở rộng $K(\alpha)/K$ là cùng một số. Định lý cũng nói rằng hai nghiệm của cùng một đa thức bất khả quy sinh ra các trường đẳng cấu. Ví dụ $\mathbb{Q}(\sqrt[3]{2})$ và $\mathbb{Q}(\omega\sqrt[3]{2})$ đều đẳng cấu với $\mathbb{Q}[x]/(x^3 - 2)$, dù trường thứ nhất nằm trong $\mathbb{R}$ còn trường thứ hai thì không. Chương 2 nghiên cứu các đẳng cấu này.

## Phần tử siêu việt

::: proposition prop:fext-transcendental (Ghép thêm một phần tử siêu việt)
Cho $t \in L$ là siêu việt trên $K$. Khi đó $K[t] \cong K[x]$, và $K(t)$ đẳng cấu với trường $K(x)$ các hàm hữu tỉ, qua ánh xạ $f(x)/g(x) \mapsto f(t)/g(t)$. Nói riêng, $[K(t) : K] = \infty$.
:::

::: proof
Hạt nhân của $\operatorname{ev}_t$ là $(0)$, nên $\operatorname{ev}_t$ là một đẳng cấu từ $K[x]$ lên $K[t]$. Với $g \neq 0$ ta có $g(t) \neq 0$, nên $f/g \mapsto f(t)/g(t)$ được định nghĩa trên $K(x)$. Nó được định nghĩa tốt: nếu $f/g = f'/g'$, thì $fg' = f'g$, nên $f(t)g'(t) = f'(t)g(t)$. Nó là một đồng cấu trường, nên nó là đơn ánh theo @prop:fext-hom-injective. Ảnh của nó là $K(t)$ theo @prop:fext-adjoin-quotients.
:::

::: lean prop:fext-transcendental
:::

Hermite đã chứng minh năm 1873 rằng $e$ siêu việt trên $\mathbb{Q}$ [@hermite1873], và Lindemann đã chứng minh điều tương tự cho $\pi$ năm 1882 [@lindemann1882]. Các chứng minh của họ dùng giải tích và vượt ra ngoài chương này. Chương 11 chứng minh rằng số $\sum_{k \geq 1} 10^{-k!}$ là siêu việt, và hầu hết các số thực đều siêu việt, theo nghĩa các số đại số tạo thành một tập đếm được.

::: pitfall pit:fext-root-not-minpoly (Một đa thức có nghiệm đó không phải lúc nào cũng là đa thức tối tiểu)
Số $\alpha = 1 + i$ là một nghiệm của đa thức monic $x^4 + 4$, nhưng $\alpha$ có bậc 2 trên $\mathbb{Q}$, không phải 4. Đa thức phân tích thành $x^4 + 4 = (x^2 - 2x + 2)(x^2 + 2x + 2)$, và $m_\alpha = x^2 - 2x + 2$. Trước khi gọi một đa thức là đa thức tối tiểu, hãy chứng minh rằng nó bất khả quy.
:::

::: check chk:fext-algebraic
1. Tìm đa thức tối tiểu của $\sqrt 5$ trên $\mathbb{Q}$ và trên $\mathbb{Q}(\sqrt 5)$.
2. Bậc của $\sqrt[5]{3}$ trên $\mathbb{Q}$ là bao nhiêu?
3. $\sqrt 2$ có đại số trên $\mathbb{Q}(\pi)$ không? $\pi$ có đại số trên $\mathbb{Q}(\pi^2)$ không?
4. Hãy cho một cơ sở của $\mathbb{Q}(\sqrt[4]{2})$ trên $\mathbb{Q}$.
:::
