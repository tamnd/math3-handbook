---
title: "Ghi chú"
source: content/N11-elliptic-equations/08-eigenvalue-problems/notes.md
source_hash: "433885e7"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1877, Rayleigh đã biết rằng âm trầm nhất là một giá trị nhỏ nhất, và thêm khối lượng hoặc giảm độ cứng thì âm này trầm xuống [@rayleigh1877]. Ông cũng đoán rằng trong mọi màng có cùng diện tích, đĩa có âm trầm nhất. Năm 1920, Courant đưa ra công thức min-max cho mọi trị riêng [@courant1920]. Trong một bài báo bốn trang năm 1923, ông chứng minh @thm:eei-courant [@courant1923]. Cuốn sách viết cùng Hilbert làm cho cả hai kết quả được biết đến rộng rãi [@couranthilbert1962]. Faber và Krahn chứng minh dự đoán của Rayleigh một cách độc lập với nhau [@faber1923; @krahn1925].

Năm 1907, Perron tìm ra vectơ riêng dương của một ma trận có các phần tử dương [@perron1907]. Năm 1948, Krein và Rutman mở rộng định lý của ông cho các toán tử compact bảo toàn một nón trong một không gian Banach [@kreinrutman1948]. Chứng minh phần 1 của @thm:eei-principal đi theo ý tưởng này, với định lý điểm bất động Schauder. Năm 1994, Berestycki, Nirenberg và Varadhan lấy @eq:eei-min-max làm định nghĩa. Bằng cách này, họ xử lý được các miền bị chặn có biên tùy ý [@berestycki1994].

Pohozaev công bố đồng nhất thức của mình năm 1965 [@pohozaev1965]. Allen và Cahn dùng @eq:eei-allen-cahn năm 1979 cho các lớp chuyển tiếp trong hợp kim [@allencahn1979]. Câu hỏi của De Giorgi ra đời cùng thời gian đó [@degiorgi1979]. Đằng sau câu hỏi là một sự kiện hình học: khi ta thay đổi tỉ lệ trong phương trình, các lớp chuyển tiếp hội tụ tới các mặt cực tiểu, và một đồ thị cực tiểu trên toàn bộ $\mathbb{R}^{n-1}$ là một siêu phẳng với $n \le 8$. Chứng minh trong @sec:eei-stable gần với chứng minh của Ghoussoub và Gui [@ghoussoubgui1998]. Với $4 \le n \le 8$, tính đến tháng 12 năm 2026 chúng tôi không biết chứng minh nào đã được bình duyệt mà không cần điều kiện bổ sung. Một bản thảo của OpenAI, đề ngày 26 tháng 9 năm 2026, tuyên bố một chứng minh cho $n = 8$ [@openai2026ad]. Điều này sẽ bao gồm cả các $n$ nhỏ hơn: một nghiệm trong $\mathbb{R}^n$ cũng là một nghiệm trong $\mathbb{R}^8$ không phụ thuộc vào các biến được thêm. Nó vẫn tăng theo cùng hướng đó, và nếu các tập mức của nó là siêu phẳng trong $\mathbb{R}^8$ thì chúng cũng là siêu phẳng trong $\mathbb{R}^n$. Chương này không dùng đến bản thảo đó.

## Đi tiếp từ đây

Chương 9 bỏ giả thiết hệ số trơn. Chương đó chứng tỏ rằng các hàm riêng của @thm:eei-spectrum liên tục Hölder với mọi ma trận bị chặn $A$. Chương 12 xét các hệ, ở đó nguyên lý cực đại sai, và các phép so sánh của @sec:eei-principal cũng sai theo.

N12 nghiên cứu các toán tử có phổ liên tục, và luật Weyl với số hạng thứ hai của nó. N20 chứng minh bất đẳng thức Faber-Krahn bằng các bản sắp xếp lại. Trường hợp $p = 2^*$ có một câu chuyện dài của riêng nó, vì đó là phương trình cho một mêtric có độ cong hằng.

## Sách khác

[@evans2010, Các mục 6.5, 8.4 và 9.4] có các trị riêng của toán tử đối xứng, trị riêng chính, cực tiểu có ràng buộc và đồng nhất thức Pohozaev. [@gilbargtrudinger2001, Mục 8.12] xét các toán tử đối xứng có hệ số bị chặn. [@couranthilbert1962] vẫn là một nguồn tốt về các ví dụ và về các đường nút.

Mathlib có định lý phổ cho các toán tử compact tự liên hợp [@mathlib2026]. Vào lúc viết, chúng tôi không tìm thấy ở đó trị riêng của toán tử Laplace trên một tập mở, và cũng không tìm thấy định lý Perron cho các ma trận dương. Trường hợp ma trận $2 \times 2$ thì ngắn, và @exr:eei-lean-perron yêu cầu chứng minh nó.
