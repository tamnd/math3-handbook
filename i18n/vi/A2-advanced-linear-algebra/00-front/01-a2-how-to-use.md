---
title: Cách dùng cuốn sách này
source: content/A2-advanced-linear-algebra/00-front/01-a2-how-to-use.md
source_hash: "c39ea7e9"
translator: agent
reviewed_by: ""
---

Cho hai ma trận vuông cỡ 10. Có một phép đổi cơ sở nào biến ma trận này thành ma trận kia không? A1 đã trả lời câu hỏi này cho các ma trận có một cơ sở gồm các vectơ riêng. Một ma trận với các phần tử ngẫu nhiên có một cơ sở như vậy, nhưng nhiều ma trận đến từ phương trình vi phân, từ hệ thức truy hồi và từ đồ thị thì không có. Cuốn sách này đưa ra câu trả lời đầy đủ. Trên các số phức, hai ma trận đồng dạng khi và chỉ khi chúng có cùng dạng Jordan. Trên một trường bất kỳ, chúng đồng dạng khi và chỉ khi chúng có cùng dạng chính tắc hữu tỉ. Trên đường đi, sách trình bày ngôn ngữ mà phần lớn toán học về sau dùng để nói về các ánh xạ tuyến tính: không gian thương, không gian đối ngẫu, không gian con bất biến, các dạng và tensor. @fig:a2-chapter-graph cho thấy năm phần của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:a2-chapter-graph {fig=a2-front-chapter-graph width=0.95}
Mười bốn chương của cuốn sách này trong năm phần. Một mũi tên từ một phần đến một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Mọi phần đều bắt đầu từ Phần I. Phần III dùng đa thức của toán tử ở Phần II, còn Phần V dùng dạng Jordan của Phần II cùng định lý phổ và các dạng của Phần III. Phần IV chỉ cần Phần I.
:::

## Vì sao nên đọc

A1 làm việc với các danh sách số thực và với ma trận. Các không gian của nó nằm trong $\mathbb{R}^n$, và các chứng minh của nó thường dùng một cơ sở. Cuốn sách này làm việc với không gian vectơ trên một trường bất kỳ, và với các ánh xạ giữa chúng, và nó chỉ dùng một cơ sở khi cơ sở giúp ích. Các trường ở đây gồm các trường hữu hạn của lý thuyết mã và mật mã học, các số hữu tỉ của tính toán chính xác, và các số phức của cơ học lượng tử và xử lý tín hiệu.

Học xong cuốn sách, bạn có thể:

- làm việc với không gian thương và không gian đối ngẫu mà không cần chọn cơ sở;
- tách một không gian thành các không gian con bất biến dưới một toán tử, và tìm đa thức tối tiểu, dạng Jordan và dạng chính tắc hữu tỉ của một ma trận;
- quyết định hai ma trận có đồng dạng hay không, trên một trường bất kỳ;
- dùng không gian tích trong phức, toán tử liên hợp, toán tử unita và toán tử chuẩn tắc, cùng định lý phổ ở dạng đầy đủ của nó;
- phân loại các dạng song tuyến tính và dạng toàn phương trên các số thực bằng luật quán tính Sylvester;
- tính toán với tích tensor và lũy thừa ngoài, và hiểu định thức như tác động của một ánh xạ lên lũy thừa ngoài cao nhất;
- chặn trị riêng và sai số bằng chuẩn, đĩa Gershgorin và nguyên lý min-max, và chứng minh định lý Perron-Frobenius;
- gọi tên các thuật toán chính của đại số tuyến tính số, cùng chi phí và độ ổn định của chúng.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên ở nửa sau năm thứ nhất đại học đã học xong A1 Đại số tuyến tính. Sách cũng dành cho người lớn tự học và muốn có phần đại số tuyến tính mà phần còn lại của toán học dùng đến. Đây là cuốn sách cuối cùng của năm thứ nhất. A4 Vành, A6 Môđun, C1 Giải tích số, N4 Phương trình vi phân thường và N7 Giải tích hàm bắt đầu từ nó, và @sec:a2-where-next nói mỗi cuốn sách về sau dùng những gì.

Bạn cần toàn bộ A1, và các chứng minh của F1 Chứng minh: quy nạp, tập hợp và hàm số, quan hệ tương đương, và tập đếm được. Chương 13 còn dùng dãy số và chuỗi số của N1 Giải tích. Hãy làm bài kiểm tra @sec:a2-are-you-ready trước. Bài này mất khoảng 40 phút. Mỗi đáp án nêu tên mục của A1 hay F1 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng đến.
4. Các mục. Mỗi mục đưa ra định nghĩa, định lý với chứng minh đầy đủ, và ví dụ. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Một số mục đưa ra một thuật toán, cùng một chương trình viết bằng ngôn ngữ Go. Các chương trình nằm trong thư mục `examples/A2` của mã nguồn cuốn sách, cùng các phép thử kiểm tra chúng.
6. Các khung có tên “Trong Lean”. Phần lớn các định lý của cuốn sách cũng được chứng minh trong Lean, một chương trình máy tính kiểm tra từng bước của một chứng minh. Khung này cho biết tên của định lý trong Lean và phát biểu của nó theo cách Lean đọc. Bạn có thể bỏ qua các khung này. F1 dạy cách đọc chúng, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu và các cuốn sách kinh điển. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy thử tự tìm ý tưởng trong vài phút. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Hãy thử mỗi định nghĩa trên các ví dụ nhỏ. Trường nhỏ nhất có hai phần tử, và mặt phẳng trên trường có ba phần tử chỉ có chín điểm, nên bạn có thể vẽ toàn bộ nó. Một ma trận cỡ 2 hay 3 cho thấy phần lớn các ý tưởng của một ma trận cỡ 100.

Một máy tính có chương trình đại số máy tính, hoặc có các chương trình Go của cuốn sách, rất có ích để kiểm tra các phép tính. Hãy làm các phép tính nhỏ bằng tay trước.

## Ký hiệu

Trong A1, vectơ được in đậm: $\mathbf{v}$. Trong cuốn sách này chúng được viết thường: $v$. Chữ $F$ là một trường, $V$ và $W$ là các không gian vectơ trên $F$, và $T$ là một ánh xạ tuyến tính, được gọi là một toán tử khi nó ánh xạ $V$ vào $V$. Một tham chiếu như “A1, Định lý 6.2” chỉ đến một phát biểu được đánh số trong A1. Từ Chương 8 trở đi, một tích trong phức $\langle u, v \rangle$ tuyến tính theo $v$ và tuyến tính liên hợp theo $u$. Vật lý và Lean dùng thứ tự này. Một số sách dùng thứ tự ngược lại, và Chương 8 chỉ ra cách chuyển đổi.

## Năm phần

Phần I, Chương 1 đến 4, đưa ra ngôn ngữ: không gian vectơ trên một trường bất kỳ, không gian thương, không gian đối ngẫu, và các không gian con mà một toán tử ánh xạ vào chính chúng. Phần II, Chương 5 đến 7, nghiên cứu một toán tử. Phần này đưa vào đa thức tối tiểu, chứng minh định lý Cayley-Hamilton, và tìm dạng Jordan và dạng chính tắc hữu tỉ. Phần III, Chương 8 đến 10, thêm độ dài và góc: tích trong phức, định lý phổ cho toán tử chuẩn tắc, và phân loại các dạng song tuyến tính và dạng toàn phương. Phần IV, Chương 11 và 12, xây dựng tích tensor và lũy thừa ngoài. Phần V, Chương 13 và 14, chuyển sang giải tích và tính toán.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Ba lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn tới một nhóm các cuốn sách sau.

- Lộ trình đại số: Chương 1 đến 7, rồi Chương 10 đến 12. Lộ trình này dẫn tới A3 Nhóm, A4 Vành và A6 Môđun.
- Lộ trình giải tích: Chương 1 đến 6, 8, 9 và 13. Lộ trình này dẫn tới N4 Phương trình vi phân thường và N7 Giải tích hàm.
- Lộ trình tính toán: Chương 1 đến 6, 8, 9, 13 và 14. Lộ trình này dẫn tới C1 Giải tích số, C3 Đại số tuyến tính số và C4 Tối ưu hóa.
