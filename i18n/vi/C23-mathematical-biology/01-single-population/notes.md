---
title: Ghi chú
source: content/C23-mathematical-biology/01-single-population/notes.md
source_hash: "0e4afbe9"
translator: agent
reviewed_by: ""
---

## Lịch sử

Malthus mở đầu bài luận năm 1798 của ông bằng hai khẳng định. Khẳng định đầu là "Population, when unchecked, increases in a geometrical ratio" (dân số, khi không bị kìm hãm, tăng theo cấp số nhân) [@malthus1798, Chapter 1]. Đây là luật $g(x) = r$ của @sec:popu-growth-laws.

Năm 1838, Verhulst đề xuất rằng sự tăng trưởng chậm lại khi quần thể lớn lên, theo luật $p' = mp - np^2$ [@verhulst1838]. Ông chứng tỏ rằng ba quan sát xác định các hằng số, và ông so sánh đường cong với các số đếm của Pháp, Bỉ, hạt Essex và Nga. Ông viết rằng công trình của mình đã xong từ năm 1833.

Pearl và Reed khớp cùng đường cong đó với tổng điều tra dân số của Hoa Kỳ năm 1920 [@pearlreed1920]. Họ cho nó đi qua các số đếm của năm 1790, 1850 và 1910 [@pearlreed1920, page 283]. Họ đọc ra giới hạn "197,274,000 roughly" (khoảng 197 274 000) [@pearlreed1920, page 285] và một điểm uốn vào khoảng ngày 1 tháng 4 năm 1914 [@pearlreed1920, page 284]. @ex:popu-census lặp lại phép tính của họ với các số đếm của Cục Điều tra Dân số Hoa Kỳ [@census2002; @census2011].

Viết $y(s) = x(\tau s)/K - 1$ trong @eq:popu-hutchinson. Khi đó $y'(s) = -\alpha \, y(s - 1)(1 + y(s))$ với $\alpha = r\tau$, và đó là phương trình mà Wright nghiên cứu năm 1955 [@wright1955]. Theo van den Berg và Jaquette, Wright chứng minh rằng mọi nghiệm với $y > -1$ tiến tới $0$ khi $\alpha \le 3/2$. Năm 1962, Jones chứng minh rằng các nghiệm tuần hoàn dao động chậm tồn tại với mọi $\alpha > \pi/2$ [@vandenbergjaquette2018]. Bánhelyi, Csendes, Krisztin và Neumaier xử lý khoảng $[1.5, \pi/2 - \delta]$ với $\delta = 1.9633 \cdot 10^{-4}$ bằng một chứng minh có sự trợ giúp của máy tính [@banhelyi2014]. Van den Berg và Jaquette lấp khoảng trống cuối cùng gần $\pi/2$ bằng một nghiên cứu kỹ lưỡng về lân cận của rẽ nhánh Hopf [@vandenbergjaquette2018]. @thm:popu-delay-global chứng minh đầy đủ phần dễ hơn $\alpha \le 1$.

Ánh xạ Ricker được đặt tên theo một bài báo về đàn cá và sự bổ sung con non trong nghề cá [@ricker1954]. Phương trình Hutchinson được đặt tên theo một bài báo về các hệ nhân quả vòng trong sinh thái học [@hutchinson1948]. Chúng tôi chưa xem bản gốc của hai bài báo này, và cũng chưa xem bài báo của Ludwig, Jones và Holling về sâu cuốn chồi [@ludwigjonesholling1978]. Chúng tôi không khẳng định gì về nội dung của chúng ngoài tiêu đề.

## Đi tiếp đến đâu

Chương 2 ghép hai quần thể với nhau, một loài săn mồi và con mồi của nó hoặc hai loài cạnh tranh, và đường pha trở thành mặt phẳng pha. Chương 3 cho quần thể một cấu trúc tuổi, nên cỡ quần thể trở thành một vectơ và tốc độ tăng trưởng trở thành giá trị riêng lớn nhất của một ma trận. Quá trình sinh tử của @sec:popu-birth-death trở lại trong các chương về dịch bệnh ngẫu nhiên. Ở đó sự khởi đầu của một đợt dịch là một quá trình phân nhánh, và khả năng nó tắt là một xác suất tuyệt chủng.

## Đọc thêm

Tập đầu của Murray [@murray2002] là một nhập môn về toán sinh học. Sách của Smith [@smith2011] là một giáo trình đầu tiên về phương trình vi phân có trễ với các ứng dụng vào khoa học sự sống. Bài báo của Cull [@cull1981] bàn về tính ổn định toàn cục của các mô hình quần thể. Bài báo năm 1948 của Kendall [@kendall1948] bàn về quá trình sinh tử tổng quát. Bài tổng quan của May [@may1976] bàn về các mô hình toán học đơn giản mà động lực của chúng có thể phức tạp.

## Lean

Hình nêm của @lem:popu-ricker-wedge dựa vào chuỗi của $\ln(1 + y) - \ln(1 - y)$, mà Mathlib có dưới tên `Real.hasSum_log_sub_log_of_abs_lt_one`. Cùng với `sum_le_hasSum`, nó cho trường hợp $r = 2$ của bổ đề, trong @exr:popu-lean. Bất đẳng thức $e^y \ge e y$ của @exr:popu-delay-oscillation suy ra từ $e^{y - 1} \ge y$, tức là `Real.add_one_le_exp`. Tính đơn điệu của một hàm có đạo hàm $\ge 0$ là `monotoneOn_of_deriv_nonneg`. Chúng tôi không biết có phương trình logistic, phương trình có trễ hay quá trình sinh tử nào trong Mathlib [@mathlib2026].
