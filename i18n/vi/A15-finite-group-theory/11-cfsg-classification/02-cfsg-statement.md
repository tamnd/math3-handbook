---
title: "Phát biểu của định lý"
source: content/A15-finite-group-theory/11-cfsg-classification/02-cfsg-statement.md
source_hash: "fe27b20e"
translator: agent
reviewed_by: ""
---

Định lý gói gọn trong một câu có bốn phần. Mỗi phần cần vài lời giải thích.

## Bốn họ

::: theorem thm:cfsg-classification (Phân loại các nhóm đơn hữu hạn) {lean="none: phát biểu cần các họ nhóm kiểu Lie, mà Mathlib không có"}
Mỗi [[simple-group|nhóm đơn]] hữu hạn đẳng cấu với một nhóm trong danh sách sau.

1. Một nhóm cyclic $\mathbb{Z}/p$ có cấp nguyên tố.
2. Một [[alternating-group|nhóm thay phiên]] $A_n$ với $n \ge 5$.
3. Một [[group-of-lie-type|nhóm kiểu Lie]] đơn: một nhóm đơn của @thm:liet-table, hoặc nhóm Tits có cấp 17971200.
4. Một trong 26 nhóm trong bảng của @thm:cfsg-sporadic-table.

Ngược lại, mọi nhóm trong danh sách đều là nhóm đơn.
:::

*Định lý này không được chứng minh trong cuốn sách này.* Chứng minh thứ nhất nằm rải rác trong nhiều bài báo của nhiều tác giả. Mục 11.5 mô tả con đường ấy. Định lý được gọi là **định lý phân loại các nhóm đơn hữu hạn**. Một **nhóm sporadic** là một trong 26 nhóm ở phần 4. Từ này bắt nguồn từ Burnside. Năm 1911, ông viết về các nhóm của Mathieu: "Những nhóm đơn có vẻ sporadic này có lẽ xứng đáng được khảo sát kỹ hơn so với những gì chúng đã nhận được cho đến nay" [@burnside1911, Note N; @hiss2003].

@fig:cfsg-families cho thấy bốn phần cùng với cỡ của chúng.

::: figure fig:cfsg-families {fig=a15-cfsg-families width=0.95}
Bản đồ của phát biểu. Mười sáu kiểu của các nhóm kiểu Lie nằm trong ba hộp: các kiểu cổ điển, các kiểu ngoại lệ của Chevalley, và các kiểu ngoại lệ xoắn. Nhóm Tits có một hộp nhỏ riêng, vì nó là một nhóm con hoán tử và không phải là một thành viên của một họ. Các nhóm sporadic được đếm trong hai hộp: 20 nhóm trong nhóm Quái vật (Monster) và 6 nhóm ngoài lề (pariah), xem Mục 11.6.
:::

Chiều thứ hai, tức là các nhóm trong danh sách là nhóm đơn, đã được biết từng họ một trước chiều thứ nhất. Ta có chứng minh trong A3 cho $A_n$, trong Chương 8 và Chương 9 cho các kiểu $A_m$, ${}^2A_m$ và $C_m$, và trong mục tiếp theo cho năm nhóm sporadic. Chiều thứ nhất mới là chiều khó: không thiếu nhóm nào.

## Các nhóm có hai tên

Định lý đếm các nhóm sai khác một đẳng cấu. Một vài nhóm nhỏ có hai chỗ trong danh sách. Với các phạm vi của $m$ và $q$ trong @thm:liet-table, mọi trường hợp trùng nhau đều nằm trong bảng này [@wilson2009].

| cấp | các tên | ở đâu |
| --- | --- | --- |
| 60 | $A_5 \cong \mathrm{PSL}_2(4) \cong \mathrm{PSL}_2(5)$ | @thm:pslq-isomorphisms |
| 168 | $\mathrm{PSL}_2(7) \cong \mathrm{PSL}_3(2)$ | @thm:pslq-168 |
| 360 | $A_6 \cong \mathrm{PSL}_2(9) \cong \mathrm{PSp}_4(2)'$ | @thm:pslq-isomorphisms, Mục 9.1 |
| 504 | $\mathrm{PSL}_2(8) \cong {}^2G_2(3)'$ | được phát biểu trong Mục 9.8 |
| 6048 | $\mathrm{PSU}_3(3) \cong G_2(2)'$ | được phát biểu trong Mục 9.8 |
| 20160 | $A_8 \cong \mathrm{PSL}_4(2)$ | @thm:liet-a8 |
| 25920 | $\mathrm{PSp}_4(3) \cong \mathrm{PSU}_4(2)$ | được phát biểu trong Mục 9.8 |

Không nhóm nào trong danh sách nằm ở hai phần khác nhau của danh sách vì một lý do khác. Nói riêng, không nhóm sporadic nào là nhóm thay phiên hay nhóm kiểu Lie. Điều này suy ra từ các cấp, như trong @ex:cfsg-7920.

## Các tên của ATLAS

Phần lớn những gì đã biết về các nhóm này nằm trong một cuốn sách lớn gồm các bảng, cuốn ATLAS về các nhóm hữu hạn [@conway1985]. Nó có các tên ngắn, và các bài báo về nhóm đơn dùng chúng mà không giải thích. Ta giải thích các tên ấy ở đây và chỉ dùng chúng trong chương này.

| ATLAS | tên của ta |
| --- | --- |
| $L_n(q)$ | $\mathrm{PSL}_n(q)$ |
| $U_n(q)$ | $\mathrm{PSU}_n(q)$, nên các ma trận có các phần tử thuộc $\mathbb{F}_{q^2}$ |
| $S_{2m}(q)$ | $\mathrm{PSp}_{2m}(q)$ |
| $O_n(q)$, $O_n^{+}(q)$, $O_n^{-}(q)$ | nhóm đơn $\mathrm{P}\Omega_n(q)$ hoặc $\mathrm{P}\Omega_n^{\pm}(q)$, không phải nhóm trực giao |
| $n$ | một nhóm cyclic cấp $n$ |
| $p^k$ | một nhóm abel sơ cấp có cấp $p^k$ |
| $p^{1+2k}_{+}$, $p^{1+2k}_{-}$ | hai nhóm siêu đặc biệt có cấp $p^{1+2k}$ |

Các tên được ghép với nhau từ trái sang phải. Cho $G$ có một nhóm con chuẩn tắc đẳng cấu với $A$, và cho thương của $G$ theo nhóm con ấy đẳng cấu với $B$. ATLAS viết $A.B$ cho một nhóm như thế. Nếu biết rằng $G$ là một tích nửa trực tiếp, thì tên là $A{:}B$. Nếu biết rằng $G$ không phải là một tích nửa trực tiếp thuộc loại này, thì tên là $A{\cdot}B$. Tên không nói $B$ tác động lên $A$ như thế nào, nên hai nhóm có thể có chung một tên.

::: example ex:cfsg-atlas (Đọc các tên)
Tên $2^3{:}L_3(2)$ nghĩa là một tích nửa trực tiếp của $(\mathbb{Z}/2)^3$ với $\mathrm{PSL}_3(2) = \mathrm{GL}_3(2)$. Với tác động thông thường, nó là nhóm afin $\mathrm{AGL}_3(2)$ có cấp $8 \cdot 168 = 1344$. Tên $3^2{:}Q_8$ nghĩa là một tích nửa trực tiếp của $(\mathbb{Z}/3)^2$ với một nhóm quaternion. Trong mục tiếp theo, một nhóm mang tên này với 72 phần tử là điểm bắt đầu của một phép dựng.

Các tên $S_4 = 2^2{:}S_3$ và $S_6 = A_6{:}2$ che khuất tên thông thường của nhóm. Có hai nhóm khác có dạng $A_6.2$ trong $\operatorname{Aut}(A_6)$, đó là $\mathrm{PGL}_2(9) = A_6{:}2$ và $M_{10} = A_6{\cdot}2$. Trong $M_{10}$, mọi phần tử cấp 2 đều nằm trong $A_6$, xem @ex:gfit-a6. Vậy $M_{10}$ không phải là một tích nửa trực tiếp với $A_6$. Nhóm thứ nhất trong hai nhóm này và $S_6$ có cùng một tên, và chúng không đẳng cấu với nhau. Ở những chỗ điều này quan trọng, ATLAS đặt một chỉ số nhỏ ở số 2 để phân biệt chúng.
:::

## Các từ có nghĩa là gì

*Một danh sách.* Danh sách phải được cố định trước khi một chứng minh có thể bắt đầu. Trong thập niên 1960, nó chưa được cố định. Năm 1965, Janko tìm ra một nhóm đơn mà không ai dự đoán [@solomon2001]. Một nhóm mới không phải là một sai lầm trong lý thuyết. Nó là một trường hợp mà một chứng minh đã gặp, và trường hợp ấy không dẫn đến mâu thuẫn.

*Một nhóm đã biết.* Chứng minh là một phép quy nạp. Giả sử định lý sai, và cho $G$ là một phản ví dụ có cấp nhỏ nhất. Vậy $G$ là nhóm đơn và nó không nằm trong danh sách. Cho $H$ là một nhóm con thực sự của $G$, và cho $K$ là một nhóm con chuẩn tắc của $H$. Nếu $H/K$ là nhóm đơn, thì nó nằm trong danh sách, vì cấp của nó nhỏ hơn. Với một nhóm cho trước, hãy lấy mọi nhóm đơn $H/K$, trong đó $H$ là một nhóm con của nhóm ấy và $K$ chuẩn tắc trong $H$. Nếu tất cả chúng đều nằm trong danh sách, các bài báo gọi nhóm ấy là *nhóm đã biết (known group)*, hay một *$\mathcal{K}$-nhóm*. Vậy mọi nhóm con thực sự của $G$ đều là nhóm đã biết. Từ này là một định nghĩa, không phải một mệnh đề về hiểu biết của con người. Chứng minh có thể dùng mọi tính chất của các nhóm trong danh sách. Vì thế nó cần nhiều sự kiện về 26 nhóm đặc biệt và về 16 kiểu.

*Không phải là một danh sách các nhóm hữu hạn.* Theo định lý Jordan-Hölder trong A3, mỗi nhóm hữu hạn được xây từ các nhóm đơn. Định lý phân loại cho vật liệu. Nó không nói có bao nhiêu cách ghép vật liệu ấy lại với nhau. Chỉ riêng các nhóm cấp $2^n$, với mọi nhân tử đều là $\mathbb{Z}/2$, đã quá nhiều để có một danh sách hữu ích.

::: check chk:cfsg-statement
1. Những nhóm nào trong các nhóm $A_4$, $\mathrm{PSL}_2(3)$, $\mathrm{PSp}_4(2)$, $\mathrm{PSL}_4(2)$ và $\mathrm{Sz}(2)$ là nhóm đơn?
2. Một nhóm mang tên $2^4{:}A_8$ có cấp bao nhiêu? Hãy cho một nhóm mang tên này.
3. Cho $G$ là một phản ví dụ có cấp nhỏ nhất cho @thm:cfsg-classification. $G$ có thể có một nhóm con đẳng cấu với $S_{100}$ không?
:::
