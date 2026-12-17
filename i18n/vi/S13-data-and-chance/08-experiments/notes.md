---
title: Ghi chú
source: content/S13-data-and-chance/08-experiments/notes.md
source_hash: "c197c200"
translator: agent
reviewed_by: ""
---

## Lịch sử

Jacob Bernoulli, một nhà toán học người Thụy Sĩ, đã nghiên cứu câu hỏi của chương này trong khoảng hai mươi năm: vì sao tần số tương đối của nhiều lần thử lại tiến gần đến xác suất? Câu trả lời của ông nằm trong cuốn sách *Ars conjectandi*, “Nghệ thuật phỏng đoán”. Phần thứ tư của cuốn sách chứng minh luật số lớn đầu tiên, cho các lần thử lặp lại với một xác suất thành công cố định. Bernoulli mất năm 1705, và cuốn sách được in ở Basel năm 1713, tám năm sau khi ông mất [@bernoulli1713].

Nhiều người đã kiểm tra luật này bằng những đồng xu thật. John Kerrich, một nhà toán học người Nam Phi, đang ở thăm Đan Mạch khi chiến tranh lan đến đó năm 1940, và ông đã sống những năm sau đó trong một trại giam. Năm 1941, ông tung một đồng xu 10,000 lần. Ông được 5,067 lần mặt ngửa, một tần số tương đối 0.5067 [@kerrich1946]. Trong 100 lần tung đầu tiên, ông có 44 lần mặt ngửa. Vậy, như ở @ex:frq-not-exact, số lần mặt ngửa đã rời xa một nửa số lần tung, từ thiếu 6 lần thành thừa 67 lần, trong khi tần số tương đối tiến gần hơn đến $\tfrac{1}{2}$. Freedman, Pisani và Purves dùng các lần tung của ông để giải thích luật trung bình [@freedman2007].

::: note {for=history}
Bạn có biết? Kerrich cũng tung một chiếc đĩa gỗ có một mặt được phủ chì. Trong 1,000 lần tung, một mặt xuất hiện 679 lần [@kerrich1946]. Giống như chiếc đinh ghim, chiếc đĩa không có tính đối xứng, nên chỉ có phép thử mới ước lượng được xác suất của nó.
:::

## Kiến thức này dẫn tới đâu

Chương 9 tìm các xác suất chính xác của phép thử hai và ba giai đoạn, như ba bàn thắng của Leo, bằng bảng và sơ đồ cây, và kiểm tra chúng bằng phép thử. Chương 10 dùng số tiền thắng trung bình của nhiều ván chơi để quyết định xem một trò chơi có công bằng không. Một cuốn sách sau về xác suất phát biểu luật số lớn một cách cẩn thận và chứng minh nó. Sau đó, thống kê hỏi xem một xác suất thực nghiệm của $n$ lần thử có khả năng cách xác suất bao xa; câu trả lời nhỏ dần khi $n$ tăng lên.

## Sách tham khảo

Freedman, Pisani và Purves [@freedman2007] nghiên cứu các sai số ngẫu nhiên trong các lần tung và các lần rút từ một cái hộp, với đồng xu của Kerrich. Grinstead và Snell [@grinstead1997] mở đầu cuốn sách miễn phí của họ bằng các mô phỏng với đồng xu và con xúc xắc, và đưa ra nhiều đồ thị tần số tương đối. Kodaira [@kodaira1992c] có các phép thử với đồng xu và con xúc xắc cho lớp học.
