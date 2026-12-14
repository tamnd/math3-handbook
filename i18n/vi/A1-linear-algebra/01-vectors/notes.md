---
title: Ghi chú
source: content/A1-linear-algebra/01-vectors/notes.md
source_hash: "c82c6ccc"
translator: agent
reviewed_by: ""
---

## Lịch sử

Vectơ ra đời muộn, sau giải tích. Năm 1843, William Rowan Hamilton tìm ra quaternion, các số có dạng $a + bi + cj + dk$, và ông gọi phần $bi + cj + dk$ là một vectơ. Năm 1844, Hermann Grassmann công bố một phép tính về các đại lượng mở rộng với số chiều bất kỳ. Phép tính đó có tổng, bội và một phép nhân gần với tích có hướng của chúng ta, nhưng trong nhiều thập kỷ ít người đọc hiểu được nó. Vào những năm 1880, Josiah Willard Gibbs ở Yale và Oliver Heaviside ở Anh lấy từ quaternion những phần mà vật lý cần. Họ biến tích vô hướng và tích có hướng thành một đại số vectơ riêng trong $\mathbb{R}^3$. Ký hiệu của chương này, với chữ in đậm, dấu chấm và dấu nhân chéo, gần với ký hiệu của họ. [@crowe1967] kể lại toàn bộ lịch sử này, kể cả cuộc tranh luận kéo dài giữa những người theo Hamilton và những người theo Gibbs.

Bất đẳng thức Cauchy-Schwarz có ba tên vì nó được tìm ra ba lần. Augustin-Louis Cauchy chứng minh nó cho các tổng trong giáo trình giải tích năm 1821 của ông. Viktor Bunyakovsky chứng minh dạng tích phân năm 1859, và Hermann Amandus Schwarz chứng minh lại dạng đó bằng một phương pháp mới năm 1888. Chứng minh dùng một tam thức bậc hai theo $t$, mà @exr:cs-discriminant yêu cầu bạn làm, bắt nguồn từ Schwarz. [@steele2004, Chapter 1] trình bày lịch sử này cùng nhiều chứng minh khác. Cũng cuốn sách đó chứng minh đồng nhất thức Lagrange của @prop:cross-orthogonal cho $n$ thành phần [@steele2004, Chapter 3]; Joseph-Louis Lagrange đã dùng nó năm 1773 trong một bài báo về hình chóp tam giác.

Heron ở Alexandria, vào thế kỷ thứ nhất, đã đưa ra công thức tính diện tích tam giác theo ba cạnh mà @exr:heron suy ra từ tích có hướng. [@heath1921] trình bày chứng minh của ông, dùng đường tròn và tam giác đồng dạng, không dùng vectơ.

## Đi tiếp từ đây

Phần còn lại của tập sách xây dựng trên hai ý tưởng của chương này. Tổ hợp tuyến tính dẫn đến hệ phương trình ở Chương 2 và ma trận ở Chương 3. Ở đó, tích của một ma trận với một vectơ là một tổ hợp tuyến tính của các cột. Bao tuyến tính và câu hỏi “vectơ này có phải là tổ hợp của các vectơ kia không?” dẫn đến không gian con, cơ sở và số chiều ở Chương 4 và 5. Tích vô hướng, độ dài và góc trở lại ở Chương 10, nơi chúng trở thành tích trong, và phép chiếu trực giao trở thành công cụ của phương pháp bình phương tối thiểu ở Chương 11. Tích hỗn tạp là định thức đầu tiên, và Chương 7 biến nó thành một thể tích trong $\mathbb{R}^n$.

Bên ngoài tập sách này, vectơ trong $\mathbb{R}^3$ biểu diễn lực, vận tốc và trường trong vật lý, và tích có hướng cho mômen lực và lực tác dụng lên một điện tích chuyển động. Vectơ có nhiều thành phần là kiểu dữ liệu chính của thống kê và học máy, nơi độ tương tự cosin của @sec:r-n được dùng để so sánh văn bản và hình ảnh.

## Sách khác

[@strang2023, Chapter 1] mở đầu theo cùng cách, với tổ hợp tuyến tính và tích vô hướng, và chú trọng ma trận hơn ngay từ trang đầu. [@hefferon2020, One.II] trình bày vectơ trong $\mathbb{R}^n$ sau hệ phương trình tuyến tính, và phần Topics của sách cho các ứng dụng kèm nhiều bài tập. [@axler2024, Chapter 1] định nghĩa $\mathbb{R}^n$ và $\mathbb{C}^n$ rồi đi ngay đến không gian vectơ trừu tượng, không có phần hình học của chương này. Hãy đọc Axler sau Chương 4 của tập sách này.
