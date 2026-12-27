---
title: "Cách dùng cuốn sách này"
source: content/T2-algebraic-number-theory/00-front/01-t2-how-to-use.md
source_hash: "6eaeea20"
translator: agent
reviewed_by: ""
---

Trong vành $\mathbb{Z}[\sqrt{-5}]$, số 6 có hai cách phân tích, $2 \cdot 3$ và $(1 + \sqrt{-5})(1 - \sqrt{-5})$. Không nhân tử nào trong bốn nhân tử này tách tiếp được, nên phân tích duy nhất không đúng ở đây. Bây giờ hãy nhìn một tổng mà thoạt đầu không liên quan gì đến vành này.

$$1 + \frac13 + \frac17 + \frac19 - \frac1{11} - \frac1{13} - \frac1{17} - \frac1{19} + \frac1{21} + \dots$$

Các mẫu số là những số nguyên tố cùng nhau với 10. Dấu của $1/n$ phụ thuộc vào $n$ modulo 20, và là dấu cộng trong các lớp 1, 3, 7 và 9. Tám số hạng đầu cho 1.308, và các số hạng với $n < 20000$ cho 1.4049. Giá trị đúng là $h\pi/\sqrt{20}$, và $\pi/\sqrt{20} = 0.70248...$, nên $h = 2$.

Số nguyên $h$ là số lớp của trường $\mathbb{Q}(\sqrt{-5})$. Nó bằng 1 khi phân tích duy nhất đúng trong vành các số nguyên của trường, và nếu không thì nó đo mức độ sai của tính chất này. Vậy một tổng các phân số biết các số phân tích thế nào trong $\mathbb{Z}[\sqrt{-5}]$. Năm 1839, Dirichlet chứng minh những công thức như vậy cho các trường bậc hai, và Dedekind tìm ra công thức đúng cho mọi trường số. Cuốn sách này xây dựng lần lượt các đối tượng của công thức đó và chứng minh nó trong Chương 10. @fig:t2-chapter-graph cho thấy mười một chương của cuốn sách trong bốn phần và cách chúng phụ thuộc vào nhau.

::: figure fig:t2-chapter-graph {fig=t2-front-chapter-graph width=0.95}
Mười một chương của cuốn sách này, với tên ngắn, trong các khung của bốn phần. Các Chương 1 đến 7 và 10, được tô nền, chứa chứng minh của cột mốc. Một mũi tên từ một chương đến một chương khác cho biết chương thứ hai dùng chương thứ nhất. Một chương cũng có thể dùng các chương mà từ đó có một đường các mũi tên đi đến nó. Một chương thường chỉ dùng vài mục của một chương mà nó dùng, và các lộ trình đọc dưới đây tính đến điều này. Chỉ những mũi tên mà không đường mũi tên nào khác cho được là được vẽ.
:::

## Vì sao nên đọc

Nhiều câu hỏi về số nguyên trở nên dễ hơn trong một vành lớn hơn. Để giải $x^2 + 5 = y^3$ trong các số nguyên, hãy viết vế trái thành $(x + \sqrt{-5})(x - \sqrt{-5})$. Để nghiên cứu $x^p + y^p = z^p$, hãy dùng một căn của đơn vị $\zeta$ cấp $p$ và tách vế trái thành $p$ nhân tử tuyến tính. Năm 1847, điều này trông như một chứng minh của định lý lớn Fermat. Chứng minh đó dùng phân tích duy nhất trong vành lớn hơn, và tính chất này có thể sai.

Kummer và Dedekind đã sửa phương pháp này. Mọi iđêan khác không của vành lớn hơn là tích của các iđêan nguyên tố theo đúng một cách. Các iđêan chia thành các lớp, và số lớp cho biết chúng cách các iđêan chính bao xa. Cuốn sách này chứng minh rằng số lớp là hữu hạn, và tìm cấu trúc của các phần tử khả nghịch, tức các phần tử có nghịch đảo cũng nằm trong vành. Cả hai chứng minh đều nhìn vành như một dàn trong không gian và tìm một điểm của dàn trong một vật lồi.

Cột mốc của cuốn sách là công thức số lớp giải tích. Một trường số $K$ có một hàm zeta $\zeta_K(s)$, là một tổng trên các iđêan của vành các số nguyên của nó. Hàm này có một cực điểm tại $s = 1$, và thặng dư ở đó là

$$\frac{2^{r_1} (2\pi)^{r_2} h R}{w \sqrt{\lvert d \rvert}}.$$

Ở đây $h$ là số lớp, $R$ đo độ lớn của các phần tử khả nghịch, $w$ đếm các căn của đơn vị trong $K$, và $d$ là biệt thức. Số $r_1$ đếm các cách đặt $K$ vào các số thực, và $r_2$ đếm các cặp cách khác đặt nó vào các số phức.

Khi học xong cuốn sách, bạn có thể:

- quyết định một số đại số có phải là số nguyên đại số hay không, và tìm một cơ sở nguyên và biệt thức của một trường có bậc nhỏ;
- tính chuẩn của một iđêan, và dùng các iđêan để giải những phương trình như $x^2 + 5 = y^3$;
- tìm cách một số nguyên tố phân tích trong một trường số, từ một đa thức modulo $p$ hay từ một phần tử Frobenius;
- dùng các dàn và định lý Minkowski để tìm các phần tử nhỏ của các iđêan;
- tính nhóm lớp của một trường có biệt thức nhỏ, kèm chứng minh;
- tìm hạng của nhóm các phần tử khả nghịch, các phần tử khả nghịch cơ bản trong những trường hợp nhỏ, và số điều chỉnh;
- đi lại giữa các dạng toàn phương và các iđêan của các trường bậc hai, và quyết định bằng một đồng dư những số nguyên tố nào có dạng $x^2 + 5y^2$;
- chứng minh trường hợp thứ nhất của định lý lớn Fermat cho mọi số nguyên tố chính quy;
- chứng minh công thức số lớp, và dùng nó để tính một số lớp;
- tính toán với các số $p$-adic, dùng bổ đề Hensel, và kiểm tra một phương trình trên $\mathbb{Q}$ trong mọi bổ sung đầy đủ.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ tư đại học đã học xong T1 Lý thuyết số sơ cấp, A7 Đại số giao hoán và N5 Giải tích phức. Sách cũng dành cho người lớn tự học, cùng bạn bè hay trong một nhóm học. Hai cuốn sách sau bắt đầu từ cuốn này, T5 Trường địa phương và T8 Xấp xỉ Diophantus.

Bạn không cần lý thuyết độ đo, tôpô vượt quá các không gian mêtric, đường cong eliptic hay lý thuyết đặc trưng của các nhóm hữu hạn. Bạn cần các phần sau của những cuốn trước.

- Từ A7: lộ trình của nó đến cuốn sách này, tức các Chương 1 đến 5 và 10. Chúng cho phổ nguyên tố, địa phương hóa, vành Noether, mở rộng nguyên và các miền Dedekind. Các Chương 1 và 2 của cuốn sách này chỉ dùng Chương 5 của A7. Chương 10 của A7 cần từ Chương 3 trở đi.
- Từ A5: Chương 1 cho bậc, chuẩn và vết, và Chương 4 cho các mở rộng tách được và định lý phần tử nguyên thủy. Bạn cũng cần Chương 2 cho các trường phân rã, và các Chương 5 đến 7 cho các trường hữu hạn, nhóm Galois và các trường chia đường tròn. Mục 8.4 cho định lý 90 của Hilbert. Các Mục 10.1, 10.4 và 10.5 cho biệt thức, phép rút gọn modulo một số nguyên tố và phát biểu của định lý Chebotarev.
- Từ A4: các Chương 1 đến 9. Chúng cho iđêan và vành thương, các vành bậc hai, phân tích duy nhất, đa thức bất khả quy, và dạng chuẩn Smith với các cơ sở xếp chồng.
- Từ T1: lộ trình của nó đến cuốn sách này, tức các Chương 1 đến 4 và 6 đến 9. Chúng cho đồng dư, luật thuận nghịch bậc hai, tổng các bình phương, liên phân số, phương trình Pell và những phương trình Diophantus đầu tiên.
- Từ N5: Mục 12.6 cho hàm zeta Riemann, và trước đó là chuỗi lũy thừa, hàm chỉnh hình và thặng dư.
- Từ A3: cấu trúc của các nhóm abel hữu hạn trong Chương 8, dùng cho Chương 10.
- Từ A6: Mục 3.4 cho phát biểu của định lý Steinitz, dùng cho Mục 3.6.
- Từ N2 và N3: thể tích như tích phân, dùng cho các Chương 5 và 10, và bổ sung đầy đủ của một không gian mêtric, dùng cho Chương 11.

Bao đóng của cuốn sách này cũng chứa A1, A2, F1 và N1, và các tập phổ thông trừ S22. Hãy làm bài kiểm tra @sec:t2-are-you-ready trước. Bài mất khoảng 45 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một câu hỏi về các con số, mà chương trả lời.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng.
4. Các mục. Một ý tưởng mới được thấy lần đầu trong một trường nhỏ, với những con số mà bạn kiểm tra được bằng tay. Sau đó là các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó theo các bước đánh số, và chứng minh đi theo kế hoạch đó. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán với chương trình trong ngôn ngữ Go. Ví dụ là việc tìm một cơ sở nguyên, sự phân tích của một số nguyên tố, nhóm lớp của một trường và các chữ số của một nghiệm $p$-adic. Các chương trình nằm trong thư mục `examples/T2` của mã nguồn cuốn sách, với các phép kiểm thử đối chiếu các con số của chúng.
6. Lean. Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh. Thư viện Mathlib của nó có vành các số nguyên, tính hữu hạn của nhóm lớp, định lý Dirichlet về các phần tử khả nghịch và công thức số lớp. Nó không có các số nguyên tố chính quy và không có lý thuyết giống, nên một số định lý của cuốn sách này vẫn chờ một chứng minh hình thức. Mỗi chương có một bài tập bằng Lean. Một khung mang tên “Trong Lean” cho biết tên trong Lean của phát biểu ở phía trên nó và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua khung này. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu trong toán học sau này, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một thang bốn bậc. Một sao (★) là một áp dụng trực tiếp của một mục. Hai sao (★★) cần chọn một phương pháp hay dùng hai mục cùng nhau. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, phần lớn lấy từ các bài báo. Mọi bài tập đều có lời giải hoặc gợi ý ở cuối chương của nó.

Một số định lý được phát biểu không kèm chứng minh, phần lớn vì chứng minh của chúng cần công cụ của các cuốn sách sau. Định lý Chebotarev về mật độ và phương trình hàm của $\zeta_K(s)$ là hai định lý như vậy. Văn bản đánh dấu từng định lý đó và nói nơi tìm chứng minh của nó. Sáu chương kết thúc bằng một mục có tên bắt đầu bằng “Liên kết”. Mục đó cho thấy chỗ chương gặp một cuốn sách ngoài bao đóng. Các cuốn sách đó là G1 Tôpô, G6 Mặt Riemann, T4 Đường cong eliptic và C9 Mật mã học. Không mục nào về sau của cuốn sách này dùng một mục Liên kết.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy thử tự tìm ý tưởng trong vài phút. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Hãy tính toán nhiều như bạn chứng minh. Các định lý tổng quát được tìm ra từ những bảng ví dụ, và một trường nhỏ cho thấy phần lớn các ý tưởng. Hãy tìm cách các số nguyên tố 2, 3, 5, 7 và 11 phân tích trong mỗi trường mới mà bạn gặp. Một vài trường trở lại trong nhiều chương. Hãy thử mỗi định nghĩa mới và mỗi định lý trên chúng.

- $\mathbb{Q}(\sqrt{-5})$, trường của những dòng đầu tiên trong cuốn sách này, với số lớp 2.
- $\mathbb{Q}(\sqrt{-23})$, với số lớp 3, và $\mathbb{Q}(\sqrt{-26})$, có nhóm lớp giải thích vì sao $1^2 + 26 = 3^3$.
- $\mathbb{Q}(\sqrt{10})$, một trường bậc hai thực với vô hạn phần tử khả nghịch và số lớp 2.
- $\mathbb{Q}(\sqrt[3]{2})$ và $\mathbb{Q}(\sqrt[3]{7})$, hai trường bậc ba. Trường thứ nhất có số lớp 1 và trường thứ hai có số lớp 3.
- Trường của một nghiệm của $x^3 - x^2 - 2x - 8$. Dedekind dùng nó để cho thấy một vành các số nguyên không nhất thiết có dạng $\mathbb{Z}[a]$.
- $\mathbb{Q}(\zeta_p)$, trường của các căn của đơn vị cấp $p$, với $p$ là một số nguyên tố.

Nhiều con số trong cuốn sách này được tính hai lần, bằng tay trong văn bản và bằng một chương trình của chương. Hãy làm như vậy: đoán độ lớn của một đáp số, tính nó bằng tay, rồi chạy chương trình.

## Ký hiệu

$K$ là một trường số, một mở rộng hữu hạn của $\mathbb{Q}$ có bậc $n$. Khi các trường lồng nhau, $F \subseteq K \subseteq L$. $\mathcal{O}_K$ là vành các số nguyên của $K$. Một phép nhúng là một đồng cấu từ $K$ vào $\mathbb{C}$, và được viết là $\sigma$ hay $\tau$. Trong Chương 4, cùng các chữ đó là các phần tử của một nhóm Galois, và trong Chương 10, $\sigma$ là phần thực của $s$. Có $r_1$ phép nhúng thực và $r_2$ cặp phép nhúng phức, nên $n = r_1 + 2r_2$.

$\operatorname{N}_{L/K}$ và $\operatorname{Tr}_{L/K}$ là chuẩn và vết, và chúng không có chỉ số khi trường dưới là $\mathbb{Q}$. $\operatorname{disc}$ là biệt thức của một cơ sở hay của một đa thức, và $d_K$ là biệt thức của trường $K$, kèm dấu của nó. Trong Chương 8, $d$ là một biệt thức cơ bản và $\chi_d$ là đặc trưng của nó.

$\mathfrak{a}$ và $\mathfrak{b}$ là các iđêan hay iđêan phân, và $\operatorname{N}\mathfrak{a}$ là chuẩn của một iđêan, một số nguyên dương. Cụm từ “số nguyên tố” chỉ một số nguyên tố của $\mathbb{Z}$. Một iđêan nguyên tố khác không $\mathfrak{p}$ của $\mathcal{O}_K$ được gọi là một nguyên tố của $K$, và $\mathfrak{P}$ là một nguyên tố của $L$ nằm trên nó. $e$, $f$ và $g$ là chỉ số phân nhánh, bậc thặng dư và số các nguyên tố nằm trên $p$. Chữ $f$ cũng là một đa thức hay một dạng toàn phương, và khi đó các biến của nó được viết ra, như trong $f(x)$.

$\operatorname{Cl}(K)$ là nhóm lớp iđêan và $h_K$ là cấp của nó. $\mu_K$ là nhóm các căn của đơn vị trong $K$ và $w_K$ là cấp của nó. T1 dùng $\mu$ cho hàm Möbius. $\varepsilon$ là một phần tử khả nghịch và $R_K$ là số điều chỉnh, và chỉ số $K$ được bỏ đi khi trường đã rõ. $\Lambda$ là một dàn trong $\mathbb{R}^n$, và $\operatorname{covol}(\Lambda)$ là thể tích của ô của nó. C9 viết $L$ và $\det(L)$ cho chúng. $M_K$ là cận Minkowski. $\zeta_n$ là một căn của đơn vị cấp $n$, $\zeta(s)$ là hàm zeta Riemann và $\zeta_K(s)$ là hàm zeta Dedekind của $K$. $\lvert x \rvert_p$ là giá trị tuyệt đối $p$-adic, $\mathbb{Q}_p$ là trường các số $p$-adic và $\mathbb{Z}_p$ là vành các số nguyên $p$-adic. Một tham chiếu như “A7, Mục 5.3” chỉ đến một mục của A7.

## Bốn phần

Phần I, các Chương 1 và 2, là về các số nguyên của các trường số. Chương 1 định nghĩa vành $\mathcal{O}_K$, đặt $K$ vào các số phức, và chứng minh rằng $\mathcal{O}_K$ có một cơ sở trên $\mathbb{Z}$. Chương 2 dùng chuẩn, vết và biệt thức để tìm một cơ sở như vậy, và để chứng minh rằng không thiếu số nguyên nào.

Phần II, các Chương 3 và 4, là về các iđêan và các nguyên tố. Chương 3 phân tích các iđêan thành các iđêan nguyên tố, định nghĩa chuẩn của một iđêan, và dùng các lớp iđêan cho hai phương trình. Chương 4 hỏi một số nguyên tố phân tích thế nào trong một vành lớn hơn. Chương tìm câu trả lời từ một đa thức modulo $p$, chỉ ra những số nguyên tố nào phân nhánh, và chứng minh luật thuận nghịch bậc hai bằng các phần tử Frobenius.

Phần III, các Chương 5 đến 7, là về các dàn, các lớp và các phần tử khả nghịch. Chương 5 chứng minh định lý Minkowski về các điểm của dàn trong các vật lồi, và tìm một phần tử nhỏ trong mỗi iđêan. Chương 6 dùng nó để chứng minh rằng nhóm lớp là hữu hạn, và để tính các nhóm lớp. Chương 7 chứng minh định lý Dirichlet về các phần tử khả nghịch, và tìm các phần tử khả nghịch cơ bản.

Phần IV, các Chương 8 đến 11, đi theo bốn hướng. Chương 8 nghiên cứu các trường bậc hai bằng các dạng toàn phương hai biến của Gauss. Chương 9 nghiên cứu các trường của các căn của đơn vị, và chứng minh trường hợp thứ nhất của định lý lớn Fermat cho các số nguyên tố chính quy. Chương 10 đếm các iđêan và chứng minh cột mốc, rồi chứng minh định lý Dirichlet về các số nguyên tố trong cấp số cộng. Chương 11 dựng các số $p$-adic, và tìm mọi chỗ của một trường số.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng, trừ hai mục mà một lộ trình nêu tên. Chương trình của @fig:t2-chapter-graph kiểm tra điều này theo từng mục.

- Cột mốc: các Chương 1 đến 7, rồi các Mục 10.1 đến 10.5.
- Định lý lớn Fermat cho các số nguyên tố chính quy: các Chương 1 đến 4, rồi các Mục 9.1 đến 9.7.
- Các trường bậc hai: các Chương 1 đến 4, rồi Chương 8, với các Mục 10.1 và 10.7 như một cái nhìn thứ hai. Mục 10.7 coi công thức số lớp của Mục 10.5 và các hàm L của Mục 10.6 như đã cho.
- Lộ trình đến T5 Trường địa phương: các Chương 1 đến 8 và 11.
- Lộ trình đến T8 Xấp xỉ Diophantus: các Chương 1 đến 8 và các Mục 11.1 đến 11.7.
- Một khóa học một học kỳ: các Chương 1 đến 3, các Mục 4.1 đến 4.5, và các Chương 5 đến 7.
