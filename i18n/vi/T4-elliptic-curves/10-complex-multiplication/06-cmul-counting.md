---
title: "Đếm điểm trên một đường cong có phép nhân phức"
source: content/T4-elliptic-curves/10-complex-multiplication/06-cmul-counting.md
source_hash: "d8529028"
translator: agent
reviewed_by: ""
---

Chương 6 đã đếm các điểm của $y^2 = x^3 - x$ trên $\mathbb{F}_p$ với $p \equiv 3 \pmod 4$ (@prop:ecff-x3-minus-x). Với $p \equiv 1 \pmod 4$, chương đó phát biểu công thức Gauss $a_p = 2A$ và trích dẫn chứng minh (@sec:ecff-supersingular). Mục này chứng minh công thức đó bằng $[i]$.

## Frobenius và [i]

Cho $p$ là một số nguyên tố lẻ và $E : y^2 = x^3 - x$ trên $\mathbb{F}_p$, có biệt thức $64 \neq 0$. Cố định $i \in \mathbb{F}_{p^2}$ với $i^2 = -1$. Công thức $[i](x, y) = (-x, iy)$ xác định một tự đồng cấu của $E$ trên $\overline{\mathbb{F}}_p$, và lập luận của Chương 9 cho $[i]^2 = [-1]$ và $\deg(a + b[i]) = a^2 + b^2$ (@sec:isog-endomorphisms). Hệ thức $[i]^2 = [-1]$ suy ra ngay từ công thức, còn công thức bậc suy ra từ phần 1 của @thm:isog-endomorphism-classification với $t = 0$. Cả hai đều đúng trong mọi đặc số khác 2. Cho $\varphi(x, y) = (x^p, y^p)$ là tự đồng cấu Frobenius (@def:ecff-frobenius). Khi đó
$$ \varphi[i](x, y) = \bigl((-x)^p, \ (iy)^p\bigr) = (-x^p, \ i^p y^p) . $$
Vì $i^p = i \cdot (i^2)^{(p - 1)/2} = (-1)^{(p - 1)/2} i$, có hai trường hợp.

- Nếu $p \equiv 1 \pmod 4$ thì $i^p = i$, nên $i \in \mathbb{F}_p$ và $\varphi[i] = [i]\varphi$.
- Nếu $p \equiv 3 \pmod 4$ thì $i^p = -i$, nên $\varphi[i] = [-i]\varphi = -[i]\varphi$.

Trong trường hợp thứ hai, $\varphi$ và $[i]$ không giao hoán, vì $2[i]\varphi \neq 0$. Vậy $E$ siêu kỳ dị theo phần 3 của @thm:isog-endomorphism-classification, đúng như @prop:ecff-x3-minus-x đã tìm ra. Trong trường hợp thứ nhất, định lý tiếp theo chỉ ra rằng $\varphi$ nằm trong $\mathbb{Z}[[i]]$.

::: theorem thm:cmul-gaussian-count (Công thức Gauss)
Cho $p \equiv 1 \pmod 4$ là một số nguyên tố và $E : y^2 = x^3 - x$ trên $\mathbb{F}_p$. Có các số nguyên $A$ và $B$ với
$$ p = A^2 + B^2 , \qquad B \text{ even} , \qquad A + B \equiv 1 \pmod 4 . $$
Các điều kiện này xác định $A$, và xác định $B$ sai khác dấu. Hơn nữa, $a_p = 2A$ và $\#E(\mathbb{F}_p) = (A - 1)^2 + B^2$.
:::

::: proof
Trước hết ta tìm tám điểm. Đa thức bậc ba $x^3 - x = x(x - 1)(x + 1)$ phân tách trên $\mathbb{F}_p$, nên $E[2] = \{O, (0, 0), (1, 0), (-1, 0)\}$ nằm trong $E(\mathbb{F}_p)$. Với một điểm $P = (x, y)$ có $y \neq 0$, tiếp tuyến có hệ số góc $\lambda = (3x^2 - 1)/(2y)$, và
$$ x(2P) = \lambda^2 - 2x = \frac{(3x^2 - 1)^2 - 8x(x^3 - x)}{4y^2} = \frac{(x^2 + 1)^2}{4y^2} . $$
Vậy $2P = (0, 0)$ khi và chỉ khi $x^2 = -1$, tức là $x = \pm i$. Với $x = i$, ta được $y^2 = i^3 - i = -2i = (1 - i)^2$, và với $x = -i$, ta được $y^2 = 2i = (1 + i)^2$. Vậy bốn điểm $(i, \pm(1 - i))$ và $(-i, \pm(1 + i))$ có $2P = (0, 0)$, và chúng nằm trong $E(\mathbb{F}_p)$ vì $i \in \mathbb{F}_p$. Cùng với $E[2]$, chúng tạo thành nhóm con $\{P : 2P \in \{O, (0, 0)\}\}$ cấp 8. Theo định lý Lagrange, $8$ chia hết $\#E(\mathbb{F}_p)$.

Tiếp theo, $E$ là đường cong thường. Theo chặn Hasse (@thm:ecff-hasse), $|a_p| \le 2\sqrt{p} < p$. Vậy nếu $p \mid a_p$ thì $a_p = 0$ và $\#E(\mathbb{F}_p) = p + 1 \equiv 2 \pmod 4$, không phải là bội của 8. Do đó $p \nmid a_p$, và $E$ thường theo @def:ecff-supersingular.

Bây giờ ta chứng minh $\varphi \in \mathbb{Z}[[i]]$. Phần 3 của @thm:isog-endomorphism-classification, mà ta trích dẫn cho các đường cong trên $\mathbb{F}_q$, nói rằng $\operatorname{End}(E)$ không phải là một order trong một đại số quaternion. Nó chứa $[i]$, nên theo phần 2, nó là một vành bậc hai ảo trong một trường bậc hai ảo $K$. Trường $K$ chứa $[i]$ với $[i]^2 = -1$, nên $K = \mathbb{Q}([i])$, một bản sao của $\mathbb{Q}(i)$. Theo @thm:cmul-orders, mọi vành bậc hai ảo của $K$ đều nằm trong $\mathcal{O}_K$, vành này là $\mathbb{Z}[[i]]$ theo phần 1 với $d = 1$. Vậy $\mathbb{Z}[[i]] \subseteq \operatorname{End}(E) \subseteq \mathbb{Z}[[i]]$, và $\varphi = A + B[i]$ với các số nguyên $A$ và $B$.

Các bậc cho phần còn lại. Theo @prop:ecff-degree (a), $p = \deg\varphi = A^2 + B^2$. Theo @prop:ecff-degree (b), tự đồng cấu $1 - \varphi$ tách được, nên hạt nhân $E(\mathbb{F}_p)$ của nó có $\deg(1 - \varphi)$ điểm, như trong chứng minh của @thm:ecff-hasse. Do đó
$$ \#E(\mathbb{F}_p) = \deg\bigl((1 - A) - B[i]\bigr) = (1 - A)^2 + B^2 = p + 1 - 2A , $$ {#eq:cmul-gauss-count}
và $a_p = 2A$.

Các đồng dư thức đến từ $8 \mid (1 - A)^2 + B^2$. Vì $p$ lẻ, đúng một trong hai số $A$ và $B$ là lẻ. Nếu $B$ lẻ và $A$ chẵn thì cả $(1 - A)^2$ lẫn $B^2$ đều bằng $1 \pmod 8$, với tổng bằng $2 \pmod 8$. Vậy $A$ lẻ và $B$ chẵn. Khi đó $(1 - A)^2$ bằng $0$ hoặc $4 \pmod 8$ tùy theo $(1 - A)/2$ chẵn hay lẻ, và điều tương tự đúng với $B^2$ và $B/2$. Tổng bằng $0 \pmod 8$ khi và chỉ khi $(1 - A)/2$ và $B/2$ cùng tính chẵn lẻ. Điều đó có nghĩa là $4 \mid 1 - A - B$, nên $A + B \equiv 1 \pmod 4$.

Cuối cùng là tính duy nhất. Theo @prop:sqs-r2, $r_2(p) = 4(1 + \chi(p)) = 8$. Tám cặp $(\pm A, \pm B)$ và $(\pm B, \pm A)$ phân biệt, vì $A$ lẻ và $B \neq 0$ chẵn. Vậy chúng là tất cả các cách biểu diễn $p$ thành tổng hai bình phương. Điều kiện “$B$ chẵn” chọn ra bốn cặp $(\pm A, \pm B)$. Thay $A$ bởi $-A$ làm $A + B$ thay đổi một lượng $2A \equiv 2 \pmod 4$, nên điều kiện cuối cố định dấu của $A$. Thay $B$ bởi $-B$ làm $A + B$ thay đổi một lượng $2B \equiv 0 \pmod 4$, nên cả hai dấu của $B$ vẫn còn.
:::

Hai dấu của $B$ ứng với hai cách chọn $i$, vì thay $i$ bởi $-i$ sẽ thay $[i]$ bởi $-[i]$.

Với các số nguyên tố tới 50, định lý cho các giá trị dưới đây, và @fig:cmul-gaussian vẽ chúng tới 200. Mỗi hàng đều khớp với một phép đếm điểm.

| $p$ | $(A, B)$ | $a_p = 2A$ | $\#E(\mathbb{F}_p)$ |
|---|---|---|---|
| 5 | $(-1, 2)$ | $-2$ | 8 |
| 13 | $(3, 2)$ | 6 | 8 |
| 17 | $(1, 4)$ | 2 | 16 |
| 29 | $(-5, 2)$ | $-10$ | 40 |
| 37 | $(-1, 6)$ | $-2$ | 40 |
| 41 | $(5, 4)$ | 10 | 32 |

Hãy làm bằng tay với $p = 13$. Vì $13 = 3^2 + 2^2$, các ứng viên với $B$ chẵn là $(\pm 3, \pm 2)$. Tổng $A + B$ bằng $5$ hoặc $1$ khi $A = 3$, và bằng $-1$ hoặc $-5$ khi $A = -3$. Vậy $A = 3$, $a_{13} = 6$ và $\#E(\mathbb{F}_{13}) = 2^2 + 2^2 = 8$. Ở đây $E(\mathbb{F}_{13})$ chính là nhóm con cấp 8 tìm được trong chứng minh.

::: figure fig:cmul-gaussian {fig=t4-cmul-gaussian width=0.8}
Các tự đồng cấu Frobenius $\varphi = A \pm B[i]$ của $y^2 = x^3 - x$ trên $\mathbb{F}_p$, được vẽ như các số nguyên Gauss $A \pm Bi$, với 21 số nguyên tố $p \equiv 1 \pmod 4$ nhỏ hơn 200. 42 chấm tô đặc nằm trên các đường tròn bán kính $\sqrt{p}$, được vẽ với $p = 5$, $13$ và $197$. Các chấm xám nhỏ đánh dấu các điểm của $1 + (2 + 2i)\mathbb{Z}[i]$ trong khung hình, và mọi chấm tô đặc đều là một trong số chúng.
:::

Các điểm có $A$ lẻ, $B$ chẵn và $A + B \equiv 1 \pmod 4$ chính là $1 + (2 + 2i)\mathbb{Z}[i]$, vì $1 + (2 + 2i)(u + vi) = (1 + 2u - 2v) + (2u + 2v)i$, và ngược lại mỗi $A + Bi$ như vậy đều đến từ các số nguyên $u = (A + B - 1)/4$ và $v = (B - A + 1)/4$. Vậy định lý nói rằng $\varphi \equiv 1$ modulo $2 + 2i$, phần tử có chuẩn 8. @exr:cmul-gaussian-factor suy ra điều này theo một cách thứ hai, qua đẳng giống $2 + 2[i]$.

## Đường cong y^2 = x^3 + 1

Cùng phương pháp đó áp dụng được cho $E : y^2 = x^3 + 1$ và $[\omega]$ của @eq:cmul-omega. Ở đây $\omega$ là một nghiệm của $x^2 + x + 1$ trong $\overline{\mathbb{F}}_p$ với một số nguyên tố $p \ge 5$. Hệ thức @eq:cmul-omega-relation và công thức bậc @eq:cmul-omega-degree đúng trên $\mathbb{F}_p$ với cùng các chứng minh. Vì $\omega^p$ cũng là một nghiệm của $x^2 + x + 1$, ta có $\varphi[\omega] = [\omega^p]\varphi$. Với $p \equiv 2 \pmod 3$, nhóm $\mathbb{F}_p^\times$ không có phần tử cấp 3, nên $\omega^p = \omega^2$. Khi đó $\varphi$ và $[\omega]$ không giao hoán, và $E$ siêu kỳ dị, đúng như @prop:ecff-x3-plus-1 đã tìm ra. Với $p \equiv 1 \pmod 3$, ta có $\omega \in \mathbb{F}_p$ và $\varphi[\omega] = [\omega]\varphi$.

::: proposition prop:cmul-eisenstein-count (Đếm điểm trên y^2 = x^3 + 1)
Cho $p \equiv 1 \pmod 3$ là một số nguyên tố và $E : y^2 = x^3 + 1$ trên $\mathbb{F}_p$. Có các số nguyên $a$ và $b$ với
$$ p = a^2 - ab + b^2 , \qquad a \text{ odd} , \qquad b \text{ even} , \qquad a + b \equiv 1 \pmod 3 . $$
Với mọi cặp như vậy, $a_p = 2a - b$ và $\#E(\mathbb{F}_p) = (1 - a)^2 + (1 - a)b + b^2$.
:::

::: proof
Ở đây $p \ge 7$, nên 2 và 3 là các phần tử khả nghịch của $\mathbb{F}_p$. Trước hết ta tìm 12 điểm. Các nghiệm $-1$, $-\omega$, $-\omega^2$ của $x^3 + 1$ nằm trong $\mathbb{F}_p$, nên $E[2] \subseteq E(\mathbb{F}_p)$. Với $P = (x, y)$ có $y \neq 0$, hệ số góc của tiếp tuyến là $\lambda = 3x^2/(2y)$, và
$$ x(2P) = \lambda^2 - 2x = \frac{9x^4 - 8x(x^3 + 1)}{4y^2} = \frac{x(x^3 - 8)}{4y^2} . $$
Vậy $2P \in \{(0, 1), (0, -1)\}$ khi và chỉ khi $x = 0$ hoặc $x^3 = 8$. Điều này cho hai điểm $(0, \pm 1)$ và sáu điểm $(2\omega^k, \pm 3)$ với $k = 0, 1, 2$, vì $8 + 1 = 9$. Chẳng hạn, $\lambda = 2$ tại $(2, 3)$, nên $2(2, 3) = (0, 2 \cdot 2 - 3) = (0, 1)$. Theo Mục 10.1, $\{O, (0, 1), (0, -1)\}$ là hạt nhân của $1 - [\omega]$, một nhóm con cấp 3. 12 điểm có $2P$ nằm trong nhóm con đó tạo thành một nhóm con của $E(\mathbb{F}_p)$, nên $12$ chia hết $\#E(\mathbb{F}_p)$.

Nếu $p \mid a_p$ thì $a_p = 0$ theo chặn Hasse, và $\#E(\mathbb{F}_p) = p + 1 \equiv 2 \pmod 3$, không phải là bội của 12. Vậy $E$ là đường cong thường. Như trong chứng minh của @thm:cmul-gaussian-count, $\operatorname{End}(E)$ là một vành bậc hai ảo trong $K = \mathbb{Q}([\omega])$, một bản sao của $\mathbb{Q}(\sqrt{-3})$. Theo phần 1 của @thm:cmul-orders với $d = 3$, $\mathcal{O}_K = \mathbb{Z}[(1 + \sqrt{-3})/2] = \mathbb{Z}[\omega]$, vì $(1 + \sqrt{-3})/2 = 1 + \omega$. Do đó $\varphi = a + b[\omega]$ với các số nguyên $a$ và $b$. Theo @eq:cmul-omega-degree, $p = \deg\varphi = a^2 - ab + b^2$, và
$$ \#E(\mathbb{F}_p) = \deg\bigl((1 - a) - b[\omega]\bigr) = (1 - a)^2 + (1 - a)b + b^2 = p + 1 - (2a - b) . $$
Vậy $a_p = 2a - b$ với cặp này.

Viết $N(x, y) = x^2 - xy + y^2$. Nếu $x$ hoặc $y$ lẻ thì $N(x, y)$ lẻ, như ba trường hợp lẻ-chẵn, chẵn-lẻ và lẻ-lẻ cho thấy. Vì $4$ chia hết $N(1 - a, -b) = \#E(\mathbb{F}_p)$, cả $1 - a$ và $b$ đều chẵn. Ngoài ra $N(x, y) = (x + y)^2 - 3xy \equiv (x + y)^2 \pmod 3$. Vì $3$ chia hết $N(1 - a, -b)$, ta được $3 \mid 1 - a - b$. Vậy cặp $(a, b)$ có ba tính chất đó.

Cuối cùng, cho $(a', b')$ là một cặp bất kỳ có các tính chất đó, và đặt $\pi = a + b\omega$ và $\alpha = a' + b'\omega$ trong $\mathbb{Z}[\omega]$. Cả hai đều có chuẩn $p$. Vành $\mathbb{Z}[\omega]$ là một miền phân tích duy nhất, và 2 và $1 - \omega$ là các phần tử nguyên tố của nó (@exr:ufd-eisenstein-integers). Một phần tử có chuẩn nguyên tố thì bất khả quy, theo lập luận của @exr:ufd-norm-prime. Vậy $\alpha$ chia hết $p = \pi\bar{\pi}$, và $\alpha = u\pi$ hoặc $\alpha = u\bar{\pi}$ với một phần tử khả nghịch $u$. Các điều kiện trên $(a', b')$ nói rằng $\alpha - 1$ chia hết cho 2 và cho $1 - \omega$, vì $\omega \equiv 1 \pmod{1 - \omega}$ và $(1 - \omega) \cap \mathbb{Z} = 3\mathbb{Z}$. Điều tương tự đúng với $\pi$ và với $\bar{\pi} = (a - b) - b\omega$.

Giả sử $\alpha = u\pi$. Khi đó $\alpha - \pi = (u - 1)\pi$ chia hết cho 2 và cho $1 - \omega$. Không phần tử nguyên tố nào trong hai phần tử này chia hết $\pi$, vì chuẩn $p$ của nó nguyên tố cùng nhau với 6. Vậy cả hai đều chia hết $u - 1$, và $12 \mid N(u - 1)$. Với năm phần tử khả nghịch $u \neq 1$, chuẩn của $u - 1$ là 4, 3, 1, 3 hoặc 1. Do đó $u = 1$ và $\alpha = \pi$. Tương tự, $\alpha = u\bar{\pi}$ buộc $\alpha = \bar{\pi}$, với $2(a - b) - (-b) = 2a - b$. Vậy mọi cặp đều cho cùng một $a_p$.
:::

Với $p = 7$, cặp $(a, b) = (-1, 2)$ có $1 + 2 + 4 = 7$, với $a$ lẻ, $b$ chẵn và $a + b = 1$. Mệnh đề cho $a_7 = -4$ và $\#E(\mathbb{F}_7) = 4 + 4 + 4 = 12$. Cặp còn lại là $(-3, -2)$, đến từ $\bar{\pi}$. Với $p = 13$, cặp $(3, 4)$ cho $a_{13} = 2$ và 12 điểm.

## Mô hình tổng quát

Với cả hai đường cong, gọi $K$ là trường của phép nhân phức. Tại một số nguyên tố $p = \pi\bar{\pi}$ phân rã trong $K$, đường cong rút gọn là đường cong thường với Frobenius có chuẩn $p$, và tại các số nguyên tố còn lại, nó siêu kỳ dị. Deuring đã chứng minh điều này cho mọi đường cong có phép nhân phức bởi $\mathcal{O}_K$, tại mọi số nguyên tố có rút gọn tốt [@deuring1941]. Ta trích dẫn nó từ [@cox2013, Section 14].

Trong trường hợp phân rã, viết $\pi = (t + s\sqrt{D})/2$ với $D = d_K$. Khi đó $\operatorname{Tr}\pi = t$ và $4p = t^2 + |D|s^2$, đây là phương trình của Atkin và Morain trong Mục 10.5. Với $y^2 = x^3 - x$, ta có $D = -4$, $t = 2A$ và $s = B$. Nói chung lý thuyết để ngỏ dấu của $t$. Với hai đường cong của ta, các điểm cấp 2 và cấp 3 đã cố định dấu đó.

::: check chk:cmul-counting
1. Hãy tìm $A$ và $a_{53}$ cho $y^2 = x^3 - x$ trên $\mathbb{F}_{53}$, dùng $53 = 7^2 + 2^2$.
2. Vì sao @thm:cmul-gaussian-count cho $\#E(\mathbb{F}_p) \ge 8$ với mọi $p \equiv 1 \pmod 4$?
3. Với $y^2 = x^3 + 1$ trên $\mathbb{F}_{19}$, hãy tìm cặp $(a, b)$ với $b > 0$ và số điểm.
:::
