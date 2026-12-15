---
title: Ghi chú
source: content/F2-logic/06-first-order-deduction/notes.md
source_hash: "942ceb32"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo năm 1935 của G. Gentzen đưa ra các quy tắc suy diễn tự nhiên cho các lượng từ cùng với các quy tắc cho các phép nối của Chương 3 [@gentzen1935]. Từ *Eigenvariable* là của ông: nó gọi tên biến tự do của một bước ${\forall}\mathrm{I}$ hoặc ${\exists}\mathrm{E}$, biến thuộc về riêng bước đó. Trong hệ tính toán của ông, các biến tự do và các biến ràng buộc được viết bằng các chữ cái khác nhau, và @exr:fnd-gentzen so sánh điều này với các quy tắc của chương này.

## Đi tiếp từ đây

Chương 7 chứng minh chiều ngược lại của @thm:fnd-soundness: mỗi hệ quả $\Gamma \models \varphi$ đều có một phép suy dẫn. Chứng minh dựng một cấu trúc từ các hạng thức đóng của một lý thuyết phi mâu thuẫn. Nó dùng các quy tắc cho đẳng thức của @sec:fnd-equality để làm cho thương của các hạng thức theo các đẳng thức chứng minh được là định nghĩa tốt, và các quy tắc cho $\exists$ để thêm các nhân chứng. Chương 8 rút ra các hệ quả cho kích thước của các mô hình, và Chương 9 dùng các lý thuyết và các mô hình của chúng để nghiên cứu các tập định nghĩa được. Chương 10 và Chương 11 làm việc trong một lý thuyết, số học Peano, nơi các phép suy dẫn trở thành các số mà lý thuyết có thể nói tới. Cuốn F13, Lý thuyết chứng minh, nghiên cứu dạng của các phép suy dẫn, như tính chất công thức con của @exr:fnd-gentzen.

## Sách khác

D. van Dalen, *Logic and Structure* [@vandalen2013], trình bày suy diễn tự nhiên cho logic bậc nhất ở dạng cây như chương này, và bàn về logic trực giác và các mô hình Kripke của nó, thứ mà @exr:fnd-drinker-intuitionistic dùng tới. H. Enderton, *A Mathematical Introduction to Logic* [@enderton2001], và H.-D. Ebbinghaus, J. Flum và W. Thomas, *Mathematical Logic* [@ebbinghaus2021], dùng các hệ tính toán khác: một hệ Hilbert trong cuốn thứ nhất, như trong @exr:fnd-hilbert, và một phép tính sequent trong cuốn thứ hai. Các định lý đúng đắn và đầy đủ của chúng giống như trong cuốn sách này, nên mỗi hệ tính toán đó suy dẫn ra cùng các hệ quả.
