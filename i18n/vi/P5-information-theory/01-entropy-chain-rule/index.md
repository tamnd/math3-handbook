---
title: "Entropy và quy tắc dây chuyền"
source: content/P5-information-theory/01-entropy-chain-rule/index.md
source_hash: "66a03f76"
translator: agent
reviewed_by: ""
---

Một cuộc đua ngựa vừa kết thúc, và bạn không có mặt. Một người bạn biết con ngựa thắng cuộc, và trả lời các câu hỏi của bạn bằng có hoặc không. Bạn cần bao nhiêu câu hỏi? Với tám con ngựa, ba câu hỏi luôn là đủ: mỗi câu trả lời có thể cắt danh sách các ứng viên đi một nửa. Nhưng giả sử một con ngựa thắng một nửa số cuộc đua, và bốn con khác hầu như không bao giờ thắng. Khi đó bạn nên hỏi về con ngựa được đánh giá cao nhất trước. @fig:entr-questions cho thấy một thứ tự tốt của các câu hỏi. Thứ tự này cần trung bình hai câu hỏi, và không thứ tự nào cần ít hơn.

::: figure fig:entr-questions {fig=p5-entr-questions width=1}
Các câu hỏi cho tám con ngựa với các xác suất $\frac12$, $\frac14$, $\frac18$, $\frac1{16}$ và bốn lần $\frac1{64}$. Mỗi nút tròn là một câu hỏi, và mỗi hộp là một con ngựa với xác suất của nó. Con ngựa được đánh giá cao nhất được tìm ra sau một câu hỏi, còn một con ngựa ít cơ hội thì sau sáu câu.
:::

Số hai chỉ phụ thuộc vào các xác suất của cuộc đua, và không phụ thuộc vào điều gì khác. Năm 1948 Claude Shannon đưa ra một công thức cho con số như vậy với mỗi danh sách xác suất, và gọi con số đó là entropy [@shannon1948]. Chương này định nghĩa entropy của một biến ngẫu nhiên, và chứng minh một vài quy tắc mà mọi chương sau đều dùng. Quy tắc trung tâm là quy tắc dây chuyền: độ bất định về một cặp bằng độ bất định về phần thứ nhất, cộng với trung bình của độ bất định về phần thứ hai khi bạn đã biết phần thứ nhất.

Sau đó chương quay sang chính công thức này. Shannon tìm ra một danh sách ngắn các đòi hỏi tự nhiên mà chỉ công thức này thỏa mãn, sai khác cách chọn đơn vị. Mục cuối cùng thử công thức trong một thí nghiệm. Ta tạo ra một chữ cái ngẫu nhiên có các xác suất cho trước từ các lần tung một đồng xu cân đối, với chi phí ít nhất có thể. Số lần tung trung bình ít nhất là bằng entropy, và với phương pháp tốt nhất, số trung bình này nhỏ hơn entropy cộng 2.

## Mục tiêu

Sau chương này bạn có thể:

- tính entropy của một phân phối hữu hạn, của một bảng đồng thời và của các phân phối đơn giản trên các số nguyên;
- chứng minh bất đẳng thức Gibbs, và từ đó suy ra các cận $0 \le H(X) \le \log |\mathcal{X}|$ cùng các trường hợp xảy ra dấu bằng;
- dùng quy tắc dây chuyền cho các cặp, cho $n$ biến và cho trường hợp có điều kiện;
- chứng minh rằng việc lấy điều kiện không thể làm tăng entropy, và giải thích vì sao một quan sát riêng lẻ vẫn có thể làm bạn kém chắc chắn hơn;
- phát biểu bốn điều kiện của định lý Shannon, và chứng minh rằng chúng xác định công thức sai khác một nhân tử;
- chặn entropy của một hỗn hợp từ cả hai phía;
- dựng cây tung đồng xu tốt nhất cho một phân phối cho trước, và tính số lần tung trung bình của cây đó.

## Kiến thức cần có

Từ P1 bạn cần các biến ngẫu nhiên rời rạc cùng các phân phối đồng thời và phân phối có điều kiện của chúng (@def:rv-discrete, @def:jd-joint-pmf, @def:conditional-pmf), tính độc lập (@def:independent-random-variables) và trung bình của một hàm của một biến (@thm:lotus). Từ N1 bạn cần lôgarit (@prop:log-rules), chuỗi có các số hạng không âm (@prop:ser-nonneg-bounded, @thm:comparison-test) và các hàm liên tục. Mọi lôgarit đều có cơ số 2, trừ những chỗ ta viết $\ln$. Các chương trình của chương nằm trong `examples/P5/entropy/`.
