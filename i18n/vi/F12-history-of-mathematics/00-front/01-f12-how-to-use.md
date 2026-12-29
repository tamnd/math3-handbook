---
title: Cách dùng cuốn sách này
source: content/F12-history-of-mathematics/00-front/01-f12-how-to-use.md
source_hash: "460131f2"
translator: agent
reviewed_by: ""
---

Đây là ba bài toán và ba đáp số. Mỗi bài toán hỏi một số nghiệm đúng một phương trình, và mỗi đáp số là số mà nguồn của bài đó đưa ra.

| Nguồn | Bài toán dưới dạng hiện đại | Đáp số của nguồn |
| --- | --- | --- |
| BM 13901, bài toán 1, một tấm đất sét thời Babylon cổ ở Bảo tàng Anh | $x^2 + x = \frac{3}{4}$ | $\frac{1}{2}$ |
| al-Khwarizmi, cuốn sách về al-jabr và al-muqabala, Baghdad, thế kỷ 9 | $x^2 + 10x = 39$ | $3$ |
| Cardano, Ars Magna, Nuremberg, 1545, chương 11 | $x^3 + 6x = 20$ | $\sqrt[3]{\sqrt{108} + 10} - \sqrt[3]{\sqrt{108} - 10}$ |

Hãy kiểm tra ba đáp số. Hai đáp số đầu chỉ mất một phút. Đáp số thứ ba trông như một số vô tỉ, nhưng máy tính cho $2.0000000000$, và Chương 7 cho thấy vì sao nó đúng bằng 2. Không nguồn nào trong ba nguồn viết ra một phương trình. Tấm đất sét bảo người học làm gì với các con số, từng bước một. Al-Khwarizmi viết bằng lời và chứng minh quy tắc của mình bằng một hình vẽ. Cardano viết bằng lời tiếng Latinh và đưa mỗi quy tắc kèm một trường hợp giải sẵn. Cột hiện đại là bản dịch của chúng tôi, và một bản dịch mất đi một điều gì đó. Cuốn sách này đọc mỗi nguồn trong một ấn bản mà bạn có thể mở ra, rồi nói dạng hiện đại giữ lại gì và mất đi gì.

Ba hàng này là ba trong sáu bước của cột mốc của cuốn sách: việc giải các phương trình đa thức qua bốn nghìn năm. Mạch này bắt đầu trên các tấm đất sét thời Babylon cổ, đi qua al-Khwarizmi, Khayyam và Cardano, và kết thúc với Abel và Galois, những người đã chỉ ra rằng phương trình tổng quát bậc năm không có công thức nào thuộc loại này. Mục 1.9 vẽ toàn bộ mạch trên một trục thời gian, và @fig:f12-chapter-graph cho thấy mười hai chương và cách chúng phụ thuộc vào nhau.

::: figure fig:f12-chapter-graph {fig=f12-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn. Các khung của mỗi phần có chung một màu, và một viền dày đánh dấu bốn chương chứa các bước của cột mốc (2, 6, 7 và 11). Một mũi tên từ một chương tới một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng có thể dùng một chương mà từ đó có một đường đi theo các mũi tên dẫn tới nó, và hình không vẽ mũi tên cho cách dùng như thế.
:::

## Vì sao nên đọc

Bạn biết các định lý của lý thuyết Galois, giải tích phức và hình học cổ điển ở dạng hiện đại của chúng. Những người tìm ra chúng không có các định nghĩa hiện đại. Họ thường đặt câu hỏi vì những lý do khác với các lý do mà một cuốn giáo trình đưa ra. Euclid không có số thực, nên ông dựng một lý thuyết về tỉ số. Cardano không để một số âm đứng làm hệ số. Vì vậy ông xét mỗi loại phương trình bậc ba trong một chương riêng, chẳng hạn một lập phương và một số vật bằng một số ($x^3 + px = q$). Euler tính tổng $\sum 1/n^2$ trước khi có ai nói được hội tụ nghĩa là gì. Khi bạn thấy một lĩnh vực đã thành hình như thế nào, bạn thấy phần nào của nó là do toán học buộc phải như vậy và phần nào là do con người lựa chọn.

Lịch sử cũng đặt ra một câu hỏi của riêng nó: làm sao ta biết? Một khẳng định về quá khứ dựa trên một nguồn, và một nguồn là một vật có niên đại, có nơi chốn và có người sao chép. Cuốn sách này cho bạn thấy một nhà sử học đọc một tấm đất sét, một bản chép tay hay một cuốn sách in như thế nào, một niên đại được đo ra sao, và làm thế nào để phân biệt một khẳng định có nguồn ủng hộ với một truyền thuyết.

Khi đọc xong cuốn sách, bạn có thể:

- đọc một nguồn toán học qua bản dịch, và phát biểu lại nó bằng ngôn ngữ hiện đại, kèm một chứng minh và một danh sách những gì phát biểu lại đó mất đi;
- giải các bài toán của cột mốc bằng các phương pháp của nguồn, và chứng minh mỗi phương pháp là đúng;
- tính lại các con số của một bảng cổ bằng một chương trình ngắn, và nói các lỗi của bảng cho thấy gì về cách nó được làm ra;
- tính một tuổi cacbon phóng xạ và một trung bình có trọng số của nhiều niên đại, và kiểm định xem các niên đại có phù hợp với nhau không;
- trình bày cả hai phía của một câu hỏi còn tranh cãi, chẳng hạn mục đích của tấm đất sét Plimpton 322 hay quyền ưu tiên giữa Newton và Leibniz, với các nguồn của mỗi phía;
- phân biệt một truyền thuyết với một khẳng định có nguồn ủng hộ, và đưa ra nguồn cổ nhất của một câu chuyện cùng khoảng cách tính bằng năm từ nguồn đó tới các sự kiện.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên sau đại học ngành toán đã học xong A5 Lý thuyết Galois, N5 Giải tích phức và G2 Hình học cổ điển. Nó hợp với những sinh viên sẽ đi dạy, vì lịch sử của nhiều chủ đề ở bậc đại học có ở đây. Nó hợp với những người đọc muốn biết các định nghĩa trong các môn học của mình đến từ đâu. Người lớn tự học ở nhà cũng dùng được, vì mọi bài tập đều có lời giải. Bạn không cần đọc được tiếng Latinh, tiếng Hy Lạp, tiếng Ả Rập, tiếng Akkad, tiếng Phạn hay tiếng Trung. Mọi nguồn đều được đọc qua một bản dịch tiếng Anh mà bạn có thể mở ra, và bài viết chỉ đưa một từ của nguyên bản khi từ đó là một thuật ngữ.

Bạn cần những phần sau của các cuốn sách trước.

- Từ A5: các phép dựng hình bằng thước và compa trong Chương 3, định lý cơ bản trong Chương 6 và các trường chia đường tròn trong Chương 7. Thêm các công thức của Cardano và Ferrari trong Chương 8, định lý Abel-Ruffini trong Chương 9, và các số đại số trong Chương 11. Các Chương 7 và 11 của cuốn sách này dùng chúng, và các Chương 3 và 12 dùng các Chương 3 và 11 của A5.
- Từ A3: các nhóm giải được trong Chương 10, với sự kiện $S_5$ không giải được. Chương 11 dùng phần này.
- Từ N1: các số thực xây dựng bằng lát cắt trong Mục 1.8, chuỗi trong Chương 4, hội tụ đều trong Chương 14 và chuỗi lũy thừa trong Chương 15. Các Chương 8 đến 10 dùng chúng.
- Từ N5: tích sin trong Mục 11.2 và tích Euler trong Mục 12.6. Chương 9 dùng chúng.
- Từ G2: hệ tiên đề Hilbert trong Chương 1, hình học cầu trong Chương 7, và các mô hình của mặt phẳng hyperbolic trong các Chương 10 đến 12. Chương 12 dùng chúng.
- Từ F1: thuật toán Euclid trong Mục 8.4, các tập đếm được và lập luận đường chéo trong Chương 10. Các Chương 3 và 12 dùng chúng.

Các Chương 1 đến 6 cần toán phổ thông, F1, và lôgarit tự nhiên cùng đạo hàm của nó từ N1, mà Chương 1 dùng. Hãy làm bài kiểm tra @sec:f12-are-you-ready trước. Nó mất khoảng 60 phút. Mỗi đáp án ghi tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi tới chương cần đến kỹ năng đó.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một câu hỏi từ một nguồn, với các số nhỏ. Bạn có thể kiểm tra các số bằng tay hoặc bằng vài dòng của một chương trình. Chương giải thích câu trả lời.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Các mục. Một nguồn đến trước, trong một đoạn trích ngắn hoặc trong một bản tóm tắt có ghi chỗ của nó. Sau đó đến phát biểu lại của nó, gồm ba phần: nguồn nói gì, một phát biểu hiện đại với chứng minh, và phát biểu lại mất đi gì. Mục 1.5 giải thích ba phần này.
4. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
5. Chương trình. Chúng được viết bằng ngôn ngữ Go, trong thư mục `examples/F12` của mã nguồn cuốn sách, với các phép thử kiểm tra các con số của bài viết. Các con số mà bài viết tính, và các con số của các nguồn mà bài viết kiểm tra, đều đến từ những chương trình như vậy. Chỗ nào một nguồn có lỗi, chương trình chỉ ra lỗi đó.
6. Lean. Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh. Thư viện Mathlib của nó có nhiều dạng hiện đại của các định lý trong cuốn sách này, chẳng hạn phép phân loại các bộ ba Pythagore, tính vô tỉ của $\sqrt{2}$ và các cận của $\pi$. Nó không có các phương pháp cổ. Một liên kết tới Lean luôn là liên kết tới dạng hiện đại của một phát biểu, không bao giờ tới nguồn.
7. Ghi chú: các nguồn của chương, đã mở và chưa mở, các cuộc tranh luận của các nhà sử học, và các sách khác.
8. Một bản tóm tắt.
9. Khoảng 15 bài tập trên một thang bốn bậc. Một sao (★) là một áp dụng trực tiếp của một mục. Hai sao (★★) cần chọn một phương pháp hoặc dùng hai mục cùng nhau. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) đánh dấu một bài dài hơn, thường là một câu hỏi mở về một nguồn, trong đó câu trả lời của bạn là một báo cáo ngắn kèm các nguồn của nó. Mọi bài tập đều có lời giải.

## Nguồn, truyền thuyết và khẳng định

Một cuốn sách lịch sử chỉ tốt bằng các nguồn của nó, nên cuốn sách này theo các quy tắc cố định, và Mục 1.8 phát biểu đầy đủ các quy tắc đó.

- Một nguồn là “đã mở” khi chúng tôi đọc chỗ mà bài viết dẫn, trong một ấn bản hoặc một bản quét mà phần ghi chú nêu tên, có số trang hoặc số tờ. Bạn cũng có thể mở nó.
- Một nguồn là “chưa mở” khi chúng tôi chỉ biết nó qua một công trình khác. Khi đó bài viết dẫn nó qua công trình mà chúng tôi đã mở, và phần ghi chú ghi “chưa mở”.
- Các đoạn trích ngắn và chính xác, và có ghi chỗ của chúng. Chúng lấy từ các bản dịch thuộc phạm vi công cộng, từ các văn bản có giấy phép mở, hoặc, với một văn bản còn bản quyền, nhiều nhất là một cụm từ ngắn.
- Một “bản tiền ấn phẩm” là một bài báo chưa được tạp chí nào bình duyệt. Bài viết đánh dấu nó như vậy ở mỗi lần dùng, kèm ngày của nó, và không chứng minh nào dùng nó.
- Một “truyền thuyết” là một câu chuyện về một người mà nguồn cổ nhất của nó được viết rất lâu sau khi người đó sống. Bài viết kể nó như một truyền thuyết, nêu tên nguồn cổ nhất, và cho khoảng cách tính bằng năm.
- Chỗ nào các nhà sử học bất đồng, bài viết trình bày mỗi phía với các nguồn của phía đó, bằng lời lẽ trung lập, và nói điều gì sẽ quyết định câu hỏi.

Không hình nào của cuốn sách này là một ảnh chụp, một bản quét hay một bức chân dung. Một hình cho thấy một tấm đất sét hay một trang sách là một hình vẽ sơ đồ do một chương trình làm ra từ các con số của một ấn bản có nêu tên. Chú thích của nó ghi “hình vẽ sơ đồ theo” ấn bản đó, “không theo tỉ lệ”. Một hình vẽ sơ đồ cho thấy những gì bài viết cần và không khẳng định gì hơn. Nó cũng không có bản quyền riêng, nên cuốn sách vẫn được chia sẻ tự do.

## Ký hiệu

Cuốn sách viết các số cổ và các từ cổ bằng các ký hiệu hiện đại, và bảng dưới đây cho biết cách viết.

| Ký hiệu | Ý nghĩa |
| --- | --- |
| $1;24,51,10$ | số cơ số 60 $1 + \frac{24}{60} + \frac{51}{60^2} + \frac{10}{60^3}$; dấu chấm phẩy tách phần nguyên, và các dấu phẩy tách các vị trí |
| $1\,24\,51\,10$ | một số cơ số 60 như một tấm đất sét viết nó, không có dấu nào cho độ lớn của nó; chỉ dùng trong các bản chép lại |
| $1/n$ | một phân số đơn vị; ký hiệu Ai Cập được mô tả bằng lời |
| $a : b$ | tỉ số của hai đại lượng; ở Euclid một tỉ số không phải là một số |
| $x$, $x^2$, $x^3$ | ẩn, bình phương và lập phương của nó; mỗi lần bài viết đều cho từ của bản dịch, chẳng hạn “vật”, “bình phương” hay “lập phương” |
| $\dot{x}$, $dx$ | fluxion của Newton và vi phân của Leibniz, chỉ trong Chương 8 |
| $\pi$ | tỉ số giữa chu vi của một đường tròn và đường kính của nó; chữ cái này có từ thế kỷ 18, và trước đó bài viết nói “tỉ số” |
| TCN, CN | trước Công nguyên, sau Công nguyên; trong bài viết ghi đầy đủ, trong hình ghi tắt; một năm không có dấu là năm sau Công nguyên |
| I.47, X.2 | quyển và mệnh đề trong bộ Elements của Euclid, theo cách đánh số của Heath |

Một tấm đất sét hay một cuộn giấy cói được gọi bằng số hiệu bảo tàng của nó, chẳng hạn Plimpton 322, BM 13901 hay YBC 7289, và bằng ấn bản mà bài viết dùng. Một mệnh đề của Euclid, Archimedes hay Apollonius được gọi bằng quyển và số của nó trong bản dịch của Heath. Một chỉ dẫn như “A5, Mục 8.1” chỉ tới một mục của A5.

## Năm phần

Phần I, Chương 1, có các phương pháp. Nó cho thấy các loại nguồn, các ấn bản và các bản dịch, việc định niên đại bằng cacbon phóng xạ với một trung bình có trọng số, quy tắc cho các truyền thuyết, và cách tính lại các con số của một nguồn.

Phần II, các Chương 2 đến 4, có thế giới cổ đại. Chương 2 đọc các tấm đất sét của Lưỡng Hà, với cơ số 60, các bảng nghịch đảo và Plimpton 322, và các cuộn giấy cói của Ai Cập. Chương 3 có toán học Hy Lạp: bộ Elements của Euclid, các đại lượng vô ước và phương pháp vét cạn. Chương 4 có Archimedes và Apollonius: diện tích của parabol, hình cầu, $\pi$ và các đường cônic.

Phần III, các Chương 5 và 6, có châu Á và truyền thống Ả Rập. Chương 5 đọc Cửu chương toán thuật, Aryabhata, Brahmagupta và các chuỗi của Madhava và trường phái Kerala. Chương 6 đọc al-Khwarizmi, các phương trình bậc ba của Khayyam và al-Kashi.

Phần IV, các Chương 7 đến 9, có châu Âu đầu thời cận đại. Chương 7 đi từ Fibonacci tới phương trình bậc ba và phương trình bậc bốn của Cardano và Ferrari. Chương 8 có hình học giải tích và phép tính vi tích phân của Descartes, Fermat, Newton và Leibniz. Chương 9 có Euler.

Phần V, các Chương 10 đến 12, có thế kỷ 19. Chương 10 có tính chặt chẽ trong giải tích, từ Cauchy tới Weierstrass và Dedekind. Chương 11 theo dõi đại số từ Lagrange và Gauss tới Abel và Galois, và kết thúc cột mốc. Chương 12 có hình học phi Euclid, Riemann, Cantor và các bài toán mà Hilbert đặt ra năm 1900.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục của một chương khác mà các mục của nó dùng, và chương trình của @fig:f12-chapter-graph kiểm tra điều này. Trong một chương, một mục có thể dùng các mục đứng trước nó, và phần đầu của mỗi chương nói rõ những mục nào. Hãy đọc thêm mục đầu tiên của mỗi chương mà một lộ trình đi vào: nó có câu hỏi của chương và không cần gì cả.

- Cột mốc: các Mục 1.5, 1.9, 2.1, 2.2 và 2.4, rồi 3.6, 3.9, 4.7 và 4.8. Sau đó các Mục 6.1, 6.3 đến 6.6, 7.1 và 7.3 đến 7.7. Cuối cùng, các Mục 11.1, 11.2, 11.4 đến 11.6 và 11.9.
- Các nền văn hóa: các Chương 1, 2, 5 và 6, với các Mục 3.6, 3.9, 4.3, 4.7, 4.8 và 4.9.
- Giải tích: Mục 1.6, các Mục 3.3 đến 3.5, 3.7 và 3.9, Chương 4, các Mục 5.9 và 7.8, và các Chương 8, 9 và 10.
- Hình học: Mục 1.6, các Chương 3 và 4, các Mục 6.5, 6.6, 7.8, 8.2, 9.6 và 9.7, và các Mục 12.2 đến 12.5 và 12.8.
- Nền tảng và vô hạn: Mục 1.6, các Mục 3.3 đến 3.5, 3.7, 4.5, 8.6 và 9.3, rồi Chương 10 và các Mục 12.6 đến 12.9.
- Một khóa học một học kỳ gồm mười ba tuần: Chương 1 trong tuần đầu tiên. Sau đó các Mục 2.2 đến 2.6, 3.3 đến 3.7, 3.9, 4.3 đến 4.5, 4.7 và 4.8. Sau đó các Mục 5.3, 5.6 đến 5.9, 6.3 đến 6.6 và 7.3 đến 7.8. Sau đó các Mục 8.2 đến 8.7, 9.2 đến 9.5 và 10.3 đến 10.7. Cuối cùng, các Mục 11.2 đến 11.5, 12.3, 12.4 và 12.6. Các mục khác để đọc ở nhà.
