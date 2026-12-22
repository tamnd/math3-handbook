---
title: "Liên thông trên phân thớ vectơ và liên thông Levi-Civita"
source: content/G8-riemannian-geometry/02-levi-civita-connection/index.md
source_hash: "8da9dbff"
translator: agent
reviewed_by: ""
---

Hãy đi một vòng theo một vĩ tuyến của mặt cầu đơn vị và mang theo một mũi tên. Bạn giữ cho mũi tên luôn tiếp xúc với mặt cầu, và không xoay nó nhiều hơn mức mà mặt cầu bắt buộc. Khi bạn trở về, mũi tên chỉ theo một hướng khác. Trên vĩ tuyến cách cực bắc $60^\circ$, nó chỉ đúng hướng ngược lại. @fig:lcc-opening cho thấy phép tính đằng sau điều này: ta lấy đạo hàm của một trường tiếp xúc trong $\mathbb{R}^3$, và chỉ giữ lại phần tiếp xúc của đạo hàm.

::: figure fig:lcc-opening {fig=g8-lcc-opening width=1.0}
Một trường tiếp xúc trên mặt cầu đơn vị và đạo hàm của nó. (a) Trường đơn vị $X$ hướng về phía đông dọc theo vĩ tuyến cách cực bắc $60^\circ$. (b) Đạo hàm $X'$ của nó dọc theo vĩ tuyến, lấy trong $\mathbb{R}^3$. Vectơ này có độ dài $1$ và hướng vào trục, nên nó không tiếp xúc với mặt cầu. (c) Phần tiếp xúc của $X'$. Phần này có độ dài $\cos 60^\circ = 0.5$ và hướng về phía bắc. Mọi mũi tên được vẽ với một nửa độ dài thật.
:::

Một đa tạp không nằm trong $\mathbb{R}^N$ thì không có không gian bên ngoài nào để ta lấy đạo hàm rồi chiếu. Chương này tìm ra đạo hàm gắn với một mêtric Riemann.

Hai quy tắc xác định thế nào là một liên thông trên một phân thớ vectơ bất kỳ, và một ma trận gồm các $1$-dạng mô tả nó (Mục 2.1 và 2.2). Liên thông mang các vectơ dọc theo các đường cong (Mục 2.3) và chuyển sang các phân thớ khác (Mục 2.4). Độ cong của nó triệt tiêu khi và chỉ khi gần mỗi điểm có các khung song song (Mục 2.5). Khi đó một đồng cấu từ nhóm cơ bản mô tả nó (Mục 2.6).

Trên phân thớ tiếp xúc của một đa tạp Riemann, có đúng một liên thông bảo toàn mêtric và không có độ xoắn (Mục 2.7). Các khung trực chuẩn tính được liên thông này, và nó cho dạng Hesse và độ phân kỳ (Mục 2.8). Một chương trình tính phép vận chuyển (Mục 2.9).

## Mục tiêu

Sau chương này, bạn có thể:

- kiểm tra xem một toán tử trên các lát cắt có phải là một liên thông không, và tính ma trận các $1$-dạng của nó trong một khung;
- mang một vectơ dọc theo một đường cong bằng cách giải một phương trình vi phân tuyến tính;
- tính độ cong bằng phương trình cấu trúc, và kiểm tra xem có các khung song song không;
- mô tả các phân thớ phẳng bằng các đồng cấu của nhóm cơ bản;
- chứng minh định lý Levi-Civita, và tính các ký hiệu Christoffel từ một mêtric;
- tìm các dạng liên thông của một khung trực chuẩn;
- viết dạng Hesse, độ phân kỳ và phương trình Killing bằng $\nabla$;
- tính phép vận chuyển song song bằng số đối ngẫu và các bước Runge-Kutta.

## Kiến thức cần có

Từ cuốn sách này bạn cần Chương 1: khung trực chuẩn, tích, thương, mêtric song bất biến và mật độ của một mêtric. Từ G4, bạn cần [[vector-bundle|phân thớ vectơ]] với các khung của nó, [[exterior-derivative|đạo hàm ngoài]], [[lie-bracket-vector-fields|móc Lie]] và định lý Frobenius. Từ G5, bạn cần các [[covering-space|không gian phủ]] và [[fundamental-group|nhóm cơ bản]]. Từ N3, bạn cần định lý Picard và Lindelöf. Từ G3, với trường hợp các mặt, bạn cần các ký hiệu Christoffel và đạo hàm hiệp biến bằng phép chiếu.
