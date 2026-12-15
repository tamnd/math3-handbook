---
title: Ghi chú
source: content/A2-advanced-linear-algebra/09-spectral/notes.md
source_hash: "680987f9"
translator: agent
reviewed_by: ""
---

## Lịch sử

Issai Schur chứng minh dạng tam giác năm 1909 [@schur1909], và dùng nó để chặn tổng các bình phương của các trị riêng, như trong @exr:spec-schur-inequality. Otto Toeplitz [@toeplitz1918] định nghĩa các dạng song tuyến tính chuẩn tắc năm 1918 và chỉ ra rằng chúng chính là các dạng có một cơ sở trực chuẩn gồm các vectơ riêng. Léon Autonne [@autonne1902] viết một ma trận thực khả nghịch thành một ma trận trực giao nhân với một ma trận đối xứng dương năm 1902, và trường hợp phức theo sau trong các thập kỷ tiếp theo. Francis Murnaghan và Aurel Wintner [@murnaghan1931] chứng minh dạng thực của định lý Schur năm 1931, trong đó có @cor:spec-real-normal-form.

John von Neumann [@vonneumann1932] đưa định lý phổ tới các toán tử trên không gian vô hạn chiều trong cuốn sách của ông về cơ học lượng tử. Ở đó các toán tử tự liên hợp là các đại lượng quan sát được và các toán tử dương có vết bằng 1 là các trạng thái. Nicholas Higham [@higham1986] biến phép lặp Newton cho nhân tử cực thành một phương pháp chuẩn năm 1986, với phép co giãn loại bỏ khởi đầu chậm của nó.

## Đi tiếp từ đây

Chương 10 bỏ tính dương của tích trong và nghiên cứu các dạng song tuyến tính đối xứng. Luật quán tính Sylvester đếm các hướng dương và âm của chúng, và định lý phổ cho một cách để tìm các hướng đó. Trong P1, căn bậc hai của một ma trận hiệp phương sai biến các mẫu chuẩn tắc độc lập thành các mẫu tương quan. Trong C4, ma trận Hesse tại một điểm tới hạn là một toán tử tự liên hợp, và các trị riêng của nó quyết định loại của điểm đó. Trong N7, định lý phổ đúng cho các toán tử tự liên hợp compact trên không gian Hilbert, với một dãy trị riêng dần tới 0.

## Sách khác

Axler [@axler2024] chứng minh các định lý phổ bằng định lý Schur như ở đây, và cũng trình bày phân tích cực và phân tích giá trị kỳ dị của một toán tử. Halmos [@halmos1958] cho cách nhìn không dùng tọa độ. Horn và Johnson [@hornjohnson2013] tập hợp các sự kiện về ma trận, với nhiều phép kiểm tra cho ma trận chuẩn tắc. Golub và Van Loan [@golubvanloan2013] và Higham [@higham2002] trình bày thuật toán QR, phương pháp Jacobi và cách tính phân tích cực.
