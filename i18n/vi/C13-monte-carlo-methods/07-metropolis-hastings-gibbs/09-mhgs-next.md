---
title: "Tiếp theo là gì"
source: content/C13-monte-carlo-methods/07-metropolis-hastings-gibbs/09-mhgs-next.md
source_hash: "0de58ac8"
translator: agent
reviewed_by: ""
---

Chương này đã dựng các xích giữ bất biến một phân phối $\pi$ cho trước. Hạch Metropolis-Hastings khả nghịch với mọi đề xuất (@thm:mhgs-detailed-balance). Các bộ lấy mẫu Gibbs, bổ sung dữ liệu và các bộ lấy mẫu lát cắt là các hợp thành hoặc các hỗn hợp của các hạch khả nghịch có phân phối bất biến $\pi$. Với một xích Metropolis-Hastings $\pi$-tối giản và không tuần hoàn, @sec:mhgs-proposals đã kết hợp định lý của Tierney với @thm:gssc-orey để được $P^n(x, \cdot) \to \pi$ theo biến phân toàn phần với mọi $x$.

Các kết quả này nói rằng xích là đúng, chứ không nói khi nào thì dừng nó. Hai bộ lấy mẫu độc lập của @sec:mhgs-proposals đều hội tụ, nhưng qua $5000$ bước chỉ một trong hai cho một ước lượng tốt.

::: figure fig:mhgs-trace {fig=c13-mhgs-trace width=0.95 panels=2}
$5000$ bước đầu tiên của hai bộ lấy mẫu độc lập cho $\pi(x) = x e^{-x}$ từ $x = 1$, với các đề xuất mũ có cường độ $\beta = 1/2$ (a) và $\beta = 2$ (b). Đường nét đứt là kỳ vọng $2$ của $\pi$. Quỹ đạo (a) di chuyển ở khoảng ba bước trong bốn bước. Quỹ đạo (b) có những đoạn phẳng dài, nơi nó ngồi yên tại một điểm ở đuôi.
:::

Còn lại ba câu hỏi, và Chương 8 trả lời chúng cho các xích trên không gian tổng quát.

1. $P^n(x, \cdot)$ tiến tới $\pi$ nhanh đến đâu? Tính ergodic hình học đòi hỏi một tốc độ hình học, và các điều kiện trôi kiểu Foster-Lyapunov chứng minh nó. Với bộ lấy mẫu độc lập có $\beta = 1/2$, cận $q \ge (e/4) \pi$ và @exr:gssc-independence-doeblin cho ngay điều đó. Với $\beta = 2$, $q / \pi \to 0$ ở đuôi, và không có cận nào như vậy.
2. Các trung bình có thỏa mãn một định lý giới hạn trung tâm không, và với phương sai nào? Với các xích hữu hạn, @lem:mhgs-variance-formula đã cho phương sai. Trong trường hợp tổng quát, cần các mômen của thời điểm quay lại hoặc một điều kiện trôi.
3. Làm thế nào để ước lượng sai số từ một quỹ đạo? Phương pháp trung bình theo lô, như đã dùng trong chương này, cần định lý giới hạn trung tâm.

Sau Chương 8, Chương 9 dùng gradient của $\log \pi$ để dựng các đề xuất tốt hơn.

::: check chk:mhgs-next

1. Vì sao xích với $\beta = 2$ trong @fig:mhgs-trace hội tụ theo biến phân toàn phần, mặc dù các ước lượng của nó kém?
:::
