---
title: Một ma trận gần như toàn số không
source: content/C3-numerical-linear-algebra/08-sparse-direct/01-spm-opening.md
source_hash: "d9ba7ef6"
translator: agent
reviewed_by: ""
---

Bài toán mẫu của C1 tìm $u$ trên hình vuông đơn vị với $-\Delta u = f$ ở bên trong và $u = 0$ trên biên. Lấy một lưới $k \times k$ điểm trong với bước $h = 1/(k + 1)$, dùng sai phân 5 điểm (@def:itm-discrete-laplacian), và nhân với $h^{2}$. Phương trình của điểm $(r, c)$ là

$$4 u_{r,c} - u_{r-1,c} - u_{r+1,c} - u_{r,c-1} - u_{r,c+1} = h^{2} f_{r,c},$$ {#eq:spm-five-point}

trong đó một giá trị trên biên bằng 0 và biến mất khỏi phương trình. Theo thứ tự tự nhiên, điểm $(r, c)$ là ẩn $v = (r - 1)k + c$. Ma trận $A$ có 4 trên đường chéo và $-1$ cho mỗi cặp điểm lân cận. Ta gọi nó là ma trận 5 điểm của lưới $k \times k$. Nó đối xứng và xác định dương.

Một điểm trong có 4 điểm lân cận, một điểm trên cạnh có 3 và một góc có 2. Vậy $A$ có $k^{2} + 4k(k - 1)$ phần tử khác không (@exr:spm-five-point-count). Với $k = 100$, đó là 49,600 trên tổng số $10^{8}$. Một mảng dày đặc chiếm 800 megabyte. Dạng hàng thưa nén của @sec:spm-storage, với 8 byte cho mỗi số và mỗi chỉ số, chiếm $16 \cdot 49{,}600 + 8 \cdot 10{,}001 = 873{,}608$ byte. Tích $Ax$ tốn $2 \cdot 49{,}600$ flop thay vì $2 \cdot 10^{8}$.

Cholesky dày đặc tốn khoảng $n^{3}/3 \approx 3.3 \cdot 10^{11}$ flop. Một chương trình thưa chỉ tính các phần tử khác không của $L$, và số của chúng phụ thuộc vào thứ tự của các ẩn. Với lưới $100 \times 100$, các chương trình của chương này đếm được:

| Thứ tự | Số phần tử khác không của $L$ | Flop | Mục |
| --- | --- | --- | --- |
| tự nhiên | 1,000,099 | 100,666,897 | @sec:spm-graph |
| Cuthill-McKee ngược | 681,550 | 52,009,750 | @sec:spm-rcm |
| bậc nhỏ nhất | 221,032 | 15,328,720 | @sec:spm-min-degree |
| chia cắt lồng nhau | 258,661 | 15,561,079 | @sec:spm-nested-dissection |

Tam giác dưới của $A$ có 29,800 phần tử khác không. Cả bốn thứ tự đều tốn ít hơn một phần nghìn của phép phân tích dày đặc, nhưng chúng khác nhau tới hơn sáu lần. Sự khác biệt tăng theo $k$: thứ tự tự nhiên cho $k^{3} + k - 1$ phần tử khác không (@prop:spm-band-grid), chia cắt lồng nhau cho ít hơn $8(k + 1)^{2} \log_2 (k + 1)$ (@thm:spm-nested-dissection-grid).

Vậy các câu hỏi là: những phần tử nào của $L$ khác không, làm thế nào để tính $L$ trong thời gian tỉ lệ với số phần tử khác không của nó, và thứ tự nào làm $L$ thưa?

Ví dụ: với $k = 3$, ma trận có $9 + 24 = 33$ phần tử khác không, 21 trong số đó ở tam giác dưới. Nhân tử theo thứ tự tự nhiên có 29, nên 8 phần tử là phần tử lấp đầy. @exr:spm-lean-count kiểm tra con số 33 bằng Lean.

::: check chk:spm-opening
1. Ma trận 5 điểm của lưới $1{,}000 \times 1{,}000$ có bao nhiêu phần tử khác không?
2. Dạng hàng thưa nén của nó chiếm bao nhiêu byte, với 8 byte cho mỗi số và mỗi chỉ số?
3. Vì sao tam giác dưới của $A$, kể cả đường chéo, có $(\operatorname{nnz}(A) + n)/2$ phần tử khác không?
:::
