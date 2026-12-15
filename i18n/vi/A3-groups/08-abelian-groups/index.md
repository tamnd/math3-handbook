---
title: Nhóm abel hữu hạn sinh
source: content/A3-groups/08-abelian-groups/index.md
source_hash: "b06bb01c"
translator: agent
reviewed_by: ""
---

Đánh dấu các điểm của mặt phẳng có tọa độ nguyên, và gán cho mỗi điểm $(x, y)$ số $x + 2y$ modulo 5, như trong @fig:fab-opening. Các điểm mang nhãn $0$ lập thành một lưới nhỏ hơn $L$, được căng bởi $(3, 1)$ và $(1, 2)$, và mọi nhãn khác lặp lại dọc theo $L$. Hình bình hành tô bóng của $(3, 1)$ và $(1, 2)$ chứa đúng một điểm cho mỗi nhãn. Các nhãn lập thành nhóm $\mathbb{Z}/5$, nhóm thương $\mathbb{Z}^2 / L$, và cấp $5$ của nó là diện tích của hình bình hành, tức định thức $3 \cdot 2 - 1 \cdot 1$.

::: figure fig:fab-opening {fig=a3-fab-opening width=0.8}
Điểm $(x, y)$ của $\mathbb{Z}^2$ được gán nhãn $x + 2y \bmod 5$. Các chấm lớn, mang nhãn $0$, lập thành lưới con $L$ được căng bởi $(3, 1)$ và $(1, 2)$, vẽ bằng các mũi tên. Hình bình hành tô bóng chứa một điểm cho mỗi nhãn, và diện tích của nó là $\det = 5$.
:::

Mọi nhóm abel hữu hạn sinh đều xuất hiện theo cách này, như một lưới $\mathbb{Z}^n$ modulo một lưới quan hệ nhỏ hơn. Chương này tìm tất cả các nhóm đó. Các phép biến đổi hàng và cột với số nguyên, tức thuật toán Euclid dưới dạng ma trận, đưa các quan hệ về một dạng đường chéo, dạng Smith. Từ đó ta đọc ra nhóm như một tích các nhóm cyclic $\mathbb{Z}^s \times \mathbb{Z}/d_1 \times \dots \times \mathbb{Z}/d_t$ với mỗi $d_i$ chia hết số tiếp theo. Định lý phần dư Trung Hoa tách các thừa số tiếp thành các nhóm cyclic có cấp là lũy thừa của số nguyên tố. Phép đếm phần tử cho thấy cả hai danh sách đều được xác định bởi nhóm. Như một ứng dụng, ta tìm cấu trúc của các nhóm $U(n)$ gồm các phần tử khả nghịch modulo $n$, và quyết định với những $n$ nào thì chúng cyclic.

## Mục tiêu

Sau chương này, bạn có thể:

- viết một nhóm abel theo lối cộng, và mô tả một nhóm hữu hạn sinh bằng phần tử sinh và quan hệ;
- tìm nhóm con xoắn của một nhóm abel;
- quyết định một danh sách vectơ có phải là một cơ sở của $\mathbb{Z}^n$ hay không, và giải thích vì sao hạng được định nghĩa tốt;
- tính dạng Smith của một ma trận số nguyên, cùng các ma trận biến đổi của nó, và kiểm tra nó bằng các định thức con;
- đọc ra một nhóm abel hữu hạn sinh từ một ma trận quan hệ, và tìm chỉ số của một lưới con;
- chuyển đổi giữa các nhân tử bất biến và các ước sơ cấp, và liệt kê các nhóm abel có một cấp cho trước;
- tìm cấu trúc của $U(n)$ và số mũ của nó, và quyết định nó có cyclic hay không.

## Kiến thức cần có

Từ F1, bạn cần phép chia có dư (@thm:division-algorithm), [[greatest-common-divisor|ước chung lớn nhất]] và đẳng thức Bézout (@thm:bezout), định lý phân tích duy nhất (@thm:fundamental-theorem-arithmetic) và hàm phi Euler (@def:euler-phi). Từ A1, bạn cần [[elementary-matrix|ma trận sơ cấp]] (@def:elementary-matrix), [[determinant|định thức]] (@def:determinant) và ma trận phụ hợp (@prop:adjugate). Từ Chương 1 tới Chương 7, bạn cần [[cyclic-group|nhóm cyclic]], [[quotient-group|nhóm thương]] và định lý đẳng cấu thứ nhất, và định lý phần dư Trung Hoa dưới dạng $\mathbb{Z}/mn \cong \mathbb{Z}/m \times \mathbb{Z}/n$ (@thm:sdp-crt).
