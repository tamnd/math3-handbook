---
title: "Tóm tắt"
source: content/S8-patterns-rules-and-data/04-input-rule-output/summary.md
source_hash: "1dc0319c"
translator: agent
reviewed_by: ""
---

- Ở đầu chương, cỗ máy hộp các-tông của Ben biến 3 thành 7 và 10 thành 21. Quy tắc của nó là “$\times 2$, rồi $+ 1$”, hay $2n + 1$, và quy tắc này hợp với mọi cặp.
- Một cỗ máy số có một quy tắc. Đầu vào đi vào, và đầu ra đi ra. Cùng một đầu vào luôn cho cùng một đầu ra.
- Trong một cỗ máy có hai bước, đầu ra của bước thứ nhất đi vào bước thứ hai. Thứ tự của các bước là quan trọng.
- Một bảng đầu vào và đầu ra có các đầu vào ở hàng trên và các đầu ra của chúng ở ngay dưới.
- Để tìm quy tắc của một bảng, hãy đoán một quy tắc và thử nó trên mọi cặp. Khi đầu vào tăng 1 và đầu ra tăng $d$, quy tắc bắt đầu bằng “$\times d$” (@prop:iro-goes-up).
- Để cho một cỗ máy chạy ngược, hãy làm ngược từng bước, và làm ngược bước cuối cùng trước tiên (@prop:iro-undo).
