---
title: "Tiền sinh lời: lãi đơn"
source: content/S9-ratio-and-rate/08-simple-interest/index.md
source_hash: "6839e215"
translator: agent
reviewed_by: ""
---

Mai gửi 2000 vào một ngân hàng. Mỗi năm ngân hàng trả cho bạn ấy 5 % của 2000 vì đã dùng tiền của bạn ấy. 5 % của 2000 là 100. Vậy sau một năm bạn ấy có 2100, sau hai năm có 2200, và cứ thế. @fig:sint-opening cho thấy tiền của bạn ấy qua từng năm.

::: figure fig:sint-opening {fig=s9-sint-opening width=1}
2000 trong một ngân hàng với 5 % một năm. Mỗi năm ngân hàng cộng thêm 5 % của 2000, tức là 100. Các cột tăng cùng một bước mỗi năm: 2000, 2100, 2200, 2300, 2400. Phần màu xám được cắt ngắn, để các khối 100 hiện rõ.
:::

Đây là cách tiền tăng lên trong một ngân hàng, và cách một khoản nợ tăng lên khi bạn vay. Số tiền bạn gửi vào hay vay là một tổng thể, và mỗi năm có một [[percent|phần trăm]] của nó được trả. Chương này dùng các công cụ của Chương 6 và Chương 7: phần trăm của một đại lượng, [[multiplier|hệ số nhân]] và các thay đổi liên tiếp. Mọi số tiền trong chương này đều là số tự nhiên. Các ngân hàng thật còn làm việc với các phần của đồng tiền nhỏ nhất, và họ làm tròn.

::: note {for=teachers}
Lãi đơn là một cách dùng trực tiếp phần trăm của một đại lượng, tiếp theo là một phép nhân với thời gian. Công thức $I = P \times \tfrac{r}{100} \times t$ nên được xây dựng trong hai bước, tiền lãi cho một năm rồi cho $t$ năm, trước khi được viết bằng chữ cái. Thời gian phải tính bằng năm khi lãi suất là lãi suất cho mỗi năm; một thời gian tính bằng tháng là một phân số của một năm. Mục 5 trình bày lãi kép như một chuỗi các phần trăm thay đổi bằng nhau, nên nó dùng các hệ số nhân của Chương 7. Học sinh thường nghĩ rằng tiền lãi chỉ là một khoản phí khi vay; gửi tiết kiệm và vay là cùng một phép tính nhìn từ hai phía. Wu [@wu2016] bàn về lãi suất như các phần trăm cho giáo viên.
:::

## Mục tiêu

Sau chương này bạn có thể:

- gọi tên tiền gốc, tiền lãi và lãi suất của một khoản vay hay một khoản tiết kiệm;
- tìm lãi đơn của một số tiền trong một số năm hay một số tháng;
- tìm [[rate|lãi suất]], thời gian hay tiền gốc khi bạn biết các số còn lại;
- biểu diễn lãi đơn trên một đồ thị, và nói vì sao tổng số tiền không tỉ lệ thuận với thời gian;
- tìm lãi kép qua từng năm bằng một hệ số nhân, và so sánh nó với lãi đơn.

## Trước khi bắt đầu

Bạn cần phần trăm của một đại lượng (@prop:pct-of), tổng thể từ một phần (@prop:pct-whole) và hệ số nhân của một lần tăng (@prop:pch-increase). Bạn cũng cần nhân và chia các số tự nhiên và số thập phân (S6).
