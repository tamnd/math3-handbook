---
title: "Ước lượng trước, rồi tính"
source: content/S4-big-numbers/11-estimate-then-compute/index.md
source_hash: "f8f22106"
translator: agent
reviewed_by: ""
---

Hội trường của trường có 38 hàng ghế, mỗi hàng có 24 ghế. Cả lớp muốn biết có bao nhiêu ghế. Hãy nhìn @fig:est4-opening.

::: figure fig:est4-opening {fig=s4-est4-opening width=0.95}
Hội trường có 38 hàng, mỗi hàng 24 ghế. Ben nhân $38 \times 24$ trên giấy và được 912. Lan dùng máy tính, và máy tính hiện 9120. Ai đúng?
:::

Ben nhân $38 \times 24$ trên giấy và được 912. Lan dùng máy tính, và máy tính hiện 9120. “Máy tính lúc nào cũng đúng,” Lan nói. Ben không chắc. Bạn ấy đã làm từng bước rất cẩn thận.

Kim không nhân gì cả. Bạn ấy nói: “38 gần 40, và 24 gần 20. $40 \times 20 = 800$. Vậy hội trường có khoảng 800 ghế, chứ không phải khoảng 9000.” Kim chưa tìm ra đáp án, nhưng bạn ấy đã tìm ra đáp án nào có thể đúng. Lan nhìn lại máy tính. Bạn ấy đã gõ 380 chứ không phải 38.

Trong chương này bạn ước lượng trước rồi mới tính. Phép ước lượng cho bạn biết đáp án lớn khoảng bao nhiêu. Khi đó bạn thấy được một đáp án sai trước khi dùng nó.

## Mục tiêu

Trong chương này bạn học cách:

- ước lượng một tổng hoặc một hiệu của các số lớn bằng cách làm tròn;
- tìm hai tích của các số tròn chục mà một tích nằm giữa;
- ước lượng một thương, và nói thương có bao nhiêu chữ số;
- dùng một ước lượng để tìm lỗi trong một phép tính viết hoặc trên máy tính;
- làm tròn lên hoặc làm tròn xuống để biết có đủ hay không.

## Trước khi bắt đầu

Bạn biết làm tròn đến số tròn chục gần nhất và số tròn trăm gần nhất, và bạn biết kiểm tra một đáp án bằng một ước lượng (S2, Chương 7). Bạn biết làm tròn các số lớn đến số tròn nghìn gần nhất (Chương 3). Bạn biết nhân các số như $30 \times 400$ (Chương 4), và bạn biết nhân, chia các số lớn trên giấy (Chương 5 và Chương 6).

::: note {for=parents}
Một ước lượng là một đáp án nhanh, gần với đáp án chính xác. Trẻ thường xem nó là một đáp án thứ hai, kém hơn. Chương này giới thiệu nó như một phép kiểm tra làm trước. Trước khi con bạn tính $38 \times 24$, hãy hỏi “khoảng bao nhiêu?”. Đáp án “khoảng 800” chỉ mất vài giây, và nó cho thấy ngay rằng 9120 và 91 đều sai. Chương này cũng chỉ ra khi nào một ước lượng chắc chắn quá lớn hoặc quá nhỏ, và đó là điều bạn cần để biết có đủ tiền hay đủ ghế không. Khi con bạn đưa bạn xem một đáp án, hãy hỏi “có khoảng đúng không?” trước khi hỏi “có đúng không?”.
:::
