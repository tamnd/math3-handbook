---
title: Các kỹ thuật tính tích phân và tích phân suy rộng
source: content/N1-calculus/12-techniques/index.md
source_hash: "1150f44c"
translator: agent
reviewed_by: ""
---

Chương 11 đã đưa việc tính một tích phân về việc tìm một nguyên hàm, và cho hai công cụ để tìm: tích phân từng phần và phép đổi biến. Chương này đưa các công cụ đó vào sử dụng, rồi mở rộng tích phân theo hai hướng. Trước hết ta lập một bảng nguyên hàm và chứng minh từng dòng của bảng. Ta chứng tỏ rằng mỗi hàm hữu tỉ có một nguyên hàm được xây dựng từ các hàm hữu tỉ, hàm lôgarit và hàm arctang. Sau đó ta lấy tích phân các lũy thừa của sin và côsin. Các hàm này đến từ Chương 16, và mỗi ví dụ dùng chúng đều nói rõ điều đó.

Nửa sau rời khỏi các hàm bị chặn trên khoảng đóng. Miền nằm dưới $1/x^2$ từ 1 tới vô cùng không có đầu mút bên phải, nhưng lại có diện tích hữu hạn. @fig:tech-improper-tail cho thấy vì sao: diện tích tới $b$ là $1 - 1/b$, và đại lượng này dần tới 1. Miền nằm dưới $1/x$ không có diện tích hữu hạn, vì diện tích tới $b$ là $\ln b$. Ta định nghĩa các tích phân suy rộng như vậy là các giới hạn, và ta so sánh chúng với chuỗi. Phép so sánh cho tiêu chuẩn tích phân, và cùng với nó là hằng số Euler $\gamma = \lim (H_n - \ln n)$, trong đó $H_n$ là tổng điều hòa thứ $n$.

::: figure fig:tech-improper-tail {fig=n1-improper-tail width=1}
Đồ thị của $1/x^2$ (đậm) và $1/x$ (nhạt) trên $[1, 8]$. Miền tô bóng dưới $1/x^2$ từ 1 tới $b = 6$ có diện tích $1 - 1/6 \approx 0.833$, và diện tích tới $b$ luôn nhỏ hơn 1 với mọi $b$. Miền dưới $1/x$ từ 1 tới $b$ có diện tích $\ln b$, ở đây là $\ln 6 \approx 1.792$, và tăng không bị chặn.
:::

Chương kết thúc với ba kết quả cổ điển. Tích phân Gauss $\int_{-\infty}^{\infty} e^{-x^2} \, dx$ bằng $\sqrt \pi$, và ta chứng minh điều này chỉ với một biến. Hàm gamma mở rộng giai thừa từ các số nguyên sang các số thực dương. Tích Wallis $\frac21 \cdot \frac23 \cdot \frac43 \cdot \frac45 \cdots = \frac\pi2$ và công thức Stirling $n! \approx \sqrt{2\pi n} \, (n/e)^n$ suy ra từ các tích phân của lũy thừa của sin.

## Mục tiêu

Sau chương này, bạn có thể:

- tính tích phân bằng một bảng nguyên hàm, bằng tích phân từng phần và bằng phép đổi biến, và chứng minh từng dòng của bảng;
- tách một hàm hữu tỉ thành các phân thức đơn giản và lấy tích phân nó;
- lấy tích phân các lũy thừa của sin và côsin, và dùng phép đổi biến $x = \sin \theta$;
- xét xem một tích phân suy rộng có hội tụ không, bằng định nghĩa và bằng tiêu chuẩn so sánh;
- dùng tiêu chuẩn tích phân, và ước lượng $H_n$ bằng $\ln n + \gamma$;
- chứng minh rằng $\int_{-\infty}^{\infty} e^{-x^2} \, dx = \sqrt \pi$, rằng $\Gamma(n + 1) = n!$, và chứng minh tích Wallis và công thức Stirling.

## Kiến thức cần có

Bạn cần dạng thứ hai của định lý cơ bản (@thm:ftc-second), tích phân từng phần (@thm:integration-by-parts) và phép đổi biến (@thm:substitution) ở Chương 11, và phép đổi biến tuyến tính @cor:ftc-linear-substitution. Từ Chương 10, bạn cần các tính chất của tích phân (@thm:integral-properties) và tính khả tích của các hàm đơn điệu (@thm:monotone-integrable). Từ Chương 8, bạn cần định lý giá trị trung bình (@thm:mean-value), hệ quả @prop:mvt-lipschitz của nó, và các hàm lồi (@def:convex-function, @prop:convex-second-derivative). Từ Chương 5, bạn cần giới hạn tại vô cùng (@def:limit-at-infinity). Từ Chương 16, ta dùng hàm mũ (@def:exp), lôgarit tự nhiên (@def:log), sin và côsin (@def:sin, @def:cos), số $\pi$ (@def:pi) và đạo hàm của các hàm này. Các ví dụ cần đến chúng đều nói rõ điều đó.
