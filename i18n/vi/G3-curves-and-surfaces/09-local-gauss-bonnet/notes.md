---
title: Ghi chú
source: content/G3-curves-and-surfaces/09-local-gauss-bonnet/notes.md
source_hash: "fbae6a64"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1629 Girard phát biểu rằng tỉ số giữa diện tích của một tam giác cầu và bán cầu bằng tỉ số giữa phần vượt của tổng các góc của nó so với hai góc vuông và bốn góc vuông [@girard1629]. Cuốn G2 chứng minh định lý của ông bằng các múi cầu, như @thm:lgb-girard. Vào những năm 1780 các đài thiên văn Paris và Greenwich được nối với nhau bằng một chuỗi tam giác. Trong cuộc đo đạc này Legendre nhận thấy rằng một tam giác cầu nhỏ có thể giải như một tam giác phẳng có cùng các cạnh, nếu lấy đi một phần ba số dư từ mỗi góc. Đây là @thm:lgb-legendre.

Gauss đưa ra định lý cho một mặt trong Mục 20 của cuốn Disquisitiones năm 1827 [@gauss1827]. Trong một tam giác tạo bởi các đường ngắn nhất, phần vượt của tổng các góc so với hai góc vuông bằng độ cong toàn phần của tam giác, tức diện tích có dấu của ảnh của nó trên mặt cầu phụ. Chứng minh của ông dùng tọa độ cực trắc địa quanh một đỉnh, và công thức cho sự thay đổi của góc dọc theo một đường trắc địa trong các tọa độ này. Trong Mục 26 đến 29 ông so sánh một tam giác trắc địa nhỏ với tam giác phẳng có cùng các cạnh, và mở rộng quy tắc của Legendre cho mọi mặt. Ông áp dụng nó cho tam giác Brocken, Hohehagen và Inselsberg từ cuộc đo đạc Hanover của ông. Số dư của nó vào khoảng 15 giây cung (@exr:lgb-gauss1827).

Bonnet mở rộng định lý cho các miền được bao bởi những đường cong bất kỳ trong công trình năm 1848 của ông [@bonnet1848]. Ông đặt tên độ cong trắc địa cho độ cong của hình chiếu của một đường cong lên mặt phẳng tiếp xúc. Cho một phần của mặt có hình học của một đĩa và một biên không có góc, ông tìm ra một tổng đơn giản. Tích phân của độ cong trắc địa dọc theo biên cộng với độ cong toàn phần bằng $2\pi$ (@exr:lgb-bonnet1848). Dạng của @thm:lgb-gauss-bonnet với các góc ngoài, và chứng minh bằng một hệ khung và định lý Green, là của các sách hiện đại. Sự quay của tiếp tuyến trong một bản đồ dùng định lý quay tiếp tuyến, mà Hopf chứng minh năm 1935 [@hopf1935].

Năm 1851 Foucault cho thấy sự quay của Trái Đất bằng một con lắc ở Paris [@foucault1851]. Đầu tiên ông dùng một sợi dây dài $2$ m trong tầng hầm của mình, rồi một sợi dây dài $11$ m ở Đài thiên văn, và vào tháng Ba năm 1851 một sợi dây dài $67$ m dưới mái vòm của điện Panthéon. Trong ghi chú gửi Viện Hàn lâm, ông cho tốc độ quay tại vĩ độ $v_0$ bằng tốc độ quay của Trái Đất nhân với $\sin v_0$ (@exr:lgb-foucault1851). Ở đây tốc độ này suy ra từ phép chuyển song song dọc theo một vĩ tuyến (@prop:lgb-foucault). Vật lý của con lắc, với lực Coriolis trong hệ quy chiếu của Trái Đất, không có trong cuốn này.

## Đi tiếp từ đây

Chương 10 cắt một mặt compact thành các miền đơn và cộng định lý địa phương trên các mảnh. Các góc tại các đỉnh và các tích phân trên biên gộp lại thành $2\pi$ nhân đặc trưng Euler, và kết quả là định lý Gauss-Bonnet toàn cục $\iint_S K\,dA = 2\pi\chi(S)$. @exr:lgb-annulus là bước đầu tiên: định lý cho một đới có $0$ thay cho $2\pi$. Chương 12 dùng @thm:lgb-angle-sum cho các tam giác của mặt phẳng hyperbolic, nơi diện tích bằng $\pi$ trừ tổng các góc.

Trong cuốn G8 hệ khung của @sec:lgb-angles trở thành một hệ khung trực chuẩn trên một mặt Riemann, và $a\,du + b\,dv$ trở thành dạng liên thông của nó. Đạo hàm ngoài của nó bằng $-K$ nhân dạng diện tích, và đây là bước của chứng minh dùng định lý Green. @thm:lgb-holonomy và @prop:lgb-small-loop là trường hợp hai chiều của sự kiện rằng độ cong của một liên thông là holonomy của nó trên một đơn vị diện tích. Chứng minh nội tại của Chern cho định lý trong mọi số chiều chẵn, định lý Chern-Gauss-Bonnet, nằm trong cuốn G11.

## Sách khác

[@docarmo2016, Section 4-5] chứng minh định lý địa phương với một tham số hóa trực giao và định lý Green, và suy ra tổng các góc của tam giác trắc địa, holonomy quanh một miền đơn và định lý toàn cục. Section 4-4 của sách có giá trị đại số của đạo hàm hiệp biến và góc giữa hai trường. [@pressley2010, Chapter 13] chứng minh định lý cho các đường cong đóng đơn và cho các đa giác cong, và có một mục về holonomy và độ cong Gauss. Mathlib có góc không định hướng của ba điểm trong một không gian afin Euclid là `EuclideanGeometry.angle` và tổng các góc của một tam giác là `EuclideanGeometry.angle_add_angle_add_angle_eq_pi` [@mathlib2026]. Nó không có định lý Green ở dạng mà chứng minh cần, và không có độ cong trắc địa hay độ cong Gauss của một mặt trong $\mathbb{R}^3$.
