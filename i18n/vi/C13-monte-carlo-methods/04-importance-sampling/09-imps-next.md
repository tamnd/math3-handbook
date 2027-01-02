---
title: "Tiếp theo là gì"
source: content/C13-monte-carlo-methods/04-importance-sampling/09-imps-next.md
source_hash: "b55895fc"
translator: agent
reviewed_by: ""
---

Mọi phương pháp của chương này đều cần một phân phối đề xuất $q$ mà ta có thể viết ra, lấy mẫu và tính giá trị. Trong một chiều, hoặc với một tổng của các bước độc lập, phép nghiêng hoặc một phép dịch cho một $q$ như vậy. Trong nhiều chiều, entropy tương đối $L$ của @sec:imps-sample-size tăng theo số chiều, và cỡ mẫu $e^L$ tăng theo hàm mũ. Với một phân phối hậu nghiệm có nhiều tham số, không có $q$ cố định nào đủ gần $\pi$.

Hai ý tưởng bỏ đi nhu cầu về một $q$ tốt duy nhất. Ý tưởng thứ nhất đi từ một phân phối dễ tới $\pi$ qua một dãy các phân phối, mỗi phân phối gần với phân phối tiếp theo. Lấy mẫu quan trọng di chuyển mẫu từng bước một, và phép lấy mẫu lại loại bỏ các điểm có trọng số nhỏ trước khi các trọng số suy biến. Cỡ mẫu hiệu dụng của @sec:imps-ess quyết định khi nào cần lấy mẫu lại. Đây là Monte Carlo tuần tự, chủ đề của Chương 10.

Ý tưởng thứ hai từ bỏ các lần rút độc lập. Một xích Markov với phân phối bất biến $\pi$ chỉ cần các tỉ số $\pi(y)/\pi(x)$, nên hằng số chuẩn hóa bị khử đi, như trong lấy mẫu quan trọng tự chuẩn hóa. Chương 6 xây dựng lý thuyết của các xích như vậy trên không gian trạng thái tổng quát, và Chương 7 dựng các xích đó.
