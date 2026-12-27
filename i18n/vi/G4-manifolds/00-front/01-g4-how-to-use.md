---
title: Cách dùng cuốn sách này
source: content/G4-manifolds/00-front/01-g4-how-to-use.md
source_hash: "59ee69cf"
translator: agent
reviewed_by: ""
---

Bề mặt Trái Đất thì tròn, nhưng mỗi trang của một tập bản đồ là một tấm bản đồ phẳng. Ở chỗ hai trang chồng lên nhau, có một quy tắc đổi tọa độ của trang này thành tọa độ của trang kia. Một đa tạp là một không gian có một tập bản đồ như vậy. Gần mỗi điểm, nó trông giống một tập mở của $\mathbb{R}^n$, và phép tính vi tích phân làm được trong từng bản đồ. Cuốn N2 Giải tích nhiều biến làm vi tích phân trên các tập mở của $\mathbb{R}^n$, còn cuốn G1 Tôpô nghiên cứu các không gian không có tọa độ. Cuốn sách này nối hai cuốn đó lại. Nó định nghĩa vectơ tiếp xúc, trường vectơ, dòng và dạng vi phân trên một đa tạp, và chứng minh rằng chúng không phụ thuộc vào bản đồ. Cuốn sách kết thúc với định lý Stokes trên đa tạp, đối đồng điều de Rham, định lý Frobenius và những sự kiện đầu tiên về nhóm Lie. Bốn không gian trở lại trong mọi chương: mặt cầu $S^2$, mặt xuyến $T^2$, mặt phẳng xạ ảnh thực $\mathbb{R}P^2$ và nhóm quay $SO(3)$. @fig:g4-chapter-graph cho thấy mười hai chương và cách chúng phụ thuộc vào nhau.

::: figure fig:g4-chapter-graph {fig=g4-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này với tên rút gọn, được tô màu theo phần. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng trực tiếp chương thứ nhất. Hàng trên đi từ bản đồ đến không gian tiếp xúc và đến định lý hạng, còn hàng giữa thêm định lý Sard, phân thớ và tensor. Hàng dưới đi từ dạng vi phân đến định lý Stokes, đối đồng điều de Rham và định lý Frobenius.
:::

## Vì sao nên đọc

Phần lớn các không gian của toán học và vật lý hiện đại là đa tạp. Các vị trí của một vật rắn tạo thành nhóm $SO(3)$, và các vị trí của một con lắc kép tạo thành một mặt xuyến. Các trạng thái của một hệ cơ học tạo thành phân thớ đối tiếp xúc của không gian các vị trí của nó. Không gian và thời gian trong thuyết tương đối rộng tạo thành một đa tạp có số chiều 4, và các lý thuyết chuẩn của vật lý hạt được dựng trên nhóm Lie và phân thớ. Trong robot học, các tư thế của một cánh tay máy tạo thành một đa tạp, và một bộ lập kế hoạch đường đi làm việc trong các bản đồ của nó. Trong thống kê và học máy, dữ liệu thường nằm gần một đa tạp có số chiều nhỏ trong một không gian có số chiều lớn. Trong toán học, cuốn sách này là nền móng của G8 Hình học Riemann, G9 Tôpô vi phân, G12 Nhóm Lie và các cuốn về cơ học và vật lý.

Cuốn N2 chứng minh định lý Stokes cho các xích lập phương và cho các mặt trong không gian, và phát biểu bổ đề Poincaré. Cuốn G1 định nghĩa đa tạp tôpô và phân hoạch đơn vị. Cuốn sách này chứng minh định lý Stokes cho mọi đa tạp compact định hướng có biên (Chương 9), và chứng minh bổ đề Poincaré bằng một toán tử đồng luân (Chương 10). Nó cũng chứng minh các định lý của Sard và Whitney (Chương 4) và của Frobenius (Chương 11). Nó tính đối đồng điều de Rham của các mặt cầu và các mặt xuyến, và chứng minh rằng đối đồng điều này không đổi qua một vi phôi (Chương 10).

Khi học xong cuốn sách, bạn có thể:

- dựng một đa tạp trơn từ một tập bản đồ, và chứng minh rằng $S^n$, $T^n$, $\mathbb{R}P^n$, các đa tạp Grassmann, $SO(3)$ và quả cầu đóng là các đa tạp, có biên hoặc không có biên;
- tính không gian tiếp xúc và vi phân trong các bản đồ, và chuyển qua lại giữa vận tốc của đường cong, đạo hàm và tọa độ;
- dùng định lý hạng và giá trị chính quy để chứng minh rằng một tập mức như $O(n)$ hay $SO(3)$ là một đa tạp con, và phân biệt một phép nhúng với một phép dìm đơn ánh;
- dán các đối tượng địa phương bằng phân hoạch đơn vị, chứng minh định lý Sard và nhúng một đa tạp compact có số chiều $n$ vào $\mathbb{R}^{2n+1}$;
- tìm dòng của một trường vectơ, tính móc Lie và đạo hàm Lie, và dùng chúng để kiểm tra xem hai dòng có giao hoán hay không;
- làm việc với phân thớ vectơ, phân thớ tiếp xúc và phân thớ pháp, và mêtric Riemann;
- tính toán với dạng vi phân trên đa tạp: tích ngoài, kéo lùi, đạo hàm ngoài, phép co và công thức Cartan;
- xác định một đa tạp có định hướng được hay không, tích phân một dạng trên một đa tạp định hướng, và chứng minh và dùng định lý Stokes;
- tính đối đồng điều de Rham của các mặt cầu, các mặt xuyến và $\mathbb{R}P^n$, và dùng bậc của một ánh xạ;
- dùng định lý Frobenius để xác định một trường mặt phẳng có đa tạp tích phân hay không;
- tính đại số Lie và ánh xạ mũ của một nhóm ma trận, và chứng minh rằng $SU(2)$ là một phủ kép của $SO(3)$.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ ba đại học đã học xong G1 Tôpô, A2 Đại số tuyến tính nâng cao và N2 Giải tích nhiều biến. Nó cũng dành cho người lớn tự học muốn nắm ngôn ngữ của hình học và vật lý hiện đại. Bạn có thể đọc nó cùng một nhóm bạn: các hình và các phép tính của mỗi mục rất hợp để chia sẻ và kiểm tra cùng nhau.

Từ G1, bạn cần các Chương 1 đến 7 về không gian, ánh xạ, thương, tính liên thông, tính compact, tính đếm được và phân hoạch đơn vị. Bạn cũng cần các Mục 10.1, 10.2 và 10.4 về khả mêtric hóa và không gian paracompact, và Mục 12.4 về luật mũ. Từ A2, bạn cần không gian thương và đối ngẫu (Chương 2 và 3), dạng song tuyến tính (Chương 10), tích tensor (Chương 11) và đại số ngoài (Chương 12). Từ N2, bạn cần đạo hàm toàn phần (Chương 4), các định lý hàm ngược và hàm ẩn (Chương 8), và phép đổi biến (Chương 11). Bạn cũng cần tích phân đường và định lý Green (Chương 12 và 13), các định lý của Stokes và Gauss (Chương 15) và cái nhìn đầu tiên về dạng vi phân (Chương 16). Cuốn sách này không dạy lại các chủ đề đó. Mỗi chương bắt đầu bằng một đoạn ngắn nhắc lại các kết quả mà nó dùng, kèm một tham chiếu, rồi đi tiếp.

Cuốn G3 Đường cong và mặt không bắt buộc. Nếu bạn đã đọc nó, các mục có tên “Liên kết” ở cuối một số chương là dành cho bạn. Chúng cho thấy các mặt của G3, dạng cơ bản thứ nhất và định lý Gauss-Bonnet của nó khớp vào cuốn sách này thế nào. Bạn có thể bỏ qua các mục này.

Hãy làm bài kiểm tra @sec:g4-are-you-ready trước. Bài mất khoảng 60 phút. Mỗi đáp án ghi tên mục của G1, A2 hoặc N2 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Mỗi ý tưởng mới bắt đầu bằng một ví dụ trên một trong bốn không gian thử, kèm một hình, và chỉ sau đó mới đến định nghĩa. Tiếp theo là các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng một kế hoạch gồm các bước đánh số. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Các ví dụ thất bại. Mỗi định lý đi kèm một ví dụ cho thấy vì sao cần từng giả thiết. Trong số đó có đường thẳng có hai gốc, hình số tám, đường thẳng trù mật trên mặt xuyến, dải Möbius và dạng góc trên mặt phẳng thủng.
6. Thuật toán. Mỗi chương có một mục với một chương trình viết bằng ngôn ngữ Go. Các chương trình nằm trong thư mục `examples/G4` của mã nguồn cuốn sách, cùng các phép thử kiểm tra chúng. Chúng kiểm tra các ánh xạ chuyển của một tập bản đồ, tìm hạng của một ánh xạ, đi theo dòng của một trường vectơ và tính móc Lie. Chúng cũng tính tích ngoài và đạo hàm ngoài, tích phân các dạng trên $S^2$ và $T^2$, tìm các số Betti và tính mũ của một ma trận.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú, tóm tắt và bài tập. Phần ghi chú kể lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Sau nhiều phát biểu của cuốn sách này có một khung mang tên “Trong Lean”. Khung này cho biết tên của phát biểu trong Lean và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua nó. Thư viện Lean Mathlib có đa tạp trơn, không gian tiếp xúc, nhóm Lie và đạo hàm ngoài trên các tập mở của một không gian vectơ, nên nhiều định nghĩa của cuốn sách này có một phiên bản hình thức. Mỗi chương có một bài tập bằng Lean, một chương trình máy tính kiểm tra từng bước của một chứng minh. Cuốn F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.

## Cách đọc

Hãy vẽ hình. Một đa tạp không có hình vẽ riêng của nó, nhưng mỗi không gian trong bốn không gian thử đều có. $S^2$ là mặt cầu trong không gian, $T^2$ là một hình vuông có các cạnh đối diện được dán lại, và $\mathbb{R}P^2$ là một đĩa có các điểm đối xứng tâm trên biên được dán lại. $SO(3)$ là một quả cầu bán kính $\pi$ có các điểm đối xứng tâm trên biên được dán lại. Khi một định nghĩa trừu tượng, hãy thử nó trên bốn không gian này trước. Sau đó tính đại lượng của định lý trong hai bản đồ, và kiểm tra rằng hai kết quả khớp nhau.

Nhiều phép tính của cuốn sách này làm trong tọa độ, và rất dễ sai dấu hoặc sai chỉ số. Hãy kiểm tra mỗi kết quả trên mặt cầu, nơi hai bản đồ chiếu nổi cho mỗi công thức hai lần. Các chương trình Go của cuốn sách có thể kiểm tra phần đại số, nhưng hãy làm các ví dụ đầu tiên bằng tay.

## Ký hiệu

Một đa tạp là $M$ hoặc $N$, có số chiều $n$, và một bản đồ là $(U, \varphi)$ với các tọa độ $(x^1, \dots, x^n)$. Chỉ số của tọa độ viết ở trên và chỉ số của đối vectơ viết ở dưới. Năm chương đầu không dùng quy ước lấy tổng. Nửa không gian trên đóng là $\mathbb{H}^n$.

Các ký hiệu mới như sau. Chương 2 viết $C^\infty(M)$ cho các hàm trơn trên $M$, $T_pM$ cho không gian tiếp xúc tại $p$, $dF_p$ cho vi phân của một ánh xạ $F$ tại $p$, và $\partial/\partial x^i|_p$ cho các vectơ tiếp xúc tọa độ. Nó cũng viết $TM$ cho phân thớ tiếp xúc, $T^*_pM$ và $T^*M$ cho không gian đối tiếp xúc và phân thớ đối tiếp xúc, và $dx^i|_p$ cho các đối vectơ tọa độ. Chương 5 viết $\mathfrak{X}(M)$ cho các trường vectơ, $\theta_t$ cho một dòng và $[X, Y]$ cho móc Lie. Chương 7 viết $g$ cho một mêtric Riemann và $\mathcal{L}_X$ cho đạo hàm Lie. Chương 8 viết $\Omega^k(M)$ cho các $k$-dạng, $F^*$ cho phép kéo lùi và $\iota_X$ cho phép co. Chương 9 viết $dV_g$ cho dạng thể tích của một mêtric, và $dA$ trên một mặt. Chương 10 viết $H^k_{\mathrm{dR}}(M)$ cho đối đồng điều de Rham, $b_k(M)$ cho các số Betti và $\deg F$ cho bậc của một ánh xạ. Chương 12 viết $G$ cho một nhóm Lie với phần tử đơn vị $e$, $\mathfrak{g}$ cho đại số Lie của nó và $\exp$ cho ánh xạ mũ của nó. Cuốn G3 dùng $\exp_p$ và $N$ với nghĩa khác, và ngữ cảnh giúp phân biệt chúng. Một tham chiếu như “N2, Mục 8.3” chỉ đến một mục của N2.

## Bốn phần

Phần I, các Chương 1 đến 4, dựng các đối tượng. Chương 1 định nghĩa đa tạp trơn qua các tập bản đồ của nó, và Chương 2 định nghĩa ánh xạ trơn, vectơ tiếp xúc và vi phân. Chương 3 chứng minh định lý hạng và nghiên cứu phép ngập, phép dìm, phép nhúng và đa tạp con. Chương 4 dựng hàm bướu và phân hoạch đơn vị, và chứng minh các định lý của Sard và Whitney. Phần II, các Chương 5 đến 7, đặt các trường lên một đa tạp. Chương 5 nghiên cứu trường vectơ, dòng của chúng và móc Lie. Chương 6 nghiên cứu phân thớ vectơ, và Chương 7 nghiên cứu trường tensor, mêtric Riemann và đạo hàm Lie. Phần III, các Chương 8 đến 10, lấy tích phân. Chương 8 định nghĩa dạng vi phân trên một đa tạp và đạo hàm ngoài. Chương 9 định nghĩa định hướng, tích phân các dạng và chứng minh định lý Stokes. Chương 10 dựng đối đồng điều de Rham và tính nó cho các mặt cầu, các mặt xuyến và các không gian xạ ảnh. Phần IV, các Chương 11 và 12, nghiên cứu hai loại cấu trúc. Chương 11 chứng minh định lý Frobenius về trường mặt phẳng, và Chương 12 là cái nhìn đầu tiên về nhóm Lie.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn đến một nhóm sách về sau.

- Lộ trình cốt lõi, cho một học kỳ: các Chương 1 đến 5 và 7 đến 9, và các Mục 10.1 đến 10.4.
- Lộ trình ngắn đến cột mốc: các Chương 1 và 2, các Mục 3.1 đến 3.5, 4.1 đến 4.3, 7.1 và 7.2, và các Chương 8 đến 10.
- Lộ trình nhóm Lie, hướng tới G12 Nhóm Lie và các cuốn về vật lý: các Chương 1 đến 3, 5 và 12, và Mục 7.3.
- Lộ trình hướng tới G8 Hình học Riemann: các Chương 1 đến 10, các Mục 11.1 đến 11.4 và Chương 12.
- Lộ trình tính toán: các mục của mỗi chương có chương trình Go, mỗi mục đọc sau các mục đứng trước nó trong chương, cùng các bài tập Compute.
