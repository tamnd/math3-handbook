---
title: "Ghi chú"
source: content/D9-boolean-functions/05-testing-and-learning/notes.md
source_hash: "81e3c982"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phần ghi chú của các Chương 1, 3 và 7 trong [@odonnell2014] kể phần lớn câu chuyện này. Blum, Luby và Rubinfeld trình bày phép thử của họ năm 1990, và bản đăng tạp chí ra năm 1993 [@blumlubyrubinfeld1993]. Mục đích của họ là một chương trình tự kiểm tra các câu trả lời của nó và sửa chúng. Một chương trình tính một ánh xạ tuyến tính có thể tự thử trên các đầu vào ngẫu nhiên, và phép tự sửa của @sec:tlrn-correction sửa một vài giá trị sai của nó. Phân tích phép thử của họ dùng các lập luận đếm. Chứng minh Fourier của @thm:tlrn-blr, với cận chính xác $\Pr[\text{bác bỏ}] \ge \operatorname{dist}$, là của Bellare, Coppersmith, Håstad, Kiwi và Sudan [@bellareetal1996]. O'Donnell ghi lại rằng phần cốt lõi của phân tích này đã có trong một bài báo năm 1953 của Roth, trên một nhóm cyclic.

Các phép thử cho hàm độc tài nảy sinh từ việc nghiên cứu các chứng minh mà một bộ kiểm chứng kiểm tra tại một vài chỗ ngẫu nhiên. Håstad dùng các phép thử có nhiễu, thuộc loại trong @prop:tlrn-noise-test, để chứng minh rằng một số bài toán xấp xỉ là khó [@hastad2001].

Goldreich và Levin làm việc trong mật mã học [@goldreichlevin1989]. Họ chứng minh rằng mỗi hàm một chiều có một bit khó đoán: từ $g(x)$ và một $r$ ngẫu nhiên, không chương trình nhanh nào có thể đoán $\sum_i x_i r_i \bmod 2$ tốt hơn nhiều so với việc tung một đồng xu. Chứng minh của họ là phép tìm kiếm của @sec:tlrn-goldreich-levin, viết bằng một ngôn ngữ khác (@exr:tlrn-one-way). Kushilevitz và Mansour thấy rằng cùng phép tìm kiếm đó học được các hàm có 1-chuẩn Fourier nhỏ, trong đó có các cây quyết định [@kushilevitzmansour1993].

Linial, Mansour và Nisan đưa ra cách tiếp cận Fourier cho việc học bằng thuật toán bậc thấp, và họ áp dụng nó cho các mạch có độ sâu nhỏ [@linialmansournisan1993]. Bshouty và Tamon chứng minh sự tập trung của các hàm tăng [@bshoutytamon1996]. Cách tiếp cận qua độ nhạy với nhiễu là của Klivans, O'Donnell và Servedio [@klivansodonnellservedio2004]. Friedgut và Kalai nêu câu hỏi về entropy của @sec:tlrn-one-norm trong một bài báo về ngưỡng sắc [@friedgutkalai1996]. Cận $\mathbf{I}[f] \le w$ của @exr:tlrn-amano là của Amano, như O'Donnell cho biết.

## Đi tiếp từ đây

Chương 6 chứng minh bất đẳng thức siêu co. Một trong những ứng dụng đầu tiên của nó là cận $\mathbb{E}[f^4] \le 9^k \, \mathbb{E}[f^2]^2$ cho các hàm có bậc nhiều nhất là $k$. Vậy một đa thức bậc thấp không thể chỉ có giá trị lớn tại một vài điểm và gần bằng $0$ ở mọi điểm khác. Chương 6 cũng chứng minh định lý Friedgut-Kalai-Naor: một hàm Boole có gần như toàn bộ trọng lượng ở mức $1$ thì gần một hàm độc tài hoặc phủ định của nó. Đây là một dạng chặt của bước suy luận từ @eq:tlrn-level-one tới một hàm độc tài trong @sec:tlrn-dictators. Chương 7 chứng minh rằng một hàm Boole có tổng độ ảnh hưởng nhỏ thì gần một junta, đó là định lý của Friedgut.

Câu hỏi về entropy vẫn còn mở. Ba bản thảo năm 2026 khẳng định bất đẳng thức $H[f] \le C \, \mathbf{I}[f]$ cho các lớp hàm đặc biệt, và chưa bản thảo nào được bình duyệt. Các lớp đó là các nửa không gian [@shmalo2026], các hàm cao nguyên (plateaued) với hằng số $4$ [@potapov2026], và các lớp khác nữa, trong đó có các biến thể của hàm bộ lạc [@gonzalez2026]. Ta chỉ đọc phần tóm tắt của các bản thảo này.

Việc học dưới các phân phối khác phân phối đều, và số chiều Vapnik-Chervonenkis, thuộc về lý thuyết học nói chung. Tập C12 bàn về chúng.

## Sách khác

[@odonnell2014, Sections 1.6 and 3.1 to 3.5] trình bày phép thử BLR, sự tập trung, thuật toán bậc thấp và phép tìm kiếm của Goldreich và Levin. Mục 4.5 của sách phát biểu và chứng minh định lý của Linial, Mansour và Nisan. Chương 7 của sách phát triển các phép thử cho hàm độc tài và ứng dụng của chúng cho các chứng minh chỉ được kiểm tra tại một ít chỗ.

Mathlib có khoảng cách Hamming `hammingDist`, trung bình của một đặc trưng `AddChar.expect_eq_ite`, và bất đẳng thức Hoeffding dưới tên `ProbabilityTheory.HasSubgaussianMGF.measure_sum_range_ge_le_of_iIndepFun` [@mathlib2026]. Phép thử BLR, phép tự sửa, sự tập trung phổ và các thuật toán học của chương này không có trong Mathlib.
