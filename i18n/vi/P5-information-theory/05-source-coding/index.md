---
title: "Mã hóa nguồn không mất mát: bất đẳng thức Kraft, mã Huffman và mã số học"
source: content/P5-information-theory/05-source-coding/index.md
source_hash: "26a490f6"
translator: agent
reviewed_by: ""
---

Một cỗ máy gửi các chữ cái $a, b, c, d, e$ với các xác suất 0.4, 0.2, 0.2, 0.1 và 0.1. Ta lưu các chữ cái này dưới dạng bit, và phải đọc lại được từng chữ cái mà không có lỗi. Mỗi chữ cái cần bao nhiêu bit?

Một độ dài cố định cần 3 bit, vì chỉ có bốn từ gồm 2 bit. @fig:srcd-trees cho thấy hai mã dành các từ ngắn cho những chữ cái có xác suất lớn. Mã thứ nhất có các độ dài 2, 2, 2, 3, 3 và mã thứ hai có các độ dài 1, 2, 3, 4, 4. Hai mã trông khác nhau, nhưng cả hai đều tốn trung bình 2.2 bit cho mỗi chữ cái. Entropy là 2.12 bit.

::: figure fig:srcd-trees {fig=p5-srcd-trees panels=2 width=1.0}
Hai mã cho năm chữ cái có các xác suất 0.4, 0.2, 0.2, 0.1 và 0.1. Một cạnh đi sang trái viết chữ số 0, và một cạnh đi sang phải viết chữ số 1. Từ mã của một chữ cái là danh sách các chữ số trên đường đi từ gốc đến lá của chữ cái đó. Cả hai mã đều cần trung bình 2.2 bit cho mỗi chữ cái.
:::

Chương 4 cho phép một xác suất lỗi nhỏ và chỉ lưu các từ có xác suất lớn. Chương này không cho phép lỗi nào, và các từ mã có thể có độ dài khác nhau. Hai câu hỏi dẫn đường cho ta. Những danh sách độ dài nào là có thể, nếu văn bản phải đọc lại được? Và danh sách nào là tốt nhất cho một phân phối cho trước? Bất đẳng thức Kraft trả lời câu hỏi thứ nhất, và thuật toán Huffman trả lời câu hỏi thứ hai. Entropy là cận dưới cho mọi mã.

Phần cuối của chương mã hóa cả một văn bản cùng một lúc. Một mã số học cắt khoảng đơn vị thành các đoạn, mỗi văn bản một đoạn. Mã này tốn hơn entropy không quá 2 bit cho cả văn bản, chứ không phải cho mỗi chữ cái. Mục cuối cùng cho thấy cách làm việc này bằng các số nguyên 32 bit.

## Mục tiêu

Sau chương này bạn có thể:

- dùng các phần dư của các từ mã để kiểm tra xem một mã hữu hạn có đọc lại được hay không;
- dùng bất đẳng thức Kraft để quyết định những danh sách độ dài nào thuộc về một mã, và dựng mã đó;
- chứng minh rằng độ dài trung bình ít nhất bằng entropy, và rằng $\log(1/p(x))$ gần như là một cận dưới cho từng từ riêng lẻ;
- tìm chi phí của một phỏng đoán sai về phân phối;
- dựng một mã tối ưu bằng thuật toán Huffman với hai chữ số hoặc nhiều hơn, và chứng minh rằng mã đó tối ưu;
- mã hóa một văn bản thành một khoảng, và đọc lại văn bản đó;
- viết một bộ mã hóa số học bằng số nguyên, xử lý các số nhớ của nó, và chặn phần mất thêm của nó.

## Kiến thức cần có

Chương 1: @def:entr-law, @def:entr-entropy, @lem:entr-gibbs, @def:entr-conditional, @eq:entr-word, @thm:entr-chain-rule và @ex:entr-no-fewer. Chương 2: @def:mutu-divergence và @eq:mutu-cross, cho chi phí của một phân phối sai, và @lem:mutu-log-sum. Chương 4: @def:aepr-stationary, @thm:aepr-rate-exists và @thm:aepr-iid. P1: @thm:borel-cantelli-first, dùng một lần.

Như trước đây, $\log$ là lôgarit cơ số 2, và $H(X)$ được tính bằng bit. Các từ mã có các chữ số thuộc $\{0, 1, \ldots, D - 1\}$ với $D \ge 2$, và ta viết $H_D(X) = H(X)/\log D$ cho entropy cơ số $D$. Ta viết $\lceil t \rceil$ cho số nguyên nhỏ nhất lớn hơn hoặc bằng $t$, và $\lfloor t \rfloor$ cho số nguyên lớn nhất nhỏ hơn hoặc bằng $t$. Khoảng $[s, t)$ chứa $s$ và không chứa $t$.

Các chương trình nằm trong `examples/P5/coding/`.
