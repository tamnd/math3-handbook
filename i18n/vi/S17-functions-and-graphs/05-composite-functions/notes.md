---
title: "Ghi chú"
source: content/S17-functions-and-graphs/05-composite-functions/notes.md
source_hash: "8daff7f7"
translator: agent
reviewed_by: ""
---

## Lịch sử

Leonhard Euler lần đầu dùng ký hiệu $f(x)$ năm 1734 [@miller2026fn]. Richard Dedekind, trong một công trình năm 1888, mô tả một hàm số như một ánh xạ từ một tập hợp vào một tập hợp khác. Ở đó ông đưa ra phép lấy hợp của các ánh xạ, ánh xạ đồng nhất và các đơn ánh [@miller2026fn]. @exr:fcomp-dedekind dùng các ý tưởng của ông.

G. H. Hardy dùng tên “composite function” trong cuốn sách A Course of Pure Mathematics năm 1908 của ông, cùng với tên “function of a function”. Ông theo tên tiếng Pháp “fonction composée” [@miller2026c].

## Kiến thức này dẫn tới đâu

Chương 6 chạy một cỗ máy theo chiều ngược lại. Hàm số ngược $f^{-1}$ của một hàm số $f$ thỏa mãn $f^{-1} \circ f = \mathrm{id}$, và hàm số đồng nhất của Mục 2 là trung tâm của chương đó. Trong S18, hàm số mũ và hàm số lôgarit tạo thành một cặp như vậy. Nhiều hàm số của S18 và S24 là hàm hợp của một vài hàm số cơ bản, và S24 nghiên cứu các hàm số mới tạo từ các hàm số cũ theo cách này.

Trong N1, quy tắc dây chuyền tính hệ số góc của một hàm hợp từ hệ số góc của các cỗ máy của nó. Cách tách của Mục 4 là bước đầu tiên của mọi lần dùng quy tắc dây chuyền. Phép lặp và điểm bất động trở lại trong S20, ở đó một danh sách $x_{n + 1} = f(x_n)$ là một dãy số cho bởi hệ thức truy hồi. Phương pháp Heron trong Mục 5 là một trường hợp của phương pháp Newton trong N1.

## Sách tham khảo

Gelfand, Glagoleva và Shnol [@gelfand1990b] dựng đồ thị của các hàm số phức tạp từ đồ thị của các hàm số đơn giản, từng bước một, theo cách của Mục 4. Rusczyk và Crawford [@rusczyk2008] trình bày hàm số và hàm hợp của chúng với nhiều bài toán từ các cuộc thi, một số theo tinh thần của @exr:fcomp-cycle. Sách giáo khoa lớp 10 của Nhật Bản [@kodaira1996] dịch đồ thị của $y = ax^2$ tới một đỉnh mới. Theo ngôn ngữ của chương này, một phép dịch chuyển như vậy là một phép lấy hàm hợp với các cỗ máy bậc nhất, như trong @prop:fcomp-combined.
