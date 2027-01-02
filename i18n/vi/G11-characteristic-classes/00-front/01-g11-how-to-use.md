---
title: "Cách dùng cuốn sách này"
source: content/G11-characteristic-classes/00-front/01-g11-how-to-use.md
source_hash: "c5285dee"
translator: agent
reviewed_by: ""
---

Lấy một mặt trơn trong không gian xạ ảnh phức $\mathbb{C}P^3$ được cho bởi một đa thức bậc $d$. Đó là một đa tạp đóng $M$ có số chiều thực 4. Ta gắn cho nó hai con số.

Con số thứ nhất đến từ phép đếm. Hai mặt đóng có định hướng trong $M$ gặp nhau tại hữu hạn điểm sau một phép đẩy nhỏ, và mỗi điểm có một dấu. Các phép đếm này cho một ma trận đối xứng gồm các số nguyên, dạng giao của $M$. Số trị riêng dương của nó trừ đi số trị riêng âm là ký số $\sigma(M)$.

Con số thứ hai đến từ phép đo. Chọn một mêtric Riemann trên $M$, và gọi $\Omega$ là ma trận độ cong của liên thông của nó. Rồi lấy tích phân:
$$ p(M) = -\frac{1}{8\pi^2} \int_M \operatorname{tr}(\Omega \wedge \Omega) . $$
Không có gì trong công thức này nói rằng kết quả là một số nguyên, hay rằng một mêtric khác cho cùng kết quả. Đây là cả hai con số với các bậc đầu tiên.

| $d$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $\sigma(M)$ | 1 | 0 | $-5$ | $-16$ | $-35$ |
| $p(M)$ | 3 | 0 | $-15$ | $-48$ | $-105$ |

Trong mỗi cột, con số thứ hai gấp ba lần con số thứ nhất. Điều này đúng với mọi đa tạp đóng có định hướng 4 chiều, với mọi mêtric. Vậy một tích phân của độ cong là một số nguyên chia hết cho 3, và nó biết các dấu trong một ma trận các số giao.

Vì sao điều này đúng? Chứng minh đi theo ba bước. Thứ nhất, $p(M)$ phụ thuộc vào phân thớ tiếp xúc của $M$ chứ không phụ thuộc vào mêtric. Nó là giá trị của một lớp đặc trưng. Thứ hai, cả hai con số bằng 0 khi $M$ là biên của một đa tạp compact có định hướng 5 chiều. Thứ ba, với mỗi $M$ có một số $m \ge 1$ sao cho $m$ bản sao của $M$ và một số bản sao của $\mathbb{C}P^2$, với một trong hai định hướng của nó, hợp lại thành một biên như vậy. Do đó chỉ cần biết cả hai con số với $\mathbb{C}P^2$, và ở đó chúng là 1 và 3.

Đây là trường hợp đầu tiên của định lý ký số Hirzebruch, định lý đúng trong mọi số chiều $4k$. Định lý này là cột mốc của cuốn sách. @fig:g11-chapter-graph cho thấy con đường dẫn tới nó và những gì theo sau.

::: figure fig:g11-chapter-graph {fig=g11-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tiêu đề ngắn, trong các khung của bốn phần. Các chương được tô bóng có những mục nằm trên lộ trình ngắn nhất tới cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng có thể dùng những chương mà từ đó có một chuỗi mũi tên dẫn tới nó. Hình chỉ vẽ những mũi tên không suy ra được từ một chuỗi các mũi tên khác.
:::

## Vì sao nên đọc

Một phân thớ vectơ đặt một không gian vectơ tại mỗi điểm của một không gian. Các mặt phẳng tiếp xúc của một mặt cầu là một ví dụ, và các đường thẳng qua 0 trong một mặt phẳng là một ví dụ khác. Mỗi mảnh nhỏ của một phân thớ là một tích, nên ở đó không thấy được gì. Phân thớ vẫn có thể xoắn khi nhìn toàn thể, như dải Möbius. Một lớp đặc trưng đo sự xoắn này bằng một lớp trong đối đồng điều.

Phương pháp luôn như nhau. Một phân thớ hạng $k$ là một ánh xạ vào một đa tạp Grassmann, không gian của mọi phẳng $k$ chiều. Vì vậy mỗi lớp trong đối đồng điều của đa tạp Grassmann cho một lớp với mỗi phân thớ. Để tính nó, bạn đi tới một không gian mà ở đó phân thớ là tổng của các phân thớ đường, bạn tính với các đa thức ở đó, và bạn trở về mà không mất gì.

Các lớp này trả lời những câu hỏi dường như không liên quan gì đến phân thớ. Mỗi mặt bậc ba trơn trong $\mathbb{C}P^3$ có đúng 27 đường thẳng. Không gian xạ ảnh $\mathbb{R}P^4$ không có phép dìm nào vào $\mathbb{R}^6$. Trong các mặt cầu có số chiều dương, chỉ $S^1$, $S^3$ và $S^7$ có một cơ sở gồm các vectơ tiếp xúc tại mỗi điểm phụ thuộc liên tục vào điểm đó. Có những đa tạp đóng tương đương đồng luân với nhau nhưng không vi phôi.

Khi học xong cuốn sách, bạn có thể:

- mô tả một phân thớ vectơ trên một không gian compact bằng một ánh xạ vào một đa tạp Grassmann, và đếm các phân thớ trên một mặt cầu;
- tính các lớp Stiefel-Whitney, Chern, Pontryagin và Euler cho các không gian xạ ảnh, các đa tạp Grassmann và các siêu mặt;
- chứng minh rằng một không gian xạ ảnh không khả song, hoặc không có phép dìm nào vào một $\mathbb{R}^m$ cho trước;
- đếm các không điểm của một lát cắt, chẳng hạn các đường thẳng trên một mặt bậc ba;
- đi từ độ cong của một liên thông tới một lớp, và chứng minh định lý Gauss-Bonnet-Chern;
- quyết định từ hữu hạn con số xem một bội nào đó của một đa tạp đóng có định hướng có là biên hay không;
- tìm các nhóm đồng luân của các mặt cầu, sai khác phần xoắn;
- tính các K-nhóm của các mặt cầu và các không gian xạ ảnh, và dùng chúng để tìm các mặt cầu khả song;
- tính một ký số từ các số Pontryagin, và dùng việc kết quả là một số nguyên;
- đọc định lý chỉ số, và tìm thấy trong đó đặc trưng Euler, ký số và giống Todd.

## Cuốn sách này dành cho ai

Cuốn sách dành cho học viên cao học, và cho những người lớn tự học. Bạn biết vành đối đồng điều và đối ngẫu Poincaré, đa tạp trơn và dạng vi phân, liên thông và độ cong. Bạn đã gặp các ánh xạ hoành và cobordism. Bạn đã thấy phân thớ tiếp xúc, dải Möbius và phân thớ tự nhiên. Bạn chưa thấy một lớp nào thuộc về một phân thớ.

Bạn cần các phần sau đây của những cuốn trước.

- Từ G4 Đa tạp: Mục 6.1 đến 6.7 về phân thớ vectơ. Mục 1.5 có các đa tạp Grassmann xem như các đa tạp, và Mục 3.4 có các đa tạp con nhúng. Mục 2.6 và 3.1 có phủ hai lớp của mặt phẳng xạ ảnh và các phép dìm. Mục 4.2 và 4.5 có phân hoạch đơn vị và phép nhúng, và Mục 9.1 và 9.3 có định hướng. Mục 10.1 đến 10.7 nói về đối đồng điều de Rham.
- Từ G5 Tôpô đại số: Mục 1.1, 1.2 và 1.6 về đồng luân và sự mở rộng của đồng luân, và Mục 5.2, 5.3 và 8.6 về phức CW. Mục 2.3 và 2.5 có nhóm cơ bản và đường tròn, và Mục 4.2, 4.3 và 4.5 có không gian phủ. Mục 4.7 có nhóm quay, và Mục 5.1 có các ô của các không gian xạ ảnh. Mục 7.2 đến 7.5, 8.2 và 8.3 nói về đồng điều. Mục 9.4 đến 9.7 và 10.2 đến 10.5 có đối đồng điều và các tích của nó, và Mục 10.7 có bất biến Hopf. Mục 11.2 đến 11.6 nói về lớp cơ bản và đối ngẫu.
- Từ G8 Hình học Riemann: Mục 2.2 và 2.4 đến 2.6 về liên thông trên phân thớ vectơ và độ cong của chúng. Chỉ Chương 7 dùng các mục này.
- Từ G9 Tôpô vi phân: Mục 2.3 và 2.4 về ánh xạ hoành, 4.2 đến 4.7 về giao có định hướng, và 5.2 đến 5.5 và 5.8 về các ống và các vành cổ. Lời giải của Chương 2 dùng Mục 1.6 về giá trị chính quy. Mục 6.3 và 6.5 nói về hàm Morse, và Mục 8.2 và 8.4 đến 8.6 nói về cobordism. Mục 1.7 đặt mỗi đa tạp vào một không gian Euclid như một tập đóng.
- Từ A2 Đại số tuyến tính nâng cao: Mục 11.2, 11.3, 12.2 và 12.3 về tích tenxơ và lũy thừa ngoài, và Mục 9.1 và 9.3 về các dạng chuẩn của ma trận.
- Từ G1 Tôpô: Mục 6.3, 7.3 và 10.4 về không gian chuẩn tắc và phân hoạch đơn vị. Mục 2.5, 3.3, 5.2 và 5.5 có tôpô cuối, không gian thương và tập compact. Mục 12.3 và 12.4 có tôpô compact-mở và luật mũ.

Bạn không cần lý thuyết đồng luân, dãy phổ, nhóm Lie, giải tích phức hay phương trình đạo hàm riêng. Cuốn sách định nghĩa các nhóm đồng luân và các thớ hóa ở Mục 1.7 và chứng minh những gì nó cần. Hãy làm bài kiểm tra @sec:g11-are-you-ready trước. Bài này mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một câu hỏi mà chương trả lời, về một phân thớ đường hay một mặt cầu với các số nhỏ.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng đến.
4. Các mục. Chúng có các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ giải sẵn. Bạn gặp mỗi lớp mới trước hết trên một phân thớ trên đường tròn, mặt cầu hay không gian xạ ảnh. Một chứng minh dài bắt đầu bằng kế hoạch của nó. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Các chương trình. Chúng tính các con số trong văn bản, như các ô của một đa tạp Grassmann hay một bảng các số Pontryagin. Chúng được viết bằng ngôn ngữ Go, trong thư mục `examples/G11` của mã nguồn cuốn sách, cùng các phép thử kiểm tra các con số.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có phân thớ vectơ, đa thức đối xứng và chuỗi lũy thừa. Trong phiên bản tháng 12 năm 2026, chúng tôi không tìm thấy lớp đặc trưng nào ở đó. Vì vậy phần lớn các định lý của cuốn sách này vẫn đang chờ một chứng minh trong Mathlib. Mỗi chương có một bài tập bằng Lean. Một khung có tên “Trong Lean” cho một phát biểu như Lean đọc nó, và bạn có thể bỏ qua khung ấy. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo gốc. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Cuốn sách phát biểu một số định lý mà không chứng minh, vì chứng minh của chúng cần những công cụ mà nó không có. Định lý lớn nhất trong số đó là định lý chỉ số Atiyah-Singer ở Chương 12. Cuốn sách chứng minh cách tính vế tôpô, và N28 Lý thuyết chỉ số sẽ có phần còn lại của chứng minh. Hai định lý khác là cấu trúc của vành cobordism không định hướng và tính tuần hoàn của K-lý thuyết thực. Văn bản đánh dấu mỗi định lý như vậy bằng cụm từ “chỉ phát biểu”, nêu nguồn của nó, và nói rằng ở đây không có chứng minh. Khi một kết quả suy ra từ một định lý chỉ được phát biểu, văn bản nói điều đó ngay tại chỗ.

Khi văn bản nói rằng một câu hỏi còn mở, nó cho biết ngày tháng. Một bản thảo chưa được người phản biện nào đọc thì được nêu tên cùng với ngày của nó, và không chứng minh nào của cuốn sách dùng nó.

## Cách đọc

Hãy lấy một cây bút chì và một phân thớ đường. Phần lớn các định lý của cuốn sách này đúng vì chúng đúng với phân thớ đường tự nhiên trên một không gian xạ ảnh. Với mỗi định lý, hãy đặt ra ba câu hỏi.

1. Nó nói gì trên $\mathbb{C}P^1$, vốn là một mặt cầu? Ở đó mỗi lớp là một con số, và bạn có thể tìm nó bằng cách đếm các không điểm.
2. Các hệ số là gì? Các lớp có giá trị trong $\mathbb{Z}/2$, trong $\mathbb{Z}$ và trong $\mathbb{Q}$ nhìn thấy những điều khác nhau. Phân thớ $TS^2 \oplus \varepsilon^1$ là tầm thường, và các lớp của nó đều bằng 0, nhưng $TS^2$ có số Euler 2.
3. Định hướng nào được dùng? Một phân thớ phức tự nó có một định hướng, một phân thớ thực có thể không có định hướng nào, và việc đổi định hướng có thể đổi một dấu. Các quy ước dấu của cuốn sách này nằm ở cuối phần tiếp theo.

Một số phân thớ và đa tạp trở lại trong nhiều chương. Hãy thử mỗi định lý mới trên chúng.

- Dải Möbius, một phân thớ đường trên đường tròn.
- Các phân thớ tiếp xúc của các mặt cầu.
- Các phân thớ tự nhiên trên $\mathbb{R}P^n$, $\mathbb{C}P^n$ và $\mathbb{H}P^n$.
- Các đa tạp Grassmann của các mặt phẳng, cùng các ô của chúng.
- Các phân thớ hạng 4 trên $S^4$, xuất phát từ các quaternion.
- Các siêu mặt trơn trong $\mathbb{C}P^n$.
- Mặt phẳng $\mathbb{C}P^2$ và các tổng liên thông của nó, với cả hai định hướng.

## Ký hiệu

Các chữ $B$, $X$ và $Y$ chỉ các không gian, và $M$, $N$ và $W$ là các đa tạp. $E$, $F$ và $V$ là các phân thớ vectơ, và $E_b$ là thớ tại điểm $b$. Phân thớ tầm thường hạng $k$ là $\varepsilon^k$. Cụm từ “đáy tốt” có một nghĩa cố định, cho ở Mục 1.2. Mọi đa tạp và mọi phức CW đều là đáy tốt, nên bạn có thể nghĩ tới chúng.

$\operatorname{Gr}_k(\mathbb{R}^N)$ là không gian các phẳng $k$ chiều trong $\mathbb{R}^N$, và $\operatorname{Gr}_k$ là hợp của các không gian này theo mọi $N$. Các phẳng có định hướng tạo thành $\widetilde{\operatorname{Gr}}_k$. Phân thớ tự nhiên là $\gamma_k$, hoặc $\gamma$ với các đường thẳng.

$D(E)$ và $S(E)$ là các phân thớ gồm các đĩa đơn vị và các mặt cầu đơn vị, và $\operatorname{Th}(E)$ là không gian Thom. $P(E)$ là phân thớ gồm các đường thẳng trong $E$. Lớp Thom là $u_E$.

Các lớp là $w_i$, $c_i$, $p_i$ và $e$. Các chữ $w$, $c$ và $p$ không có chỉ số là các lớp toàn phần, chẳng hạn $c = 1 + c_1 + c_2 + \cdots$. Giá trị của một lớp có bậc cao nhất trên lớp cơ bản là $\langle x, [M] \rangle$.

$\Omega_n$ là nhóm các lớp cobordism có định hướng trong số chiều $n$, và $\mathfrak{N}_n$ là nhóm không có định hướng. $\Omega$ không có chỉ số là một ma trận độ cong. $\sigma(M)$ là ký số, và $\chi(M)$ là đặc trưng Euler. $K(X)$ là K-nhóm của các phân thớ phức, và $KO(X)$ là K-nhóm của các phân thớ thực.

Các lựa chọn sau đây cố định các dấu của cuốn sách.

- Một không gian vectơ phức với cơ sở $v_1, \ldots, v_k$ có định hướng của $v_1, iv_1, \ldots, v_k, iv_k$.
- Phần tử sinh $h$ của $H^2(\mathbb{C}P^n)$ là $c_1(\gamma^*)$. Vậy $\langle h, [\mathbb{C}P^1] \rangle = 1$ và $c_1(\gamma) = -h$.
- $p_i(E) = (-1)^i c_{2i}(E \otimes \mathbb{C})$.
- Lớp Chern toàn phần được cho bởi $\det\left(1 + \frac{i}{2\pi} \Omega\right)$.
- Không gian toàn phần của một phân thớ có định hướng trên một đa tạp có định hướng có định hướng của thớ trước, rồi đến định hướng của đáy.

Một tham chiếu như “G5, Mục 7.4” chỉ đến một mục của G5.

## Bốn phần

Phần I, Chương 1 đến 4, biến các phân thớ thành các ánh xạ và cho chúng những lớp đầu tiên. Chương 1 phân loại các phân thớ bằng các ánh xạ vào đa tạp Grassmann. Chương 2 dựng các lớp Stiefel-Whitney có giá trị trong $\mathbb{Z}/2$, và dùng chúng trên các không gian xạ ảnh. Chương 3 chứng minh định lý Thom, và tìm ra lớp Euler, lớp đếm các không điểm của một lát cắt. Chương 4 cho biết khi nào có một lát cắt không có không điểm, và lớp này nói gì modulo 2.

Phần II, Chương 5 đến 7, có các lớp với giá trị trong $\mathbb{Z}$, $\mathbb{Q}$ và $\mathbb{R}$. Chương 5 dựng các lớp Chern của các phân thớ phức và đếm 27 đường thẳng. Chương 6 đi từ phân thớ phức tới phân thớ thực, và cho các đa tạp có định hướng những con số. Chương 7 tính chính các lớp đó từ độ cong.

Phần III, Chương 8 đến 10, có hai lý thuyết được dựng từ mọi phân thớ hoặc mọi đa tạp cùng một lúc. Chương 8 tìm vành cobordism có định hướng, sai khác phần xoắn. Chương 9 tạo một vành từ các phân thớ trên một không gian. Chương 10 chứng minh tính tuần hoàn Bott, và tìm ra các mặt cầu khả song.

Phần IV, Chương 11 và 12, so sánh các con số từ những nguồn khác nhau. Chương 11 chứng minh định lý ký số và dùng nó. Chương 12 phát biểu định lý Atiyah-Singer, và cho thấy các định lý của Chương 7 và 11 là hai trường hợp của nó.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các định nghĩa và chứng minh trong các mục của nó dùng đến, và chương trình của @fig:g11-chapter-graph kiểm tra điều này theo từng mục. Mục đầu tiên của mỗi chương là câu hỏi mở đầu của nó, và nó ngắn, nên hãy đọc cả mục đó.

- Cột mốc: Mục 1.2 đến 1.9, 2.2 đến 2.5, 2.8, 3.2 đến 3.6 và 4.2. Sau đó đọc Mục 5.2, 5.3, 5.5, 5.6, 6.2, 6.3, 6.5, 6.6, 8.2 đến 8.6 và 11.2 đến 11.4.
- Các không gian xạ ảnh không khả song, không có phép dìm hoặc không là biên: Mục 1.2 đến 1.5, 1.9, 2.2 đến 2.5 và 2.8.
- 27 đường thẳng: Mục 1.2 đến 1.7, 1.9, 2.2 đến 2.6, 3.2 đến 3.4, 3.6, 4.2 và 5.2 đến 5.7.
- Định lý Gauss-Bonnet-Chern: Mục 1.2 đến 1.9, 2.2 đến 2.6, 3.2 đến 3.6 và 4.2. Sau đó đọc Mục 5.2 đến 5.6, 6.2, 6.5 và 7.2 đến 7.6.
- Vành cobordism có định hướng: Mục 1.2 đến 1.9, 2.2 đến 2.5, 2.8, 3.2 đến 3.6 và 4.2. Sau đó đọc Mục 5.2, 5.3, 5.5, 5.6, 6.2, 6.3, 6.5, 6.6 và 8.2 đến 8.6.
- K-lý thuyết và các mặt cầu khả song: Mục 1.2 đến 1.7, 1.9, 2.2 đến 2.5, 3.2 đến 3.4, 3.6 và 4.2. Sau đó đọc Mục 5.2, 5.3, 5.6, 9.2 đến 9.6 và 10.2 đến 10.7.
- Các đa tạp tương đương đồng luân mà không vi phôi: Mục 1.2 đến 1.9, 2.2 đến 2.5, 2.8, 3.2 đến 3.6 và 4.2. Sau đó đọc Mục 5.2, 5.3, 5.5, 5.6, 5.8, 6.2 đến 6.6, 8.2 đến 8.6, 11.2 đến 11.4 và 11.6.
- Định lý chỉ số và bốn trường hợp của nó: Mục 1.2 đến 1.9, 2.2 đến 2.5, 2.8, 3.2 đến 3.6 và 4.2. Sau đó đọc Mục 5.2, 5.3, 5.5, 5.6, 5.8, 6.2 đến 6.6, 8.2 đến 8.6, 9.2 đến 9.7 và 10.2 đến 10.6. Tiếp theo là Mục 10.8, 11.2 đến 11.4, 11.7, 12.2 và 12.4 đến 12.6.
- Một khóa học một học kỳ: Mục 1.2 đến 1.9, 2.2 đến 2.6, 2.8, 3.2 đến 3.6, 4.2 và 4.3. Sau đó đọc Mục 5.2 đến 5.7, 6.2, 6.3, 6.5, 6.7 và 7.2 đến 7.6.
