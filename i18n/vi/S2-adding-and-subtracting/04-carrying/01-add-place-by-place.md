---
title: Cộng theo từng hàng
source: content/S2-adding-and-subtracting/04-carrying/01-add-place-by-place.md
source_hash: "c4f92169"
translator: agent
reviewed_by: ""
---

Lan có 34 vỏ sò. Kim cho bạn ấy 25 vỏ sò. Bây giờ Lan có bao nhiêu vỏ sò? Ta tìm $34 + 25$.

Xếp 34 bằng 3 thanh và 4 khối nhỏ, như trong @fig:carry-place-by-place (a). Xếp 25 bằng 2 thanh và 5 khối nhỏ, như trong (b). Sau đó gộp chúng lại, như trong (c). Để các thanh với các thanh và các khối nhỏ với các khối nhỏ.

::: figure fig:carry-place-by-place {fig=s2-carry-place-by-place width=1}
$34 + 25$ bằng các khối. (a) 34 là 3 thanh và 4 khối nhỏ. (b) 25 là 2 thanh và 5 khối nhỏ (màu trắng). (c) Gộp lại, chúng là 5 thanh và 9 khối nhỏ.
:::

Đếm các thanh: $3 + 2 = 5$ thanh, vậy là 5 chục. Đếm các khối nhỏ: $4 + 5 = 9$ đơn vị. Vậy gộp lại chúng là 5 chục và 9 đơn vị, và đó là 59. Lan có 59 vỏ sò, và $34 + 25 = 59$.

Bạn đã cộng chục với chục và đơn vị với đơn vị. Bạn có thể cộng các số lớn hơn theo cùng cách đó. Với $243 + 152$, hãy cộng trăm với trăm, chục với chục và đơn vị với đơn vị.

::: proposition prop:carry-place-by-place (Cộng theo từng hàng)
Để cộng hai số, hãy cộng đơn vị với đơn vị, chục với chục và trăm với trăm. Nếu mỗi tổng này bằng 9 hoặc bé hơn, chúng là các chữ số của kết quả.
:::

::: proof (Vì sao lại như vậy)
Mỗi số gồm số trăm, số chục và số đơn vị của nó (@prop:hundreds-tens-ones). Bạn có thể cộng các phần của một tổng theo thứ tự bất kì (@sec:any-order). Vậy bạn có thể gộp các đơn vị với nhau, các chục với nhau và các trăm với nhau. Khi một tổng bằng 9 hoặc bé hơn, nó là một chữ số, và đó là chữ số của hàng đó.
:::

## Viết theo cột

Bạn không cần lần nào cũng xếp các khối. Hãy viết các số thẳng hàng, số này dưới số kia, như trong @fig:carry-columns. Đơn vị thẳng dưới đơn vị, chục thẳng dưới chục và trăm thẳng dưới trăm. Các chữ cái nhỏ h, t và o cho biết các hàng: chúng là chữ cái đầu của các từ tiếng Anh chỉ trăm (hundreds), chục (tens) và đơn vị (ones). Kẻ một đường gạch ngang ở dưới các số.

::: figure fig:carry-columns {fig=s2-carry-columns width=0.3}
$243 + 152$ theo cột. Các chữ cái h, t và o chỉ hàng trăm, hàng chục và hàng đơn vị.
:::

Bắt đầu từ hàng đơn vị: $3 + 2 = 5$. Viết 5 ở dưới gạch ngang, ở hàng đơn vị. Sau đó đến hàng chục: $4 + 5 = 9$. Sau đó đến hàng trăm: $2 + 1 = 3$. Vậy $243 + 152 = 395$.

::: example ex:carry-books (Một giá sách)
Một giá có 126 cuốn sách. Cô giáo đặt thêm 32 cuốn sách lên giá. Trên giá có bao nhiêu cuốn sách? Viết 32 dưới 126, với 2 thẳng dưới 6. Đơn vị: $6 + 2 = 8$. Chục: $2 + 3 = 5$. Trăm: 1, vì 32 không có trăm nào. Vậy có 158 cuốn sách.
:::

::: pitfall pit:carry-line-up (Đặt mỗi chữ số vào đúng hàng của nó)
Kim viết $34 + 5$ với 5 thẳng dưới 3. Bạn ấy cộng $3 + 5 = 8$ và viết 84. Nhưng 5 là 5 đơn vị, không phải 5 chục. Nó phải viết thẳng dưới 4. Khi đó $4 + 5 = 9$ đơn vị, và 3 chục giữ nguyên. Vậy $34 + 5 = 39$. Hãy viết các số thẳng hàng từ bên phải: đơn vị thẳng dưới đơn vị.
:::

::: check chk:carry-place-by-place
1. Tính $52 + 36$.
2. Tính $415 + 273$.
3. Viết $61 + 7$ theo cột. Số 7 đặt ở đâu? Tìm kết quả.
:::
