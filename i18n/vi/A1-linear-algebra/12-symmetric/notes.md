---
title: Ghi chú
source: content/A1-linear-algebra/12-symmetric/notes.md
source_hash: "afdd6c7b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ma trận đối xứng đi vào toán học qua chuyển động của các hành tinh. Vào những năm 1770, Joseph-Louis Lagrange và Pierre-Simon Laplace nghiên cứu những thay đổi chậm của các quỹ đạo, tức là các nhiễu loạn trường kỳ, bằng các hệ phương trình vi phân tuyến tính mà các hệ số tạo thành một bảng đối xứng. Nghiệm của các hệ này phụ thuộc vào các nghiệm của một phương trình đa thức, chính là đa thức đặc trưng của ta. Nếu có một nghiệm phức, một quỹ đạo có thể lớn lên không giới hạn, nên tính thực của các nghiệm là một câu hỏi về sự ổn định của hệ Mặt Trời. Laplace đưa ra một lập luận cho trường hợp các hành tinh, và Lagrange gặp cùng phương trình đó trong các dao động nhỏ của một hệ cơ học. Không ai trong hai ông có chứng minh cho một bảng đối xứng tổng quát [@hawkins1975].

Augustin-Louis Cauchy đưa ra chứng minh tổng quát đầu tiên vào năm 1829, cho một dạng toàn phương với số biến bất kỳ. Ông tìm các giá trị cực trị của dạng trên mặt cầu đơn vị bằng nhân tử Lagrange, đó chính là ý tưởng của @thm:rayleigh, và chỉ ra rằng phương trình xác định chúng chỉ có nghiệm thực. Ông cũng chứng minh rằng các trục chính vuông góc với nhau, và dùng định thức cùng các định thức con của chúng trong chứng minh. Thomas Hawkins mô tả công trình này và sự phát triển về sau của nó thành một lý thuyết ma trận [@hawkins1975]. Trước đó, Leonhard Euler và Lagrange đã tìm ra các trục chính của một vật rắn quay, ba trục vuông góc với nhau mà vật có thể quay quanh một cách êm. Các trục này là các vectơ riêng của một ma trận đối xứng cỡ $3 \times 3$, ma trận quán tính của vật.

Năm 1852, James Joseph Sylvester chứng minh luật quán tính [@sylvester1852]. Nhiều phép đổi biến biến một dạng toàn phương thành một tổng các bình phương có dấu. Luật này nói rằng mọi phép đổi biến như vậy đều cho cùng số bình phương mang dấu dương và cùng số bình phương mang dấu âm. Cả $A = Q\Lambda Q^{\mathsf T}$ lẫn $A = LDL^{\mathsf T}$ đều là những phép đổi biến như vậy. Vì thế luật này giải thích vì sao, khi phép khử không cần đổi chỗ hàng, các phần tử trụ của một ma trận đối xứng có số số dương và số số âm bằng đúng như các trị riêng của nó.

Carl Gustav Jacobi công bố phương pháp quay của mình năm 1846, để tính bằng tay các nhiễu loạn trường kỳ của các hành tinh [@jacobi1846]. Phương pháp này bị lãng quên khi lý thuyết chuyển sang các câu hỏi về sự tồn tại, và nó trở lại khoảng một thế kỷ sau cùng những máy tính điện tử đầu tiên, vốn cần các phương pháp đơn giản và ổn định. André-Louis Cholesky, một sĩ quan và nhà trắc địa người Pháp, tìm ra phân tích của mình vào khoảng năm 1910 cho các bài toán bình phương tối thiểu trong việc lập bản đồ. Ông mất trong Chiến tranh thế giới thứ nhất năm 1918, và một sĩ quan đồng nghiệp, Ernest Benoit, công bố phương pháp này năm 1924 [@benoit1924]. Tên gọi định lý phổ xuất phát từ David Hilbert, người nói về phổ của một phương trình tích phân trong những năm đầu thế kỷ hai mươi. Về sau, các vạch phổ của nguyên tử hóa ra là trị riêng của các toán tử đối xứng trong cơ học lượng tử.

## Đi tiếp từ đây

Chương 13 áp dụng định lý phổ cho các ma trận đối xứng $A^{\mathsf T}A$ và $AA^{\mathsf T}$ của một ma trận $A$ bất kỳ, vuông hay không vuông. Theo @exr:sym-ata, các trị riêng của chúng không âm, và căn bậc hai của các trị riêng này là các giá trị kỳ dị của $A$. Kết quả là phân tích giá trị kỳ dị, tức là phân tích $A = U\Sigma V^{\mathsf T}$ với hai ma trận trực giao. Chương 14 áp dụng định lý phổ cho ma trận hiệp phương sai của một bảng dữ liệu: các vectơ riêng của nó là các thành phần chính, những phương vuông góc với nhau mà theo đó dữ liệu phân tán nhiều nhất.

Trong giải tích nhiều biến, ma trận các đạo hàm cấp hai tại một điểm tới hạn là ma trận đối xứng, và tính xác định của nó quyết định điểm đó là cực tiểu, cực đại hay điểm yên ngựa, như trong @exr:sym-hessian. Trong tối ưu hóa, một hàm số có ma trận đạo hàm cấp hai xác định dương ở mọi nơi thì có nhiều nhất một cực tiểu. Phương pháp giảm nhanh nhất của @fig:energy-bowl trở nên chậm khi tỉ số giữa trị riêng lớn nhất và trị riêng nhỏ nhất lớn. Chương 13 đo tỉ số này dưới tên số điều kiện. Chương cuối của tập A2 trình bày thuật toán QR và phương pháp Lanczos, các phương pháp tính trị riêng của những ma trận đối xứng lớn. Trong vật lý, năng lượng $\mathbf{x}^{\mathsf T}A\mathbf{x}$ là năng lượng của một hệ lò xo, và các vectơ riêng là các dạng dao động riêng của hệ.

## Sách khác

[@axler2024, Chapter 7] chứng minh định lý phổ cho các toán tử trên không gian tích trong, thực và phức, và trình bày các toán tử dương và căn bậc hai. [@strang2023, Chapter 6] đưa ra năm tiêu chuẩn cho ma trận xác định dương với nhiều ví dụ và hình vẽ cái bát năng lượng. [@hornjohnson2013, Chapters 4 and 7] trình bày các đặc trưng biến phân của trị riêng, trong đó có định lý Courant-Fischer của @exr:sym-courant-fischer, và một chương dài về ma trận xác định dương. [@trefethenbau1997, Lectures 24 to 31] giải thích cách máy tính tìm trị riêng của ma trận đối xứng, và [@golubvanloan2013, Chapter 8] trình bày phương pháp Jacobi cùng các dạng hiện đại của nó.
