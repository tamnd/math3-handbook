---
title: Phương pháp ký hiệu cho các cấu trúc không gán nhãn
source: content/D2-combinatorics/07-symbolic-method/index.md
source_hash: "8e4df97f"
translator: agent
reviewed_by: ""
---

D1 đã tìm ra phương trình $C(x) = 1 + x C(x)^2$ của các số Catalan bằng cách cắt một cây nhị phân tại gốc của nó. Nhát cắt là một hình vẽ trước khi là một phương trình: một cây nhị phân hoặc rỗng, hoặc là một gốc cùng một cặp cây nhị phân. Chương này biến những hình vẽ như vậy thành một phương pháp. Mỗi cách dựng các đối tượng từ những đối tượng nhỏ hơn, như một lựa chọn, một cặp, một dãy hay một đa tập, trở thành một phép toán trên các hàm sinh, và @fig:smb-opening liệt kê chúng.

::: figure fig:smb-opening {fig=d2-smb-opening width=1.0}
Từ điển của phương pháp ký hiệu. Mỗi hàng nêu tên một phép dựng, vẽ một ví dụ nhỏ của nó với các phần nằm trong các hộp tô màu, và cho phép toán trên các hàm sinh mà nó trở thành.
:::

Với từ điển này, một mô tả bằng lời của một lớp đối tượng cho ra hàm sinh mà không cần tính toán. Các hợp thành của một số nguyên, các phân hoạch, các vòng cổ, các đường Motzkin và Schröder và các loại cây đều ra được trong vài dòng mỗi loại. Một biến thứ hai ghi lại một tham số, như số phần hay số lá, và các đạo hàm theo biến đó cho trung bình và phương sai. Chương kết thúc bằng các cây có gốc mà Cayley đã đếm năm 1857, trong đó các con của một đỉnh không có thứ tự và cần đến phép dựng đa tập.

## Mục tiêu

Học xong chương này, bạn có thể:

- mô tả một lớp đối tượng bằng các phép dựng tổng, tích, dãy, đa tập, tập và vòng, và viết hàm sinh của nó;
- đếm các hợp thành, các từ và các phân hoạch có hạn chế trên các phần bằng các phép dựng dãy và đa tập;
- tính các hệ số của một phép dựng đa tập bằng hàm mũ Pólya và hệ thức truy hồi của nó;
- viết phương trình của một lớp đệ quy, như các đường Motzkin và Schröder và các cây phẳng, và lấy các hệ số đầu của nó;
- ghi lại một tham số trong một hàm sinh hai biến và tìm trung bình và phương sai của nó;
- đếm các cây có gốc không gán nhãn, và các cây tự do bằng công thức Otter.

## Kiến thức cần có

Từ D1 bạn cần [[formal-power-series|chuỗi lũy thừa hình thức]] cùng với tích, nghịch đảo và đạo hàm, [[ordinary-generating-function|hàm sinh]], [[catalan-number|các số Catalan]] và [[integer-partition|các phân hoạch số nguyên]] (Chương 7), và [[rooted-tree|cây có gốc]] (Chương 11). Từ Chương 1 bạn cần [[plane-tree|các cây phẳng]], [[dyck-path|các đường Dyck]] và bổ đề vòng. Từ F1 bạn cần [[euler-phi|hàm phi Euler]].
