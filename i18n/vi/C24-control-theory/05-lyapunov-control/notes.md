---
title: Ghi chú
source: content/C24-control-theory/05-lyapunov-control/notes.md
source_hash: "8dda39b0"
translator: agent
reviewed_by: ""
---

## Lịch sử

LaSalle công bố nguyên lý bất biến của ông năm 1960 [@lasalle1960]. Sontag chứng minh cái mà ông gọi là một dạng yếu của điều thường được gọi là nguyên lý bất biến LaSalle [@sontag1998, Section 5.7, p. 226]. Massera chứng minh định lý đảo cho tính ổn định tiệm cận năm 1956 [@massera1956], với một hàm $V$ trơn, và một hàm $V$ không bị chặn theo bán kính khi tính ổn định là toàn cục. Kurzweil mở rộng nó cho các trường liên tục [@kurzweil1963]. Sontag thuật lại cả hai kết quả trong phần ghi chú của Chương 5 trong sách của ông [@sontag1998, Section 5.10, pp. 258-259]. Bổ đề Barbalat bắt nguồn từ một bài báo của Barbălat năm 1959, và Farkas và Wegner trình bày nó, cùng với tài liệu dẫn đó, làm định lý đầu tiên của bài tổng quan của họ [@farkaswegner2016, Theorem 1].

Năm 1995 Sontag và Wang chứng minh rằng mỗi hệ ổn định từ đầu vào tới trạng thái có một hàm Lyapunov ISS trơn [@sontagwang1995], và bài tổng quan của Sontag phát biểu kết quả này [@sontag2008, Theorem 3.4, p. 179]. Năm 1983 Artstein chứng minh rằng một hàm Lyapunov điều khiển cho một luật điều khiển làm ổn định [@artstein1983]. Sontag tìm ra công thức phổ dụng của Mục 5.5 năm 1989 [@sontag1989]. Phần ghi chú của ông ghi công kết quả về các hàm Lyapunov điều khiển cho Artstein [@sontag1998, Section 5.10, p. 260]. Cùng trang đó nói rằng Brockett là người đầu tiên phát biểu điều kiện cần của Mục 5.7 [@brockett1983]. Trang đó cũng thuật lại một kết quả của Coron năm 1992: với một lớp lớn các hệ có các luật điều khiển làm ổn định trơn phụ thuộc vào thời gian. Tiêu đề bài báo của ông nêu tên các hệ điều khiển được không có trường trôi. Khi một hệ như vậy thỏa các giả thiết của @cor:lyct-driftless, không có luật điều khiển Lipschitz địa phương nào chỉ phụ thuộc vào trạng thái làm nó ổn định. Ở trang 259 Sontag ghi nhận rằng sách của Krstić, Kanellakopoulos và Kokotović trình bày phương pháp cuốn chiếu một cách có hệ thống. Việc đưa con lắc lên bằng năng lượng là chủ đề của một bài báo của Åström và Furuta [@astromfuruta2000].

Việc nghiên cứu các tập bất biến bắt nguồn từ Nagumo, người năm 1942 đã đưa ra các điều kiện cần và đủ cho tính bất biến của một tập. Ta chỉ biết bài báo này qua bài tổng quan của Ames và các đồng tác giả [@ames2019, Section I.A]. Các hàm chắn điều khiển và bài toán quy hoạch toàn phương lọc một luật điều khiển danh định đến từ bài báo của Ames, Xu, Grizzle và Tabuada năm 2017 [@ames2017].

## Đi tiếp đến đâu

Chương 6 tìm một độ lợi từ một phương trình Riccati, và nghiệm của phương trình đó cho một hàm Lyapunov bậc hai cho vòng kín. Chương 8 lại dùng các hàm Lyapunov cho các vòng có một phần tử phi tuyến. Mục 11.7 dựng các luật điều khiển phụ thuộc vào thời gian cho xe một bánh của @ex:lyct-unicycle, và nó chứng minh tác dụng của chúng bằng phần 3 của @thm:lyct-global. Bộ lọc an toàn của Mục 5.8 là một phép chiếu lên một nửa không gian, trường hợp đơn giản nhất của các bài toán quy hoạch toàn phương của C4.

## Sách khác

Chương 5 của sách của Sontag [@sontag1998] trình bày các hàm Lyapunov, các hàm Lyapunov điều khiển, công thức phổ dụng và điều kiện Brockett, gần với các Mục 5.2, 5.5 và 5.7. Bài tổng quan của Sontag [@sontag2008] trình bày sâu về tính ổn định từ đầu vào tới trạng thái. Sách của Coron [@coron2007] trình bày việc làm ổn định bằng các luật điều khiển phụ thuộc vào thời gian và các vật cản đối với các luật điều khiển liên tục.

Trong Mathlib [@mathlib2026], `omegaLimit` là tập $\omega$-giới hạn của một tập các điểm xuất phát dưới một ánh xạ của thời gian và trạng thái, với một bộ lọc trên thời gian. Với bộ lọc của $t \to \infty$ và một điểm xuất phát duy nhất, nó là tập các điểm giới hạn của @lem:lyap-limit-set. `Metric.infDist` là khoảng cách từ một điểm tới một tập, dùng để phát biểu kết luận của định lý LaSalle. `norm_le_gronwallBound_of_norm_deriv_right_le` là một dạng của bất đẳng thức Grönwall, với một đạo hàm bên phải; bước 4 của chứng minh của @thm:lyct-nagumo dùng dạng tích phân @lem:fbck-gronwall thay cho nó. `Real.sqrt_pos` và `Real.sq_sqrt` là các kết quả về căn bậc hai mà bài tập Lean cần. Mathlib không có hàm Lyapunov và không có hệ điều khiển, nên các định lý của chương này không gắn với Lean.
