---
title: "Tính toán"
source: content/C7-combinatorial-optimization/04-flows-cuts/09-fcut-computing.md
source_hash: "d353ed05"
translator: agent
reviewed_by: ""
---

Một luồng có giá trị 3 và một lát cắt có khả năng thông qua 3 chứng minh cho nhau. Gói chương trình `examples/C7/flows` trả về những cặp như thế, và các hàm nhỏ kiểm tra chúng: một luồng với một lát cắt cho giá trị lớn nhất, một luồng với các giá cho chi phí nhỏ nhất. Mọi số đều là số nguyên.

| bài toán | chứng chỉ | số bước |
| --- | --- | --- |
| luồng lớn nhất, đẩy và gán nhãn lại | một lát cắt | $O(n^2 m)$ |
| luồng rẻ nhất có giá trị $k$ | các giá | $O(k(n^2 + m))$, dữ liệu nguyên |
| luồng rẻ nhất, theo trung bình nhỏ nhất | các giá | $O(n^2 m^3 \log n)$ |
| cây Gomory-Hu | $n - 1$ luồng | $n - 1$ luồng |
| lát cắt cực tiểu toàn cục | $n - 1$ luồng từ một đỉnh, nhưng thuật toán này không tạo ra chúng | $O(n^3)$ |

Với hàng cuối cùng, các phép thử so sánh với một danh sách mọi lát cắt của các đồ thị ngẫu nhiên nhỏ.

## Đẩy và gán nhãn lại so với Dinitz

Các cận so với những lần chạy thật thì thế nào? Ta đếm số lần một chương trình xem một cung thặng dư. Các *mạng ngẫu nhiên* có năm cung ra khỏi mỗi đỉnh. Các *lưới* có $k$ hàng và $k$ cột, với các cung sang phải, lên trên và xuống dưới, và dẫn từ cột đầu tiên đến cột cuối cùng. Các khả năng thông qua là ngẫu nhiên từ 1 đến 100. Mỗi con số là tổng trên mười mạng.

| mạng | số đỉnh | Dinitz | vào trước, ra trước | cao nhất | cao nhất, có khoảng trống |
| --- | --- | --- | --- | --- | --- |
| ngẫu nhiên | 102 | 75977 | 436741 | 430644 | 58131 |
| ngẫu nhiên | 198 | 161733 | 6726362 | 6698917 | 160709 |
| ngẫu nhiên | 402 | 322881 | 18597587 | 18520774 | 360385 |
| lưới | 102 | 110415 | 202561 | 178181 | 35310 |
| lưới | 198 | 277203 | 1493563 | 1607523 | 122957 |
| lưới | 402 | 933259 | 3992700 | 4155252 | 256831 |

Mọi con số đều thấp hơn $n^2 m$ rất nhiều. Không có quy tắc khoảng trống, thuật toán đẩy và gán nhãn lại thua thuật toán Dinitz ở mọi nơi, dù cận của nó với quy tắc đỉnh cao nhất là tốt hơn. Phần nước không thể tới $t$ leo từng bậc một lên đến độ cao $n$. Có quy tắc khoảng trống, nó thắng trên các lưới, còn trên các mạng ngẫu nhiên thì hai thuật toán gần như ngang nhau. *Một cận cho trường hợp xấu nhất không nói chương trình nào nhanh hơn trên dữ liệu của bạn.* Việc tìm đỉnh cao nhất không được tính vào.

## Một cây và nhiều lần chạy

Trên 100 đồ thị ngẫu nhiên có nhiều nhất chín đỉnh, các phép thử so sánh mỗi cặp và mỗi cạnh của cây các lát cắt với danh sách mọi lát cắt.

Với phép co, chúng tôi đã chạy 100000 lần trên bản đồ. Lát cắt tốt nhất quanh D, F, G xuất hiện 27518 lần, tức là trong $27.5$ phần trăm số lần chạy. Cận của @thm:fcut-karger là $1/28$, hay $3.6$ phần trăm. Trên chu trình có tám đỉnh, cận này là chính xác theo @ex:fcut-cycle-cuts. Ở đó, một lát cắt cố định xuất hiện 3519 lần, và $100000/28$ vào khoảng 3571.

## Thời gian gần tuyến tính

Mọi cận của chương này đều là những tích như $n^2 m$, lớn hơn nhiều so với kích thước của đầu vào. Năm 2022, Chen, Kyng, Liu, Peng, Probst Gutenberg và Sachdeva đưa ra một thuật toán tìm được một luồng lớn nhất chính xác, và cả một luồng có chi phí nhỏ nhất chính xác, trong $m^{1 + o(1)}$ bước [@chen2022; @chen2025]. Các nhu cầu, chi phí và khả năng thông qua phải là số nguyên bị chặn bởi một đa thức theo kích thước của mạng, và thuật toán dùng các lựa chọn ngẫu nhiên. Một phiên bản không có lựa chọn ngẫu nhiên ra đời năm 2023 [@vandenbrand2023]. Ta phát biểu điều này và không dùng nó ở đâu cả. Như trong @sec:fcut-mean-cycle, luồng được dựng từ nhiều chu trình tốt, và một cấu trúc dữ liệu tìm mỗi chu trình trong trung bình $m^{o(1)}$ bước.

::: check chk:fcut-computing
1. Một chương trình trả về một luồng có chi phí mà không có các giá. Làm sao tìm được các giá để thử, và việc đó tốn bao nhiêu?
2. Trên lưới có 402 đỉnh, thuật toán Dinitz xem nhiều cung hơn bao nhiêu lần so với thuật toán đẩy và gán nhãn lại với quy tắc đỉnh cao nhất và quy tắc khoảng trống?
3. Một bộ kiểm tra phải so sánh hai số nào để chấp nhận một luồng lớn nhất?
:::
