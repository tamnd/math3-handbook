---
title: Tóm tắt
source: content/N1-calculus/11-fundamental-theorem-calculus/summary.md
source_hash: "06f726c9"
translator: agent
reviewed_by: ""
---

- Hàm tích phân $F(x) = \int_a^x f$ của một hàm khả tích $f$ là liên tục, với $|F(y) - F(x)| \le B |y - x|$ khi $|f| \le B$ (@def:integral-function, @prop:integral-function-continuous).
- Dạng thứ nhất: nếu $f$ liên tục tại $c$ thì $F'(c) = f(c)$ (@thm:ftc-first). Chứng minh chặn dải mỏng có độ rộng $h$ bằng các hình chữ nhật. Tại một bước nhảy của $f$, hàm $F$ có một điểm góc, và việc thay đổi $f$ tại một điểm không làm thay đổi $F$.
- Cùng với quy tắc dây chuyền, $\frac{d}{dx} \int_0^{u(x)} f = f(u(x)) \, u'(x)$ với $f$ liên tục.
- Một nguyên hàm của $f$ trên một khoảng là một hàm $G$ với $G' = f$ (@def:antiderivative). Mỗi hàm liên tục có một nguyên hàm, và hai nguyên hàm trên một khoảng sai khác nhau một hằng số (@prop:antiderivatives-differ-by-constant).
- Dạng thứ hai: nếu $G$ khả vi trên $[a, b]$ và $G'$ khả tích thì $\int_a^b G' = [G]_a^b = G(b) - G(a)$ (@thm:ftc-second). Chứng minh dùng định lý giá trị trung bình trên mỗi đoạn con của một phân hoạch. Hãy kiểm tra rằng $G$ khả vi trên toàn bộ khoảng đóng.
- Tích phân từng phần: $\int_a^b f g' = [fg]_a^b - \int_a^b f' g$ (@thm:integration-by-parts). Về hình ảnh, hai diện tích lấp đầy một hình chữ nhật.
- Đổi biến: $\int_a^b f(g(x)) \, g'(x) \, dx = \int_{g(a)}^{g(b)} f(u) \, du$ với $g$ có đạo hàm liên tục và $f$ liên tục (@thm:substitution). Hàm $g$ không cần đơn ánh.
- Hàm $\ell(x) = \int_1^x dt/t$ thỏa mãn $\ell(ab) = \ell(a) + \ell(b)$, tăng, và biến $(0, \infty)$ lên $\mathbb{R}$ (@prop:ftc-log-properties). Các tổng dưới và tổng trên cho $0.69289 < \ell(2) < 0.69340$. Chương 16 chứng minh rằng $\ell = \ln$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $[G]_{a}^{b}$ | độ thay đổi $G(b) - G(a)$ của một hàm $G$, thường là một nguyên hàm, từ $a$ đến $b$ | @sec:ftc-second |
