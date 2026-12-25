---
title: "Ghi chú"
source: content/N11-elliptic-equations/01-sobolev-spaces/notes.md
source_hash: "8e76e0ec"
translator: agent
reviewed_by: ""
---

## Lịch sử

Nguyên lý Dirichlet cần một hàm có năng lượng nhỏ nhất, và lớp các hàm trơn không phải lúc nào cũng chứa một hàm như vậy. Trong những năm đầu của thế kỷ hai mươi, Beppo Levi và sau đó là Tonelli đã làm việc với các lớp hàm lớn hơn: các hàm liên tục tuyệt đối trên hầu hết mọi đường thẳng, có gradient bình phương khả tích. @exr:esb-lines cho thấy rằng đây chính là không gian $W^{1,2}$, nói theo cách khác.

Sobolev định nghĩa đạo hàm bằng tích phân từng phần, và năm 1938 ông chứng minh một định lý nhúng cho các hàm có các đạo hàm như vậy thuộc $L^p$ [@sobolev1938]. Friedrichs làm trơn các hàm bằng một phép lấy trung bình với một nhân nhỏ, và năm 1944 ông dùng nó để chứng tỏ rằng các mở rộng yếu và mạnh của toán tử vi phân trùng nhau [@friedrichs1944]. Các trung bình của ông là các hàm làm trơn của N6.

Năm 1954, Deny và Lions nghiên cứu các hàm có gradient thuộc $L^2$, dưới cái tên Beppo Levi. Bài báo của họ có một định lý trù mật cho các hàm trơn trên một tập mở bất kỳ, với một phân hoạch đơn vị [@denylions1954]. Mười năm sau, Meyers và Serrin chứng minh định lý cho mọi $W^{k,p}$ trong hai trang [@meyersserrin1964]. Trước đó, các cuốn sách có hai họ không gian với hai chữ cái, $H$ và $W$. Chữ $H$ còn được giữ lại với $p = 2$.

Gagliardo tìm ra chính xác các vết của các không gian $W^{1,p}$ vào năm 1957 [@gagliardo1957]. Với $p = 2$, chúng là các hàm có nửa đạo hàm trong @prop:esb-half-trace.

## Đi tiếp từ đây

Chương 2 so sánh các chuẩn Sobolev với các chuẩn khác: một hàm có gradient thuộc $L^p$ thì thuộc một $L^q$ tốt hơn, hoặc liên tục, và các tập bị chặn trong $W^{1,p}(U)$ là compact tương đối trong $L^p(U)$. Từ Chương 3 trở đi, không gian $H_0^1(U)$ là nơi ta tìm nghiệm. Phép cắt của @lem:esb-truncation là công cụ chính của Chương 5 cho nghiệm yếu, và của Chương 9.

## Sách khác

[@evans2010, Sections 5.1 to 5.5] có các định lý xấp xỉ, thác triển và vết cho biên lớp $C^1$. [@brezis2011, Chapters 8 and 9] bắt đầu với một biến và gần với giải tích hàm. [@gilbargtrudinger2001, Sections 7.1 to 7.6] ngắn gọn và có quy tắc dây chuyền với đầy đủ chi tiết.

Mathlib có các không gian $H^s(\mathbb{R}^n)$ qua biến đổi Fourier, dưới tên `TemperedDistribution.MemSobolev`, và định lý Rademacher dưới tên `LipschitzWith.ae_differentiableAt` [@mathlib2026]. Định lý divergence của nó dành cho các hộp. Vào thời điểm viết, chúng tôi không tìm thấy ở đó không gian Sobolev trên tập mở, cũng không thấy định lý vết.
