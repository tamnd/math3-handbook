---
title: Ghi chú
source: content/C23-mathematical-biology/03-structured-populations/notes.md
source_hash: "4c339538"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bacaër kể câu chuyện của hầu hết các kết quả trong chương này. Năm 1760, Euler trình bày trước Viện Hàn lâm Berlin một chuyên khảo về tỉ lệ tử vong và sự gia tăng của loài người. Ông giả sử rằng một quần thể và số sinh của nó tăng theo một hệ số cố định mỗi năm [@bacaer2008, Chapter 4, page 19]. Điều này cho dạng rời rạc của phương trình Euler-Lotka.

Năm 1911, Lotka xét lại cùng bài toán đó với thời gian liên tục, có vẻ là không biết đến công trình của Euler [@bacaer2008, Chapter 24, page 149; @sharpe1911]. Ông viết phương trình đổi mới cho số sinh và phương trình $\psi(r) = 1$. Ông nhận xét rằng $\psi$ giảm từ $+\infty$ xuống $0$, nên nghiệm tồn tại và duy nhất [@bacaer2008, Chapter 24, page 150]. @ex:popm-no-root chỉ ra rằng giới hạn thứ nhất có thể không đúng khi $k$ có đuôi dài. Lotka gợi ý rằng từ mọi điểm xuất phát, số sinh hành xử như $b e^{rt}$, và cấu trúc tuổi dần tới dạng $e^{-ra} \ell(a)$ [@bacaer2008, Chapter 24, pages 150 to 151]. Trong hai chú thích, Bacaër nói thêm rằng Fisher đã tìm ra cùng phương trình đó một cách độc lập vào năm 1927, và Feller đã chứng minh khẳng định này vào năm 1941. Năm 1926, McKendrick viết phương trình đạo hàm riêng cho mật độ $n(t, a)$ [@bacaer2008, Chapter 18, pages 115 to 116; @mckendrick1926].

Năm 1945, Leslie công bố trên Biometrika ma trận mang tên ông, cho các con cái của một quần thể chuột [@bacaer2008, Chapter 25, pages 153 to 154; @leslie1945]. Ông đoán rằng dưới một số điều kiện, nghiệm dương có môđun lớn hơn mọi nghiệm khác [@bacaer2008, Chapter 25, page 156]. @prop:popm-primitive cho điều kiện chính xác. Một chú thích của Li và Schneider kể về công trình trước đó của Bernardelli và của Lewis [@lischneider2002]. Con bọ của @sec:popm-opening là con bọ của Bernardelli, theo cách trình bày của Boardman và các đồng tác giả [@boardman2007, page 6].

Cushing và Zhou liên hệ tốc độ tăng trưởng của một mô hình ma trận với giá trị sinh sản thuần; chúng tôi chỉ đọc bản tóm tắt của họ [@cushingzhou1994]. Các con rùa quản đồng của @sec:popm-sensitivity lấy từ Crouse, Crowder và Caswell [@crousecrowdercaswell1987]. Cách đọc @thm:popm-hamilton như một lực chọn lọc là lấy theo Baudisch [@baudisch2005]. Lewontin và Cohen [@lewontincohen1969] cùng Childs, Metcalf và Rees [@childsmetcalfrees2010] là các nguồn của @sec:popm-random-environment.

## Mô hình bỏ qua điều gì

Mọi mô hình của chương này đều tuyến tính. Một quần thể thật không tăng theo hệ số $1.225$ trong một trăm năm. Trong @ex:popm-good-bad, trung bình sau 100 năm gấp $1.225^{100} = 6.5 \times 10^8$ lần điểm xuất phát, và không có môi trường sống nào chứa nổi chừng đó. Các phần tử của ma trận là các trung bình, nên một quần thể nhỏ còn chịu các tác động ngẫu nhiên của từng lần sinh và từng lần chết. Các mô hình chỉ đếm con cái, và chúng giả sử rằng các phần tử không thay đổi theo thời gian, trừ trong @sec:popm-random-environment. Ma trận rùa của @eq:popm-turtle có bảy giai đoạn, nhưng mỗi phần tử đến từ số liệu thực địa với sai số riêng của nó.

## Đi tiếp đến đâu

Chương 4 mở đầu phần về dịch bệnh. Chương đó tính $R_0$ bằng một ma trận thế hệ kế tiếp cho nhiều nhóm vật chủ, với nghiệm Perron của @sec:popm-r0, và liên hệ $R_0$ với tốc độ tăng trưởng của một dịch bệnh. Chương 7 theo dõi các gen trong một quần thể, và Chương 9 cho các quần thể di chuyển trong không gian.

## Đọc thêm

Theo tiêu đề, sách của Caswell [@caswell2001] bàn về các mô hình ma trận của quần thể; chúng tôi chưa mở sách này. Bacaër [@bacaer2008] kể lịch sử trong các chương ngắn, bằng tiếng Pháp. Theo tiêu đề, bài báo của Michel, Mischler và Perthame [@michelmischlerperthame2005] chứng minh một bất đẳng thức entropy tương đối tổng quát cho các mô hình tăng trưởng; chúng tôi chưa mở bài báo này.

## Lean

@exr:popm-lean yêu cầu chứng minh $L^3 = I$ cho con bọ, một phép tính với một ma trận cỡ $3 \times 3$ trên $\mathbb{Q}$ trong Mathlib [@mathlib2026]. Mathlib có `Matrix.IsIrreducible` và `Matrix.IsPrimitive` cho các định nghĩa của A2, và `Matrix.mulVec` cho bước $n \mapsto A n$. Bất đẳng thức Jensen cho các tổng hữu hạn, công cụ chính của @thm:popm-relative-entropy, là `ConvexOn.map_sum_le`. Chúng tôi không biết có ma trận Leslie, định lý Perron-Frobenius hay định lý đổi mới nào trong Mathlib.
