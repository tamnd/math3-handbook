---
title: "Martingale thời gian liên tục, tính Markov mạnh và nguyên lý phản xạ"
source: content/P4-stochastic-processes/12-continuous-martingales/index.md
source_hash: "928d7eb8"
translator: agent
reviewed_by: ""
---

Một quỹ đạo ngẫu nhiên ở lại giữa hai mức bao lâu, và nó đến mức nào trước? Nó lên cao đến đâu trong một giờ, và nó bằng không lần cuối vào lúc nào? Mỗi câu hỏi nói về một thời điểm ngẫu nhiên. Chương này xây dựng các công cụ cho những thời điểm như vậy: martingale thời gian liên tục, phép dừng tùy chọn và tính Markov mạnh. @fig:ctm-map cho thấy sơ đồ.

Phần lớn lý thuyết chuyển từ P3 sang thời gian liên tục bằng cách lấy giới hạn trên các lưới nhị phân. Công việc mới nằm ở các điều kiện. Các quỹ đạo cần liên tục phải, và ta phải quyết định xem khoảnh khắc ngay sau $t$ có thuộc về quá khứ tại $t$ hay không.

::: figure fig:ctm-map {fig=p4-ctm-map width=1.0}
Sơ đồ của chương. Hàng trên là các công cụ, hàng dưới là các kết quả về chuyển động Brown. Một mũi tên có nghĩa là “được dùng cho”. Trong các công cụ khác, tính Markov mạnh chỉ cần đến các thời điểm dừng của @sec:ctm-filtrations. Chứng minh trong @sec:ctm-dynkin rằng chuyển động Brown tiến ra vô cùng khi $d \ge 3$ cũng dùng tính Markov mạnh.
:::

Các ví dụ Go nêu một hạt giống $s$ cho bộ sinh `rand.New(rand.NewPCG(s, 2026))` của Go. Các chương trình vẽ hình dùng bộ sinh của numpy.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định một thời điểm ngẫu nhiên có phải là thời điểm dừng hay không, và đối với bộ lọc nào;
- nói khi nào một martingale có một bản sửa đổi càdlàg, và dùng các bất đẳng thức Doob cùng phép dừng tùy chọn cho nó;
- tính xác suất thoát và thời gian thoát trung bình của một chuyển động Brown có độ trôi;
- cho một chuyển động Brown bắt đầu lại tại một thời điểm dừng, và phản xạ nó tại đó;
- tìm phân phối của cực đại, của các thời điểm chạm mức và của không điểm cuối cùng trước một thời điểm cố định;
- dùng công thức Dynkin để quyết định chuyển động Brown có quay lại hay không, theo từng số chiều.

## Kiến thức cần có

Từ P3 bạn cần martingale thời gian rời rạc với [[optional-stopping-theorem|định lý dừng tùy chọn]] (Chương 10), tính khả tích đều và các lần vượt lên (Chương 11), và [[brownian-motion|chuyển động Brown]] (Chương 13). Từ cuốn sách này bạn cần ma trận Q của Chương 6 cho một phép so sánh, chuyển động Brown nhiều chiều (@def:bmc-brownian-rd), và luật Blumenthal của Chương 11. Các chứng minh còn dùng định lý Vitali và phép lấy đạo hàm dưới dấu tích phân (N6, Chương 6) cùng với cầu Brown (Chương 9). Phần mở đầu dùng bài toán phá sản của con bạc trong P1, và một hệ quả dùng một kết quả về các tập hoàn hảo từ N3. Một bài tập dùng các quá trình Lévy (Chương 5). Chỉ mục cuối cần đến các hàm điều hòa (N5, Chương 8).
