---
title: "Các đường cong có tự đồng cấu bổ sung"
source: content/T4-elliptic-curves/10-complex-multiplication/01-cmul-examples.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Mọi đường cong eliptic đều có các tự đồng cấu $[n]$ với $n \in \mathbb{Z}$. Chương 9 đã gặp một đường cong có nhiều hơn thế. Trên $y^2 = x^3 - x$, ánh xạ $[i](x, y) = (-x, iy)$ thỏa mãn $[i]^2 = [-1]$ (@exr:isog-i-squared). Vậy $a + bi \mapsto a + b[i]$ ánh xạ [[gaussian-integer|các số nguyên Gauss]] $\mathbb{Z}[i]$ vào $\operatorname{End}(E)$, với $\deg(a + b[i]) = a^2 + b^2$ (@sec:isog-endomorphisms).

## Đường cong y^2 = x^3 + 1

Cho $\omega = (-1 + \sqrt{-3})/2$. Khi đó $\omega^2 + \omega + 1 = 0$ và $\omega^3 = 1$, và $\omega$ chính là điểm $\rho = e^{2\pi i/3}$ của N5, Chương 13. Trên đường cong $E : y^2 = x^3 + 1$ trên $\mathbb{C}$, đặt
$$ [\omega](x, y) = (\omega x, \ y) , \qquad [\omega](O) = O . $$ {#eq:cmul-omega}
Vì $(\omega x)^3 + 1 = x^3 + 1$, ánh xạ này gửi $E$ vào chính nó. Nó là một ánh xạ hữu tỉ với $O \mapsto O$, và tọa độ thứ nhất $r = \omega x$ của nó có bậc 1. Vậy $[\omega]$ là một tự đồng cấu bậc 1, tức là một tự đẳng cấu, và lập phương của nó là ánh xạ đồng nhất.

Ba điểm $P$, $[\omega]P$ và $[\omega]^2P$ có tổng bằng $O$. Lấy $P = (x, y)$ với $x \neq 0$. Đường thẳng $Y = y$ cắt $E$ tại những điểm có $X^3 = y^2 - 1 = x^3$, tức là tại $X = x$, $\omega x$ và $\omega^2 x$. Đó chính là ba điểm trên, và ba điểm $P$, $Q$, $R$ nằm trên một đường thẳng có $R = P * Q$, nên $P + Q + R = O$ theo @def:glaw-group. Nếu $x = 0$ thì $P = (0, \pm1)$ được $[\omega]$ giữ cố định. Đường thẳng $Y = \pm1$ chỉ cắt $E$ tại $P$, ba lần, nên một lần nữa $3P = O$. Do đó
$$ [\omega]^2 + [\omega] + 1 = 0 \quad \text{in } \operatorname{End}(E) . $$ {#eq:cmul-omega-relation}

Vậy $a + b\omega \mapsto a + b[\omega]$ là một đồng cấu vành $\mathbb{Z}[\omega] \to \operatorname{End}(E)$. Phần 1 của @thm:isog-endomorphism-classification cho $\alpha^2 - t\alpha + 1 = 0$ với $\alpha = [\omega]$. Trừ đi @eq:cmul-omega-relation, ta được $(1 + t)\alpha = 0$, mà $\alpha$ là toàn ánh, nên $t = -1$. Do đó
$$ \deg(a + b[\omega]) = a^2 - ab + b^2 , $$ {#eq:cmul-omega-degree}
là chuẩn của $a + b\omega$. Nó chỉ triệt tiêu khi $a = b = 0$, nên đồng cấu này là đơn ánh.

Tự đồng cấu $1 - [\omega]$ có bậc $1 + 1 + 1 = 3$. Nó tách được trong đặc số 0, nên hạt nhân của nó có 3 điểm theo @thm:isog-kernel-degree. Đó là $O$ và các điểm bất động $(0, \pm1)$.

## Các tự đồng cấu như các nhân tử

Trên $\mathbb{C}$, cả hai ánh xạ đều là các phép quay của mặt xuyến. Theo @thm:ctor-j-agree, một đường cong $y^2 = x^3 + ax + b$ trên $\mathbb{C}$ là $\mathbb{C}/\Lambda$, với $x = \wp(z)$, $y = \wp'(z)/2$, $g_2(\Lambda) = -4a$ và $g_3(\Lambda) = -4b$. Với $y^2 = x^3 + 1$, @exr:cmul-lattice-x3-plus-1 chỉ ra rằng $\omega\Lambda = \Lambda$, và rằng $\Lambda = c(\mathbb{Z} + \mathbb{Z}\omega)$ với một $c \in \mathbb{C}^\times$ nào đó.

Khi $\omega\Lambda = \Lambda$, phép thế $\lambda = \omega\mu$ hoán vị các số hạng của chuỗi định nghĩa $\wp$. Vậy $\wp(\omega z) = \omega^{-2}\wp(z) = \omega\wp(z)$, và khi đó $\wp'(\omega z) = \omega^{-3}\wp'(z) = \wp'(z)$. Theo tọa độ, $z \mapsto \omega z$ là $(x, y) \mapsto (\omega x, y)$, tức là $[\omega]$. Tương tự, dàn $\varpi(\mathbb{Z} + \mathbb{Z}i)$ của $y^2 = x^3 - x$ (Chương 8) có $\wp(iz) = -\wp(z)$ và $\wp'(iz) = i\wp'(z)$. Vậy $z \mapsto iz$ là $[i]$.

Điều tương tự đúng với mọi đường cong trên $\mathbb{C}$. Theo @thm:ctor-maps, các ánh xạ chỉnh hình $\mathbb{C}/\Lambda \to \mathbb{C}/\Lambda$ giữ cố định 0 là các ánh xạ $z \mapsto \alpha z$ với $\alpha\Lambda \subseteq \Lambda$. Mỗi ánh xạ như vậy được cho bởi các hàm hữu tỉ, và mọi tự đồng cấu đều đến từ một ánh xạ như vậy [@silverman2009, Theorem VI.4.1]. Vậy, như trong chứng minh phần 3 của @thm:isog-endomorphism-classification,
$$ \operatorname{End}(E) \cong R(\Lambda) = \{ \alpha \in \mathbb{C} : \alpha\Lambda \subseteq \Lambda \} , $$ {#eq:cmul-end-lattice}
và tự đồng cấu $\alpha$ có bậc $[\Lambda : \alpha\Lambda] = |\alpha|^2$ theo nhận xét sau @thm:ctor-maps và @thm:isog-kernel-degree, vì mọi đẳng giống đều tách được trong đặc số 0. Vì $R(c\Lambda) = R(\Lambda)$, ta có thể lấy $\Lambda = \Lambda_\tau = \mathbb{Z} + \mathbb{Z}\tau$ với $\tau$ thuộc nửa mặt phẳng trên $\mathbb{H}$.

::: lemma lem:cmul-quadratic-tau (Các nhân tử bổ sung)
Cho $\tau \in \mathbb{H}$. Khi đó $R(\Lambda_\tau) \neq \mathbb{Z}$ khi và chỉ khi $a\tau^2 + b\tau + c = 0$ với các số nguyên $a, b, c$ nào đó, $a \neq 0$. Trong trường hợp đó, $a\tau \in R(\Lambda_\tau)$.
:::

::: proof
Cho $\alpha \in R(\Lambda_\tau)$ với $\alpha \notin \mathbb{Z}$. Khi đó $\alpha = m + n\tau$ và $\alpha\tau = k + l\tau$ với các số nguyên $k, l, m, n$. Nếu $n = 0$ thì $\alpha = m \in \mathbb{Z}$, nên $n \neq 0$. Thế đẳng thức thứ nhất vào đẳng thức thứ hai, ta được $n\tau^2 + (m - l)\tau - k = 0$. Ngược lại, cho $a\tau^2 + b\tau + c = 0$ với $a \neq 0$. Khi đó $a\tau \cdot 1 = a\tau$ và $a\tau \cdot \tau = -b\tau - c$ nằm trong $\Lambda_\tau$. Vậy $a\tau \in R(\Lambda_\tau)$, và $a\tau \notin \mathbb{Z}$ vì $\operatorname{Im}(a\tau) \neq 0$.
:::

Một $\tau \in \mathbb{H}$ thỏa mãn một phương trình như vậy được gọi là một số *bậc hai ảo*. Các ví dụ là $i$, $\omega$, $\sqrt{-2}$ và $(1 + \sqrt{-7})/2$, một nghiệm của $\tau^2 - \tau + 2 = 0$.

::: definition def:cmul-cm (Phép nhân phức)
Cho $E$ là một đường cong eliptic trên một trường con $K$ của $\mathbb{C}$. Ta nói $E$ có **phép nhân phức** khi vành tự đồng cấu của nó trên $\mathbb{C}$ lớn hơn $\mathbb{Z}$. Ta cũng gọi $E$ là một đường cong CM.
:::

Theo @eq:cmul-end-lattice và @lem:cmul-quadratic-tau, $E$ có phép nhân phức khi và chỉ khi $\tau$ của dàn của nó là bậc hai ảo. Khi đó $\operatorname{End}(E)$ giao hoán và lớn hơn $\mathbb{Z}$. Vậy theo phần 2 của @thm:isog-endomorphism-classification, nó là một vành bậc hai ảo, khái niệm mà Mục 10.2 định nghĩa.

Trên $\mathbb{F}_p$, định nghĩa này sẽ không nói lên điều gì, vì tự đồng cấu Frobenius có bậc $p$, không phải một số chính phương, nên nó nằm ngoài $\mathbb{Z}$.

## Câu hỏi mở đầu

Các đường cong $y^2 = x^3 - x$ và $y^2 = x^3 + 1$ có $j = 1728 = j(i)$ và $j = 0 = j(\omega)$. Mục 10.4 tìm được $j(\sqrt{-2}) = 8000$ và $j((1 + \sqrt{-7})/2) = -3375$, cũng là các số hữu tỉ. Chương này đặt câu hỏi: những bất biến j nào của các đường cong CM là số hữu tỉ? Theo @thm:glaw-j-classifies, đó là các đường cong CM trên $\mathbb{C}$ có một phương trình trên $\mathbb{Q}$.

Câu trả lời gồm 13 giá trị, mỗi giá trị ứng với một vành bậc hai ảo có số lớp bằng một (@thm:cmul-class-one). Mục 10.5 đưa ra câu trả lời đó.

::: check chk:cmul-examples
1. Hãy chứng minh rằng $(x, y) \mapsto (-x, -iy)$ là một tự đồng cấu của $y^2 = x^3 - x$, và hãy viết nó theo $[i]$.
2. Hãy tìm một số $\alpha \notin \mathbb{Z}$ với $\alpha\Lambda_{2i} \subseteq \Lambda_{2i}$.
3. $y^2 = x^3 + 1$ trên $\mathbb{Q}$ có phép nhân phức không? $\tau \in \mathbb{H}$ nào cho dàn của nó, sai khác một phép vị tự?
:::
