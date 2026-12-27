---
title: Ghi chú
source: content/G3-curves-and-surfaces/10-global-gauss-bonnet/notes.md
source_hash: "200b8d92"
translator: agent
reviewed_by: ""
---

## Lịch sử

Kết quả cổ nhất của chương là định lý Descartes rằng các khuyết góc của một khối đa diện lồi cộng lại bằng tám góc vuông, tức $4\pi$ theo đơn vị của ta (@thm:ggb-descartes). Nó nằm trong một bản thảo ngắn về các yếu tố của khối đặc, viết khoảng năm 1630. Bản thảo bị thất lạc, và được biết đến qua một bản chép tay mà Leibniz làm ở Paris năm 1676, được tìm thấy và in ra vào thế kỷ mười chín. Sách của Federico có văn bản, một bản dịch và một bình luận [@federico1982]. Descartes cũng có hệ thức giữa số góc, số mặt và số góc phẳng mà, nếu đọc cẩn thận, cho $V - E + F = 2$. Ông không gọi tên các cạnh, và ông không phát biểu công thức ở dạng này.

Euler phát biểu công thức $V - E + F = 2$ trong một lá thư gửi Goldbach năm 1750, và ông công bố nó trong Elementa doctrinae solidorum [@euler1758]. Các cạnh là ý tưởng của riêng ông: ông gọi chúng là acies, và ông là người đầu tiên đếm chúng. Một bài báo thứ hai trong cùng tập cố gắng chứng minh công thức bằng cách cắt bỏ lần lượt từng góc của khối đa diện, và chứng minh này có lỗ hổng. Legendre đưa ra chứng minh đầy đủ đầu tiên trong Éléments de géométrie [@legendre1794]. Ông chiếu khối đa diện lên một mặt cầu từ một điểm trong và cộng diện tích của các đa giác cầu, như trong @thm:ggb-euler-polyhedra.

Năm 1827 Gauss chứng minh rằng các góc của một tam giác trắc địa cộng lại bằng $\pi$ cộng với độ cong tích phân của nó. Trong công trình năm 1848 về lý thuyết tổng quát của các mặt, Bonnet đưa ra độ cong trắc địa của một đường cong trên một mặt. Ông mở rộng định lý cho mọi miền kiểu hình tròn [@bonnet1848]. Đây là định lý địa phương của chương trước. Dạng cho một mặt compact, @thm:ggb-gauss-bonnet, cần đặc trưng Euler của một mặt, và nó xuất hiện muộn hơn trong thế kỷ đó.

Năm 1863 Möbius chỉ ra rằng mỗi mặt đóng định hướng được trong không gian có liên hệ, theo cái mà ông gọi là một quan hệ sơ cấp, với một mặt cầu có gắn quai [@mobius1863]. Các chứng minh của sự phân loại đạt chuẩn mực hiện đại dùng các phép tam giác phân, và năm 1925 Radó chứng minh rằng mỗi mặt đều có một phép tam giác phân [@rado1925].

Poincaré, trong phần thứ ba của công trình về các đường cong xác định bởi phương trình vi phân [@poincare1885], nghiên cứu các không điểm của một trường vectơ trên một mặt đóng giống $p$. Ông chứng minh rằng các điểm nút, điểm tiêu và điểm yên ngựa thỏa mãn $N + F - C = 2 - 2p$ (@exr:ggb-poincare1885). Hopf mở rộng định lý cho các đa tạp có số chiều bất kỳ [@hopf1927]: tổng các chỉ số của một trường vectơ bằng đặc trưng Euler (@exr:ggb-hopf1927). Đó là lý do @thm:ggb-poincare-hopf mang cả hai tên.

## Hướng phát triển

Cuốn G5 (Tôpô đại số) chứng minh rằng đặc trưng Euler của một mặt compact không phụ thuộc vào cấu trúc trơn, và định nghĩa nó cho mọi phức ô hữu hạn. Nó cũng chứng minh sự phân loại các mặt compact sai khác một phép đồng phôi. Cuốn G9 (Tôpô vi phân) chứng minh sự phân loại sai khác một vi phôi, như chương này phát biểu. Cuốn G8 (Hình học Riemann) chứng minh định lý Gauss-Bonnet cho các mặt compact với một mêtric Riemann bất kỳ, không chỉ cho các mặt trong $\mathbb{R}^3$, và dùng nó trong các định lý so sánh. Cuốn G11 (Các lớp đặc trưng) chứng minh định lý Chern-Gauss-Bonnet. Trên một đa tạp Riemann định hướng compact có số chiều chẵn, tích phân của một đa thức theo độ cong là một bội của đặc trưng Euler. Cuốn D1, Chương 13, chứng minh công thức Euler cho đồ thị phẳng đã vẽ, và Cuốn D3, Chương 12, dùng đặc trưng Euler của một mặt để định nghĩa giống của một đồ thị. Trong xử lý hình học, định lý rời rạc của @sec:ggb-discrete được dùng để kiểm tra rằng một lưới là đóng và để tìm giống của nó.

## Sách khác

[@docarmo2016, Section 4-5] có định lý Gauss-Bonnet địa phương và toàn cục, các miền chính quy, các phép tam giác phân và đặc trưng Euler, và chỉ số của một trường vectơ cùng định lý Poincaré. Sách phát biểu sự tồn tại của các phép tam giác phân và sự phân loại mà không chứng minh, như chương này. [@pressley2010, Chapter 13] có định lý Gauss-Bonnet cho các đường cong đóng đơn và các đa giác cong, số Euler của một mặt compact, holonomy, và các điểm kỳ dị của trường vectơ. [@richeson2008] là một lịch sử của công thức Euler từ Descartes tới tôpô hiện đại, với nhiều chứng minh. Mathlib có định lý cơ bản của đại số là `Complex.exists_root`, mà @exr:ggb-index-power chứng minh bằng các chỉ số [@mathlib2026]. Chúng tôi không tìm thấy trong đó phép tam giác phân của mặt, đặc trưng Euler của mặt, định lý Gauss-Bonnet hay định lý quả cầu lông.
