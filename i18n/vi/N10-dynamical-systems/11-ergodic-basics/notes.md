---
title: Ghi chú
source: content/N10-dynamical-systems/11-ergodic-basics/notes.md
source_hash: "992dc6bb"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bản báo cáo của Poincaré về bài toán ba vật [@poincare1890] chứng minh rằng hầu hết mọi trạng thái của một hệ giữ nguyên thể tích đều quay lại gần chính nó, định lý hồi quy đầu tiên. Bohl [@bohl1909], Sierpiński [@sierpinski1910] và Weyl chứng minh độc lập với nhau, vào khoảng năm 1910, rằng $n\alpha$ trải đều modulo $1$. Bài báo của Weyl [@weyl1916] định nghĩa sự phân bố đều, chứng minh tiêu chuẩn bằng các tổng mũ và xét các đa thức. Cuốn sách của Birkhoff [@birkhoff1927] trình bày các tập cực tiểu và các chuyển động hồi quy, mà ông đã đưa ra năm 1912, và định lý hồi quy của @sec:erg-recurrence.

Von Neumann chứng minh định lý ergodic trung bình [@vonneumann1932a] bằng lý thuyết phổ của các toán tử unita. Birkhoff chứng minh định lý theo từng điểm [@birkhoff1931] vài tuần sau đó, và bài báo của ông được đăng trước. Krylov và Bogolyubov [@krylov1937] dựng các độ đo bất biến của một ánh xạ liên tục từ các giới hạn của các trung bình theo thời gian. Bài tổng quan của Oxtoby [@oxtoby1952] nghiên cứu các ánh xạ ergodic duy nhất và chứng minh sự tương đương với hội tụ đều của @thm:erg-unique-uniform. Benford [@benford1938] đếm các chữ số đầu trong hai mươi bảng số, từ diện tích các con sông tới số nhà trên phố. Kac [@kac1947] chứng minh bổ đề của ông về thời gian quay lại trung bình.

## Đi tiếp đến đâu

Chương 12 nghiên cứu các ánh xạ giữ nguyên diện tích, với chúng tích phân diện tích là bất biến và định lý hồi quy Poincaré áp dụng được. Các định lý ergodic cùng chứng minh của chúng, tính trộn và entropy của độ đo là chủ đề của N16. Ánh xạ Gauss dẫn tới lý thuyết mêtric của liên phân số, trong Chương 6 của N16.

## Sách khác

[@walters1982] là cuốn sách nhập môn chuẩn; Chương 6 của nó trình bày các độ đo bất biến của ánh xạ liên tục, tính ergodic duy nhất và tính cực tiểu. [@einsiedler2011] chứng minh các định lý ergodic và nghiên cứu ánh xạ Gauss và sự phân bố đều với cái nhìn hướng về lý thuyết số. [@kuipers1974] là tài liệu tham khảo về sự phân bố đều và độ lệch. [@katok1995, Chapters 4 and 11] trình bày sự hồi quy, sự phân bố đều và các đồng phôi đường tròn.

Trong Mathlib [@mathlib2026], `birkhoffSum` và `birkhoffAverage` là @def:erg-birkhoff-average, và `tendsto_birkhoffAverage_apply_sub_birkhoffAverage` là ước lượng @eq:erg-shift đứng sau @thm:erg-unique-uniform. `AddAction.IsMinimal` là @def:erg-minimal-set cho tác động của $\mathbb{Z}$. Mục Liên kết có `MeasureTheory.MeasurePreserving`, `Ergodic`, `AddCircle.ergodic_add_left` cho các phép quay, và định lý hồi quy Poincaré dưới dạng `MeasureTheory.MeasurePreserving.exists_mem_iterate_mem` và `MeasureTheory.Conservative.ae_mem_imp_frequently_image_mem`. @thm:erg-weyl và @thm:erg-krylov-bogolyubov chưa có trong Mathlib.
