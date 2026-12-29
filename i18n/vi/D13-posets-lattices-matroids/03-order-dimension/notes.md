---
title: "Ghi chú"
source: content/D13-posets-lattices-matroids/03-order-dimension/notes.md
source_hash: "c5c58c8d"
translator: agent
reviewed_by: ""
---

## Lịch sử

B. Dushnik và E. W. Miller định nghĩa số chiều của một tập sắp thứ tự năm 1941, là số nhỏ nhất các mở rộng tuyến tính có giao bằng thứ tự [@dushnikmiller1941]. W. T. Trotter [@trotter1975] cho biết O. Ore đã định nghĩa nó theo một cách tương đương, là số $k$ nhỏ nhất sao cho tập sắp thứ tự đẳng cấu với một tập sắp thứ tự con của $\mathbb{R}^k$; đây là @prop:odm-embedding. Trotter và J. I. Moore [@trottermoore1977] gọi sự tồn tại của một thứ tự bù là một đặc trưng được biết rộng rãi của các tập sắp thứ tự có số chiều nhiều nhất là $2$, và dẫn chiếu đến Dushnik và Miller. Thứ tự bù này chính là thứ tự liên hợp của @thm:odm-two.

Bài báo năm 1975 của Trotter liệt kê các cận $\dim P \le 1 + \dim (P - x)$, $\dim P \le 2 + \dim (P \setminus C)$ với một xích $C$, $\dim P \le w(P)$ và $\dim P \le \lfloor n/2 \rfloor$. Bài báo ghi các cận này là của T. Hiraguchi (1955) và của K. P. Bogart [@bogart1973], và đặt tên “định lý Hiraguchi” cho cận cuối cùng. Cùng bài báo đó chứng minh $\dim P \le \lvert P \setminus A \rvert$ với một phản xích $A$ mà $\lvert P \setminus A \rvert \ge 2$, và suy ra định lý Hiraguchi từ kết quả này và cận theo độ rộng, như @sec:odm-hiraguchi làm. Một chú thích nói rằng Bogart đã gợi ý dùng phần bù của phản xích lớn nhất, và R. Kimble đã tìm ra kết quả này một cách độc lập. Chứng minh của @lem:odm-antichain trong chương này, với một danh sách của phản xích và danh sách đảo ngược của nó, được viết riêng cho cuốn sách này.

P. C. Fishburn chứng minh @thm:odm-fishburn năm 1970 [@fishburn1970]; cuốn sách của M. Keller và W. T. Trotter nêu kết quả này với tên “định lý Fishburn” [@kellertrotter2017, Theorem 6.29]. Năm 1977, Trotter và Moore chỉ ra rằng một tập sắp thứ tự có biểu đồ Hasse là một cây theo nghĩa của đồ thị thì có số chiều nhiều nhất là $3$ [@trottermoore1977]. M. Yannakakis chứng minh năm 1982 rằng phép thử $\dim P \le 3$ là NP-đầy đủ [@yannakakis1982], và W. Schnyder đặc trưng các đồ thị phẳng bằng số chiều của tập sắp thứ tự liên thuộc của chúng năm 1989 [@schnyder1989]. D. Kelly và I. Rival phát biểu rằng một dàn hữu hạn là phẳng khi và chỉ khi số chiều của nó nhiều nhất là $2$, và ghi kết quả này là của K. A. Baker, P. C. Fishburn và F. S. Roberts [@kellyrival1975; @bakerfishburnroberts1972].

## Đi tiếp từ đây

Chương 4 chuyển sang dàn, và Chương 5 dùng số chiều và cận theo độ rộng của chương này. Ngoài cuốn sách này, cuốn D20 *Mở rộng tuyến tính và số chiều của tập sắp thứ tự*, đang được lên kế hoạch, đi tiếp từ chương này. Nó bàn về số chiều của các tập sắp thứ tự phẳng và của các tập sắp thứ tự có độ rộng cây bị chặn, và về số chiều địa phương và số chiều Boole.

## Sách khác

Cuốn sách của Trotter [@trotter1992], với phụ đề “Dimension Theory”, trình bày chi tiết chủ đề của chương này. Cuốn sách của Keller và Trotter [@kellertrotter2017, Chapter 6] trình bày tập sắp thứ tự, định lý Dilworth và thứ tự khoảng ở mức của chương này, và có thể đọc miễn phí trên mạng.

Mathlib có các mở rộng tuyến tính trong kiểu `LinearExtension`, các phép nhúng thứ tự trong `OrderEmbedding` và thứ tự tích trên các hàm trong `Pi.partialOrder` [@mathlib2026]. Mathlib chưa có số chiều của tập sắp thứ tự. @exr:odm-lean-intersection chứng minh bước đầu tiên: giao của hai thứ tự tuyến tính là một thứ tự bộ phận.
