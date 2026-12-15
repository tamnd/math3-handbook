---
title: Nhớ một trăm
source: content/S2-adding-and-subtracting/04-carrying/03-carry-a-hundred.md
source_hash: "6540ef76"
translator: agent
reviewed_by: ""
---

Buổi sáng, có 254 người đến thăm vườn thú. Buổi chiều, có thêm 172 người đến. Hôm đó có bao nhiêu người đến thăm vườn thú? Ta tìm $254 + 172$.

Xếp cả hai số bằng các khối và gộp chúng lại. Bạn được 3 tấm, 12 thanh và 6 khối nhỏ, như trong @fig:carry-hundred-steps (a). Hãy nhìn hàng đơn vị trước: $4 + 2 = 6$. Đó là 9 hoặc ít hơn, nên không có gì để nhớ. Bây giờ nhìn hàng chục: $5 + 7 = 12$. Số đó lớn hơn 9.

::: figure fig:carry-hundred-steps {fig=s2-carry-hundred-steps width=1}
$254 + 172$ bằng các khối. (a) Gộp lại: 3 tấm, 12 thanh và 6 khối nhỏ. Đường nét đứt bao quanh mười thanh. (b) Mười thanh bây giờ là một tấm (màu trắng): 4 tấm, 2 thanh và 6 khối nhỏ.
:::

Vậy hãy đổi mười thanh lấy một tấm, như trong @fig:carry-hundred-steps (b). Mười chục là một trăm, nên lượng đó vẫn như cũ. Bây giờ có 4 tấm, 2 thanh và 6 khối nhỏ. Vậy $254 + 172 = 426$, và có 426 người đến thăm vườn thú.

@fig:carry-hundred-written cho thấy các bước đó theo cột. Hàng đơn vị không cần nhớ. Các chục cộng lại được 12 chục. Viết 2 ở hàng chục, và viết một số 1 nhỏ ở trên hàng trăm: đó là trăm được nhớ. Sau đó đến hàng trăm: $1 + 2 + 1 = 4$.

::: figure fig:carry-hundred-written {fig=s2-carry-hundred-written width=0.3}
$254 + 172$ theo cột. Số 1 nhỏ ở trên hàng trăm là trăm được nhớ.
:::

::: proposition prop:carry-next-place (Nhớ sang hàng bên cạnh)
Nếu một hàng cộng lại được từ 10 trở lên, hãy gộp mười cái thành một cái của hàng ngay bên trái. Mười đơn vị làm thành một chục, và mười chục làm thành một trăm. Viết phần còn lại vào hàng đó, và cộng số 1 được nhớ vào hàng bên cạnh.
:::

::: proof (Vì sao lại như vậy)
Một trăm là mười chục, cũng như một chục là mười đơn vị (@prop:break-a-hundred). Vậy việc đổi không làm thay đổi tổng. Một hàng nhận được nhiều nhất là $9 + 9 = 18$, và thêm 1 nếu có số 1 được nhớ vào hàng đó. Như vậy nhiều nhất là 19. Vậy mỗi hàng nhớ một lần là luôn đủ, và phần còn lại là một chữ số.
:::

::: example ex:carry-two-carries (Hai lần nhớ)
$257 + 175$ bằng bao nhiêu? Đơn vị: $7 + 5 = 12$. Viết 2, nhớ 1 sang hàng chục. Chục: $1 + 5 + 7 = 13$. Viết 3, nhớ 1 sang hàng trăm. Trăm: $1 + 2 + 1 = 4$. Vậy $257 + 175 = 432$. Trong Chương 5, bạn đã tìm được $432 - 175 = 257$ (@ex:brk-two-breaks). Hai kết quả khớp với nhau: các lần nhớ của phép cộng chính là các lần tách của phép trừ, theo chiều ngược lại.
:::

::: example ex:carry-tens-only (Chỉ nhớ ở hàng chục)
$381 + 145$ bằng bao nhiêu? Đơn vị: $1 + 5 = 6$, không nhớ. Chục: $8 + 4 = 12$. Viết 2, nhớ 1. Trăm: $1 + 3 + 1 = 5$. Vậy $381 + 145 = 526$.
:::

::: pitfall pit:carry-each-place (Nhìn từng hàng)
Kim tính $254 + 172$. Hàng đơn vị không cần nhớ, nên bạn ấy nghĩ rằng hàng chục cũng không cần. Bạn ấy viết $5 + 7 = 12$ thành 2, quên trăm được nhớ và được 326. Mỗi hàng cần được nhìn riêng. Phép nhớ có thể xảy ra ở hàng nào cũng được: ở hàng đơn vị, ở hàng chục, ở cả hai, hoặc không ở hàng nào. Hãy kiểm tra kết quả bằng một phép tính nhẩm: 254 lớn hơn 250, và 172 lớn hơn 150, nên tổng lớn hơn 400.
:::

::: check chk:carry-hundred
1. Tính $163 + 254$.
2. Tính $348 + 276$. Bạn cần nhớ bao nhiêu lần?
3. Một trường có 186 bạn nữ và 207 bạn nam. Trường có bao nhiêu học sinh?
:::
