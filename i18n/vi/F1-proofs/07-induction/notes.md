---
title: Ghi chú
source: content/F1-proofs/07-induction/notes.md
source_hash: "6c3f9831"
translator: agent
reviewed_by: ""
---

## Lịch sử

Những lập luận leo từ trường hợp này lên trường hợp tiếp theo đã có từ lâu. Vào khoảng năm 1000, nhà toán học Ba Tư al-Karaji dùng một lập luận như vậy để tìm tổng các lập phương, và ông xây dựng tam giác các hệ số nhị thức theo từng hàng. Yang Hui in tam giác này ở Trung Quốc năm 1261, và nó đã được biết đến ở Ấn Độ và Ba Tư trước đó. Năm 1575, Francesco Maurolico chứng minh rằng tổng của $n$ số lẻ đầu tiên bằng $n^2$ bằng một lập luận đi từ mỗi trường hợp sang trường hợp tiếp theo, rất giống @ex:ind-odd-sum. Blaise Pascal viết chuyên luận về tam giác số học năm 1654, và trong đó ông chứng minh một tính chất của tam giác bằng một bước cơ sở và một bước quy nạp, phát biểu bằng lời dưới dạng hai bổ đề. Anthony Edwards kể lại toàn bộ câu chuyện này [@edwards2002]. Cái tên “quy nạp toán học” đến muộn hơn: Augustus De Morgan dùng nó trong một bài viết cho bách khoa toàn thư năm 1838.

Phương pháp phản ví dụ nhỏ nhất ở @sec:well-ordering là phương pháp xuống thang vô hạn của Pierre de Fermat, từ giữa thế kỷ mười bảy. Từ một nghiệm của một bài toán, nó tạo ra một nghiệm nhỏ hơn, nên không thể có nghiệm nào. Richard Dedekind năm 1888 và Giuseppe Peano năm 1889 biến quy nạp thành một tiên đề của các số tự nhiên. Bài báo của Peano, viết bằng tiếng Latin, được dịch trong tuyển tập tư liệu gốc của van Heijenoort [@vanheijenoort1967]. Lựa chọn của cuốn sách này, cho $\mathbb{N}$ bắt đầu từ 0, theo lý thuyết tập hợp của thế kỷ hai mươi và theo Lean, còn Peano bắt đầu từ 1.

Leonardo xứ Pisa đưa bài toán về thỏ vào cuốn *Liber Abaci* năm 1202 của ông; Laurence Sigler đã dịch cuốn sách sang tiếng Anh [@sigler2002]. Cái tên “các số Fibonacci” là của Édouard Lucas, vào những năm 1870. Câu chuyện về Gauss và tổng $1 + 2 + \dots + 100$ đến từ một cuốn tiểu sử viết sau khi ông mất, và các chi tiết về các con số thay đổi từ lần kể này sang lần kể khác [@oconnor1996b]. Solomon Golomb đưa ra chứng minh bằng tromino của @prop:ind-tromino năm 1954, khi ông đặt tên cho các polyomino [@golomb1994]. Chứng minh sai về những con ngựa là một câu đùa kinh điển của chủ đề này, thường được cho là của George Pólya. Chứng minh bất đẳng thức giữa các trung bình bằng quy nạp tiến và lùi, ở @exr:ind-am-gm, lấy từ giáo trình giải tích của Cauchy [@cauchy1821].

## Đi tiếp từ đây

Quy nạp có mặt trong mọi chương sau. Chương 8 chứng minh thuật toán chia có dư từ @thm:well-ordering, và thuật toán Euclid dừng vì các số dư của nó là các số tự nhiên giảm dần. Chương 9 chứng minh tính duy nhất của phân tích ra thừa số nguyên tố bằng quy nạp mạnh, nửa thứ hai của @prop:ind-prime-product. Chương 10 định nghĩa cỡ của một tập hữu hạn và chứng minh bằng quy nạp rằng không có đơn ánh nào từ $\{1, \dots, n + 1\}$ vào $\{1, \dots, n\}$. Chương 11 chứng minh định lý đệ quy, tức nửa về sự tồn tại của các định nghĩa đệ quy ở @sec:recursive-definitions, và xây dựng phép cộng và phép nhân trên $\mathbb{N}$ bằng đệ quy.

Ngoài tập này, D1 Toán rời rạc giải các hệ thức truy hồi như $a_{n+1} = 2a_n + 1$ và $F_{n+2} = F_{n+1} + F_n$ một cách tổng quát, và đếm bằng các hệ số nhị thức. N1 Giải tích định nghĩa các dãy bằng đệ quy và chứng minh các giới hạn của chúng. Mỗi phép phân tích một thuật toán tự gọi chính nó, từ sắp xếp đến tìm kiếm, đều đếm số bước của nó bằng một hệ thức truy hồi và chứng minh kết quả đếm bằng quy nạp, như ở @prop:ind-fib-calls.

## Sách khác

Cuốn “How to Prove It” của Velleman có một chương về quy nạp, trình bày cẩn thận quy nạp mạnh và đệ quy [@velleman2019]. Cuốn “Book of Proof” miễn phí của Hammack trình bày quy nạp ở Chương 10, với nhiều bài tập ngắn [@hammack2018]. Cuốn “Concrete Mathematics” của Graham, Knuth và Patashnik là cuốn sách nên đọc tiếp theo: nó bắt đầu từ trò đố tháp ở @sec:recursive-definitions và dạy sâu về tổng, hệ số nhị thức và số Fibonacci [@graham1994]. Với Lean, tài liệu của Mathlib về các tên ở @sec:induction-in-lean, chẳng hạn `Finset.sum_range_succ` và `add_pow`, dẫn đến các tệp chứa các tổng và định lý nhị thức [@mathlib2026].
