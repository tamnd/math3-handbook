---
title: "Ghi chú"
source: content/D14-computational-complexity/01-time-hierarchy/notes.md
source_hash: "8bc1f34f"
translator: agent
reviewed_by: ""
---

## Lịch sử

J. Hartmanis và R. E. Stearns khai sinh môn học này bằng một bài báo năm 1965 [@hartmanis1965]. Bài báo này định nghĩa các lớp thời gian, chứng minh định lý tăng tốc tuyến tính, và cho một định lý phân cấp đầu tiên, trong đó cận lớn có cấp độ lớn bằng bình phương của cận nhỏ. Cùng năm đó, F. C. Hennie chứng minh rằng các máy một băng cần thời gian cỡ $n^2$ cho một số tập đơn giản [@hennie1965]. Phép mô phỏng năm 1966 của Hennie và Stearns giảm bình phương xuống còn một lôgarit [@henniestearns1966]. A. Cobham đề nghị vào năm 1965 việc nghiên cứu lớp các hàm tính được trong thời gian đa thức [@cobham1965].

M. Blum xét mọi độ đo chi phí cùng một lúc, bằng hai tiên đề, và ông chứng minh định lý tăng tốc trong khuôn khổ này [@blum1967].

Định lý phân cấp cho thời gian không tất định có nhiều chứng minh. S. A. Cook chứng minh $\mathrm{NTIME}(n^a) \neq \mathrm{NTIME}(n^b)$ với $1 \leq a < b$ bằng phương pháp chèn thêm ký hiệu [@cook1973a]. J. I. Seiferas, M. J. Fischer và A. R. Meyer tìm ra định lý tổng quát [@seiferas1978], và S. Žák cho một chứng minh ngắn của định lý đó với một đường chéo trì hoãn [@zak1983]. Chứng minh trong chương này, với một cây các lựa chọn, lấy từ bài báo năm 2011 của L. Fortnow và R. Santhanam [@fortnowsanthanam2011].

## Đi tiếp từ đây

Chương 2 và Chương 6 dùng các máy lãng quên, Chương 3 chứng minh một định lý phân cấp cho bộ nhớ, và Chương 9 thêm các lời sấm. Chương 11 dùng hệ phân cấp cho thời gian không tất định để chứng minh các cận dưới cho mạch.

Vào ngày 24 tháng 12 năm 2026, người ta vẫn chưa biết lôgarit trong @thm:tihi-hennie-stearns có cần thiết hay không. Một máy phổ dụng chỉ mất thêm một hệ số hằng số sẽ cho một định lý phân cấp tinh hơn.

## Sách khác

[@arora2009, Chương 1 và 3] có máy phổ dụng với các vùng và các định lý phân cấp. [@sipser2013, Chương 9] chứng minh các định lý phân cấp cho máy một băng, chậm rãi và với nhiều ví dụ. Bài tổng quan [@fortnow2009] kể lại bốn mươi năm đầu tiên của câu hỏi về $\mathrm{P}$ và $\mathrm{NP}$.
