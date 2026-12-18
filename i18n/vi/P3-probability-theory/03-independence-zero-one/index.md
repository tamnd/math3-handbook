---
title: Tính độc lập, độ đo tích và luật 0-1 Kolmogorov
source: content/P3-probability-theory/03-independence-zero-one/index.md
source_hash: "08492aaa"
translator: agent
reviewed_by: ""
---

Tung một đồng xu cân đối $n$ lần và gọi $L_n$ là chuỗi mặt ngửa liên tiếp dài nhất. Trong $64$ lần tung đầu tiên của dãy mà chương trình vẽ hình tạo ra với hạt giống $6$, chuỗi dài nhất có $5$ mặt ngửa, và trong $2^{14} = 16384$ lần tung đầu tiên nó có $13$ mặt ngửa. @fig:indep-opening vẽ mọi chuỗi liên tiếp của dãy này theo $\log_2 n$. Chuỗi dài nhất bám sát đường $\log_2 n$, và không chuỗi nào đến gần đường $2 \log_2 n$. Mỗi hạt giống mới cho một dãy khác nhưng cùng một bức tranh.

::: figure fig:indep-opening {fig=p3-indep-opening width=1.0 panels=2}
Các chuỗi mặt ngửa liên tiếp trong các lần tung cân đối với hạt giống $6$. (a) $64$ lần tung đầu tiên, trong đó một ô tô kín là một mặt ngửa, chuỗi dài nhất được đóng khung. (b) $2^{14}$ lần tung theo $\log_2 n$: mỗi chuỗi mặt ngửa kết thúc ở lần tung thứ $n$ là một chấm ở độ cao bằng độ dài của nó, và đường bậc thang là chuỗi dài nhất $L_n$. Đường liền là $\log_2 n$ và đường nét đứt là $2 \log_2 n$.
:::

Vậy tỉ số $L_n / \log_2 n$ dường như tiến tới $1$ với mỗi dãy. Đây là một khẳng định với xác suất $1$, và chương này chứng minh nó (@prop:indep-longest-run). Chứng minh dùng hai bổ đề Borel và Cantelli của P1. Bổ đề thứ hai cần tính độc lập, mà các biến cố “một chuỗi dài bắt đầu ở đây” chồng lên nhau, nên trước hết chương này làm chính xác khái niệm độc lập cho các σ-đại số và chứng minh một bổ đề thứ hai chỉ cần ít độc lập hơn.

Nhiều biến cố loại này có xác suất $0$ hoặc $1$ vì một lý do đơn giản. Chúng không thay đổi khi vài lần tung đầu tiên thay đổi. Luật 0-1 Kolmogorov nói rằng một biến cố đuôi như thế của một dãy độc lập có xác suất $0$ hoặc $1$. Luật Hewitt-Savage nói điều tương tự cho các biến cố không thay đổi khi ta hoán vị hữu hạn số hạng của một dãy độc lập cùng phân phối, chẳng hạn “bước ngẫu nhiên đi qua $0$ vô hạn lần”. Các luật này không cho biết giá trị nào trong hai giá trị là đúng, nhưng chúng đưa câu hỏi về dạng có hoặc không. Khi đó một cận, một bổ đề hay một mô phỏng thường quyết định được câu trả lời.

Chương này cũng xây dựng các công cụ nằm dưới những kết quả đó. Tính độc lập được kiểm tra trên một π-hệ, nhờ định lý π-λ của N6. Các khối rời nhau của một họ độc lập là độc lập. Phân phối đồng thời của các biến độc lập là một độ đo tích, nên định lý Fubini cho $\mathbb{E}[XY] = \mathbb{E}[X] \, \mathbb{E}[Y]$. Độc lập đôi một yếu hơn độc lập toàn phần, và nó đủ cho phương sai và cho các thuật toán khử ngẫu nhiên. Một gói Go tính từng ví dụ với các hạt giống cố định. Các chương trình vẽ hình dùng bộ sinh của Python, nên các dãy của chúng khác các dãy của các ví dụ Go.

## Mục tiêu

Sau chương này, bạn có thể:

- định nghĩa các σ-đại số độc lập, và kiểm tra tính độc lập trên một π-hệ các họ sinh;
- dùng bổ đề nhóm để chứng tỏ rằng các hàm của các khối rời nhau của một họ độc lập là độc lập;
- đồng nhất tính độc lập với một phân phối tích, và tính kỳ vọng của các tích bằng định lý Fubini;
- dựng $2^k - 1$ bit độc lập đôi một từ $k$ bit cân đối, và dùng chúng để khử ngẫu nhiên một thuật toán;
- chứng minh bổ đề thứ hai của Borel và Cantelli từ một cận cho phương sai, và chứng minh rằng chuỗi mặt ngửa liên tiếp dài nhất tăng như $\log_2 n$;
- nhận ra các biến cố đuôi và các biến cố khả hoán, và chứng minh các luật 0-1 của Kolmogorov và của Hewitt và Savage;
- dùng một luật 0-1 cùng một cận để tính bán kính của một chuỗi lũy thừa ngẫu nhiên và để quyết định khi nào một bước ngẫu nhiên quay lại vô hạn lần.

## Kiến thức cần có

Từ P1, bạn cần các biến cố và các biến ngẫu nhiên độc lập, và hai bổ đề Borel và Cantelli (Chương 2). Bạn cũng cần hiệp phương sai và phương sai của một tổng (Chương 7), bất đẳng thức Chebyshev (Chương 4), các luật số lớn (Chương 10), và bước ngẫu nhiên của Chương 12. Từ N6, bạn cần định lý π-λ (Chương 2) và các độ đo tích cùng các định lý Tonelli và Fubini (Chương 7). Từ Chương 1 và Chương 2, bạn cần σ-đại số của một biến ngẫu nhiên, tính duy nhất của một phân phối trên một π-hệ, các lần tung đồng xu xem như chữ số nhị phân và các định lý hội tụ.
