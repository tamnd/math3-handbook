---
title: "Các họ tập hợp"
source: content/D7-extremal-combinatorics/06-set-systems/01-sset-opening.md
source_hash: "4edd6e4b"
translator: agent
reviewed_by: ""
---

Một *họ* là một tập mà các thành viên của nó là các tập. Ta viết $[n] = \{1, 2, \dots, n\}$, và $\mathcal{P}([n])$ là họ của tất cả $2^n$ tập con của $[n]$. Một *tập $k$ phần tử* là một tập có đúng $k$ phần tử, và $\binom{[n]}{k}$ là họ tất cả các tập $k$ phần tử trong $[n]$. Họ này có $\binom{n}{k}$ thành viên, và ta gọi nó là một *tầng* của $\mathcal{P}([n])$. Mọi họ trong chương này đều hữu hạn, và các thành viên của chúng cũng vậy.

## Ba câu hỏi với các số nhỏ

*Không tập nào chứa tập khác.* Lấy các tập con của $[4]$. Sáu cặp cho thấy một họ không có quan hệ bao hàm có thể có 6 thành viên. Để thấy rằng 7 là quá nhiều, hãy dựng tập $[4]$ bằng cách thêm mỗi lần một phần tử. Có $4! = 24$ thứ tự để làm việc này. Mỗi thứ tự đi qua năm tập, từ $\emptyset$ đến $[4]$, và mỗi tập chứa tập đứng ngay trước nó.

Có bao nhiêu thứ tự đi qua một tập cho trước? Một cặp xuất hiện trong $2! \cdot 2! = 4$ thứ tự, một tập có một hoặc ba phần tử xuất hiện trong $1! \cdot 3! = 6$ thứ tự, và hai tập $\emptyset$ và $[4]$ xuất hiện trong cả 24 thứ tự. Vậy mỗi tập dùng ít nhất 4 thứ tự. Nếu không tập nào của họ này chứa một tập khác thì không thứ tự nào đi qua hai tập của họ này. Vậy có không quá $24/4 = 6$ tập.

*Hai tập bất kỳ giao nhau.* Bây giờ lấy các cặp từ $[4]$ sao cho hai cặp bất kỳ được chọn có một phần tử chung. Sáu cặp tạo thành ba đôi gồm hai cặp rời nhau: $12$ và $34$, $13$ và $24$, $14$ và $23$. Ta có thể lấy không quá một cặp từ mỗi đôi, nên được không quá 3 cặp. Có hai họ khác nhau đạt được số 3: các cặp $12, 13, 14$ với phần tử chung 1, và tam giác $12, 13, 23$. Với các cặp từ $[n]$ khi $n \ge 5$, họ thứ nhất tăng lên thành $n - 1$ cặp, còn tam giác vẫn chỉ có 3 cặp.

*Một bóng nhỏ.* Lấy $m$ bộ ba gồm các số nguyên dương, và đánh dấu tất cả các cặp nằm trong ít nhất một bộ ba. Các cặp được đánh dấu tạo thành *bóng* của các bộ ba này. Bốn bộ ba có ít nhất 6 cặp trong bóng, và bốn bộ ba của $[4]$ không có cặp nào ngoài 6 cặp này. Bộ ba thứ năm phải chứa một phần tử mới, và cùng với nó là hai cặp mới. Vậy năm bộ ba này có 8 cặp trong bóng. Có năm bộ ba nào có ít hơn không?

::: example ex:sset-five-triples (Năm bộ ba có ít nhất tám cặp)
Giả sử có năm bộ ba với không quá 7 cặp trong bóng. Các cặp được đánh dấu tạo thành một đồ thị có không quá 7 cạnh, và mỗi bộ ba là một tam giác trong đó. Bốn đỉnh chỉ có 4 bộ ba, nên năm bộ ba dùng ít nhất 5 đỉnh. Mỗi đỉnh trong số này nằm trong một tam giác, nên bậc của nó ít nhất là 2. Tổng các bậc không quá 14, và $14 < 5 \cdot 3$. Vậy có một đỉnh $v$ có bậc đúng bằng 2.

Đỉnh $v$ chỉ nằm trong một tam giác. Hãy bỏ đỉnh này. Còn lại không quá $7 - 2 = 5$ cạnh, và ít nhất 4 tam giác. Nhưng hai tam giác với tổng cộng không quá 5 cạnh thì có một cạnh chung, nên chúng là hai nửa của một chu trình 4 đỉnh có thêm một đường chéo. Đồ thị này có 5 cạnh và không có tam giác thứ ba. Vậy 5 cạnh tạo thành không quá 2 tam giác, mâu thuẫn. Bóng nhỏ nhất của năm bộ ba có 8 cặp.
:::

Một lập luận kiểu này dài thêm với mỗi số mới. @sec:sset-kruskal-katona cho đáp số cùng một lúc với mọi số bộ ba, và đáp số là 8 với năm bộ ba.

## Chương này làm gì

@sec:sset-sperner biến phép đếm 24 thứ tự thành một bất đẳng thức cho mọi $n$. @sec:sset-symmetric-chains cho một phân hoạch thành các xích, và đây là một công cụ mạnh hơn. Nó giải được một bài toán về các tổng vectơ. @sec:sset-intersecting và @sec:sset-hilton-milner xét các họ trong đó hai tập bất kỳ giao nhau. @sec:sset-shadows và @sec:sset-kruskal-katona tìm các bóng nhỏ nhất. @sec:sset-traces xét các vết của một họ trên các tập nhỏ hơn, và các tập đỉnh của hình lập phương. @sec:sset-computing liệt kê các tập bằng máy tính.

::: check chk:sset-opening
1. Tập $[5]$ có bao nhiêu tập con, và mỗi tầng có bao nhiêu tập trong số đó?
2. Đếm số thứ tự, trong $5!$ thứ tự, đi qua một tập cho trước có kích thước $j$ trong $[5]$. Với những $j$ nào thì số này nhỏ nhất, và điều này cho biết gì về các họ không có quan hệ bao hàm?
3. Với $n = 4$, xét các họ gồm 3 cặp trong đó hai cặp bất kỳ giao nhau. Có phải họ $12, 13, 14$ và tam giác $12, 13, 23$ là những loại duy nhất không?
:::
