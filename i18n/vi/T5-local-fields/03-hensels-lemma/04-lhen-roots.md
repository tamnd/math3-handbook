---
title: "Các nghiệm"
source: content/T5-local-fields/03-hensels-lemma/04-lhen-roots.md
source_hash: "72ede4fb"
translator: agent
reviewed_by: ""
---

Đối với nghiệm, ta có dạng mạnh hơn trong T2, ở đó đạo hàm có thể nằm trong $\mathfrak{m}$. Dạng này đúng trên mọi trường đầy đủ, với cùng một chứng minh.

::: proposition prop:lhen-newton (Phương pháp Newton) {lean="none: Mathlib chỉ có phát biểu cho các số nguyên p-adic"}
Cho $K$ là trường đầy đủ, $f \in \mathcal{O}[x]$ và $a \in \mathcal{O}$ với
$$ \lvert f(a) \rvert < \lvert f'(a) \rvert^2 . $$ {#eq:lhen-newton}
Khi đó $f(x)$ có đúng một nghiệm $\xi \in \mathcal{O}$ với $\lvert \xi - a \rvert < \lvert f'(a) \rvert$. Nghiệm này thỏa mãn $\lvert \xi - a \rvert = \lvert f(a)/f'(a) \rvert$ và $\lvert f'(\xi) \rvert = \lvert f'(a) \rvert$. Đặt $t = \lvert f(a) \rvert/\lvert f'(a) \rvert^2$. Dãy $a_0 = a$, $a_{n + 1} = a_n - f(a_n)/f'(a_n)$ được xác định, và $\lvert \xi - a_n \rvert \leq \lvert f'(a) \rvert\,t^{2^n}$.
:::

::: proof
Chứng minh của @thm:padl-hensel dùng ba tính chất của $\mathbb{Z}_p$: bất đẳng thức tam giác mạnh, tính đầy đủ, và khai triển
$$ f(x + h) = f(x) + f'(x)h + g h^2 , \qquad g \in \mathcal{O} \text{ với } x, h \in \mathcal{O} . $$ {#eq:lhen-taylor}
Cả ba đều đúng với $\mathcal{O}$. Khai triển này suy ra từ định lý nhị thức, và không có phép chia cho $2$ nào. Vậy có thể dùng lại nguyên văn chứng minh đó.
:::

Nếu $\bar a$ là một nghiệm đơn của $\bar f$ thì $\lvert f'(a) \rvert = 1$ và $\lvert f(a) \rvert < 1$. Vậy một nghiệm đơn trong $k$ được nâng thành đúng một nghiệm trong $\mathcal{O}$. Điều kiện @eq:lhen-newton phụ thuộc vào $a$, và một giá trị $a$ tốt hơn có thể thỏa mãn nó khi giá trị đầu tiên không thỏa mãn.

::: example ex:lhen-newton-cubic (Phương pháp Newton cho đa thức bậc ba)
Với $P(x) = x^3 + x^2 - 2x + 8$ trên $\mathbb{Z}_2$, ta có $P'(x) = 3x^2 + 2x - 2$.

| $a$ | $P(a)$ | $P'(a)$ | $t$ | nghiệm, mod $256$ | $\lvert \xi - a \rvert$ |
| --- | --- | --- | --- | --- | --- |
| $0$ | $8$ | $-2$ | $\frac12$ | $44$ | $\frac14$ |
| $1$ | $8$ | $3$ | $\frac18$ | $169$ | $\frac18$ |
| $2$ | $16$ | $14$ | $\frac14$ | $42$ | $\frac18$ |

Vậy cả ba nghiệm đều tồn tại, và $0$ và $2$ đủ tốt để tách hai nghiệm chẵn. Giá trị ban đầu $a = 4$ có $P(4) = 80$ và $P'(4) = 54$, nên $t = \frac14$, và nó lại cho nghiệm $44$. Giá trị ban đầu $a = 6$ cho nghiệm $42$. @fig:lhen-newton đếm các chữ số đúng.
:::

::: figure fig:lhen-newton {fig=t5-lhen-newton width=0.95}
Số chữ số đúng $v_2(\xi - a_n)$ của các bước Newton cho $P(x)$, với các giá trị ban đầu $0$, $1$ và $2$. Các chấm là các số chính xác. Các vòng tròn rỗng là số chữ số mà @prop:lhen-newton bảo đảm. Với giá trị ban đầu $1$, phương pháp cho nhiều chữ số đúng hơn mức được bảo đảm, vì ở đó hệ số của $h^2$ trong @eq:lhen-taylor là chẵn.
:::

## Căn của đơn vị

::: proposition prop:lhen-roots-of-unity (Các căn của đơn vị có cấp nguyên tố cùng nhau với $p$) {lean="none: chứng minh cần bổ đề Hensel trên một trường địa phương tổng quát, mà thư viện này chưa phát biểu"}
Cho $K$ là một trường địa phương mà trường thặng dư có $q$ phần tử và có đặc số $p$. Phương trình $x^{q - 1} = 1$ có $q - 1$ nghiệm trong $K$, mỗi lớp khác không modulo $\mathfrak{m}$ có một nghiệm. Chúng là tất cả các căn của đơn vị trong $K$ có cấp nguyên tố cùng nhau với $p$.
:::

::: proof
Một nghiệm có giá trị tuyệt đối $1$, nên nó nằm trong $\mathcal{O}$. Rút gọn của $f(x) = x^{q - 1} - 1$ có tất cả $q - 1$ phần tử của $k^\times$ là nghiệm. Mỗi nghiệm là nghiệm đơn, vì $f'(a) = (q - 1)a^{q - 2} \equiv -a^{q - 2}$ khả nghịch. Theo @prop:lhen-newton, mỗi nghiệm được nâng thành đúng một nghiệm.

Bây giờ giả sử $\zeta^n = 1$ với $n$ nguyên tố cùng nhau với $p$. Phần tử $\zeta^{q - 1}$ là một nghiệm của $x^n - 1$, và nó bằng $1$ modulo $\mathfrak{m}$. Phần tử $1$ là một nghiệm có cùng rút gọn. Đạo hàm $nx^{n - 1}$ khả nghịch tại $1$, nên hai nghiệm này bằng nhau do tính duy nhất trong @prop:lhen-newton. Từ đó ta được $\zeta^{q - 1} = 1$.
:::

Vậy $\mathbb{Q}_p$ chứa các căn của đơn vị có cấp $p - 1$, và $\mathbb{F}_q((t))$ chứa các căn của đơn vị của $\mathbb{F}_q$. Chương 4 biến các căn này thành một hệ chữ số, gồm các đại diện Teichmüller. Mệnh đề không nói gì về các căn của đơn vị có cấp $p$. Trường $\mathbb{Q}_2$ chứa $-1$, còn trong đặc số $p$ không có phần tử nào có cấp $p$, vì $x^p - 1 = (x - 1)^p$.

## Lũy thừa

::: proposition prop:lhen-powers (Các phần tử gần $1$ là lũy thừa) {lean="none: thư viện này chỉ có phát biểu cho các số nguyên p-adic"}
Cho $K$ là trường đầy đủ, và cho $m \geq 1$ là một số nguyên khác $0$ trong $K$. Nếu $\lvert u - 1 \rvert < \lvert m \rvert^2$ thì có đúng một $v \in K$ với $v^m = u$ và $\lvert v - 1 \rvert < \lvert m \rvert$. Nó thỏa mãn $\lvert v - 1 \rvert = \lvert u - 1 \rvert/\lvert m \rvert$. Vậy với một giá trị tuyệt đối không tầm thường, nhóm $K^{\times m}$ các lũy thừa bậc $m$ là mở trong $K^\times$.
:::

::: proof
Ta có $\lvert m \rvert \leq 1$, nên $u \in \mathcal{O}$. Áp dụng @prop:lhen-newton cho $f(x) = x^m - u$ và $a = 1$, với $f(1) = 1 - u$ và $f'(1) = m$. Nếu $y = z^m \neq 0$ thì đĩa gồm mọi $yu$ với $\lvert u - 1 \rvert < \lvert m \rvert^2$ chỉ chứa các lũy thừa bậc $m$.
:::

Nếu $p$ không chia hết $m$ thì $\lvert m \rvert = 1$, và mọi phần tử của $1 + \mathfrak{m}$ là một lũy thừa bậc $m$. @fig:lhen-powers cho hai trường hợp $p$ chia hết $m$. Nếu đặc số của $K$ chia hết $m$ thì khẳng định có thể sai. Trong $\mathbb{F}_p((t))$, các lũy thừa bậc $p$ là các chuỗi theo $t^p$, và $1 + t^n$ không phải là một lũy thừa bậc $p$ nếu $p$ không chia hết $n$.

::: figure fig:lhen-powers {fig=t5-lhen-powers width=0.95}
Các phần tử khả nghịch của $\mathbb{Z}_2$ modulo $16$ và các phần tử khả nghịch của $\mathbb{Z}_3$ modulo $27$. Các ô được tô là các bình phương trong $\mathbb{Z}_2$ và các lập phương trong $\mathbb{Z}_3$. Các khung đậm là các đĩa $\lvert u - 1 \rvert < \lvert 2 \rvert_2^2$ và $\lvert u - 1 \rvert < \lvert 3 \rvert_3^2$, trong đó @prop:lhen-powers tìm được một căn.
:::

::: example ex:lhen-fourth-power (17 là một lũy thừa bậc bốn trong $\mathbb{Q}_2$)
Ở đây $\lvert 17 - 1 \rvert_2 = \frac1{16} = \lvert 4 \rvert_2^2$, nên không áp dụng được @prop:lhen-powers với $m = 4$. Nhưng nếu làm hai bước thì được. Với $m = 2$, điều kiện là $\lvert u - 1 \rvert_2 < \frac14$. Vậy $17 = w^2$ với $\lvert w - 1 \rvert_2 = \frac1{16} : \frac12 = \frac18$. Giá trị này lại nhỏ hơn $\frac14$, nên $w = v^2$ và $17 = v^4$. Một $v$ như vậy là $45$ modulo $64$. Số $5$ không phải là một bình phương trong $\mathbb{Q}_2$, vì các bình phương lẻ bằng $1$ modulo $8$. Ta có $\lvert 5 - 1 \rvert_2 = \frac14 = \lvert 2 \rvert_2^2$, nên không thể làm yếu bất đẳng thức ngặt trong mệnh đề.
:::

::: check chk:lhen-roots
1. Với những giá trị ban đầu nào trong $a = 0, 1, 2, 3$, đa thức $f(x) = x^2 - x + 4$ thỏa mãn @eq:lhen-newton trên $\mathbb{Z}_2$? Chúng cho những nghiệm nào modulo $4$?
2. Bổ sung đầy đủ của $\mathbb{F}_3(t)$ tại $t^2 + 1$ chứa bao nhiêu căn của đơn vị có cấp nguyên tố cùng nhau với $p$?
3. Cho $K$ là một trường địa phương với trường thặng dư $\mathbb{F}_4$. Có phải mọi phần tử của $1 + \mathfrak{m}$ đều là lập phương không? Có phải mọi phần tử khả nghịch đều là lập phương không?
:::
