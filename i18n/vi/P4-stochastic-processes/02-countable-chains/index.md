---
title: Xích Markov trên không gian đếm được
source: content/P4-stochastic-processes/02-countable-chains/index.md
source_hash: "121f29d2"
translator: agent
reviewed_by: ""
---

Một bước ngẫu nhiên trên $\{0, 1, 2, \ldots\}$ bước lên với xác suất $0.4$ và bước xuống với xác suất $0.6$, và nó đứng yên tại $0$ khi không thể bước xuống. Qua $10^6$ bước từ $0$, hàm Go `Simulate` với hạt giống $3$ cho vị trí trung bình $1.980$. Chương này chứng minh rằng trung bình đó tiến đến $2$ với xác suất $1$, từ mọi điểm xuất phát. Bước ngẫu nhiên với xác suất bước lên $\frac12$ cũng quay lại $0$ hết lần này đến lần khác. Nhưng tỉ lệ thời gian nó ở tại $0$ lại tiến đến $0$.

P1, Chương 12 đã trả lời các câu hỏi như vậy cho các xích trên một tập hữu hạn. Ở đó mỗi xích tối giản có một phân phối dừng duy nhất, và các trung bình dọc theo quỹ đạo tiến đến các kỳ vọng theo phân phối đó. Trên một tập vô hạn, xích có thể trôi ra xa, hoặc có thể quay lại chậm đến mức không có phân phối dừng nào. Chương này phân loại các xích trên một tập đếm được thành tạm thời, hồi quy không và hồi quy dương. Công cụ duy nhất được dùng là các chuyến đi của xích từ một trạng thái. Các chuyến đi độc lập với nhau, nên luật mạnh số lớn áp dụng được cho chúng. Từ đó ta có phân phối dừng, định lý ergodic cho xích và, cùng với một phép ghép cặp, sự hội tụ của phân phối của $X_n$ (@fig:cmc-map).

::: figure fig:cmc-map {fig=p4-cmc-map width=1.0}
Toàn bộ chương trong một sơ đồ. Một xích tối giản trên một tập đếm được là tạm thời hoặc hồi quy, và một xích hồi quy là hồi quy không hoặc hồi quy dương. Một xích hồi quy dương có một phân phối dừng và tuân theo định lý ergodic. Nếu nó còn không tuần hoàn thì phân phối của $X_n$ hội tụ về phân phối dừng. Ghi chú ở mỗi ô nêu điều kiện hoặc công cụ dẫn đến ô đó.
:::

Các ví dụ Go nêu một hạt giống $s$ cho bộ sinh `rand.New(rand.NewPCG(s, 2026))` của Go. Các chương trình vẽ hình dùng bộ sinh của numpy, nên các mẫu của chúng khác với các mẫu của các ví dụ Go.

## Mục tiêu

Sau chương này, bạn có thể:

- khớp một xích hai trạng thái với dữ liệu hằng ngày, và dự đoán tỉ lệ dài hạn của các ngày mưa cùng độ dài trung bình của một đợt khô;
- dùng các thời điểm chạm, các thời điểm quay lại đầu tiên và tính Markov mạnh trên một tập đếm được;
- cắt một quỹ đạo thành các chuyến đi của nó từ một trạng thái, và dùng tính độc lập của chúng;
- tìm các độ đo bất biến của một xích, và từ đó quyết định xem xích có hồi quy dương hay không;
- chứng minh định lý ergodic cho xích, và dùng nó để ước lượng các kỳ vọng bằng mô phỏng;
- chứng minh bằng ghép cặp rằng phân phối của một xích hồi quy dương không tuần hoàn hội tụ, và mô tả trường hợp tuần hoàn.

## Kiến thức cần có

Từ P1 bạn cần Chương 12: [[irreducible-chain|xích tối giản]], [[period|chu kỳ]] của một trạng thái, các [[recurrent-state|trạng thái hồi quy]] và [[transient-state|trạng thái tạm thời]], tính [[positive-recurrent-state|hồi quy dương]]. Chương này cũng dùng [[stationary-distribution|phân phối dừng]], [[total-variation-distance|khoảng cách biến phân toàn phần]] và [[coupling|ghép cặp]] của P1. Từ P3 bạn cần [[kolmogorov-strong-law|luật mạnh Kolmogorov]] cùng dạng của nó cho kỳ vọng vô hạn (Chương 4), [[stopping-time|thời điểm dừng]] (Chương 10), và [[canonical-markov-chain|xích chính tắc]] cùng [[strong-markov-property|tính Markov mạnh]] (Chương 12). @thm:kext-ionescu-tulcea dựng phân phối của một xích từ thời điểm $0$ trên không gian quỹ đạo, cho một không gian trạng thái Ba Lan. Ở đây P3, Chương 12 là đủ, vì không gian trạng thái đếm được.
