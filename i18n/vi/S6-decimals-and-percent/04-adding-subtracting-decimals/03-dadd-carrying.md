---
title: "Nhớ sang qua dấu thập phân"
source: content/S6-decimals-and-percent/04-adding-subtracting-decimals/03-dadd-carrying.md
source_hash: "419c4a3e"
translator: agent
reviewed_by: ""
---

Ở S2 bạn đã nhớ khi một cột có từ 10 trở lên: 10 đơn vị tạo thành 1 chục. Số thập phân cũng làm theo cùng cách. 10 phần trăm tạo thành 1 phần mười, và 10 phần mười tạo thành 1 đơn vị. Một lần nhớ có thể đi từ hàng phần trăm sang hàng phần mười, và từ hàng phần mười qua dấu thập phân sang hàng đơn vị.

## Mười phần trăm tạo thành một phần mười

Hãy tìm $0.47 + 0.35$ trên một hình vuông một trăm ô. Ở @fig:dadd-carry-square, 47 ô đầu tiên được tô màu: 4 cột đầy và 7 ô. Rồi 35 ô được gạch chéo. Phần gạch chéo tiếp tục xuống theo các cột, sau các ô được tô màu.

::: figure fig:dadd-carry-square {fig=s6-dadd-carry-square width=0.4}
Một hình vuông một trăm ô. 47 ô đầu tiên được tô màu. 35 ô tiếp theo được gạch chéo. Cộng lại chúng lấp đầy 8 cột và 2 ô nữa.
:::

Hãy đếm các cột đầy và các ô lẻ. 4 cột được tô màu và 3 cột có gạch chéo tạo thành 7 cột. 7 ô lẻ được tô màu và 5 ô lẻ có gạch chéo tạo thành 12 ô. Mười ô trong số đó lấp đầy thêm một cột, và còn lại 2 ô. Vậy có 8 cột đầy và 2 ô: $0.47 + 0.35 = 0.82$.

Cột đầy mà 12 ô tạo thành chính là phần nhớ. Trong cách tính theo cột, ta viết 2 ở hàng phần trăm và nhớ 1 sang hàng phần mười.

## Mười phần mười tạo thành một đơn vị

Hãy tìm $3.67 + 2.85$. @fig:dadd-carry-steps cho thấy cách tính từng hàng một, từ bên phải.

::: figure fig:dadd-carry-steps {fig=s6-dadd-carry-steps width=0.95}
3.67 + 2.85 theo cột, trong ba bước. Hàng đang được tính có tô màu nhạt. (a) Hàng phần trăm: $7 + 5 = 12$. Viết 2 và nhớ 1 phần mười. (b) Hàng phần mười: $1 + 6 + 8 = 15$. Viết 5 và nhớ 1 đơn vị. (c) Hàng đơn vị: $1 + 3 + 2 = 6$.
:::

- *Phần trăm.* $7 + 5 = 12$ phần trăm. Đây là 1 phần mười và 2 phần trăm. Viết 2, và nhớ 1 sang cột phần mười.
- *Phần mười.* $1 + 6 + 8 = 15$ phần mười. Đây là 1 đơn vị và 5 phần mười. Viết 5, và nhớ 1 qua dấu thập phân sang cột đơn vị.
- *Đơn vị.* $1 + 3 + 2 = 6$ đơn vị. Viết 6.

Đặt dấu thập phân của kết quả dưới các dấu thập phân kia. Vậy $3.67 + 2.85 = 6.52$.

Dấu thập phân là một dấu nằm giữa hàng đơn vị và hàng phần mười. Nó không phải là một cột riêng, và phần nhớ đi qua nó như thể nó không có ở đó. Đó là vì 10 phần mười tạo thành 1 đơn vị, cũng như 10 đơn vị tạo thành 1 chục.

::: proposition prop:dadd-whole-numbers (Tổng các số thập phân là tổng các số tự nhiên)
Khi hai số thập phân có cùng số chữ số sau dấu thập phân, tổng của chúng có các chữ số của tổng hai số tự nhiên mà ta được khi bỏ các dấu thập phân đi. Dấu thập phân của tổng có cùng số chữ số đứng sau nó.
:::

::: proof (Vì sao lại như vậy)
Hãy lấy hai số có hai chữ số sau dấu thập phân, như 3.67 và 2.85. Theo phần trăm, chúng là $\frac{367}{100}$ và $\frac{285}{100}$. Theo @prop:dadd-same-place, tổng là $\frac{367 + 285}{100} = \frac{652}{100}$, tức là 6.52. Cách tính theo cột cộng 367 và 285 như các số tự nhiên, với cùng các lần nhớ. Các số có một chữ số hoặc ba chữ số sau dấu thập phân làm theo cùng cách, với phần mười hoặc phần nghìn.
:::

Vậy các lần nhớ không cần quy tắc mới nào. Hãy điền chữ số 0 vào các hàng trống để cả hai số có cùng số chữ số sau dấu thập phân. Rồi cộng như với các số tự nhiên, và đặt dấu thập phân trở lại.

::: example ex:dadd-race (Hai lần chạy)
Ben chạy một vòng quanh đường chạy hết 58.75 giây. Rồi bạn ấy chạy lần thứ hai và hết 61.4 giây. Tất cả bạn ấy chạy trong bao lâu? Hãy viết $58.75 + 61.40$. Hàng phần trăm: $5 + 0 = 5$. Hàng phần mười: $7 + 4 = 11$. Viết 1 và nhớ 1. Hàng đơn vị: $1 + 8 + 1 = 10$. Viết 0 và nhớ 1. Hàng chục: $1 + 5 + 6 = 12$. Viết 12. Vậy tất cả Ben chạy trong 120.15 giây.
:::

::: pitfall pit:dadd-carry-lost (Phần nhớ qua dấu thập phân rất dễ quên)
Một số bạn đọc viết $3.67 + 2.85 = 5.52$. Các bạn ấy nhớ từ hàng phần trăm sang hàng phần mười, nhưng quên nhớ từ hàng phần mười sang hàng đơn vị, vì dấu thập phân nằm chắn giữa. Một phép ước lượng cho thấy lỗi. 3.67 gần 4 và 2.85 gần 3, vậy tổng phải gần 7. Tổng 5.52 quá nhỏ.
:::

::: check chk:dadd-carrying
1. Hãy tìm $0.58 + 0.34$. Vẽ một hình vuông một trăm ô.
2. Hãy tìm $4.76 + 3.48$ theo cột. Ghi ra các lần nhớ.
3. Hãy tìm $9.9 + 0.1$ và $0.99 + 0.01$.
:::
