---
title: Phép nhân nhiều chữ số theo cột
source: content/S4-big-numbers/05-long-multiplication/03-lmul-columns.md
source_hash: "f29224a7"
translator: agent
reviewed_by: ""
---

Một lưới cho thấy vì sao một tích lại đúng. Nhưng với các số lớn, lưới chiếm nhiều chỗ. Phép nhân nhiều chữ số viết cùng các tích riêng đó một cách ngắn gọn, theo cột, như Ben đã thử làm.

## Hai dòng

Chỉ tách số thứ hai. Với $46 \times 25$, hãy tách 25 thành 20 và 5, và không tách 46. Khi đó lưới có hai hàng, như trong @fig:s4-lmul-46x25 (a). Hàng dưới là 5 hàng 46, tức là $46 \times 5 = 230$. Hàng trên là 20 hàng 46, tức là $46 \times 20 = 920$. Đây là hai hàng mà bạn đã cộng ở cuối mục trước.

::: figure fig:s4-lmul-46x25 {fig=s4-lmul-46x25 width=0.85}
$46 \times 25$ thành hai dòng. (a) Lưới chỉ cắt theo chiều ngang: 20 hàng 46 chứa 920, và 5 hàng 46 chứa 230. (b) Phép nhân nhiều chữ số. Dòng thứ nhất là $46 \times 5 = 230$. Dòng thứ hai là $46 \times 20 = 920$, và chữ số 0 của nó giữ chỗ cho hàng đơn vị.
:::

**Phép nhân nhiều chữ số** là một cách nhân trên giấy theo cột. Viết một dòng cho mỗi chữ số của số thứ hai, rồi cộng các dòng lại. Hãy nhìn @fig:s4-lmul-46x25 (b). Đây là các bước.

1. *Nhân với hàng đơn vị.* $46 \times 5 = 230$. Viết 230 ở dòng thứ nhất, với các số nhớ như ở mục đầu tiên.
2. *Viết chữ số 0.* Chữ số 2 của 25 là 2 chục. Một số nhân với các chục thì cho các chục, nên nó không có đơn vị. Viết 0 vào cột đơn vị của dòng thứ hai.
3. *Nhân với hàng chục.* $46 \times 2 = 92$. Viết 92 vào bên trái chữ số 0. Dòng thứ hai là 920, tức là $46 \times 20$.
4. *Cộng các dòng.* $230 + 920 = 1150$.

Vậy $46 \times 25 = 1150$, và mỗi dòng của phép nhân nhiều chữ số là một phần của lưới.

::: proposition prop:lmul-rows (Các dòng của một phép nhân nhiều chữ số)
Trong một phép nhân nhiều chữ số với một số có hai chữ số, dòng thứ nhất là số thứ nhất nhân với chữ số hàng đơn vị. Dòng thứ hai là số thứ nhất nhân với chữ số hàng chục, được viết thành các chục: nó có tận cùng là 0. Tích là tổng của hai dòng.
:::

::: proof (Vì sao lại như vậy)
Số thứ hai gồm các chục và các đơn vị của nó, như $25 = 20 + 5$. Vậy lưới được cắt thành hai hàng, như trong @fig:s4-lmul-46x25 (a), và tích là tổng của hai hàng. Dòng thứ hai là $46 \times 20$. Ở Chương 4 bạn đã thấy rằng $46 \times 20$ là $46 \times 2$ chục, tức là 92 chục. Và 92 chục là 920: mỗi chữ số của 92 dời sang trái một hàng, và một chữ số 0 điền vào hàng đơn vị.
:::

::: example ex:lmul-24x15 (Nhân 24 với 15 theo cột)
Tính $24 \times 15$. Nhân với hàng đơn vị: $24 \times 5 = 120$. Viết chữ số 0 vào hàng đơn vị của dòng thứ hai. Nhân với hàng chục: $24 \times 1 = 24$, nên dòng thứ hai là 240. Cộng: $120 + 240 = 360$. Đây là đáp án của hình chữ nhật trong @fig:s4-lmul-rect.
:::

::: example ex:lmul-37x46 (Có nhớ ở cả hai dòng)
Tính $37 \times 46$. Dòng thứ nhất: $37 \times 6$. Hàng đơn vị: $7 \times 6 = 42$, viết 2, nhớ 4. Hàng chục: $3 \times 6 = 18$, và $18 + 4 = 22$. Dòng thứ nhất là 222. Dòng thứ hai: viết 0. Rồi $37 \times 4$: hàng đơn vị $7 \times 4 = 28$, viết 8, nhớ 2; hàng chục $3 \times 4 = 12$, và $12 + 2 = 14$. Dòng thứ hai là 1480. Cộng: $222 + 1480 = 1702$. Hãy gạch bỏ các số nhớ của dòng thứ nhất trước khi bắt đầu dòng thứ hai, để bạn không cộng chúng hai lần.
:::

## Lỗi của Ben

Bây giờ hãy nhìn bài làm của Ben ở đầu chương. Bạn ấy viết 230 ở dòng thứ nhất và 92 ở dòng thứ hai, như trong @fig:s4-lmul-ben-error (a).

::: figure fig:s4-lmul-ben-error {fig=s4-lmul-ben-error width=0.85}
Lỗi của Ben. (a) Dòng thứ hai của bạn ấy là 92, nên tổng của bạn ấy là 322. (b) Sàn nhà 46 nhân 25 viên gạch. 92 viên gạch chỉ lấp đầy 2 hàng tô đậm. Dòng thứ hai của bài làm phải đếm 20 hàng 46, tức là 920.
:::

::: pitfall pit:lmul-missing-zero (Dòng thứ hai là các chục)
Ben viết $46 \times 2 = 92$ ở dòng thứ hai. Nhưng chữ số 2 của 25 là 2 chục, nên dòng thứ hai phải là $46 \times 20 = 920$. Trong @fig:s4-lmul-ben-error (b), 92 viên gạch chỉ lấp đầy 2 hàng của sàn nhà, nhưng dòng thứ hai phải đếm 20 hàng. Với 920, tổng là $230 + 920 = 1150$. Trước khi viết một dòng thứ hai, hãy hỏi: “Chữ số này có giá trị bao nhiêu?” Rồi viết chữ số 0 trước.
:::

::: check chk:lmul-columns
1. Đặt tính rồi tính $34 \times 23$ bằng phép nhân nhiều chữ số. Hãy nói mỗi dòng là gì.
2. Đặt tính rồi tính $58 \times 46$.
3. Kim tính $63 \times 32$. Các dòng của bạn ấy là 126 và 189, và tổng của bạn ấy là 315. Hãy tìm lỗi của bạn ấy, và tìm đáp án đúng.
:::
