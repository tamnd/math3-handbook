---
title: "Ghi chú"
source: content/N11-elliptic-equations/03-weak-solutions/notes.md
source_hash: "4564f991"
translator: agent
reviewed_by: ""
---

## Lịch sử

Khoảng năm 1900, Hilbert cứu được nguyên lý Dirichlet bằng những lập luận dài về các dãy cực tiểu hóa [@hilbert1900; @hilbert1904b]. Các chứng minh trở nên ngắn khi không gian được thay đổi. Trong một không gian đầy đủ gồm các hàm có đạo hàm yếu, cực tiểu tồn tại theo một định lý về các không gian Hilbert, và câu hỏi về tính trơn trở thành một câu hỏi riêng.

Với các phương trình không có năng lượng thì cần một công cụ mới. Năm 1953, Gårding chứng minh rằng dạng của một toán tử eliptic cấp chẵn bất kỳ là cưỡng bức nếu cộng thêm một bội của $\lVert u \rVert^2$ [@garding1953]. Với cấp $2$ ở dạng divergence, đây là @lem:ewk-energy ngắn gọn. Với các cấp cao hơn, chứng minh dùng biến đổi Fourier và tính liên tục của các hệ số ở các số hạng cấp cao nhất. Một năm sau, Lax và Milgram chứng minh định lý của họ trong một bài báo về các phương trình parabolic [@laxmilgram1954]. Định lý này mở rộng định lý của Riesz và Fréchet cho các dạng không đối xứng.

Kirchhoff tìm ra các điều kiện đúng ở mép tự do của một tấm vào năm 1850 [@kirchhoff1850]. Ông rút ra chúng từ năng lượng, dưới dạng các điều kiện biên tự nhiên. Trước ông, người ta còn tranh cãi về số điều kiện.

Năm 1943, trong những trang cuối của một bài giảng về các bài toán biến phân, Courant đề nghị tính toán với các hàm tuyến tính trên các tam giác [@courant1943]. Ví dụ của ông là sự xoắn của một trục rỗng. Các kỹ sư tìm ra lại phương pháp này trong thập niên 1950 cho các kết cấu máy bay, và Clough gọi nó là phương pháp phần tử hữu hạn vào năm 1960 [@clough1960]. Ước lượng trong phần 1 của @thm:ewk-fem là của Céa [@cea1964].

## Đi tiếp từ đây

Vấn đề tồn tại đã được giải quyết xong ở đây, và phần còn lại của cuốn sách nói về các nghiệm. Chương 4 cho thấy $u \in H^2$ nếu $A$ là Lipschitz và $f \in L^2$. Chương 5 chứng minh các nguyên lý cực đại, và cùng với chúng là tính duy nhất với $c \ge 0$ và $b$ bị chặn bất kỳ. Chương 8 nghiên cứu các số ngoại lệ của @cor:ewk-spectrum. Chương 9 cho thấy các nghiệm yếu với hệ số đo được và bị chặn là liên tục Hölder. Ở đó, @prop:ewk-stability được dùng để chuyển từ các hệ số trơn sang các hệ số đo được.

Phần tử hữu hạn trở lại trong các cuốn sách về toán học tính toán. Giới hạn của các lớp mỏng trong @prop:ewk-harmonic-mean là trường hợp đầu tiên của thuần nhất hóa, lý thuyết về các vật liệu có cấu trúc mịn.

## Sách khác

[@evans2010, Sections 6.1 and 6.2] có các ước lượng năng lượng, định lý Lax-Milgram và định lý luân phiên Fredholm theo gần như cùng thứ tự. [@gilbargtrudinger2001, Sections 8.1 and 8.2] cho phép nhiều số hạng cấp một hơn, và chứng minh tính duy nhất bằng một nguyên lý cực đại cho các nghiệm yếu. [@brezis2011, Sections 8.4 and 9.5] cho nhiều ví dụ về các điều kiện biên, trước hết với một biến.

Mathlib có định lý Lax-Milgram dưới tên `IsCoercive.continuousLinearEquivOfBilin` [@mathlib2026]. Vào lúc viết sách, chúng tôi không tìm thấy nghiệm yếu trên các tập mở ở đó, vì chưa có không gian $H_0^1(U)$. Các bước trừu tượng, chẳng hạn tính duy nhất suy ra từ một dạng cưỡng bức, có thể được phát biểu và chứng minh ngay bây giờ, và lời giải của @exr:ewk-lean-energy làm điều đó.
