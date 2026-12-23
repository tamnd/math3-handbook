---
title: "Các phép nhúng"
source: content/T2-algebraic-number-theory/01-number-fields/04-nfld-embeddings.md
source_hash: "3377101f"
translator: agent
reviewed_by: ""
---

Một *phép nhúng* của một trường số $K$ là một đồng cấu trường $\sigma \colon K \to \mathbb{C}$. Nó đơn ánh (A5, @prop:fext-hom-injective), và nó giữ cố định mọi số hữu tỉ, vì $\sigma(1) = 1$. Vậy một phép nhúng cho thấy $K$ như một trường con của $\mathbb{C}$. Bây giờ ta đếm những bức tranh này, và ta nhìn tất cả chúng cùng nhau.

::: proposition prop:nfld-embeddings (Các phép nhúng của một trường số)
Cho $K = \mathbb{Q}(\theta)$ là một trường số bậc $n$, và cho $f$ là đa thức tối tiểu của $\theta$.

1. $f$ có $n$ nghiệm phân biệt $\theta_1, \dots, \theta_n$ trong $\mathbb{C}$. Với mỗi $i$ có đúng một phép nhúng $\sigma_i$ của $K$ với $\sigma_i(\theta) = \theta_i$, và $\sigma_1, \dots, \sigma_n$ là mọi phép nhúng của $K$.
2. Cho $\alpha \in K$ có đa thức tối tiểu $m_\alpha$ bậc $d$. Khi đó
$$ \prod_{i=1}^{n} (x - \sigma_i(\alpha)) = m_\alpha(x)^{n/d} . $$ {#eq:nfld-char-poly}
:::

::: proof
1. Đa thức $f$ bất khả quy trên một trường có đặc số $0$, nên nó không có nghiệm bội (A5, @thm:sepn-char-zero), và nó có $n$ nghiệm phân biệt trong $\mathbb{C}$. Với mỗi $i$ ánh xạ $u(x) \mapsto u(\theta_i)$ trên $\mathbb{Q}[x]$ đưa $f$ đến $0$. Theo @eq:nfld-presentation nó cho một đồng cấu $\sigma_i \colon K \to \mathbb{C}$ với $\sigma_i(\theta) = \theta_i$. Một phép nhúng $\sigma$ được biết khi $\sigma(\theta)$ được biết, vì $\sigma(u(\theta)) = u(\sigma(\theta))$ với $u \in \mathbb{Q}[x]$. Vì $f(\sigma(\theta)) = \sigma(f(\theta)) = 0$, giá trị $\sigma(\theta)$ là một trong các $\theta_i$.
2. Gọi $P(x)$ là tích ở vế trái. Viết $\alpha = u(\theta)$ với $u \in \mathbb{Q}[x]$. Khi đó $P(x) = \prod_i (x - u(\theta_i))$ đối xứng theo các nghiệm của $f$, nên các hệ số của nó thuộc $\mathbb{Q}$ (A5, @cor:splf-symmetric-roots). Mỗi nghiệm $\sigma_i(\alpha)$ của $P$ là một nghiệm của $m_\alpha$, vì $m_\alpha(\sigma_i(\alpha)) = \sigma_i(m_\alpha(\alpha)) = 0$. Cho $g$ là một nhân tử monic bất khả quy của $P$ trong $\mathbb{Q}[x]$. Nó có một nghiệm chung với $m_\alpha$, và cả hai đều bất khả quy, nên $g = m_\alpha$. Khi đó $P$ là một lũy thừa của $m_\alpha$, và các bậc cho số mũ $n/d$.
:::

::: lean prop:nfld-embeddings
:::

Các nghiệm của $m_\alpha$ trong $\mathbb{C}$ là các *liên hợp* của $\alpha$. Theo phần 2, các số $\sigma_1(\alpha), \dots, \sigma_n(\alpha)$ là các liên hợp của $\alpha$, mỗi liên hợp $n/d$ lần. Nói riêng, $K = \mathbb{Q}(\alpha)$ khi và chỉ khi các số $\sigma_i(\alpha)$ đều khác nhau. Đa thức trong @eq:nfld-char-poly cũng là đa thức đặc trưng của phép nhân với $\alpha$ trên $K$. Để thấy điều đó, hãy chọn một cơ sở của $K$ trên $\mathbb{Q}(\alpha)$. Khi đó $K$ là một tổng trực tiếp của $n/d$ bản sao của $\mathbb{Q}(\alpha)$, và trên mỗi bản sao đa thức đặc trưng là $m_\alpha$ (A5, @prop:fext-operator-minpoly). Vậy vết và chuẩn của $\alpha$ là
$$ \operatorname{Tr}(\alpha) = \sum_{i=1}^{n} \sigma_i(\alpha), \qquad \operatorname{N}(\alpha) = \prod_{i=1}^{n} \sigma_i(\alpha) . $$ {#eq:nfld-trace-norm}
Chương 2 đưa hai số này vào làm việc.

@fig:nfld-conjugates cho thấy các liên hợp của ba số sinh ra các trường số.

::: figure fig:nfld-conjugates {fig=t2-nfld-conjugates width=1}
Các liên hợp của ba số trong mặt phẳng phức. Bên trái: $\sqrt[3]{2}$, có một liên hợp thực và một cặp phức trên cùng đường tròn. Ở giữa: $\zeta_5$, có bốn liên hợp trên đường tròn đơn vị. Bên phải: $\sqrt 2 + \sqrt 3$, có bốn liên hợp thực $\pm\sqrt 2 \pm \sqrt 3$.
:::

Với $K = \mathbb{Q}(\sqrt[3]{2})$ phép nhúng thứ nhất có ảnh $K$ trên đường thẳng thực. Ảnh của hai phép nhúng kia là các trường $\mathbb{Q}(\zeta_3\sqrt[3]{2})$ và $\mathbb{Q}(\zeta_3^2\sqrt[3]{2})$, chứa những số không thực.

## Phép nhúng thực và phép nhúng phức

Nếu $\sigma$ là một phép nhúng của $K$, thì $\overline{\sigma}$ cũng vậy, với $\overline{\sigma}(\alpha) = \overline{\sigma(\alpha)}$. Ta có $\overline{\sigma} = \sigma$ khi và chỉ khi $\sigma(K) \subset \mathbb{R}$. Trong trường hợp này $\sigma$ là một *phép nhúng thực*. Các phép nhúng còn lại, gọi là phức, đi thành các cặp $\sigma, \overline{\sigma}$.

::: definition def:nfld-signature (Ký số)
Gọi $r_1$ là số phép nhúng thực của $K$, và gọi $r_2$ là số cặp phép nhúng phức. Cặp $(r_1, r_2)$ là **ký số của trường số** $K$, và
$$ r_1 + 2r_2 = n . $$ {#eq:nfld-signature}
Một **trường hoàn toàn thực** là một trường số với $r_2 = 0$, và một *trường hoàn toàn phức* là một trường số với $r_1 = 0$.
:::

::: lean def:nfld-signature
:::

Định nghĩa không dùng phần tử nguyên thủy nào. Nhưng ta có thể đọc ký số từ một phần tử như vậy: $\sigma_i$ là thực khi và chỉ khi $\theta_i$ thực, vì $\sigma_i(K) = \mathbb{Q}(\theta_i)$. Vậy $r_1$ là số nghiệm thực của $f$, với mọi cách chọn $\theta$. @fig:nfld-signature cho thấy cách đọc nó từ một đồ thị.

::: figure fig:nfld-signature {fig=t2-nfld-signature width=0.95}
Đồ thị của $x^3 - 2$, có một nghiệm thực, và của $x^3 - 3x + 1$, có ba nghiệm thực. Các trường mà những đa thức này xác định có các ký số $(1, 1)$ và $(3, 0)$.
:::

::: example ex:nfld-signature (Các ký số)
1. Trường bậc hai $\mathbb{Q}(\sqrt d)$ có ký số $(2, 0)$ với $d > 0$ và $(0, 1)$ với $d < 0$. Đây là các *trường bậc hai thực* và các *trường bậc hai ảo*.
2. Đa thức $x^3 - 2$ đồng biến và có một nghiệm thực, nên $\mathbb{Q}(\sqrt[3]{2})$ có ký số $(1, 1)$.
3. Cho $f(x) = x^3 - 3x + 1$. Các giá trị $f(-2) = -1$, $f(-1) = 3$, $f(1) = -1$ và $f(2) = 3$ cho thấy có một nghiệm trong mỗi khoảng $(-2, -1)$, $(-1, 1)$ và $(1, 2)$. Các số $\pm 1$ không phải là nghiệm, nên $f$ bất khả quy trên $\mathbb{Q}$, và trường của nó hoàn toàn thực với ký số $(3, 0)$.
4. Với $m \geq 3$ không có căn nguyên thủy bậc $m$ nào của đơn vị là số thực. Vậy $\mathbb{Q}(\zeta_m)$ là hoàn toàn phức, với ký số $(0, \varphi(m)/2)$.
:::

Một trường có thể không hoàn toàn thực cũng không hoàn toàn phức, như $\mathbb{Q}(\sqrt[3]{2})$ cho thấy. Với bậc $n$ lẻ, @eq:nfld-signature cho $r_1 \geq 1$: một trường có bậc lẻ có một phép nhúng thực.

## Trù mật trên đường thẳng, rời rạc trong mặt phẳng

Một phép nhúng thực đơn lẻ là một bức tranh tồi về các số nguyên của $\mathbb{Q}(\sqrt 2)$. Số $\varepsilon = \sqrt 2 - 1$ thuộc $\mathbb{Z}[\sqrt 2]$ và nằm giữa $0$ và $1$, nên các lũy thừa của nó là các phần tử của $\mathbb{Z}[\sqrt 2]$ tiến đến $0$. Mọi khoảng dài hơn $\varepsilon^k$ chứa một tích của $\varepsilon^k$ với một số nguyên hữu tỉ. Vậy các số $a + b\sqrt 2$ với $a, b \in \mathbb{Z}$ trù mật trên đường thẳng.

Bây giờ hãy dùng cả hai phép nhúng cùng một lúc, và vẽ $\alpha = a + b\sqrt 2$ thành điểm
$$ (s, t) = (\sigma_1(\alpha), \sigma_2(\alpha)) = (a + b\sqrt 2,\; a - b\sqrt 2) $$ {#eq:nfld-two-embeddings}
của mặt phẳng. Từ $a = (s + t)/2$ và $b = (s - t)/(2\sqrt 2)$ ta thấy rằng một phần bị chặn của mặt phẳng chứa hữu hạn các điểm này. Chúng tạo thành một dàn với cơ sở $(1, 1)$, $(\sqrt 2, -\sqrt 2)$. Nếu $\alpha$ gần $0$ trên trục thứ nhất, thì nó ở xa trên trục thứ hai. Chẳng hạn, $\varepsilon^3 = 5\sqrt 2 - 7 \approx 0.071$, và liên hợp của nó là $-7 - 5\sqrt 2 \approx -14.071$.

@fig:nfld-real-dense cho thấy hai bức tranh cùng nhau.

::: figure fig:nfld-real-dense {fig=t2-nfld-real-dense width=0.8}
Các số $a + b\sqrt 2$ với $a, b \in \mathbb{Z}$, được vẽ theo @eq:nfld-two-embeddings. Các điểm của mặt phẳng tạo thành một dàn. Các vạch trên đường thẳng bên dưới là các tọa độ thứ nhất của những điểm được vẽ phía trên nó, và thêm các điểm nữa của dàn sẽ lấp đầy đường thẳng một cách trù mật.
:::

Ý tưởng này dùng được cho mỗi trường số: các số nguyên tạo thành một dàn khi ta dùng mọi phép nhúng cùng nhau. Đó là điểm khởi đầu của hình học của các số trong Chương 5. Các mục tiếp theo cần ít hơn: một cơ sở của $\mathcal{O}_K$, và sự kiện rằng chỉ có hữu hạn số nguyên có mọi liên hợp nằm trong một hình tròn cho trước.

::: check chk:nfld-embeddings
1. Các liên hợp của $1 + \sqrt 2$ trong $\mathbb{Q}(\sqrt 2)$ là gì, và các số $\sigma_i(1 + \sqrt 2)$ với $K = \mathbb{Q}(\sqrt 2, \sqrt 3)$ là gì?
2. Tìm ký số của $\mathbb{Q}(\sqrt 2, i)$.
3. Một trường có bậc $5$. Những ký số nào là có thể theo @eq:nfld-signature?
:::
