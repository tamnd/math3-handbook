---
title: Ghi chú
source: content/A1-linear-algebra/08-eigenvalues/notes.md
source_hash: "9c8be7b2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Trị riêng xuất phát từ cơ học, rất lâu trước khi có ma trận. Vào thế kỷ mười tám, Leonhard Euler nghiên cứu các trục mà một vật rắn quay quanh đó mà không lắc lư. Joseph-Louis Lagrange và Pierre-Simon Laplace nghiên cứu các dao động nhỏ của các hệ và những thay đổi chậm của quỹ đạo các hành tinh. Mỗi bài toán dẫn đến một phương trình mà ngày nay ta viết là $\det(\lambda I - A) = 0$ với một ma trận đối xứng $A$. Các nhà thiên văn gọi nó là phương trình thế kỷ, vì nó quyết định những thay đổi của quỹ đạo qua nhiều thế kỷ. Lagrange và Laplace cần các nghiệm của nó là số thực, vì nghiệm phức sẽ làm quỹ đạo mất ổn định, nhưng các lập luận của họ cho điều này còn có lỗ hổng [@hawkins1975].

Augustin-Louis Cauchy lấp các lỗ hổng đó vào năm 1829. Ông chứng minh rằng các nghiệm của phương trình ứng với một ma trận đối xứng là số thực, với mọi cỡ $n$. Tên gọi “phương trình đặc trưng” đến từ các bài báo sau này của ông. Ông cũng chỉ ra rằng một phép đổi biến đưa dạng toàn phương của một ma trận đối xứng về một tổng các bình phương, và đó chính là phép chéo hóa ma trận đối xứng ở Chương 12. Thomas Hawkins đã lần theo con đường mà công trình này, vốn viết bằng ngôn ngữ của định thức và dạng, trở thành lý thuyết phổ của ma trận [@hawkins1975].

Arthur Cayley viết về ma trận như những đối tượng tự thân vào năm 1858 [@cayley1858]. Trong bài viết đó, ông phát biểu rằng mỗi ma trận vuông là một nghiệm của chính đa thức đặc trưng của nó, $p_A(A) = 0$. Ông kiểm tra điều này cho các ma trận $2 \times 2$, như trong @exr:eig-cayley-hamilton, và cho các ma trận $3 \times 3$, rồi viết rằng ông không thấy cần thiết phải chứng minh nó trong trường hợp tổng quát. William Rowan Hamilton đã tìm ra một trường hợp của nó cho quaternion, nên nó được gọi là định lý Cayley-Hamilton. Các từ có tiền tố “eigen”, tiếng Đức nghĩa là “riêng”, xuất hiện cùng công trình của David Hilbert về phương trình tích phân vào khoảng năm 1904, và tiếng Anh giữ từ nửa Đức “eigenvalue” bên cạnh các tên cũ hơn là “characteristic root” và “latent root”.

Dãy Fibonacci có từ cuốn sách Liber Abaci năm 1202. Công thức @eq:eig-binet được đặt theo tên Jacques Binet, người công bố nó năm 1843, nhưng Abraham de Moivre đã biết nó từ hơn một thế kỷ trước. Phương pháp lũy thừa vừa cũ vừa tự nhiên. Richard von Mises và Hilda Pollaczek-Geiringer mô tả nó vào năm 1929 cùng với các phương pháp thực hành khác cho phương trình [@misespollaczek1929], và nó thường được gọi là phương pháp von Mises. Phép lặp nghịch đảo ra đời sau đó, vào những năm 1940. Semyon Gershgorin công bố định lý hình tròn của ông, định lý trong @exr:eig-gershgorin, vào năm 1931 [@gershgorin1931].

## Đi tiếp từ đây

Chương 9 áp dụng chương này cho ba loại hệ. Một ma trận Markov có trị riêng 1, và vectơ riêng của nó là phân phối dài hạn của một quá trình ngẫu nhiên, thứ mà phương pháp lũy thừa tìm ra cho ma trận của mạng web. Các trị riêng của ma trận Laplace của một đồ thị đếm số mảnh của đồ thị và đo mức độ gắn kết của nó. Hệ phương trình vi phân $\mathbf{u}' = A\mathbf{u}$ có các nghiệm $e^{\lambda t}\mathbf{v}$, và dấu của phần thực các trị riêng quyết định các nghiệm tăng lên hay tắt dần.

Chương 12 chứng minh rằng một ma trận đối xứng thực có các trị riêng thực và một cơ sở gồm các vectơ riêng vuông góc với nhau, đó là định lý của Cauchy. Chương 13 dùng kết quả này cho phân tích giá trị kỳ dị, qua các trị riêng của $A^{\mathsf T}A$. Tập hai về đại số tuyến tính trình bày dạng Jordan của @rem:eig-jordan, định lý Cayley-Hamilton cho mọi ma trận, và thuật toán QR, cách mà các chương trình tìm tất cả các trị riêng của một ma trận [@trefethenbau1997, Lectures 25 to 28]. Trong cơ học lượng tử, các trị riêng của một toán tử là những giá trị mà một phép đo có thể cho ra, và trong nghiên cứu dao động, chúng là bình phương của các tần số riêng.

## Sách khác

[@axler2024, Chapter 5] chứng minh rằng mỗi toán tử trên một không gian phức đều có một trị riêng mà không dùng định thức, bằng một lập luận ngắn với đa thức, và nêu các điều kiện chéo hóa bằng ngôn ngữ toán tử. [@strang2023, Chapter 6] có nhiều ví dụ về trị riêng, về lũy thừa của ma trận và về phương trình vi phân, gần với chương này và chương sau. [@hornjohnson2013, Chapter 1] tập hợp các sự kiện về trị riêng, đa thức đặc trưng và quan hệ đồng dạng ở mức cao hơn, kèm nhiều bài tập. [@trefethenbau1997, Lectures 24 to 28] giải thích cách máy tính tìm trị riêng, từ phương pháp lũy thừa đến thuật toán QR.
