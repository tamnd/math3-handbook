---
title: "Ghi chú"
source: content/D9-boolean-functions/07-influences-and-juntas/notes.md
source_hash: "99c93a2f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ghi chú này dựa theo phần ghi chú của Chương 9 trong [@odonnell2014]. Theo phần ghi chú đó, công trình của Ben-Or và Linial xuất phát từ lý thuyết trò chơi và từ một bài toán của tính toán phân tán. Nó là động lực cho bài báo năm 1988 của Kahn, Kalai và Linial [@kahnkalailinial1988]. Bài báo đó đã chứng minh @thm:kkln-kkl. Cũng phần ghi chú đó nói rằng các bất đẳng thức mức $k$ có lẽ là công của bài báo này, và rằng bài báo đã ghi công nhầm bất đẳng thức siêu co cho Beckner. Phần ghi chú nêu một dạng của định lý, trong đó độ ảnh hưởng lớn nhất được chặn dưới theo tỉ số $\mathbf{I}[f]/\operatorname{Var}(f)$, gần với @prop:kkln-edge, và nói rằng Talagrand là người đầu tiên chứng minh nó một cách tường minh [@talagrand1994]. Phần ghi chú nói thêm rằng Talagrand có thể đã tìm ra nó độc lập với Kahn, Kalai và Linial, và ông cũng xét các bit lệch.

Cũng theo phần ghi chú đó, chưa có chứng minh nào của @thm:kkln-kkl tránh được các hàm giá trị thực, nhưng có một số chứng minh giải tích. Falik và Samorodnitsky đưa ra một chứng minh mà họ gọi là tổ hợp [@faliksamorodnitsky2007], và Rossignol đưa ra một chứng minh khác [@rossignol2006]. Hằng số $\frac{1}{2}$ của @sec:kkln-kkl xuất hiện lần đầu trong bài báo của Falik và Samorodnitsky. Năm 1992, Bourgain, Kahn, Kalai, Katznelson và Linial mở rộng định lý cho các không gian tích tổng quát [@bourgainetal1992].

Định lý Friedgut có từ năm 1998 [@friedgut1998]. Cũng theo phần ghi chú đó, năm 2011 Li-Yang Tan đã độc lập đưa ra nhận xét của @prop:kkln-tail: kích thước của junta được cải thiện khi đuôi ở các bậc lớn hơn một bậc thấp nào đó là nhỏ. Bài báo năm 1999 của Benjamini, Kalai và Schramm về độ nhạy với nhiễu chứa @thm:kkln-bks [@benjaminikalaischramm1999]. Năm 2002, Bourgain chứng minh cận của ông cho các đuôi [@bourgain2002], và Dinur, Friedgut, Kindler và O'Donnell chứng minh @thm:kkln-dfko [@dinurfriedgutkindlerodonnell2007].

## Đi tiếp từ đây

Chương 8 xét các bit lệch $p$. Ở đó một dạng của @thm:kkln-kkl cho các tập trên bắc cầu chặn trên độ rộng của ngưỡng của một tính chất của đồ thị ngẫu nhiên, như @cor:kkln-transitive làm ở đây cho các bit cân đối. Chương 8 cũng phát biểu các tiêu chuẩn của Friedgut, Bourgain và Hatami cho ngưỡng thô. Chương 9 chặn sai số của nguyên lý bất biến bằng tổng các bình phương của các độ ảnh hưởng, tức là đại lượng của @prop:kkln-noise. Chương 10 hỏi hàm cân bằng nào có mọi độ ảnh hưởng nhỏ là ổn định nhất, và câu trả lời là hàm đa số.

Bên ngoài tập sách này, bất đẳng thức Talagrand được áp dụng cho mô hình thấm với thời gian đi qua đầu tiên, như @sec:kkln-known đã nói.

## Sách khác

Chương 9 trong cuốn *Analysis of Boolean Functions* của O'Donnell chứng minh định lý Kahn-Kalai-Linial và định lý Friedgut theo cùng con đường như chương này [@odonnell2014]. Chương 8 của sách xét các không gian tích tổng quát và các bit lệch, và Chương 10 của sách mở rộng tính siêu co và các ngưỡng sắc cho các trường hợp đó. Cuốn *Noise Sensitivity of Boolean Functions and Percolation* của Garban và Steif dẫn từ giải tích Fourier trên hình lập phương đến độ nhạy với nhiễu của mô hình thấm [@garbansteif2014].
