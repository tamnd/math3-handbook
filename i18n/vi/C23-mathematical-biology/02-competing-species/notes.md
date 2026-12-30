---
title: Ghi chú
source: content/C23-mathematical-biology/02-competing-species/notes.md
source_hash: "1df9432f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Gause viết rằng năm 1926 Volterra đã đưa ra các phương trình của hai loài cạnh tranh một nguồn thức ăn chung [@gause1934, page 49]. Ông ghi công các phương trình của một vật săn mồi và con mồi của nó cho Lotka và, một cách độc lập, cho Volterra [@gause1934, page 51]. Các thí nghiệm của chính ông với *Paramecium* để kiểm tra các phương trình này chiếm Chương V của sách ông, và @sec:lvco-opening dùng các trang 97 tới 103 của chương ấy.

Bản tóm tắt của Holling mô tả đáp ứng chức năng là đáp ứng của lượng con mồi mà từng vật săn mồi ăn đối với các thay đổi của mật độ con mồi [@holling1959]. Tiêu đề bài báo năm 1971 của Rosenzweig gọi tên nghịch lý làm giàu, và bản tóm tắt của nó nói về sáu mô hình khai thác giữa các bậc dinh dưỡng trong một hệ sinh thái hai loài [@rosenzweig1971]. Hsu, Hubbell và Waltman nghiên cứu hai vật săn mồi có đáp ứng bão hòa trên một con mồi [@hsuhubbellwaltman1978]. Cheng chứng minh tính duy nhất của một chu trình giới hạn cho một con mồi logistic và một vật săn mồi có đáp ứng kiểu Michaelis-Menten [@cheng1981].

May và Leonard nghiên cứu ba loài cạnh tranh trong các phương trình Lotka-Volterra, và bản tóm tắt của họ báo cáo "nonperiodic population oscillations of bounded amplitude but ever increasing cycle time" (các dao động quần thể không tuần hoàn, có biên độ bị chặn nhưng chu kỳ ngày càng tăng) [@mayleonard1975], và đó là hiệu ứng của @fig:lvco-times. Hirsch chứng minh rằng các tập giới hạn của các hệ cạnh tranh và hợp tác trong $n$ chiều không phức tạp hơn các tập bất biến trong số chiều ít hơn một [@hirsch1982].

Tiêu đề của bốn bài báo nữa thuộc về đây. Đó là nghiên cứu bằng đồ thị về vật săn mồi và con mồi của Rosenzweig và MacArthur [@rosenzweigmacarthur1963] và ghi chú của Smale về các phương trình của các loài cạnh tranh [@smale1976]. Hai bài còn lại là bài báo của Goh về tính ổn định toàn cục trong các hệ nhiều loài [@goh1977], và bài của Armstrong và McGehee về sự loại trừ cạnh tranh [@armstrongmcgehee1980]. Chúng tôi chưa xem bốn bài báo này, và chúng tôi không khẳng định gì về nội dung của chúng ngoài tiêu đề.

## Đi tiếp đến đâu

Chương 3 cho một quần thể một cấu trúc tuổi, và tốc độ tăng trưởng trở thành giá trị riêng lớn nhất của một ma trận. Chương 9 cho các quần thể di chuyển trong không gian bằng khuếch tán. Các hệ của @sec:lvco-averages trở lại trong các phương trình nhân bản của các trò chơi tiến hóa trong C21, nơi oẳn tù tì cho một chu trình dị luân như trong @sec:lvco-may-leonard.

## Đọc thêm

Theo mô tả của nhà xuất bản, Hofbauer và Sigmund [@hofbauersigmund1998] bàn về các phương trình nhân bản và các tương tác giữa các loài trong các quần xã sinh thái, và Smith và Waltman [@smithwaltman1995] bàn về bình nuôi cấy liên tục như một mô hình cạnh tranh. Tập đầu của Murray [@murray2002] là một nhập môn về toán sinh học.

## Lean

@exr:lvco-lean-identity kiểm tra đẳng thức đa thức đứng sau @lem:lvco-cyclic-identity bằng tactic `ring` của Mathlib [@mathlib2026]. Cận $V \ge 0$ của @eq:lvco-volterra-function đến từ $\ln u \le u - 1$, tức là `Real.log_le_sub_one_of_pos`, và Mathlib có tập $\omega$-giới hạn của một dòng dưới tên `omegaLimit`. Chúng tôi không biết có hệ Lotka-Volterra, hàm Dulac hay nguyên lý LaSalle nào trong Mathlib.
