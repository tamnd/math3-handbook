---
title: "Ghi chú"
source: content/N4-ordinary-differential-equations/12-poincare-bendixson/notes.md
source_hash: "6f5c4ae9"
translator: agent
reviewed_by: ""
---

## Lịch sử

Poincaré đưa ra chu trình giới hạn trong chuyên khảo của ông về các đường cong xác định bởi một phương trình vi phân, xuất bản thành bốn phần từ 1881 đến 1886 [@poincare1881a]. Ông gọi chúng là cycles limites: những đường cong tích phân đóng mà các đường cong khác tiến tới theo hình xoắn ốc. Ông chứng tỏ rằng một đường cong ở lại trong một vành nằm giữa hai đường cong đóng không tiếp xúc, mà các đường cong của trường cắt qua theo một chiều, thì tiến tới một đường cong đóng trong vành đó. Đây là dạng hình vành khăn của @thm:pbt-trapping. Ông làm việc với các trường đa thức, mà các điểm kỳ dị có số lượng hữu hạn.

Ivar Bendixson chứng minh định lý tổng quát vào năm 1901 [@bendixson1901]. Ông nghiên cứu các điểm giới hạn của một nửa đường cong tích phân trong một miền bị chặn. Ông chứng tỏ rằng chúng tạo thành một đường cong tích phân đóng trừ khi có các điểm kỳ dị nằm trong số chúng, và ông mô tả các tập giới hạn chứa điểm kỳ dị. Lập luận của ông dùng việc một đường cong đóng chia cắt mặt phẳng, điều mà Jordan đã phát biểu năm 1887 [@jordan1887] và Veblen chứng minh chặt chẽ năm 1905 [@veblen1905]. Cùng bài báo đó chứa tiêu chuẩn Bendixson của Chương 11.

Balthasar van der Pol nghiên cứu bộ dao động đèn ba cực vào năm 1926 [@vanderpol1926]. Ông vẽ các đường cong tích phân của phương trình của mình bằng các đường đẳng khuynh và tìm thấy một đường cong đóng duy nhất với mỗi giá trị của tham số. Ông theo dõi sự biến đổi của nó từ một đường gần tròn đến các pha chậm và các bước nhảy của cái mà ông gọi là dao động hồi phục. Ông cũng đề xuất những dao động như vậy làm mô hình cho nhịp tim. Hai năm sau, Alfred Liénard chứng minh rằng đường cong đóng đó tồn tại và duy nhất, cho lớp phương trình nay mang tên ông [@lienard1928]. Ông làm việc trong mặt phẳng của $x$ và $y = x' + F(x)$ được dùng trong @sec:pbt-trapping.

E. E. Sel'kov đề xuất mô hình đường phân của mình năm 1968 [@selkov1968], để giải thích các dao động của nồng độ các sản phẩm trung gian đã được quan sát trong dịch chiết nấm men. Edward Lorenz phát hiện năm 1963 rằng các nghiệm của ba phương trình của ông, xuất phát từ một mô hình đối lưu, không tuần hoàn cũng không hội tụ, và rằng những khác biệt nhỏ ở trạng thái ban đầu thì lớn dần [@lorenz1963]. Warwick Tucker chứng minh năm 2002, với sự trợ giúp của máy tính, rằng tập hút Lorenz tồn tại.

## Đi tiếp từ đây

Ánh xạ Poincaré là cây cầu nối từ dòng sang ánh xạ. N10 nghiên cứu nó trong số chiều bất kỳ, ở đó một quỹ đạo tuần hoàn là hyperbolic khi không có nhân tử Floquet nào khác $1$ nằm trên đường tròn đơn vị, và định lý đa tạp ổn định mô tả các nghiệm ở gần nó. Cùng tập đó bàn về tính ổn định cấu trúc của các dòng phẳng, các dòng trên mặt xuyến của @sec:pbt-next và rẽ nhánh Hopf. Trong rẽ nhánh đó, một chu trình giới hạn sinh ra từ một điểm tiêu khi vết của ma trận Jacobi đổi dấu. Bài toán thứ mười sáu của Hilbert hỏi một cận cho số chu trình giới hạn của một hệ đa thức có bậc cho trước. Tính hữu hạn của số chu trình của một hệ đa thức đơn lẻ chỉ được chứng minh vào khoảng năm 1990. Ngay cả với bậc $2$, tính đến tháng 12 năm 2026 chưa có chứng minh nào đã được bình duyệt cho một cận đúng với mọi hệ. Một bản thảo của OpenAI, đề ngày 24 tháng 9 năm 2026, tuyên bố rằng với mỗi bậc có một cận như vậy [@openai2026ac], và chương này không dùng đến nó. Việc tính quỹ đạo tuần hoàn bằng phương pháp bắn và bằng phương pháp collocation thuộc về C1.

## Sách khác

[@strogatz2018, Chapter 7] bàn về chu trình giới hạn ở mức độ của chương này. Sách loại trừ quỹ đạo đóng, chứng minh sự tồn tại của chúng bằng miền bẫy cho mô hình đường phân, phát biểu định lý Liénard và tính các dao động hồi phục. Chương 8 của sách có ánh xạ Poincaré. [@hirsch2013, Chapter 10] chứng minh định lý Poincaré-Bendixson bằng các mặt cắt địa phương và hộp dòng, và Chương 12 chứng minh sự tồn tại và tính duy nhất của chu trình van der Pol. [@teschl2012, Chapter 7] chứng minh định lý cho các dòng phẳng, và Chương 12 bàn về ánh xạ Poincaré và tính ổn định của các nghiệm tuần hoàn.

Mathlib có tập giới hạn $\omega$ cho mọi tác động của một vị nhóm với một bộ lọc: `omegaLimit`, cùng với `isClosed_omegaLimit`, `Flow.isInvariant_omegaLimit` cho các dòng và `nonempty_omegaLimit_of_isCompact_absorbing` [@mathlib2026]. Điểm tuần hoàn của một ánh xạ là `Function.IsPeriodicPt`. Mathlib không có định lý đường cong Jordan cũng như đoạn cắt ngang, và do đó không có định lý Poincaré-Bendixson. @exr:pbt-lean dùng `mem_omegaLimit_iff_frequently` và `hasDerivAt_const`.
