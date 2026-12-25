---
title: "Hai mươi câu hỏi"
source: content/P5-information-theory/01-entropy-chain-rule/01-entr-opening.md
source_hash: "b102f76d"
translator: agent
reviewed_by: ""
---

Tám con ngựa chạy một cuộc đua. Xác suất thắng của chúng là
$$ \frac12 , \quad \frac14 , \quad \frac18 , \quad \frac1{16} , \quad \frac1{64} , \quad \frac1{64} , \quad \frac1{64} , \quad \frac1{64} . $$
Các số này có tổng bằng 1. Bạn của bạn biết con ngựa thắng cuộc và trả lời có hoặc không. Bạn muốn tìm ra con ngựa thắng cuộc bằng ít câu hỏi.

## Hai phương pháp

**Phương pháp A.** Đánh số các con ngựa từ 1 đến 8, và hỏi “số của con ngựa thắng cuộc có nhỏ hơn hoặc bằng 4 không?” Câu trả lời để lại bốn con ngựa. Câu hỏi thứ hai để lại hai con, và câu hỏi thứ ba để lại một con. Vậy ba câu hỏi luôn là đủ, dù các xác suất là bao nhiêu.

**Phương pháp B.** Hỏi về ngựa 1, rồi về ngựa 2, ngựa 3 và ngựa 4, cho đến khi có một câu trả lời là có. Nếu cả bốn câu trả lời đều là không, thì một trong bốn con ngựa ít cơ hội đã thắng, và hai câu hỏi nữa sẽ tìm ra nó. Đây là cây của @fig:entr-questions.

Phương pháp B cần 6 câu hỏi cho một con ngựa ít cơ hội, gấp đôi phương pháp A. Nhưng các con ngựa ít cơ hội hiếm khi thắng. Bảng sau cho số câu hỏi với mỗi con ngựa thắng cuộc.

| Ngựa thắng cuộc | 1 | 2 | 3 | 4 | mỗi con từ 5 đến 8 |
| --- | --- | --- | --- | --- | --- |
| Xác suất | 1/2 | 1/4 | 1/8 | 1/16 | 1/64 |
| Số câu hỏi | 1 | 2 | 3 | 4 | 6 |

Số câu hỏi trung bình là
$$ \frac12 \cdot 1 + \frac14 \cdot 2 + \frac18 \cdot 3 + \frac1{16} \cdot 4 + 4 \cdot \frac1{64} \cdot 6 = \frac12 + \frac12 + \frac38 + \frac14 + \frac38 = 2 . $$
Qua nhiều cuộc đua, phương pháp B tiết kiệm được một phần ba số câu hỏi.

## Số 2 có gì đặc biệt?

Hãy xem lại bảng. Một con ngựa có xác suất $\frac12$ cần một câu hỏi, một con ngựa có xác suất $\frac14$ cần hai câu, và một con ngựa có xác suất $\frac1{64} = 2^{-6}$ cần sáu câu. Trong mỗi trường hợp, một con ngựa có xác suất $p$ cần $\log(1/p)$ câu hỏi, với lôgarit cơ số 2. Vậy số câu hỏi trung bình là
$$ \sum_{x} p(x) \log \frac1{p(x)} , $$
trong đó tổng lấy theo các con ngựa. Đây là công thức mà Shannon gọi là entropy. Công thức này có nghĩa với mỗi danh sách xác suất, kể cả khi các số $\log(1/p(x))$ không nguyên.

Phương pháp B có thêm một tính chất nữa. Ở mỗi câu hỏi, hai câu trả lời có xác suất bằng nhau. Chẳng hạn, sau câu trả lời không đầu tiên, ngựa 2 có xác suất $\frac14$ trong tổng còn lại là $\frac12$. Vậy mỗi câu trả lời giống như một lần tung đồng xu cân đối, và không câu trả lời nào có thể đoán trước. Điều này gợi ý rằng không câu hỏi nào bị lãng phí, nhưng nó chưa chứng minh được gì. Trong @ex:entr-no-fewer ta chứng minh rằng số câu hỏi trung bình ít nhất là bằng tổng ở trên, với mỗi phương pháp và với mỗi danh sách xác suất. Với tám con ngựa có xác suất bằng nhau, tổng này là $\log 8 = 3$, và phương pháp A đạt tới giá trị này.

Phương pháp B còn có một cách hiểu thứ hai, dẫn tới mục cuối của chương này. Hãy để một đồng xu cân đối đưa ra các câu trả lời. Khi đó cây câu hỏi chọn một con ngựa, và nó chọn mỗi con ngựa với đúng xác suất của con ngựa ấy trong cuộc đua. Số lần tung trung bình là 2. Vậy số 2 đo hai điều: chi phí để tìm ra con ngựa thắng cuộc, và chi phí để tạo ra một con ngựa thắng cuộc.

::: check chk:entr-opening
1. Bốn con ngựa ít cơ hội không bao giờ chạy, và các xác suất còn lại là $\frac12$, $\frac14$, $\frac18$, $\frac18$. Số câu hỏi trung bình của phương pháp tốt nhất mà bạn tìm được là bao nhiêu, và giá trị của tổng là bao nhiêu?
2. Phương pháp A cần trung bình bao nhiêu câu hỏi cho tám con ngựa của mục này, và vì sao nó lãng phí một phần số câu hỏi?
3. Bạn hỏi trước tiên “đó có phải là một trong các con ngựa từ 5 đến 8 không?” Vì sao đây là một câu hỏi đầu tiên không tốt?
:::
