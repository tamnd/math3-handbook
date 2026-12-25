---
title: "Giải tích Fourier trên các nhóm abel hữu hạn và biến đổi Fourier nhanh"
source: content/N8-fourier-analysis/09-finite-abelian-groups/index.md
source_hash: "16764717"
translator: agent
reviewed_by: ""
---

Những sóng nào sống trên một mặt đồng hồ có tám giờ? Một sóng gán cho mỗi giờ một số phức có môđun $1$, và nó biến phép cộng các giờ thành phép nhân các số. Giá trị tại giờ $1$ quyết định mọi giá trị khác, và tám bước phải dẫn trở lại điểm xuất phát. Vậy giá trị này là một trong tám căn bậc tám của đơn vị, và mặt đồng hồ có đúng tám sóng (@fig:fagr-opening).

::: figure fig:fagr-opening {fig=n8-fagr-opening width=1.0}
Tám sóng $\chi_k(j) = e^{2\pi i jk/8}$ trên mặt đồng hồ $\mathbb{Z}/8\mathbb{Z}$. Mỗi đường tròn cho thấy các giá trị của một sóng, với các giờ $j$ ở những điểm mà chúng rơi vào, và các đoạn thẳng từ $\chi_k(j)$ đến $\chi_k(j + 1)$. Các sóng $\chi_k$ và $\chi_{8-k}$ đi qua cùng các điểm theo hai chiều ngược nhau.
:::

Mỗi hàm trên mặt đồng hồ là một tổ hợp tuyến tính của tám sóng này, và không có câu hỏi nào về sự hội tụ. Điều đó cũng đúng cho mỗi nhóm abel hữu hạn. Các nhóm $\mathbb{Z}/N\mathbb{Z}$ cho biến đổi rời rạc của âm thanh và hình ảnh. Các phần tử khả nghịch modulo $q$ cho công cụ của Dirichlet về các số nguyên tố trong cấp số cộng, và các danh sách $n$ bit cho một biến đổi chỉ dùng các dấu $1$ và $-1$. Biến đổi Fourier nhanh tính các tổng như vậy trong ít bước, và nó cũng nhân được các số dài.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm mọi đặc trưng của một nhóm abel hữu hạn được cho dưới dạng tích của các nhóm cyclic;
- khai triển một hàm trên một nhóm như vậy theo các đặc trưng của nó, và chứng minh công thức nghịch đảo, đẳng thức Plancherel và quy tắc tích chập;
- viết hàm chỉ thị của một lớp đồng dư thành một tổ hợp tuyến tính các đặc trưng Dirichlet, và nói điều này dẫn tới các số nguyên tố trong cấp số cộng như thế nào;
- chéo hóa các ma trận tuần hoàn, tính một biến đổi Walsh-Hadamard, và chặn thời gian mà một bước ngẫu nhiên cần để trộn;
- suy ra biến đổi Fourier nhanh cơ số 2, đếm số phép nhân của nó, và lập trình nó bằng đệ quy và tại chỗ;
- nhân các đa thức và các số nguyên bằng ba biến đổi.

## Kiến thức cần có

Từ A2, bạn cần biến đổi Fourier rời rạc (@def:cip-dft, @prop:cip-dft-unitary). Từ S23, bạn cần các căn của đơn vị (@def:uni-root-of-unity) và các tổng lũy thừa của chúng (@prop:uni-power-sums). Từ F1, bạn cần các lớp đồng dư (@def:residue-class), nghịch đảo modulo $n$ (@prop:inverse-mod-n), hàm Euler $\varphi$ (@def:euler-phi) và định lý phần dư Trung Hoa (@thm:chinese-remainder). Vài từ về nhóm mà chương này dùng được giải thích trong Mục 9.2. Các Chương 1 và 3 là khuôn mẫu cho các công thức trên đường tròn, nhưng không chứng minh nào ở đây phụ thuộc vào chúng.
