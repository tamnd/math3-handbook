---
title: "Ghi chú"
source: content/G6-riemann-surfaces/08-algebraic-curves/notes.md
source_hash: "2eeefd8d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Riemann [@riemann1857] xuất phát từ một phương trình đại số giữa hai biến và dựng mặt của nó. Ông phân loại các phương trình theo trường các hàm của chúng. Hai phương trình thuộc cùng một lớp nếu mỗi phương trình có thể biến thành phương trình kia bằng các phép thế hữu tỉ. Năm 1882, Dedekind và Weber [@dedekindweber1882] đảo ngược thứ tự. Các ông bắt đầu từ trường, một mở rộng hữu hạn của $\mathbb{C}(x)$, định nghĩa các điểm của mặt từ trường đó, và chứng minh định lý Riemann-Roch bằng đại số. @thm:acrv-equivalence gần với quan điểm của các ông.

Max Noether [@noether1880] nghiên cứu các đường cong cho bởi các vi phân chỉnh hình. Định lý của @exr:acrv-noether mang tên ông. Năm 1949, Chow [@chow1949] chứng minh rằng các tập con giải tích đóng của một không gian xạ ảnh là đại số. Năm 1956, Serre [@serre1956] mở rộng phép so sánh này cho các bó mạch lạc và đối đồng điều của chúng.

## Đi tiếp từ đây

Chương 9 tìm mọi mặt đơn liên, và viết mỗi mặt thành một thương của một trong các mặt đó. Chương 10 dựng các đường cong modula như các thương của nửa mặt phẳng, tính giống của chúng, và chỉ ra trong một bài tập rằng $X(7)$ là đường bậc bốn Klein. Các đường cong của chương này là trường hợp đầu tiên của hình học đại số. Ở đó, $\mathbb{C}$ được thay bằng các trường khác và các đường cong được thay bằng các đa tạp có số chiều cao hơn.

Trong Mathlib [@mathlib2026], chúng tôi tìm thấy các mở rộng trường, bậc siêu việt, các đường cong eliptic cho bởi phương trình Weierstrass và luật nhóm của chúng. Chúng tôi không tìm thấy ở đó trường hàm của một mặt Riemann compact, các hệ tuyến tính trên một mặt, ánh xạ chính tắc hay công thức giống cho đường cong phẳng.

## Sách khác

Miranda [@miranda1995] trình bày các phép nhúng xạ ảnh, ánh xạ chính tắc và phương trình của các đường cong có giống nhỏ với nhiều ví dụ. Ông giả thiết ngay từ đầu rằng có đủ hàm phân hình. Griffiths và Harris [@griffithsharris1978, Chapter 2] nghiên cứu các đường cong chính tắc và chứng minh định lý Noether. Kirwan [@kirwan1992] chỉ xét các đường cong phẳng và chứng minh công thức giống khi có các điểm kỳ dị. Fulton [@fulton1969] làm việc bằng đại số trên một trường đóng đại số bất kỳ, và chứng minh công thức giống cho các đường cong có các điểm bội thông thường. Forster [@forster1981, Section 17] chứng minh phép nhúng bằng một ước có bậc ít nhất $2g + 1$ bằng đối đồng điều bó.
