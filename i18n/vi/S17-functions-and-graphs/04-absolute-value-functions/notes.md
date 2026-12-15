---
title: "Ghi chú"
source: content/S17-functions-and-graphs/04-absolute-value-functions/notes.md
source_hash: "3724324a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các vạch $|x|$ ra đời muộn hơn phần lớn các kí hiệu của đại số ở trường. Karl Weierstrass dùng chúng trong một bài viết năm 1841 về chuỗi lũy thừa. Năm 1876, ông viết rằng ông kí hiệu giá trị tuyệt đối của một đại lượng phức $x$ là $|x|$ [@miller2026fn].

Hàm phần nguyên có trước kí hiệu của nó. Gauss dùng dấu ngoặc $[x]$ cho hàm này năm 1808, trong một bài báo về lí thuyết số, còn Legendre viết $E(x)$ [@miller2026fn]. Kenneth E. Iverson đưa ra kí hiệu $\lfloor x \rfloor$ năm 1962, và ông cũng đặt ra cái tên floor function [@miller2026fn]. Nhiều sách vẫn viết $[x]$ và gọi nó là phần nguyên. Cuốn sách này viết $\lfloor x \rfloor$, vì dấu ngoặc $[\,]$ có những công dụng khác.

## Kiến thức này dẫn tới đâu

Bất đẳng thức tam giác trở lại trong S23 cho độ dài của vectơ và môđun của số phức, ở đó nó là một khẳng định về các tam giác thật trong mặt phẳng. Trong N1, nó là công cụ chính để đánh giá: hầu như mọi chứng minh về giới hạn đều dùng nó. Các bất đẳng thức như $|x - a| < \delta$ mô tả các số ở gần $a$.

Đỉnh của $|x|$ có vai trò quan trọng trong N1: đồ thị không có tiếp tuyến tại gốc tọa độ. Các hàm số cho bởi nhiều công thức và các hàm bậc thang cũng xuất hiện trong N1, trong những ví dụ đầu tiên về hàm số có bước nhảy. Hàm phần nguyên đếm các điểm nguyên và các bội số trong lí thuyết số, như trong @exr:abs-gauss. Chương 12 của cuốn sách này dùng các điểm chia của chương này để giải bất phương trình bằng bảng xét dấu.

## Sách tham khảo

Gelfand, Glagoleva và Shnol [@gelfand1990b] vẽ đồ thị của tổng các giá trị tuyệt đối theo từng khúc, như trong Mục 4. Rusczyk và Crawford [@rusczyk2008] dành cho các hàm số cho bởi nhiều công thức một vị trí riêng, với các bài toán theo phong cách thi đấu. Sách giáo khoa lớp 10 của Nhật Bản [@kodaira1996] dùng đỉnh và trục đối xứng để vẽ đồ thị, chính là các bước đặt đỉnh của một chữ V. Graham, Knuth và Patashnik [@graham1994] dành Chương 3 cho phần nguyên và phần nguyên trên, với nhiều đẳng thức thuộc loại của @exr:abs-hermite.
