---
title: "Tổng các bình phương và tổng các lập phương"
source: content/S20-sequences-and-series/09-squares-and-cubes/index.md
source_hash: "5ce72d48"
translator: agent
reviewed_by: ""
---

Ở một khu chợ, Kenji thấy một tháp cam. Tầng trên cùng có một quả cam. Tầng ngay dưới nó là một hình vuông 2 nhân 2 quả cam, tầng tiếp theo là một hình vuông 3 nhân 3, và tầng dưới cùng là một hình vuông 10 nhân 10. Tháp có bao nhiêu quả cam? Kenji có thể cộng $1 + 4 + 9 + \dots + 100$ từng tầng một. Nhưng một người bán hàng có một tháp 30 tầng muốn có một cách nhanh hơn, và chúng ta cũng vậy.

::: figure fig:sqc-opening {fig=s20-sqc-opening width=0.7}
Một tháp cam có 10 tầng, nhìn từ bên cạnh. Tầng thứ $k$ tính từ trên xuống là một hình vuông $k$ nhân $k$ quả cam, nên nó chứa $k^2$ quả cam. Số quả cam của các tầng là 1, 4, 9, và cứ thế đến 100.
:::

Ở Chương 3, ta đã tìm tổng $1 + 2 + \dots + n$, và ở Chương 6, ta đã viết các tổng như vậy bằng ký hiệu $\sum$. Trong chương này, ta tìm tổng của $n$ số chính phương đầu tiên, $\sum_{k=1}^{n} k^2$, và tổng của $n$ lập phương đầu tiên, $\sum_{k=1}^{n} k^3$. Ta đoán các công thức từ các bảng và các hình vẽ, rồi chứng minh chúng theo nhiều cách: bằng quy nạp, bằng một tổng thu gọn, và bằng các hình vẽ đếm cùng một thứ hai lần. Cuối chương, ta đếm các đống quả bóng có đáy là một tam giác.

::: note {for=teachers}
@sec:sqc-squares-guess tìm công thức của $\sum k^2$ từ một bảng các tỉ số và từ bảng hiệu, và nhắc lại rằng một bảng không phải là một chứng minh. @sec:sqc-squares-proof định nghĩa các số hình chóp vuông và chứng minh công thức hai lần, bằng quy nạp và bằng ba tam giác số được xoay. @sec:sqc-telescoping suy ra công thức từ tổng thu gọn của $(k + 1)^3 - k^3$, và so sánh tổng với thể tích của một hình chóp. @sec:sqc-cubes chứng minh rằng tổng của $n$ lập phương đầu tiên là bình phương của số tam giác $T_n$, bằng các hàng số lẻ, bằng quy nạp và bằng một hình vuông được cắt thành các hình chữ L. @sec:sqc-mixed kết hợp các công thức với các quy tắc của Chương 6 và đếm các số tứ diện. Các lỗi thường gặp là coi một vài cột của một bảng là một chứng minh và dùng quy tắc của các lập phương cho những số khác. Hãy để học sinh kiểm tra mỗi công thức với $n = 1, 2, 3$ trước khi dùng nó.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. tính $\sum_{k=1}^{n} k^2$ và $\sum_{k=1}^{n} k^3$ từ các công thức của chúng, cho cả một khoảng đầy đủ và cho một phần của khoảng;
2. chứng minh các công thức này bằng quy nạp, bằng một tổng thu gọn và bằng hình vẽ;
3. kết hợp chúng với các quy tắc tính tổng để tính các tổng có số hạng bậc hai và bậc ba;
4. đếm các quả bóng trong các đống có đáy hình vuông và có đáy hình tam giác.

## Kiến thức cần có

Từ S8, bạn cần các [[square-number|số chính phương]] và các [[triangle-number|số tam giác]]. Từ S15, bạn cần [[square-of-sum|bình phương của một tổng]] và [[cube-of-sum|lập phương của một tổng]], $(k + 1)^3 = k^3 + 3k^2 + 3k + 1$. Từ Chương 1, bạn cần [[difference-sequence|dãy hiệu]] và [[second-differences|hiệu bậc hai]]. Từ Chương 3, bạn cần $T_n = \frac{n(n + 1)}{2}$ của @prop:gau-first-n và tổng các số lẻ của @prop:gau-odd. Từ Chương 6, bạn cần [[sigma-notation]], các quy tắc tính tổng của @sec:sig-rules và các [[telescoping-sum|tổng thu gọn]] của @thm:sig-telescope. Từ Chương 8, bạn cần [[mathematical-induction|chứng minh quy nạp]].
