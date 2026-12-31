---
title: "Cách dùng cuốn sách này"
source: content/D6-algebraic-combinatorics/00-front/01-d6-how-to-use.md
source_hash: "108805a8"
translator: agent
reviewed_by: ""
---

Một tích các đa thức, một nhóm ma trận và một trò xếp hình trượt có thể dẫn đến cùng một con số. Đây là một trường hợp nhỏ. Đa thức Schur $s_{21}(x_1, x_2, x_3)$ là một tổng của tám đơn thức, trong đó $x_1 x_2 x_3$ xuất hiện hai lần. Bình phương của nó là một tổng các đa thức Schur, và $s_{321}$ xuất hiện trong đó với hệ số $2$. Nhóm $\mathrm{GL}_3(\mathbb{C})$ tác động lên một không gian $W$ có số chiều $8$, và đặc trưng của nó là đa thức ấy. Tích tensor $W \otimes W$ có số chiều $64$ và tách thành các phần bất khả quy có số chiều $27$, $10$, $10$, $8$, $8$ và $1$. Phần bất khả quy có số chiều $8$ xuất hiện $2$ lần. Bây giờ hãy trượt các ô của hai bảng Young có hình dạng $(2, 1)$ vào nhau theo luật của một trò xếp hình trượt. Một bảng Young cố định có hình dạng $(3, 2, 1)$ đến từ đúng $2$ cặp bảng. Ba con số này trùng nhau với mọi hình dạng, và quy tắc Littlewood-Richardson tính chúng bằng cách đếm các cách điền. Quy tắc này, với một chứng minh đầy đủ, là cột mốc của cuốn sách. @fig:d6-chapter-graph cho thấy mười hai chương và cách chúng phụ thuộc vào nhau.

::: figure fig:d6-chapter-graph {fig=d6-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên rút gọn. Màu của một hộp cho biết phần chứa nó, như bảng chú giải chỉ ra. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng các chứng minh của chương thứ nhất. Các mũi tên suy ra được từ các mũi tên khác bị bỏ đi, nên Chương 7 cũng dùng Chương 1. Mũi tên từ Chương 6 đến Chương 8 chỉ có mặt vì Mục 8.8. Các mũi tên từ Chương 10 và Chương 11 đến Chương 12 chỉ có mặt vì Mục 12.5. Các Chương 8 đến 11 còn dùng các Chương 2 đến 4, Mục 11.6 dùng Chương 5, và Mục 12.7 dùng Chương 8. Chương 12 chứa cột mốc và có khung đậm.
:::

## Vì sao nên đọc

Một đặc trưng của nhóm đối xứng, một đa thức đối xứng và một bảng số trong các ô trông như ba chủ đề. Kết quả của chủ đề này thường có chứng minh ngắn nhất trong một chủ đề khác. Số bảng Young chuẩn của một hình dạng là bậc của một đặc trưng. Bảng mọi đặc trưng của $S_n$ là ma trận viết các tổng lũy thừa theo các hàm Schur. Độ dài của dãy con tăng dài nhất của một hoán vị là độ dài hàng thứ nhất của một bảng Young. Số nhóm con của một nhóm abel hữu hạn là giá trị của một đa thức tại một số nguyên tố, và đa thức ấy đến từ cùng một phép tính.

Các đối tượng là hữu hạn, và bạn có thể tính với chúng bằng tay. Phần lớn quy tắc của cuốn sách là những trò chơi với các ô: bỏ đi một dải dọc theo biên, chèn một số vào một hàng, trượt một ô vào một lỗ trống. Phần việc còn lại là chứng minh rằng trò chơi tính đúng điều chúng ta khẳng định. Cuốn sách trình bày đầy đủ các chứng minh này.

Khi đọc xong cuốn sách, bạn có thể:

- đếm các bảng Young chuẩn bằng công thức độ dài móc, và chứng minh công thức đó bằng một song ánh;
- chuyển qua lại giữa các cơ sở cổ điển của các hàm đối xứng, và dùng tích trong Hall để đọc một hệ số;
- làm việc với một hàm Schur dưới dạng tổng theo các bảng Young, dạng thương của hai định thức và dạng một định thức theo các $h_k$;
- đếm các phân hoạch phẳng trong một hộp theo thể tích của chúng;
- biến một bài toán về các điểm giảm thành một hàm tựa đối xứng;
- chèn một từ vào một bảng Young, và đọc các dãy con tăng từ hình dạng của bảng;
- nhân các bảng Young bằng cách trượt các ô;
- đi từ các đặc trưng của $S_n$ sang các hàm đối xứng và ngược lại;
- tính một giá trị đặc trưng của $S_n$ bằng cách bỏ đi các dải biên, và bằng một bàn tính;
- phân tích các lũy thừa tensor và các biểu diễn đa thức của $\mathrm{GL}_m(\mathbb{C})$;
- đếm các nhóm con của một $p$-nhóm abel hữu hạn bằng các đa thức Hall-Littlewood;
- tính một hệ số Littlewood-Richardson theo ba cách, và chứng minh rằng ba cách cho cùng kết quả.

## Cuốn sách này dành cho ai

Cuốn sách dành cho học viên sau đại học đã học xong D2 Tổ hợp và A8 Biểu diễn của nhóm hữu hạn. Nó cũng dành cho người lớn tự học, hoặc học cùng bạn bè, với bút chì và máy tính.

Từ D1, bạn cần các phân hoạch của số nguyên và phân hoạch liên hợp của chúng (Chương 8). Từ D2, bạn cần các phép đối hợp đổi dấu (Chương 1), bổ đề Lindström-Gessel-Viennot (Chương 2), điểm giảm và chỉ số chính (Chương 3) và các hệ số nhị thức Gauss (Chương 4). Bạn cũng cần các hàm sinh của phân hoạch (Chương 5) và chỉ số chu trình (Chương 10). Từ A8, bạn cần các đặc trưng và tích trong của chúng (Chương 3), cùng biểu diễn cảm sinh và luật thuận nghịch Frobenius (Chương 5). Bạn cũng cần các đặc trưng của $S_n$ với bảng Young và môđun Specht (Chương 8 và Chương 9). Chương 10 của cuốn sách này còn dùng lũy thừa tensor, lũy thừa ngoài và lũy thừa đối xứng từ A2, và các môđun nửa đơn với các thành phần đẳng hình của chúng từ A6. Chương 11 dùng cấu trúc của các nhóm abel hữu hạn từ A3.

Bốn phần cần những kiến thức này với mức độ khác nhau. Các Chương 1 đến 4 dùng D2 và chỉ dùng những sự kiện đầu tiên về bảng Young từ A8. Các Chương 5 đến 7 dùng từ, hoán vị và các Chương 1 đến 4. Các Chương 8 đến 10 dùng các đặc trưng của A8 ở mọi nơi. Các Chương 11 và 12 dùng mọi thứ trước chúng.

Cuốn sách nhắc lại các kết quả của những cuốn này bằng tên và nhãn của chúng, và không chứng minh lại. Hãy làm bài kiểm tra @sec:d6-are-you-ready trước. Bài kiểm tra có mười lăm câu hỏi và mất khoảng một giờ. Mỗi đáp án nêu tên mục dạy kỹ năng đó.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một điều để đếm hoặc để chơi: một cuộc bầu cử, một bảng có các tổng cho trước, một vòng đấu, một trò chơi bài, một trò xếp hình trượt.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Mỗi song ánh trước hết được thực hiện trên một ví dụ, từng bước một. Sau đó là các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Trước mỗi chứng minh dài, văn bản nêu kế hoạch của nó trong vài dòng.
5. Chương trình. Thư mục `examples/D6` của mã nguồn cuốn sách có một gói viết bằng ngôn ngữ Go cho mỗi chương, cùng các phép thử. Các con số trong các ví dụ đến từ những chương trình này.
6. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
7. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
8. Một bản tóm tắt, với một bảng các ký hiệu của chương.
9. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng. Bốn sao (★★★★) là các bài khó hơn, phần lớn lấy từ các bài báo. Mỗi bài tập có lời giải ở cuối chương của nó.

Mỗi chương có một bài tập bằng Lean, một chương trình máy tính kiểm tra từng bước của một chứng minh. Cuốn F1 dạy cách đọc Lean. Thư viện Lean Mathlib có biểu đồ Young (`YoungDiagram`), bảng Young nửa chuẩn (`SemistandardYoungTableau`), đa thức đối xứng hữu hạn biến (`MvPolynomial.IsSymmetric`) và định thức Vandermonde (`Matrix.det_vandermonde`). Vào ngày 2026-12-30, chúng tôi không tìm thấy trong đó hàm Schur, phép chèn theo hàng hay ánh xạ đặc trưng Frobenius.

## Các quy ước đúng trong cả cuốn sách

- Các biểu đồ được vẽ theo ký hiệu Anh. Các hàng xếp từ trên xuống dưới trang, và hàng thứ nhất ở trên cùng. Ô $(i, j)$ nằm ở hàng $i$ và cột $j$.
- Các số trong một bảng Young nửa chuẩn không giảm theo hàng và tăng ngặt theo cột từ trên xuống.
- Một bảng Young được đọc thành một từ theo một trong hai cách. Từ theo hàng đọc các hàng từ dưới lên trên, mỗi hàng từ trái sang phải. Từ đọc ngược là từ theo hàng viết ngược lại.
- Một định lý về hàm đối xứng nói rõ nó đúng trên $\mathbb{Z}$ hay trên $\mathbb{Q}$, và số biến có quan trọng hay không.

Một định lý mà cuốn sách nêu để định hướng và không chứng minh được đánh dấu là **chỉ phát biểu**, cùng với nguồn của nó. Tại chỗ đó, văn bản nói rằng chứng minh không được trình bày ở đây. Không kết quả nào có chứng minh đầy đủ trong cuốn sách này dựa vào nó.

Từ **còn mở** đi kèm một ngày. “Còn mở vào ngày 2026-12-30” có nghĩa là, theo hiểu biết của chúng tôi, cho đến ngày đó chưa có chứng minh nào và chưa có phản ví dụ nào được công bố.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy tự chơi mỗi trò chơi một lần bằng tay trước khi đọc vì sao nó đúng. Hãy lấy một hình dạng nhỏ như $(3, 2)$ hoặc một từ ngắn như $3\,1\,4\,2$. Sau khi đọc một chứng minh, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn. Nếu bạn học cùng người khác, hãy để một người thực hiện một song ánh và một người khác thực hiện ánh xạ ngược, rồi so sánh.

Hãy dùng các chương trình cho những hình dạng lớn hơn, và để thử một phỏng đoán trước khi bạn tìm cách chứng minh nó. Nhiều phát biểu của cuốn sách trở thành sai sau một thay đổi nhỏ, chẳng hạn khi một dấu ngặt đứng ở chỗ của một dấu không ngặt. Một chương trình tìm ra lỗi như vậy trong một giây.

## Ký hiệu

Các phân hoạch là $\lambda$, $\mu$ và $\nu$, với các phần $\lambda_1 \geq \lambda_2 \geq \cdots$, và các phần không có mặt bằng $0$. Phân hoạch liên hợp của $\lambda$ là $\lambda'$, số phần của nó là $\ell(\lambda)$, cỡ của nó là $|\lambda|$, và $m_i(\lambda)$ là số phần của nó bằng $i$. Chúng ta viết $n(\lambda) = \sum (i - 1) \lambda_i$, $z_\lambda = \prod_i i^{m_i} m_i!$ và $\varepsilon_\lambda = (-1)^{|\lambda| - \ell(\lambda)}$. Thứ tự trội giữa các phân hoạch của cùng một số là $\leq$, và sự chứa nhau của biểu đồ là $\subseteq$. Số bảng Young chuẩn có hình dạng $\lambda$ là $f^\lambda$, và $K_{\lambda\mu}$ là một số Kostka. Ô $c = (i, j)$ có độ dài móc $h(c)$ và số nội dung $j - i$.

$\Lambda$ là vành các hàm đối xứng trên $\mathbb{Z}$, và $\Lambda_{\mathbb{Q}}$ là vành trên $\mathbb{Q}$. Năm cơ sở cổ điển của nó là $m_\lambda$, $e_\lambda$, $h_\lambda$, $p_\lambda$ và $s_\lambda$, trong đó các $p_\lambda$ chỉ là cơ sở trên $\mathbb{Q}$. $\langle \cdot, \cdot \rangle$ là tích trong Hall, và $\omega$ là phép đối hợp của $\Lambda$ với $\omega(e_n) = h_n$. $\chi^\lambda$ là đặc trưng bất khả quy của $S_n$ ứng với $\lambda$, và $S^\lambda$ là môđun Specht. $\operatorname{ch}$ là ánh xạ đặc trưng Frobenius. $W_\lambda$ là biểu diễn đa thức bất khả quy của $\mathrm{GL}_m(\mathbb{C})$ ứng với $\lambda$. $c^\nu_{\lambda\mu}$ là một hệ số Littlewood-Richardson. Một tham chiếu như “A8, Mục 9.5” chỉ đến một mục của A8. Lần dùng đầu tiên của một chữ trong một chương nói lại nghĩa của nó.

## Bốn phần

Phần I, Hàm đối xứng, gồm các Chương 1 đến 4. Chương 1 nói về phân hoạch, bảng Young và công thức độ dài móc. Các Chương 2 và 3 xây dựng vành các hàm đối xứng, các cơ sở và tích trong của nó. Chương 4 định nghĩa các hàm Schur bằng bảng Young và chứng minh rằng chúng là thương của hai định thức.

Phần II, Từ và bảng Young, gồm các Chương 5 đến 7. Phần này viết các hàm Schur theo các điểm giảm và chứng minh tương ứng Robinson-Schensted-Knuth cùng tính đối xứng của nó. Nó kết thúc với trò chơi trượt của Schützenberger và tích các bảng Young.

Phần III, Đặc trưng, gồm các Chương 8 đến 10. Ánh xạ đặc trưng Frobenius biến các đặc trưng của mọi $S_n$ thành các hàm đối xứng. Quy tắc Murnaghan-Nakayama tính các giá trị của chúng. Đối ngẫu Schur-Weyl đưa các kết quả sang $\mathrm{GL}_m(\mathbb{C})$.

Phần IV, Tích, gồm các Chương 11 và 12. Chương 11 đưa một tham số $t$ vào các hàm Schur và đếm các nhóm con của các $p$-nhóm abel hữu hạn. Chương 12 chứng minh quy tắc Littlewood-Richardson và sự trùng nhau của ba ý nghĩa của nó.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn.

- Lộ trình ngắn nhất đến cột mốc. Phần I: các Mục 1.2, 1.3, 2.2 đến 2.6, 3.2 đến 3.4 và 4.2 đến 4.6. Phần II: các Mục 5.2, 5.3, 5.5, 6.2 đến 6.5, 6.7 và 7.2 đến 7.6. Phần IV: các Mục 12.2 đến 12.4.
- Một khóa học một học kỳ. Phần I: các Mục 1.2 đến 1.6, 2.2 đến 2.7, 3.2 đến 3.4, 3.6 và 4.2 đến 4.8. Phần II: các Mục 5.2, 5.3, 5.5, 6.2 đến 6.5, 6.7 và 7.2 đến 7.6. Phần III: các Mục 8.2 đến 8.6, 9.2 và 9.3. Phần IV: các Mục 12.2 đến 12.4.
- Các đặc trưng của $S_n$. Phần I: các Mục 1.2, 1.3, 2.2 đến 2.8, 3.2 đến 3.4, 3.6, 4.2 đến 4.6 và 4.8. Phần II: các Mục 5.2, 5.3, 5.5 và 6.2 đến 6.5. Phần III: các Mục 8.2 đến 8.8 và 9.2 đến 9.8.
- Các biểu diễn của $\mathrm{GL}_m(\mathbb{C})$. Phần I: các Mục 1.2, 1.3, 2.2 đến 2.8, 3.2 đến 3.4, 3.6, 4.2 đến 4.6 và 4.8. Phần III: các Mục 8.2 đến 8.6 và 10.2 đến 10.9.
- Từ và bảng Young. Phần I: các Mục 1.2 đến 1.4, 2.2 đến 2.7, 3.2 đến 3.4 và 4.2 đến 4.7. Phần II: các Mục 5.2, 5.3, 5.5, 6.2 đến 6.8 và 7.2 đến 7.7. Phần IV: các Mục 12.2 đến 12.4 và 12.8.
- Phép đếm. Phần I: các Mục 1.2, 1.3, 1.5 đến 1.7, 2.2 đến 2.7, 3.2, 3.3, 4.2 đến 4.4, 4.8 và 4.9. Phần II: các Mục 5.2, 5.3, 5.5 và 5.6.
- Các nhóm có cấp là lũy thừa của một số nguyên tố. Phần I: các Mục 1.2, 1.3, 2.2 đến 2.7, 3.2 đến 3.4, 3.6, 4.2 đến 4.6 và 4.8. Phần II: các Mục 5.2, 5.3, 5.5 và 5.6. Phần III: các Mục 8.2 đến 8.4 và 8.6. Phần IV: các Mục 11.2 đến 11.8.
