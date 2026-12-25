---
title: "Các hàm zeta Dedekind và công thức giải tích cho số lớp"
source: content/T2-algebraic-number-theory/10-dedekind-zeta/index.md
source_hash: "5dae6c37"
translator: agent
reviewed_by: ""
---

Tổng $1 - \frac13 + \frac15 - \frac17 + \cdots$ bằng $\frac{\pi}{4}$. Các số lẻ thì liên quan gì tới một đường tròn? Câu trả lời là một phép đếm các iđêan của $\mathbb{Z}[i]$ (@fig:dzet-opening). Phép đếm thấy diện tích của một đĩa, và nó thấy những số nguyên tố nào phân rã. Cùng ý tưởng ấy có dùng được cho mọi trường số không, và cái gì thay cho $\frac{\pi}{4}$?

::: figure fig:dzet-opening {fig=t2-dzet-opening width=0.95}
Bên trái: các tổng riêng của chuỗi và giá trị $\frac{\pi}{4}$ (nét đứt). Bên phải: $36$ số nguyên Gauss $\alpha \neq 0$ với $\operatorname{N}(\alpha) \leq 10$. Chúng sinh ra $9$ iđêan, vì bốn phần tử liên kết với nhau sinh ra cùng một iđêan.
:::

Câu trả lời là cột mốc của tập này. Số các iđêan có chuẩn nhiều nhất là $X$ trong $\mathcal{O}_K$ tăng như một hằng số nhân $X$. Hằng số này chứa biệt thức, số điều chỉnh, số các căn của đơn vị và số lớp. Nó là thặng dư của hàm zeta của $K$, hàm được dựng từ các iđêan nguyên tố.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm cực điểm của một chuỗi Dirichlet từ độ tăng của các hệ số của nó;
- đếm các điểm dàn trong một vật thể lớn, và các iđêan có chuẩn nhiều nhất là $X$, với một cận cho sai số;
- chứng minh công thức giải tích cho số lớp, và tính các thặng dư bằng công thức này;
- viết hàm zeta của $\mathbb{Q}(\zeta_m)$ thành một tích các hàm L, và suy ra định lý Dirichlet về các số nguyên tố trong cấp số cộng;
- tính số lớp của một trường bậc hai ảo từ một tổng hữu hạn;
- tìm mật độ của các số nguyên tố phân rã hoàn toàn trong một mở rộng Galois của $\mathbb{Q}$.

## Kiến thức cần có

Bạn cần [[norm-of-ideal|chuẩn của một iđêan]] (Chương 3), sự phân rã của các số nguyên tố (Chương 4), và dàn của một iđêan cùng với đối thể tích của nó (Chương 5). Bạn cũng cần [[ideal-class-group|nhóm lớp]] hữu hạn (Chương 6), và các [[fundamental-units|phần tử khả nghịch cơ bản]] cùng với [[regulator-number-field|số điều chỉnh]] (Chương 7). Mục 7 dùng đặc trưng $\chi_d$ (Chương 8), và Mục 6 dùng sự phân rã trong $\mathbb{Q}(\zeta_m)$ (Chương 9). Từ T1, bạn cần luật thuận nghịch bậc hai và bình phương của tổng Gauss, và từ N1 là định lý Abel về chuỗi lũy thừa. Từ N5, bạn cần các [[holomorphic-function|hàm chỉnh hình]] và hàm zeta $\zeta(s)$, từ N2 là phép đổi biến trong tích phân, và từ A3 là cấu trúc của các nhóm abel hữu hạn. Mục 8 dẫn định lý Chebotarev từ A5.

Trong chương này $s$ là một biến phức, và $\log$ là lôgarit thực của một số dương. Với một trường số $K$ có bậc $n$ và ký số $(r_1, r_2)$, ta viết $d_K$, $h_K$, $R_K$ và $w_K$ cho biệt thức, số lớp, số điều chỉnh và số các căn của đơn vị. Các tổng và các tích theo $p$ chạy qua các số nguyên tố. Trong các ước lượng, $O(1)$ là một hàm bị chặn của $s$.
