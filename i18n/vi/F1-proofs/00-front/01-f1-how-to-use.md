---
title: Cách dùng cuốn sách này
source: content/F1-proofs/00-front/01-f1-how-to-use.md
source_hash: "6a846534"
translator: agent
reviewed_by: ""
---

Bốn tấm thẻ nằm trên bàn và hiện E, K, 4 và 7. Mỗi thẻ có một chữ cái ở một mặt và một số tự nhiên ở mặt kia. Bạn phải lật những thẻ nào để kiểm tra quy tắc “nếu một thẻ có một nguyên âm ở một mặt, thì nó có một số chẵn ở mặt kia”? Năm 1968, nhà tâm lý học Peter Wason thấy rằng ít người lật thẻ 7, mà thẻ 7 là một trong hai thẻ bạn phải lật. Số $n^2 + n + 41$ là số nguyên tố với mỗi $n$ từ 0 đến 39, và với $n = 40$ nó bằng $1681 = 41 \cdot 41$. Vậy bốn mươi lần kiểm tra không chứng minh được một khẳng định về mọi $n$. Có 25 số nguyên tố đến 100 và 1229 số nguyên tố đến 10000. Euclid đã chứng minh từ khoảng 2300 năm trước rằng danh sách này không bao giờ dừng, bằng một chứng minh dài vài dòng. Bob công bố hai số 3233 và 17. Alice biến thông điệp 65 của mình thành $65^{17} \bmod 3233 = 2790$ và gửi đi công khai. Bob, người biết rằng $3233 = 61 \cdot 53$, biến được 2790 trở lại thành 65, và với các số lớn thì chỉ mình Bob làm được. Một khách sạn có một phòng cho mỗi số tự nhiên đã kín chỗ, vậy mà vẫn nhận thêm một khách mới. Các số hữu tỉ có thể xếp thành một danh sách, nhưng không danh sách nào chứa hết các số thực. Cuốn sách này giải thích từng sự kiện trên. Nó dạy ngôn ngữ của toán học, gồm mệnh đề, lượng từ, tập hợp, hàm và quan hệ, cùng các dạng chứng minh thường gặp. Sau đó nó dùng chúng cho các số nguyên, các số nguyên tố và các tập vô hạn. Cột mốc của sách là một cặp định lý về cỡ của các tập hợp. Định lý Cantor (@thm:cantor-power-set) nói rằng không có hàm nào từ một tập $A$ vào tập lũy thừa $P(A)$ của nó là toàn ánh, nên không có vô hạn nào lớn nhất. Định lý Schröder-Bernstein (@thm:schroeder-bernstein) nói rằng hai tập có cùng cỡ khi mỗi tập có một đơn ánh vào tập kia. Chương 10 chứng minh cả hai định lý bằng lời, và Mục 10.9 đọc chúng trong Lean, một chương trình kiểm tra chứng minh. Ở Chương 12, bạn tự viết các chứng minh Lean ngắn. @fig:f1-chapter-graph cho thấy bốn phần của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:f1-chapter-graph {fig=f1-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này trong bốn phần, với tên rút gọn. Mọi phần đều dùng Phần I, nên Phần I được vẽ thành một dải nằm dưới các phần khác. Phần IV dùng mọi phần đứng trước nó, nên nó được vẽ thành một dải nằm trên Phần II và Phần III. Một mũi tên từ một phần đến một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất.
:::

## Vì sao nên đọc

Ở trường, bạn đã gặp chứng minh của một số sự kiện, như định lý Pythagoras và chứng minh rằng $\sqrt2$ là số vô tỉ. Phần lớn các quy tắc được cho sẵn, và bạn dùng chúng để tính toán. Trong các cuốn sách toán về sau, mỗi trang đều phát biểu một định lý và chứng minh nó. Cuốn sách này là bước nối giữa hai điều đó. Nó dạy bạn đọc một chứng minh, kiểm tra từng bước, và viết một chứng minh mà người khác kiểm tra được.

Phần đầu của cuốn sách làm cho các từ của một chứng minh trở nên chính xác. “Nếu”, “và”, “hoặc”, “không”, “với mọi” và “tồn tại” mỗi từ được gán một nghĩa cố định, và bạn học cách lập phủ định của một mệnh đề và tìm mệnh đề phản đảo của nó. Tiếp theo là các dạng chứng minh thường gặp: chứng minh trực tiếp, chứng minh bằng phản đảo, chứng minh bằng phản chứng, chứng minh chia trường hợp, và phản ví dụ cho thấy một khẳng định là sai. Phần thứ hai đưa ra các đối tượng mà mọi cuốn sách về sau đều dùng: tập hợp, hàm, quan hệ, lớp tương đương và thứ tự. Phần thứ ba chứng minh những sự kiện về số nguyên mà bạn đã dùng từ thời đi học. Mỗi số nguyên lớn hơn 1 có đúng một cách phân tích thành thừa số nguyên tố, thuật toán Euclid tìm ước chung lớn nhất, và đồng dư làm cho mã RSA hoạt động. Phần cuối so sánh cỡ của các tập vô hạn, và dựng các số nguyên và các số hữu tỉ từ các số tự nhiên. Sau đó nó quay về chính các chứng minh: đọc chúng thế nào, viết chúng thế nào, và kiểm tra chúng trong Lean thế nào.

Học xong cuốn sách, bạn có thể:

- viết bảng chân trị của một mệnh đề, quyết định hai mệnh đề có tương đương hay không, và kiểm tra một suy luận có hợp lệ hay không;
- lập phủ định của một mệnh đề có các lượng từ lồng nhau, và giải thích vì sao thứ tự của các lượng từ là quan trọng;
- chọn một chứng minh trực tiếp, một chứng minh bằng phản đảo, bằng phản chứng hay chia trường hợp, và viết nó ra đầy đủ;
- chứng minh hai tập hợp bằng nhau, và làm việc với hợp, giao, phần bù, tập lũy thừa và tích;
- chứng minh một hàm là đơn ánh, toàn ánh hay song ánh, và tìm hàm ngược, ảnh và nghịch ảnh của nó;
- chứng minh một quan hệ là quan hệ tương đương hay quan hệ thứ tự bộ phận, và làm việc với các lớp tương đương và tập thương;
- chứng minh một mệnh đề bằng quy nạp, bằng quy nạp mạnh hay bằng nguyên lý sắp thứ tự tốt, và định nghĩa một dãy bằng đệ quy;
- chạy thuật toán Euclid và dạng mở rộng của nó, giải các phương trình đồng dư bậc nhất, và dùng định lý phần dư Trung Hoa cùng các định lý của Fermat và Euler;
- chứng minh một tập là đếm được hay không đếm được, và chứng minh định lý Cantor và định lý Schröder-Bernstein;
- dựng các số nguyên và các số hữu tỉ thành tập thương của các cặp, và nói được vì sao các số hữu tỉ có lỗ hổng;
- tìm ra các lỗi hay gặp trong một chứng minh, và biến một chứng minh ngắn trên giấy thành một chứng minh Lean.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất đại học đã học xong toán phổ thông, và cho các học sinh giỏi ở cuối bậc phổ thông. Nó cũng dành cho các lập trình viên, kỹ sư và nhà khoa học dùng toán và muốn đọc các chứng minh trong sách và bài báo. Bảy cuốn sách về sau bắt đầu từ cuốn này. F2 Logic, F3 Lý thuyết tập hợp, T1 Lý thuyết số sơ cấp, N1 Giải tích và D1 Toán rời rạc chỉ cần cuốn này. F4 Toán học hình thức và A3 Nhóm cần cuốn này và A1 Đại số tuyến tính. Cả bảy cuốn này đều đã được viết. Nhiều sinh viên đọc A1 Đại số tuyến tính cùng năm với cuốn này. A1 viết chứng minh đầy đủ ngay từ chương đầu, và nó dùng các Chương 4, 5 và 7 của cuốn này, cùng Mục 2.5 về sự tồn tại duy nhất và Mục 3.4 về chứng minh bằng phản chứng.

Bạn cần S24 Tiền giải tích, và qua đó các cuốn sách phổ thông đứng trước nó. Cuốn sách dùng một số cuốn trong đó nhiều nhất. Từ S3, S4 và S10, nó dùng phép chia có dư, số nguyên tố và phân tích thành thừa số nguyên tố, ước chung lớn nhất, và các quy tắc của phân số. Từ S11 và S15, nó dùng các quy tắc của đại số, số chẵn và số lẻ viết bằng chữ, và các phương trình bậc nhất và bậc hai. Từ S12, nó dùng định lý Pythagoras và căn bậc hai. Từ S17, nó dùng hàm số, đồ thị, hàm hợp và hàm ngược, cùng các khoảng và giá trị tuyệt đối. Từ S20, nó dùng các tổng với $\sum$, và từ S6 và S20 là các số thập phân tuần hoàn. Hãy làm bài kiểm tra @sec:f1-are-you-ready trước. Bài này mất khoảng 40 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu sai cho bạn biết cần đọc gì trước khi bắt đầu.

Cuốn sách không cần giải tích và không cần đại số tuyến tính. Một vài ví dụ dùng các số thực và các khoảng trên trục số, như ở trường vẫn dùng. N1 Giải tích bắt đầu từ các lỗ hổng mà Mục 11.5 tìm thấy trong các số hữu tỉ, và thêm vào các cận trên nhỏ nhất để lấp chúng.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần sau.

1. Một hình và một bài toán mà chương giải quyết, như bốn tấm thẻ của Chương 1 và khách sạn của Chương 10.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách phổ thông mà chương dùng đến.
4. Các mục. Mỗi mục bắt đầu bằng một ví dụ với các số nhỏ mà bạn kiểm tra được bằng tay. Sau đó mục đưa ra định nghĩa, định lý với chứng minh đầy đủ, và các ví dụ có lời giải. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Chín phương pháp được viết thành các bước đánh số, như bảng chân trị của một công thức, thuật toán Euclid, bình phương và nhân, và hàm ghép cặp Cantor. Các Chương 1 và 7 đến 11 còn có các chương trình bằng ngôn ngữ Go, cho phần lớn các phương pháp này và cho một vài phương pháp khác. Các chương trình nằm trong thư mục `examples/F1` của mã nguồn cuốn sách, trong môđun `github.com/tamnd/math3-handbook/examples`. Các gói là `truthtable`, `recursion`, `euclid`, `base`, `sieve`, `modpow`, `crt`, `rsa`, `pairing`, `calkinwilf` và `decimals`, theo thứ tự mà các chương dùng chúng lần đầu. Mỗi gói có các phép thử kiểm tra chương trình với những đáp số bạn tìm được bằng tay. Các chương trình chỉ dùng thư viện chuẩn của Go, nên bạn không cần gì khác để chạy chúng.
6. Các khung có tên “Trong Lean”, ở các Chương 1 đến 11. Khung này cho biết tên của một định lý trong Lean và phát biểu của nó theo cách Lean đọc. Các Mục 1.6, 2.6, 3.7, 5.7, 7.7, 10.9 và 11.7 dạy bạn đọc các phát biểu này và các chứng minh ngắn. Chương 12 ghép các phần lại với nhau, để bạn viết được những chứng minh như vậy.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau và trong phần mềm, và các sách khác.
9. Một bản tóm tắt, với một bảng các ký hiệu của chương.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và nhiều bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các cuốn sách kinh điển. Các bài có đánh dấu (Tính trên máy) yêu cầu bạn chạy một chương trình của chương, sửa nó, và giải thích điều bạn thấy. Các bài có đánh dấu (Lean) cho một phát biểu Lean với từ `sorry` thay cho chứng minh, và yêu cầu bạn hoàn thành chứng minh. Cuốn sách có 212 bài tập, và mỗi bài có lời giải hoặc gợi ý ở cuối chương của nó.
11. “Cùng trao đổi”: các câu hỏi để thảo luận với một người bạn hay một nhóm, một ý tưởng để giải thích cho người chưa đọc chương, và một dự án nhỏ để trình bày cho người khác.

## Cách đọc

Hãy thử giải bài toán trước khi đọc tiếp. Bốn tấm thẻ của Chương 1 và khách sạn của Chương 10 được đặt ra để bạn thử, và chương sẽ có nhiều ý nghĩa hơn khi bạn có một dự đoán của riêng mình. Hãy viết dự đoán ra, và kiểm tra nó khi chương đưa ra đáp án.

Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy che nó lại và thử tìm ý tưởng trong vài phút. Hãy hỏi mệnh đề nói gì, dạng chứng minh nào hợp với nó, và bạn được giả thiết điều gì. Trong khi đọc chứng minh, hãy kiểm tra từng bước, và thử nó trên một ví dụ với các số nhỏ. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh bằng lời của bạn. Mục 12.1 làm cho phương pháp này chính xác, nhưng bạn có thể dùng nó ngay từ trang đầu. Nếu bạn không viết lại được chứng minh, bạn đã tìm ra bước mà mình chưa hiểu. Phần lớn các chứng minh trong cuốn sách này ngắn khi bạn đã thấy ý tưởng. Một vài chứng minh dài hơn, như chứng minh định lý cơ bản của số học ở Mục 9.3 và chứng minh định lý Schröder-Bernstein ở Mục 10.7. Trong lần đọc đầu, hãy theo kế hoạch của một chứng minh như vậy, và quay lại các chi tiết của nó sau.

Hãy viết các chứng minh của bạn thành câu đầy đủ. Một chứng minh là một văn bản cho người đọc, và một dãy ký hiệu chưa phải là một chứng minh. Hãy nói bạn giả thiết gì, nói bạn muốn chứng minh gì, và nêu lý do cho từng bước. Sau đó hãy đọc chứng minh của mình như một người lạ đọc. Mục 12.3 liệt kê năm lỗi hay gặp: chứng minh mệnh đề đảo thay cho mệnh đề, thiếu một trường hợp, lượng từ sai thứ tự, chia cho 0, và lập luận vòng quanh. Hãy tập tìm các lỗi đó trong chứng minh của chính mình từ Chương 3 trở đi.

Hãy chạy các chương trình Go của các Chương 1 và 7 đến 11 trên các ví dụ của sách, rồi trên các ví dụ của riêng bạn. Một chương trình có thể thử một khẳng định trên một triệu trường hợp, và Mục 3.6 cho thấy vì sao điều đó vẫn chưa phải là một chứng minh. Nhưng một chương trình tìm ra phản ví dụ rất nhanh khi có phản ví dụ, và nó cho bạn các con số để thử một chứng minh.

Hãy dùng Lean như một người đọc thứ hai. Lean chỉ chấp nhận một chứng minh khi mọi bước đều đúng, và nó cho bạn thấy mục tiêu nào còn lại ở mỗi chỗ. Bạn không cần cài đặt gì: Mục 1.6 dùng trình soạn thảo web tại live.lean-lang.org. Khi Lean từ chối một bước, hãy tìm hiểu vì sao, và lý do thường chỉ ra cả một lỗ hổng trong chứng minh trên giấy. Lean không kiểm tra rằng một mệnh đề nói đúng điều bạn muốn nói, nên Mục 12.6 dạy bạn đọc kỹ mệnh đề đó.

Các chứng minh nên được học cùng người khác. Hãy giải thích một chứng minh cho một người bạn, và bạn sẽ tìm ra bước mình đã bỏ qua. Hãy nhờ một người bạn đọc chứng minh của bạn, và bạn sẽ tìm ra chỗ còn chưa rõ. Các câu hỏi của “Cùng trao đổi” ở cuối mỗi chương được viết cho việc này.

## Ký hiệu

Cuốn sách viết $\mathbb{N}$ cho các số tự nhiên $0, 1, 2, \dots$, có cả số 0, như Lean vẫn làm. $\mathbb{Z}$, $\mathbb{Q}$ và $\mathbb{R}$ là các số nguyên, các số hữu tỉ và các số thực, và $\mathbb{Z}^*$ là $\mathbb{Z}$ bỏ đi số 0. Các mũi tên $\Rightarrow$ và $\Leftrightarrow$ thay cho “nếu, thì” và “khi và chỉ khi”. F2 Logic viết $\to$ cho “nếu, thì” trong các công thức của nó, và có nói rõ điều đó.

Một số ký hiệu có hai cách dùng. Dấu $\equiv$ có nghĩa là tương đương logic ở Chương 1, và đồng dư theo môđun $n$ từ Chương 6 trở đi. Dấu $\preceq$ là một quan hệ thứ tự bộ phận ở Chương 6, và là “không lớn hơn” giữa các tập ở Chương 10. $f^{-1}(T)$ là nghịch ảnh của một tập $T$, và nó tồn tại với mọi hàm. Riêng $f^{-1}$ là hàm ngược, và nó chỉ tồn tại với một song ánh.

Hàm hợp $g \circ f$ áp dụng $f$ trước rồi đến $g$. $P(A)$ là tập lũy thừa của $A$, $A^c$ là phần bù của $A$, và $A \subsetneq B$ nói rằng $A$ là một tập con của $B$ và khác $B$. Bản tóm tắt của mỗi chương liệt kê các ký hiệu của chương, cùng mục mà mỗi ký hiệu bắt đầu xuất hiện.

Một tham chiếu như “Mục 9.3” chỉ đến một mục của cuốn sách này, còn “S10, Mục 8.4” chỉ đến một mục của S10.

## Bốn phần

Phần I, Chương 1 đến 3, là logic và chứng minh: mệnh đề và phép nối, lượng từ, và các dạng chứng minh. Phần II, Chương 4 đến 6, đưa ra tập hợp, hàm và quan hệ, cùng quan hệ tương đương, tập thương và thứ tự. Phần III, Chương 7 đến 9, nói về các số: quy nạp và đệ quy, số nguyên với phép chia và ước chung lớn nhất, và số nguyên tố với đồng dư và RSA. Phần IV, Chương 10 đến 12, đưa ra lực lượng cùng cột mốc của sách, dựng các số nguyên và các số hữu tỉ từ các số tự nhiên, và kết thúc bằng việc đọc và viết chứng minh, với Lean.

Phần IV dùng mọi phần đứng trước nó. Chương 10 dùng các hàm của Chương 5 và phép quy nạp của Chương 7, và Mục 10.4 dùng các số nguyên tố của Mục 9.2 và 9.3. Chương 11 dùng các tập thương của Chương 6, phép quy nạp của Chương 7, ước chung lớn nhất của Chương 8, và nguyên lý chuồng bồ câu của Mục 10.2. Chương 12 dùng các Chương 1 đến 3 và 7, và các ví dụ của nó lấy từ các Chương 4, 5, 8 và 11.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn tới một nhóm các cuốn sách sau. Mọi cuốn sách được nêu tên ở đây đều đã được viết.

- Phần lõi, cho mọi người đọc: các Chương 1 đến 7 và 10. Mục 10.4 dùng các số nguyên tố của Mục 9.2 và 9.3 trong một chứng minh, và bạn có thể tạm tin điều đó.
- Một khóa học một học kỳ: các Chương 1 đến 10, cùng Chương 12 về đọc và viết chứng minh nếu còn thời gian.
- Lộ trình đến N1 Giải tích: các Chương 1 đến 8, 10 và 11. Chương 1 của N1 dùng các cận trên nhỏ nhất của Mục 6.7, các tập đếm được của Chương 10 và các lỗ hổng trong các số hữu tỉ của Mục 11.5.
- Lộ trình đến D1 Toán rời rạc: các Chương 1 đến 10. D1 đếm bằng các hàm của Chương 5, phép quy nạp và định lý nhị thức của Chương 7, và nguyên lý chuồng bồ câu của Mục 10.2. Nó dùng các số nguyên tố và hàm phi Euler của Chương 9 cho nguyên lý bao hàm và loại trừ.
- Lộ trình đến T1 Lý thuyết số sơ cấp và A3 Nhóm: các Chương 1 đến 9, cùng các Mục 10.1 và 10.2 về nguyên lý chuồng bồ câu cho T1. A3 đòi hỏi toàn bộ cuốn sách này, và nó dùng các Chương 5 đến 9 nhiều nhất. Nó cũng cần A1 Đại số tuyến tính.
- Lộ trình đến F2 Logic và F3 Lý thuyết tập hợp: cả mười hai chương. F2 dùng các Chương 1, 2, 7, 10 và 11 nhiều nhất. F3 dùng các Chương 4 đến 7, 10 và 11 nhiều nhất, và các mục Lean của nó dùng Chương 12.
- Lộ trình đến F4 Toán học hình thức: cả mười hai chương, và Chương 12 hơn cả. F4 cũng cần A1 Đại số tuyến tính.
