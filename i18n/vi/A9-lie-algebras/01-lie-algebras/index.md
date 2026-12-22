---
title: "Đại số Lie và các ví dụ"
source: content/A9-lie-algebras/01-lie-algebras/index.md
source_hash: "96f4c359"
translator: agent
reviewed_by: ""
---

Hãy quay một hình lập phương một góc nhỏ $t$ quanh trục $x$ rồi quanh trục $y$. Sau đó làm hai phép quay ấy theo thứ tự ngược lại. Hai kết quả sai khác một phép quay quanh một trục gần trục $z$, qua một góc gần bằng $t^2$ (@fig:lalg-opening). Vậy việc hai phép quay nhỏ không giao hoán cũng là một phép quay nhỏ. Phép nhân này tuân theo những quy tắc nào?

::: figure fig:lalg-opening {fig=a9-lalg-opening width=0.9}
Một hình lập phương quay góc $t = 0.5$ quanh trục $x$ rồi quanh trục $y$ (trái), và theo thứ tự ngược lại (giữa). Nhìn cả hai từ trên xuống (phải), chúng sai khác một phép quay góc $0.245$ quanh một trục gần trục $z$, gần với $t^2 = 0.25$.
:::

Câu trả lời là đại số Lie: một không gian vectơ với một phép nhân song tuyến tính $[x, y]$ có $[x, x] = 0$ và thỏa mãn đồng nhất thức Jacobi. Các đại số cổ điển $\mathfrak{gl}_n$, $\mathfrak{sl}_n$, $\mathfrak{so}_n$ và $\mathfrak{sp}_{2n}$ là các vectơ tiếp xúc tại phần tử đơn vị của các nhóm ma trận $GL_n$, $SL_n$, $O_n$ và $Sp_{2n}$. Đại số đơn nhỏ nhất trên $\mathbb{C}$ là $\mathfrak{sl}_2$, và phần còn lại của cuốn sách lớn lên từ nó.

## Mục tiêu

Sau chương này, bạn có thể:

- kiểm tra các tiên đề của một đại số Lie từ các hằng số cấu trúc của nó;
- viết ra các đại số cổ điển và số chiều của chúng;
- tìm các iđêan và tâm của một đại số Lie nhỏ, và chứng minh rằng $\mathfrak{sl}_2$ là đơn;
- dựng các đẳng cấu như $\mathfrak{so}_3 \cong \mathbb{R}^3$ và $\mathfrak{so}_4(\mathbb{C}) \cong \mathfrak{sl}_2(\mathbb{C}) \times \mathfrak{sl}_2(\mathbb{C})$;
- tính các phép suy dẫn và biểu diễn phụ hợp;
- đi từ một nhóm ma trận đến đại số Lie của nó bằng hàm mũ.

## Kiến thức cần có

Từ A1 bạn cần [[cross-product|tích có hướng]] (Chương 1), [[transpose|chuyển vị]] và ma trận [[symmetric-matrix|đối xứng]] (Chương 3), các [[field|trường]] khác $\mathbb{R}$ (Chương 4). Bạn cũng cần [[trace|vết]] và [[eigenvalue|trị riêng]] (Chương 8), và [[matrix-exponential|hàm mũ ma trận]] (Chương 9). Từ A2 bạn cần [[characteristic|đặc số]] của một trường (Chương 1), [[quotient-space|không gian thương]] cùng định lý đẳng cấu thứ nhất (Chương 2). Bạn cũng cần các toán tử [[triangularizable|tam giác hóa được]] (Chương 4), [[bilinear-form|dạng song tuyến tính]] và [[alternating-form|dạng thay phiên]] (Chương 10), và [[tensor-product|tích tensor]] cùng phép [[complexification|phức hóa]] (Chương 11). Từ A6 bạn cần [[left-module|môđun trái]] (Chương 1) và [[algebra-over-ring|đại số trên một vành]] (Chương 5).
