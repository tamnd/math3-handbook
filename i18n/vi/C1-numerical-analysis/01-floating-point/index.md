---
title: Số học dấu phẩy động và sai số làm tròn
source: content/C1-numerical-analysis/01-floating-point/index.md
source_hash: "6c267e0e"
translator: agent
reviewed_by: ""
---

Một máy tính giữ một tập hữu hạn các số với một số cố định chữ số nhị phân, và thay mọi số thực khác bằng một số gần nó trong tập này. @fig:flp-opening cho thấy một tập như vậy cho một định dạng đồ chơi với ba chữ số nhị phân.

::: figure fig:flp-opening {fig=c1-flp-opening width=0.95}
Các số dương của một hệ dấu phẩy động đồ chơi với cơ số 2, ba chữ số nhị phân và các số mũ $-1, 0, 1, 2$. Khoảng cách gấp đôi từ một khoảng $[2^e, 2^{e + 1})$ sang khoảng kế tiếp. Các điểm rỗng dưới $1/2$ là các số dưới chuẩn. Các mũi tên chỉ phép làm tròn đến số gần nhất: $2.7$ đi đến $2.5$, và trường hợp hòa $5.5$ đi đến $6$, số có chữ số nhị phân cuối là chẵn.
:::

Mọi phương pháp số đều chạy trên các số như vậy, nên mọi kết quả đều mang sai số làm tròn. Một lần làm tròn thay đổi một số nhiều nhất khoảng một phần $10^{16}$, nhưng một số phép tính làm các sai số tăng lên đến khi không còn chữ số đúng nào. Chương này chứng minh một mô hình cho sai số của mỗi phép toán, chặn sai số của tổng và của đa thức, và chỉ ra cách triệt tiêu và các hệ thức truy hồi không ổn định phá hủy độ chính xác. Sau đó số điều kiện của một bài toán và sai số ngược của một phương pháp cho biết lỗi nằm ở bên nào trong hai bên.

Các khối thuật toán của tập sách này đếm từ 1, còn các chương trình Go đếm từ 0. Các chương trình nằm trong `examples/C1/`, và mỗi hình được vẽ bởi một chương trình trong `figs/C1/` có kiểm tra các con số của nó.

## Mục tiêu

Học xong chương này, bạn có thể:

- mô tả một hệ dấu phẩy động bằng cơ số, độ chính xác và miền số mũ của nó, và nêu các tham số của độ chính xác đơn và độ chính xác kép IEEE;
- tìm đơn vị làm tròn, khoảng cách $\operatorname{ulp}(x)$ cạnh một số, và miền của các số chuẩn và các số dưới chuẩn;
- chứng minh cận $\operatorname{fl}(x) = x(1 + \delta)$, $\lvert \delta \rvert \le u$, và dùng mô hình chuẩn để chặn sai số của một chuỗi phép toán;
- chặn sai số của phép cộng đệ quy, phép cộng theo cặp và phép cộng có bù, và chọn một phương pháp cộng;
- tìm sự triệt tiêu trong một công thức và viết lại công thức để tránh nó;
- tính số điều kiện tương đối của một bài toán, và phân biệt sai số thuận với sai số ngược;
- tính giá trị một đa thức bằng lược đồ Horner với một cận cho sai số của nó.

## Kiến thức cần có

Từ N1, bạn cần các số dấu phẩy động của `float64` và cận làm tròn $\operatorname{fl}(x) = x(1 + \delta)$ (@def:num-float, @prop:num-rounding, @rem:num-ieee, @pit:num-equality), và định lý Taylor. Từ A1, bạn cần [[round-off-error|sai số làm tròn]] và [[condition-number|số điều kiện]] của một ma trận. Từ A2, bạn cần [[machine-epsilon|epsilon máy]], hằng số $\gamma_n$ của @lem:nla-gamma, sai số của một tích vô hướng (@prop:nla-dot) và [[backward-stability|tính ổn định ngược]] (@def:nla-backward-stable). Chương này chứng minh lại, ở dạng sắc hơn, một vài sự kiện trong số đó mà nó dùng.
