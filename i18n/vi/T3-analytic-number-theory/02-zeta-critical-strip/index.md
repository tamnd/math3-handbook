---
title: "Hàm zeta Riemann trong dải tới hạn"
source: content/T3-analytic-number-theory/02-zeta-critical-strip/index.md
source_hash: "535eaac7"
translator: agent
reviewed_by: ""
---

Lấy một điểm $s = \sigma + it$ với $t = 1000$. Trên đường $\sigma = 2$, độ lớn của $\zeta(s)$ là $0.96$, và trên đường $\sigma = -1$ nó khoảng $1927$. Một chuỗi cho số thứ nhất, và phương trình hàm cho số thứ hai. Với $0 \le \sigma \le 1$, cả hai công cụ đều không cho câu trả lời. Ở đó $\zeta(s)$ lớn đến đâu, và nó bằng $0$ ở đâu (@fig:anzf-opening)?

::: figure fig:anzf-opening {fig=t3-anzf-opening width=0.95}
Độ cao $\log|\zeta(\sigma + it)|$ trên dải $-1 \le \sigma \le 2$ với $0 \le t \le 40$, trong đó $t$ nằm trên trục ngang. Các phần tối là nơi có độ cao thấp. Các đường nét đứt là $\sigma = 0$ và $\sigma = 1$. Các điểm tối trên đường $\sigma = \frac12$ (chấm chấm) là sáu không điểm, và vết sáng ở bên trái là cực điểm tại $1$. Góc tối nằm gần không điểm tại $-2$.
:::

Chương 7 viết một phép đếm các số nguyên tố không vượt quá $x$ thành một tổng theo các không điểm trong dải này. Với một tổng như vậy ta cần ba thứ: một cận cho $\zeta(s)$, một công thức chứa mọi không điểm, và một cách tính. Chương này cung cấp cả ba.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh công thức Poisson cho các hàm trơn, và dùng nó để đổi một tổng hội tụ chậm thành một tổng hội tụ nhanh;
- tính $\zeta(s)$ tại mọi điểm $s \neq 1$ dưới dạng một tổng hữu hạn, với một cận đã được chứng minh cho sai số;
- dùng công thức Stirling cho $\log \Gamma(z)$ với $z$ phức, và tìm độ lớn của thừa số trong phương trình hàm;
- chặn một hàm chỉnh hình trong một dải dựa vào độ lớn của nó trên hai cạnh;
- viết $\zeta'(s)/\zeta(s)$ thành một tổng theo các không điểm, và tìm hằng số trong đó;
- tìm trung bình của $|\zeta(\sigma + it)|^2$ với $\sigma > \frac12$;
- chứng minh rằng $\zeta$ không có không điểm nào trong dải với $|t| \le 14$, và tìm các không điểm đầu tiên nhờ các lần đổi dấu.

## Kiến thức cần có

Bạn cần các hàm gamma và zeta của N5, Chương 12, cùng với [[euler-product|tích Euler]] và phương trình hàm. Bạn cũng cần định lý Hadamard cho các [[entire-function|hàm nguyên]] có [[order-of-entire-function|cấp hữu hạn]] (N5, Chương 11), các ước lượng Cauchy, nguyên lý cực đại và các tích phân phụ thuộc [[holomorphic-function|chỉnh hình]] vào một tham số. Từ N3 bạn cần sự hội tụ đều (Chương 7) và tính trù mật của các đa thức lượng giác (Chương 14). Từ N1 bạn cần công thức Stirling cho $n!$, và từ Chương 1 của cuốn sách này bạn cần phép lấy tổng từng phần.

Trong chương này $s = \sigma + it$ và $\log$ là lôgarit tự nhiên. Với một số phức $z$ không thuộc $(-\infty, 0]$, $\log z$ là giá trị chính, với $|\arg z| < \pi$. Ta đặt $e(x) = e^{2\pi i x}$, và $\{x\} = x - \lfloor x \rfloor$ là phần lẻ. Chữ $\gamma$ là hằng số Euler, và một không điểm của $\zeta$ là $\rho = \beta_\rho + i\gamma_\rho$. Các số Bernoulli là các số của @prop:laur-bernoulli, nên $B_1 = -\frac12$, $B_2 = \frac16$ và $B_4 = -\frac1{30}$. Nếu hằng số trong một ký hiệu $O$ phụ thuộc vào một tham số, thì tham số đó được viết làm chỉ số hoặc được nêu tên trong bài.
