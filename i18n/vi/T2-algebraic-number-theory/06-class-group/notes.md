---
title: "Ghi chú"
source: content/T2-algebraic-number-theory/06-class-group/notes.md
source_hash: "1765357a"
translator: agent
reviewed_by: ""
---


## Lịch sử

Ý tưởng về một lớp có trước iđêan. Gauss xếp các dạng toàn phương hai biến có một biệt thức cho trước vào hữu hạn lớp, như Chương 8 kể. Kummer đưa ra các thừa số nguyên tố lý tưởng cho các số nguyên dựng từ một căn của đơn vị có cấp nguyên tố vào năm 1847 [@kummer1847]. Ông gọi hai số lý tưởng là tương đương khi chúng trở thành các số thực sự sau khi nhân với cùng một số lý tưởng [@kummer1847, page 353], và số các lớp đi vào công trình của ông về định lý lớn Fermat. Dedekind thay các số lý tưởng bằng các iđêan năm 1871, và như vậy các lớp được định nghĩa cho mọi trường số [@dedekind1871].

Cận với thừa số $\frac{n!}{n^n}(\frac4\pi)^{r_2}$ đến từ hình học của các số. Năm 1891, Minkowski áp dụng cận của mình cho giá trị nhỏ nhất của một dạng toàn phương vào các iđêan [@minkowski1891]. Hurwitz suy ra tính hữu hạn từ một bổ đề giống @lem:fcls-hurwitz năm 1895, như bước đầu tiên của một nền tảng mới cho lý thuyết iđêan [@hurwitz1895a]. Ông trở lại với bổ đề này năm 1919 [@hurwitz1919]. Bằng định lý của Minkowski về các dạng tuyến tính, ông chứng tỏ rằng với $n > 1$, các bội $t < \sqrt{\lvert d_K\rvert}$ là đủ.

Hilbert nghiên cứu các mở rộng không phân nhánh của một trường số có nhóm Galois abel. Vào khoảng năm 1900, ông phát biểu các định lý mà ông chờ đợi cho chúng trong trường hợp tổng quát. Chúng nằm trong mục cuối của bản năm 1902 của bài báo của ông về các trường abel tương đối [@hilbert1898]. Chúng được những người khác chứng minh về sau, và trường của @sec:fcls-s-integers mang tên ông.

Phương trình $x^2 + d = y^3$ thường được gọi là phương trình Mordell, vì ông nghiên cứu nó trong một bài báo dài năm 1914 [@mordell1914]. Phương pháp của @thm:fcls-cubes là một biến thể của điều Euler đã làm với $d = 2$. Về sau Mordell chứng tỏ rằng với mọi số nguyên $d \neq 0$, phương trình chỉ có hữu hạn nghiệm nguyên [@mordell1923], và T4 xét các phương trình như vậy dưới dạng các đường cong eliptic.

@exr:fcls-nagell gần với một định lý của Nagell. Với mọi số nguyên dương $n$, có vô hạn trường bậc hai ảo có số lớp chia hết cho $n$ [@nagell1922]. Giả thuyết của @exr:fcls-cohen-lenstra có từ năm 1984 [@cohenlenstra1984]. Cohen và Lenstra bắt đầu từ một quy tắc đơn giản: một nhóm abel hữu hạn $G$ có cấp lẻ sẽ xuất hiện như phần lẻ của nhóm lớp với một tần suất tỉ lệ với $1/\lvert\operatorname{Aut}(G)\rvert$. Từ quy tắc này, họ rút ra tỉ lệ $c_p$ và nhiều con số khác.

## Đi tiếp từ đây

Chương 7 chứng minh định lý hữu hạn thứ hai, về các phần tử khả nghịch. Với định lý đó, @lem:fcls-real-generator mở rộng ra mọi trường số, nên một chương trình có thể quyết định một iđêan có phải là iđêan chính không. Chương 8 đếm lại các lớp của các trường bậc hai bằng các dạng rút gọn, và thuật toán tính số lớp của nó nhanh hơn nhiều so với thuật toán của ta. Chương 9 chỉ cần câu hỏi số nguyên tố $p$ có chia hết số lớp của $\mathbb{Q}(\zeta_p)$ không. Lập luận với một căn bậc ba trong @thm:fcls-cubes trở lại ở đó với một căn bậc $p$. Chương 10 chứng minh một công thức cho $h_K$ với thặng dư của hàm zeta của $K$. Nó giải thích vì sao $h_K$ của các trường bậc hai ảo tăng gần như $\sqrt{\lvert d_K\rvert}$ trong @fig:fcls-growth. Trường các lớp Hilbert là một chủ đề của T6.

Trong Mathlib [@mathlib2026], số lớp là `NumberField.classNumber`, và `NumberField.classNumber_eq_one_iff` nói rằng nó bằng $1$ khi và chỉ khi vành các số nguyên là một vành iđêan chính. Khẳng định thứ nhất của @thm:fcls-finite là `NumberField.exists_ideal_in_class_of_norm_le`. Bản thân tính hữu hạn được chứng minh ở đó theo cách thứ hai, với `ClassGroup.fintypeOfAdmissibleOfFinite`. Từ *admissible* chỉ bước chuồng bồ câu của @lem:fcls-hurwitz, được phát biểu dưới một dạng bao gồm cả trường số và trường hàm. Vành $\mathcal{O}_{K,S}$ là `Set.integer`, và thư viện cũng chứng tỏ rằng nó là một địa phương hóa và một miền Dedekind. Chúng tôi không tìm thấy phiên bản nào của @thm:fcls-cubes ở đó.

## Sách khác

[@marcus2018, Chapter 5] trước tiên chứng minh tính hữu hạn với một hằng số thô, rồi với cận Minkowski, và có nhiều nhóm lớp làm bài tập. [@stewarttall2015] tính bằng tay các nhóm lớp của các trường bậc hai và các trường chia đường tròn. [@irelandrosen1990, Chapter 12] dùng chứng minh với bổ đề Hurwitz, nên không cần hình học của các số. [@cohen1993, Chapter 5 and Section 6.5] cho các thuật toán với các biệt thức lớn.
