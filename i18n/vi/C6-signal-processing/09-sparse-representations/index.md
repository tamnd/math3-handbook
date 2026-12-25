---
title: "Biểu diễn thưa"
source: content/C6-signal-processing/09-sparse-representations/index.md
source_hash: "44f884a4"
translator: agent
reviewed_by: ""
---

Một tín hiệu gồm 256 mẫu tăng từ $0$ lên $2.4$, giảm xuống $-2$ rồi nhảy lên $3$ (@fig:sprs-coefficients). Ta giữ lại 20 hệ số lớn nhất của nó trong một cơ sở trực chuẩn và bỏ 236 hệ số còn lại. Trong cơ sở các mẫu, sai số bằng 92 phần trăm chuẩn của tín hiệu. Trong cơ sở Fourier nó là 20 phần trăm, và trong cơ sở Haar là 2.9 phần trăm.

::: figure fig:sprs-coefficients {fig=c6-sprs-coefficients width=0.95}
Bên trái: tín hiệu. Bên phải: độ lớn của 60 hệ số lớn nhất của nó trong ba cơ sở trực chuẩn, theo thứ tự giảm dần, trên thang lôgarit.
:::

Vậy một tín hiệu có thể cần ít số hạng trong một cơ sở và nhiều số hạng trong một cơ sở khác. Trước hết ta đo xem $k$ số hạng có thể làm tốt đến đâu, và ta loại bỏ nhiễu bằng cách bỏ các hệ số nhỏ. Sau đó ta rời khỏi các cơ sở trực chuẩn. Một họ vectơ lớn hơn cho nhiều cách viết một tín hiệu hơn, và ta tìm cách viết có ít số hạng nhất. Việc tìm này nói chung là khó. Hai phương pháp giải được nó khi không có hai vectơ nào gần như cùng phương: một phương pháp tham lam, và một quy hoạch tuyến tính. Cuối cùng ta học họ vectơ từ dữ liệu.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm xấp xỉ tốt nhất của một vectơ với $k$ số hạng và tìm một cận cho sai số của nó;
- so sánh cơ sở Haar và cơ sở Fourier trên các tín hiệu có bước nhảy;
- làm sạch một bản ghi có nhiễu bằng cách lấy ngưỡng, và giải thích cách chọn mức ngưỡng;
- tính spark và độ kết hợp của một ma trận, và quyết định một biểu diễn thưa có duy nhất hay không;
- thực hiện theo đuổi khớp trực giao bằng tay và bằng chương trình;
- viết theo đuổi cơ sở thành một quy hoạch tuyến tính, và dùng một chứng chỉ để chứng minh rằng một vectơ là nghiệm của nó;
- học một từ điển từ dữ liệu, và nói được phương pháp này bảo đảm điều gì.

## Kiến thức cần có

Từ A1 bạn cần bình phương tối thiểu (@thm:least-squares-unique) và không gian null (@def:null-space). Từ N7 bạn cần phép chiếu trực giao (@thm:hilb-decomposition), đẳng thức Parseval (@thm:hilb-parseval) và hệ Haar (@prop:hilb-haar-complete). Từ P1 bạn cần phân phối chuẩn (@def:normal-law) và cận cho xác suất của một hợp các biến cố (@thm:union-bound). Từ C4 bạn cần ngưỡng mềm (@def:prox-soft-thresholding) và quy hoạch tuyến tính (@def:lpsx-linear-program). @sec:sprs-uncertainty tiếp tục bất đẳng thức Donoho-Stark (@thm:uncp-donoho-stark).

Ở đây $\mathbb{K}$ là $\mathbb{R}$ hoặc $\mathbb{C}$, và $\langle u, v \rangle = \sum_i \overline{u_i} v_i$. Chuẩn $\lVert x \rVert$ không có chỉ số dưới là chuẩn Euclid. Một ma trận $A$ có $m$ hàng và $N$ cột $a_1, \dots, a_N$. Với một tập chỉ số $S$, $A_S$ là ma trận gồm các cột $a_j$ với $j \in S$, và $x_S$ gồm các thành phần của $x$ có các chỉ số này.
