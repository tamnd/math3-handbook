---
title: "Làm ngược lại: phương trình một bước và hai bước"
source: content/S11-expressions-and-equations/06-undo-it/index.md
source_hash: "a2a08e3a"
translator: agent
reviewed_by: ""
---

Một người bạn nói: “Mình nghĩ một số. Mình nhân đôi nó rồi trừ đi 3, được 11. Số của mình là số nào?” Bạn có thể đoán rồi thử, nhưng có một cách nhanh hơn. Bạn của bạn đã làm hai bước với số đó. Nếu bạn làm ngược lại các bước, bắt đầu từ 11 và đi lùi, bạn sẽ đến được số ban đầu. @fig:und-opening cho thấy hai hàng: các bước đi tới, và các bước làm ngược lại chúng.

::: figure fig:und-opening {fig=s11-und-opening width=0.6}
(a) Đi tới, số bí mật đi qua “nhân 2” và “trừ 3” rồi ra 11. (b) Đi lùi, 11 đi qua “cộng 3” và “chia cho 2” theo thứ tự ngược lại rồi ra 7. (c) Cùng công việc đó viết trên một dòng. Thử lại: $2 \cdot 7 - 3 = 11$.
:::

Trong chương này, bạn học cách làm ngược lại các bước của một phương trình theo một kế hoạch. Mỗi bước bạn làm với cả hai vế đều giữ nguyên các nghiệm của phương trình, nên dòng cuối cùng cho nghiệm của phương trình ban đầu.

::: note {for=teachers}
Chương này giải các phương trình dạng $x + a = b$, $ax = b$ và $ax + b = c$ bằng phép toán ngược. Cỗ máy cho thấy thứ tự các bước, mô hình thanh cho thấy các phần, còn cân đĩa cho thấy vì sao mỗi bước phải làm với cả hai vế. Hãy chú ý ba lỗi thường gặp. Người học làm ngược các bước sai thứ tự, chẳng hạn chia trước khi trừ trong $3x + 5 = 20$. Người học chỉ làm một bước với một vế. Người học chỉ chia một hạng tử, như biến $3x + 6 = 12$ thành $x + 6 = 4$. Hãy yêu cầu người học thử lại mỗi đáp số trong phương trình ban đầu. Wu [@wu2020] giải thích vì sao mỗi bước của lời giải phải cho một phương trình tương đương.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- gọi tên phép toán ngược của mỗi phép tính trong bốn phép tính, và giải thích vì sao ta không bao giờ chia cho 0;
- giải các phương trình một bước như $x + 7 = 12$ và $4x = 28$;
- giải các phương trình hai bước như $3x + 5 = 20$ bằng cách làm ngược các bước theo thứ tự ngược lại;
- viết các bước của lời giải thành một cột, ghi rõ phép tính làm với cả hai vế;
- thử lại đáp số bằng cách thay số đó vào phương trình ban đầu.

## Trước khi bắt đầu

Bạn cần biết [[equation|phương trình]], [[unknown|ẩn]] và [[solution|nghiệm]] từ Chương 5. Bạn cũng cần định lý đã chứng minh ở đó. Cộng cùng một số vào hai vế của một phương trình, hoặc nhân hai vế với cùng một số khác 0. Khi đó bạn được [[equivalent-equations]], có cùng [[solution-set]]. Bạn cũng cần biết [[substitution|thay số]] vào một [[expression]] và tính giá trị của nó.
