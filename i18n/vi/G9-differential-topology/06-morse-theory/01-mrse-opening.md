---
title: "Mực nước dâng lên"
source: content/G9-differential-topology/06-morse-theory/01-mrse-opening.md
source_hash: "318e570d"
translator: agent
reviewed_by: ""
---

Ta theo dõi mực nước của @fig:mrse-opening từng bước và ghi lại những gì xảy ra. Phần còn lại của chương chứng minh rằng danh sách thu được là đầy đủ.

## Bốn thời điểm

Cho $R > r > 0$, và cho mặt xuyến là mặt
$$ \bigl( (R + r\cos u) \sin v, \ r \sin u, \ (R + r\cos u)\cos v \bigr) , \qquad u, v \in \mathbb{R}/2\pi\mathbb{Z} . $$ {#eq:mrse-torus}
Trục của nó nằm ngang, nên chiếc vòng đứng. Gọi $h = (R + r\cos u)\cos v$ là độ cao, và gọi $T_a$ là phần có $h \leq a$. Các đạo hàm là
$$ h_u = -r \sin u \cos v , \qquad h_v = -(R + r \cos u) \sin v . $$
Cả hai đạo hàm bằng $0$ khi và chỉ khi $\sin v = 0$ và $\sin u = 0$. Ta được điểm thấp nhất, điểm thấp nhất của lỗ, điểm cao nhất của lỗ và điểm cao nhất, ở các độ cao $-R-r$, $-R+r$, $R-r$ và $R+r$.

| Mức $a$ | $T_a$ | $\chi(T_a)$ | Phần được thêm vào |
| --- | --- | --- | --- |
| $a < -R-r$ | rỗng | $0$ | không có gì |
| $-R-r < a < -R+r$ | một đĩa | $1$ | một điểm |
| $-R+r < a < R-r$ | một hình vành khăn | $0$ | một đoạn thẳng |
| $R-r < a < R+r$ | một mặt xuyến có một lỗ thủng | $-1$ | một đoạn thẳng |
| $a \geq R+r$ | mặt xuyến | $0$ | một đĩa |

Cột cuối mô tả sự thay đổi sai khác đồng luân. Ở độ cao $-R+r$, hai phần của mép đĩa gặp nhau. Sau thời điểm này, phần dưới nước là một đĩa cùng với một dải nối hai chỗ trên mép của đĩa. Ta có thể co dải này về đường ở giữa của nó, tức là một đoạn thẳng được dán vào đĩa tại hai đầu mút. Ở độ cao $R-r$, điều tương tự lại xảy ra. Trên đỉnh, một đĩa bịt kín lỗ thủng.

## Những gì ta sẽ chứng minh

Ở gần mỗi điểm trong bốn điểm này, độ cao trông giống như một dạng toàn phương. Tại điểm thấp nhất nó là $s^2 + t^2$ cộng một hằng số, tại hai điểm của lỗ là $-s^2 + t^2$, và tại điểm cao nhất là $-s^2 - t^2$. Số dấu trừ lần lượt là $0$, $1$, $1$, $2$. Đó chính là số chiều của phần được thêm vào: một điểm, một đoạn thẳng, một đoạn thẳng và một đĩa. Số này là chỉ số của điểm tới hạn.

Chương này chứng minh ba điều về một hàm $f$ trên một đa tạp $M$ mà mọi điểm tới hạn đều thuộc loại này.

1. Nếu $f^{-1}([a, b])$ compact và không có giá trị tới hạn nào nằm trong $[a, b]$ thì $f \leq a$ và $f \leq b$ vi phôi với nhau (@sec:mrse-regular).
2. Nếu $f^{-1}([a, b])$ compact và chứa một điểm tới hạn, có chỉ số $\lambda$ và với $a < f < b$ tại đó, thì $f \leq b$ là $f \leq a$ cùng với một ô có số chiều $\lambda$, sai khác một tương đương đồng luân (@sec:mrse-cells).
3. Mỗi đa tạp đều có những hàm như thế, và chúng là trường hợp thông thường (@sec:mrse-existence).

Vậy bảng trên cho thấy tất cả những gì có thể xảy ra, trên mỗi đa tạp và trong mỗi số chiều. Cột thứ ba đã cho thấy một ứng dụng của bảng: $\chi$ tăng thêm $1$ tại một điểm và tại một đĩa, và giảm đi $1$ tại một đoạn thẳng. Với mặt xuyến, tổng là $1 - 1 - 1 + 1 = 0$, mặc dù ta chỉ chọn một trong nhiều hàm độ cao của nó.

::: check chk:mrse-opening
1. Một mặt cầu đứng trên mặt bàn, và đỉnh của nó bị ấn lõm xuống, nên nó giữ được một hồ nước nhỏ. Độ cao có những điểm tới hạn nào, và phần nào được thêm vào tại mỗi điểm?
2. Phần nào được thêm vào tại bốn điểm tới hạn nếu ta lật ngược chiếc vòng của @eq:mrse-torus?
3. Giả sử một hàm độ cao trên một mặt đóng có một điểm thấp nhất, một điểm cao nhất và $k$ điểm mà tại đó một đoạn thẳng được thêm vào. Khi đó $\chi$ bằng bao nhiêu?
:::
