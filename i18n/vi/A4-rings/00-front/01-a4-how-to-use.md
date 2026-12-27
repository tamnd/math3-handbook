---
title: Cách dùng cuốn sách này
source: content/A4-rings/00-front/01-a4-how-to-use.md
source_hash: "f9684a14"
translator: agent
reviewed_by: ""
---

Các số nguyên và các đa thức một biến hành xử theo cùng một cách. Với cả hai, bạn có thể chia có dư, tìm ước chung lớn nhất bằng thuật toán Euclid, và viết mỗi phần tử thành một tích các số nguyên tố theo một cách duy nhất. Với các số $a + b\sqrt{-5}$, trong đó $a$ và $b$ là số nguyên, quy tắc cuối cùng không còn đúng: $6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5})$, và không thừa số nào trong hai tích tách được thêm nữa. Cuốn sách này tìm ra điểm chung của các số nguyên và các đa thức, và giải thích vì sao quy tắc đó không đúng trong các vành khác. Phần thứ ba của sách chứng minh một định lý về môđun trên một vành. Hai kết quả của các cuốn sách trước suy ra từ định lý đó: phân loại các nhóm abel hữu hạn trong A3 và các dạng chính tắc của ma trận trong A2. @fig:a4-chapter-graph cho thấy bốn phần của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:a4-chapter-graph {fig=a4-front-chapter-graph width=0.95}
Mười một chương của cuốn sách này trong bốn phần, với tiêu đề ngắn. Mọi phần đều dùng Phần I, nên Phần I được vẽ như một dải nằm dưới các phần khác. Một mũi tên từ một phần đến một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Phần II được Phần III và IV dùng, và Phần III được Phần IV dùng.
:::

## Vì sao nên đọc

Một vành là một tập trong đó bạn có thể cộng, trừ và nhân. Các số nguyên, các số nguyên modulo $n$, các đa thức và các ma trận vuông là các vành. Các ý tưởng của cuốn sách này áp dụng cho tất cả chúng cùng lúc. Với chúng, bạn có thể xây dựng các trường hữu hạn mà mã sửa sai và mật mã học dùng đến, và bạn có thể kiểm tra xem một đa thức có nhân tử hay không. Bạn cũng có thể giải nhiều phương trình đồng dư cùng lúc, và hiểu vì sao một ma trận đồng dạng với đúng một ma trận ở dạng chính tắc hữu tỉ. Lý thuyết Galois, lý thuyết số đại số, hình học đại số và tôpô đại số đều bắt đầu từ vành và môđun.

Học xong cuốn sách, bạn có thể:

- làm việc với vành, vành con, iđêan và đồng cấu vành, và với các vành $\mathbb{Z}/n$, $\mathbb{Z}[i]$, $\mathbb{Z}[\sqrt{d}]$, $F[x]$, các vành ma trận và các vành hàm số;
- lập các vành thương, dùng các định lý đẳng cấu, và quyết định khi nào một vành thương là một miền nguyên hay một trường;
- xây dựng trường các thương của một miền nguyên, và tìm đặc số của một trường;
- chứng minh rằng một miền Euclid là một miền iđêan chính và một miền iđêan chính có phân tích duy nhất, và tìm các vành trong đó phân tích không duy nhất;
- chứng minh bổ đề Gauss và rằng $R[x]$ có phân tích duy nhất khi $R$ có, và kiểm tra tính bất khả quy của một đa thức;
- dùng định lý phần dư Trung Hoa cho iđêan, với phép nội suy đa thức là một trường hợp riêng;
- làm việc với môđun, môđun con, môđun thương, tổng trực tiếp, môđun tự do và dãy khớp;
- chứng minh định lý cấu trúc cho các môđun hữu hạn sinh trên một miền iđêan chính bằng dạng chuẩn Smith;
- suy ra từ đó phân loại các nhóm abel hữu hạn sinh, dạng chính tắc hữu tỉ và dạng Jordan;
- chứng minh định lý cơ sở Hilbert và dùng điều kiện dãy tăng.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ hai đại học đã học xong A3 Nhóm và A2 Đại số tuyến tính nâng cao. Sách cũng dành cho người lớn tự học và muốn có phần lý thuyết vành mà phần còn lại của toán học dùng đến. Đây là cuốn sách đại số thứ hai của năm thứ hai. A5 Lý thuyết Galois, A6 Môđun, F6 Lý thuyết phạm trù và G5 Tôpô đại số bắt đầu từ nó.

Bạn cần Chương 1 đến 3 và 8 của A3: nhóm, đồng cấu, nhóm thương, các định lý đẳng cấu và các nhóm abel hữu hạn sinh. Bạn cần Chương 1, 2 và 5 đến 7 của A2: trường, không gian thương, đa thức của một toán tử, đa thức tối tiểu, dạng Jordan và dạng chính tắc hữu tỉ. Bạn cũng cần Chương 6 đến 9 của F1: quan hệ tương đương, tính chia hết, số nguyên tố và đồng dư. Nhiều người đọc cũng đã đọc T1 Lý thuyết số sơ cấp. Cuốn sách này không cần đến nó, nhưng có nói chỗ nào chúng gặp nhau. Hãy làm bài kiểm tra @sec:a4-are-you-ready trước. Bài này mất khoảng 40 phút. Mỗi đáp án nêu tên mục của A3, A2 hay F1 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng đến.
4. Các mục. Mỗi mục bắt đầu bằng một hình vẽ hay một ví dụ nhỏ có số, rồi đưa ra định nghĩa, định lý với chứng minh đầy đủ, và thêm ví dụ. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Một số mục đưa ra một thuật toán, cùng một chương trình viết bằng ngôn ngữ Go. Các chương trình nằm trong thư mục `examples/A4` của mã nguồn cuốn sách, cùng các phép thử kiểm tra chúng. Chúng tính toán trong $\mathbb{Z}/n$ và trong các trường hữu hạn, phân tích các số nguyên Gauss, kiểm tra tính bất khả quy của đa thức và giải các hệ phương trình đồng dư. Chúng cũng tính dạng chuẩn Smith và các dạng chính tắc của một ma trận, và tìm các phần tử sinh của một iđêan đơn thức.
6. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
7. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
8. Một bản tóm tắt.
9. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu và các cuốn sách kinh điển. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Sau nhiều phát biểu của cuốn sách này có một khung mang tên “Trong Lean”. Khung này cho biết tên của phát biểu trong Lean và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua nó. Nhiều định lý của sách cũng được chứng minh trong Lean, một chương trình máy tính kiểm tra từng bước của một chứng minh, trong thư viện Lean của bộ sách. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy thử tự tìm ý tưởng trong vài phút. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Hãy thử mỗi định nghĩa trên các vành nhỏ. Các số nguyên modulo 12, các số nguyên Gauss vẽ thành các điểm của mặt phẳng, các đa thức với hệ số modulo 2 và các ma trận $2 \times 2$ cho thấy phần lớn các ý tưởng của cuốn sách. Hãy viết ra bảng của chúng, vẽ hình của chúng, và kiểm tra mỗi định lý mới trên chúng trước khi bạn đọc chứng minh của nó.

Một máy tính có ích để kiểm tra các phép tính trong các vành lớn, và các chương trình Go của cuốn sách làm được phần lớn các phép tính đó. Hãy làm các trường hợp nhỏ bằng tay trước.

## Ký hiệu

Mọi vành trong cuốn sách này đều có một phần tử $1$, và một đồng cấu vành gửi $1$ tới $1$. Một số sách không đòi hỏi phần tử $1$, và Chương 1 đưa ra một ví dụ. Từ Chương 3 trở đi, các vành là giao hoán, và văn bản nói rõ điều này ở những chỗ cần thiết. $R^\times$ là nhóm các phần tử khả nghịch của một vành $R$, như $U(n) = (\mathbb{Z}/n)^\times$ trong A3. $(a)$ là iđêan sinh bởi $a$, và $(a_1, \dots, a_n)$ là iđêan sinh bởi $a_1, \dots, a_n$. $I + J$, $IJ$ và $I \cap J$ là tổng, tích và giao của hai iđêan. $R/I$ là vành thương, và $a + I$ là lớp của $a$.

$\mathbb{Z}/n$ là vành các số nguyên modulo $n$, như trong A3, và $\mathbb{F}_p$ là trường $\mathbb{Z}/p$ với $p$ nguyên tố. $R[x]$ là vành các đa thức với hệ số trong $R$, $F(x)$ là trường các hàm hữu tỉ trên một trường $F$, và $\operatorname{Frac} R$ là trường các thương của một miền nguyên $R$. $\mathbb{Z}[\sqrt{d}]$ là vành các số $a + b\sqrt{d}$ với $a$ và $b$ nguyên, và $N(a + b\sqrt{d}) = a^2 - db^2$ là chuẩn của chúng. Các môđun được viết là $M$ và $N$, $R^n$ là môđun tự do hạng $n$, và $\operatorname{Hom}_R(M, N)$ là tập các đồng cấu từ $M$ vào $N$. Với một toán tử tuyến tính $T$ trên một không gian vectơ $V$ trên $F$, $V_T$ là $V$ xem như một môđun trên $F[x]$, như trong A2, Chương 7. Một tham chiếu như “A3, Mục 8.4” chỉ đến một mục của A3.

## Bốn phần

Phần I, Chương 1 đến 3, đưa ra ngôn ngữ: vành và các ví dụ của vành, iđêan và đồng cấu, vành thương với các định lý đẳng cấu, iđêan nguyên tố và iđêan tối đại, miền nguyên và trường các thương. Phần II, Chương 4 đến 7, nói về phân tích thành nhân tử. Phần này so sánh miền Euclid, miền iđêan chính và miền phân tích duy nhất, chứng minh bổ đề Gauss, đưa ra các tiêu chuẩn cho đa thức bất khả quy, và chứng minh định lý phần dư Trung Hoa cho vành. Phần III, Chương 8 đến 10, đưa ra môđun và các đồng cấu của chúng, chứng minh định lý cấu trúc trên một miền iđêan chính bằng dạng chuẩn Smith, và thu lại các dạng chính tắc của A2 từ đó. Phần IV, Chương 11, đưa ra các điều kiện dãy và định lý cơ sở Hilbert, khởi đầu của đại số giao hoán.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn tới một nhóm các cuốn sách về sau.

- Lộ trình lõi, cho một học kỳ: Chương 1 đến 5, Mục 6.1 đến 6.3, Chương 7, và Chương 8 và 9.
- Lộ trình tới A5 Lý thuyết Galois: Chương 1 đến 6.
- Lộ trình tới A6 Môđun: Chương 1, 2, 4, 8, 9 và 11.
- Lộ trình đại số tuyến tính: Chương 1, 2, 4, 8, 9 và 10.
- Lộ trình lý thuyết số: Chương 1 đến 4, Chương 7 và Mục 11.6.
- Lộ trình tính toán: Mục 2.6, 4.3, 6.4 đến 6.6, 7.5, 9.3 và 11.4, với các chương trình Go.
