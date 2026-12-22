---
title: Cách dựng chuyển động Brown
source: content/P4-stochastic-processes/10-brownian-construction/index.md
source_hash: "f55ed9f1"
translator: agent
reviewed_by: ""
---

Máy tính vẽ một quỹ đạo Brown tại hữu hạn thời điểm rồi nối các điểm lại. @fig:bmc-opening vẽ một quỹ đạo mô phỏng với $16$, $256$ và $65\,536$ bước. Lưới càng mịn thì càng hiện ra nhiều chi tiết, và các bước càng nhỏ đi. Các hình gợi ý rằng ở giới hạn ta có một đường cong liên tục.

::: figure fig:bmc-opening {fig=p4-bmc-opening width=1.0 panels=3}
Một quỹ đạo Brown mô phỏng trên ba lưới, với hạt giống numpy $2$. Quỹ đạo được vẽ tại các thời điểm $k 2^{-n}$ với (a) $n = 4$, (b) $n = 8$ và (c) $n = 16$. Các giá trị tại các thời điểm của lưới thô là như nhau trong cả ba ô.
:::

Một hình vẽ trên lưới không phải là một chứng minh. Các phân phối của các giá trị tại hữu hạn thời điểm không quyết định được các quỹ đạo có liên tục hay không. Chương 1 đã dừng lại ở đó: quá trình của nó có các phân phối đúng, nhưng về các quỹ đạo của nó thì ta không biết gì.

Chương này lấp khoảng trống đó. Công cụ chính là một định lý của Kolmogorov và Chentsov. Nếu các số gia của một quá trình đủ nhỏ theo trung bình, thì có thể sửa quá trình trên các tập có độ đo không để các quỹ đạo của nó liên tục. Cùng với Chương 1, định lý này cho ta chuyển động Brown, và nó cho biết các quỹ đạo có thể gồ ghề đến mức nào. Một chuỗi ngẫu nhiên các hàm sin cho ta chuyển động Brown thêm một lần nữa. Cùng phương pháp đó áp dụng được trong nhiều chiều, cho các mặt ngẫu nhiên và cho các quá trình Gauss khác.

Các ví dụ Go nêu một hạt giống $s$ cho bộ sinh `rand.New(rand.NewPCG(s, 2026))` của Go. Các chương trình vẽ hình dùng bộ sinh của numpy.

## Mục tiêu

Sau chương này, bạn có thể:

- nói khi nào hai quá trình là bản sửa đổi của nhau, khi nào chúng không phân biệt được, và nhờ quỹ đạo liên tục mà đi từ điều đầu đến điều sau;
- kiểm tra điều kiện mômen của định lý Kolmogorov-Chentsov và đọc ra các bậc Hölder của các quỹ đạo;
- dựng chuyển động Brown từ các phân phối hữu hạn chiều của nó, và từ một chuỗi sin ngẫu nhiên;
- chứng minh rằng các quỹ đạo liên tục Hölder với mọi bậc nhỏ hơn $\frac12$, và không liên tục Hölder trên khoảng nào với bậc lớn hơn $\frac12$;
- làm việc với chuyển động Brown trong $\mathbb{R}^d$ và với các tập Borel của không gian các quỹ đạo liên tục;
- tìm các bản sửa đổi liên tục của các trường Gauss như tấm Brown.

## Kiến thức cần có

Từ P1 bạn cần bổ đề Borel-Cantelli thứ nhất (Chương 2). Từ P3 bạn cần chuyển động Brown, cách dựng của Lévy và biến phân bậc hai (Chương 13), và vectơ Gauss (Chương 7). Từ Chương 1 của tập này bạn cần định lý mở rộng và các giới hạn của σ-đại số tích. Từ N3 bạn cần hội tụ đều, phép mở rộng các ánh xạ liên tục đều và tính trù mật của các đa thức lượng giác. @exr:bmc-chentsov1956 dùng tính chặt và định lý Prokhorov (P3, Chương 5).
