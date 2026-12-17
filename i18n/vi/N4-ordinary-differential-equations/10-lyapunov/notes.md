---
title: "Ghi chú"
source: content/N4-ordinary-differential-equations/10-lyapunov/notes.md
source_hash: "bb89d030"
translator: agent
reviewed_by: ""
---

## Lịch sử

Aleksandr Lyapunov bảo vệ luận án tiến sĩ về bài toán tổng quát của tính ổn định của chuyển động vào năm 1892, bằng tiếng Nga. Một bản tiếng Pháp ra đời năm 1907, và bản dịch tiếng Anh của A. T. Fuller từ bản tiếng Pháp ra đời năm 1992 [@lyapunov1992]. Lyapunov nghiên cứu một chuyển động cho trước của một hệ cơ học và các chuyển động bị nhiễu xuất phát gần nó, theo các độ lệch $x_1, \dots, x_n$ so với chuyển động cho trước. Ông đưa ra hai phương pháp. Phương pháp thứ nhất khai triển các nghiệm thành chuỗi và gần với tuyến tính hóa của Chương 9. Phương pháp thứ hai, chủ đề của chương này, dùng một hàm $V$ của các độ lệch và dấu của đạo hàm của nó dọc theo các phương trình. Nó chứng minh tính ổn định mà không cần giải các phương trình. Lyapunov chứng minh các định lý về tính ổn định, về tính ổn định tiệm cận và về tính không ổn định bằng những hàm như vậy, và ông chỉ ra rằng một hệ tuyến tính có các nghiệm đặc trưng với phần thực âm thì có một hàm bậc hai loại này. @exr:lyap-lyapunov-paper đọc các kết quả này.

Ý tưởng đằng sau phương pháp thứ hai còn cũ hơn. Một cực tiểu của thế năng của một hệ cơ học không có ma sát là một điểm cân bằng ổn định, vì năng lượng được bảo toàn. Đây là trường hợp của @prop:lyap-hamiltonian với năng lượng đóng vai trò $H$. Lyapunov thay năng lượng bằng một hàm bất kỳ có các dấu phù hợp.

Định lý của Mục 10.7 mang tên Nikolai Chetaev, người đã thay điều kiện của Lyapunov trên toàn bộ lân cận điểm cân bằng bằng một điều kiện trên một miền $G$. @cor:lyap-lasalle-asymptotic thường được gọi theo tên Evgenii Barbashin và Nikolai Krasovskii. Krasovskii cũng tìm ra hàm $\lVert \mathbf{f} \rVert^2$ của @exr:lyap-krasovskii.

Joseph LaSalle công bố nguyên lý bất biến vào năm 1960 [@lasalle1960]. Ông chứng minh rằng một nghiệm bị chặn mà dọc theo nó $V$ không tăng thì dần tới tập bất biến lớn nhất trong tập nơi $\dot V$ triệt tiêu, và ông dùng điều này để ước lượng các miền hút. Nguyên lý này loại bỏ việc phải có một hàm Lyapunov chặt trong nhiều bài toán của cơ học và kỹ thuật, nơi ma sát chỉ tác động lên một số biến, như ở con lắc tắt dần. @exr:lyap-lasalle-paper đọc bài báo của ông.

## Đi tiếp từ đây

Chương 11 vẽ chân dung pha của các hệ trong mặt phẳng và dùng các hàm của chương này để tìm xem các quỹ đạo đi về đâu. Chương 12 nghiên cứu các điểm giới hạn của @lem:lyap-limit-set trong mặt phẳng, và chứng minh định lý Poincaré-Bendixson: một quỹ đạo bị chặn mà tập giới hạn của nó không chứa điểm cân bằng thì dần tới một quỹ đạo tuần hoàn. Đường tròn của @ex:lyap-lasalle-circle và biên của miền hút trong @exr:lyap-compute là những quỹ đạo như vậy.

N10 bàn về các hệ động lực nói chung. Nó chứng minh đầy đủ định lý Hartman-Grobman mà @sec:lzn-hartman-grobman phát biểu, và các đa tạp ổn định của nó mô tả biên của các miền hút, chẳng hạn trục $x_2$ trong @ex:lyap-gradient-two-wells. C24 dùng các hàm Lyapunov và nguyên lý LaSalle để thiết kế điều khiển phản hồi làm cho một điểm cân bằng ổn định, và bộ điều chỉnh tuyến tính bậc hai của nó giải một phương trình Riccati, họ hàng của phương trình Lyapunov. P4 dùng các hàm giảm trung bình dọc theo một xích Markov, theo tinh thần của chương này, để chứng minh rằng xích quay về một tập hữu hạn.

## Sách khác

[@hirsch2013, Chapter 9] trình bày tính ổn định của các điểm cân bằng bằng hàm Lyapunov, hệ gradient và hệ Hamilton trong mặt phẳng, với nhiều hình vẽ và con lắc tắt dần. [@teschl2012, Chapter 6] trình bày tính ổn định của các điểm bất động của một dòng, phương pháp Lyapunov và các tập giới hạn của quỹ đạo cho các hệ trong $\mathbb{R}^n$.

Mathlib không có lý thuyết về tính ổn định của điểm cân bằng và không có hàm Lyapunov. Nó có các ma trận xác định dương, `Matrix.PosDef`, bối cảnh của @thm:lyap-equation. Lời giải của @exr:lyap-lean dùng `HasDerivAt.pow`, `HasDerivAt.add` và `antitone_of_hasDerivAt_nonpos` [@mathlib2026].
