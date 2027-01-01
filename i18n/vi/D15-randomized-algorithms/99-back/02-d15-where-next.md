---
title: "Đi tiếp từ đây"
source: content/D15-randomized-algorithms/99-back/02-d15-where-next.md
source_hash: "baa3f6b3"
translator: agent
reviewed_by: ""
---

Bây giờ bạn có thể thiết kế một thuật toán mà trong đó đồng xu là ý tưởng chính, và bạn có thể chứng minh nó làm được gì. Bạn có thể chặn xác suất của một sai sót, thời gian chạy trung bình, và thời gian mà một xích Markov cần để quên điểm xuất phát của nó. Phần cuối của cuốn sách dùng các công cụ này để đếm các đối tượng quá nhiều để liệt kê. Một số cuốn sách khác đi tiếp từ đây. Vài cuốn trong số đó chưa có trong bộ sách này, và trang này nêu tên chúng bằng lời.

## D16 Giả ngẫu nhiên

Cuốn sách này dùng các bit ngẫu nhiên thoải mái. D16 hỏi một thuật toán cần ít bit ngẫu nhiên đến mức nào. Nó dựng các đồ thị giãn nở, mà trên đó một bước ngẫu nhiên ngắn hoạt động gần giống một dãy các điểm độc lập, và nó dựng các bộ trích ngẫu nhiên cùng các bộ sinh bit trông ngẫu nhiên đối với một lớp phép thử cho trước. Một mục đích là chạy các thuật toán với ít bộ nhớ mà không cần đồng xu. Bạn cần các Chương 1 đến 5 của cuốn sách này, nhất là các bước ngẫu nhiên của Chương 5 và tính độc lập giới hạn của Chương 3.

## D14 Độ phức tạp tính toán

Chương 1 đã định nghĩa các thuật toán Las Vegas và Monte Carlo, và Chương 4 đã kiểm tra các đồng nhất thức đa thức bằng các điểm ngẫu nhiên. D14 biến các từ này thành các lớp bài toán, RP, BPP và ZPP, và so sánh chúng với P và NP. Nó cũng nghiên cứu mối liên hệ giữa độ khó và tính ngẫu nhiên: một hàm khó tính cho các bit trông ngẫu nhiên, và Mục 4.8 của cuốn sách này đã phát biểu một định lý thuộc loại này. D14 cũng có lớp #P của các bài toán đếm. Bạn cần các Chương 1 và 4, và Chương 10 cho #P.

## P14 Thời gian trộn

Các Chương 9 đến 12 đã chặn các thời gian trộn bằng phép ghép cặp, bằng ghép cặp theo đường và bằng các đường chính tắc. P14 có lý thuyết đầy đủ: so sánh các dạng Dirichlet, các bất đẳng thức Sobolev lôgarit, hiện tượng ngưỡng, mô hình Ising ở nhiệt độ cao, và tính độc lập phổ. Các Mục 9.8 và 11.9 của cuốn sách này đã phát biểu một số kết quả của nó. Bạn cần các Chương 9 và 11.

## D22 Lý thuyết đồ thị phổ và đồ thị giãn nở

Chương 5 đã tính các thời gian chạm từ điện trở hiệu dụng của một mạng. D22 nghiên cứu các giá trị riêng của ma trận Laplace của một đồ thị. Nó lấy mẫu các cạnh của một đồ thị với các xác suất tính từ điện trở hiệu dụng của chúng, và được một đồ thị thưa có gần như cùng dạng toàn phương. Nó cũng giải nhanh các hệ phương trình tuyến tính với ma trận Laplace, và dựng các đồ thị Ramanujan. Bạn cần Chương 5, và các lát cắt nhỏ nhất của Chương 1 có ích như một trường hợp đầu tiên của việc lấy mẫu.

## D26 Độ phức tạp chi tiết

Chương 1 đã tìm một lát cắt nhỏ nhất trong thời gian $O(n^2 \log^3 n)$ với sai số nhỏ. D26 hỏi số mũ chính xác của thời gian chạy của các bài toán như vậy, và chứng minh các cận dưới từ một số ít giả thuyết. Nó cũng có các thuật toán tìm luồng cực đại trong thời gian gần tuyến tính. Bạn cần Chương 1 và Chương 4.

## D20 Mở rộng tuyến tính và số chiều của tập sắp thứ tự

Một thứ tự bộ phận có nhiều mở rộng tuyến tính. Brightwell và Winkler chứng minh năm 1991 rằng việc đếm chính xác chúng là #P-đầy đủ. Một xích Markov trên các mở rộng này trộn nhanh, và Chương 10 biến một xích như vậy thành một số đếm. D20 dùng điều này, cùng với hình học của các thứ tự. Bạn cần các Chương 9 và 10.

## C5 Phân tích dữ liệu và C26 Đại số tuyến tính số ngẫu nhiên

Chương 6 đã giữ một bản phác thảo nhỏ của một vectơ các tần số, và Chương 7 đã đưa các điểm vào một không gian ít chiều. C5 và C26 lấy bản phác thảo của các ma trận: chúng nhân một ma trận lớn với một ma trận ngẫu nhiên nhỏ, rồi giải các bài toán bình phương tối thiểu và tìm các xấp xỉ hạng thấp từ bản phác thảo. Bạn cần các Chương 6 và 7.

## Các sách khác

Năm cuốn sách bao quát phần lớn nội dung của cuốn này.

- R. Motwani và P. Raghavan, *Randomized Algorithms* (1995), là giáo trình đầu tiên của lĩnh vực. Sách có lát cắt nhỏ nhất, phép băm, dấu vân tay, bước ngẫu nhiên và đếm xấp xỉ.
- M. Mitzenmacher và E. Upfal, *Probability and Computing*, ấn bản thứ hai (2017), đi từ các cận Chernoff và bi trong hộp tới phép băm, luồng dữ liệu và xích Markov. Phần ghi chú của chúng tôi nêu những chỗ trong sách đó mà bạn gặp lại một kết quả.
- M. Jerrum, *Counting, Sampling and Integrating: Algorithms and Complexity* (2003), là một cuốn sách ngắn về con đường từ lấy mẫu đến đếm. Hãy đọc nó cùng với Phần IV.
- D. A. Levin và Y. Peres, *Markov Chains and Mixing Times*, ấn bản thứ hai (2017), là cuốn sách chuẩn về thời gian trộn. Hãy đọc nó cùng với Phần III.
- R. Lyons và Y. Peres, *Probability on Trees and Networks* (2016), trình bày các mạng điện, các cây khung đều và các bước ngẫu nhiên trên các đồ thị vô hạn. Hãy đọc nó sau Chương 5.

Trước khi đi tiếp, hãy lấy một đồ thị mà bạn thích, chẳng hạn $K_4$ hay chu trình $C_6$. Hãy viết trên một trang những gì mỗi chương nói về nó. Viết các lát cắt nhỏ nhất của nó, thời gian chạm và thời gian phủ của bước ngẫu nhiên trên nó, thời gian trộn của động lực học Glauber cho các cách tô màu của nó, và số cặp ghép của nó. Nếu một dòng còn trống, bạn biết cần đọc lại chương nào.
