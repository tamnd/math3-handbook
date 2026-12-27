---
title: Cách dùng cuốn sách này
source: content/A5-galois-theory/00-front/01-a5-how-to-use.md
source_hash: "2fefd522"
translator: agent
reviewed_by: ""
---

Công thức nghiệm bậc hai giải $x^2 + bx + c = 0$ bằng một căn bậc hai. Vào thế kỷ mười sáu, các nhà đại số người Ý đã tìm ra các công thức cho phương trình bậc 3 và bậc 4, dùng căn bậc hai và căn bậc ba. Với bậc 5 không ai tìm ra công thức, và vào thế kỷ mười chín Ruffini, Abel và Galois đã chỉ ra vì sao. Cuốn sách này chứng minh rằng các nghiệm của $x^5 - 4x + 2$ không thể viết được bằng $+$, $-$, $\times$, $\div$ và các căn bậc $n$, bắt đầu từ các số nguyên. Cùng các ý tưởng đó chỉ ra rằng không có phép dựng hình nào bằng thước và compa gấp đôi được một khối lập phương hay chia ba được một góc $60^\circ$. Chúng cũng chỉ ra rằng một trường có $q$ phần tử tồn tại khi và chỉ khi $q$ là một lũy thừa của một số nguyên tố. Công cụ là nhóm Galois của một mở rộng trường: một nhóm hữu hạn, thứ mà A3 đã dạy bạn nghiên cứu, gắn với một trường, thứ mà A4 đã dạy bạn xây dựng. Định lý Galois ghép các nhóm con của nhóm này với các trường nằm giữa hai đầu. @fig:a5-chapter-graph cho thấy năm phần của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:a5-chapter-graph {fig=a5-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này trong năm phần, với tiêu đề ngắn. Mọi phần đều dùng Phần I, nên Phần I được vẽ như một dải nằm dưới các phần khác. Một mũi tên từ một phần tới một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Một phần cũng dùng mọi phần mà từ đó có một đường đi gồm các mũi tên tới được nó, nên Phần IV dùng Phần II thông qua Phần III.
:::

## Vì sao nên đọc

Lý thuyết Galois biến một câu hỏi về trường thành một câu hỏi về nhóm hữu hạn, và câu hỏi về nhóm thì trả lời được. Nó quyết định những độ dài nào dựng được bằng thước và compa, và những đa giác đều nào, và nó giải thích phép dựng đa giác đều 17 cạnh của Gauss. Nó quyết định những phương trình nào giải được bằng căn thức. Nó mô tả mọi trường hữu hạn, và các trường hữu hạn là nền móng để xây dựng các mã, hệ mã AES và phần lớn mật mã học. Nó cũng là điểm khởi đầu của lý thuyết số đại số: nhóm của một đa thức trên $\mathbb{Q}$ lại hiện ra trong cách đa thức đó phân tích modulo mỗi số nguyên tố.

Khi đọc xong cuốn sách, bạn có thể:

- tính bậc của một mở rộng trường, đa thức tối tiểu của một phần tử, và các nghịch đảo, chuẩn và vết trong một trường $K(\alpha)$;
- xây dựng trường phân rã của một đa thức và đếm các tự đẳng cấu của nó;
- quyết định những độ dài nào và những đa giác đều nào dựng được bằng thước và compa, và chứng minh rằng không thể gấp đôi khối lập phương và không thể chia ba góc $60^\circ$;
- kiểm tra một đa thức có nghiệm bội hay không, và tìm một phần tử nguyên thủy của một mở rộng tách được hữu hạn;
- dựng trường $\mathbb{F}_{p^n}$, tìm một phần tử sinh của nhóm nhân của nó, liệt kê các trường con của nó, và chạy một thanh ghi dịch phản hồi tuyến tính;
- chứng minh định lý cơ bản của lý thuyết Galois, và vẽ dàn các nhóm con và dàn các trường trung gian cạnh nhau cho $\mathbb{Q}(\sqrt2, \sqrt3)$, $\mathbb{Q}(\sqrt[3]{2}, \omega)$, trường phân rã của $x^4 - 2$ và $\mathbb{Q}(\zeta_7)$;
- chứng minh rằng đa thức chia đường tròn $\Phi_n$ bất khả quy trên $\mathbb{Q}$, tính nhóm Galois của $\mathbb{Q}(\zeta_n)$, và dựng đa giác đều 17 cạnh;
- giải phương trình bậc ba và phương trình bậc bốn bằng căn thức từ các nhóm Galois của chúng, và chứng minh tiêu chuẩn Galois;
- chứng minh rằng $x^5 - 4x + 2$ không giải được bằng căn thức, và phương trình tổng quát bậc $n \ge 5$ cũng không;
- tính nhóm Galois của một đa thức bậc ba hay bậc bốn trên $\mathbb{Q}$, và đoán nhóm của một đa thức bất kỳ từ các nhân tử của nó modulo các số nguyên tố;
- xây dựng một bao đóng đại số của một trường, chứng minh rằng các số Liouville là siêu việt, và tính các bậc siêu việt;
- mô tả nhóm Galois của bao đóng đại số của $\mathbb{F}_p$ là các số nguyên profinite $\widehat{\mathbb{Z}}$, và phát biểu định lý cơ bản cho các mở rộng vô hạn.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ ba đại học đã học xong A4 Vành. Nó cũng dành cho người lớn tự học và muốn có lý thuyết trả lời các câu hỏi cổ điển về phương trình. Đây là cuốn sách đại số đầu tiên của năm thứ ba, bên cạnh A6 Môđun và A8 Biểu diễn nhóm hữu hạn. A7 Đại số giao hoán, T4 Đường cong eliptic, D5 Lý thuyết mã, F8 Lý thuyết mô hình và F12 Lịch sử toán học bắt đầu từ nó, và T2 Lý thuyết số đại số tới được nó qua A7.

Bạn cần Chương 1 đến 6 và Chương 10 của A3. Các chương này nói về nhóm và nhóm con, định lý Lagrange và dàn các nhóm con, và nhóm con chuẩn tắc và nhóm thương. Chúng cũng nói về tác động nhóm với quỹ đạo và nhóm con ổn định, các định lý Sylow, nhóm đối xứng và nhóm thay phiên, và nhóm giải được. Bạn cần Chương 1 đến 6 của A4: vành, iđêan, vành thương, trường $K[x]/(f)$ với một $f$ bất khả quy, ánh xạ Frobenius, miền Euclid, vành đa thức, bổ đề Gauss và các phép thử tính bất khả quy của đa thức. Bạn cần Chương 1 của A2, về trường, số chiều và công thức tháp, cùng đa thức tối tiểu và ma trận đồng hành của A2, Mục 5.3 và 7.2. Bạn cũng cần ước chung lớn nhất, hàm Euler và tập đếm được từ F1, Chương 8 đến 10. Hãy làm bài kiểm tra @sec:a5-are-you-ready trước. Bài mất khoảng 40 phút. Mỗi đáp án nêu tên mục của A2, A3 hoặc A4 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng đến.
4. Các mục. Mỗi mục bắt đầu bằng một trường mà bạn tính toán được trong đó, hay một ví dụ nhỏ có số, rồi đưa ra định nghĩa, định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó theo các bước được đánh số. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Một số mục đưa ra một thuật toán, cùng một chương trình viết bằng ngôn ngữ Go. Các chương trình nằm trong thư mục `examples/A5` của mã nguồn cuốn sách, cùng các phép thử kiểm tra chúng. Chúng tính toán trong các trường $\mathbb{Q}(\alpha)$ và $\mathbb{F}_q$, rút gọn các đa thức đối xứng, tìm các chu kỳ Gauss và các đa thức chia đường tròn, giải phương trình bậc ba và bậc bốn bằng công thức của chúng, đếm các nghiệm thực, và đoán các nhóm Galois từ các nhân tử modulo các số nguyên tố.
6. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
7. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
8. Một bản tóm tắt.
9. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo và các cuốn sách kinh điển. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Sau nhiều phát biểu của cuốn sách này có một khung mang tên “Trong Lean”. Khung này cho biết tên của phát biểu trong Lean và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua nó. Nhiều định lý của sách cũng được chứng minh trong Lean, một chương trình máy tính kiểm tra từng bước của một chứng minh, trong thư viện Lean của bộ sách, và mỗi chương có một bài tập trong Lean. F1, Chương 12 dạy cách đọc Lean. Thư viện Lean Mathlib có phần lớn lý thuyết Galois, nhưng không có các phép dựng hình bằng thước và compa, định lý Dedekind về các nhân tử modulo các số nguyên tố hay định lý Chebotarev, nên các định lý về những điều này chưa có chứng minh trong Lean.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy thử tự tìm ý tưởng trong vài phút. Sau khi đọc xong, hãy gấp sách lại và viết lại chứng minh bằng lời của bạn.

Bốn trường trở lại trong mọi chương: $\mathbb{Q}(\sqrt2, \sqrt3)$ bậc 4, $\mathbb{Q}(\sqrt[3]{2}, \omega)$ bậc 6, các trường $\mathbb{Q}(\zeta_n)$ tạo bởi các căn của đơn vị, và các trường hữu hạn $\mathbb{F}_{p^n}$. Trước khi đọc một định lý tổng quát, hãy kiểm tra nó trên một trong các trường đó. Khi một chương gặp một mở rộng Galois mới, hãy vẽ hai dàn cạnh nhau: các nhóm con của nhóm Galois của nó ở bên trái và các trường trung gian của nó ở bên phải. Hãy viết chỉ số trên mỗi cạnh của dàn thứ nhất và bậc trên mỗi cạnh của dàn thứ hai. Các hình của cuốn sách vẽ chúng theo cách này.

Máy tính có ích để kiểm tra các phép tính trong các trường có bậc lớn, và các chương trình Go của cuốn sách làm phần lớn các phép tính đó. Hãy làm các phép tính nhỏ bằng tay trước.

## Ký hiệu

Các trường được viết là $K$, $L$, $E$ và $F$, và $L/K$ là một mở rộng trường, với $K$ là một trường con của $L$. $[L : K]$ là bậc của nó, tức là số chiều của $L$ như một không gian vectơ trên $K$, như trong A2. $K(\alpha)$ là trường nhỏ nhất chứa $K$ và $\alpha$, và $K[\alpha]$ là vành nhỏ nhất chứa chúng. $m_\alpha$, hoặc $m_{\alpha, K}$ khi trường là quan trọng, là đa thức tối tiểu của một phần tử $\alpha$ trên $K$. $N_{L/K}$ và $\operatorname{Tr}_{L/K}$ là chuẩn của mở rộng và vết của mở rộng. $\operatorname{Aut}(L/K)$ là nhóm các tự đẳng cấu của $L$ giữ cố định $K$, và $\operatorname{Gal}(L/K)$ là cùng nhóm đó khi $L/K$ là một mở rộng Galois. $\operatorname{Gal}(f)$ là nhóm Galois của một đa thức $f$, một nhóm các hoán vị của các nghiệm của nó. $L^H$ là trường cố định của một nhóm $H$ các tự đẳng cấu của $L$.

$\mathbb{F}_q$ là trường có $q$ phần tử, và $\operatorname{Frob}$ là ánh xạ Frobenius $x \mapsto x^p$, như trong A4. $\zeta_n$ là một căn nguyên thủy bậc $n$ của đơn vị, bằng $e^{2\pi i/n}$ khi ta làm việc trong $\mathbb{C}$, và $\omega = \zeta_3$. $\Phi_n$ là đa thức chia đường tròn thứ $n$, và $\varphi$ là hàm Euler. $\mathbb{Z}/n$ là vành các số nguyên modulo $n$, và $(\mathbb{Z}/n)^\times$ là nhóm các phần tử khả nghịch của nó, như trong A3 và A4. $S_n$, $A_n$, $D_n$ và $V_4$ là nhóm đối xứng, nhóm thay phiên, nhóm nhị diện và nhóm bốn Klein của A3. $\Delta(f)$ là biệt thức của một đa thức, và $\overline{K}$ là một bao đóng đại số của $K$. $\mathbb{Z}_p$ là vành các số nguyên $p$-adic và $\widehat{\mathbb{Z}}$ là vành các số nguyên profinite. Một tham chiếu như “A3, Mục 10.3” chỉ tới một mục của A3.

## Năm phần

Phần I, Chương 1 đến 3, đưa ra ngôn ngữ của trường: mở rộng trường và bậc của chúng, phần tử đại số và đa thức tối tiểu, trường phân rã và đa thức đối xứng, và ứng dụng đầu tiên, các phép dựng hình bằng thước và compa. Phần II, Chương 4 và 5, đưa ra hai điều kiện mà một mở rộng Galois cần, tính tách được và tính chuẩn tắc, và xây dựng mọi trường hữu hạn. Phần III, Chương 6 và 7, chứng minh định lý cơ bản của lý thuyết Galois và áp dụng nó cho các trường của các căn của đơn vị. Phần IV, Chương 8 đến 10, nói về phương trình: mở rộng Kummer và tiêu chuẩn Galois cho việc giải bằng căn thức, tính không giải được của phương trình bậc năm, và việc tính các nhóm Galois. Phần V, Chương 11 và 12, đi ra ngoài các mở rộng hữu hạn, tới bao đóng đại số và các số siêu việt, và tới các nhóm Galois vô hạn mà các cuốn sách về lý thuyết số sau này nghiên cứu.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn tới một nhóm các cuốn sách về sau.

- Phần lõi, cho mọi người đọc: Chương 1, 2, 4 và 6.
- Các bài toán cổ điển: phần lõi, rồi Chương 3, 7, 8 và 9.
- Lộ trình tới trường hữu hạn và lý thuyết mã (D5): Chương 1, 2, 4, 5, 6 và 7.
- Lộ trình tới lý thuyết số (T2 và T4): phần lõi, rồi Chương 5, 7, 10 và 12.
- Lộ trình tới đại số giao hoán và lý thuyết mô hình (A7 và F8): phần lõi, rồi Chương 5 và 11. Với A7, hãy đọc thêm các Mục 12.1 và 12.2, về bao đóng đại số của một trường hữu hạn và về giới hạn ngược.
- Một khóa học một học kỳ: Chương 1 đến 4 và 6 đến 9.
