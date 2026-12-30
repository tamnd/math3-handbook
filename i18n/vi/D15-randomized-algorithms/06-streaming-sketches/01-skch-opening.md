---
title: "Một luồng gồm 20 phần tử"
source: content/D15-randomized-algorithms/06-streaming-sketches/01-skch-opening.md
source_hash: "b5d88e4d"
translator: agent
reviewed_by: ""
---

Đây là một luồng dữ liệu gồm $20$ chữ cái. Hãy đọc nó một lần, từ trái sang phải, và không nhìn lại.
$$
\mathtt{a\ b\ a\ c\ a\ d\ b\ a\ e\ a\ b\ c\ a\ d\ a\ b\ a\ c\ a\ e}
$$
Giả sử trong khi đọc, bạn chỉ được viết ra ba con số. Chữ cái nào xuất hiện nhiều nhất? Có bao nhiêu chữ cái, và có bao nhiêu chữ cái khác nhau? Hãy thử trước khi đọc tiếp.

Độ dài thì dễ: một con số đếm các chữ cái, và nó kết thúc ở $20$. Chữ cái xuất hiện nhiều nhất thì khó hơn, vì bạn không biết trước phải đếm chữ cái nào. Bây giờ hãy đọc lại luồng này và đếm chính xác. Chữ cái $\mathtt{a}$ đứng ở các vị trí $1, 3, 5, 8, 10, 13, 15, 17$ và $19$, còn $\mathtt{b}$ ở $2, 7, 11$ và $16$. Chữ cái $\mathtt{c}$ đứng ở $4, 12$ và $18$, $\mathtt{d}$ ở $6$ và $14$, và $\mathtt{e}$ ở $9$ và $20$. Vậy các số đếm là, như @fig:skch-stream cho thấy,
$$
f = (f_{\mathtt{a}}, f_{\mathtt{b}}, f_{\mathtt{c}},
    f_{\mathtt{d}}, f_{\mathtt{e}})
    = (9, 4, 3, 2, 2) .
$$

::: figure fig:skch-stream {fig=d15-skch-stream width=0.85}
Phía trên: $20$ chữ cái của luồng theo thứ tự chúng đến. Phía dưới: số đếm của mỗi chữ cái sau phần tử cuối cùng, $f = (9, 4, 3, 2, 2)$. Có năm chữ cái xuất hiện, và $\mathtt{a}$ chiếm $9$ trong $20$ vị trí.
:::

Bốn con số tóm tắt các số đếm như vậy. Có năm chữ cái xuất hiện, nên số phần tử phân biệt là $F_0 = 5$. Độ dài là $F_1 = 9 + 4 + 3 + 2 + 2 = 20$. Tổng các bình phương là
$$ F_2 = 81 + 16 + 9 + 4 + 4 = 114 , $$
và số đếm lớn nhất là $F_\infty = 9$. Số $F_2$ đo xem các số đếm chênh lệch nhau đến đâu. Hai mươi chữ cái chia đều cho năm chữ cái sẽ cho $F_2 = 5 \cdot 16 = 80$, và hai mươi lần cùng một chữ cái sẽ cho $400$.

Một bảng các số đếm chính xác cần một bộ đếm cho mỗi phần tử có thể có. Với năm chữ cái, việc này rẻ. Với $2^{32}$ địa chỉ của internet thì không, và với các cặp địa chỉ thì không thể làm được. Chương này hỏi có thể tính được gì trong một lượt đọc với bộ nhớ nhỏ hơn nhiều so với số phần tử có thể có. Các câu trả lời thuộc bốn loại.

1. Không có đồng xu, số $F_0$ cần bộ nhớ tuyến tính theo số phần tử có thể có, ngay cả khi chỉ cần trong phạm vi thừa số $1.1$ (@sec:skch-model).
2. Với các dấu ngẫu nhiên, vài bộ đếm ước lượng $F_2$ trong phạm vi thừa số $1 \pm \varepsilon$ (@sec:skch-ams). Với các hàm băm ngẫu nhiên, một bảng nhỏ ước lượng mỗi số đếm $f_i$ (@sec:skch-count-min).
3. Không có đồng xu, $k$ bộ đếm tìm được mọi phần tử có hơn $N/(k + 1)$ lần xuất hiện trong một luồng có độ dài $N$ (@sec:skch-misra-gries). Điều này không mâu thuẫn với điểm thứ nhất, vì nó trả lời một câu hỏi khác, yếu hơn: danh sách có thể chứa các phần tử thừa, và nó không nói gì về $F_0$.
4. Với các giá trị ngẫu nhiên, $k$ giá trị nhỏ nhất trong số chúng ước lượng $F_0$ (@sec:skch-distinct), và một bộ đếm khoảng $\log_2 \log_2 N$ bit ước lượng độ dài $N$ của một luồng (@sec:skch-morris).

::: check chk:skch-opening

1. Tính $F_2$ cho luồng $\mathtt{a\ a\ b\ a}$.
2. Luồng nào gồm $20$ phần tử trên năm chữ cái có $F_2$ nhỏ nhất, và giá trị đó là bao nhiêu?
3. $\mathtt{a}$ có phải là phần tử đa số của luồng trong mục này không, nghĩa là nó có chiếm hơn một nửa số vị trí không?
:::
