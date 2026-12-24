---
title: "Phương pháp đa thức và bài toán tập mũ"
source: content/D7-extremal-combinatorics/09-polynomial-method/index.md
source_hash: "73bb34f2"
translator: agent
reviewed_by: ""
---

Một bộ bài có 81 lá. Mỗi lá bài vẽ một trong ba hình, với một trong ba màu, theo một trong ba kiểu tô, và hình đó được lặp lại một, hai hoặc ba lần. Mỗi tổ hợp xuất hiện đúng một lần. Ba lá bài tạo thành một đường thẳng nếu ở mỗi đặc điểm trong bốn đặc điểm, chúng giống nhau cả ba hoặc đôi một khác nhau. Có thể đặt nhiều nhất bao nhiêu lá bài lên bàn mà không có đường thẳng nào?

@fig:capm-opening vẽ các lá bài thành các điểm và cho một cách chọn 20 lá bài không có đường thẳng nào. Với 21 lá bài thì luôn có một đường thẳng. Khi có nhiều đặc điểm hơn, người ta chỉ biết câu trả lời chính xác cho đến sáu đặc điểm.

::: figure fig:capm-opening {fig=d7-capm-opening width=1}
Các điểm $(x_1, x_2, x_3, x_4)$ có tọa độ $0, 1, 2$ modulo 3. Có 81 điểm như vậy. Hai số $x_1$ và $x_2$ chọn ô vuông, còn vị trí trong ô vuông được cho bởi $x_3$ (sang phải) và $x_4$ (lên trên). Trên mỗi trục, thứ tự là $2, 0, 1$. Các điểm lớn, gồm 20 điểm, là các nghiệm của $x_1^2 + x_2^2 + x_3^2 = x_4^2$ khác gốc tọa độ. Không có ba điểm nào trong số đó tạo thành một đường thẳng.
:::

Với $n$ đặc điểm, có $3^n$ lá bài. Trong nhiều năm, không ai chứng minh được rằng một tập không chứa đường thẳng có không quá $2.99^n$ lá bài. Tháng 5 năm 2016, hai chứng minh xuất hiện cách nhau vài ngày, cả hai đều ngắn và đều dùng đa thức. Chúng dùng một ý tưởng mà E. Croot, V. Lev và P. Pach đã công bố trước đó trong cùng tháng. Cận thu được là $2.7552^n$.

Chương này dạy cách dùng đa thức như vậy. Ta chuyển một câu hỏi về các tập hữu hạn thành một phát biểu về một đa thức bậc thấp, rồi đếm các đơn thức của đa thức đó. Phương pháp này cũng cho những chứng minh ngắn của các kết quả về siêu phẳng, về đồ thị và về hoa hướng dương.

## Mục tiêu

Học xong chương này, bạn có thể:

- phát biểu Nullstellensatz tổ hợp với hai điều kiện của nó, và dùng nó để chứng minh rằng một hệ điều kiện có nghiệm;
- tìm một đồ thị con chính quy bậc 3 trong một đồ thị có bậc trung bình lớn hơn 4 và bậc lớn nhất là 5, bằng các phương trình modulo 3;
- viết một hàm ba biến thành một tổng các lát, và tính hạng lát của một hàm đường chéo;
- chứng minh rằng một tập không chứa đường thẳng trong $\mathbb{F}_3^n$ có không quá $2.7552^n$ điểm, và một họ các tập con của $[n]$ không chứa hoa hướng dương có ba cánh có không quá $(1.89 + o(1))^n$ thành viên;
- dựng các tập lớn không chứa đường thẳng từ các tập nhỏ, và nói rõ tốc độ nào đã được chứng minh, tốc độ nào mới chỉ được tuyên bố;
- tìm các tập lớn nhất trong không gian 1, 2 và 3 chiều bằng một chương trình, và chứng minh giá trị 9 bằng tay.

## Kiến thức cần có

Bạn cần đại số tuyến tính trên [[field|trường]] $\mathbb{F}_p$ gồm các số nguyên modulo một số nguyên tố $p$ (@sec:other-fields): không gian con, số chiều và [[rank-of-matrix|hạng]]. Bạn cũng cần các đa thức nhiều biến. @sec:capm-sunflowers dùng định nghĩa của [[sunflower|hoa hướng dương]] (@def:kkc-sunflower) và lấp một chỗ trống mà @sec:sunf-cube để lại. Chương này không cần gì từ Chương 8, mặc dù cả hai chương đều chuyển tổ hợp thành đại số tuyến tính.

Chữ $p$ là một số nguyên tố, và $F$ là một trường. Chữ $n$ là số chiều của không gian $\mathbb{F}_p^n$, hoặc là kích thước của tập nền $[n]$. Hàm $\log$ là lôgarit tự nhiên.
