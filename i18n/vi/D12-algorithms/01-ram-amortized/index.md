---
title: "Mô hình RAM, bất biến và phân tích khấu hao"
source: content/D12-algorithms/01-ram-amortized/index.md
source_hash: "c6a792b4"
translator: agent
reviewed_by: ""
---

Một chương trình giữ một danh sách các số trong một khối bộ nhớ. Khi khối đã đầy và một số mới đến, chương trình xin một khối lớn gấp đôi và sao chép mọi số sang đó. @fig:amz-opening cho thấy chi phí của 64 phép thêm vào một danh sách như vậy. Phần lớn các phép thêm tốn một bước, nhưng các phép thêm thứ 2, 3, 5, 9, 17 và 33 sao chép cả danh sách, và phép cuối trong số đó tốn 33 bước. Dù vậy, chi phí trung bình của $i$ phép thêm đầu tiên không bao giờ đạt tới 3.

::: figure fig:amz-opening {fig=d12-amz-opening width=0.95}
Chi phí của mỗi phép trong 64 phép thêm vào một mảng gấp đôi khối của nó khi khối đầy (phía trên), và chi phí trung bình của $i$ phép thêm đầu tiên (phía dưới). Một phép thêm gặp khối đầy sẽ sao chép mọi phần tử. Giá trị trung bình luôn nằm dưới đường nét đứt ở mức 3.
:::

Một cận cho một phép thêm không có ích ở đây: trong trường hợp xấu nhất, một phép thêm sao chép cả danh sách. Chương trình cần một cận cho một dãy các phép thêm, và cận đó là một hằng số cho mỗi phép thêm. Chương này làm cho các phát biểu như vậy trở nên chính xác. Nó cố định mô hình tính toán, máy RAM theo từ, trong đó một bước có một nghĩa xác định. Nó chứng minh tính đúng của thuật toán bằng bất biến và chứng minh rằng chúng dừng bằng biến thiên. Sau đó nó đo chi phí theo bốn cách: trong trường hợp xấu nhất, trung bình trên các đầu vào ngẫu nhiên, theo kỳ vọng trên các lựa chọn ngẫu nhiên, và khấu hao trên một dãy thao tác.

Bốn loại chi phí là công cụ của cả cuốn sách. Các cận khấu hao của chương này quay lại với đống và bảng băm ở Chương 4 và với union-find ở Chương 5, và các chi phí kỳ vọng quay lại với sắp xếp nhanh ở Chương 2. Gói Go `amortized` chứa các thuật toán của chương, và mỗi thuật toán đếm số bước của nó.

## Mục tiêu

Học xong chương này, bạn có thể:

- phát biểu máy RAM theo từ và đếm số bước của một thuật toán trong đó;
- chứng minh tính đúng của một vòng lặp bằng một bất biến, và chứng minh rằng nó dừng bằng một biến thiên;
- cho chi phí trong trường hợp xấu nhất và chi phí trung bình của một thuật toán, và chặn các tổng bằng tích phân;
- chứng minh các cận khấu hao bằng phân tích gộp, bằng phương pháp kế toán và bằng phương pháp thế năng;
- phân tích một mảng động có thể lớn lên và co lại, một bộ đếm nhị phân và một hàng đợi làm từ hai ngăn xếp;
- tính chi phí kỳ vọng bằng biến chỉ thị, như với các kỷ lục của một hoán vị ngẫu nhiên.

## Kiến thức cần có

Từ Chương 16 của D1, bạn cần [[running-time|thời gian chạy]], [[loop-invariant|bất biến vòng lặp]] và tìm kiếm nhị phân (@alg:binary-search), [[big-o-notation|O lớn]], [[big-omega-notation|Omega lớn]] và [[big-theta-notation|Theta lớn]], cùng các số điều hòa (@prop:harmonic-log). @sec:amz-expected dùng [[indicator-variable|biến chỉ thị]] và [[expectation-finite|kỳ vọng]] từ Chương 15 của D1, như trong Chương 4 và 5 của P1. @sec:amz-invariants dùng [[strong-induction|quy nạp mạnh]] và [[euclidean-algorithm|thuật toán Euclid]] từ Chương 7 và 8 của F1.
