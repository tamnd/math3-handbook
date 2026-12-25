---
title: "Ba tầng thay cho hai"
source: content/A10-homological-algebra/08-spectral-sequences/01-spsq-opening.md
source_hash: "77a55398"
translator: agent
reviewed_by: ""
---

## Một phức chia thành tầng

Cho $K$ là một trường. Cho $C$ là phức các không gian vectơ với $C^0$ và $C^1$ có số chiều $4$, các cơ sở
$$ x_0, \ x_0', \ x_1, \ x_2 \in C^0 , \qquad y_0, \ y_1, \ y_1', \ y_2 \in C^1 , $$
và vi phân
$$ dx_0 = y_1 + y_2 , \qquad dx_0' = y_1' , \qquad dx_1 = y_1 , \qquad dx_2 = 0 . $$ {#eq:spsq-opening}
Chỉ số của một phần tử cơ sở là *tầng* của nó. Cho $F^pC$ được sinh bởi các phần tử của các tầng $p, p + 1, \dots$ Vi phân ở lại trong một tầng hoặc rơi xuống một tầng sau, nên ta có một chuỗi các phức con
$$ C = F^0C \supseteq F^1C \supseteq F^2C \supseteq F^3C = 0 . $$
Tầng $p$ là thương $F^pC/F^{p+1}C$. Trong đó chỉ còn lại phần của $d$ ở lại trong tầng. Vậy tầng $0$ có vi phân bằng không, tầng $1$ có $x_1 \mapsto y_1$, và tầng $2$ lại có vi phân bằng không.

Với một phức con, ta sẽ lấy dãy khớp dài. Ở đây có hai phức con, và có hai cách đi tiếp. Ta có thể áp dụng dãy khớp dài hai lần, trước hết cho $F^2C \subseteq F^1C$ rồi cho $F^1C \subseteq C$. Cách này dùng được, nhưng khi có nhiều tầng thì mỗi bước cần kết quả của bước trước. Cách thứ hai xử lý mọi tầng cùng một lúc.

## Số đếm giảm theo từng vòng

*Vòng 1.* Lấy đối đồng điều của mỗi tầng. Cặp $x_1, y_1$ mất đi. Số chiều của phần còn lại giảm từ $8$ xuống $6$. Các lớp là lớp của $x_0, x_0', y_0$ ở tầng $0$, của $y_1'$ ở tầng $1$, và của $x_2, y_2$ ở tầng $2$.

*Vòng 2.* Các lớp này vẫn còn vi phân, rơi xuống một tầng. Ta có $dx_0' = y_1'$. Với $x_0$ ta có $dx_0 = y_1 + y_2$, và trong đối đồng điều của tầng $1$ đây là lớp của $y_1$, bằng $0$. Vậy một cặp mất đi, $x_0'$ với $y_1'$, và còn lại $4$ lớp.

*Vòng 3.* Với lớp của $x_0$ thì chưa xong. Vi phân của nó bằng $0$ ở tầng $1$ vì $y_1 = dx_1$. Vậy ta sửa $x_0$ bằng một phần tử của tầng $1$:
$$ d(x_0 - x_1) = y_2 . $$ {#eq:spsq-corrected}
Ở tầng $0$, phần tử $x_0 - x_1$ có cùng lớp với $x_0$, và vi phân của nó rơi xuống hai tầng. Cặp $x_0, y_2$ mất đi. Còn lại hai lớp, lớp của $y_0$ và của $x_2$.

Không còn tầng nào để rơi xuống nữa, nên quá trình dừng lại. Số đếm là
$$ 8 \to 6 \to 4 \to 2 . $$ {#eq:spsq-count}

::: example ex:spsq-opening (Đối đồng điều của toàn bộ phức)
Vi phân @eq:spsq-opening có hạng $3$. Vậy $\dim H^0(C) = 4 - 3 = 1$, với cơ sở $x_2$. Ngoài ra $\dim H^1(C) = 4 - 3 = 1$, với lớp của $y_0$ là một cơ sở. Các lớp sống sót qua ba vòng là một cơ sở của đối đồng điều.
:::

## Điều cần giải thích

Một bảng là chỗ tốt cho các lớp. Một lớp của tầng $p$ ở bậc $n$ nhận vị trí $(p, q)$ với $q = n - p$. Vậy $p + q$ là bậc của lớp. Ở vòng $r + 1$, vi phân tăng $p$ thêm $r$ và tăng bậc thêm $1$, nên nó thay đổi $q$ một lượng $1 - r$. Còn lại bốn câu hỏi.

1. Cấu trúc của danh sách các vòng là gì? @sec:spsq-pages định nghĩa nó.
2. Vi phân của các vòng sau đến từ đâu? Trong @eq:spsq-corrected ta đã đổi một phần tử đại diện, và phải chỉ ra rằng kết quả không phụ thuộc vào cách chọn. @sec:spsq-couples làm việc này một lần cho mọi trường hợp.
3. Các lớp sống sót nói gì về đối đồng điều? @sec:spsq-convergence.
4. Có thể kết luận được gì nếu không biết các vi phân? Thường là nhiều, vì nhiều vị trí của bảng để trống. @sec:spsq-five-term và @sec:spsq-extension.

::: check chk:spsq-opening
1. Đổi @eq:spsq-opening thành $dx_0 = y_1$, và giữ nguyên phần còn lại. Những số đếm nào thay chỗ của @eq:spsq-count, và đối đồng điều là gì?
2. Một phức có một phức con, nên nó có hai tầng. Bao nhiêu vòng có thể xóa các lớp? Vòng nào trong số đó là cấu xạ nối?
3. Sáu lớp sau vòng 1 ở những vị trí $(p, q)$ nào?
:::
