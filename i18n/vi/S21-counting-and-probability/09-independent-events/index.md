---
title: "Các biến cố độc lập"
source: content/S21-counting-and-probability/09-independent-events/index.md
source_hash: "8fd5964e"
translator: agent
reviewed_by: ""
---

Trong một lá thư tháng 7 năm 1654, Blaise Pascal kể với Pierre de Fermat về hai ván cược của tay cờ bạc Chevalier de Méré [@fermat1679, p. 181]. Ván cược thứ nhất là có ít nhất một mặt 6 trong 4 lần gieo một con xúc xắc. Ván cược thứ hai là có ít nhất một lần ra hai mặt 6 trong 24 lần gieo hai con xúc xắc. De Méré lập luận rằng hai ván cược phải tốt như nhau: một con xúc xắc có 6 mặt và hai con xúc xắc có 36 kết quả, và $4 : 6 = 24 : 36$. Nhưng ông biết rằng ván cược thứ nhất thắng nhiều hơn thua, còn ván cược thứ hai thua nhiều hơn thắng. Ai đúng, tỉ lệ thức hay những con xúc xắc?

::: figure fig:idp-opening {fig=s21-idp-opening width=0.9}
Xác suất có ít nhất một mặt 6 trong $n$ lần gieo một con xúc xắc, và có ít nhất một lần ra hai mặt 6 trong $n$ lần gieo hai con xúc xắc, với $n = 1$ đến 30. Đường thứ nhất vượt qua $\frac{1}{2}$ tại $n = 4$, với khoảng 0.518. Đường thứ hai vẫn dưới $\frac{1}{2}$ tại $n = 24$, với khoảng 0.491, và vượt qua nó tại $n = 25$.
:::

@fig:idp-opening cho câu trả lời: những con xúc xắc. Trong bốn lần gieo, xác suất có ít nhất một mặt 6 là khoảng 0.518. Trong 24 lần gieo hai con xúc xắc, xác suất ra hai mặt 6 chỉ khoảng 0.491. Để tìm các số này, ta nhân: xác suất không có mặt 6 nào trong bốn lần gieo là $\left(\frac{5}{6}\right)^4$. Tích này đúng vì mỗi lần gieo không phụ thuộc vào các lần gieo khác. Chương này làm cho ý tưởng đó trở nên chính xác. Nó được gọi là tính độc lập.

::: note {for=teachers}
@sec:idp-definition định nghĩa tính độc lập bằng quy tắc tích $P(A \cap B) = P(A) \cdot P(B)$, chỉ ra rằng nó có nghĩa là $P(A \mid B) = P(A)$, và kiểm tra nó trên xúc xắc, lá bài và bảng. @sec:idp-disjoint chứng minh rằng hai biến cố xung khắc có xác suất dương thì không bao giờ độc lập. Học sinh nhầm lẫn hai từ này nhiều hơn bất kỳ cặp từ nào khác trong tập sách, nên mục này đưa ra ví dụ của mỗi loại. @sec:idp-repeat định nghĩa các phép thử độc lập và giải bài toán của de Méré. @sec:idp-systems áp dụng quy tắc tích cho các máy mắc nối tiếp và song song. Các lỗi thường gặp là nhân xác suất của các biến cố không độc lập, và tin rằng một đồng xu “nhớ” chuỗi kết quả của nó.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. kiểm tra tính độc lập của hai biến cố bằng $P(A \cap B) = P(A) \cdot P(B)$, từ các số đếm, từ các xác suất hoặc từ một bảng;
2. giải thích tại sao tính độc lập có nghĩa là tin về một biến cố không thay đổi xác suất của biến cố kia;
3. chứng minh rằng các biến cố xung khắc có xác suất dương thì không độc lập, và đưa ra ví dụ của cả hai loại;
4. tìm xác suất cho các phép thử độc lập, chẳng hạn “ít nhất một lần thành công trong $n$ phép thử”;
5. tìm xác suất để một hệ gồm các bộ phận độc lập mắc nối tiếp hoặc song song hoạt động.

## Những gì bạn cần

Từ Chương 7, bạn cần các [[event-school|biến cố]], các biến cố [[mutually-exclusive-events|xung khắc]] và quy tắc của phần bù. Từ Chương 8, bạn cần [[conditional-probability-school|xác suất có điều kiện]] $P(A \mid B)$ và [[multiplication-rule-probability|công thức nhân xác suất]]. Từ S13, bạn cần ý tưởng về một [[trial]] và một [[streak]] các kết quả giống nhau.
