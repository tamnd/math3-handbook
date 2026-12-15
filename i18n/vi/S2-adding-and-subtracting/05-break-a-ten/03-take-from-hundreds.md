---
title: Tách một trăm
source: content/S2-adding-and-subtracting/05-break-a-ten/03-take-from-hundreds.md
source_hash: "1e779b03"
translator: agent
reviewed_by: ""
---

Thư viện của trường có 325 cuốn sách. Các thầy cô mang 172 cuốn sách về các lớp. Còn lại bao nhiêu cuốn sách trong thư viện? Ta tìm $325 - 172$.

Xếp 325 bằng 3 tấm, 2 thanh và 5 khối nhỏ, như trong @fig:break-hundred-steps (a). Hãy nhìn hàng đơn vị trước. Có 5 đơn vị, và bạn lấy đi 2. Như vậy là đủ: $5 - 2 = 3$. Bây giờ nhìn hàng chục. Có 2 chục, mà bạn phải lấy đi 7 chục. Như vậy là không đủ.

::: figure fig:break-hundred-steps {fig=s2-break-hundred-steps width=1}
$325 - 172$ bằng các khối. (a) 325 là 3 tấm, 2 thanh và 5 khối nhỏ. (b) Một tấm bây giờ là mười thanh (màu trắng): 2 tấm, 12 thanh và 5 khối nhỏ. Sau đó lấy đi 1 tấm, 7 thanh và 2 khối nhỏ.
:::

Vậy hãy tách một trăm. Đổi một tấm lấy mười thanh, như trong @fig:break-hundred-steps (b). Bây giờ có 2 tấm, 12 thanh và 5 khối nhỏ. Đó vẫn là 325, vì một tấm là mười thanh. Bây giờ đã đủ chục: $12 - 7 = 5$. Sau đó là hàng trăm: $2 - 1 = 1$. Còn lại 1 tấm, 5 thanh và 3 khối nhỏ. Vậy $325 - 172 = 153$, và trong thư viện còn lại 153 cuốn sách.

@fig:break-hundred-written cho thấy các bước đó theo cột. Hàng đơn vị không cần tách. Số 3 ở hàng trăm bị gạch thành 2, và số 2 ở hàng chục bị gạch thành 12.

::: figure fig:break-hundred-written {fig=s2-break-hundred-written width=0.4}
$325 - 172$ theo cột. Số 3 bị gạch thành 2, và 2 chục bị gạch thành 12.
:::

::: proposition prop:brk-break-next-place (Tách hàng bên cạnh)
Nếu một hàng của số ở trên có quá ít, hãy tách một đơn vị của hàng ngay bên trái nó. Một chục thành mười đơn vị, và một trăm thành mười chục. Số ở trên vẫn giữ nguyên, và bây giờ hàng đó đã đủ.
:::

::: proof (Vì sao lại như vậy)
Một trăm là mười chục, cũng như một chục là mười đơn vị (@prop:break-a-hundred). Vậy việc đổi lấy đi một đơn vị của một hàng và đặt lại đúng lượng đó vào hàng ngay bên phải. Số không thay đổi. Sau khi đổi, hàng đó có ít nhất 10, và bạn lấy đi nhiều nhất 9.
:::

::: example ex:brk-two-breaks (Hai lần tách)
$432 - 175$ bằng bao nhiêu? Đơn vị: 2 bé hơn 5, nên hãy tách một chục. 432 là 4 trăm, 2 chục và 12 đơn vị. Bây giờ $12 - 5 = 7$. Chục: còn lại 2 chục, mà bạn cần 7 chục. Tách một trăm: bây giờ có 3 trăm và 12 chục. $12 - 7 = 5$. Trăm: $3 - 1 = 2$. Vậy $432 - 175 = 257$. Kiểm tra: $257 + 175 = 432$.
:::

Đi từ phải sang trái: hàng đơn vị trước, rồi đến hàng chục, rồi đến hàng trăm. Mỗi hàng có thể cần một lần tách riêng. Đôi khi có một chữ số 0 ở giữa, như trong $403 - 168$. Khi đó không có chục nào để tách, và bạn phải tách một trăm trước. Chương 6 chỉ cho bạn cách làm điều đó.

::: pitfall pit:brk-forget-cross (Gạch đi và viết bớt một)
Kim tính $64 - 28$. Bạn ấy tách một chục và được $14 - 8 = 6$ đơn vị. Nhưng bạn ấy quên rằng bây giờ 64 chỉ còn 5 chục, và bạn ấy viết $6 - 2 = 4$ chục. Kết quả của bạn ấy là 46, và kết quả đó sai. Khi bạn tách một chục, hãy gạch chữ số hàng chục và viết số bé hơn nó một đơn vị ở trên. Khi đó $5 - 2 = 3$, và $64 - 28 = 36$.
:::

::: check chk:brk-take-from-hundreds
1. Tính $437 - 265$.
2. Tính $524 - 316$.
3. Tính $341 - 158$. Bạn cần bao nhiêu lần tách?
:::
