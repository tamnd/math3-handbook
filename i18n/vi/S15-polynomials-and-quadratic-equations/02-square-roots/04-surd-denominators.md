---
title: "Căn thức ở mẫu số"
source: content/S15-polynomials-and-quadratic-equations/02-square-roots/04-surd-denominators.md
source_hash: "e44b5115"
translator: agent
reviewed_by: ""
---

$\frac{1}{\sqrt{2}}$ viết dưới dạng số thập phân là bao nhiêu? Trước khi có máy tính, người ta phải chia 1 cho $1.41421356$ bằng tay, và đó là một việc dài. Nhưng $\frac{1}{\sqrt{2}} = \frac{\sqrt{2}}{2}$, vì $\frac{1}{\sqrt{2}} \cdot \frac{\sqrt{2}}{\sqrt{2}} = \frac{\sqrt{2}}{2}$. Một nửa của $1.41421356$ là $0.70710678$, và số này dễ tìm bằng tay. Một phân số có mẫu số là một số tự nhiên thì dễ tính, dễ so sánh và dễ cộng hơn.

::: definition def:surd-rationalize (Trục căn thức ở mẫu)
**Trục căn thức ở mẫu** của một phân số là viết phân số đó dưới một dạng có mẫu số là một số hữu tỉ, không có căn trong đó.
:::

## Một căn ở mẫu số

Khi mẫu số là $k\sqrt{b}$ với $b > 0$, ta nhân cả tử số và mẫu số với $\sqrt{b}$. Giá trị không thay đổi, vì ta nhân với $\frac{\sqrt{b}}{\sqrt{b}} = 1$. Mẫu số trở thành $k\sqrt{b}\sqrt{b} = kb$.

::: example ex:surd-one-root
(a) $\dfrac{6}{\sqrt{3}} = \dfrac{6\sqrt{3}}{\sqrt{3}\sqrt{3}} = \dfrac{6\sqrt{3}}{3} = 2\sqrt{3}$.

(b) $\dfrac{5}{2\sqrt{5}} = \dfrac{5\sqrt{5}}{2 \cdot 5} = \dfrac{\sqrt{5}}{2}$.

(c) $\sqrt{\dfrac{2}{3}} = \dfrac{\sqrt{2}}{\sqrt{3}} = \dfrac{\sqrt{2}\sqrt{3}}{3} = \dfrac{\sqrt{6}}{3}$.

(d) $\dfrac{1}{\sqrt{8}} = \dfrac{1}{2\sqrt{2}} = \dfrac{\sqrt{2}}{4}$. Ở đây trước hết ta rút gọn $\sqrt{8}$. Khi đó một thừa số $\sqrt{2}$ là đủ, và các số vẫn nhỏ.
:::

::: example ex:surd-not-rationalized
Phân số $\frac{\sqrt{3}}{\sqrt{12}}$ có một căn ở mẫu số, nên mẫu số của nó chưa được trục căn thức. Nhưng nó hoàn toàn không phải là một căn thức: theo quy tắc thương, $\frac{\sqrt{3}}{\sqrt{12}} = \sqrt{\frac{3}{12}} = \sqrt{\frac{1}{4}} = \frac{1}{2}$. Luôn luôn rút gọn trước.
:::

## Một tổng ở mẫu số

Còn $\frac{1}{\sqrt{3} - 1}$ thì sao? Nếu ta nhân với $\sqrt{3}$, mẫu số trở thành $3 - \sqrt{3}$, vẫn còn một căn. Mẹo ở đây là nhân với $\sqrt{3} + 1$. Trong @ex:surd-expand (d) ta đã thấy một tích như thế mất các căn của nó. Ở đây,
$$ \left(\sqrt{3} - 1\right)\left(\sqrt{3} + 1\right) = 3 + \sqrt{3} - \sqrt{3} - 1 = 2. $$

::: definition def:surd-conjugate (Biểu thức liên hợp)
Cho $p$, $q$ và $r$ là các số hữu tỉ với $r > 0$, $q \ne 0$, và $\sqrt{r}$ là một căn thức. **Biểu thức liên hợp** của $p + q\sqrt{r}$ là $p - q\sqrt{r}$. Tương tự, biểu thức liên hợp của $\sqrt{a} + \sqrt{b}$ là $\sqrt{a} - \sqrt{b}$.
:::

Vậy biểu thức liên hợp của $2 + 3\sqrt{5}$ là $2 - 3\sqrt{5}$, biểu thức liên hợp của $\sqrt{3} - 1 = -1 + \sqrt{3}$ là $-1 - \sqrt{3}$, và biểu thức liên hợp của $\sqrt{7} - \sqrt{2}$ là $\sqrt{7} + \sqrt{2}$. Dấu chỉ đổi ở trước phần căn thức. Với $\sqrt{3} - 1$ ta cũng có thể dùng $\sqrt{3} + 1$: nó bằng $-1$ nhân với biểu thức liên hợp, và nó làm được cùng việc đó.

::: example ex:surd-not-conjugate
Số $-2 - 3\sqrt{5}$ không phải là biểu thức liên hợp của $2 + 3\sqrt{5}$: cả hai dấu đều đổi, nên nó là số đối. Tích $\left(2 + 3\sqrt{5}\right)\left(-2 - 3\sqrt{5}\right) = -\left(2 + 3\sqrt{5}\right)^2 = -49 - 12\sqrt{5}$ vẫn còn một căn.
:::

::: proposition prop:surd-conjugate-product (Một căn thức nhân với biểu thức liên hợp của nó)
Cho $p$, $q$ và $r$ là các số hữu tỉ với $r \ge 0$. Khi đó
$$ \left(p + q\sqrt{r}\right)\left(p - q\sqrt{r}\right) = p^2 - q^2 r, $$
và số này là số hữu tỉ. Nếu $\sqrt{r}$ là một căn thức và $p$, $q$ không đồng thời bằng 0, thì số này khác 0.
:::

::: proof
Ta khai triển bằng tính chất phân phối:
$$ \left(p + q\sqrt{r}\right)\left(p - q\sqrt{r}\right) = p^2 - pq\sqrt{r} + pq\sqrt{r} - q^2\left(\sqrt{r}\right)^2 = p^2 - q^2 r. $$
Các hạng tử ở giữa triệt tiêu nhau. Kết quả được tạo từ các số hữu tỉ bằng các phép nhân và một phép trừ, nên nó là số hữu tỉ. Bây giờ giả sử $\sqrt{r}$ là một căn thức và $p^2 - q^2 r = 0$. Nếu $q \ne 0$ thì $r = \frac{p^2}{q^2}$, nên $\sqrt{r} = \left|\frac{p}{q}\right|$ theo @prop:surd-sqrt-square. Đây là một số hữu tỉ, điều này sai với một căn thức. Vậy $q = 0$, và khi đó $p^2 = 0$ cho $p = 0$.
:::

@fig:surd-conjugate cho thấy hằng đẳng thức đứng sau chứng minh này, với các số dương $x > y$: $(x + y)(x - y) = x^2 - y^2$. Chương 4 nghiên cứu đầy đủ hằng đẳng thức này, hiệu hai bình phương.

::: figure fig:surd-conjugate {fig=s15-surd-conjugate width=0.9}
(a) Một hình vuông cạnh $x$ bị cắt đi một hình vuông cạnh $y$ ở góc thì còn lại diện tích $x^2 - y^2$. (b) Cắt dải màu đậm ra, xoay nó, và đặt nó vào đầu bên phải của phần màu nhạt. Kết quả là một hình chữ nhật có các cạnh $x + y$ và $x - y$. Vậy $(x + y)(x - y) = x^2 - y^2$. Với $x = \sqrt{3}$ và $y = 1$, nó cho $\left(\sqrt{3} + 1\right)\left(\sqrt{3} - 1\right) = 2$.
:::

Để trục căn thức ở một mẫu số $p + q\sqrt{r}$, ta nhân cả tử số và mẫu số với biểu thức liên hợp của nó. Mệnh đề trên nói rằng mẫu số mới là số hữu tỉ và khác 0.

::: example ex:surd-conjugate
(a) $\dfrac{1}{\sqrt{3} - 1} = \dfrac{\sqrt{3} + 1}{\left(\sqrt{3} - 1\right)\left(\sqrt{3} + 1\right)} = \dfrac{\sqrt{3} + 1}{3 - 1} = \dfrac{\sqrt{3} + 1}{2}$.

(b) $\dfrac{4}{3 + \sqrt{5}} = \dfrac{4\left(3 - \sqrt{5}\right)}{9 - 5} = 3 - \sqrt{5}$.

(c) $\dfrac{\sqrt{2}}{\sqrt{6} + \sqrt{2}} = \dfrac{\sqrt{2}\left(\sqrt{6} - \sqrt{2}\right)}{6 - 2} = \dfrac{\sqrt{12} - 2}{4} = \dfrac{2\sqrt{3} - 2}{4} = \dfrac{\sqrt{3} - 1}{2}$.

(d) $\dfrac{1 + \sqrt{2}}{1 - \sqrt{2}} = \dfrac{\left(1 + \sqrt{2}\right)^2}{1 - 2} = -\left(3 + 2\sqrt{2}\right) = -3 - 2\sqrt{2}$.
:::

Ta hãy kiểm tra (a) bằng số thập phân. Vế trái là $\frac{1}{0.7320508} \approx 1.3660$, và vế phải là $\frac{2.7320508}{2} \approx 1.3660$. Chúng khớp nhau.

::: pitfall pit:surd-conjugate-sign (Mẫu số có luôn trở thành số dương không?)
Không, và đó không phải là lỗi. Trong @ex:surd-conjugate (d), mẫu số mới là $1 - 2 = -1$. Một mẫu số âm không sao cả; ta chuyển dấu của nó lên phía trước. Lỗi cần tránh là chỉ đổi dấu ở mẫu số: tử số phải được nhân với cùng biểu thức liên hợp đó.
:::

## So sánh căn thức nhờ biểu thức liên hợp

Biểu thức liên hợp cũng giúp so sánh các căn thức gần nhau.

::: example ex:surd-compare-conjugate
Số nào lớn hơn, $\sqrt{11} - \sqrt{10}$ hay $\sqrt{10} - \sqrt{9}$? Mỗi hiệu $\sqrt{n + 1} - \sqrt{n}$ là số dương, và ta nhân nó với $\frac{\sqrt{n + 1} + \sqrt{n}}{\sqrt{n + 1} + \sqrt{n}} = 1$:
$$ \sqrt{n + 1} - \sqrt{n} = \frac{(n + 1) - n}{\sqrt{n + 1} + \sqrt{n}} = \frac{1}{\sqrt{n + 1} + \sqrt{n}}. $$
Với $n = 10$, mẫu số $\sqrt{11} + \sqrt{10}$ lớn hơn mẫu số $\sqrt{10} + \sqrt{9}$ ứng với $n = 9$. Mẫu số lớn hơn cho phân số nhỏ hơn. Vậy $\sqrt{11} - \sqrt{10} < \sqrt{10} - \sqrt{9}$.
:::

Ví dụ này giải thích @fig:surd-graph. Các bước $\sqrt{n + 1} - \sqrt{n}$ nhỏ dần khi $n$ tăng, nên đồ thị của $y = \sqrt{x}$ đi lên càng lúc càng chậm.

::: check chk:surd-denominators
1. Trục căn thức ở mẫu: $\dfrac{10}{\sqrt{5}}$, $\dfrac{3}{2\sqrt{6}}$, $\dfrac{1}{\sqrt{12}}$.
2. Viết biểu thức liên hợp của $5 - 2\sqrt{3}$, và tính tích của hai biểu thức đó.
3. Trục căn thức ở mẫu của $\dfrac{2}{\sqrt{5} + 1}$.
:::
