---
title: "Các nhóm sporadic"
source: content/A15-finite-group-theory/11-cfsg-classification/06-cfsg-sporadic.md
source_hash: "f303089b"
translator: agent
reviewed_by: ""
---

Năm 1965, Janko thông báo một nhóm đơn cấp 175560, và bài báo đầy đủ được công bố sau đó vào năm 1966 [@janko1966; @hiss2003]. Đó là nhóm sporadic mới đầu tiên sau khoảng một thế kỷ. Đến năm 1976, người ta đã tìm ra thêm hai mươi nhóm nữa, và từ đó đến nay không có thêm nhóm nào.

## Bảng các nhóm

::: theorem thm:cfsg-sporadic-table (Các nhóm sporadic) {lean="none: các nhóm này không có trong Mathlib"}
Theo định lý phân loại, với mỗi hàng của bảng có đúng một nhóm đơn có cấp này, sai khác một đẳng cấu. Không có hai hàng nào có cùng cấp, và không nhóm nào trong 26 nhóm là nhóm thay phiên hay nhóm kiểu Lie.

| nhóm | cấp | người tìm ra | người dựng |
| --- | --- | --- | --- |
| $M_{11}$ | $2^4 \cdot 3^2 \cdot 5 \cdot 11$ | Mathieu 1861 | |
| $M_{12}$ | $2^6 \cdot 3^3 \cdot 5 \cdot 11$ | Mathieu 1861 | |
| $M_{22}$ | $2^7 \cdot 3^2 \cdot 5 \cdot 7 \cdot 11$ | Mathieu 1861 | Mathieu 1873 |
| $M_{23}$ | $2^7 \cdot 3^2 \cdot 5 \cdot 7 \cdot 11 \cdot 23$ | Mathieu 1861 | Mathieu 1873 |
| $M_{24}$ | $2^{10} \cdot 3^3 \cdot 5 \cdot 7 \cdot 11 \cdot 23$ | Mathieu 1861 | Mathieu 1873 |
| $J_1$ | $2^3 \cdot 3 \cdot 5 \cdot 7 \cdot 11 \cdot 19$ | Janko 1965 | |
| $J_2$ | $2^7 \cdot 3^3 \cdot 5^2 \cdot 7$ | Janko 1968 | Hall, Wales 1968 |
| $J_3$ | $2^7 \cdot 3^5 \cdot 5 \cdot 17 \cdot 19$ | Janko 1968 | G. Higman, McKay 1969 |
| $J_4$ | $2^{21} \cdot 3^3 \cdot 5 \cdot 7 \cdot 11^3 \cdot 23 \cdot 29 \cdot 31 \cdot 37 \cdot 43$ | Janko 1976 | một nhóm tác giả ở Cambridge 1980 |
| $\mathrm{HS}$ | $2^9 \cdot 3^2 \cdot 5^3 \cdot 7 \cdot 11$ | D. Higman, Sims 1967 | |
| $\mathrm{McL}$ | $2^7 \cdot 3^6 \cdot 5^3 \cdot 7 \cdot 11$ | McLaughlin 1969 | |
| $\mathrm{He}$ | $2^{10} \cdot 3^3 \cdot 5^2 \cdot 7^3 \cdot 17$ | Held 1969 | G. Higman, McKay 1969 |
| $\mathrm{Suz}$ | $2^{13} \cdot 3^7 \cdot 5^2 \cdot 7 \cdot 11 \cdot 13$ | Suzuki 1969 | |
| $\mathrm{Co}_3$ | $2^{10} \cdot 3^7 \cdot 5^3 \cdot 7 \cdot 11 \cdot 23$ | Conway 1969 | |
| $\mathrm{Co}_2$ | $2^{18} \cdot 3^6 \cdot 5^3 \cdot 7 \cdot 11 \cdot 23$ | Conway 1969 | |
| $\mathrm{Co}_1$ | $2^{21} \cdot 3^9 \cdot 5^4 \cdot 7^2 \cdot 11 \cdot 13 \cdot 23$ | Conway 1969 | |
| $\mathrm{Fi}_{22}$ | $2^{17} \cdot 3^9 \cdot 5^2 \cdot 7 \cdot 11 \cdot 13$ | Fischer 1971 | |
| $\mathrm{Fi}_{23}$ | $2^{18} \cdot 3^{13} \cdot 5^2 \cdot 7 \cdot 11 \cdot 13 \cdot 17 \cdot 23$ | Fischer 1971 | |
| $\mathrm{Fi}_{24}'$ | $2^{21} \cdot 3^{16} \cdot 5^2 \cdot 7^3 \cdot 11 \cdot 13 \cdot 17 \cdot 23 \cdot 29$ | Fischer 1971 | |
| $\mathrm{Ly}$ | $2^8 \cdot 3^7 \cdot 5^6 \cdot 7 \cdot 11 \cdot 31 \cdot 37 \cdot 67$ | Lyons 1972 | Sims 1973 |
| $\mathrm{Ru}$ | $2^{14} \cdot 3^3 \cdot 5^3 \cdot 7 \cdot 13 \cdot 29$ | Rudvalis 1972 | Conway, Wales 1973 |
| $\mathrm{O'N}$ | $2^9 \cdot 3^4 \cdot 5 \cdot 7^3 \cdot 11 \cdot 19 \cdot 31$ | O'Nan 1976 | Sims 1973 |
| $\mathrm{HN}$ | $2^{14} \cdot 3^6 \cdot 5^6 \cdot 7 \cdot 11 \cdot 19$ | Thompson 1973 | Norton 1976 |
| $\mathrm{Th}$ | $2^{15} \cdot 3^{10} \cdot 5^3 \cdot 7^2 \cdot 13 \cdot 19 \cdot 31$ | Thompson 1973 | P. Smith, muộn nhất là 1976 |
| $B$ | $2^{41} \cdot 3^{13} \cdot 5^6 \cdot 7^2 \cdot 11 \cdot 13 \cdot 17 \cdot 19 \cdot 23 \cdot 31 \cdot 47$ | Fischer 1973 | Leon, Sims 1977 |
| $M$ | $2^{46} \cdot 3^{20} \cdot 5^9 \cdot 7^6 \cdot 11^2 \cdot 13^3 \cdot 17 \cdot 19 \cdot 23 \cdot 29 \cdot 31 \cdot 41 \cdot 47 \cdot 59 \cdot 71$ | Fischer, Griess 1973 | Griess 1981 |

Hai mươi nhóm trong bảng đẳng cấu với các thương $H/K$, trong đó $H$ là một nhóm con của $M$ và $K$ chuẩn tắc trong $H$. Với sáu nhóm còn lại $J_1$, $J_3$, $J_4$, $\mathrm{Ly}$, $\mathrm{Ru}$ và $\mathrm{O'N}$, điều này sai.
:::

*Định lý này không được chứng minh ở đây*, trừ việc Mục 11.3 đã dựng năm nhóm Mathieu và chứng minh rằng chúng là nhóm đơn. Các cấp có trong cuốn ATLAS [@conway1985] và trong một bảng mở [@oeisa001228]. Chúng tôi đã so sánh cả tích lẫn số thập phân với bảng ấy. Các tên người và các năm theo một bài tổng quan của Hiss [@hiss2003]. Một ô trống ở cột cuối nghĩa là chính những người ấy đã dựng nhóm trong cùng công trình.

Có hai cột, vì một nhóm thường được tìm ra trước khi có ai biết rằng nó tồn tại. Có người giả định rằng tồn tại một nhóm đơn với một nhóm con nhất định, rồi tính cấp của nó và một phần các đặc trưng của nó. Đó là bằng chứng tốt, nhưng đó không phải là một chứng minh. Sau đó một người khác dựng nhóm ấy, nhiều lần là với một máy tính. Phần lớn các năm là năm in, nên chúng có thể muộn hơn lúc tìm ra. Fischer mô tả các nhóm của ông tại Oberwolfach năm 1969 [@hiss2003], và Janko tìm ra $J_4$ vào đầu năm 1974 [@solomon2001]. Các cấp của $\mathrm{HN}$, $\mathrm{Th}$ và $M$ do Conway, Harada và Thompson tìm ra [@hiss2003]. Với $\mathrm{O'N}$, phép dựng thậm chí có năm sớm hơn.

## Bốn cách tìm ra một nhóm

*Phép hoán vị.* Các nhóm Mathieu là những nhóm cổ nhất, và Mục 11.3 đã dựng chúng.

*Tâm hóa tử của một phép đối hợp.* Đây là kế hoạch của Mục 11.4, và Janko đã đi theo nó. Ông tìm các nhóm đơn có một phép đối hợp $z$ sao cho $C_G(z) = \langle z \rangle \times L$ với $L \cong \mathrm{PSL}_2(q)$. Với một số $q$, những nhóm như thế đã được biết. Với $q = 5$, ông không tìm thấy mâu thuẫn. Ông tìm ra $J_1$. Nhóm này có $175560/120 = 1463$ phép đối hợp, tất cả đều liên hợp với nhau. Sau đó ông lấy một tâm hóa tử khác, là một nhóm cấp 1920, và có hai nhóm đơn với tâm hóa tử này. Đó là $J_2$ và $J_3$ [@solomon2001]. Các nhóm $\mathrm{He}$, $\mathrm{Ly}$, $\mathrm{O'N}$ và $J_4$ được tìm ra theo cách tương tự.

*Một dàn.* Trong 24 chiều, Leech đã tìm ra một cách xếp dày đặc (dense packing) các hình cầu bằng nhau, với các tâm tạo thành một dàn. Năm 1968, Conway nghiên cứu nhóm các phép đối xứng của dàn này và tìm ra $\mathrm{Co}_1$ như một thương theo nhóm $\{1, -1\}$ [@conway1969]. Các nhóm con ổn định của một số vectơ nhất định, và của một số cặp vectơ nhất định, cho $\mathrm{Co}_2$, $\mathrm{Co}_3$, $\mathrm{McL}$ và $\mathrm{HS}$. Tổng cộng, mười hai nhóm sporadic là thương của các nhóm con của $\mathrm{Co}_1$: năm nhóm Mathieu cùng với $J_2$, $\mathrm{Suz}$, $\mathrm{HS}$, $\mathrm{McL}$, $\mathrm{Co}_1$, $\mathrm{Co}_2$, $\mathrm{Co}_3$.

*Chuyển vị.* Trong $S_n$, tích của hai chuyển vị có cấp 1, 2 hoặc 3. Fischer hỏi còn những nhóm nào khác được sinh bởi một lớp phép đối hợp có tính chất này. Câu hỏi đó cho $\mathrm{Fi}_{22}$, $\mathrm{Fi}_{23}$ và một nhóm có $\mathrm{Fi}_{24}'$ là một nhóm con chỉ số 2. Một điều kiện yếu hơn về các tích đã dẫn ông đến $B$, nhóm Quái vật nhỏ (baby Monster).

## Nhóm Quái vật và các nhóm ngoài lề

Cuối năm 1973, Fischer và Griess dự đoán nhóm $M$. Conway đặt cho nó cái tên *nhóm Quái vật (Monster)* [@hiss2003]. Cấp của nó là
$$
808017424794512875886459904961710757005754368000000000 .
$$ {#eq:cfsg-monster}
Tháng 1 năm 1980, Griess thông báo một phép dựng, được làm mà không cần máy tính. Ông định nghĩa một phép nhân trên một không gian có số chiều 196884, và $M$ là nhóm các tự đẳng cấu của nó [@griess1982; @solomon2001]. Không gian này có một vectơ bất biến, và phần còn lại là đặc trưng bất khả quy không tầm thường nhỏ nhất, có bậc $196883 = 47 \cdot 59 \cdot 71$. Số này dẫn đến một mối liên hệ với các hàm modular, và đó là một chủ đề của X15.

@fig:cfsg-sporadic cho thấy nhóm nào trong 26 nhóm xuất hiện trong những nhóm nào khác.

::: figure fig:cfsg-sporadic {fig=a15-cfsg-sporadic width=0.98}
26 nhóm sporadic. Một đường nối đi xuống từ một nhóm đến một nhóm nhỏ hơn là thương của một trong các nhóm con của nó. Các đường nối suy ra được từ những đường khác thì được bỏ đi. Các hộp của sáu nhóm ngoài lề (pariah) có viền nét đứt. Các màu cho thấy năm nhóm Mathieu, bảy nhóm thuộc về dàn Leech, tám nhóm khác nằm trong nhóm Quái vật, và các nhóm ngoài lề. Quan hệ này theo cuốn ATLAS.
:::

Griess gọi hai mươi nhóm trong $M$, kể cả chính $M$, là *gia đình hạnh phúc (happy family)*, và gọi sáu nhóm kia là *các nhóm ngoài lề* [@griess1982]. Với hai trong các nhóm ngoài lề, chỉ cần cấp là đủ để thấy rằng chúng không nằm trong $M$.

::: example ex:cfsg-pariahs (Hai nhóm ngoài lề nhận ra nhờ cấp)
Nếu một nhóm là thương của một nhóm con của $M$, thì cấp của nó chia hết $|M|$. Các số nguyên tố 37 và 43 không chia hết $|M|$. Vậy $J_4$, có cấp chứa 37 và 43, và $\mathrm{Ly}$, có cấp chứa 37 và 67, là các nhóm ngoài lề. Các cấp của $J_1$, $J_3$, $\mathrm{Ru}$ và $\mathrm{O'N}$ chia hết $|M|$. Với bốn nhóm này, chứng minh cần hiểu biết nhiều hơn về các nhóm con của $M$.
:::

Các nhóm ngoài lề không tách rời khỏi các nhóm khác. Hình cho thấy $M_{24}$ nằm dưới $J_4$ và $\mathrm{McL}$ nằm dưới $\mathrm{Ly}$. Chỉ là chúng không nằm bên trong $M$.

::: check chk:cfsg-sporadic
1. Những nhóm sporadic nào có cấp chia hết cho 37?
2. Dùng các cấp để chứng minh rằng $J_1$ không phải là thương của một nhóm con của $M_{24}$.
3. Cấp của $\mathrm{HS}$ chia hết $|M|$. Điều này có cho thấy rằng $\mathrm{HS}$ là thương của một nhóm con của $M$ không?
:::
