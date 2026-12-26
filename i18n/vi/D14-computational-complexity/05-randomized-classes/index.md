---
title: "Các lớp ngẫu nhiên hóa: BPP, RP và ZPP"
source: content/D14-computational-complexity/05-randomized-classes/index.md
source_hash: "da862c87"
translator: agent
reviewed_by: ""
---

Một người đi xuất phát từ một đầu của một dãy gồm $30$ phòng. Người đi không có bản đồ và không nhớ mình đã đi qua những phòng nào. Trong mỗi phòng, người đi tung hai đồng xu: một trong bốn kết quả đưa người đi sang trái, một kết quả đưa người đi sang phải, và với hai kết quả còn lại người đi đứng yên. @fig:bppr-walk cho thấy người đi có thể ở đâu sau $1000$ bước: xác suất ở mỗi phòng gần như bằng nhau, nằm giữa $0.029$ và $0.038$.

::: figure fig:bppr-walk {fig=d14-bppr-walk width=0.95}
Xác suất để người đi ở trong mỗi phòng trong $30$ phòng, sau $0$, $10$, $100$ và $1000$ bước. Đường nét đứt là giá trị $\frac{1}{30}$. Các trục tung có thang khác nhau. Ở một đầu của dãy, một bước đi ra ngoài dãy được thay bằng việc đứng yên.
:::

Vậy một máy có đồng xu và gần như không có bộ nhớ tìm được mọi phòng có thể tới được, với một xác suất sai nhỏ. Chương này hỏi những máy như vậy làm được gì, và hỏi xem các đồng xu có thật sự cần thiết hay không.

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa các lớp $\mathrm{RP}$, $\mathrm{BPP}$, $\mathrm{ZPP}$ và $\mathrm{PP}$ qua sai số của các máy tung đồng xu, và so sánh các lớp này với $\mathrm{NP}$ và $\mathrm{PSPACE}$;
- làm cho sai số nhỏ theo hàm mũ bằng cách bỏ phiếu, và đếm số lần chạy;
- kiểm tra xem một mạch số học có tính đa thức $0$ hay không;
- chứng minh rằng $\mathrm{BPP}$ nằm trong mức thứ hai của hệ phân cấp đa thức;
- tìm một đường đi trong một đồ thị vô hướng bằng bước ngẫu nhiên trong không gian lôgarit;
- dùng các trị riêng của một đồ thị chính quy để đếm các cạnh giữa hai tập đỉnh;
- dựng một đồ thị giãn nở với mỗi số đỉnh, kèm chứng minh.

## Kiến thức cần có

Bạn cần các máy và các đồng hồ của Chương 1, không gian lôgarit của Chương 3, và hệ phân cấp của Chương 4 cho @sec:bppr-sigma-two. Các cận cho tổng có trong P1 (Chương 4 và 10). Các mục từ 5.6 đến 5.8 dùng các trị riêng của ma trận đối xứng (A1, Chương 12).
