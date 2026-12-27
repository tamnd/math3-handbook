---
title: "Liên kết: trung bình dọc theo một quỹ đạo"
source: content/N23-special-functions-asymptotics-approximation/03-summability/10-smby-link-ergodic.md
source_hash: "9a3a490d"
translator: agent
reviewed_by: ""
---

Mục này cho thấy rằng các trung bình theo thời gian của lý thuyết ergodic là các trung bình Cesàro, và cho thấy các sự bao hàm của chương này bổ sung điều gì cho chúng.

## Trung bình dọc theo một quỹ đạo {#sec:smby-link-orbit link=N16}

Cho $T$ là một ánh xạ bảo toàn một độ đo xác suất $\mu$ trên $X$, và cho $f$ là một hàm trên $X$. Điểm $x$ có quỹ đạo $x, Tx, T^2 x, \dots$, và dọc theo quỹ đạo này ta thấy các số $f(x), f(Tx), f(T^2 x), \dots$ Dãy số này hiếm khi hội tụ. Với phép quay $Tx = x + \sqrt2$ modulo 1 và hàm $f = 1$ trên $[0, \frac12)$, $f = 0$ trên $[\frac12, 1)$, dãy nhảy mãi mãi giữa 0 và 1.

Các trung bình theo thời gian của N16 là
$$ A_N f(x) = \frac1N \sum_{n=0}^{N-1} f(T^n x) . $$
Đây là trung bình Cesàro $\sigma_{N-1}$ của dãy $s_n = f(T^n x)$. Vậy một định lý ergodic nói rằng một dãy khả tổng $(C, 1)$, và tìm ra tổng. Định lý ergodic từng điểm (@thm:bkh-birkhoff) cho kết quả này với mỗi hàm $f$ khả tích và với hầu mọi $x$. Tổng là kỳ vọng có điều kiện của $f$ đối với các tập bất biến, và với $T$ ergodic, tổng là hằng số $\int f \, d\mu$. Định lý ergodic trung bình (@thm:bkh-von-neumann) là một phát biểu trên không gian $L^2(\mu)$: với mỗi $f \in L^2(\mu)$, các hàm $f \circ T^n$ có các trung bình Cesàro hội tụ theo chuẩn.

Chương này bổ sung điều gì? Theo @thm:smby-cesaro-inclusion và @thm:smby-cesaro-abel, các trung bình khác cho cùng tổng đó, tại cùng những điểm $x$ đó:
$$ \lim_{r \to 1-} (1 - r) \sum_{n=0}^{\infty} r^n f(T^n x) = \lim_{N \to \infty} A_N f(x) \quad \text{với hầu mọi } x . $$ {#eq:smby-discounted}
Ở vế trái, tương lai có trọng số ngày càng nhỏ, với thừa số $r$ cho mỗi bước. Những tổng như vậy xuất hiện khi một khoản thanh toán trong tương lai có giá trị hiện tại nhỏ hơn. Ta không cần một định lý ergodic mới nào, vì phép kéo theo này đúng với từng dãy riêng lẻ.

Mặt khác, @thm:smby-steinhaus đặt ra một giới hạn. Không ma trận chính quy nào lấy được tổng của tất cả các dãy gồm các số không và số một. Vậy một định lý ergodic không thể đúng với mọi điểm $x$ của một hệ trong đó mỗi dãy gồm các số không và số một là một quỹ đạo. Trong trường hợp đó, cụm từ “hầu mọi” là cần thiết, đối với các trung bình của mọi ma trận chính quy.

::: check chk:smby-link-ergodic
1. Cho $T$ là phép quay với góc $\alpha = \frac13$ trên $[0, 1)$ modulo 1. Tính $\lim A_N f(x)$ với $f = 1$ trên $[0, \frac12)$, $f = 0$ trên $[\frac12, 1)$ và $x = 0$. Giới hạn đó có bằng $\int f$ không?
2. Cho $s_n = f(T^n x)$ là một dãy khả tổng $(C, 1)$. Dãy $s_{2n}$ có nhất thiết khả tổng $(C, 1)$ không?
:::
