---
title: "Liên kết: định lý Weyl trong N10"
source: content/N8-fourier-analysis/04-series-at-work/08-fwrk-link-n10.md
source_hash: "c01057fb"
translator: agent
reviewed_by: ""
---

Mục này so sánh Mục 4.4 với chứng minh ergodic của N10. Không có phần nào phía sau phụ thuộc vào nó.

## Sự phân bố đều và các phép quay {#sec:fwrk-n10-link link=N10}

N10 gọi một dãy trong $[0, 1)$ là phân bố đều khi mỗi khoảng nhận được phần số hạng của nó (@def:erg-equidistributed). Đây chính là sự phân bố đều modulo $1$ của @def:fwrk-uniform-distribution, áp dụng cho các phần lẻ. N10 phát biểu tiêu chuẩn Weyl với cùng ba điều kiện (@thm:erg-weyl). Các chứng minh của nó cho (1) suy ra (2) và (2) suy ra (3) chính là các chứng minh của @thm:fwrk-weyl-criterion. Bước từ (3) đến (2) dùng tính trù mật của các đa thức lượng giác, nhờ định lý Stone-Weierstrass trong N10 và nhờ định lý Fejér ở đây.

Với các bội $n\alpha$, N10 chặn các tổng cấp số nhân @eq:fwrk-geometric theo cùng cách (@eq:erg-rotation-sum). Nó còn xem $n\alpha$ là quỹ đạo của $0$ dưới phép quay $R_\alpha(x) = x + \alpha$ modulo $1$, phép quay này khi $\alpha$ vô tỉ chỉ có một tích phân bất biến duy nhất (@thm:erg-rotation). Tính ergodic duy nhất này cho nhiều hơn: các trung bình $\frac1N \sum_{n} \varphi(x + n\alpha)$ tiến về $\int_0^1 \varphi$ đều theo điểm xuất phát $x$, với mọi hàm liên tục $\varphi$ có chu kỳ $1$.

N10 cũng đo tốc độ các phép đếm tiến về giới hạn của chúng, bằng độ lệch sao $D_N^*$ (@alg:erg-discrepancy). Với $n\sqrt2$, $n = 1, \dots, 1000$, độ lệch này bằng $0.0016944$. Các tổng trong điều kiện (3) của tiêu chuẩn kiểm soát nó. Bất đẳng thức Erdős-Turán chặn $D_N^*$ bởi một tổng có trọng số của các tổng này với $1 \le k \le K$, cộng thêm một số hạng cấp $1/K$ [@kuipers1974, Chapter 2]. Vậy các tổng cấp số nhân @eq:fwrk-geometric cho các tốc độ hội tụ, và các tốc độ này phụ thuộc vào mức độ $\alpha$ được xấp xỉ tốt bởi các phân số.
