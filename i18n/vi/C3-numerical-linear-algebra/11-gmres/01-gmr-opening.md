---
title: Hai ma trận có cùng các trị riêng
source: content/C3-numerical-linear-algebra/11-gmres/01-gmr-opening.md
source_hash: "1a4b1d81"
translator: agent
reviewed_by: ""
---

Cho $D = \operatorname{diag}(d_1, \dots, d_{100})$ với các $d_i$ cách đều trong $[1, 2]$, và cho $N$ là phép dịch lên, $(N x)_i = x_{i + 1}$. Các ma trận $A_\beta = D + \beta N$ là ma trận hai đường chéo trên, nên với mọi $\beta$ các trị riêng của chúng là $d_1, \dots, d_{100}$. Giải $A_\beta x = b$ bằng GMRES, với mọi phần tử của $b$ bằng $0.1$.

@fig:gmr-opening cho thấy ba kết quả khác nhau. Với ma trận đường chéo, $\beta = 0$, phần dư xuống dưới $10^{-10}$ ở bước 14. Với $\beta = 1$ nó cần 33 bước. Với $\beta = 2$ nó giảm xuống $1.7 \cdot 10^{-2}$ ở bước 10 rồi vẫn ở trên $1.38 \cdot 10^{-2}$ cho đến bước 60.

Với một ma trận đối xứng, các trị riêng quyết định tốc độ của phương pháp gradient liên hợp (@thm:itm-cg-chebyshev). Với một ma trận không chuẩn tắc, chúng không quyết định tốc độ của GMRES. Trong @sec:gmr-any-curve ta chứng minh rằng mọi đường cong phần dư không tăng đều xảy ra với mọi tập trị riêng thực khác không. Ma trận $A_2$ ở xa các ma trận chuẩn tắc. Các trị riêng của nó nằm trong $[1, 2]$, vậy mà $\lVert A_2^{-1} \rVert$ vào khoảng $4.7 \cdot 10^{13}$; với một ma trận chuẩn tắc, số này sẽ không quá 1.

::: check chk:gmr-opening
1. Vì sao các ma trận $A_\beta$ có cùng các trị riêng với mọi $\beta$?
2. GMRES cực tiểu hóa gì ở bước $k$?
3. Tính chất nào của $A$ làm cho các trị riêng của nó là một chỉ dẫn tốt về tốc độ của phương pháp gradient liên hợp?
:::
