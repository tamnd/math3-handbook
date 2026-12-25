---
title: Quá trình Poisson
source: content/P4-stochastic-processes/05-poisson-processes/index.md
source_hash: "81f05029"
translator: agent
reviewed_by: ""
---

Clarke chia $144$ kilômét vuông ở phía nam London thành $576$ ô vuông, mỗi ô rộng một phần tư kilômét vuông. Ông đếm số bom bay rơi trúng từng ô [@clarke1946]. Có tất cả $537$ lần trúng, nên trung bình một ô có $\lambda = 537/576 \approx 0.9323$ lần trúng. Bảng dưới đây so sánh các số đếm với $576 \, e^{-\lambda} \lambda^k / k!$, tức là các con số mà phân phối Poisson với trung bình $\lambda$ dự đoán.

| số lần trúng $k$ | $0$ | $1$ | $2$ | $3$ | $4$ | từ $5$ trở lên |
| --- | --- | --- | --- | --- | --- | --- |
| số ô quan sát được | $229$ | $211$ | $93$ | $35$ | $7$ | $1$ |
| số ô dự đoán | $226.74$ | $211.39$ | $98.54$ | $30.62$ | $7.14$ | $1.57$ |

::: figure fig:ppp-opening {fig=p4-ppp-opening width=1.0}
Số ô vuông ở phía nam London có $k$ lần trúng, theo quan sát của Clarke và theo dự đoán của phân phối Poisson với trung bình $0.9323$.
:::

Chỉ một con số, là trung bình, đã dự đoán sáu lớp với sai lệch không quá sáu ô (@fig:ppp-opening). Các ô vuông là do Clarke chọn, còn bom thì không biết gì về chúng. Vì vậy một mô hình nên cho một số đếm Poisson trong mọi vùng, không chỉ trong các ô của ông. Có tồn tại một tập điểm ngẫu nhiên với tính chất này, cho một trung bình cho trước trong mỗi vùng, hay không? Nó có duy nhất không? Chương này trả lời “có” cho cả hai câu hỏi, trên đường thẳng, trong mặt phẳng và trên mọi không gian Ba Lan.

## Mục tiêu

Sau chương này, bạn có thể:

- dựng và mô phỏng một quá trình điểm Poisson với một cường độ σ-hữu hạn cho trước;
- thu hẹp, gộp, ánh xạ, tỉa và đánh dấu các quá trình Poisson, và tìm các cường độ mới;
- tính trung bình, phương sai và hàm đặc trưng của một tổng lấy trên các điểm;
- khớp một cường độ thay đổi theo thời gian với ngày tháng của các sự kiện;
- mô tả các quá trình Poisson phức hợp như các quá trình Lévy, và tính một xác suất phá sản;
- kiểm định các số đếm Poisson trên dữ liệu, và nói rõ kiểm định còn để ngỏ điều gì.

## Kiến thức cần có

Từ P1 bạn cần các phân phối Poisson, mũ và gamma (các Chương 5 và 6). Từ N6 bạn cần các độ đo σ-hữu hạn, các độ đo ảnh, các định lý hội tụ và định lý Tonelli (các Chương 2, 4, 6 và 7). Từ P3 bạn cần tính độc lập, luật mạnh, hàm đặc trưng, các hạch, các martingale dừng và quá trình Poisson trên đường thẳng (các Chương 3, 4, 6, 9, 10 và 12). Chương 1 của cuốn sách này cho các phân phối hữu hạn chiều của một quá trình và các họ độc lập.
