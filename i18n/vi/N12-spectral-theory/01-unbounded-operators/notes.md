---
title: "Ghi chú"
source: content/N12-spectral-theory/01-unbounded-operators/notes.md
source_hash: "0d3d7d07"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hellinger và Toeplitz nghiên cứu các ma trận vô hạn vào năm 1910 và chứng minh rằng một ma trận đối xứng xác định một dạng song tuyến tính trên toàn bộ $\ell^2$ thì bị chặn [@hellingertoeplitz1910]. Cơ học lượng tử, từ năm 1925 trở đi, cần các toán tử như vị trí và động lượng, vốn không bị chặn, và định lý cho thấy rằng chúng không thể được định nghĩa khắp nơi. Von Neumann đưa ra các tiên đề của không gian Hilbert trừu tượng vào năm 1930 và xây dựng lý thuyết các toán tử không bị chặn trên đó [@vonneumann1930]. Ông đưa vào các toán tử đóng, bao đóng và toán tử liên hợp của một toán tử có miền xác định trù mật, và sự phân biệt giữa toán tử đối xứng và toán tử tự liên hợp mà Chương 2 sẽ bàn tới. Trong một bài báo về các ma trận vô hạn không bị chặn, ông cũng chỉ ra rằng các miền xác định có thể xử sự tệ đến đâu: mọi toán tử tự liên hợp không bị chặn có một ảnh qua một phép unita mà miền xác định của ảnh này chỉ gặp miền xác định của chính nó tại $0$ [@vonneumann1929b, Satz 18]. Đây là kết quả đứng sau @exr:ubd-von-neumann. Cuốn sách năm 1932 của Stone phát triển cùng lý thuyết này một cách độc lập và với nhiều ứng dụng cho các toán tử vi phân và tích phân [@stone1932].

Việc hệ thức giao hoán $P Q - Q P = -i I$ không có nghiệm bị chặn được Wintner chứng minh vào năm 1947 [@wintner1947], và Wielandt cho chứng minh dài một trang của @thm:ubd-wielandt vào năm 1949 [@wielandt1949]. Chứng minh của ông dùng được trong mọi đại số định chuẩn có đơn vị (@exr:ubd-wielandt-banach).

## Đi tiếp từ đây

Chương 2 định nghĩa toán tử liên hợp của một toán tử có miền xác định trù mật. Chương đó chỉ ra rằng một toán tử $A$ có miền xác định trù mật là đóng hóa được đúng khi toán tử liên hợp của nó có miền xác định trù mật, và $-i A_c$ có một mở rộng tự liên hợp với mỗi điều kiện $u(1) = e^{i\theta} u(0)$, trường hợp $\alpha = e^{-i\theta}$ của @exr:ubd-boundary-spectrum. Lõi của @prop:ubd-laplacian-core cho tính tự liên hợp cốt yếu của $-\Delta$ trên $C_c^\infty(\mathbb{R}^n)$. Chương 4 chỉ ra rằng mọi toán tử tự liên hợp là một phép nhân với một hàm thực, nên phổ của nó là một miền giá trị cốt yếu. Cận của @exr:ubd-sum-not-closable, một nhiễu được kiểm soát bởi một bội nhỏ của $\lVert u' \rVert$, là điểm khởi đầu của định lý Kato-Rellich của Chương 7.

N7 xét các toán tử đóng và định lý đồ thị đóng trong các không gian Banach (Chương 5) và phổ của một toán tử bị chặn (Chương 8). N8 cung cấp các không gian Sobolev của Chương 8, chúng là miền xác định của các toán tử vi phân ở đây.

## Sách khác

[@reedsimon1972, Sections VIII.1 and VIII.2] trình bày các toán tử không bị chặn, bao đóng, lõi và phổ bằng ngôn ngữ của chương này, rồi đến tiêu chuẩn cơ bản cho tính tự liên hợp của Chương 2. [@schmudgen2012, Chapters 1 and 2] trình bày đầy đủ hơn, với nhiều toán tử vi phân. [@kato1966, Section III.5] xét các toán tử đóng và đóng hóa được trong các không gian Banach, và Mục III.6 xét giải thức và phổ của chúng. [@teschl2014, Chapter 2] là một trình bày ngắn hướng tới cơ học lượng tử, và tác giả cung cấp một bản miễn phí trên trang web của mình.

Mathlib có các toán tử có miền xác định dưới dạng `LinearPMap`, viết là `E →ₗ.[R] F`, với đồ thị `LinearPMap.graph`. Các toán tử đóng và đóng hóa được là `LinearPMap.IsClosed` và `LinearPMap.IsClosable`, bao đóng là `LinearPMap.closure`, và một lõi là `LinearPMap.HasCore`, với `LinearPMap.closureHasCore` nói rằng $D(A)$ là một lõi của $\overline{A}$ [@mathlib2026].
