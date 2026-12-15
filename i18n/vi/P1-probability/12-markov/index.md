---
title: Xích Markov
source: content/P1-probability/12-markov/index.md
source_hash: "4ecfe779"
translator: agent
reviewed_by: ""
---

Một trò chơi trên bàn cờ di chuyển một quân cờ theo số chấm khi gieo một con xúc xắc. Ô tiếp theo phụ thuộc vào ô hiện tại và vào lần gieo, nhưng không phụ thuộc vào con đường đã đưa quân cờ đến đó. Trong một mô hình đơn giản, thời tiết, độ dài một hàng đợi, trang tiếp theo mà một người đọc web mở ra và vị trí của một hạt trong một chất khí đều có tính chất này. Một xích Markov là một dãy ngẫu nhiên trong đó tương lai chỉ phụ thuộc vào quá khứ thông qua trạng thái hiện tại. @fig:weather-chain cho thấy một xích cho thời tiết với ba trạng thái, và 60 ngày của nó.

::: figure fig:weather-chain {fig=p1-weather-chain width=1}
(a) Xích thời tiết của @ex:markov-weather. (b) 61 ngày $0, 1, \dots, 60$ của một đường đi bắt đầu từ một ngày nắng. Đường đi có 28 ngày nắng, 21 ngày nhiều mây và 12 ngày mưa. @sec:markov-ergodic cho thấy về lâu dài tỉ lệ các ngày là $\frac{21}{46}$, $\frac{13}{46}$ và $\frac{12}{46}$, tức là 27.8, 17.2 và 15.9 ngày trên 61 ngày.
:::

Chương 10 và Chương 11 đã nghiên cứu tổng của các biến độc lập. Một xích Markov là bước đơn giản nhất ra khỏi tính độc lập. Các bước của nó phụ thuộc nhau, nhưng sự phụ thuộc có trí nhớ ngắn, nên các luật số lớn vẫn đúng dưới một dạng mới. Một xích trên một tập hữu hạn là một ma trận các số, và phần lớn các câu hỏi về xích trở thành các tổng theo các đường đi trong một đồ thị có hướng có trọng số. Xích cũng có thể chạy trên một tập đếm được, chẳng hạn tập các số nguyên, và khi đó có những câu hỏi mới: một bước ngẫu nhiên có quay về điểm xuất phát không?

Chương này trả lời bốn câu hỏi về một xích. Sau $n$ bước nó ở đâu? Nó đến được những trạng thái nào, và một mục tiêu cho trước có xác suất bao nhiêu? Nó có quay về điểm xuất phát không, và điều đó mất bao lâu? Và sau một thời gian dài nó ở đâu? Câu hỏi cuối có câu trả lời đầy đủ cho một xích hữu hạn tối giản và không tuần hoàn. Phân phối của $X_n$ hội tụ đến một phân phối dừng duy nhất với tốc độ cấp số nhân, và tỉ lệ thời gian ở mỗi trạng thái hội tụ đến xác suất dừng của nó. Chứng minh sự hội tụ dùng phép ghép cặp, một ý tưởng của Wolfgang Doeblin từ năm 1938 [@doeblin1938]. Chương kết thúc với PageRank, phân phối dừng của một bước ngẫu nhiên trên web.

## Mục tiêu

Học xong chương này, bạn có thể:

- nhận ra một xích Markov, viết ma trận chuyển và vẽ đồ thị chuyển của nó, và mô phỏng nó bằng Go;
- tính phân phối sau $n$ bước bằng các phương trình Chapman-Kolmogorov, bằng các tổng hoặc bằng lũy thừa của ma trận;
- tìm các lớp liên thông, các lớp đóng và chu kỳ của mỗi trạng thái;
- tính xác suất chạm và thời gian chạm trung bình bằng phân tích bước đầu, và giải bài toán phá sản của con bạc;
- quyết định một trạng thái là hồi quy hay tạm thời, và chứng minh định lý Pólya về bước ngẫu nhiên trong một, hai và ba chiều;
- chứng minh rằng một xích hữu hạn tối giản có một phân phối dừng duy nhất, và tìm nó từ các phương trình cân bằng, từ cân bằng chi tiết hoặc bằng phép lặp lũy thừa;
- chứng minh định lý hội tụ bằng phép ghép cặp, đo khoảng cách bằng biến phân toàn phần, và dùng định lý ergodic để đọc các lần chạy dài của một xích.

## Kiến thức cần có

Từ Chương 1, bạn cần tính liên tục của xác suất (@thm:continuity-of-probability). Từ Chương 2, bạn cần xác suất có điều kiện và công thức xác suất toàn phần (@def:conditional-probability, @thm:total-probability). Từ Chương 4, bạn cần kỳ vọng, tính tuyến tính của nó và công thức đuôi cho kỳ vọng (@def:expectation-general, @thm:linearity-expectation, @prop:tail-formula). Từ Chương 5, bạn cần phân phối hình học và phân phối nhị thức (@def:geometric, @def:binomial). @sec:markov-ergodic dùng luật mạnh số lớn từ Chương 10 (@thm:strong-law).

Từ D1, bạn cần các hành trình và các đồ thị liên thông (@def:walk, @def:connected), bậc và bổ đề bắt tay (@def:degree, @thm:handshake), đồ thị hai phía (@def:bipartite-graph) và các hệ thức truy hồi tuyến tính với hệ số hằng (@def:linear-recurrence). Từ F1, bạn cần các quan hệ tương đương (@def:equivalence-relation) và định lý Bézout (@thm:bezout). Từ N1, bạn cần chuỗi hình học (@prop:ser-geometric) và công thức Stirling (@thm:stirling). Các ma trận từ A1 hữu ích trong một mục liên kết, nhưng chương này không cần đến chúng.
