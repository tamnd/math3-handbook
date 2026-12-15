---
title: Định lý Taylor
source: content/N1-calculus/09-taylor/index.md
source_hash: "2562e724"
translator: agent
reviewed_by: ""
---

Một máy tính bỏ túi phải trả về $\sqrt{1.1}$ hay $\sin 0.5$, nhưng phần cứng của nó chỉ có thể cộng và nhân. Vì vậy nó thay hàm số bằng một đa thức gần với hàm đó ở gần một điểm, và nó cần một chặn cho sai số. Tiếp tuyến của Chương 7 là một đa thức như vậy, có bậc 1. Chương này xét các đa thức bậc cao hơn, trùng với hàm số và $n$ đạo hàm đầu tiên của nó tại điểm đó. @fig:tay-polys-exp cho thấy các đa thức này đối với hàm mũ: khi bậc tăng, các đa thức bám theo đồ thị trên một khoảng dài hơn.

::: figure fig:tay-polys-exp {fig=n1-taylor-polys-exp width=0.8}
Đồ thị của $\exp$ trên $[-3, 2.5]$, màu đen, và các đa thức Taylor $T_1, \dots, T_5$ của nó tại 0, vẽ bằng màu. Gần 0, tất cả chúng đều gần $\exp$. Các đa thức bậc cao hơn ở gần $\exp$ trên một khoảng dài hơn.
:::

Định lý Taylor cho biết đa thức cách hàm số bao xa. Sai số có dạng của số hạng tiếp theo của đa thức, với đạo hàm lấy tại một điểm chưa biết ở giữa. Chặn này tính $e$ tới nhiều chữ số thập phân chỉ với vài số hạng, và nó cho tiêu chuẩn đạo hàm cấp hai đối với cực đại và cực tiểu. Sau đó chương đưa vào ký hiệu $o$ và $O$ cho độ lớn của một sai số ở gần một điểm, và kết thúc với một hàm trơn hoàn toàn không được cho bởi các đa thức Taylor của nó.

## Mục tiêu

Sau chương này, bạn có thể:

- tính đa thức Taylor của một hàm số tại một điểm, từ các đạo hàm hoặc từ các đa thức đã biết;
- phát biểu và chứng minh định lý Taylor với phần dư dạng Lagrange và dạng Cauchy, và chặn sai số của một phép xấp xỉ;
- quyết định bằng đạo hàm cấp hai và các đạo hàm cấp cao xem một điểm tới hạn là cực đại địa phương hay cực tiểu địa phương;
- tính toán với $o$ và $O$ ở gần một điểm, và dùng phần dư dạng Peano để tính giới hạn;
- giải thích vì sao một hàm trơn không nhất thiết là tổng của chuỗi Taylor của nó.

## Kiến thức cần có

Bạn cần các đạo hàm cấp cao của Chương 7 (@def:higher-derivative và @def:class-ck), xấp xỉ tuyến tính (@prop:linear-approximation), và từ Chương 8 định lý giá trị trung bình (@thm:mean-value), dạng Cauchy (@thm:cauchy-mean-value) và dấu của đạo hàm (@prop:derivative-sign-monotone). Số Euler $e$ được định nghĩa trong Chương 3 (@def:euler-number). Các ví dụ dùng $\exp$, $\sin$ và $\cos$ với các sự kiện liệt kê trong @sec:tay-polynomial, mà Chương 16 chứng minh.
