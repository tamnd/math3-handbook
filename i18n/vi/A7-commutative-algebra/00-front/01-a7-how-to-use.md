---
title: "Cách dùng cuốn sách này"
source: content/A7-commutative-algebra/00-front/01-a7-how-to-use.md
source_hash: "70fdcb09"
translator: agent
reviewed_by: ""
---

Số nguyên tố 5 là một tích $(2 + i)(2 - i)$ trong các số nguyên Gauss $\mathbb{Z}[i]$, trong khi 3 vẫn nguyên tố ở đó, và $2 = -i(1 + i)^2$ là một bình phương sai khác một phần tử khả nghịch. Vì sao các số nguyên tố của $\mathbb{Z}$ hành xử theo ba cách? Cuốn sách này trả lời những câu hỏi như vậy bằng cách xem một vành như một không gian. Các điểm của $\mathbb{Z}[i]$ là các iđêan nguyên tố của nó, và mỗi điểm nằm trên một số nguyên tố của $\mathbb{Z}$. Trên 5 có hai điểm, trên 3 có một điểm, và trên 2 có một điểm được đếm hai lần. Ánh xạ từ parabol $y^2 = x$ xuống trục $x$, trên $\mathbb{R}$, hành xử theo đúng ba cách đó. Trên $x = 1$ nó có hai điểm, và trên $x = 0$ có một điểm được đếm hai lần. Trên $x = -1$ nó có một điểm với trường thặng dư $\mathbb{C}$. @fig:a7-chapter-graph cho thấy mười ba chương của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:a7-chapter-graph {fig=a7-front-chapter-graph width=0.95}
Mười ba chương của cuốn sách này trong sáu phần, với tên gọi ngắn. Mỗi ô ghi tên phần của nó, và các ô của cùng một phần có cùng màu. Một mũi tên từ một chương đến chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng mọi chương mà từ đó có một đường đi theo các mũi tên đến nó. Mũi tên nét đứt nói rằng Chương 11 chỉ dùng các Mục 10.1 đến 10.3 của Chương 10.
:::

## Vì sao nên đọc

Một vành giao hoán là một không gian các điểm, phổ của nó. Các điểm là các iđêan nguyên tố, và các tập đóng là các tập những iđêan nguyên tố chứa một iđêan cho trước. Phổ của $\mathbb{Z}$ có một điểm cho mỗi số nguyên tố và thêm một điểm cho iđêan $(0)$. Phổ của vành đa thức $k[x, y]$ trên một trường đóng đại số có một điểm cho mỗi điểm của mặt phẳng, một điểm cho mỗi đường cong bất khả quy, và điểm $(0)$. Phần lớn các định lý của cuốn sách này là các mệnh đề về số chiều và hình dạng của không gian này. Một iđêan nguyên tố có độ cao 1 là một đường cong trên một mặt. Một mở rộng hữu hạn của các vành là một ánh xạ giữa các không gian có các thớ hữu hạn. Vành địa phương tại một iđêan nguyên tố nhìn không gian gần một điểm, và đầy đủ hóa của nó nhìn không gian đó qua một kính lúp. Một vành địa phương chính quy là một điểm tại đó không gian trơn.

Cùng các công cụ phục vụ lý thuyết số và hình học. Vành các số nguyên của một trường số và vành của một đường cong afin trơn đều là miền Dedekind, và các iđêan của chúng phân tích thành tích các iđêan nguyên tố theo cùng một cách. Nhóm lớp iđêan đo một vành như vậy cách sự phân tích duy nhất bao xa, và nó là $\mathbb{Z}/2$ với $\mathbb{Z}[\sqrt{-5}]$. Cuốn sách kết thúc với cơ sở Gröbner, công cụ biến nhiều câu hỏi của sách thành các phép tính mà một chương trình làm được.

Khi học xong cuốn sách, bạn có thể:

- vẽ phổ của $\mathbb{Z}$, $\mathbb{Z}[x]$, $k[x, y]$ và $\mathbb{Z}/n$, tìm các điểm đóng và các điểm tổng quát của nó, và đọc ra các iđêan nguyên tố tối tiểu và các thành phần bất khả quy;
- địa phương hóa một vành và một môđun tại một iđêan nguyên tố, tại một phần tử và tại một tập nhân bất kỳ, và chứng minh rằng một tính chất là địa phương;
- chứng minh rằng một vành là vành Artin đúng khi nó là vành Noether có số chiều 0, và tách một vành Artin thành các nhân tử địa phương;
- tìm một phân tích nguyên sơ tối tiểu, các iđêan nguyên tố liên kết và các iđêan nguyên tố nhúng của một iđêan, và chứng minh rằng các căn không phụ thuộc vào phân tích;
- quyết định một phần tử có nguyên hay không, tính bao đóng nguyên của các miền nguyên nhỏ, và dùng các định lý nằm trên, đi lên và đi xuống;
- chứng minh định lý không điểm Hilbert ở dạng yếu và dạng mạnh, và dùng chuẩn hóa Noether để chứng minh rằng $k[x_1, \dots, x_n]$ có số chiều $n$;
- chứng minh định lý iđêan chính của Krull và định lý độ cao, và tính độ cao của một iđêan;
- dựng đầy đủ hóa $I$-adic, chứng minh bổ đề Artin-Rees và định lý giao Krull, và tính toán trong $\mathbb{Z}_p$ và $k[[x]]$;
- tính hàm Hilbert của một vành phân bậc và hàm Hilbert-Samuel của một vành địa phương, và chứng minh định lý số chiều;
- chứng minh rằng một miền nguyên Noether địa phương có số chiều 1 là một vành định giá rời rạc đúng khi nó đóng nguyên, phân tích các iđêan trong một miền Dedekind, và tính nhóm lớp của $\mathbb{Z}[\sqrt{-5}]$;
- quyết định một vành địa phương có chính quy hay không bằng chiều nhúng của nó và bằng tiêu chuẩn Jacobi;
- kiểm tra tính phẳng bằng các iđêan và bằng các quan hệ, và dùng tính phẳng trung thành và định lý đi xuống cho các ánh xạ phẳng;
- chia cho nhiều đa thức, chạy thuật toán Buchberger, và dùng cơ sở Gröbner để kiểm tra một phần tử có thuộc một iđêan không, khử biến và tính hàm Hilbert.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ tư đại học đã học xong A5 Lý thuyết Galois và A6 Môđun. Sách cũng dành cho người lớn tự học. Bạn có thể học cùng bạn bè hoặc một lớp, cùng nhau tính các iđêan bằng tay và so chúng với các chương trình. G7 Đa tạp đại số, T2 Lý thuyết số đại số, A16 Vành Cohen-Macaulay, G25 Hình học liên thuộc và tòa nhà và A13 K-lý thuyết đại số bắt đầu từ cuốn sách này. G13 Lược đồ đến với nó qua G7.

Từ A4 Vành, bạn cần các Chương 1 đến 5, 7, 8 và 11. Các chương này cho các iđêan nguyên tố và iđêan tối đại, vành các thương của một miền nguyên, sự phân tích và sự thất bại của nó trong $\mathbb{Z}[\sqrt{-5}]$, và các vành đa thức với bổ đề Gauss. Chúng cũng cho định lý phần dư Trung Hoa, các môđun, định lý cơ sở Hilbert, bổ đề Dickson, các đa tạp và định lý Lasker-Noether. A4, Mục 3.7 đã phát biểu rằng vành $R_P$ là địa phương và để chứng minh đầy đủ lại cho cuốn sách này, và Chương 2 đưa ra chứng minh đó. A4, Mục 11.5 đã nêu tên định lý không điểm Hilbert, và Chương 6 chứng minh nó.

Từ A5, bạn cần phần cốt lõi của nó, các Chương 1, 2, 4 và 6, cùng các Chương 5 và 11 và các Mục 12.1 và 12.2. Các phần này cho các mở rộng hữu hạn và mở rộng đại số với bậc của chúng, tính tách được, các trường hữu hạn, các cơ sở siêu việt và bậc siêu việt. Chương 6 của cuốn sách này chứng minh rằng số chiều của một miền afin là bậc siêu việt của nó. Mục 12.1 của A5 đặt mọi trường hữu hạn đặc số $p$ vào một bao đóng đại số, và Chương 8 của cuốn sách này dùng các giới hạn ngược của Mục 12.2.

Từ A6, bạn cần các Chương 1 đến 9 và các Mục 12.1 đến 12.5. Các phần này cho các môđun, các dãy khớp, các môđun xạ ảnh, nội xạ và phẳng, tích tensor và môđun địa phương hóa, độ dài, các vành địa phương và bổ đề Nakayama. Lộ trình đọc từ A6 đến cuốn sách này gồm các Chương 1 đến 7 và 9 và các Mục 12.1 đến 12.3. Hãy đọc thêm các Mục 8.3 đến 8.5 và các Mục 12.4 và 12.5 của A6, những mục mà lộ trình đó bỏ qua. Chương 2 của cuốn sách này dùng các iđêan Fitting của A6, Mục 8.5, và Chương 5 dùng định lý Cayley-Hamilton cho môđun của A6, Mục 8.4. Chương 9 dùng chuỗi Hilbert của A6, Mục 8.3, và Chương 3 dùng căn lũy linh và định lý Hopkins-Levitzki của A6, các Mục 12.4 và 12.5. A6, Mục 3.4 đã phát biểu định lý Steinitz về các môđun $I \oplus J$ trên một miền Dedekind, và Mục 10.7 chứng minh nó.

Bao đóng của cuốn sách này cũng chứa A1, A2, A3, F1, N1 và các tập phổ thông trừ S22. G1 Tôpô, N3 Giải tích thực, T1 Lý thuyết số sơ cấp và A8 Biểu diễn của nhóm hữu hạn không nằm trong bao đóng. Nhiều bạn đọc đã gặp chúng, và bốn mục là các liên kết đến chúng. Mục 1.8 liên kết đến các không gian tôpô của G1, và Mục 5.8 đến các số nguyên đại số của A8. Mục 8.9 liên kết đến phép bổ sung đầy đủ các không gian mêtric của N3, và Mục 10.8 đến định giá $p$-adic của T1. Bạn có thể bỏ qua các mục liên kết này. Hãy làm bài kiểm tra @sec:a7-are-you-ready trước. Bài mất khoảng 45 phút. Mỗi đáp án nêu tên mục của A4, A5 hoặc A6 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một câu hỏi mở đầu về một trong các vành của @sec:a7-rings, chẳng hạn làm thế nào để nghịch đảo 2 trong $\mathbb{Z}/6$, nơi $2 \cdot 3 = 0$. Chương trả lời câu hỏi bằng tay trên vành đó trước khi phát biểu một định lý cho mọi vành.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng.
4. Các mục. Mỗi mục trình bày các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ có lời giải. Một chứng minh dài bắt đầu bằng kế hoạch của nó theo các bước đánh số, và chứng minh đi theo kế hoạch đó.
5. Chương trình. Mỗi chương có một gói trong ngôn ngữ Go, trong thư mục `examples/A7` của mã nguồn cuốn sách, với các phép kiểm thử kiểm tra nó. Mỗi chương cũng có 9 đến 11 hình, mỗi hình được một chương trình vẽ ra.
6. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
7. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu trong toán học sau này, và các sách khác.
8. Một bản tóm tắt.
9. Mười tám bài tập trên một thang bốn bậc. Một sao (★) là một áp dụng trực tiếp của một mục. Hai sao (★★) cần chọn một phương pháp hay dùng hai mục cùng nhau. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo kinh điển. Một bài tập yêu cầu bạn tính toán với chương trình của chương, và một bài yêu cầu bạn viết một chứng minh bằng Lean. Mọi bài tập đều có lời giải hoặc gợi ý.

Một vài định lý được phát biểu không chứng minh, vì chứng minh của chúng cần nhiều hơn những gì cuốn sách này chứa được. Định lý Hochster về những không gian là phổ trong Chương 1 và định lý cấu trúc của Cohen cho các vành địa phương đầy đủ trong Chương 8 nằm trong số đó. Định lý Serre rằng một địa phương hóa của một vành địa phương chính quy là chính quy trong Chương 11, và định lý rằng một họ phẳng các đa tạp xạ ảnh giữ nguyên đa thức Hilbert của nó trong Chương 12 cũng vậy. Văn bản đánh dấu mỗi định lý đó, nói nơi tìm chứng minh, và kiểm tra nó trên các vành của cuốn sách.

Sau nhiều phát biểu của cuốn sách này có một khung mang tên “Trong Lean”. Khung này cho biết tên của phát biểu trong Lean và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua nó. Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh, và F1, Chương 12 dạy cách đọc nó. Thư viện Lean Mathlib có phổ nguyên tố với tôpô của nó, địa phương hóa, các vành Noether và vành Artin, và định lý Lasker-Noether. Nó có bao đóng nguyên với các định lý đi lên và đi xuống, định lý không điểm, chuẩn hóa Noether, và các định lý iđêan chính và độ cao của Krull. Nó có bổ đề Artin-Rees, định lý giao Krull, đầy đủ hóa adic, các vành định giá, các miền Dedekind với nhóm lớp, các vành địa phương chính quy, tính phẳng và thuật toán chia cho các thứ tự đơn thức. Nó không có định lý số chiều cho một vành Noether địa phương, không có hàm Hilbert-Samuel, không có tiêu chuẩn Jacobi và không có thuật toán Buchberger, nên thư viện của bộ sách tự chứng minh các kết quả này.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc chứng minh của một định lý về mọi vành, hãy tính iđêan bằng tay trên một trong các vành xuyên suốt, và kiểm tra định lý trên vành đó. Sau khi đọc chứng minh, hãy gấp sách lại và viết lại nó bằng lời của bạn.

Cuốn sách giữ bốn quy tắc.

- Các vành như nhau xuất hiện suốt cuốn sách, và @sec:a7-rings liệt kê chúng. Mỗi chương gặp chúng trước khi gặp một định lý.
- Một hình vẽ hay một iđêan đã tính sẵn đi trước mỗi bước trừu tượng. Mỗi định nghĩa được thấy lần đầu trên một trong các vành này, và theo sau mỗi định lý là một phép kiểm tra trên một trong số chúng.
- Mọi iđêan, phân tích và hàm Hilbert mà văn bản in ra đều được một chương trình Go tính lại, bằng số học hữu tỉ hoặc số học modulo chính xác, nên bạn có thể tự tính lại chúng.
- Mỗi chương có 9 đến 11 hình, mỗi hình được một chương trình trong thư mục `figs/A7` vẽ ra. Các hình cho thấy các phổ theo cách Mumford vẽ, các điểm thực của các đường cong và mặt, các dàn iđêan, các cầu thang của iđêan đơn thức và các nhóm giá trị của các định giá.

Bạn có thể kiểm tra một số con số của cuốn sách ngay bây giờ. Với thứ tự từ điển và $x > y > z$, cơ sở Gröbner rút gọn của iđêan $(y - x^2, z - x^3)$ là $x^2 - y$, $xy - z$, $xz - y^2$ và $y^3 - z^2$. Phần tử duy nhất của nó không chứa $x$ là $y^3 - z^2$, phương trình của đường cong có điểm lùi. Nón $xz = y^2$ có hàm Hilbert $2n + 1$, và đường bậc ba xoắn có $3n + 1$. Với đường cong có điểm nút và với đường cong có điểm lùi, độ dài của $A/\mathfrak{m}^n$ là $2n - 1$, nên bội là 2 và số chiều là 1. Vành $k[x, y]/(x^2, xy)$ có hàm Hilbert $1, 2, 1, 1, 1, \dots$. Các Chương 9 và 13 giải thích các con số này.

Hãy chạy chương trình của một chương sau khi bạn đã làm một trường hợp nhỏ bằng tay. Rồi so iđêan của bạn với iđêan của chương trình. Nếu chúng khác nhau, trước hết hãy kiểm tra rằng bạn đã dùng cùng một thứ tự đơn thức.

## Ký hiệu

Mọi vành đều giao hoán và có đơn vị 1, và $A$, $B$ và $R$ là các vành. $k$ là một trường, và $K$ là trường các thương của một miền nguyên. $\mathfrak{p}$ và $\mathfrak{q}$ là các iđêan nguyên tố, $\mathfrak{m}$ là một iđêan tối đại, và $I$ và $J$ là các iđêan. $\operatorname{Spec} A$ là phổ nguyên tố. $V(I)$ là tập đóng các iđêan nguyên tố chứa $I$, và $D(f)$ là tập mở các iđêan nguyên tố không chứa $f$. $I(Y)$ là iđêan của một tập $Y$ các iđêan nguyên tố. $\operatorname{rad}(I)$ là căn của $I$, và $\operatorname{nil}(A)$ là căn lũy linh.

$S^{-1}A$ là địa phương hóa tại một tập nhân $S$, $A_\mathfrak{p}$ là địa phương hóa tại $\mathfrak{p}$, và $A_f$ là địa phương hóa tại các lũy thừa của $f$. $k(\mathfrak{p}) = A_\mathfrak{p}/\mathfrak{p}A_\mathfrak{p}$ là trường thặng dư của $\mathfrak{p}$. Với một môđun $M$, $\operatorname{Supp} M$ là giá của nó, $\operatorname{Ann} M$ là linh hóa tử của nó và $\operatorname{Ass} M$ là tập các iđêan nguyên tố liên kết của nó. $\dim A$ là chiều Krull, và $\operatorname{ht} \mathfrak{p}$ là độ cao của $\mathfrak{p}$. $(A, \mathfrak{m}, k)$ là một vành địa phương với iđêan tối đại $\mathfrak{m}$ và trường thặng dư $k$.

$\hat{A}$ là đầy đủ hóa $I$-adic, và $\operatorname{gr}_I(A)$ là vành phân bậc liên kết. $H_M(n)$ là hàm Hilbert của một môđun phân bậc. Hàm Hilbert-Samuel của một iđêan $\mathfrak{m}$-nguyên sơ $\mathfrak{q}$ là $n \mapsto \operatorname{length}(A/\mathfrak{q}^n)$. $d(A)$ là bậc của đa thức Hilbert-Samuel, và $\delta(A)$ là số phần tử sinh ít nhất của một iđêan định nghĩa. $v$ là một định giá, và $\operatorname{Cl}(A)$ là nhóm lớp iđêan. $\operatorname{edim} A = \dim_k \mathfrak{m}/\mathfrak{m}^2$ là chiều nhúng. Trong Chương 13, $<$ là một thứ tự đơn thức, $\operatorname{LT}(f)$ là hạng tử cao nhất và $\operatorname{LM}(f)$ là đơn thức cao nhất của $f$, $\operatorname{in}(I)$ là iđêan khởi đầu, và $S(f, g)$ là S-đa thức.

Chữ $V$ chỉ một tập các iđêan nguyên tố, hoặc trong Chương 6 một tập các điểm, chứ không phải một không gian vectơ. Chữ $v$ là một định giá, chứ không phải một vectơ. Một tham chiếu như “A4, Định lý 11.4” trỏ tới một kết quả của A4.

## Sáu phần

Phần I, các Chương 1 và 2, là phổ và địa phương hóa. Chương 1 dựng phổ với tôpô Zariski của nó, căn lũy linh và căn, các thành phần bất khả quy và các điểm tổng quát, và chiều Krull. Nó chứng minh rằng $\mathbb{Z}[x]$ có số chiều 2. Chương 2 dựng các phân thức trong một vành có ước của không, các iđêan và môđun của một địa phương hóa, các tính chất địa phương, giá của một môđun và các thớ của một đồng cấu vành.

Phần II, các Chương 3 và 4, nói về các điều kiện hữu hạn. Chương 3 chứng minh định lý Cohen, và rằng một vành là vành Artin đúng khi nó là vành Noether có số chiều 0. Nó tách một vành Artin thành một tích các vành địa phương. Chương 4 chứng minh rằng các căn của một phân tích nguyên sơ tối tiểu không phụ thuộc vào phân tích, dựng các iđêan nguyên tố liên kết của một môđun, và tính phân tích $(x^2, xy) = (x) \cap (x^2, y)$.

Phần III, các Chương 5 và 6, là tính nguyên và định lý không điểm. Chương 5 dựng các mở rộng nguyên và các bao đóng nguyên, và chứng minh các định lý nằm trên, đi lên và đi xuống. Nó đọc các thớ của $\mathbb{Z} \subset \mathbb{Z}[i]$ trên 2, 3 và 5 như một mô hình của định lý nằm trên. Chương 6 chứng minh bổ đề Zariski, định lý không điểm yếu và mạnh và chuẩn hóa Noether. Nó chứng minh rằng số chiều của một miền afin là bậc siêu việt của nó.

Phần IV, các Chương 7 đến 9, là lý thuyết số chiều. Chương 7 chứng minh định lý iđêan chính của Krull và định lý độ cao, và chứng minh rằng iđêan của đường bậc ba xoắn có độ cao 2 nhưng cần ba phần tử sinh. Chương 8 dựng đầy đủ hóa $I$-adic, chứng minh bổ đề Artin-Rees và định lý giao Krull, và nâng các nghiệm bằng phương pháp Hensel. Chương 9 dựng các hàm Hilbert và các hàm Hilbert-Samuel. Nó chứng minh định lý số chiều, cột mốc của cuốn sách. Với một vành Noether địa phương, số chiều, bậc của đa thức Hilbert-Samuel và số phần tử sinh ít nhất của một iđêan định nghĩa là bằng nhau.

Phần V, các Chương 10 và 11, nói về số chiều một và tính chính quy. Chương 10 dựng các vành định giá, các vành định giá rời rạc và các miền Dedekind. Nó phân tích các iđêan thành tích các iđêan nguyên tố, tính nhóm lớp của $\mathbb{Z}[\sqrt{-5}]$, và chứng minh định lý Steinitz về các môđun trên một miền Dedekind. Chương 11 dựng các vành địa phương chính quy, chứng minh rằng chúng là miền nguyên, và quyết định những điểm nào của một đa tạp là trơn bằng tiêu chuẩn Jacobi.

Phần VI, các Chương 12 và 13, là tính phẳng và tính toán. Chương 12 kiểm tra tính phẳng bằng các iđêan và bằng các quan hệ, dựng các ánh xạ phẳng trung thành, và chứng minh định lý đi xuống cho các ánh xạ phẳng. Nó chứng minh rằng một đầy đủ hóa là phẳng. Chương 13 dựng các thứ tự đơn thức, thuật toán chia trong nhiều biến, cơ sở Gröbner và thuật toán Buchberger. Nó dùng chúng để kiểm tra một phần tử có thuộc một iđêan không, để khử biến và để tính các hàm Hilbert.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn đến một nhóm các cuốn sách sau. Chương trình của @fig:a7-chapter-graph kiểm tra rằng mỗi lộ trình chứa mọi chương mà các định lý chính trong các chương của nó dùng. Một vài ví dụ dùng nhiều hơn, và các lộ trình dưới đây nêu rõ chúng.

- Phần cốt lõi, cho mọi bạn đọc: các Chương 1 đến 4.
- Lộ trình đến cột mốc: phần cốt lõi, rồi các Chương 7, 8 và 9. Một số ví dụ trong Chương 7 dùng số chiều của một đại số afin ở Mục 6.6 và định lý không điểm mạnh ở Mục 6.4. Bạn có thể công nhận hai kết quả này.
- Lộ trình đến G7 Đa tạp đại số: phần cốt lõi, rồi các Chương 5 đến 9, các Mục 10.1 đến 10.3, và Chương 11.
- Lộ trình đến T2 Lý thuyết số đại số: phần cốt lõi, rồi các Chương 5 và 10.
- Lộ trình đến G13 Lược đồ: phần cốt lõi, rồi các Chương 5, 7 và 8, các Mục 10.1 đến 10.4, và Chương 12. Với các ví dụ trong Chương 7, xem lộ trình đến cột mốc. Cuối Mục 12.8 dùng đa thức Hilbert, nên hãy đọc các Mục 9.2 và 9.3 trước đó.
- Lộ trình đến A16 Vành Cohen-Macaulay: các Chương 1 đến 9, các Mục 10.1 đến 10.3, và các Chương 11 và 12. Một mệnh đề của Mục 12.2 dùng các miền Dedekind của Mục 10.4, và bạn có thể bỏ qua nó.
- Một khóa học một học kỳ: các Chương 1 đến 7.
