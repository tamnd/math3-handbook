---
title: "Ghi chú"
source: content/N4-ordinary-differential-equations/11-phase-plane/notes.md
source_hash: "f23ef53c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Henri Poincaré công bố công trình của ông về các đường cong xác định bởi một phương trình vi phân thành bốn phần từ năm 1881 đến năm 1886 [@poincare1881a]. Ông đặt câu hỏi có thể nói gì về các nghiệm của $\frac{dy}{dx} = \frac{Y(x, y)}{X(x, y)}$ mà không cần giải nó. Ông tìm các điểm kỳ dị và đặt tên cho các loại của chúng: điểm yên ngựa (col), điểm nút (nœud), điểm tiêu (foyer) và tâm (centre). Ông cũng đưa ra chỉ số của một đường cong đóng như số vòng quay của trường dọc theo đường cong. Với chỉ số, ông chứng minh rằng một đường cong đóng là đường cong tích phân thì bao quanh các điểm kỳ dị có tổng chỉ số bằng $1$, đó là phát biểu của @thm:phpl-orbit-encloses. Công trình này cũng đưa ra các chu trình giới hạn, chủ đề của Chương 12.

Ivar Bendixson tiếp tục các câu hỏi của Poincaré trong một bài báo dài năm 1901 [@bendixson1901]. Trong số các kết quả của nó có tiêu chuẩn mang tên ông: trong một miền mà độ phân kỳ $\frac{\partial X}{\partial x} + \frac{\partial Y}{\partial y}$ giữ một dấu, không có đường cong tích phân đóng nào. Chứng minh của ông là chứng minh bằng định lý Green được trình bày ở đây với $B = 1$. Trong một ghi chú ngắn năm 1937, Henri Dulac nhân trường với một hàm trước khi lấy độ phân kỳ [@dulac1937], đó là @thm:phpl-dulac. Việc tìm một thừa số như vậy là một nghệ thuật, và @ex:phpl-dulac-lv cho thấy thừa số tích phân của một tích phân đầu là lựa chọn tự nhiên đầu tiên để thử.

Alfred Lotka nghiên cứu một vật chủ và một ký sinh trùng trong Chương VIII của cuốn sách năm 1925 của ông về sinh học vật lý [@lotka1925]. Ông viết hai phương trình của @def:phpl-lotka-volterra, nhận thấy rằng các đường cong tích phân là đóng, và tính chu kỳ của các dao động nhỏ. Vito Volterra đi tới cùng các phương trình đó một cách độc lập. Con rể của ông, nhà sinh học Umberto D'Ancona, đã nhận thấy rằng tỉ lệ cá săn mồi trong sản lượng đánh bắt ở các cảng biển Adriatic tăng lên trong Chiến tranh thế giới thứ nhất, khi việc đánh bắt rất ít. Volterra giải thích điều này bằng mô hình. Ghi chú của ông trên tạp chí Nature năm 1926 phát biểu ba định luật [@volterra1926]. Các quần thể biến thiên tuần hoàn. Giá trị trung bình của chúng trên một chu kỳ không phụ thuộc vào các giá trị ban đầu. Việc đánh bắt lấy đi cả hai loài tỉ lệ với số lượng của chúng làm tăng giá trị trung bình của con mồi và làm giảm giá trị trung bình của vật săn mồi. @exr:phpl-volterra-paper lần lượt xét các định luật này.

Định lý quay tiếp tuyến, @lem:phpl-hopf, được tin là đúng từ lâu trước khi được chứng minh. Heinz Hopf chứng minh nó năm 1935 bằng ánh xạ gửi một cặp tham số tới hướng của cát tuyến [@hopf1935], chính là chứng minh của @exr:phpl-hopf.

## Đi tiếp từ đây

Chương 12 nghiên cứu các tập giới hạn của quỹ đạo trong mặt phẳng. Định lý Poincaré-Bendixson nói rằng một nửa quỹ đạo bị chặn mà tập giới hạn của nó không chứa điểm cân bằng thì dần tới một quỹ đạo đóng. Với các miền bẫy dựng từ các đường đẳng khuynh không, như trong @sec:phpl-nullclines, định lý này chứng minh rằng các phương trình van der Pol và Liénard có chu trình giới hạn. Chỉ số và tiêu chuẩn Dulac của chương này giới hạn những nơi mà các chu trình đó có thể nằm. G1 và G2 xem chỉ số như bậc của một ánh xạ từ đường tròn vào đường tròn. Chúng chứng minh định lý Poincaré-Hopf: các chỉ số của một trường vectơ trên một mặt đóng có tổng bằng đặc trưng Euler của mặt đó. G3 chứng minh định lý quay tiếp tuyến cho các đường cong có góc. N10 nghiên cứu các dòng trong mặt phẳng theo họ, với rẽ nhánh Hopf, trong đó một điểm tiêu mất tính ổn định và một chu trình giới hạn ra đời, và tính ổn định cấu trúc của các chân dung pha.

## Sách khác

[@strogatz2018, Chapters 6 and 7] trình bày mặt phẳng pha ở mức của chương này, với nhiều mô hình. Chương 6 có các đường đẳng khuynh không, các hệ bảo toàn và hệ khả nghịch, con lắc và chỉ số của một đường cong, còn Chương 7 loại trừ các quỹ đạo đóng bằng hệ gradient, hàm Lyapunov và tiêu chuẩn Dulac. [@hirsch2013, Chapters 9 and 11] trình bày các đường đẳng khuynh không, hệ gradient và hệ Hamilton, rồi các hệ vật săn mồi và con mồi và các loài cạnh tranh như những ứng dụng trong sinh học. [@teschl2012, Chapter 7] trình bày các hệ phẳng từ sinh thái học và từ kỹ thuật điện trước định lý Poincaré-Bendixson.

Mathlib không có chân dung pha, không có chỉ số của một trường vectơ và không có tiêu chuẩn Bendixson-Dulac. Định lý divergence của nó, `MeasureTheory.integral_divergence_of_hasFDerivWithinAt_off_countable`, đúng trên các hộp, điều này không đủ cho phần bên trong của một quỹ đạo đóng. Lời giải của @exr:phpl-lean dùng `HasDerivAt.pow`, `HasDerivAt.cos` và `is_const_of_deriv_eq_zero` [@mathlib2026].
