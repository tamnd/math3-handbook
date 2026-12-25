---
title: "Vành các số nguyên"
source: content/T2-algebraic-number-theory/01-number-fields/03-nfld-integers.md
source_hash: "532c5429"
translator: agent
reviewed_by: ""
---

Các số nguyên của $\mathbb{Q}$ là các nghiệm hữu tỉ của các đa thức monic có hệ số nguyên: một phân số tối giản là một nghiệm như vậy thì có mẫu số $1$. A7 đã biến tính chất này thành một định nghĩa cho mọi mở rộng vành. Ta dùng lại định nghĩa đó.

::: definition def:nfld-ring-of-integers (Vành các số nguyên)
Cho $K$ là một trường số. Khi đó **vành các số nguyên** $\mathcal{O}_K$ của $K$ là [[integral-closure|bao đóng nguyên]] của $\mathbb{Z}$ trong $K$. Các phần tử của nó là các $\alpha \in K$ với $g(\alpha) = 0$ cho một đa thức monic $g \in \mathbb{Z}[x]$ nào đó. Ta gọi chúng là các số nguyên của $K$.
:::

::: lean def:nfld-ring-of-integers
:::

Một số phức là nghiệm của một đa thức monic trong $\mathbb{Z}[x]$ thường được gọi là một số nguyên đại số. Vậy $\sqrt 2$, $i$, $\zeta_5$ và $\sqrt 2 + \sqrt 3$ là các số nguyên đại số, nhờ các đa thức của mục trước. Tính chất này của $\alpha$ không phụ thuộc vào trường $K$ chứa nó. Để tránh nhầm lẫn, các phần tử của $\mathbb{Z}$ còn được gọi là các số nguyên hữu tỉ.

Từ định nghĩa, không hiển nhiên rằng tổng của hai số nguyên là một số nguyên. Với $\sqrt 2 + \sqrt[3]{2}$ ta sẽ cần một đa thức monic, và @exr:nfld-resultant-sum tìm một đa thức như vậy có bậc $6$. Lý thuyết của A7 làm điều đó cho mọi cặp cùng một lúc: theo A7, @prop:intx-tower, các phần tử của $K$ nguyên trên $\mathbb{Z}$ tạo thành một vành con của $K$. Vậy $\mathcal{O}_K$ là một vành.

## Phép thử

Có nhiều đa thức nhận $\alpha$ làm nghiệm. Chỉ cần xét một đa thức là đủ.

::: proposition prop:nfld-minimal-polynomial (Đa thức tối tiểu quyết định)
Một phần tử $\alpha$ của một trường số $K$ thuộc $\mathcal{O}_K$ khi và chỉ khi đa thức tối tiểu của nó trên $\mathbb{Q}$ có hệ số nguyên.
:::

::: proof
Nếu $m_\alpha \in \mathbb{Z}[x]$, thì $m_\alpha$ là một đa thức monic có hệ số nguyên và có nghiệm $\alpha$, nên $\alpha \in \mathcal{O}_K$. Ngược lại, $\mathbb{Z}$ là một miền phân tích duy nhất, nên nó đóng nguyên (A7, @prop:intx-ufd-normal). Khi đó A7, @lem:intx-minpoly, nói rằng đa thức tối tiểu của một phần tử nguyên trên $\mathbb{Z}$ nằm trong $\mathbb{Z}[x]$.
:::

::: lean prop:nfld-minimal-polynomial
:::

@exr:nfld-minpoly chứng minh nửa thứ hai từ bổ đề Gauss, không dùng A7. Mệnh đề cho một phép thử mà một chương trình có thể chạy: tìm $m_\alpha$ bằng @alg:nfld-arithmetic, và nhìn các mẫu số của nó. Với $\alpha = \sqrt 2/2$ đa thức tối tiểu là $x^2 - \tfrac12$, nên $\alpha$ không phải là một số nguyên.

::: proposition prop:nfld-fractions (Số nguyên và phân số)
Cho $K$ là một trường số.

1. $\mathcal{O}_K \cap \mathbb{Q} = \mathbb{Z}$.
2. Mỗi $\alpha \in K$ là $\beta/m$ với $\beta \in \mathcal{O}_K$ và một số nguyên dương $m$. Vậy $K$ là trường các thương của $\mathcal{O}_K$, và $K = \mathbb{Q}(\theta)$ với một $\theta \in \mathcal{O}_K$ nào đó.
3. Một phần tử của $K$ nguyên trên $\mathcal{O}_K$ thì thuộc $\mathcal{O}_K$.
4. Mọi iđêan khác không của $\mathcal{O}_K$ chứa một số nguyên dương.
:::

::: proof
1. Đa thức tối tiểu của $c \in \mathbb{Q}$ là $x - c$, nên khẳng định chính là @prop:nfld-minimal-polynomial.
2. Khẳng định thứ nhất là A7, @lem:intx-denominators, với $A = \mathbb{Z}$; nếu số nguyên ở đó âm, hãy đổi dấu nó. Nếu $K = \mathbb{Q}(\alpha)$ và $\alpha = \beta/m$, thì $K = \mathbb{Q}(\beta)$.
3. Đây là A7, @prop:intx-tower, phần 4, với $\mathbb{Z} \subseteq \mathcal{O}_K \subseteq \mathcal{O}_K[\alpha]$.
4. Cho $\beta \neq 0$ thuộc iđêan $I$, với đa thức tối tiểu $x^d + a_1x^{d-1} + \dots + a_d$. Mọi $a_i$ thuộc $\mathbb{Z}$, và $a_d \neq 0$, vì đa thức bất khả quy và $\beta \neq 0$. Khi đó $a_d = -\beta(\beta^{d-1} + a_1\beta^{d-2} + \dots + a_{d-1})$ nằm trong $\beta\mathcal{O}_K \subseteq I$, và $\lvert a_d \rvert$ cũng vậy.
:::

::: lean prop:nfld-fractions
:::

::: pitfall pit:nfld-monic (Hãy nhìn đa thức tối tiểu, đừng nhìn độ lớn của các mẫu số)
Số $(1 + \sqrt 5)/2$ là một số nguyên, dù dạng viết của nó có mẫu số. Số $(1 + \sqrt 3)/2$ không phải là một số nguyên, dù nó trông giống hệt. Một đa thức có hệ số nguyên mà không monic thì không chứng minh được gì: $\tfrac12$ là một nghiệm của $2x - 1$. Và một đa thức monic có một hệ số là phân số không chứng minh rằng $\alpha$ không phải là số nguyên. Số $1$ là một nghiệm của $(x - 1)(x - \tfrac12)$. Chỉ đa thức tối tiểu mới quyết định.
:::

Phần 1 của mệnh đề là lý do của từ số nguyên: một số hữu tỉ là số nguyên của một trường lớn hơn thì là một số nguyên theo nghĩa cũ. Theo phần 3, không có gì thiếu trong $\mathcal{O}_K$.

## Các trường bậc hai

Mọi trường bậc hai là $\mathbb{Q}(\sqrt d)$ với một số nguyên $d \neq 0, 1$ không có ước chính phương. A7, @prop:intx-quadratic, đã tìm các số nguyên.

::: example ex:nfld-quadratic (Số nguyên của các trường bậc hai)
Cho $d \neq 0, 1$ không có ước chính phương. Vành các số nguyên của $\mathbb{Q}(\sqrt d)$ là $\mathbb{Z} + \mathbb{Z}\omega$ với
$$ \omega = \begin{cases} \sqrt d & \text{nếu } d \equiv 2, 3 \pmod 4, \\ (1 + \sqrt d)/2 & \text{nếu } d \equiv 1 \pmod 4. \end{cases} $$ {#eq:nfld-omega}
Vậy $\mathbb{Z}[i]$, $\mathbb{Z}[\sqrt{-2}]$, $\mathbb{Z}[\sqrt{-5}]$ và $\mathbb{Z}[\sqrt{10}]$ là các vành số nguyên. Vì $-26 \equiv 2 \pmod 4$, $\mathbb{Z}[\sqrt{-26}]$ cũng vậy, và điều này trả lời câu hỏi thứ nhất của @sec:nfld-opening. Với $d = -23 \equiv 1 \pmod 4$ các số nguyên là $a + b(1 + \sqrt{-23})/2$, và $\omega$ là một nghiệm của $x^2 - x + 6$.
:::

Với $d \equiv 1 \pmod 4$ vành $\mathbb{Z}[\sqrt d]$ là quá nhỏ. @fig:nfld-rings cho thấy điều đó với $d = -3$: thiếu một nửa các số nguyên. @fig:nfld-lattices cho thấy hai hình dạng mà dàn các số nguyên có khi $d < 0$, một dạng chữ nhật và một dạng có các hàng dịch đi một nửa.

::: figure fig:nfld-rings {fig=t2-nfld-rings width=0.75}
Các số nguyên của $\mathbb{Q}(\sqrt{-3})$, với $\omega = (1 + \sqrt{-3})/2$. Các điểm đặc là $\mathbb{Z}[\sqrt{-3}]$, và các điểm rỗng là những số nguyên mà nó bỏ sót. Ô được tô nền của $\mathbb{Z}[\sqrt{-3}]$ có diện tích gấp hai lần ô có các cạnh $1$ và $\omega$.
:::

::: figure fig:nfld-lattices {fig=t2-nfld-lattices width=0.95}
Các số nguyên của $\mathbb{Q}(\sqrt{-5})$ và của $\mathbb{Q}(\sqrt{-23})$ trong mặt phẳng phức, với cùng tỉ lệ, mỗi hình có ô của cơ sở $1, \omega$ của @eq:nfld-omega.
:::

## Một số nguyên bậc ba ẩn mình

Trong $\mathbb{Q}(\sqrt[3]{2})$ và trong $\mathbb{Q}(\sqrt[3]{10})$ các số $u + v\theta + w\theta^2$ với $u, v, w \in \mathbb{Z}$ là các số nguyên. Còn số nào nữa không?

::: example ex:nfld-cbrt10 (Một số nguyên có mẫu số 3)
Cho $\theta = \sqrt[3]{10}$ và $b = (1 + \theta + \theta^2)/3$. Theo @ex:nfld-cbrt10-inverse, $b = 3/(\theta - 1)$, nên $\theta = 1 + 3/b = (b + 3)/b$. Lấy lập phương cho $(b + 3)^3 = 10b^3$, tức là $9b^3 - 9b^2 - 27b - 27 = 0$, nên $b$ là một nghiệm của
$$ x^3 - x^2 - 3x - 3 . $$
Vậy $b$ là một số nguyên của $\mathbb{Q}(\sqrt[3]{10})$, bất chấp mẫu số của nó.
:::

Số $b$ và vành $\mathbb{Z}[\theta]$ sinh ra một vành lớn hơn. Các tích là
$$ b\theta = b + 3, \qquad b^2 = b + 2 + \theta, \qquad \theta^2 = 3b - 1 - \theta . $$ {#eq:nfld-cbrt10-products}
Đẳng thức thứ nhất suy ra từ $b(\theta - 1) = 3$. Chia $b^3 - b^2 - 3b - 3 = 0$ cho $b$ ta được $b^2 = b + 3 + 3/b$, và $3/b = \theta - 1$. Đẳng thức thứ ba là định nghĩa của $b$. Vậy các tổng $u + v\theta + wb$ với các số nguyên $u, v, w$ tạo thành một vành $R$. Như một nhóm, $R$ chứa $\mathbb{Z}[\theta]$ với chỉ số $3$: số $u + v\theta + wb$ thuộc $\mathbb{Z}[\theta]$ khi và chỉ khi $3 \mid w$. @fig:nfld-cubic-integer vẽ hai dàn.

::: figure fig:nfld-cubic-integer {fig=t2-nfld-cubic-integer width=0.95}
Số $u + v\theta + w\theta^2$ của $\mathbb{Q}(\sqrt[3]{10})$ được vẽ thành điểm $(u, v, w)$. Bên trái: một ô của $\mathbb{Z}[\theta]$ và hai điểm $b$ và $2b$ mà vành $R$ thêm vào trên đường chéo của nó. Bên phải: cùng các điểm đó nhìn dọc theo trục $w$. Các điểm đặc là $\mathbb{Z}[\theta]$, và cạnh mỗi điểm được thêm là phần lẻ của tọa độ $w$ của nó.
:::

$R$ có chứa mọi số nguyên của trường không? Ta cần một công cụ cho biết khi nào một danh sách các số nguyên là đầy đủ. Chương 2 xây dựng công cụ đó, và chứng tỏ rằng $R$ là toàn bộ vành các số nguyên của $\mathbb{Q}(\sqrt[3]{10})$, và rằng $\mathbb{Q}(\sqrt[3]{2})$ không có số nguyên nào nằm ngoài $\mathbb{Z}[\sqrt[3]{2}]$.

::: check chk:nfld-integers
1. Những số nào trong các số $\sqrt 7/2$, $(3 + \sqrt{-7})/2$ và $(1 + i)/\sqrt 2$ là số nguyên đại số?
2. Tìm một số nguyên dương trong iđêan của $\mathbb{Z}[\sqrt{-5}]$ sinh bởi $1 + \sqrt{-5}$.
3. Viết $b\theta^2$ dưới dạng $u + v\theta + wb$, với ký hiệu của @ex:nfld-cbrt10.
:::
