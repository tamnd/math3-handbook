---
title: "Còn lại gì khi d² = 0"
source: content/A10-homological-algebra/01-chain-complexes/01-chcx-opening.md
source_hash: "e1fc13ad"
translator: agent
reviewed_by: ""
---

## Đạo hàm

Cho $k$ là một trường, và viết $k[x]\,dx$ cho một bản sao thứ hai của không gian $k[x]$, với các phần tử được viết là $g\,dx$. Đạo hàm là ánh xạ tuyến tính
$$ d\colon k[x] \to k[x]\,dx, \qquad d(x^n) = n\,x^{n-1}\,dx . $$ {#eq:chcx-derivative}
Hai không gian đo xem $d$ còn cách một đẳng cấu bao xa: hạt nhân $H^0$, và đối hạt nhân $H^1$. Ánh xạ $d$ gửi mỗi đơn thức đến một bội của một đơn thức, và các đơn thức khác nhau đi đến bội của các đơn thức khác nhau. Vậy $H^0$ có cơ sở gồm các $x^n$ với $n = 0$ trong $k$, và $H^1$ có cơ sở gồm các lớp của $x^{n-1}\,dx$ với $n \geq 1$ và $n = 0$ trong $k$.

Trên $\mathbb{Q}$ chỉ $n = 0$ là $0$. Vậy $H^0 = \mathbb{Q}$ và $H^1 = 0$: từ hai không gian vô hạn chiều, chỉ còn lại một đường thẳng. Trên $\mathbb{F}_3$ không gian $H^0$ có cơ sở $1, x^3, x^6, \dots$ và $H^1$ có cơ sở $x^2\,dx, x^5\,dx, x^8\,dx, \dots$. Các phần tử khác không của $H^1$ đến từ các dạng $g\,dx$ không có nguyên hàm. Hai câu trả lời thuộc về cùng một công thức, nên đối đồng điều nhìn thấy đặc số của trường.

## Một tam giác và một bảng toàn số không

A6 tính một ví dụ thứ hai (@prop:exsq-circle-homology). Tam giác đặc có ba đỉnh, ba cạnh và một mặt, và phức $0 \to \mathbb{Z} \to \mathbb{Z}^3 \to \mathbb{Z}^3 \to 0$ của nó có một cơ sở gồm bảy phần tử. Đồng điều của nó là $\mathbb{Z}$ ở bậc $0$ và $0$ ở các bậc $1$ và $2$. Đó là đồng điều của một điểm duy nhất.

Ví dụ thứ ba không còn lại gì cả. Trong dãy vô tận
$$ \cdots \to \mathbb{Z}/4 \xrightarrow{\ 2\ } \mathbb{Z}/4 \xrightarrow{\ 2\ } \mathbb{Z}/4 \to \cdots $$ {#eq:chcx-periodic}
hạt nhân của mỗi ánh xạ là $\{0, 2\}$, và ảnh của mỗi ánh xạ là $\{0, 2\}$. Vậy mọi thương của một hạt nhân theo một ảnh đều là $0$, giống như với dãy các nhóm không. Bây giờ ta áp dụng hàm tử $- \otimes \mathbb{Z}/2$. Mỗi nhóm trở thành $\mathbb{Z}/2$, và mỗi ánh xạ trở thành phép nhân với $2$ trên $\mathbb{Z}/2$, tức là $0$. Thương bây giờ là $\mathbb{Z}/2$ ở mọi bậc. Hàm tử đã nhìn thấy một điều mà phép tính đầu tiên không cho thấy.

## Hai câu hỏi

Các ví dụ này dẫn dắt cả chương.

1. Khi nào hai phức có cùng đối đồng điều vì một lý do mà mọi hàm tử cộng tính đều giữ? @sec:chcx-homotopy trả lời câu hỏi này bằng đồng luân. Đạo hàm trên $\mathbb{Q}$ và tam giác thuộc loại này.
2. Ta gọi một cấu xạ là gì khi nó là một đẳng cấu trên đối đồng điều, mà không cho thêm thông tin nào? @sec:chcx-quasi-isomorphisms trả lời câu hỏi này. Cấu xạ từ @eq:chcx-periodic đến không thuộc loại này, và nó không thuộc loại thứ nhất.

Các chương sau thay một môđun bằng một phức có các số hạng tốt hơn, rồi áp dụng một hàm tử. Khái niệm thứ nhất cho thấy câu trả lời không phụ thuộc vào cách chọn. Khái niệm thứ hai là lý do khiến câu trả lời mang thông tin.

::: check chk:chcx-opening
1. Cho $k = \mathbb{F}_2$. Hãy viết các cơ sở của $H^0$ và $H^1$ cho đạo hàm.
2. Thay $\mathbb{Z}/4$ và ánh xạ $2$ trong @eq:chcx-periodic bằng $\mathbb{Z}/8$ và ánh xạ $4$. Hạt nhân của một ánh xạ modulo ảnh của ánh xạ ngay trước là gì?
:::
