---
title: "Ghi chú"
source: content/G3-curves-and-surfaces/11-minimal-surfaces/notes.md
source_hash: "9152f9ab"
translator: agent
reviewed_by: ""
---

## Lịch sử

Lagrange đặt ra bài toán về mặt có diện tích nhỏ nhất với một biên cho trước vào năm 1760, như một ví dụ cho phương pháp biến phân mới của ông. Ông dẫn ra phương trình mặt cực tiểu cho đồ thị [@lagrange1760] (@exr:msf-lagrange-source). Ông chỉ tìm được các mặt phẳng làm nghiệm. Meusnier tìm ra mặt dây xích và mặt đinh ốc vào năm 1785, và ông thấy rằng điều kiện có nghĩa là hai bán kính cong chính bằng nhau và ngược dấu [@meusnier1785] (@exr:msf-meusnier-source). Scherk tìm ra mặt của mình vào năm 1835 bằng phép tách biến của @sec:msf-examples [@scherk1835], và Catalan chứng minh vào năm 1842 rằng mặt đinh ốc là mặt kẻ cực tiểu duy nhất ngoài mặt phẳng [@catalan1842].

Enneper vào năm 1864 và Weierstrass vào năm 1866 tìm ra các công thức của @sec:msf-weierstrass, cho mọi mặt cực tiểu từ các hàm phức [@enneper1864; @weierstrass1866]. Plateau, một nhà vật lý, nghiên cứu màng xà phòng trong nhiều năm và phát biểu các định luật về hình dạng của chúng trong cuốn sách năm 1873 của ông [@plateau1873]. Bernstein chứng minh định lý của mình vào năm 1915 [@bernstein1915]. Radó và Douglas giải bài toán Plateau cho mọi đường cong vào năm 1930 và 1931 [@rado1930; @douglas1931], và Douglas nhận một trong hai Huy chương Fields đầu tiên cho công trình này vào năm 1936 (@exr:msf-douglas-source).

Bài báo năm 1964 của Osserman mở đầu lý thuyết toàn cục về các mặt cực tiểu đầy đủ [@osserman1964]. Bombieri, De Giorgi và Giusti chỉ ra vào năm 1969 rằng định lý Bernstein không đúng cho các đồ thị trên $\mathbb{R}^n$ với $n \ge 8$ [@bombieri1969]. Jorge và Meeks tìm ra vào năm 1983 công thức cho độ cong toàn phần theo tô pô [@jorge1983]. Costa tìm ra vào năm 1984 ví dụ nhúng mới đầu tiên có độ cong toàn phần hữu hạn kể từ mặt dây xích [@costa1984]. Hoffman và Meeks chứng minh rằng nó là nhúng, với sự giúp đỡ của các hình vẽ bằng máy tính [@hoffman1985] (@exr:msf-costa-source).

## Đi tiếp từ đây

Cuốn sách về phép tính biến phân tính biến phân thứ hai của diện tích và nghiên cứu các mặt cực tiểu ổn định, mà mặt dây xích giữa hai vòng tròn là ví dụ đầu tiên. Nó cũng chứng minh phần tồn tại của bài toán Plateau. Cuốn sách về giải tích phức trình bày các công thức Weierstrass-Enneper với dữ liệu chỉnh hình và phân hình, trong đó $g$ có thể có cực điểm và các mặt có thể có quai và đầu. Cuốn sách về các dòng hình học nghiên cứu dòng độ cong trung bình, dòng này di chuyển một mặt với tốc độ $H$ dọc theo pháp tuyến của nó. Theo @eq:msf-first-variation nó làm giảm diện tích nhanh nhất có thể, và các mặt cực tiểu là các điểm dừng của nó. Trong số chiều cao hơn, các đa tạp con cực tiểu của các đa tạp Riemann là các điểm tới hạn của thể tích, và chúng xuất hiện trong các chứng minh của định lý khối lượng dương và của giả thuyết Willmore.

## Sách khác

[@docarmo2016, Section 3-5] trình bày mặt cực tiểu trong tọa độ đẳng nhiệt, với mặt dây xích, mặt đinh ốc, mặt Enneper và mặt Scherk. Các bài tập của nó gồm các công thức Weierstrass-Enneper và họ liên kết. [@pressley2010, Chapter 12] chứng minh biến phân thứ nhất của diện tích, định lý về tọa độ điều hòa và tính bảo giác của ánh xạ Gauss, và đưa ra nhiều ví dụ với hình vẽ. Mathlib có hàm điều hòa trên không gian tích trong dưới tên `InnerProductSpace.HarmonicOnNhd`, và các hàm hyperbolic với `Real.cosh_sq_sub_sinh_sq` [@mathlib2026]. Nó không có độ cong trung bình của một mặt.
