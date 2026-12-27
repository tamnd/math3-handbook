---
title: Cách dùng cuốn sách này
source: content/C3-numerical-linear-algebra/00-front/01-c3-how-to-use.md
source_hash: "507e02d3"
translator: agent
reviewed_by: ""
---

Hai phương trình $x + y = 2$ và $x + (1 + 10^{-10})\,y = 2 + 10^{-10}$ có nghiệm $(1, 1)$. Hãy thay đổi vế phải thứ hai một lượng $10^{-10}$, thành $2$, và nghiệm trở thành $(2, 0)$. Phương sai của bốn số $10^8 + 4$, $10^8 + 7$, $10^8 + 13$ và $10^8 + 16$ là $30$. Công thức chỉ duyệt dữ liệu một lần cho $29.33$ trong độ chính xác kép, và với các số $10^9 + 4$, $10^9 + 7$, $10^9 + 13$ và $10^9 + 16$, nó cho $-170.67$, một phương sai âm. Phép khử Gauss với chọn trụ một phần, phương pháp của mọi thư viện, gặp một ma trận cấp 60 có các phần tử là $1$, $0$ và $-1$ và có số điều kiện $\kappa_\infty$ chỉ bằng $60$. Nhân tử $U$ của nó có một phần tử bằng $2^{59}$, khoảng $5.8 \cdot 10^{17}$, và nghiệm tính được không có chữ số đúng nào. Một ma trận cấp 16 có các số một ở phía trên đường chéo có mọi trị riêng tại $0$. Hãy thay đổi một phần tử một lượng $10^{-16}$, và các trị riêng di chuyển tới một đường tròn bán kính $0.1$. Ma trận của phương trình Laplace trên một lưới 100 nhân 100 điểm có $10^8$ phần tử, và chỉ $49\,600$ phần tử trong số đó khác không. Cuốn sách này giải thích từng sự kiện trên. Sách đưa ra các phương pháp giải hệ tuyến tính, bài toán bình phương tối thiểu và bài toán trị riêng trong thực hành, với chứng minh về độ chính xác và chi phí của chúng. Cột mốc của sách là định lý đứng sau tốc độ của phương pháp gradient liên hợp. Với một ma trận đối xứng xác định dương có số điều kiện $\kappa$, đặt $\sigma = (\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$. Sau $k$ bước, sai số trong chuẩn năng lượng không quá $2\sigma^k$ lần sai số ban đầu, và các đa thức Chebyshev cho cận tốt nhất chính xác thuộc loại này. @fig:c3-chapter-graph cho thấy năm phần của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:c3-chapter-graph {fig=c3-front-chapter-graph width=0.95}
Mười ba chương của cuốn sách này trong năm phần, với tên rút gọn. Mọi phần đều dùng Phần I, nên Phần I được vẽ như một dải nằm dưới các phần khác. Một mũi tên từ một phần tới một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Một phần cũng dùng mọi phần mà từ đó có một đường đi theo các mũi tên tới nó, nên Phần V dùng Phần II thông qua Phần III và IV.
:::

## Vì sao nên đọc

A1 Đại số tuyến tính đã giải hệ tuyến tính bằng phép khử, dựng phân tích QR và phân tích giá trị kỳ dị, và định nghĩa số điều kiện. A2 Đại số tuyến tính nâng cao đã chứng minh dạng Schur và các định lý của Gershgorin, Weyl và Bauer và Fike, và có một chương đầu tiên về tính toán. C1 Giải tích số đã mô hình hóa sai số làm tròn của máy tính, chứng minh rằng phép khử có chọn trụ là ổn định ngược trong thực hành, và đưa ra các phiên bản đầu tiên của các phương pháp lặp và của thuật toán QR. Cuốn sách này đưa mỗi phương pháp đó tới dạng mà nó được dùng trong thực tế. Sách chứng minh các cận sai số mà các cuốn trước chỉ dẫn ra. Sách xử lý các ma trận thưa lớn sinh ra từ phương trình vi phân, mạng lưới và dữ liệu, và xây dựng các phương pháp không gian con Krylov, những phương pháp giải được các hệ có hàng triệu ẩn. Mỗi phương pháp đi kèm một chứng minh về độ chính xác và chi phí của nó, một lần chạy với các con số thật cho thấy chứng minh hoạt động, và một chương trình mà bạn có thể chạy và thay đổi.

Cuốn sách đặt hai câu hỏi về mọi thuật toán. Sai số của đáp số tính được lớn đến đâu, và lỗi thuộc về bài toán hay thuật toán? Và một phép lặp hội tụ nhanh đến đâu, và điều gì trong ma trận quyết định tốc độ? Câu hỏi thứ nhất dẫn tới số điều kiện và phân tích sai số ngược, câu hỏi thứ hai dẫn tới các đa thức nhỏ trên phổ của ma trận.

Khi học xong cuốn sách, bạn có thể:

- tính và so sánh các chuẩn vectơ và chuẩn ma trận, tìm số điều kiện theo chuẩn và theo từng thành phần của một hệ tuyến tính, và tìm khoảng cách từ một ma trận tới ma trận suy biến gần nhất;
- chứng minh các cận sai số cho tích vô hướng, tích ma trận và hệ tam giác, và tính sai số ngược theo chuẩn và theo từng thành phần của một nghiệm tính được;
- chọn một chiến lược chọn trụ cho các phân tích LU, LDLᵀ và Cholesky, giải thích hệ số tăng trưởng, ước lượng một số điều kiện với chi phí thấp, và tinh chỉnh một nghiệm bằng độ chính xác hỗn hợp;
- chứng minh rằng QR Householder là ổn định ngược, giải thích vì sao quá trình Gram-Schmidt cổ điển mất tính trực giao, và giải các bài toán bình phương tối thiểu có điều kiện xấu hoặc thiếu hạng;
- tính phân tích giá trị kỳ dị bằng phương pháp của Golub, Kahan và Reinsch, và dùng SVD cắt cụt, chỉnh hóa Tikhonov và bình phương tối thiểu toàn phần;
- chặn sự thay đổi của trị riêng, vectơ riêng và không gian con bất biến dưới một nhiễu loạn, và vẽ giả phổ và miền giá trị số;
- chạy thuật toán QR với phép đưa về dạng Hessenberg, phép dịch kép của Francis và phép hạ bậc, và phương pháp chia để trị cho ma trận ba đường chéo đối xứng;
- lưu trữ một ma trận thưa, đọc đồ thị của nó, dự đoán phần tử lấp đầy của một nhân tử Cholesky từ cây khử, và sắp thứ tự các ẩn để giảm phần tử lấp đầy;
- chứng minh định lý Young về giảm dư liên tiếp và sự hội tụ của các phép tách chính quy của M-ma trận;
- tìm một vài trị riêng của một ma trận lớn bằng quá trình Lanczos và quá trình Arnoldi, và cho biết điều gì xảy ra với chúng trong dấu phẩy động;
- giải các hệ không đối xứng bằng GMRES và các phương pháp họ hàng, và chặn tốc độ hội tụ của chúng bằng trị riêng, miền giá trị số hoặc giả phổ;
- chứng minh cận Chebyshev cho gradient liên hợp với hằng số tốt nhất của nó, và giải thích vì sao phương pháp thường nhanh hơn cận;
- chọn và phân tích một bộ tiền điều kiện: chia tỉ lệ đường chéo, phân tích không đầy đủ, SSOR, nghịch đảo xấp xỉ thưa, và bộ tiền điều kiện khối cho các hệ điểm yên ngựa.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ ba đại học đã học xong C1 Giải tích số, và do đó cả N1 Giải tích, N2 Giải tích nhiều biến, A1 Đại số tuyến tính, A2 Đại số tuyến tính nâng cao và F1 Chứng minh. Sách cũng dành cho các kỹ sư, nhà khoa học và lập trình viên gọi LAPACK, một bộ giải thưa hoặc một gói trị riêng. Họ có thể tìm hiểu chương trình tính gì, đáp số chính xác đến đâu, và vì sao đôi khi nó thất bại. C5 Phân tích dữ liệu, C6 Xử lý tín hiệu, C10 Phương trình đạo hàm riêng số và C26 Đại số tuyến tính số ngẫu nhiên bắt đầu từ cuốn sách này.

Bạn cần C1, và qua đó là N1, N2, A1, A2 và F1. Cuốn sách này dùng một số chương của chúng nhiều nhất. Từ C1, sách dùng Chương 1 về số học dấu phẩy động và tính điều kiện, Chương 4 về đa thức Chebyshev, và Chương 7 đến 9 về phương pháp trực tiếp, phương pháp lặp và trị riêng. Từ A1, sách dùng Chương 2 và 3 về phép khử và phân tích LU, và Chương 10 đến 13 về tính trực giao, bình phương tối thiểu, ma trận đối xứng và phân tích giá trị kỳ dị. Từ A2, sách dùng Chương 9 về dạng Schur, Chương 13 về chuẩn ma trận, bán kính phổ và các cận trị riêng, và Chương 14 về đại số tuyến tính số đầu tiên. Từ N2, sách dùng Chương 1 về chuẩn. Nhiều bạn đọc cũng đã đọc D1 Toán rời rạc và N3 Giải tích thực, hoặc đọc C4 Tối ưu hóa cùng lúc. Cuốn sách này không cần chúng, nhưng sách nói chỗ chúng gặp nhau. Hãy làm bài kiểm tra @sec:c3-are-you-ready trước. Bài kiểm tra mất khoảng 45 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng đến.
4. Các mục. Mỗi mục bắt đầu bằng một phép tính nhỏ mà bạn có thể theo dõi bằng tay hoặc với một chương trình ngắn: một hệ 2 nhân 2, một phép phản xạ trong mặt phẳng, một ma trận thưa của một lưới nhỏ. Sau đó mục đưa ra định nghĩa, thuật toán, định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó theo các bước có đánh số. Một hộp có tên “Lỗi hay gặp” nêu một lỗi dễ mắc.
5. Thuật toán. Mỗi thuật toán được viết bằng mã giả và thành một chương trình bằng ngôn ngữ Go. Các chương trình nằm trong thư mục `examples/C3` của mã nguồn cuốn sách. Mỗi gói có các phép thử kiểm tra chương trình với các đáp số chính xác, với nhau, và với các cận sai số của các định lý. Mọi con số trong phần chữ của một chương đều đến từ các chương trình này hoặc là chính xác và được một phép thử kiểm tra. Các chương trình chỉ dùng thư viện chuẩn của Go, nên bạn không cần gì khác để chạy chúng.
6. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
7. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau và trong phần mềm, và các sách khác.
8. Một bản tóm tắt.
9. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu và các sách kinh điển. Các bài tập có đánh dấu (Tính trên máy) yêu cầu bạn chạy một chương trình của chương, thay đổi nó, và giải thích điều bạn thấy. Mọi bài tập đều có lời giải hoặc gợi ý ở cuối chương của nó.

Sau nhiều phát biểu của cuốn sách này có một khung mang tên “Trong Lean”. Khung này cho biết tên của phát biểu trong Lean và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua nó. Mỗi chương có một bài tập bằng Lean, một chương trình máy tính kiểm tra mọi bước của một chứng minh. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6. Thư viện Lean Mathlib có chuẩn ma trận, phần bù Schur, phân tích Cholesky, định lý Gershgorin, định lý phổ, giá trị kỳ dị và đa thức Chebyshev. Mathlib không có mô hình của số học dấu phẩy động và không có các thuật toán như QR Householder, thuật toán QR hay gradient liên hợp, nên nhiều định lý về chúng chưa có chứng minh Lean.

## Cách đọc

Một thuật toán của đại số tuyến tính số có ba điều cần hiểu: nó tính gì, sai số của nó lớn đến đâu, và nó tốn bao nhiêu. Trước khi đọc một chứng minh, hãy chạy thuật toán trên ví dụ nhỏ của mục, và theo dõi các con số. Với một phép phân tích, hãy kiểm tra tích các nhân tử với ma trận. Với một phép lặp, hãy theo dõi chuẩn của phần dư từ bước này sang bước khác, và so sánh tốc độ với tốc độ mà định lý dự đoán. Sau khi đọc một chứng minh, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Sau đó hãy chạy chương trình Go, và so sánh điều nó đo được với điều định lý nói. Phần lớn các hình của cuốn sách này là đồ thị của các lần chạy thật. Một số hình cho thấy sai số và phần dư trên thang lôgarit, với cận của định lý được vẽ bên cạnh. Các đồ thị spy cho thấy các phần tử khác không của một ma trận nằm ở đâu, và các hình trong mặt phẳng cho thấy phép phản xạ, phép quay, elip và các miền chứa trị riêng. Một cận sai số thường lớn hơn nhiều so với sai số đo được. Phần chữ nói vì sao, và các bài tập yêu cầu bạn tìm các trường hợp mà cận đạt được.

## Ký hiệu

Sách viết $\operatorname{fl}(x)$ cho số dấu phẩy động gần $x$ nhất, $u$ cho đơn vị làm tròn, bằng $2^{-53}$ trong độ chính xác kép, và $\gamma_n = nu/(1 - nu)$, như trong C1. $\lVert x \rVert_p$ là chuẩn $p$ của một vectơ và $\lVert A \rVert_p$ là chuẩn toán tử của ma trận mà nó sinh ra. $\lVert A \rVert_F$ là chuẩn Frobenius, và $\lVert x \rVert_A = (x^{\mathsf{T}} A x)^{1/2}$ là chuẩn năng lượng của một ma trận đối xứng xác định dương $A$. $\kappa(A) = \lVert A \rVert \lVert A^{-1} \rVert$ là số điều kiện, như trong A1, với một chỉ số dưới cho chuẩn khi điều đó quan trọng, như $\kappa_2(A)$. $\lvert A \rvert$ là ma trận các giá trị tuyệt đối của các phần tử của $A$, và một bất đẳng thức giữa các ma trận, như $\lvert E \rvert \le \varepsilon \lvert A \rvert$, đúng với từng phần tử. $\operatorname{cond}(A) = \lVert \lvert A^{-1} \rvert \lvert A \rvert \rVert_\infty$ là số điều kiện Skeel. $\sigma_1 \ge \sigma_2 \ge \dots$ là các giá trị kỳ dị của một ma trận, và $\sigma_{\min}(A)$ là giá trị nhỏ nhất. $\Lambda(A)$ là tập các trị riêng, $\rho(A)$ là bán kính phổ, $\Lambda_\varepsilon(A)$ là giả phổ $\varepsilon$ và $W(A)$ là miền giá trị số. $\mathcal{K}_k(A, b)$ là không gian con Krylov sinh bởi $b, Ab, \dots, A^{k-1} b$, như trong A2. $H_k$ là ma trận Hessenberg của quá trình Arnoldi, $\widetilde{H}_k$ là cùng ma trận đó với thêm một hàng, và $\theta_1, \dots, \theta_k$ là các giá trị Ritz.

Một số ký hiệu có nghĩa trong cuốn sách này khác với nghĩa của chúng trong các cuốn khác của bộ sách. Trong Chương 10 và 11, $T_k$ là ma trận ba đường chéo của quá trình Lanczos. Trong Chương 9 và 12, như trong C1, $T_k$ là đa thức Chebyshev bậc $k$. Hai nghĩa không bao giờ gặp nhau trong một chương. Chữ $\sigma$ là một giá trị kỳ dị trong Chương 1 đến 5, và trong Chương 9, 12 và 13 nó là tốc độ $(\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$; mỗi chương nói rõ nghĩa nào. Vectơ là chữ thường và ma trận là chữ in hoa, và sách không viết vectơ bằng chữ đậm. Mã giả đánh chỉ số mảng từ 1, còn các chương trình Go đánh chỉ số từ 0. Mọi phép tính đều ở độ chính xác kép IEEE, trừ khi một mục nói khác. Một tham chiếu như “C1, Mục 7.3” chỉ đến một mục của C1.

## Năm phần

Phần I, Chương 1 và 2, đưa ra hai công cụ của cuốn sách. Chương 1 đo vectơ và ma trận bằng chuẩn và định nghĩa tính điều kiện của một bài toán, theo chuẩn và theo từng phần tử. Chương 2 mô hình hóa số học dấu phẩy động ở nhiều độ chính xác, định nghĩa tính ổn định ngược, và chứng minh các cận sai số của tích và của hệ tam giác, nền tảng của mọi chứng minh về tính ổn định về sau. Phần II, Chương 3 đến 5, đưa ra ba phép phân tích của ma trận đầy. Đó là LU và Cholesky với chọn trụ, QR bằng phép phản xạ và phép quay cùng với bình phương tối thiểu, và phân tích giá trị kỳ dị với các ứng dụng của nó cho bài toán hạng thấp và bài toán đặt không chỉnh. Phần III, Chương 6 và 7, nói về trị riêng. Chương 6 chặn mức di chuyển của trị riêng và không gian con bất biến khi ma trận thay đổi, và Chương 7 xây dựng thuật toán QR như nó chạy trong LAPACK. Phần IV, Chương 8 và 9, chuyển sang ma trận thưa: cách lưu trữ và đồ thị của chúng, các cách sắp thứ tự giữ cho nhân tử thưa, và các phép lặp cổ điển với lý thuyết của Young. Phần V, Chương 10 đến 13, xây dựng các phương pháp không gian con Krylov. Đó là quá trình Arnoldi và quá trình Lanczos cho trị riêng, GMRES và các phương pháp họ hàng cho hệ không đối xứng, và gradient liên hợp với cột mốc. Các bộ tiền điều kiện làm cho mọi phương pháp này chạy nhanh.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn tới một nhóm các cuốn sách sau.

- Phần cốt lõi, cho mọi bạn đọc: Chương 1 đến 4.
- Bài toán trị riêng của ma trận đầy: Chương 1, 2, 5, 6 và 7.
- Phương pháp thưa và phương pháp lặp: Chương 1, rồi Chương 8 đến 13.
- Lộ trình đến C10 Phương trình đạo hàm riêng số: Chương 1, 3, 8, 9, 12 và 13.
- Lộ trình đến C5 Phân tích dữ liệu và C26 Đại số tuyến tính số ngẫu nhiên: Chương 1, 2, 4, 5, 6 và 10.
- Cho nhà khoa học và kỹ sư: Chương 1, 3, 4, 5, 8, 11, 12 và 13, với mọi bài tập (Tính trên máy).
- Một khóa học một học kỳ: Chương 1 đến 5, 7 và 12.
