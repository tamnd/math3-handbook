---
title: Một câu đố từ năm 1572
source: content/S23-vectors-and-complex-numbers/06-square-minus-one/01-cubic-puzzle.md
source_hash: "82293235"
translator: agent
reviewed_by: ""
---

Công thức nghiệm của phương trình bậc hai giải mọi phương trình $ax^2 + bx + c = 0$ bằng một căn bậc hai. Vào thế kỷ 16, các nhà toán học Italy tìm một công thức cùng kiểu cho phương trình bậc ba, dùng căn bậc ba và căn bậc hai. Họ đã tìm ra. Dưới đây là câu chuyện tóm tắt, phần Ghi chú kể thêm.

Scipione del Ferro là người đầu tiên giải được một dạng phương trình bậc ba, nhưng ông giữ kín phương pháp của mình. Trước khi mất năm 1526, ông truyền nó cho học trò là Antonio Maria Fior. Tartaglia tự tìm lại phương pháp này, và năm 1535 ông thắng Fior trong một cuộc thi giải toán công khai. Năm 1539, Girolamo Cardano nhận được phương pháp từ Tartaglia, sau khi thề sẽ không công bố nó. Về sau Cardano được xem các ghi chép của del Ferro. Ông công bố phương pháp trong cuốn sách Ars Magna năm 1545, có ghi công del Ferro và Tartaglia [@oconnor2005].

## Công thức nghiệm của phương trình bậc ba

Ta xét phương trình bậc ba dạng $x^3 = px + q$. Ý tưởng của del Ferro là tìm nghiệm dưới dạng $x = u + v$. Khai triển lập phương:
$$ (u + v)^3 = u^3 + 3u^2 v + 3uv^2 + v^3 = 3uv\,(u + v) + (u^3 + v^3). $$
Vậy $x = u + v$ thỏa mãn $x^3 = 3uv \cdot x + (u^3 + v^3)$. Đây chính là phương trình của ta nếu
$$ 3uv = p \qquad \text{và} \qquad u^3 + v^3 = q. $$
Khi đó hai số $u^3$ và $v^3$ có tổng bằng $q$ và tích bằng $u^3 v^3 = (p/3)^3$. Hai số biết tổng và tích là hai nghiệm của một phương trình bậc hai, ở đây là $t^2 - qt + (p/3)^3 = 0$. Công thức nghiệm của phương trình bậc hai cho $t = \frac{q}{2} \pm \sqrt{\frac{q^2}{4} - \frac{p^3}{27}}$. Lấy căn bậc ba của mỗi giá trị của $t$ rồi cộng lại:
$$ x = \sqrt[3]{\frac{q}{2} + \sqrt{\frac{q^2}{4} - \frac{p^3}{27}}} + \sqrt[3]{\frac{q}{2} - \sqrt{\frac{q^2}{4} - \frac{p^3}{27}}}. $$ {#eq:cx-cardano}
Ngày nay công thức này được gọi là [công thức Cardano]{.idx}. Các bước trên cho thấy công thức đã được tìm ra như thế nào. Chúng không chứng minh rằng công thức luôn cho một nghiệm, và ở đây ta không cần chứng minh đó.

::: example ex:cx-cardano-works
Giải phương trình $x^3 = 6x + 9$. Ở đây $p = 6$ và $q = 9$, nên
$$ \frac{q^2}{4} - \frac{p^3}{27} = \frac{81}{4} - 8 = \frac{49}{4}, \qquad \sqrt{\frac{49}{4}} = \frac{7}{2}. $$
Hai giá trị của $t$ là $\frac{9}{2} + \frac{7}{2} = 8$ và $\frac{9}{2} - \frac{7}{2} = 1$. Căn bậc ba của chúng là 2 và 1, nên $x = 2 + 1 = 3$. Thử lại: $3^3 = 27 = 6 \cdot 3 + 9$. Đồ thị của $y = x^3$ và $y = 6x + 9$ cắt nhau tại một điểm, với $x = 3$ (@fig:cx-cubic-line).
:::

::: figure fig:cx-cubic-line {fig=s23-cx-cubic-line width=0.9}
Các nghiệm của $x^3 = px + q$ là hoành độ $x$ của các giao điểm của đồ thị $y = x^3$ với đường thẳng $y = px + q$. (a) Với $x^3 = 6x + 9$ có một giao điểm, và số dưới dấu căn bậc hai trong @eq:cx-cardano là $\frac{49}{4}$. (b) Với $x^3 = 15x + 4$ có ba giao điểm, và số dưới dấu căn bậc hai là $-121$.
:::

## Phương trình của Bombelli

::: example ex:cx-bombelli
Bây giờ xét phương trình của Bombelli, $x^3 = 15x + 4$. Ở đây $p = 15$ và $q = 4$, nên
$$ \frac{q^2}{4} - \frac{p^3}{27} = 4 - 125 = -121. $$
Công thức cho
$$ x = \sqrt[3]{2 + \sqrt{-121}} + \sqrt[3]{2 - \sqrt{-121}}. $$
Nhưng $x = 4$ là một nghiệm, vì $64 = 60 + 4$, và các đồ thị trong @fig:cx-cubic-line (b) cắt nhau tại ba điểm.
:::

Bombelli không dừng lại ở $\sqrt{-121}$. Ông giả sử có một số $\sqrt{-1}$ với $\left(\sqrt{-1}\right)^2 = -1$, và tính toán với nó theo các quy tắc đại số thông thường. Ông đoán rằng căn bậc ba của $2 + \sqrt{-121}$ có dạng $2 + n\sqrt{-1}$ với $n$ là một số nguyên, và ông thử $n = 1$. Với $(a + b)^3 = a^3 + 3a^2 b + 3ab^2 + b^3$,
$$ \left(2 + \sqrt{-1}\right)^3 = 8 + 12\sqrt{-1} + 6\left(\sqrt{-1}\right)^2 + \left(\sqrt{-1}\right)^3 = 8 + 12\sqrt{-1} - 6 - \sqrt{-1} = 2 + 11\sqrt{-1}. $$
Theo quy tắc của ông, $11\sqrt{-1} = \sqrt{121}\sqrt{-1} = \sqrt{-121}$. Vậy $(2 + \sqrt{-1})^3 = 2 + \sqrt{-121}$, và tương tự $(2 - \sqrt{-1})^3 = 2 - \sqrt{-121}$. Khi đó
$$ x = \left(2 + \sqrt{-1}\right) + \left(2 - \sqrt{-1}\right) = 4. $$
Các căn bậc hai của số âm triệt tiêu nhau, và công thức cho đúng nghiệm 4.

Bombelli công bố kết quả này trong cuốn Algebra năm 1572. Ông gọi $\sqrt{-1}$ là “cộng của trừ” và đưa ra những quy tắc như “cộng của trừ nhân cộng của trừ thành trừ” [@oconnor2000d]. Ông là người đầu tiên viết ra các quy tắc cộng, trừ và nhân những số như vậy. Với các quy tắc đó, ông chỉ ra rằng công thức Cardano cho các nghiệm thực thông qua căn bậc hai của số âm [@oconnor2000d].

Như vậy, căn bậc hai của một số âm không phải là dấu hiệu phương trình vô nghiệm. Nó là một bước trên đường đi đến một nghiệm thực. Thực ra, công thức cần đến căn bậc hai của một số âm đúng khi phương trình bậc ba có ba nghiệm thực phân biệt, như trong @fig:cx-cubic-line (b). Ở đây ta không chứng minh điều này. Mục 2 và Mục 3 đặt tên và đưa ra các quy tắc chính xác cho các số của Bombelli.

::: check chk:cx-cubic
1. Dùng @eq:cx-cardano để giải phương trình $x^3 = 9x + 28$, rồi thử lại nghiệm.
2. Tính $\frac{q^2}{4} - \frac{p^3}{27}$ cho $x^3 = 6x + 2$ và cho $x^3 = 3x + 5$. Với phương trình nào thì công thức cần đến căn bậc hai của một số âm?
3. Khai triển $\left(1 + \sqrt{-1}\right)^2$ với quy tắc $\left(\sqrt{-1}\right)^2 = -1$.
:::
