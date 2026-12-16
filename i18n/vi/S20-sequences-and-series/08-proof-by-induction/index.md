---
title: "Nguyên lý domino: chứng minh quy nạp"
source: content/S20-sequences-and-series/08-proof-by-induction/index.md
source_hash: "694b55ac"
translator: agent
reviewed_by: ""
---

Hãy dựng một hàng dài các quân domino trên bàn, đủ gần để mỗi quân khi đổ sẽ đập vào quân tiếp theo. Đẩy quân đầu tiên. Mọi quân domino có đổ hết không, kể cả trong một hàng không bao giờ kết thúc? Bạn không cần quan sát từng quân. Hai sự kiện là đủ: quân đầu tiên đổ, và mỗi quân đang đổ đều làm đổ quân đứng sau nó.

::: figure fig:dmn-opening {fig=s20-dmn-opening width=1}
Một hàng quân domino. Một cú đẩy làm quân đầu tiên đổ. Mỗi quân đổ đập vào quân tiếp theo, nên sự đổ lan dọc theo cả hàng.
:::

Ở các chương trước, ta đã tìm ra nhiều công thức từ một bảng: tổng các số lẻ, tổng của một cấp số nhân, các số hạng của một quy tắc. Một bảng kiểm tra một vài trường hợp, còn một công thức nói về mọi số tự nhiên. Chương này đưa ra một phương pháp kiểm tra tất cả các trường hợp đó bằng hai bước, như các quân domino trong @fig:dmn-opening. Phương pháp đó là chứng minh quy nạp.

::: note {for=teachers}
@sec:dmn-patterns cho thấy các quy luật đúng với 40 trường hợp hoặc với 5 trường hợp rồi sai, để học sinh cảm thấy cần một chứng minh. @sec:dmn-principle phát biểu nguyên lý, gọi tên bước cơ sở, bước quy nạp và giả thiết quy nạp, và đưa ra một khuôn mẫu cố định cho chứng minh viết. @sec:dmn-sums chứng minh các công thức tính tổng và một công thức cho một công thức truy hồi. @sec:dmn-divisibility chứng minh các tính chất chia hết và các bất đẳng thức, một số bắt đầu từ một số khác 1. @sec:dmn-pitfalls cho thấy các chứng minh sai và đưa ra một dạng mạnh hơn của nguyên lý. Các lỗi thường gặp là một bước quy nạp dùng mệnh đề cho $n + 1$ trước khi chứng minh nó, và việc quên bước cơ sở. Hãy yêu cầu học sinh viết “Giả sử” và “Ta phải chứng minh” trên hai dòng riêng ở mỗi bước.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. giải thích vì sao một bảng các trường hợp không chứng minh được một mệnh đề về mọi số tự nhiên;
2. phát biểu nguyên lý quy nạp và gọi tên hai bước của nó;
3. chứng minh các công thức tính tổng, các tính chất chia hết và các bất đẳng thức bằng quy nạp;
4. bắt đầu quy nạp tại một số khác 1 khi mệnh đề cần điều đó;
5. tìm ra lỗi trong một chứng minh quy nạp sai.

## Kiến thức cần có

Từ S11, bạn cần khái niệm [[counterexample|phản ví dụ]], và từ S16, thói quen viết chứng minh trong đó mỗi dòng có một lý do, như trong một chứng minh hai cột. Từ Chương 3, bạn cần tổng $1 + 2 + \dots + n = \frac{n(n + 1)}{2}$ của @thm:gau-sum, và từ Chương 5, tổng của một cấp số nhân của @thm:gsm-sum. Từ Chương 6, bạn cần [[sigma-notation]], và từ Chương 7, [[fibonacci-sequence]] và [[recursive-rule]] của nó. Từ S10, bạn cần [[factorization-into-primes|phân tích ra thừa số nguyên tố]] của một số tự nhiên.
