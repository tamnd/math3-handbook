---
title: "Chi phí, doanh thu và điểm hòa vốn"
source: content/S14-linear-functions/10-cheaper-plan/03-mdl-profit.md
source_hash: "8b64c079"
translator: agent
reviewed_by: ""
---

Hoa làm vòng tay để bán ở hội chợ của trường. Dụng cụ và hạt cườm để bắt đầu tốn 120. Dây và hạt cườm cho mỗi vòng tay tốn thêm 3, và bạn ấy bán mỗi vòng tay với giá 8. Bạn ấy phải bán bao nhiêu vòng tay thì mới bắt đầu có lãi?

## Chi phí và doanh thu

Với $n$ vòng tay, chi phí của bạn ấy là $C = 3n + 120$, và doanh thu là $R = 8n$. Cả hai đều là mô hình tuyến tính. Chi phí có phần cố định 120 và tỉ suất 3. Doanh thu có giá trị ban đầu 0 và tỉ suất 8. Bạn ấy bị lỗ khi chi phí lớn hơn doanh thu, và có lãi khi doanh thu lớn hơn.

::: definition def:mdl-break-even (Điểm hòa vốn) {lean="none: the school name for the common point of the graph of a cost model and the graph of an income model"}
**Điểm hòa vốn** của một mô hình chi phí và một mô hình doanh thu là điểm mà các đường thẳng của chúng cắt nhau. Tọa độ thứ nhất của nó là số sản phẩm mà với nó doanh thu bằng chi phí, và tọa độ thứ hai của nó là số tiền đó.
:::

Vậy điểm hòa vốn là nghiệm của hệ $y = 3n + 120$, $y = 8n$, như trong Chương 6. Phương pháp thế, như trong Chương 7, cho $8n = 3n + 120$, nên $5n = 120$ và $n = 24$. Điểm hòa vốn là $(24, 192)$. @fig:mdl-profit cho thấy hai đường thẳng.

::: figure fig:mdl-profit {fig=s14-mdl-profit width=0.65}
Chi phí $C = 3n + 120$ và doanh thu $R = 8n$ với $n$ vòng tay. Chúng cắt nhau tại điểm hòa vốn $(24, 192)$. Bên trái, đường chi phí cao hơn, và khoảng cách giữa hai đường thẳng là tiền lỗ. Bên phải, đường doanh thu cao hơn, và khoảng cách đó là lợi nhuận.
:::

## Mô hình lợi nhuận

Lợi nhuận là doanh thu trừ chi phí. Với Hoa, nó là $P = 8n - (3n + 120) = 5n - 120$. Mỗi vòng tay mang lại nhiều hơn chi phí của nó $8 - 3 = 5$, và chi phí cố định 120 phải được bù lại trước.

::: proposition prop:mdl-profit (Số hòa vốn)
Một người bán có chi phí cố định $F$, chi phí $c$ cho mỗi sản phẩm và giá bán $p$ cho mỗi sản phẩm, với $p > c$. Khi đó lợi nhuận với $n$ sản phẩm là
$$P = (p - c)n - F.$$
Lợi nhuận bằng 0 với $n = \frac{F}{p - c}$, âm với ít sản phẩm hơn, và dương với nhiều sản phẩm hơn.
:::

::: proof
Doanh thu là $pn$ và chi phí là $cn + F$. Theo @prop:mdl-sum, lợi nhuận là $pn - (cn + F) = (p - c)n - F$. Lợi nhuận bằng 0 khi $(p - c)n = F$, tức là khi $n = \frac{F}{p - c}$, vì $p - c \neq 0$. Theo @thm:mdl-cheaper, với doanh thu là mô hình có tỉ suất lớn hơn $p$, doanh thu nhỏ hơn chi phí với ít sản phẩm hơn và lớn hơn chi phí với nhiều sản phẩm hơn.
:::

Số $p - c$ là số tiền mà mỗi sản phẩm góp thêm vào lợi nhuận. Vậy số hòa vốn là chi phí cố định chia cho số tiền này.

::: example ex:mdl-bracelets (Vòng tay của Hoa)
Ở đây $F = 120$, $c = 3$ và $p = 8$. Số hòa vốn là $\frac{120}{8 - 3} = 24$. Nếu Hoa bán 30 vòng tay, lợi nhuận của bạn ấy là $5 \times 30 - 120 = 30$. Nếu bạn ấy bán 20 vòng, lợi nhuận là $5 \times 20 - 120 = -20$, tức lỗ 20.
:::

::: example ex:mdl-no-profit (Một phản ví dụ: một giá bán quá thấp)
Bao bán vòng tay với cùng các chi phí như Hoa, nhưng với giá 3 mỗi chiếc. Mỗi vòng tay mang lại đúng bằng chi phí của nó, nên $p - c = 0$ và mệnh đề không áp dụng được. Lợi nhuận của bạn ấy là $3n - (3n + 120) = -120$ với mọi $n$. Đường doanh thu $y = 3n$ song song với đường chi phí, và chúng không bao giờ cắt nhau. Với một giá bán dưới 3, tiền lỗ còn tăng thêm với mỗi vòng tay. Không có điểm hòa vốn.
:::

## Số sản phẩm nguyên

Số hòa vốn thường không phải là một số tự nhiên. Một người bán không thể bán một phần của một sản phẩm, nên câu trả lời là số tự nhiên tiếp theo.

::: example ex:mdl-juice (Nước quả ở hội chợ)
Một lớp bán các cốc nước quả. Bàn và bình tốn 100, nước quả cho mỗi cốc tốn 2, và mỗi cốc bán với giá 5. Lớp phải bán bao nhiêu cốc thì mới có lãi?

Bước 1. Lợi nhuận với $n$ cốc là $P = (5 - 2)n - 100 = 3n - 100$.

Bước 2. Lợi nhuận bằng 0 với $n = \frac{100}{3} = 33\tfrac{1}{3}$.

Bước 3. Số cốc là một số tự nhiên. Với $n = 33$, lợi nhuận là $99 - 100 = -1$, tức lỗ. Với $n = 34$, nó là $102 - 100 = 2$.

Vậy lớp cần bán ít nhất 34 cốc.
:::

::: pitfall pit:mdl-round (Làm tròn xuống)
Minh tìm được số hòa vốn $33\tfrac{1}{3}$ và trả lời 33 cốc. Nhưng với 33 cốc, lớp vẫn lỗ 1. Khi số hòa vốn không phải là số tự nhiên, hãy làm tròn lên: lợi nhuận chỉ dương sau số hòa vốn. Hãy kiểm tra câu trả lời và số tự nhiên ngay trước nó.
:::

::: check chk:mdl-profit
1. Một cửa hàng có chi phí cố định 200. Mỗi sản phẩm tốn của cửa hàng 6, và cửa hàng bán mỗi sản phẩm với giá 10. Hãy tìm điểm hòa vốn.
2. Hãy viết mô hình lợi nhuận của cửa hàng ở Câu 1, và tìm lợi nhuận với 80 sản phẩm.
3. Một người bán có chi phí cố định 50, chi phí 4 cho mỗi sản phẩm, và giá bán 7. Người bán phải bán bao nhiêu sản phẩm thì mới có lãi?
4. Thuê một nhà hát tốn 3000. Mỗi vé bán với giá 15, và không có chi phí nào khác. Nhà hát có 150 ghế. Buổi hòa nhạc có thể hòa vốn không? Hãy giải thích.
:::
