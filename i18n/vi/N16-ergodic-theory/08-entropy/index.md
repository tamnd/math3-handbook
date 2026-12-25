---
title: "Entropy và định lý Kolmogorov-Sinai"
source: content/N16-ergodic-theory/08-entropy/index.md
source_hash: "553aee67"
translator: agent
reviewed_by: ""
---

Một đồng xu cân đối cho hai kết quả, mỗi kết quả có xác suất $\frac12$. Một đồng xu cân đối có ba mặt cho ba kết quả, mỗi kết quả có xác suất $\frac13$. Hãy tung một trong hai đồng xu mãi mãi, theo cả hai chiều của thời gian. Ta được hai hệ bảo toàn độ đo. Có phải chúng là cùng một hệ, chỉ khác tên của các điểm? Tính ergodic, tính trộn và phổ cho cùng một câu trả lời với cả hai. Trong chương này mỗi hệ nhận thêm một con số, đó là entropy của hệ. Nó là lượng thông tin trung bình của một bước: ở đây là $\log 2$ và $\log 3$. Vậy hai hệ khác nhau.

Con số này còn cho biết nhiều hơn thế. Với một đồng xu không cân đối có các xác suất $0.9$ và $0.1$, hầu hết khối lượng nằm trên một phần nhỏ của các từ, như @fig:kse-opening cho thấy. Entropy là tốc độ tăng của số các từ này. Nó cũng là tốc độ tăng của thời gian mà một từ cần để quay lại. Với một ánh xạ của một khoảng, nó là trung bình của lôgarit của hệ số góc. Với một ánh xạ liên tục của một không gian compact, cận trên đúng của các entropy của các độ đo bất biến là entropy tôpô.

::: figure fig:kse-opening {fig=n16-kse-opening width=0.85}
Số các từ có độ dài $n$ mang $99$ phần trăm khối lượng, trên thang lôgarit, với hai đồng xu. Đường nét đứt có hệ số góc mà entropy của đồng xu thứ hai cho, là $0.469$ bit trên mỗi ký hiệu.
:::

## Mục tiêu

Sau chương này bạn có thể:

- tính toán với entropy và entropy có điều kiện của các phân hoạch;
- tìm một phân hoạch sinh của một hệ, và tính entropy của các phép dịch, các phép quay, các tự đẳng cấu của xuyến và các ánh xạ của khoảng;
- chứng minh định lý của Kolmogorov và Sinai và định lý của Shannon, McMillan và Breiman;
- ước lượng entropy từ một dãy dài, và nói được ước lượng ấy sai ở đâu;
- chứng minh nguyên lý biến phân, và tìm độ đo có entropy cực đại của một dịch con kiểu hữu hạn.

## Kiến thức cần có

Từ các chương trước bạn cần các hệ, các nhân tử và các phép dịch (@def:mps-system, @def:mps-factor, @def:mps-bernoulli, @def:mps-markov), mở rộng tự nhiên (@thm:mps-natural-extension), định lý Kac (@thm:prc-kac) và bổ đề Fekete (@lem:bkh-fekete). Bạn cũng cần định lý ergodic từng điểm (@thm:bkh-birkhoff) và tập $M(X, T)$ các độ đo bất biến (@prop:uqe-set). Từ P3 bạn cần các kỳ vọng có điều kiện (@thm:cexp-existence-l1, @thm:cexp-properties) và định lý hội tụ lên của Lévy (@thm:mconv-levy-upward). Mục 8.9 dùng entropy tôpô của N10 (@def:chao-entropy).

Trong chương này $\log$ là lôgarit tự nhiên, và $0 \log 0 = 0$. Một entropy tính bằng bit là entropy đó chia cho $\log 2$. Ánh xạ $T$ không cần khả nghịch, trừ khi ta nói rõ như vậy.
