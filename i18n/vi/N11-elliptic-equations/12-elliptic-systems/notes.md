---
title: "Ghi chú"
source: content/N11-elliptic-equations/12-elliptic-systems/notes.md
source_hash: "12ada390"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các phương trình đàn hồi có trước lý thuyết của cuốn sách này. Navier, Cauchy và Lamé xây dựng chúng trong nửa đầu thế kỷ mười chín. Khoảng năm 1909, Korn nghiên cứu các bài toán giá trị biên của lý thuyết đàn hồi và chứng minh bất đẳng thức mang tên ông [@korn1909]. Bất đẳng thức này có vài dạng và nhiều chứng minh, và người ta chỉ biết các hằng số tốt nhất cho một số ít miền [@horgan1995].

Hai điều kiện eliptic đến từ phép tính biến phân, ở đó chúng gắn với đạo hàm cấp hai của một tích phân. Legendre nghiên cứu trường hợp một biến. Hadamard tìm ra điều kiện trên các ma trận hạng $1$ trong công trình của ông về sóng. Năm 1947, Van Hove chứng minh rằng với hệ số hằng, điều kiện này là đủ [@vanhove1947]. Bài báo năm 1953 của Gårding xét các phương trình có cấp chẵn bất kỳ với hệ số biến thiên [@garding1953].

Định lý năm 1938 của Morrey về mặt phẳng ngay từ đầu đã được chứng minh cho nhiều hàm chưa biết [@morrey1938]. Sau định lý năm 1957 của De Giorgi [@degiorgi1957], câu hỏi về hệ khi số chiều lớn hơn vẫn còn để ngỏ. Năm 1968, một tập của một tạp chí Ý có hai câu trả lời phủ định. Một là hệ tuyến tính của De Giorgi, trong một bài báo ba trang [@degiorgi1968]. Hai là hệ của Giusti và Miranda với hệ số trơn [@giustimiranda1968]. Cũng trong năm đó, họ chỉ ra điều vẫn còn đúng, đó là tính chính quy ở ngoài một tập nhỏ [@giustimiranda1968b]. Ý tưởng xét các hình cầu nhỏ mà trên đó nghiệm gần như phẳng đến từ lý thuyết mặt cực tiểu, nơi De Giorgi và Almgren đã dùng nó.

Năm 1982, Schoen và Uhlenbeck đưa phương pháp này sang các ánh xạ điều hòa [@schoenuhlenbeck1982]. Sau đó, ánh xạ $\frac{x}{|x|}$ được nghiên cứu như một mô hình của các khuyết tật trong tinh thể lỏng [@breziscoronlieb1986].

## Đi tiếp từ đây

N17 xét các tích phân $\int G(\nabla v) \, dx$ cho các hàm vectơ. Ở đó, các hàm lồi $G$ quá đặc biệt, vì một vật đàn hồi có thể bị uốn cong. Điều kiện đúng thì yếu hơn, và khi $G$ là dạng toàn phương, đó là điều kiện trên các ma trận hạng $1$ của @sec:esy-ellipticity. Tính chính quy từng phần cũng đúng với các tích phân này.

Đây là chương cuối của cuốn sách. Năng lượng, phép so sánh với hệ số hằng và phép lặp trên các hình cầu nhỏ dùng được với mọi số ẩn. Nguyên lý cực đại và các tập mức cho những định lý mạnh hơn, nhưng chỉ cho một phương trình.

## Sách khác

[@giaquinta1983] là tài liệu kinh điển về chủ đề của chương này: Chương II giới thiệu bài toán chính quy, và các Chương IV và VI có hai chứng minh của tính chính quy từng phần. [@hanlin2011, Mục 3.3] có phép so sánh với hệ số hằng cho một phương trình. [@evans2010, Mục 8.1] giải thích vai trò của định thức đối với các tích phân của gradient.

Mathlib có định lý Lax-Milgram, nhưng không có định lý nào của chương này [@mathlib2026]. @exr:esy-lean-exponent chỉ hỏi về phần đại số của số mũ trong ví dụ của De Giorgi.
